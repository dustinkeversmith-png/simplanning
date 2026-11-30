"""Batched speculative browser execution, Bitwarden vault management, and SMS verification helpers."""

from __future__ import annotations

import asyncio
import ctypes
import json
import os
import re
import shutil
import struct
import subprocess
import tempfile
import time
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

from playwright.async_api import Locator, Page

ENV_FILE = Path(__file__).resolve().parent / ".env"
TOOLS_DIR = Path(__file__).resolve().parent / "tools"
DKS_EXE = TOOLS_DIR / "dks.exe"
_VAULT_CACHE_TTL_S = 60.0
_vault_item_cache: dict[str, tuple[float, dict[str, Any]]] = {}

_GATE_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("CAPTCHA", re.compile(r"(recaptcha|hcaptcha|turnstile|verify you are human|i'm not a robot)", re.I)),
    ("DEVICE_PROMPT", re.compile(r"(check your phone|tap yes on your phone|google prompt)", re.I)),
    ("SMS_CHALLENGE", re.compile(r"(get a verification code|enter the code|text message)", re.I)),
    ("PASSWORD_CHALLENGE", re.compile(r"(enter your password|verify it.?s you)", re.I)),
]

_FEEDBACK_SELECTORS = (
    '[role="alert"], [role="status"], [aria-live="assertive"], [aria-live="polite"], '
    '[aria-invalid="true"], [data-sonner-toast], [data-radix-toast-viewport] *, '
    '.Toastify__toast, .toast, .snackbar, .flash-error, .error, .invalid-feedback, '
    '.input-row--invalid, [class*="toast" i], [class*="alert" i], [class*="error" i], '
    '[class*="banner" i], [class*="notification" i], [class*="warning" i]'
)

_FEEDBACK_KEYWORDS_RE = re.compile(
    r"(already sent|magic link|too many|rate limit|try again|cooldown|quota|expired|invalid|"
    r"required|missing|failed|error|denied|blocked|incorrect|not found|already exists|"
    r"already registered|something went wrong|unable to|check your email|sent to|captcha|verify)",
    re.I,
)

_FEEDBACK_OCR_QUERY = (
    "already sent|magic link|too many|rate limit|try again|expired|invalid|required|missing|"
    "failed|error|denied|blocked|incorrect|already exists|something went wrong|unable to|"
    "check your email|captcha"
)

_SUBMIT_OPS = {"click", "screen_click", "screen_click_text"}

_CODE_6_RE = re.compile(r"(?<!\d)(\d{6})(?!\d)")
_CODE_ANY_RE = re.compile(r"(?:code|otp|pin|g-)[^\d]{0,12}(\d{4,8})\b", re.I)
_FRAME_REF_RE = re.compile(r"^f(\d+):(\d+)$", re.I)

_COMPACT_ROLE_MAP = {
    "button": "btn",
    "link": "lnk",
    "textarea": "ta",
    "select": "sel",
    "tab": "tab",
    "menuitem": "mi",
    "checkbox": "chk",
    "switch": "sw",
}


def trim_url(url: str, max_len: int = 120) -> str:
    """Shorten verbose URLs by stripping query parameters and capping total length."""
    if not url or len(url) <= max_len:
        return url
    parts = urlsplit(url)
    if parts.scheme and parts.netloc:
        base = f"{parts.scheme}://{parts.netloc}{parts.path}"
        if parts.query:
            base = f"{base}?..."
    else:
        base = url
    if len(base) > max_len:
        return base[: max(0, max_len - 3)] + "..."
    return base


def parse_element_ref(ref: int | str) -> tuple[int, int]:
    """Parse an element index ('12', 12, or 'f2:7') into (frame_index, element_index)."""
    if isinstance(ref, bool):
        raise ValueError(f"Invalid element reference: {ref!r}")
    if isinstance(ref, int):
        if ref < 0:
            raise ValueError(f"Invalid element reference: {ref!r}")
        return 0, ref
    raw = str(ref).strip()
    if raw.isdigit():
        return 0, int(raw)
    match = _FRAME_REF_RE.match(raw)
    if match:
        return int(match.group(1)), int(match.group(2))
    raise ValueError(f"Invalid element reference: {ref!r}")


def resolve_bw_session(env_path: Path = ENV_FILE) -> str:
    """Resolve BW_SESSION from process environment or mcp_chrome_cdp/.env."""
    bw_session = os.getenv("BW_SESSION", "").strip()
    if bw_session:
        return bw_session
    if env_path.exists():
        for line in env_path.read_text(encoding="utf-8", errors="ignore").splitlines():
            stripped = line.strip()
            if stripped.startswith("BW_SESSION="):
                return stripped.split("=", 1)[1].strip().strip('"').strip("'")
    return ""


def _bw_env() -> tuple[str, dict[str, str]]:
    bw_exe = shutil.which("bw")
    if not bw_exe:
        raise RuntimeError("Bitwarden CLI ('bw') is not installed. Install with: winget install Bitwarden.CLI")
    bw_session = resolve_bw_session()
    if not bw_session:
        raise RuntimeError("BW_SESSION is not set. Run 'bw unlock --raw' and save BW_SESSION in mcp_chrome_cdp/.env.")
    return bw_exe, {**os.environ, "BW_SESSION": bw_session}


def _run_bw(args: list[str], input_text: str | None = None) -> str:
    bw_exe, env = _bw_env()
    proc = subprocess.run(
        [bw_exe, *args],
        input=input_text,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=env,
        timeout=20,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"Bitwarden CLI failed ({' '.join(args)}): {proc.stderr.strip() or proc.stdout.strip()}")
    return proc.stdout.strip()


def clear_vault_cache(item_query: str | None = None) -> None:
    """Invalidate the in-memory Bitwarden item cache (all items or a specific query)."""
    if item_query is None:
        _vault_item_cache.clear()
    else:
        _vault_item_cache.pop(item_query.strip().lower(), None)


def _vault_find_item(item_query: str, *, use_cache: bool = True, ttl_s: float = _VAULT_CACHE_TTL_S) -> dict[str, Any]:
    """Fetch a Bitwarden item dict, reusing an in-memory TTL cache when valid."""
    key = item_query.strip().lower()
    now = time.monotonic()
    if use_cache and ttl_s > 0 and key in _vault_item_cache:
        expires_at, cached_item = _vault_item_cache[key]
        if now < expires_at:
            return cached_item

    raw = _run_bw(["list", "items", "--search", item_query])
    items = json.loads(raw or "[]")
    if not items:
        raise LookupError(f"No Bitwarden vault item matched {item_query!r}.")

    item = items[0]
    if use_cache and ttl_s > 0:
        _vault_item_cache[key] = (now + ttl_s, item)
    return item


def vault_get_secret(
    item_query: str,
    field: str = "password",
    *,
    use_cache: bool = True,
    ttl_s: float = _VAULT_CACHE_TTL_S,
) -> tuple[str, str]:
    """Fetch (item_name, secret_value) from Bitwarden for 'username', 'password', or 'totp'."""
    item = _vault_find_item(item_query, use_cache=use_cache, ttl_s=ttl_s)
    name = str(item.get("name") or item_query)
    norm_field = field.strip().lower()
    if norm_field == "totp":
        # Never cache OTP tokens; reuse only item['id'] lookup.
        code = _run_bw(["get", "totp", str(item["id"])])
        if not code:
            raise LookupError(f"Bitwarden item {name!r} has no TOTP configured.")
        return name, code

    login = item.get("login") or {}
    secret = login.get("username") if norm_field == "username" else login.get("password")
    if not secret:
        raise LookupError(f"Bitwarden item {name!r} has no {field!r}.")
    return name, str(secret)


def vault_manage(
    action: str,
    item_query: str,
    username: str = "",
    url: str = "",
    length: int = 24,
) -> dict[str, Any]:
    """Generate/save passwords or retrieve TOTP in-memory without exposing passwords to the LLM."""
    act = action.strip().lower()
    if act == "get_totp":
        name, code = vault_get_secret(item_query, field="totp")
        return {"status": "ok", "item_name": name, "code": code}

    if act != "generate_and_save":
        raise ValueError(f"Unsupported vault action {action!r}. Use 'generate_and_save' or 'get_totp'.")

    new_pw = _run_bw(["generate", "-ulns", "--length", str(max(12, min(64, int(length))))])
    raw = _run_bw(["list", "items", "--search", item_query])
    items = json.loads(raw or "[]")

    if items:
        item = items[0]
        login = item.setdefault("login", {})
        login["password"] = new_pw
        if username:
            login["username"] = username
        if url:
            login["uris"] = [{"match": None, "uri": url}]
        encoded = _run_bw(["encode"], input_text=json.dumps(item))
        _run_bw(["edit", "item", str(item["id"])], input_text=encoded)
        clear_vault_cache()
        return {"status": "updated", "item_name": item.get("name", item_query), "length": len(new_pw)}

    tpl = json.loads(_run_bw(["get", "template", "item"]))
    login_tpl = json.loads(_run_bw(["get", "template", "item.login"]))
    login_tpl["username"] = username or item_query
    login_tpl["password"] = new_pw
    login_tpl["uris"] = [{"match": None, "uri": url}] if url else []
    tpl["name"] = item_query
    tpl["type"] = 1
    tpl["login"] = login_tpl
    encoded = _run_bw(["encode"], input_text=json.dumps(tpl))
    created = json.loads(_run_bw(["create", "item"], input_text=encoded))
    clear_vault_cache()
    return {"status": "created", "item_name": created.get("name", item_query), "length": len(new_pw)}


def extract_verification_code(text: str, sender_hint: str = "") -> str | None:
    """Extract the most likely 4-8 digit verification code from SMS text."""
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    scoped = "\n".join(lines)
    if sender_hint:
        hint_lower = sender_hint.lower()
        matching_blocks: list[str] = []
        for idx, ln in enumerate(lines):
            if hint_lower in ln.lower():
                window = " ".join(lines[idx : min(len(lines), idx + 3)])
                matching_blocks.append(window)
        if matching_blocks:
            scoped = "\n".join(matching_blocks)

    m_explicit = _CODE_ANY_RE.search(scoped)
    if m_explicit:
        return m_explicit.group(1)
    m_six = _CODE_6_RE.search(scoped)
    if m_six:
        return m_six.group(1)
    return None


def _read_sms_adb(sender_hint: str = "", ignore_codes: set[str] | None = None) -> str | None:
    """Query latest SMS inbox messages via physical Android ADB."""
    adb_exe = shutil.which("adb")
    if not adb_exe:
        return None
    proc = subprocess.run(
        [adb_exe, "shell", "content", "query", "--uri", "content://sms/inbox", "--projection", "address,body,date"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=8,
    )
    if proc.returncode != 0 or not proc.stdout.strip():
        return None
    rows = proc.stdout.strip().splitlines()[:15]
    ignored = ignore_codes or set()
    for row in rows:
        if sender_hint and sender_hint.lower() not in row.lower():
            continue
        code = extract_verification_code(row, sender_hint=sender_hint)
        if code and code not in ignored:
            return code
    fallback = extract_verification_code("\n".join(rows), sender_hint=sender_hint)
    return fallback if (fallback and fallback not in ignored) else None


async def _read_sms_google_messages(
    manager: Any,
    sender_hint: str = "",
    ignore_codes: set[str] | None = None,
) -> str | None:
    """Inspect open Google Messages for Web tab(s) for a recent verification code."""
    if manager is None:
        return None
    ignored = ignore_codes or set()
    for page in manager._all_pages():
        if "messages.google.com/web" in (page.url or ""):
            try:
                text = await page.evaluate("() => document.body ? document.body.innerText : ''")
            except Exception:
                continue
            code = extract_verification_code(text, sender_hint=sender_hint)
            if code and code not in ignored:
                return code
    return None


async def read_sms_code(
    manager: Any = None,
    source: str = "auto",
    sender_hint: str = "Google",
    timeout_s: int = 20,
    ignore_codes: list[str] | None = None,
) -> dict[str, Any]:
    """Poll physical Android ADB and/or Google Messages for Web for a verification SMS code."""
    src = source.strip().lower()
    ignored = set(ignore_codes or [])
    deadline = asyncio.get_running_loop().time() + max(1, timeout_s)
    while asyncio.get_running_loop().time() <= deadline:
        if src in {"auto", "adb"}:
            code = await asyncio.to_thread(_read_sms_adb, sender_hint, ignored)
            if code:
                return {"ok": True, "source": "adb", "code": code}
        if src in {"auto", "google_messages", "messages"}:
            code = await _read_sms_google_messages(manager, sender_hint=sender_hint, ignore_codes=ignored)
            if code:
                return {"ok": True, "source": "google_messages", "code": code}
        await asyncio.sleep(1.5)

    return {"ok": False, "source": src, "error": f"No verification code matching {sender_hint!r} found within {timeout_s}s."}


async def detect_human_gate(page: Page) -> str | None:
    """Return a gate label if the current page requires human intervention, else None."""
    url = (page.url or "").lower()
    if "challenge/dp" in url:
        return "DEVICE_PROMPT"
    if "challenge/ipp" in url:
        return "SMS_CHALLENGE"
    try:
        snippet = await page.evaluate("() => (document.body ? document.body.innerText : '').slice(0, 2500)")
    except Exception:
        snippet = ""
    for label, pattern in _GATE_PATTERNS:
        if pattern.search(snippet):
            return label
    return None


_FEEDBACK_JS = """(sel) => {
  const out = [];
  const seen = new Set();
  const strongRe = /^(alert|status)$/i;
  const isStrong = (el) => {
    const role = el.getAttribute('role') || '';
    if (strongRe.test(role)) return true;
    if (el.getAttribute('aria-invalid') === 'true') return true;
    if (el.hasAttribute('data-sonner-toast')) return true;
    const cls = (typeof el.className === 'string' ? el.className : '') || '';
    return /(flash-error|input-row--invalid|invalid-feedback|Toastify__toast)/i.test(cls);
  };
  const visitRoot = (root) => {
    if (!root || !root.querySelectorAll) return;
    let els = [];
    try { els = root.querySelectorAll(sel); } catch (_) { return; }
    for (const el of els) {
      const style = window.getComputedStyle ? window.getComputedStyle(el) : null;
      if (style && (style.display === 'none' || style.visibility === 'hidden' || style.opacity === '0')) continue;
      const rect = el.getBoundingClientRect ? el.getBoundingClientRect() : null;
      if (rect && (rect.width === 0 || rect.height === 0)) continue;
      const txt = (el.innerText || el.textContent || '').replace(/\\s+/g, ' ').trim();
      if (!txt || txt.length > 400 || seen.has(txt)) continue;
      seen.add(txt);
      out.push({ text: txt, strong: isStrong(el) });
    }
    for (const host of root.querySelectorAll('*')) {
      if (host.shadowRoot) visitRoot(host.shadowRoot);
    }
  };
  visitRoot(document);
  return out;
}"""


async def collect_page_feedback(
    page: Page,
    *,
    custom_css: str = "",
    ocr_fallback: bool = True,
    max_items: int = 6,
    max_chars: int = 180,
) -> list[str]:
    """Deterministically collect visible error/toast/alert feedback from DOM, Shadow DOM, or dks.exe OCR."""
    sel = f"{_FEEDBACK_SELECTORS}, {custom_css}" if custom_css.strip() else _FEEDBACK_SELECTORS
    raw_frames = getattr(page, "frames", None)
    scopes: list[Any] = raw_frames if isinstance(raw_frames, list) and len(raw_frames) > 0 else [page]

    hits: list[str] = []
    seen: set[str] = set()
    for scope in scopes:
        if scope is not page and _is_frame_detached(scope):
            continue
        try:
            items = await scope.evaluate(_FEEDBACK_JS, sel)
        except Exception:
            continue
        if not isinstance(items, list):
            continue
        for item in items:
            if not isinstance(item, dict):
                continue
            txt = re.sub(r"\s+", " ", str(item.get("text") or "")).strip()
            if not txt:
                continue
            if not item.get("strong") and not _FEEDBACK_KEYWORDS_RE.search(txt):
                continue
            trimmed = txt[:max_chars]
            key = trimmed.lower()
            if key in seen:
                continue
            seen.add(key)
            hits.append(trimmed)
            if len(hits) >= max_items:
                return hits

    if not hits and ocr_fallback:
        try:
            ocr_res = await capture_screen_ocr_matches(
                page,
                query=_FEEDBACK_OCR_QUERY,
                kind="Text",
                use_browser_screenshot=True,
            )
            for row in ocr_res.get("matches", []):
                txt = re.sub(r"\s+", " ", str(row.get("text") or "")).strip()
                if not txt or not _FEEDBACK_KEYWORDS_RE.search(txt):
                    continue
                tagged = f"[ocr] {txt[: max(20, max_chars - 6)]}"
                key = tagged.lower()
                if key in seen:
                    continue
                seen.add(key)
                hits.append(tagged)
                if len(hits) >= max_items:
                    break
        except Exception:
            pass

    return hits


def _locate_in_scope(scope: Any, target: dict[str, Any]) -> Locator:
    """Resolve a target descriptor into a Playwright Locator within a Page or Frame scope."""
    if "index" in target or "element_index" in target or "ref" in target:
        raw_ref = target.get("index", target.get("element_index", target.get("ref")))
        _, el_idx = parse_element_ref(raw_ref)
        loc = scope.locator(f'[data-mcp-idx="{el_idx}"]')
    elif "css" in target:
        loc = scope.locator(str(target["css"]))
    elif "role" in target:
        loc = scope.get_by_role(str(target["role"]), name=target.get("name"))
    elif "aria" in target:
        loc = scope.locator(f'[aria-label*="{target["aria"]}"]')
    elif "label" in target:
        loc = scope.get_by_label(str(target["label"]), exact=bool(target.get("exact", False)))
    elif "placeholder" in target:
        loc = scope.get_by_placeholder(str(target["placeholder"]), exact=bool(target.get("exact", False)))
    elif "text" in target:
        loc = scope.get_by_text(str(target["text"]), exact=bool(target.get("exact", False)))
    else:
        raise ValueError(f"Unsupported target selector: {target!r}")

    if target.get("visible"):
        loc = loc.locator("visible=true")
    return loc


def locate_target(page: Page, target: dict[str, Any]) -> Locator:
    """Resolve a flexible target descriptor into a Playwright Locator."""
    return _locate_in_scope(page, target)


def _is_frame_detached(frame: Any) -> bool:
    fn = getattr(frame, "is_detached", None)
    if callable(fn):
        try:
            return bool(fn())
        except Exception:
            return False
    return False


async def resolve_locator(page: Page, target: dict[str, Any], wait_ms: int = 1500) -> Locator:
    """Resolve a target across main page and cross-origin child frames via Playwright CDP."""
    raw_frames = getattr(page, "frames", None)
    frames = raw_frames if isinstance(raw_frames, list) and len(raw_frames) > 0 else []

    if "index" in target or "element_index" in target or "ref" in target:
        frame_idx, _ = parse_element_ref(target.get("index", target.get("element_index", target.get("ref"))))
        if frame_idx > 0 and frame_idx < len(frames):
            return _locate_in_scope(frames[frame_idx], target)

    if "frame_index" in target and target["frame_index"] is not None:
        f_idx = int(target["frame_index"])
        if 0 <= f_idx < len(frames):
            return _locate_in_scope(frames[f_idx], target)

    if target.get("frame_url"):
        needle = str(target["frame_url"]).lower()
        for frame in frames:
            if _is_frame_detached(frame):
                continue
            if needle in (getattr(frame, "url", "") or "").lower():
                return _locate_in_scope(frame, target)

    main_loc = _locate_in_scope(page, target)
    if not (target.get("all_frames", True) and len(frames) > 1):
        return main_loc

    budget_s = min(max(wait_ms, 0), 2000) / 1000.0
    loop = asyncio.get_running_loop()
    deadline = loop.time() + budget_s
    for tick in range(11):
        try:
            if await main_loc.count() > 0:
                return main_loc
        except Exception:
            pass
        for frame in frames[1:]:
            if _is_frame_detached(frame):
                continue
            cand = _locate_in_scope(frame, target)
            try:
                if await cand.count() > 0:
                    return cand
            except Exception:
                continue
        if wait_ms <= 0 or tick == 10 or loop.time() >= deadline:
            break
        await asyncio.sleep(min(0.15, max(0.01, deadline - loop.time())))

    return main_loc


def format_snapshot_item(
    item: dict[str, Any],
    frame_prefix: str = "",
    compact: bool = True,
) -> tuple[str, str, str]:
    """Format a DOM interactive element dict into (ref_id, line, signature)."""
    idx = int(item["i"])
    ref_id = f"{frame_prefix}{idx}"
    tag = str(item.get("t") or "").lower()
    role = str(item.get("r") or tag).lower()
    el_type = str(item.get("ty") or "").lower()
    text = str(item.get("tx") or "")
    if el_type == "password" and text:
        text = "***"
    label = str(item.get("lb") or "")
    aria = str(item.get("ar") or "")
    placeholder = str(item.get("ph") or "")
    name = str(item.get("nm") or "")
    ce = bool(item.get("ce", False))

    if compact:
        if tag == "input":
            kind = f"in:{el_type}" if el_type else "in"
        elif tag in _COMPACT_ROLE_MAP:
            kind = _COMPACT_ROLE_MAP[tag]
        elif role in _COMPACT_ROLE_MAP:
            kind = _COMPACT_ROLE_MAP[role]
        elif ce:
            kind = "ed"
        elif role and role != tag:
            kind = f"{tag}/{role}"
        else:
            kind = tag or role or "el"

        parts: list[str] = []
        seen: set[str] = set()
        if text:
            parts.append(json.dumps(text[:60]))
            seen.add(text)
        for key, val in (("lb", label), ("ar", aria), ("ph", placeholder)):
            if val and val not in seen:
                parts.append(f"{key}={json.dumps(val[:48])}")
                seen.add(val)
        if name and not aria and not text and name not in seen:
            parts.append(f"nm={name[:40]}")

        sig = kind + (" " + " ".join(parts) if parts else "")
        line = f"{ref_id}:{sig}"
        return ref_id, line, sig

    parts = []
    if text:
        parts.append(f"text={json.dumps(text[:80])}")
    if label and label != text:
        parts.append(f"label={json.dumps(label[:60])}")
    if aria and aria != text:
        parts.append(f"aria={json.dumps(aria[:60])}")
    if placeholder:
        parts.append(f"placeholder={json.dumps(placeholder[:60])}")
    if el_type:
        parts.append(f"type={el_type}")
    if name and not aria and not text:
        parts.append(f"name={name}")

    sig = f"<{tag}> role={role}" + (" " + " ".join(parts) if parts else "")
    line = f"[{ref_id}] {sig}"
    return ref_id, line, sig


def diff_snapshot_lines(
    prev_map: dict[str, str] | None,
    current_entries: list[tuple[str, str, str]],
) -> tuple[list[str], dict[str, str], dict[str, int]]:
    """Compute incremental +added / ~changed snapshot lines against prev_map."""
    new_map = {ref_id: sig for ref_id, _, sig in current_entries}
    if prev_map is None:
        stats = {"added": len(current_entries), "changed": 0, "unchanged": 0, "removed": 0}
        return [line for _, line, _ in current_entries], new_map, stats

    out_lines: list[str] = []
    added = 0
    changed = 0
    unchanged = 0
    for ref_id, line, sig in current_entries:
        if ref_id not in prev_map:
            out_lines.append(f"+{line}")
            added += 1
        elif prev_map[ref_id] != sig:
            out_lines.append(f"~{line}")
            changed += 1
        else:
            unchanged += 1

    removed = len(set(prev_map.keys()) - set(new_map.keys()))
    stats = {"added": added, "changed": changed, "unchanged": unchanged, "removed": removed}
    return out_lines, new_map, stats


def read_png_width(png_path: Path) -> int | None:
    """Read PNG image width from its 24-byte header without external dependencies."""
    try:
        with png_path.open("rb") as fh:
            hdr = fh.read(24)
        if len(hdr) == 24 and hdr[:8] == b"\x89PNG\r\n\x1a\n" and hdr[12:16] == b"IHDR":
            width, _height = struct.unpack(">II", hdr[16:24])
            return int(width)
    except OSError:
        return None
    return None


async def get_window_metrics(page: Page) -> dict[str, float] | None:
    """Fetch browser window screen coordinates and viewport metrics via JS."""
    try:
        raw = await page.evaluate(
            """() => ({
                screenX: window.screenX || 0,
                screenY: window.screenY || 0,
                outerWidth: window.outerWidth || 0,
                outerHeight: window.outerHeight || 0,
                innerWidth: window.innerWidth || 0,
                innerHeight: window.innerHeight || 0,
                dpr: window.devicePixelRatio || 1
            })"""
        )
        return {k: float(v) for k, v in raw.items()}
    except Exception:
        return None


def parse_dks_tsv(
    tsv_text: str,
    *,
    kind: str = "Text",
    query: str = "",
    roi: list[int] | None = None,
    include_empty: bool = False,
    offset_xy: tuple[int, int] = (0, 0),
    scale: float = 1.0,
) -> tuple[list[dict[str, Any]], int, str]:
    """Parse dks.exe TSV output, filter by kind/ROI/query, and map viewport coords to screen click coords."""
    lines = [ln for ln in tsv_text.splitlines() if ln.strip()]
    if not lines:
        return [], 0, ""

    if lines[0].startswith("id\t"):
        raw_header = lines[0]
        data_lines = lines[1:]
    else:
        raw_header = "id\tx\ty\tw\th\tkind\tparent\tdepth\tverified\tconfidence\ttext\ttags"
        data_lines = lines

    total_raw = len(data_lines)
    norm_kind = (kind or "").strip()
    if norm_kind.lower() in {"", "all", "*"}:
        allowed_kinds: set[str] | None = None
    else:
        allowed_kinds = {k.strip().lower() for k in norm_kind.split(",") if k.strip()}

    roi_box: tuple[int, int, int, int] | None = None
    if roi is not None and len(roi) == 4:
        roi_box = (int(roi[0]), int(roi[1]), int(roi[2]), int(roi[3]))

    q_clean = query.strip()
    q_lower = q_clean.lower()
    or_clauses: list[list[str]] = []
    if q_clean:
        for clause in q_clean.split("|"):
            clause_terms = [t.lower() for t in re.split(r"\s+", clause.strip()) if t]
            if clause_terms:
                or_clauses.append(clause_terms)
    terms = [t for clause in or_clauses for t in clause]

    ox, oy = offset_xy
    s = scale if scale and scale > 0 else 1.0

    matches: list[dict[str, Any]] = []
    for raw_idx, row in enumerate(data_lines):
        cols = row.split("\t")
        if len(cols) < 12:
            cols.extend([""] * (12 - len(cols)))
        try:
            x = int(cols[1])
            y = int(cols[2])
            w = int(cols[3])
            h = int(cols[4])
        except ValueError:
            continue

        row_kind = cols[5].strip()
        parent = cols[6].strip()
        conf_str = cols[9].strip()
        text = cols[10].strip()
        tags = cols[11].strip()

        if allowed_kinds is not None and row_kind.lower() not in allowed_kinds:
            continue

        cx_raw = x + w / 2.0
        cy_raw = y + h / 2.0
        if roi_box is not None:
            rx, ry, rw, rh = roi_box
            if not (rx <= cx_raw <= rx + rw and ry <= cy_raw <= ry + rh):
                continue

        if not include_empty and not text and (row_kind.lower() == "text" or not tags):
            continue

        score = 0
        if or_clauses:
            hay = f"{text} {tags}".lower()
            clause_scores = [sum(1 for t in cl if t in hay) for cl in or_clauses if all(t in hay for t in cl)]
            if not clause_scores:
                continue
            score = max(clause_scores)
            if q_lower in hay:
                score += len(terms)

        try:
            conf = float(conf_str) if conf_str else 0.0
        except ValueError:
            conf = 0.0

        matches.append(
            {
                "score": score,
                "conf": conf,
                "raw_idx": raw_idx,
                "click_x": ox + round(cx_raw / s),
                "click_y": oy + round(cy_raw / s),
                "w": w,
                "h": h,
                "parent": parent,
                "text": text,
                "tags": tags,
                "raw_line": row,
            }
        )

    if terms:
        matches.sort(key=lambda m: (-m["score"], -m["conf"], m["raw_idx"]))

    return matches, total_raw, raw_header


def format_dks_matches(
    matches: list[dict[str, Any]],
    total_raw: int,
    raw_header: str,
    *,
    kind: str = "Text",
    query: str = "",
    max_rows: int = 80,
    compact: bool = True,
    offset_xy: tuple[int, int] = (0, 0),
    scale: float = 1.0,
) -> str:
    """Format parsed OCR match dicts into compact click tables or raw TSV lines."""
    if not matches:
        return f"No OCR rows matched (raw={total_raw}, kind={kind}, query={query!r})."

    ox, oy = offset_xy
    s = scale if scale and scale > 0 else 1.0
    limit = max(1, int(max_rows))
    emitted = matches[:limit]
    truncated = len(matches) - len(emitted)

    if compact:
        has_tags = any(m["tags"] for m in emitted)
        if ox or oy or s != 1.0:
            meta = f"# screen_origin=({ox},{oy}) scale={s:.2f} matched={len(matches)}/{total_raw}"
        else:
            meta = f"# matched={len(matches)}/{total_raw} kind={kind}"
        hdr = "click_x,click_y\twxh\tparent\ttext" + ("\ttags" if has_tags else "")
        out_rows = [meta, hdr]
        for m in emitted:
            line = f"{m['click_x']},{m['click_y']}\t{m['w']}x{m['h']}\t{m['parent']}\t{m['text']}"
            if has_tags:
                line += f"\t{m['tags']}"
            out_rows.append(line)
    else:
        out_rows = [raw_header, *(m["raw_line"] for m in emitted)]

    out = "\n".join(out_rows)
    if truncated > 0:
        out += f"\n...[{truncated} more rows truncated]"
    return out


def filter_dks_tsv(
    tsv_text: str,
    *,
    kind: str = "Text",
    query: str = "",
    roi: list[int] | None = None,
    include_empty: bool = False,
    max_rows: int = 80,
    compact: bool = True,
    offset_xy: tuple[int, int] = (0, 0),
    scale: float = 1.0,
) -> str:
    """Filter dks.exe TSV output by kind/ROI/query and translate viewport boxes to click coordinates."""
    if not [ln for ln in tsv_text.splitlines() if ln.strip()]:
        return "dks.exe returned no output."
    matches, total_raw, raw_header = parse_dks_tsv(
        tsv_text,
        kind=kind,
        query=query,
        roi=roi,
        include_empty=include_empty,
        offset_xy=offset_xy,
        scale=scale,
    )
    return format_dks_matches(
        matches,
        total_raw,
        raw_header,
        kind=kind,
        query=query,
        max_rows=max_rows,
        compact=compact,
        offset_xy=offset_xy,
        scale=scale,
    )


async def capture_screen_ocr_matches(
    page: Page | None,
    *,
    query: str = "",
    kind: str = "Text",
    roi: list[int] | None = None,
    include_empty: bool = False,
    with_packs: bool = False,
    use_browser_screenshot: bool = True,
    browser_window_only: bool = False,
    dks_exe: Path = DKS_EXE,
    tools_dir: Path = TOOLS_DIR,
) -> dict[str, Any]:
    """Capture desktop or browser viewport screenshot, execute dks.exe, and return parsed OCR hits."""
    if not dks_exe.exists():
        raise FileNotFoundError(f"dks.exe not found at {dks_exe}")
    if use_browser_screenshot and page is None:
        raise ValueError("use_browser_screenshot=True requires an active Page.")

    cmd = [str(dks_exe), "--format", "tsv", "--quiet"]
    if with_packs:
        packs_dir = tools_dir / "data" / "packs"
        if packs_dir.exists():
            cmd.extend(["--packs", str(packs_dir)])

    temp_png: Path | None = None
    origin_xy = (0, 0)
    scale = 1.0
    effective_roi = roi

    try:
        if use_browser_screenshot:
            assert page is not None
            metrics = await get_window_metrics(page)
            fd, tmp_name = tempfile.mkstemp(suffix=".png", prefix="dks_page_")
            os.close(fd)
            temp_png = Path(tmp_name)
            await page.screenshot(path=str(temp_png))
            cmd.extend(["--image", str(temp_png)])

            if metrics is not None:
                dpr = metrics["dpr"] or 1.0
                border = max(0.0, (metrics["outerWidth"] - metrics["innerWidth"]) / 2.0)
                top_chrome = max(0.0, (metrics["outerHeight"] - metrics["innerHeight"]) - border)
                origin_xy = (
                    round((metrics["screenX"] + border) * dpr),
                    round((metrics["screenY"] + top_chrome) * dpr),
                )
                png_w = read_png_width(temp_png)
                if png_w and metrics["innerWidth"] > 0:
                    scale = png_w / (metrics["innerWidth"] * dpr)
        elif browser_window_only and effective_roi is None and page is not None:
            metrics = await get_window_metrics(page)
            if metrics and metrics["outerWidth"] > 0:
                dpr = metrics["dpr"] or 1.0
                effective_roi = [
                    round(metrics["screenX"] * dpr),
                    round(metrics["screenY"] * dpr),
                    round(metrics["outerWidth"] * dpr),
                    round(metrics["outerHeight"] * dpr),
                ]

        proc = await asyncio.to_thread(
            subprocess.run,
            cmd,
            cwd=str(tools_dir),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=30,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"dks.exe failed (code {proc.returncode}): {proc.stderr.strip()}")

        matches, total_raw, raw_header = parse_dks_tsv(
            proc.stdout,
            kind=kind,
            query=query,
            roi=effective_roi,
            include_empty=include_empty,
            offset_xy=origin_xy,
            scale=scale,
        )
        return {
            "matches": matches,
            "total_raw": total_raw,
            "raw_header": raw_header,
            "origin_xy": origin_xy,
            "scale": scale,
            "stdout": proc.stdout,
        }
    finally:
        if temp_png and temp_png.exists():
            try:
                temp_png.unlink()
            except OSError:
                pass


class _MOUSEINPUT(ctypes.Structure):
    _fields_ = [
        ("dx", ctypes.c_long),
        ("dy", ctypes.c_long),
        ("mouseData", ctypes.c_uint32),
        ("dwFlags", ctypes.c_uint32),
        ("time", ctypes.c_uint32),
        ("dwExtraInfo", ctypes.c_size_t),
    ]


class _KEYBDINPUT(ctypes.Structure):
    _fields_ = [
        ("wVk", ctypes.c_uint16),
        ("wScan", ctypes.c_uint16),
        ("dwFlags", ctypes.c_uint32),
        ("time", ctypes.c_uint32),
        ("dwExtraInfo", ctypes.c_size_t),
    ]


class _HARDWAREINPUT(ctypes.Structure):
    _fields_ = [
        ("uMsg", ctypes.c_uint32),
        ("wParamL", ctypes.c_uint16),
        ("wParamH", ctypes.c_uint16),
    ]


class _INPUT_UNION(ctypes.Union):
    _fields_ = [
        ("mi", _MOUSEINPUT),
        ("ki", _KEYBDINPUT),
        ("hi", _HARDWAREINPUT),
    ]


class _WIN32_INPUT(ctypes.Structure):
    _anonymous_ = ("_u",)
    _fields_ = [("type", ctypes.c_uint32), ("_u", _INPUT_UNION)]


def _win32_input_sizeof() -> int:
    """Return byte size of the Win32 INPUT union struct (expected 40 on x64, 28 on x86)."""
    return ctypes.sizeof(_WIN32_INPUT)


async def win32_screen_click(x: int, y: int, button: str = "left", double_click: bool = False) -> str:
    """Click at desktop coordinates (x, y) using Win32 user32."""
    if os.name != "nt":
        return "screen_click is only supported on Windows."

    user32 = ctypes.windll.user32  # type: ignore[attr-defined]
    try:
        user32.SetProcessDPIAware()
    except Exception:
        pass

    user32.SetCursorPos(int(x), int(y))
    await asyncio.sleep(0.05)

    if button.lower() == "right":
        down_flag, up_flag = 0x0008, 0x0010  # MOUSEEVENTF_RIGHTDOWN / UP
    else:
        down_flag, up_flag = 0x0002, 0x0004  # MOUSEEVENTF_LEFTDOWN / UP

    clicks = 2 if double_click else 1
    for _ in range(clicks):
        user32.mouse_event(down_flag, 0, 0, 0, 0)
        user32.mouse_event(up_flag, 0, 0, 0, 0)
        if double_click:
            await asyncio.sleep(0.06)

    return f"Clicked screen ({x}, {y}) button={button} double_click={double_click}"


async def win32_screen_type(text: str, select_all_first: bool = False, press_enter: bool = False) -> str:
    """Type Unicode text at current OS cursor focus using Win32 SendInput."""
    if os.name != "nt":
        return "screen_type is only supported on Windows."

    user32 = ctypes.windll.user32  # type: ignore[attr-defined]
    input_size = ctypes.sizeof(_WIN32_INPUT)

    def _send_vk(vk: int, flags: int = 0) -> None:
        inp = _WIN32_INPUT(type=1, ki=_KEYBDINPUT(wVk=vk, wScan=0, dwFlags=flags, time=0, dwExtraInfo=0))
        user32.SendInput(1, ctypes.byref(inp), input_size)

    def _send_char(ch: str) -> None:
        code = ord(ch)
        for fl in (0x0004, 0x0004 | 0x0002):  # KEYEVENTF_UNICODE, KEYUP
            inp = _WIN32_INPUT(type=1, ki=_KEYBDINPUT(wVk=0, wScan=code, dwFlags=fl, time=0, dwExtraInfo=0))
            user32.SendInput(1, ctypes.byref(inp), input_size)

    if select_all_first:
        _send_vk(0x11)  # Ctrl down
        _send_vk(0x41)  # A down
        _send_vk(0x41, 2)  # A up
        _send_vk(0x11, 2)  # Ctrl up
        await asyncio.sleep(0.05)
        _send_vk(0x08)  # Backspace down
        _send_vk(0x08, 2)
        await asyncio.sleep(0.05)

    for ch in text:
        _send_char(ch)
        await asyncio.sleep(0.01)

    if press_enter:
        _send_vk(0x0D)
        _send_vk(0x0D, 2)

    return f"Typed {len(text)} char(s) via Win32 SendInput (select_all_first={select_all_first}, press_enter={press_enter})."


def _step_target_desc(step: dict[str, Any], *, default_all_frames: bool = True) -> dict[str, Any]:
    if "target" in step and isinstance(step["target"], dict):
        desc = dict(step["target"])
    else:
        desc = {
            k: step[k]
            for k in ("css", "text", "aria", "role", "label", "placeholder", "frame_index", "frame_url", "visible")
            if k in step
        }
    if not desc:
        raise ValueError(f"Step requires a target selector ('target', 'css', or 'text'): {step!r}")
    desc.setdefault("all_frames", step.get("all_frames", default_all_frames))
    return desc


async def _exec_single_step(page: Page, step: dict[str, Any], manager: Any) -> dict[str, Any]:
    op = str(step.get("op", "")).strip().lower()
    timeout_ms = int(step.get("timeout_ms", 6000))
    frame_wait_ms = min(timeout_ms, 1500)

    if op == "goto":
        await page.goto(str(step["url"]), wait_until="domcontentloaded", timeout=max(timeout_ms, 20000))
        return {"op": op, "ok": True, "url": page.url}

    if op == "click":
        loc = (await resolve_locator(page, step["target"], wait_ms=frame_wait_ms)).first
        await loc.scroll_into_view_if_needed(timeout=timeout_ms)
        try:
            await loc.click(timeout=timeout_ms)
        except Exception:
            await loc.click(force=True, timeout=timeout_ms)
        return {"op": op, "ok": True, "url": page.url}

    if op == "select_combobox":
        loc = (await resolve_locator(page, step["target"], wait_ms=frame_wait_ms)).first
        query_val = str(step["text"])
        option_text = str(step.get("option", query_val))
        opt_wait_ms = min(timeout_ms, 3000)

        await loc.scroll_into_view_if_needed(timeout=timeout_ms)
        await loc.click(timeout=timeout_ms)
        try:
            await loc.fill(query_val, timeout=timeout_ms)
        except Exception:
            await page.keyboard.type(query_val)

        opt_escaped = option_text.replace("'", "\\'")
        exact_opt = page.locator(f"[role='option']:visible:has-text('{opt_escaped}')").first
        any_opt = page.locator("[role='option']:visible").first

        clicked = False
        try:
            await exact_opt.wait_for(state="visible", timeout=opt_wait_ms)
            await exact_opt.click(timeout=timeout_ms)
            clicked = True
        except Exception:
            try:
                await any_opt.wait_for(state="visible", timeout=min(opt_wait_ms, 1000))
                await any_opt.click(timeout=timeout_ms)
                clicked = True
            except Exception:
                await loc.press("Enter")

        return {"op": op, "ok": True, "selected": option_text, "clicked_option": clicked}

    if op == "fill":
        loc = (await resolve_locator(page, step["target"], wait_ms=frame_wait_ms)).first
        if "text" in step:
            val = str(step["text"])
        elif "value" in step:
            val = str(step["value"])
        else:
            raise KeyError("text")
        try:
            await loc.scroll_into_view_if_needed(timeout=timeout_ms)
        except Exception:
            pass
        try:
            await loc.fill(val, timeout=timeout_ms)
        except Exception:
            try:
                await loc.fill(val, force=True, timeout=timeout_ms)
            except Exception:
                await loc.click(timeout=timeout_ms)
                await page.keyboard.type(val)
        if step.get("press_enter"):
            await loc.press("Enter")
        return {"op": op, "ok": True}

    if op == "press":
        if "key" in step:
            key = str(step["key"])
        elif "value" in step:
            key = str(step["value"])
        else:
            raise KeyError("key")
        await page.keyboard.press(key)
        return {"op": op, "ok": True}

    if op == "wait":
        if "url_contains" in step:
            frag = str(step["url_contains"])
            await page.wait_for_url(lambda u: frag in u, timeout=timeout_ms)
        elif "url_not_contains" in step:
            frag = str(step["url_not_contains"])
            await page.wait_for_url(lambda u: frag not in u, timeout=timeout_ms)
        elif "target" in step:
            loc = (await resolve_locator(page, step["target"], wait_ms=frame_wait_ms)).first
            await loc.wait_for(state=str(step.get("state", "visible")), timeout=timeout_ms)
        elif "text" in step:
            if step.get("all_frames"):
                loc = (await resolve_locator(page, {"text": step["text"], "all_frames": True}, wait_ms=frame_wait_ms)).first
            else:
                loc = page.get_by_text(str(step["text"])).first
            await loc.wait_for(state="visible", timeout=timeout_ms)
        elif "css" in step:
            if step.get("all_frames"):
                loc = (await resolve_locator(page, {"css": step["css"], "all_frames": True}, wait_ms=frame_wait_ms)).first
            else:
                loc = page.locator(str(step["css"])).first
            await loc.wait_for(state="visible", timeout=timeout_ms)
        else:
            await asyncio.sleep(float(step.get("ms", 500)) / 1000.0)
        return {"op": op, "ok": True, "url": page.url}

    if op == "wait_hidden":
        target_desc = _step_target_desc(step, default_all_frames=True)
        loc = (await resolve_locator(page, target_desc, wait_ms=0)).first
        await loc.wait_for(state="hidden", timeout=timeout_ms)
        return {"op": op, "ok": True}

    if op == "wait_response":
        url_sub = str(step.get("url_contains", "")).lower()
        url_rx = re.compile(str(step["url_regex"]), re.I) if step.get("url_regex") else None
        req_method = str(step["method"]).upper() if step.get("method") else None
        exact_status = int(step["status"]) if step.get("status") is not None else None
        require_ok = bool(step.get("status_ok", True))

        def _match(resp: Any) -> bool:
            resp_url = getattr(resp, "url", "") or ""
            if url_sub and url_sub not in resp_url.lower():
                return False
            if url_rx is not None and not url_rx.search(resp_url):
                return False
            if req_method is not None:
                req = getattr(resp, "request", None)
                actual_method = (getattr(req, "method", "") or "").upper()
                if actual_method != req_method:
                    return False
            resp_status = int(getattr(resp, "status", 0))
            if exact_status is not None:
                return resp_status == exact_status
            if require_ok:
                return 200 <= resp_status < 400
            return True

        if "action" in step and isinstance(step["action"], dict):
            async with page.expect_response(_match, timeout=timeout_ms) as resp_info:
                await _exec_single_step(page, step["action"], manager=manager)
            resp = await resp_info.value
        else:
            resp = await page.wait_for_event("response", predicate=_match, timeout=timeout_ms)
        return {
            "op": op,
            "ok": True,
            "status": int(getattr(resp, "status", 0)),
            "url": trim_url(getattr(resp, "url", "") or ""),
        }

    if op == "screen_click":
        cx = int(step["x"])
        cy = int(step["y"])
        await win32_screen_click(
            cx,
            cy,
            button=str(step.get("button", "left")),
            double_click=bool(step.get("double_click", False)),
        )
        return {"op": op, "ok": True, "x": cx, "y": cy}

    if op == "screen_click_text":
        q_str = str(step["query"])
        use_ss = bool(step.get("use_browser_screenshot", True))
        if use_ss and step.get("focus", False):
            try:
                await page.bring_to_front()
            except Exception:
                pass
        ocr_res = await capture_screen_ocr_matches(
            page,
            query=q_str,
            kind=str(step.get("kind", "Text")),
            roi=step.get("roi"),
            include_empty=bool(step.get("include_empty", False)),
            with_packs=bool(step.get("with_packs", False)),
            use_browser_screenshot=use_ss,
            browser_window_only=bool(step.get("browser_window_only", False)),
        )
        matches = ocr_res["matches"]
        m_idx = int(step.get("match_index", 0))
        if m_idx < 0 or m_idx >= len(matches):
            raise LookupError(f"OCR text not found for query={q_str!r} (matches={len(matches)})")
        hit = matches[m_idx]
        cx = int(hit["click_x"]) + int(step.get("offset_x", 0))
        cy = int(hit["click_y"]) + int(step.get("offset_y", 0))
        await win32_screen_click(
            cx,
            cy,
            button=str(step.get("button", "left")),
            double_click=bool(step.get("double_click", False)),
        )
        return {"op": op, "ok": True, "x": cx, "y": cy, "text": hit["text"]}

    if op == "screen_type":
        txt = str(step["text"])
        await win32_screen_type(
            txt,
            select_all_first=bool(step.get("select_all_first", False)),
            press_enter=bool(step.get("press_enter", False)),
        )
        return {"op": op, "ok": True, "chars": len(txt)}

    if op == "vault_fill":
        name, secret = await asyncio.to_thread(vault_get_secret, str(step["item"]), str(step.get("field", "password")))
        loc = (await resolve_locator(page, step["target"], wait_ms=frame_wait_ms)).first
        await loc.scroll_into_view_if_needed(timeout=timeout_ms)
        await loc.fill(secret, timeout=timeout_ms)
        if step.get("press_enter"):
            await loc.press("Enter")
        return {"op": op, "ok": True, "item": name, "field": step.get("field", "password")}

    if op == "read_sms":
        res = await read_sms_code(
            manager=manager,
            source=str(step.get("source", "auto")),
            sender_hint=str(step.get("sender_hint", "Google")),
            timeout_s=int(step.get("timeout_s", 20)),
            ignore_codes=step.get("ignore_codes"),
        )
        if not res.get("ok"):
            raise RuntimeError(res.get("error", "SMS code not found"))
        if "target" in step:
            loc = (await resolve_locator(page, step["target"], wait_ms=frame_wait_ms)).first
            await loc.fill(str(res["code"]), timeout=timeout_ms)
            if step.get("press_enter"):
                await loc.press("Enter")
        return {"op": op, "ok": True, "source": res["source"], "code": res["code"]}

    if op == "check_gate":
        gate = await detect_human_gate(page)
        if gate:
            return {"op": op, "ok": True, "gate": gate, "url": page.url}
        return {"op": op, "ok": True, "gate": None, "url": page.url}

    if op == "upload":
        raw_path = Path(str(step["path"])).resolve()
        max_kb = int(step.get("max_kb", 950))
        file_path = str(raw_path)
        temp_upload: Path | None = None
        if max_kb > 0 and raw_path.exists() and raw_path.stat().st_size > max_kb * 1024:
            from PIL import Image

            im = Image.open(raw_path).convert("RGB")
            im.thumbnail((1024, 1024))
            fd, tmp_name = tempfile.mkstemp(suffix=".jpg", prefix="cdp_upload_")
            os.close(fd)
            temp_upload = Path(tmp_name)
            im.save(temp_upload, "JPEG", quality=86, optimize=True)
            file_path = str(temp_upload)
        try:
            loc = (await resolve_locator(page, step["target"], wait_ms=frame_wait_ms)).first
            tag = await loc.evaluate("el => el.tagName ? el.tagName.toLowerCase() : ''")
            if tag == "input":
                await loc.set_input_files(file_path, timeout=timeout_ms)
            else:
                async with page.expect_file_chooser(timeout=timeout_ms) as fc_info:
                    await loc.click(timeout=timeout_ms)
                fc = await fc_info.value
                await fc.set_files(file_path)
        finally:
            if temp_upload and temp_upload.exists():
                try:
                    temp_upload.unlink()
                except OSError:
                    pass
        return {"op": op, "ok": True, "path": file_path}

    if op == "assert_no_error":
        custom_css = str(step.get("css", ""))
        ocr_fb = bool(step.get("ocr_fallback", True))
        visible_errs = await collect_page_feedback(page, custom_css=custom_css, ocr_fallback=ocr_fb)
        if visible_errs:
            raise AssertionError(f"Page error banner detected: {visible_errs}")
        return {"op": op, "ok": True}

    if op in {"collect_feedback", "scan_errors"}:
        custom_css = str(step.get("css", ""))
        ocr_fb = bool(step.get("ocr_fallback", True))
        hits = await collect_page_feedback(page, custom_css=custom_css, ocr_fallback=ocr_fb)
        return {"op": op, "ok": True, "feedback": hits}

    if op == "extract":
        loc = (await resolve_locator(page, step["target"], wait_ms=frame_wait_ms)).first
        attr = str(step.get("attr", "innerText"))
        if attr == "innerText":
            val = await loc.inner_text(timeout=timeout_ms)
        elif attr == "outerHTML":
            val = await loc.evaluate("el => el.outerHTML")
        elif attr == "value":
            val = await loc.input_value(timeout=timeout_ms)
        else:
            val = await loc.get_attribute(attr, timeout=timeout_ms)
        max_chars = int(step.get("max_chars", 0))
        if max_chars > 0 and isinstance(val, str) and len(val) > max_chars:
            val = val[:max_chars]
        return {"op": op, "ok": True, "key": step.get("key", step.get("save_as", "value")), "value": val}

    raise ValueError(f"Unknown batch op: {op!r}")


async def run_batch_steps(
    page: Page,
    steps: list[dict[str, Any]],
    manager: Any = None,
    stop_on_error: bool = False,
    compact: bool = True,
    auto_scan_feedback: bool = True,
    _is_subcall: bool = False,
) -> dict[str, Any]:
    """Execute a list of step tokens (including try_any branches and repeat loops) locally."""
    results: list[dict[str, Any]] = []
    status = "DONE"
    steps_ok = 0
    extracted: dict[str, Any] = {}
    codes: list[str] = []
    matched_branches: dict[int, int] = {}
    loop_iters: dict[int, int] = {}
    errors: list[dict[str, Any]] = []
    initial_url = page.url

    def _is_submit_step(st: dict[str, Any]) -> bool:
        s_op = str(st.get("op", "")).strip().lower()
        if s_op in _SUBMIT_OPS:
            return True
        if s_op == "press" and str(st.get("key", st.get("value", ""))).strip().lower() == "enter":
            return True
        if s_op == "screen_type" and bool(st.get("press_enter", False)):
            return True
        return False

    had_submit_op = any(_is_submit_step(s) for s in steps)

    def _compact_terminal(
        term_status: str,
        *,
        gate: str | None = None,
        step_idx: int | None = None,
        failed_op: str | None = None,
        error: str | None = None,
    ) -> dict[str, Any]:
        payload: dict[str, Any] = {"status": term_status}
        if gate:
            payload["gate"] = gate
        if term_status == "HUMAN_GATE" and step_idx is not None:
            payload["step"] = step_idx
        elif step_idx is not None:
            payload["failed_step"] = step_idx
            if failed_op is not None:
                payload["failed_op"] = failed_op
        payload["steps_ok"] = steps_ok
        if error is not None:
            payload["error"] = error
        payload["final_url"] = trim_url(page.url)
        if extracted:
            payload["extracted"] = extracted
        if codes:
            payload["codes"] = codes
        if loop_iters:
            payload["loop_iters"] = loop_iters
        return payload

    for idx, step in enumerate(steps):
        op = str(step.get("op", "")).strip().lower()
        if op == "try_any":
            branches = step.get("branches") or []
            matched = None
            branch_errors: list[str] = []
            for b_idx, branch in enumerate(branches):
                b_res = await run_batch_steps(
                    page, branch, manager=manager, stop_on_error=True, compact=compact, auto_scan_feedback=False, _is_subcall=True
                )
                if b_res["status"] == "DONE":
                    matched = b_idx
                    steps_ok += 1
                    matched_branches[idx] = b_idx
                    if b_res.get("extracted"):
                        extracted.update(b_res["extracted"])
                    if b_res.get("codes"):
                        codes.extend(b_res["codes"])
                    if not compact:
                        results.append({"step": idx, "op": "try_any", "ok": True, "matched_branch": b_idx, "branch": b_res})
                    break
                branch_errors.append(f"branch[{b_idx}] ({b_res['status']}): {b_res.get('error', b_res.get('gate', 'failed'))}")
            if matched is None:
                err_msg = "; ".join(branch_errors)
                errors.append({"step": idx, "op": "try_any", "error": err_msg})
                if not compact:
                    results.append({"step": idx, "op": "try_any", "ok": False, "error": err_msg})
                if stop_on_error:
                    if compact:
                        return _compact_terminal("ERROR", step_idx=idx, failed_op="try_any", error=err_msg)
                    return {"status": "ERROR", "error": err_msg, "final_url": page.url, "results": results}
            continue

        if op in {"repeat", "while_exists"}:
            loop_steps = step.get("steps") or []
            max_iters = max(1, min(int(step.get("max_iters", 10)), 200))
            while_target = step.get("while_target") or step.get("target")
            stop_when_missing = bool(step.get("stop_when_missing", True))
            check_gate_each_iter = bool(step.get("check_gate_each_iter", True))
            delay_ms = int(step.get("delay_ms", 0))
            probe_ms = int(step.get("probe_ms", 400))

            iters_completed = 0
            stop_reason = "max_iters"
            loop_aborted = False

            for it in range(max_iters):
                if check_gate_each_iter:
                    gate = await detect_human_gate(page)
                    if gate:
                        loop_iters[idx] = iters_completed
                        if compact:
                            return _compact_terminal("HUMAN_GATE", gate=gate, step_idx=idx)
                        return {
                            "status": "HUMAN_GATE",
                            "gate": gate,
                            "loop_iters": loop_iters,
                            "final_url": page.url,
                            "results": results,
                        }

                if while_target:
                    probe = await resolve_locator(page, while_target, wait_ms=probe_ms)
                    if await probe.count() == 0:
                        stop_reason = "target_missing"
                        break

                iter_res = await run_batch_steps(
                    page,
                    loop_steps,
                    manager=manager,
                    stop_on_error=True,
                    compact=compact,
                    auto_scan_feedback=False,
                    _is_subcall=True,
                )
                if iter_res["status"] == "HUMAN_GATE":
                    loop_iters[idx] = iters_completed
                    if iter_res.get("extracted"):
                        extracted.update(iter_res["extracted"])
                    if iter_res.get("codes"):
                        codes.extend(iter_res["codes"])
                    if compact:
                        return _compact_terminal("HUMAN_GATE", gate=str(iter_res.get("gate") or "UNKNOWN"), step_idx=idx)
                    return {
                        "status": "HUMAN_GATE",
                        "gate": iter_res.get("gate"),
                        "loop_iters": loop_iters,
                        "final_url": page.url,
                        "results": results,
                    }

                if iter_res["status"] == "DONE":
                    iters_completed += 1
                    if iter_res.get("extracted"):
                        extracted.update(iter_res["extracted"])
                    if iter_res.get("codes"):
                        codes.extend(iter_res["codes"])
                    if delay_ms > 0 and it + 1 < max_iters:
                        await asyncio.sleep(delay_ms / 1000.0)
                    continue

                iter_err = str(iter_res.get("error") or "loop iteration failed")
                if stop_when_missing:
                    stop_reason = "exhausted"
                    break

                loop_iters[idx] = iters_completed
                errors.append({"step": idx, "op": op, "error": iter_err})
                if not compact:
                    results.append({"step": idx, "op": op, "ok": False, "iters": iters_completed, "error": iter_err})
                if stop_on_error:
                    if compact:
                        return _compact_terminal("ERROR", step_idx=idx, failed_op=op, error=iter_err)
                    return {
                        "status": "ERROR",
                        "error": iter_err,
                        "loop_iters": loop_iters,
                        "final_url": page.url,
                        "results": results,
                    }
                loop_aborted = True
                break

            if not loop_aborted:
                steps_ok += 1
                loop_iters[idx] = iters_completed
                if not compact:
                    results.append(
                        {"step": idx, "op": op, "ok": True, "iters": iters_completed, "stop_reason": stop_reason}
                    )
            continue

        try:
            res = await _exec_single_step(page, step, manager=manager)
            steps_ok += 1
            if op == "extract":
                extracted[str(res.get("key", "value"))] = res.get("value")
            elif op in {"collect_feedback", "scan_errors"} and res.get("feedback"):
                extracted["page_feedback"] = res["feedback"]
            elif op == "read_sms" and "code" in res:
                codes.append(str(res["code"]))
            if not compact:
                results.append({"step": idx, **res})
            if res.get("gate"):
                if compact:
                    return _compact_terminal("HUMAN_GATE", gate=str(res["gate"]), step_idx=idx)
                return {"status": "HUMAN_GATE", "gate": res["gate"], "final_url": page.url, "results": results}
        except Exception as exc:
            err = f"{type(exc).__name__}: {exc}"
            errors.append({"step": idx, "op": op, "error": err})
            if not compact:
                results.append({"step": idx, "op": op, "ok": False, "error": err})
            if stop_on_error:
                gate = await detect_human_gate(page)
                term_status = "HUMAN_GATE" if gate else "ERROR"
                if compact:
                    return _compact_terminal(term_status, gate=gate, step_idx=idx, failed_op=op, error=err)
                return {
                    "status": term_status,
                    "gate": gate,
                    "error": err,
                    "final_url": page.url,
                    "results": results,
                }

    page_feedback: list[str] = []
    if not _is_subcall and auto_scan_feedback and had_submit_op and page.url == initial_url:
        page_feedback = await collect_page_feedback(page, ocr_fallback=True)

    if compact:
        out: dict[str, Any] = {
            "status": status,
            "steps_ok": steps_ok,
            "final_url": trim_url(page.url),
        }
        if extracted:
            out["extracted"] = extracted
        if codes:
            out["codes"] = codes
        if page_feedback:
            out["page_feedback"] = page_feedback
        if matched_branches:
            out["matched_branches"] = matched_branches
        if loop_iters:
            out["loop_iters"] = loop_iters
        if errors:
            out["steps_failed"] = len(errors)
            out["errors"] = errors
        return out

    out_full: dict[str, Any] = {"status": status, "final_url": page.url, "results": results}
    if extracted:
        out_full["extracted"] = extracted
    if codes:
        out_full["codes"] = codes
    if page_feedback:
        out_full["page_feedback"] = page_feedback
    if loop_iters:
        out_full["loop_iters"] = loop_iters
    return out_full


def search_page_text(text: str, query: str, context_lines: int = 2, max_hits: int = 10) -> list[str]:
    """Return compact, high-signal snippets matching query terms instead of dumping full innerText."""
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    terms = [t.lower() for t in re.split(r"\s+", query.strip()) if t]
    if not terms:
        return lines[:max_hits]
    scored: list[tuple[int, int]] = []
    for idx, ln in enumerate(lines):
        low = ln.lower()
        score = sum(1 for t in terms if t in low)
        if score > 0:
            scored.append((score, idx))
    scored.sort(key=lambda pair: (-pair[0], pair[1]))
    seen_ranges: set[int] = set()
    snippets: list[str] = []
    for _score, idx in scored[:max_hits]:
        lo = max(0, idx - context_lines)
        hi = min(len(lines), idx + context_lines + 1)
        if idx in seen_ranges:
            continue
        for k in range(lo, hi):
            seen_ranges.add(k)
        snippets.append("\n".join(lines[lo:hi]))
    return snippets


async def run_batch_tabs(manager: Any, jobs: list[dict[str, Any]], compact: bool = True) -> list[dict[str, Any]]:
    """Run multiple tab batch jobs concurrently via asyncio.gather."""
    await manager.ensure_launched_and_connected()
    pages = manager._all_pages()

    async def _run_job(job: dict[str, Any]) -> dict[str, Any]:
        name = str(job.get("name", f"tab_{job.get('tab_index', 0)}"))
        tab_idx = int(job["tab_index"])
        if tab_idx < 0 or tab_idx >= len(pages):
            return {"name": name, "tab_index": tab_idx, "status": "ERROR", "error": f"Invalid tab_index {tab_idx}"}
        res = await run_batch_steps(
            pages[tab_idx],
            job.get("steps", []),
            manager=manager,
            stop_on_error=bool(job.get("stop_on_error", True)),
            compact=compact,
        )
        return {"name": name, "tab_index": tab_idx, **res}

    return await asyncio.gather(*[_run_job(j) for j in jobs])

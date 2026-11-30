"""Self-launching Chrome DevTools Protocol (CDP) MCP server."""

from __future__ import annotations

import asyncio
import os
import re
import shutil
import subprocess
import time
from pathlib import Path
from typing import Any

import requests
from mcp.server.mcpserver import MCPServer
from playwright.async_api import Browser, Page, Playwright, async_playwright

from batch_runner import (
    DKS_EXE,
    TOOLS_DIR,
    capture_screen_ocr_matches,
    diff_snapshot_lines,
    format_dks_matches,
    format_snapshot_item,
    parse_element_ref,
    read_sms_code,
    run_batch_steps,
    run_batch_tabs,
    search_page_text,
    trim_url,
    vault_get_secret,
    vault_manage,
    win32_screen_click,
    win32_screen_type,
)
from macros import expand_macro, list_macro_specs, list_macros, match_macros_for_url

CHROME_EXE = Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe")
SOURCE_USER_DATA = Path(
    os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\User Data")
)
CHROME_OPS_DIR = Path(r"C:\ChromeOps")
PROFILE_NAME = "Default"
CDP_PORT = 9222
CDP_URL = f"http://localhost:{CDP_PORT}"
CDP_VERSION_URL = f"{CDP_URL}/json/version"

mcp = MCPServer("chrome-cdp")


def _is_cdp_ready(timeout: float = 1.0) -> bool:
    """Return True if Chrome's CDP endpoint responds on localhost:9222."""
    try:
        resp = requests.get(CDP_VERSION_URL, timeout=timeout)
        return resp.status_code == 200
    except requests.RequestException:
        return False


def _bootstrap_chrome_ops() -> str:
    """Copy the user's Default Chrome profile into C:\\ChromeOps if not yet present."""
    target_profile = CHROME_OPS_DIR / PROFILE_NAME
    if (target_profile / "Preferences").exists():
        return "existing"

    source_profile = SOURCE_USER_DATA / PROFILE_NAME
    if not source_profile.exists():
        CHROME_OPS_DIR.mkdir(parents=True, exist_ok=True)
        return "fresh_empty"

    CHROME_OPS_DIR.mkdir(parents=True, exist_ok=True)
    local_state = SOURCE_USER_DATA / "Local State"
    if local_state.exists():
        try:
            shutil.copy2(local_state, CHROME_OPS_DIR / "Local State")
        except OSError:
            pass

    skip_dirs = {
        "Cache",
        "Code Cache",
        "GPUCache",
        "DawnGraphiteCache",
        "DawnWebGPUCache",
        "GrShaderCache",
        "ShaderCache",
        "CacheStorage",
        "ScriptCache",
        "Crashpad",
        "Lock",
        "SingletonLock",
        "SingletonCookie",
        "SingletonSocket",
    }

    def _ignore_dirs(_dir: str, names: list[str]) -> list[str]:
        return [n for n in names if n in skip_dirs or n.endswith(".tmp")]

    try:
        shutil.copytree(source_profile, target_profile, ignore=_ignore_dirs, dirs_exist_ok=True)
    except shutil.Error as exc:
        # Ignore transient non-critical file errors if Cookies & Preferences succeeded
        if not (target_profile / "Preferences").exists():
            raise RuntimeError(
                f"Failed copying Chrome profile from {source_profile} to {target_profile}. "
                "Close all Chrome windows for the first-time bootstrap and retry. "
                f"Details: {exc}"
            ) from exc

    return "bootstrapped"


def _spawn_chrome() -> None:
    """Launch Chrome with remote debugging enabled on C:\\ChromeOps."""
    if not CHROME_EXE.exists():
        raise FileNotFoundError(f"Chrome executable not found at {CHROME_EXE}")

    args = [
        str(CHROME_EXE),
        f"--remote-debugging-port={CDP_PORT}",
        f"--user-data-dir={CHROME_OPS_DIR}",
        f"--profile-directory={PROFILE_NAME}",
        "--no-first-run",
        "--no-default-browser-check",
    ]
    creation_flags = 0
    startupinfo = None
    if os.name == "nt":
        creation_flags = subprocess.DETACHED_PROCESS | subprocess.CREATE_NEW_PROCESS_GROUP
        startupinfo = subprocess.STARTUPINFO()
        startupinfo.dwFlags |= subprocess.STARTF_USESHOWWINDOW
        startupinfo.wShowWindow = 4  # SW_SHOWNOACTIVATE

    subprocess.Popen(
        args,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        creationflags=creation_flags,
        startupinfo=startupinfo,
    )


class ChromeCDPManager:
    """Manages Playwright CDP connection and active page state."""

    def __init__(self) -> None:
        self._playwright: Playwright | None = None
        self._browser: Browser | None = None
        self._active_page: Page | None = None
        self._snapshot_count: int = 0
        self._snapshot_cache: dict[int, dict[str, Any]] = {}
        self._lock = asyncio.Lock()

    async def ensure_launched_and_connected(self, timeout_s: float = 25.0) -> tuple[bool, str]:
        """Ensure Chrome is running on port 9222 and Playwright is connected."""
        async with self._lock:
            launched_now = False
            bootstrap_status = "already_running"

            if not _is_cdp_ready():
                bootstrap_status = _bootstrap_chrome_ops()
                _spawn_chrome()
                launched_now = True

                deadline = time.monotonic() + timeout_s
                while time.monotonic() < deadline:
                    if _is_cdp_ready(timeout=1.0):
                        break
                    await asyncio.sleep(0.4)
                else:
                    raise TimeoutError(
                        f"Chrome did not respond on {CDP_VERSION_URL} within {timeout_s}s."
                    )

            if self._playwright is None:
                self._playwright = await async_playwright().start()

            if self._browser is None or not self._browser.is_connected():
                self._browser = await self._playwright.chromium.connect_over_cdp(CDP_URL)
                self._active_page = None

            return launched_now, bootstrap_status

    def _all_pages(self) -> list[Page]:
        if not self._browser:
            return []
        pages: list[Page] = []
        for ctx in self._browser.contexts:
            for page in ctx.pages:
                if not page.is_closed():
                    pages.append(page)
        return pages

    async def get_active_page(self) -> Page:
        """Return the current active page, creating one if none exist."""
        await self.ensure_launched_and_connected()
        pages = self._all_pages()
        if self._active_page and not self._active_page.is_closed() and self._active_page in pages:
            return self._active_page

        if pages:
            # Prefer a non-devtools page
            for p in pages:
                if not p.url.startswith("devtools://"):
                    self._active_page = p
                    return p
            self._active_page = pages[0]
            return self._active_page

        assert self._browser is not None
        ctx = self._browser.contexts[0] if self._browser.contexts else await self._browser.new_context()
        self._active_page = await ctx.new_page()
        return self._active_page

    def set_active_page(self, page: Page) -> None:
        self._active_page = page

    async def get_page(self, tab_index: int | None = None) -> Page:
        """Return active page or switch to and return the page at tab_index."""
        if tab_index is None:
            return await self.get_active_page()
        await self.ensure_launched_and_connected()
        pages = self._all_pages()
        if tab_index < 0 or tab_index >= len(pages):
            raise IndexError(f"Invalid tab_index {tab_index}. Open tabs: 0..{max(0, len(pages) - 1)}")
        page = pages[tab_index]
        self.set_active_page(page)
        return page

    async def new_background_page(self, url: str = "about:blank") -> Page:
        """Open a new tab via CDP Target.createTarget(background=True) without stealing window focus."""
        await self.ensure_launched_and_connected()
        assert self._browser is not None
        ctx = self._browser.contexts[0] if self._browser.contexts else await self._browser.new_context()
        existing = next((p for p in ctx.pages if not p.is_closed()), None)
        if existing is not None:
            before = set(ctx.pages)
            cdp = await ctx.new_cdp_session(existing)
            try:
                await cdp.send("Target.createTarget", {"url": url or "about:blank", "background": True})
            finally:
                await cdp.detach()
            for _ in range(40):
                for p in ctx.pages:
                    if p not in before and not p.is_closed():
                        self._active_page = p
                        return p
                await asyncio.sleep(0.05)

        page = await ctx.new_page()
        if url and url != "about:blank":
            await page.goto(url, wait_until="domcontentloaded", timeout=30000)
        self._active_page = page
        return page


manager = ChromeCDPManager()


_SKIP_FRAME_HOSTS = (
    "doubleclick.net",
    "googlesyndication.com",
    "googleadservices.com",
)

_SNAPSHOT_JS = r"""
({ preserveExisting, maxItems }) => {
  const selector = [
    'button',
    'a[href]',
    'input',
    'textarea',
    'select',
    '[role="button"]',
    '[role="link"]',
    '[role="tab"]',
    '[role="menuitem"]',
    '[role="checkbox"]',
    '[role="switch"]',
    '[contenteditable="true"]'
  ].join(',');

  const collectRoots = (root, out = []) => {
    out.push(root);
    const all = root.querySelectorAll ? root.querySelectorAll('*') : [];
    for (const node of all) {
      if (node.shadowRoot) {
        const sig = ((node.tagName || '') + ' ' + (node.id || '') + ' ' + (typeof node.className === 'string' ? node.className : '')).toLowerCase();
        if (sig.includes('simplify') || sig.includes('grammarly') || sig.includes('lastpass')) continue;
        collectRoots(node.shadowRoot, out);
      }
    }
    return out;
  };

  const roots = collectRoots(document);
  let maxSeen = -1;
  if (!preserveExisting) {
    for (const r of roots) {
      r.querySelectorAll('[data-mcp-idx]').forEach(el => el.removeAttribute('data-mcp-idx'));
    }
    window.__mcpNextIdx = 0;
  } else {
    for (const r of roots) {
      r.querySelectorAll('[data-mcp-idx]').forEach(el => {
        const n = parseInt(el.getAttribute('data-mcp-idx'), 10);
        if (!Number.isNaN(n) && n > maxSeen) maxSeen = n;
      });
    }
    const cur = typeof window.__mcpNextIdx === 'number' ? window.__mcpNextIdx : 0;
    window.__mcpNextIdx = Math.max(cur, maxSeen + 1);
  }

  const seen = new Set();
  const candidates = [];
  for (const r of roots) {
    for (const el of r.querySelectorAll(selector)) {
      if (!seen.has(el)) {
        seen.add(el);
        candidates.push(el);
      }
    }
  }

  const results = [];
  const cap = Math.max(1, maxItems || 200);
  for (const el of candidates) {
    const style = window.getComputedStyle(el);
    if (style.display === 'none' || style.visibility === 'hidden' || parseFloat(style.opacity) === 0) {
      continue;
    }
    const rect = el.getBoundingClientRect();
    if (rect.width <= 0 || rect.height <= 0) {
      continue;
    }
    if (el.disabled) {
      continue;
    }

    let idxAttr = preserveExisting ? el.getAttribute('data-mcp-idx') : null;
    let idx = idxAttr !== null ? parseInt(idxAttr, 10) : NaN;
    if (Number.isNaN(idx)) {
      idx = window.__mcpNextIdx++;
      el.setAttribute('data-mcp-idx', String(idx));
    }

    const tag = el.tagName.toLowerCase();
    const role = el.getAttribute('role') || tag;
    const type = el.getAttribute('type') || '';
    const ariaLabel = el.getAttribute('aria-label') || '';
    const placeholder = el.getAttribute('placeholder') || '';
    const name = el.getAttribute('name') || '';
    const ce = el.getAttribute('contenteditable') === 'true';

    let labelText = '';
    if (el.id) {
      const rootNode = el.getRootNode ? el.getRootNode() : document;
      const lbl = (rootNode && rootNode.querySelector ? rootNode : document).querySelector(`label[for="${CSS.escape(el.id)}"]`);
      if (lbl) labelText = (lbl.innerText || '').replace(/\s+/g, ' ').trim();
    }
    if (!labelText) {
      const parentLbl = el.closest('label');
      if (parentLbl) labelText = (parentLbl.innerText || '').replace(/\s+/g, ' ').trim();
    }

    const isPassword = tag === 'input' && type.toLowerCase() === 'password';
    const rawText = isPassword
      ? (el.value ? '***' : '')
      : (el.innerText || el.value || '').replace(/\s+/g, ' ').trim();
    results.push({
      i: idx,
      t: tag,
      r: role,
      ty: type,
      tx: rawText.slice(0, 80),
      lb: labelText.slice(0, 60),
      ar: ariaLabel.slice(0, 60),
      ph: placeholder.slice(0, 60),
      nm: name,
      ce
    });
    if (results.length >= cap) break;
  }
  return results;
}
"""


async def _locate_ref(page: Page, element_index: int | str) -> tuple[Any | None, str | None]:
    """Resolve an element reference ('12', 12, or 'f1:4') across main frame or child frames."""
    try:
        frame_idx, el_idx = parse_element_ref(element_index)
    except ValueError as exc:
        return None, str(exc)

    if frame_idx == 0:
        scope: Any = page
    else:
        frames = page.frames
        if frame_idx < 0 or frame_idx >= len(frames) or frames[frame_idx].is_detached():
            return (
                None,
                f"Frame [{frame_idx}] not found for [{element_index}]. Run browser_snapshot() again.",
            )
        scope = frames[frame_idx]

    locator = scope.locator(f'[data-mcp-idx="{el_idx}"]')
    if await locator.count() == 0:
        return (
            None,
            f"Element index [{element_index}] not found. Run browser_snapshot() again to refresh element indices.",
        )
    return locator, None


@mcp.tool()
async def browser_launch(url: str = "about:blank") -> str:
    """Launch Chrome with CDP on port 9222 using the Default profile and navigate to url."""
    launched_now, bootstrap_status = await manager.ensure_launched_and_connected()
    page = await manager.get_active_page()

    if url and url != "about:blank":
        await page.goto(url, wait_until="domcontentloaded", timeout=30000)

    title = await page.title()
    return (
        f"Chrome ready (launched_now={launched_now}, profile={bootstrap_status}).\n"
        f"Active tab: {title!r} | {page.url}"
    )


@mcp.tool()
async def browser_list_tabs() -> str:
    """Auto-connect (or launch Chrome) and return index, title, and URL of all open tabs."""
    await manager.ensure_launched_and_connected()
    pages = manager._all_pages()
    if not pages:
        return "No open tabs."

    active = await manager.get_active_page()
    lines: list[str] = []
    for idx, page in enumerate(pages):
        marker = "*" if page == active else " "
        try:
            title = await page.title()
        except Exception:
            title = "(unavailable)"
        lines.append(f"[{idx}]{marker} {title} — {page.url}")
    return "\n".join(lines)


@mcp.tool()
async def browser_select_tab(tab_index: int, focus: bool = False) -> str:
    """Switch the active tab to tab_index (optionally bringing Chrome to front when focus=True)."""
    await manager.ensure_launched_and_connected()
    pages = manager._all_pages()
    if tab_index < 0 or tab_index >= len(pages):
        return f"Invalid tab_index {tab_index}. Open tabs: 0..{max(0, len(pages) - 1)}"

    page = pages[tab_index]
    manager.set_active_page(page)
    if focus:
        await page.bring_to_front()
    title = await page.title()
    return f"Switched to tab [{tab_index}]: {title!r} | {page.url}"


@mcp.tool()
async def browser_close_tab(tab_index: int) -> str:
    """Close the tab at tab_index (from browser_list_tabs)."""
    await manager.ensure_launched_and_connected()
    pages = manager._all_pages()
    if tab_index < 0 or tab_index >= len(pages):
        return f"Invalid tab_index {tab_index}. Open tabs: 0..{max(0, len(pages) - 1)}"

    target = pages[tab_index]
    url = target.url
    await target.close()
    remaining = manager._all_pages()
    if manager._active_page == target:
        manager.set_active_page(remaining[0] if remaining else None)  # type: ignore[arg-type]
    return f"Closed tab [{tab_index}] ({url}). Remaining tabs: {len(remaining)}"


@mcp.tool()
async def browser_close_tabs(tab_indices: list[int]) -> str:
    """Close multiple tabs in a single call (sorted descending to avoid index shifts)."""
    await manager.ensure_launched_and_connected()
    pages = manager._all_pages()
    closed: list[str] = []
    for idx in sorted(set(tab_indices), reverse=True):
        if 0 <= idx < len(pages):
            target = pages[idx]
            closed.append(f"[{idx}] {target.url}")
            await target.close()
            if manager._active_page == target:
                manager._active_page = None
    remaining = manager._all_pages()
    if manager._active_page is None and remaining:
        manager.set_active_page(remaining[0])
    return f"Closed {len(closed)} tab(s). Remaining tabs: {len(remaining)}"


@mcp.tool()
async def browser_navigate(url: str, new_tab: bool = False, focus: bool = False) -> str:
    """Auto-launch Chrome if closed, navigate active tab (or open background tab), and wait for domcontentloaded."""
    await manager.ensure_launched_and_connected()
    if new_tab and not focus:
        page = await manager.new_background_page(url)
        try:
            await page.wait_for_load_state("domcontentloaded", timeout=30000)
        except Exception:
            pass
    elif new_tab:
        assert manager._browser is not None
        ctx = manager._browser.contexts[0] if manager._browser.contexts else await manager._browser.new_context()
        page = await ctx.new_page()
        manager.set_active_page(page)
        await page.goto(url, wait_until="domcontentloaded", timeout=30000)
    else:
        page = await manager.get_active_page()
        await page.goto(url, wait_until="domcontentloaded", timeout=30000)

    if focus:
        await page.bring_to_front()
    title = await page.title()
    matched = match_macros_for_url(page.url)
    hint = f"\nMacros: {', '.join(matched)}" if matched else ""
    return f"Navigated to: {title!r} | {page.url}{hint}"


async def _click_first(locator: Any, sleep_s: float = 0.5) -> None:
    target = locator.first
    await target.scroll_into_view_if_needed(timeout=5000)
    try:
        await target.click(timeout=5000)
    except Exception:
        await target.click(force=True, timeout=5000)
    if sleep_s > 0:
        await asyncio.sleep(sleep_s)


async def _fill_first(page: Page, locator: Any, text: str) -> Any:
    target = locator.first
    await target.scroll_into_view_if_needed(timeout=5000)
    try:
        await target.fill(text, timeout=10000)
    except Exception:
        await target.click(timeout=5000)
        await page.keyboard.type(text)
    return target


@mcp.tool()
async def browser_snapshot(
    filter_text: str = "",
    include_frames: bool = True,
    diff: bool = True,
    compact: bool = True,
    tab_index: int | None = None,
) -> str:
    """Extract a clean, numbered list of visible interactive elements (including Shadow DOM & iframes)."""
    try:
        page = await manager.get_page(tab_index)
    except IndexError as exc:
        return str(exc)

    needle = filter_text.strip().lower()
    page_key = id(page)
    cache_entry = manager._snapshot_cache.get(page_key)
    same_url_cached = (
        cache_entry is not None
        and cache_entry.get("url") == page.url
        and cache_entry.get("compact") == compact
    )
    use_diff = bool(diff and not needle and same_url_cached)
    preserve_existing = bool(same_url_cached and (use_diff or needle))

    cap = 200
    all_entries: list[tuple[str, str, str]] = []
    main_items: list[dict[str, Any]] = await page.evaluate(
        _SNAPSHOT_JS,
        {"preserveExisting": preserve_existing, "maxItems": cap},
    )
    for item in main_items:
        all_entries.append(format_snapshot_item(item, frame_prefix="", compact=compact))

    if include_frames and len(all_entries) < cap and len(page.frames) > 1:
        for f_idx, frame in enumerate(page.frames[1:], start=1):
            if len(all_entries) >= cap:
                break
            if frame.is_detached():
                continue
            f_url = (frame.url or "").lower()
            if any(h in f_url for h in _SKIP_FRAME_HOSTS):
                continue
            try:
                fe = await frame.frame_element()
                box = await fe.bounding_box()
                if box and (box.get("width", 0) < 10 or box.get("height", 0) < 10):
                    continue
            except Exception:
                pass
            try:
                frame_items: list[dict[str, Any]] = await frame.evaluate(
                    _SNAPSHOT_JS,
                    {"preserveExisting": preserve_existing, "maxItems": cap - len(all_entries)},
                )
            except Exception:
                continue
            prefix = f"f{f_idx}:"
            for item in frame_items:
                all_entries.append(format_snapshot_item(item, frame_prefix=prefix, compact=compact))

    manager._snapshot_count = len(all_entries)
    title = await page.title()
    short_url = trim_url(page.url)
    matched = match_macros_for_url(page.url)
    macro_hint = f"\nMacros: {', '.join(matched)}" if matched else ""

    if needle:
        filtered = [entry for entry in all_entries if needle in entry[1].lower()]
        if not filtered:
            return f"Page: {title!r} | {short_url}{macro_hint}\nNo matching visible interactive elements found."
        return (
            f"Page: {title!r} | {short_url}{macro_hint}\nInteractive ({len(filtered)} matching {filter_text!r}):\n"
            + "\n".join(line for _, line, _ in filtered)
        )

    if not all_entries:
        manager._snapshot_cache.pop(page_key, None)
        return f"Page: {title!r} | {short_url}{macro_hint}\nNo matching visible interactive elements found."

    if use_diff:
        diff_lines, new_map, stats = diff_snapshot_lines(cache_entry["map"], all_entries)
        manager._snapshot_cache[page_key] = {"url": page.url, "compact": compact, "map": new_map}
        header = (
            f"Page: {title!r} | {short_url}{macro_hint}\n"
            f"Diff (+{stats['added']} ~{stats['changed']} ={stats['unchanged']} -{stats['removed']}; diff=False for full):\n"
        )
        return header + ("\n".join(diff_lines) if diff_lines else "(no interactive element changes)")

    full_lines = [line for _, line, _ in all_entries]
    manager._snapshot_cache[page_key] = {
        "url": page.url,
        "compact": compact,
        "map": {ref_id: sig for ref_id, _, sig in all_entries},
    }
    return f"Page: {title!r} | {short_url}{macro_hint}\nInteractive ({len(full_lines)}):\n" + "\n".join(full_lines)


@mcp.tool()
async def browser_click(element_index: int | str, tab_index: int | None = None) -> str:
    """Click the element corresponding to element_index (e.g. 12 or 'f1:4') from browser_snapshot()."""
    try:
        page = await manager.get_page(tab_index)
    except IndexError as exc:
        return str(exc)

    locator, err = await _locate_ref(page, element_index)
    if err or locator is None:
        return err or f"Element index [{element_index}] not found."

    await _click_first(locator, sleep_s=0.5)
    title = await page.title()
    return f"Clicked [{element_index}]. Current page: {title!r} | {trim_url(page.url)}"


@mcp.tool()
async def browser_type(
    element_index: int | str,
    text: str,
    press_enter: bool = False,
    tab_index: int | None = None,
) -> str:
    """Fill or type text into the indexed input element (e.g. 12 or 'f1:4') and optionally press Enter."""
    try:
        page = await manager.get_page(tab_index)
    except IndexError as exc:
        return str(exc)

    locator, err = await _locate_ref(page, element_index)
    if err or locator is None:
        return err or f"Element index [{element_index}] not found."

    target = await _fill_first(page, locator, text)
    if press_enter:
        await target.press("Enter")
        await asyncio.sleep(0.5)

    return f"Typed into [{element_index}] (press_enter={press_enter}). Current URL: {trim_url(page.url)}"


@mcp.tool()
async def browser_press_key(key: str, tab_index: int | None = None, focus: bool = False) -> str:
    """Press a keyboard key or shortcut (e.g., 'Enter', 'ArrowDown', 'Tab', 'Control+Shift+L') on the target page."""
    try:
        page = await manager.get_page(tab_index)
    except IndexError as exc:
        return str(exc)

    if focus:
        await page.bring_to_front()
    await page.keyboard.press(key)
    await asyncio.sleep(0.3)
    return f"Pressed {key!r}. Current URL: {trim_url(page.url)}"


@mcp.tool()
async def browser_fill_form(
    fields: list[dict[str, Any]],
    submit_index: int | str | None = None,
    tab_index: int | None = None,
) -> str:
    """Fill multiple indexed inputs in one call ([{'index': 0, 'value': '...'}]) and optionally click submit_index."""
    try:
        page = await manager.get_page(tab_index)
    except IndexError as exc:
        return str(exc)

    filled: list[int | str] = []
    for item in fields:
        raw_idx = item.get("index", item.get("element_index"))
        if raw_idx is None:
            return f"Missing 'index' or 'element_index' in field item {item!r}."
        val = str(item["value"])
        locator, err = await _locate_ref(page, raw_idx)
        if err or locator is None:
            return f"Element index [{raw_idx}] not found after filling {filled}. Re-run browser_snapshot()."
        await _fill_first(page, locator, val)
        filled.append(raw_idx)

    if submit_index is not None:
        sub, _err = await _locate_ref(page, submit_index)
        if sub is not None:
            await _click_first(sub, sleep_s=0.5)

    return f"Filled {len(filled)} field(s) {filled} (submit_index={submit_index}). Current URL: {trim_url(page.url)}"


@mcp.tool()
async def browser_select_option(
    element_index: int | str,
    value_or_label: str,
    tab_index: int | None = None,
) -> str:
    """Select an option in an indexed <select> element by value or visible label."""
    try:
        page = await manager.get_page(tab_index)
    except IndexError as exc:
        return str(exc)

    locator, err = await _locate_ref(page, element_index)
    if err or locator is None:
        return err or f"Element index [{element_index}] not found."
    target = locator.first
    try:
        await target.select_option(value=value_or_label, timeout=5000)
    except Exception:
        await target.select_option(label=value_or_label, timeout=5000)
    return f"Selected {value_or_label!r} on [{element_index}]."


@mcp.tool()
async def browser_vault_autofill(
    element_index: int | str,
    item_query: str,
    field: str = "password",
    tab_index: int | None = None,
) -> str:
    """Fetch username/password/totp from unlocked Bitwarden CLI (bw) in-memory and type into element_index without exposing secrets."""
    try:
        item_name, secret = await asyncio.to_thread(vault_get_secret, item_query, field)
    except Exception as exc:
        return str(exc)

    try:
        page = await manager.get_page(tab_index)
    except IndexError as exc:
        return str(exc)

    locator, err = await _locate_ref(page, element_index)
    if err or locator is None:
        return err or f"Element index [{element_index}] not found."
    await locator.first.fill(secret, timeout=8000)
    return f"Autofilled {field!r} from Bitwarden item {item_name!r} into [{element_index}]."


@mcp.tool()
async def browser_vault_manage(
    action: str,
    item_query: str,
    username: str = "",
    url: str = "",
    length: int = 24,
) -> dict[str, Any]:
    """Manage Bitwarden vault items in-memory ('generate_and_save' or 'get_totp') without exposing passwords."""
    try:
        return await asyncio.to_thread(vault_manage, action, item_query, username, url, length)
    except Exception as exc:
        return {"status": "error", "error": str(exc)}


@mcp.tool()
async def browser_read_sms(
    source: str = "auto",
    sender_hint: str = "Google",
    timeout_s: int = 20,
) -> dict[str, Any]:
    """Read the latest 4-8 digit SMS verification code from Google Messages for Web tab and/or physical Android ADB."""
    await manager.ensure_launched_and_connected()
    return await read_sms_code(manager=manager, source=source, sender_hint=sender_hint, timeout_s=timeout_s)


@mcp.tool()
async def browser_run_batch(
    steps: list[dict[str, Any]],
    tab_index: int | None = None,
    stop_on_error: bool = False,
    compact: bool = True,
    auto_scan_feedback: bool = True,
) -> dict[str, Any]:
    """Execute batched browser/screen ops (goto, click, fill, press, wait, wait_hidden, wait_response, repeat, while_exists, try_any, screen_click, screen_click_text, screen_type, vault_fill, read_sms, check_gate, upload, assert_no_error, collect_feedback, extract) in one call."""
    await manager.ensure_launched_and_connected()
    if tab_index is not None:
        pages = manager._all_pages()
        if tab_index < 0 or tab_index >= len(pages):
            return {"status": "ERROR", "error": f"Invalid tab_index {tab_index}"}
        page = pages[tab_index]
        manager.set_active_page(page)
    else:
        page = await manager.get_active_page()
    return await run_batch_steps(
        page,
        steps,
        manager=manager,
        stop_on_error=stop_on_error,
        compact=compact,
        auto_scan_feedback=auto_scan_feedback,
    )


@mcp.tool()
async def browser_batch_tabs(jobs: list[dict[str, Any]], compact: bool = True) -> list[dict[str, Any]]:
    """Run independent browser_run_batch jobs concurrently across multiple tabs."""
    return await run_batch_tabs(manager, jobs, compact=compact)


@mcp.tool()
def browser_list_macros() -> list[str]:
    """List all reusable parameterized browser macros with URL triggers and params (zero-arg profile defaults)."""
    return list_macro_specs()


@mcp.tool()
async def browser_run_macro(
    macro: str,
    params: dict[str, Any] | None = None,
    extra_steps: list[dict[str, Any]] | None = None,
    tab_index: int | None = None,
    compact: bool = True,
) -> dict[str, Any]:
    """Expand and execute a reusable browser macro (auto-loaded with applicant_profile defaults) plus optional extra_steps."""
    try:
        steps = expand_macro(macro, params)
    except Exception as exc:
        return {"status": "ERROR", "error": str(exc)}
    if extra_steps:
        steps = list(steps) + list(extra_steps)
    return await browser_run_batch(steps=steps, tab_index=tab_index, stop_on_error=True, compact=compact)


@mcp.tool()
async def browser_find_text(
    query: str,
    context_lines: int = 2,
    max_hits: int = 10,
    include_frames: bool = True,
    tab_index: int | None = None,
) -> dict[str, Any]:
    """Search active page (and cross-origin child frames) innerText locally and return only matching snippets."""
    try:
        page = await manager.get_page(tab_index)
    except IndexError as exc:
        return {"error": str(exc), "query": query, "hits": 0, "snippets": []}

    raw_text: str = await page.evaluate("() => document.body ? document.body.innerText : ''")
    snippets = search_page_text(raw_text, query=query, context_lines=context_lines, max_hits=max_hits)

    if include_frames and len(snippets) < max_hits and len(page.frames) > 1:
        for f_idx, frame in enumerate(page.frames[1:], start=1):
            remaining = max_hits - len(snippets)
            if remaining <= 0:
                break
            if frame.is_detached():
                continue
            f_url = (frame.url or "").lower()
            if any(h in f_url for h in _SKIP_FRAME_HOSTS):
                continue
            try:
                f_text: str = await frame.evaluate("() => document.body ? document.body.innerText : ''")
            except Exception:
                continue
            if not f_text or not f_text.strip():
                continue
            frame_hits = search_page_text(
                f_text,
                query=query,
                context_lines=context_lines,
                max_hits=remaining,
            )
            short_furl = trim_url(frame.url or "", 80)
            for hit in frame_hits:
                snippets.append(f"[frame f{f_idx}: {short_furl}]\n{hit}")

    return {"url": trim_url(page.url), "query": query, "hits": len(snippets), "snippets": snippets}


@mcp.tool()
async def browser_read_text(
    max_chars: int = 8000,
    include_frames: bool = False,
    tab_index: int | None = None,
) -> str:
    """Return clean readable innerText of the current page (optionally including child frames)."""
    try:
        page = await manager.get_page(tab_index)
    except IndexError as exc:
        return str(exc)

    title = await page.title()
    sections: list[str] = []
    raw_text: str = await page.evaluate("() => document.body ? document.body.innerText : ''")
    if raw_text:
        sections.append(raw_text)

    if include_frames and len(page.frames) > 1:
        for f_idx, frame in enumerate(page.frames[1:], start=1):
            if frame.is_detached():
                continue
            try:
                f_text: str = await frame.evaluate("() => document.body ? document.body.innerText : ''")
            except Exception:
                continue
            if f_text and f_text.strip():
                sections.append(f"--- [frame f{f_idx}: {trim_url(frame.url or '', 80)}] ---\n{f_text.strip()}")

    cleaned = re.sub(r"\n{3,}", "\n\n", "\n\n".join(sections)).strip()
    if len(cleaned) > max_chars:
        cleaned = cleaned[:max_chars] + f"\n\n...[truncated at {max_chars} chars]"
    return f"Page: {title!r} | {trim_url(page.url)}\n\n{cleaned}"


@mcp.tool()
async def browser_wait_for_human(reason: str, focus: bool = False) -> str:
    """Pause automation and alert the user to complete MFA, login, CAPTCHA, or a final destructive click."""
    page = await manager.get_active_page()
    try:
        if focus:
            await page.bring_to_front()
        title = await page.title()
        url = page.url
    except Exception:
        title = "(unknown)"
        url = "(unknown)"

    return (
        "[HUMAN_ACTION_REQUIRED]\n"
        f"Reason: {reason}\n"
        f"Current page: {title!r} | {url}\n"
        "INSTRUCTION FOR ASSISTANT: Stop calling browser tools now. Ask the user to complete "
        "this step in the Chrome window and confirm in chat before resuming."
    )


@mcp.tool()
async def screen_ocr(
    use_browser_screenshot: bool = False,
    max_rows: int = 80,
    query: str = "",
    kind: str = "Text",
    roi: list[int] | None = None,
    include_empty: bool = False,
    with_packs: bool = False,
    compact: bool = True,
    browser_window_only: bool = False,
    tab_index: int | None = None,
) -> str:
    """Run dks.exe deterministic OCR, filter noise, and return desktop-ready click coordinates."""
    page: Page | None = None
    if use_browser_screenshot or (browser_window_only and roi is None):
        try:
            page = await manager.get_page(tab_index)
        except IndexError as exc:
            return str(exc)

    try:
        res = await capture_screen_ocr_matches(
            page,
            query=query,
            kind=kind,
            roi=roi,
            include_empty=include_empty,
            with_packs=with_packs,
            use_browser_screenshot=use_browser_screenshot,
            browser_window_only=browser_window_only,
            dks_exe=DKS_EXE,
            tools_dir=TOOLS_DIR,
        )
    except (FileNotFoundError, RuntimeError, ValueError) as exc:
        return str(exc)

    if not [ln for ln in res["stdout"].splitlines() if ln.strip()]:
        return "dks.exe returned no output."

    return format_dks_matches(
        res["matches"],
        res["total_raw"],
        res["raw_header"],
        kind=kind,
        query=query,
        max_rows=max_rows,
        compact=compact,
        offset_xy=res["origin_xy"],
        scale=res["scale"],
    )


@mcp.tool()
async def screen_click(x: int, y: int, button: str = "left", double_click: bool = False) -> str:
    """Click at local screen coordinates (x, y) using Win32 user32."""
    return await win32_screen_click(x, y, button=button, double_click=double_click)


@mcp.tool()
async def screen_type(text: str, select_all_first: bool = False, press_enter: bool = False) -> str:
    """Type text at the current OS cursor focus using Win32 SendInput (works inside cross-origin iframes)."""
    return await win32_screen_type(text, select_all_first=select_all_first, press_enter=press_enter)


if __name__ == "__main__":
    mcp.run()

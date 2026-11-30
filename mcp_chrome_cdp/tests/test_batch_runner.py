"""Unit tests for mcp_chrome_cdp.batch_runner."""

from __future__ import annotations

import asyncio
import sys
from pathlib import Path
from unittest.mock import AsyncMock, MagicMock

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import batch_runner
from batch_runner import (
    clear_vault_cache,
    collect_page_feedback,
    diff_snapshot_lines,
    extract_verification_code,
    filter_dks_tsv,
    format_snapshot_item,
    parse_element_ref,
    resolve_bw_session,
    resolve_locator,
    run_batch_steps,
    run_batch_tabs,
    search_page_text,
    trim_url,
    vault_get_secret,
    vault_manage,
)
from macros import expand_macro, list_macros


def test_extract_verification_code_google_and_scoped() -> None:
    sample = """
    Chase Bank
    Your one-time code is 991122
    Google
    G-482910 is your Google verification code.
    """
    assert extract_verification_code(sample, sender_hint="Google") == "482910"
    assert extract_verification_code("Code: 731904", sender_hint="") == "731904"


def test_resolve_bw_session_from_env_file(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.delenv("BW_SESSION", raising=False)
    env_file = tmp_path / ".env"
    env_file.write_text('BW_SESSION="test-session-token-123"\n', encoding="utf-8")
    assert resolve_bw_session(env_file) == "test-session-token-123"


def _make_mock_page(url: str = "https://example.com", failing_texts: set[str] | None = None) -> MagicMock:
    failing = failing_texts or set()
    page = MagicMock()
    page.url = url
    page.goto = AsyncMock()
    page.bring_to_front = AsyncMock()
    page.wait_for_url = AsyncMock()
    page.evaluate = AsyncMock(return_value="Save your profile")
    page.keyboard = MagicMock()
    page.keyboard.press = AsyncMock()
    page.keyboard.type = AsyncMock()

    def _make_locator(should_fail: bool = False, text_val: str = "Extracted Text") -> MagicMock:
        loc = MagicMock()
        loc.first = loc
        loc._scope_url = url
        loc.scroll_into_view_if_needed = AsyncMock()
        loc.wait_for = AsyncMock()
        loc.count = AsyncMock(return_value=0 if should_fail else 1)
        if should_fail:
            loc.click = AsyncMock(side_effect=RuntimeError("element missing"))
            loc.fill = AsyncMock(side_effect=RuntimeError("element missing"))
            loc.inner_text = AsyncMock(side_effect=RuntimeError("element missing"))
        else:
            loc.click = AsyncMock()
            loc.fill = AsyncMock()
            loc.inner_text = AsyncMock(return_value=text_val)
        return loc

    page.locator = MagicMock(side_effect=lambda sel: _make_locator(sel in failing))
    page.get_by_text = MagicMock(side_effect=lambda txt, exact=False: _make_locator(txt in failing))
    return page


def test_run_batch_try_any_fallback() -> None:
    long_url = "https://myaccount.google.com/name?continue=https://example.com&token=" + ("a" * 160)
    steps = [
        {"op": "goto", "url": long_url},
        {
            "op": "try_any",
            "branches": [
                [{"op": "click", "target": {"text": "OldButton"}}],
                [{"op": "click", "target": {"text": "Save"}}],
            ],
        },
    ]

    page_compact = _make_mock_page(url=long_url, failing_texts={"OldButton"})
    res_compact = asyncio.run(run_batch_steps(page_compact, steps, compact=True))
    assert res_compact["status"] == "DONE"
    assert res_compact["steps_ok"] == 2
    assert res_compact["matched_branches"] == {1: 1}
    assert "results" not in res_compact
    assert res_compact["final_url"] == "https://myaccount.google.com/name?..."

    page_full = _make_mock_page(url=long_url, failing_texts={"OldButton"})
    res_full = asyncio.run(run_batch_steps(page_full, steps, compact=False))
    assert res_full["status"] == "DONE"
    assert res_full["final_url"] == long_url
    assert res_full["results"][1]["op"] == "try_any"
    assert res_full["results"][1]["matched_branch"] == 1


def test_trim_url_and_compact_batch_payloads() -> None:
    short = "https://github.com/settings/profile"
    assert trim_url(short) == short

    oauth_url = "https://accounts.google.com/o/oauth2/auth?client_id=123&scope=" + ("x" * 200)
    assert trim_url(oauth_url) == "https://accounts.google.com/o/oauth2/auth?..."

    # Extract hoisted cleanly out of try_any under compact=True
    page = _make_mock_page(url=oauth_url, failing_texts={"Missing"})
    steps_extract = [
        {
            "op": "try_any",
            "branches": [
                [{"op": "extract", "target": {"text": "Missing"}, "save_as": "title"}],
                [{"op": "extract", "target": {"text": "FoundLabel"}, "save_as": "title"}],
            ],
        }
    ]
    res = asyncio.run(run_batch_steps(page, steps_extract, compact=True))
    assert res["status"] == "DONE"
    assert res["extracted"] == {"title": "Extracted Text"}
    assert res["matched_branches"] == {0: 1}
    assert res["final_url"] == "https://accounts.google.com/o/oauth2/auth?..."

    # stop_on_error=False reports concise failure list without expanding passing steps
    page_err = _make_mock_page(url=short, failing_texts={"BrokenBtn"})
    steps_partial = [
        {"op": "click", "target": {"text": "Save"}},
        {"op": "click", "target": {"text": "BrokenBtn"}},
    ]
    res_partial = asyncio.run(run_batch_steps(page_err, steps_partial, stop_on_error=False, compact=True))
    assert res_partial["status"] == "DONE"
    assert res_partial["steps_ok"] == 1
    assert res_partial["steps_failed"] == 1
    assert res_partial["errors"][0]["step"] == 1
    assert res_partial["errors"][0]["op"] == "click"

    # stop_on_error=True returns compact terminal failure metadata
    res_stop = asyncio.run(run_batch_steps(page_err, steps_partial, stop_on_error=True, compact=True))
    assert res_stop["status"] == "ERROR"
    assert res_stop["failed_step"] == 1
    assert res_stop["failed_op"] == "click"
    assert res_stop["steps_ok"] == 1
    assert "results" not in res_stop


def test_parse_element_ref_and_cross_origin_frame_piercing() -> None:
    assert parse_element_ref(12) == (0, 12)
    assert parse_element_ref("12") == (0, 12)
    assert parse_element_ref("f2:7") == (2, 7)
    assert parse_element_ref("F10:3") == (10, 3)

    for bad in ("abc", "f:3", "-1", True):
        with pytest.raises(ValueError):
            parse_element_ref(bad)  # type: ignore[arg-type]

    main_frame = MagicMock()
    child_frame = _make_mock_page(url="https://business.facebook.com/iframe/rename", failing_texts=set())
    child_frame.is_detached = MagicMock(return_value=False)

    page = _make_mock_page(url="https://www.facebook.com/settings/?tab=pages", failing_texts={"Review change"})
    page.frames = [main_frame, child_frame]

    # Auto fallback pierces into child_frame when main frame count == 0
    loc = asyncio.run(resolve_locator(page, {"text": "Review change"}, wait_ms=200))
    assert loc._scope_url == child_frame.url
    child_frame.get_by_text.assert_called_with("Review change", exact=False)

    # Explicit frame_url routing picks child_frame directly
    loc_url = asyncio.run(resolve_locator(page, {"css": "input[name='name']", "frame_url": "iframe/rename"}, wait_ms=0))
    assert loc_url._scope_url == child_frame.url
    child_frame.locator.assert_called_with("input[name='name']")

    # Explicit f1:3 reference routes directly to frames[1] with data-mcp-idx="3"
    loc_ref = asyncio.run(resolve_locator(page, {"element_index": "f1:3"}, wait_ms=0))
    assert loc_ref._scope_url == child_frame.url
    child_frame.locator.assert_called_with('[data-mcp-idx="3"]')


def test_snapshot_terse_format_and_diff() -> None:
    btn = {"i": 4, "t": "button", "r": "button", "ty": "", "tx": "Save", "lb": "", "ar": "Save changes", "ph": "", "nm": "", "ce": False}
    inp = {"i": 5, "t": "input", "r": "textbox", "ty": "email", "tx": "", "lb": "", "ar": "", "ph": "Work email", "nm": "email", "ce": False}

    ref_c, line_c, sig_c = format_snapshot_item(btn, compact=True)
    assert ref_c == "4"
    assert line_c == '4:btn "Save" ar="Save changes"'
    assert sig_c == 'btn "Save" ar="Save changes"'

    ref_v, line_v, _ = format_snapshot_item(btn, frame_prefix="f1:", compact=False)
    assert ref_v == "f1:4"
    assert line_v.startswith('[f1:4] <button> role=button text="Save"')

    entry1 = format_snapshot_item(btn, compact=True)
    entry2 = format_snapshot_item(inp, compact=True)
    lines1, map1, stats1 = diff_snapshot_lines(None, [entry1, entry2])
    assert lines1 == [entry1[1], entry2[1]]
    assert stats1 == {"added": 2, "changed": 0, "unchanged": 0, "removed": 0}

    # Modify btn text, remove inp, add Submit button
    btn_mod = {**btn, "tx": "Saved!"}
    sub_add = {"i": 6, "t": "button", "r": "button", "ty": "", "tx": "Submit", "lb": "", "ar": "", "ph": "", "nm": "", "ce": False}
    lines2, map2, stats2 = diff_snapshot_lines(
        map1,
        [format_snapshot_item(btn_mod, compact=True), format_snapshot_item(sub_add, compact=True)],
    )
    assert lines2 == ['~4:btn "Saved!" ar="Save changes"', '+6:btn "Submit"']
    assert stats2 == {"added": 1, "changed": 1, "unchanged": 0, "removed": 1}
    assert set(map2.keys()) == {"4", "6"}


def test_filter_dks_tsv_filtering_and_screen_offset() -> None:
    sample_tsv = "\n".join(
        [
            "id\tx\ty\tw\th\tkind\tparent\tdepth\tverified\tconfidence\ttext\ttags",
            "0\t0\t0\t1920\t1080\tContainer\t-1\t0\t0\t0\t\t",
            "1\t100\t200\t80\t20\tText\t0\t1\t1\t0.95\tWrong Monitor\t",
            "2\t2000\t300\t24\t24\tIcon\t0\t1\t0\t0.80\t\tsearch",
            "3\t2010\t340\t120\t30\tText\t0\t1\t1\t0.90\t\t",
            "4\t2100\t400\t100\t30\tText\t0\t1\t1\t0.92\tPage Name\t",
            "5\t2120\t500\t120\t36\tText\t0\t1\t1\t0.99\tReview change\t",
        ]
    )

    # ROI restricts to Monitor 2 (x >= 1920), kind='Text' drops Container & Icon, non-empty drops row 3, query ranks row 5
    filtered = filter_dks_tsv(
        sample_tsv,
        kind="Text",
        query="Review change",
        roi=[1920, 0, 1920, 1080],
        compact=True,
    )
    assert "Wrong Monitor" not in filtered
    assert "Icon" not in filtered
    assert "Page Name" not in filtered
    assert "matched=1/6" in filtered
    assert "click_x,click_y\twxh\tparent\ttext" in filtered
    # Row 5: x=2120, w=120 -> 2180; y=500, h=36 -> 518
    assert "2180,518\t120x36\t0\tReview change" in filtered

    # Viewport offset translation converts local screenshot coords (100, 200, 40x20 -> center 120,210) to desktop coords
    viewport_tsv = "\n".join(
        [
            "id\tx\ty\tw\th\tkind\tparent\tdepth\tverified\tconfidence\ttext\ttags",
            "0\t100\t200\t40\t20\tText\t-1\t0\t1\t0.99\tReview change\t",
        ]
    )
    translated = filter_dks_tsv(
        viewport_tsv,
        kind="Text",
        query="Review",
        compact=True,
        offset_xy=(1928, 120),
        scale=1.0,
    )
    assert "# screen_origin=(1928,120) scale=1.00 matched=1/1" in translated
    assert "2048,330\t40x20\t-1\tReview change" in translated


def test_run_batch_tabs_concurrent() -> None:
    p0 = _make_mock_page("https://tab0.example")
    p1 = _make_mock_page("https://tab1.example")
    manager = MagicMock()
    manager.ensure_launched_and_connected = AsyncMock()
    manager._all_pages = MagicMock(return_value=[p0, p1])

    jobs = [
        {"name": "acct_a", "tab_index": 0, "steps": [{"op": "click", "target": {"text": "Save"}}]},
        {"name": "acct_b", "tab_index": 1, "steps": [{"op": "click", "target": {"text": "Save"}}]},
    ]
    out = asyncio.run(run_batch_tabs(manager, jobs))
    assert len(out) == 2
    assert out[0]["name"] == "acct_a" and out[0]["status"] == "DONE"
    assert out[1]["name"] == "acct_b" and out[1]["status"] == "DONE"


def test_macros_and_search_page_text() -> None:
    names = list_macros()
    assert "github_upload_avatar" in names
    assert "youtube_open_studio" in names
    steps = expand_macro("github_upload_avatar", {"image_path": "assets/brand/headshot_pro_web.jpg"})
    assert any(s.get("op") == "assert_no_error" for s in steps)

    sample = "Header\nNavigation\nYour profile picture has been updated.\nFooter\nCopyright"
    hits = search_page_text(sample, "profile picture updated", context_lines=1)
    assert len(hits) == 1
    assert "profile picture has been updated" in hits[0]


def test_vault_ttl_cache_and_invalidation(monkeypatch) -> None:
    clear_vault_cache()
    calls: list[list[str]] = []
    totp_counter = 0

    def fake_run_bw(args: list[str], input_text: str | None = None) -> str:
        nonlocal totp_counter
        calls.append(list(args))
        if args[:2] == ["list", "items"]:
            return '[{"id": "item-1", "name": "Google Dev", "login": {"username": "dev@example.com", "password": "pw1"}}]'
        if args[:2] == ["get", "totp"]:
            totp_counter += 1
            return f"90000{totp_counter}"
        if args[0] == "generate":
            return "generated-pw-24chars"
        if args[0] == "encode":
            return input_text or ""
        return ""

    monkeypatch.setattr(batch_runner, "_run_bw", fake_run_bw)
    try:
        name1, user = vault_get_secret("Google Dev", "username")
        name2, pw = vault_get_secret("Google Dev", "password")
        assert (name1, user) == ("Google Dev", "dev@example.com")
        assert (name2, pw) == ("Google Dev", "pw1")
        assert sum(1 for c in calls if c[:2] == ["list", "items"]) == 1

        # TOTP reuses cached item id but always executes 'get totp' fresh
        _, otp1 = vault_get_secret("Google Dev", "totp")
        _, otp2 = vault_get_secret("Google Dev", "totp")
        assert otp1 == "900001"
        assert otp2 == "900002"
        assert sum(1 for c in calls if c[:2] == ["list", "items"]) == 1

        # Writing to the vault clears the TTL cache
        res = vault_manage("generate_and_save", "Google Dev")
        assert res["status"] == "updated"
        vault_get_secret("Google Dev", "password")
        assert sum(1 for c in calls if c[:2] == ["list", "items"]) == 3
    finally:
        clear_vault_cache()


def test_wait_hidden_and_wait_response_ops() -> None:
    page = _make_mock_page("https://github.com/settings/profile")
    created_locs: list[MagicMock] = []
    orig_locator_side_effect = page.locator.side_effect

    def tracking_locator(sel: str) -> MagicMock:
        loc = orig_locator_side_effect(sel)
        created_locs.append(loc)
        return loc

    page.locator = MagicMock(side_effect=tracking_locator)

    resp_ok = MagicMock()
    resp_ok.url = "https://github.com/settings/profile"
    resp_ok.status = 200
    resp_ok.request = MagicMock(method="POST")

    resp_bad_status = MagicMock()
    resp_bad_status.url = "https://github.com/settings/profile"
    resp_bad_status.status = 500
    resp_bad_status.request = MagicMock(method="POST")

    resp_wrong_method = MagicMock()
    resp_wrong_method.url = "https://github.com/settings/profile"
    resp_wrong_method.status = 200
    resp_wrong_method.request = MagicMock(method="GET")

    resp_no_req = MagicMock(spec=["url", "status"])
    resp_no_req.url = "https://github.com/settings/profile"
    resp_no_req.status = 204

    captured_predicates = []

    class _ExpectRespCtx:
        def __init__(self, pred) -> None:
            captured_predicates.append(pred)

        async def __aenter__(self):
            class _Info:
                @property
                def value(self_inner):
                    return asyncio.sleep(0, result=resp_ok)

            return _Info()

        async def __aexit__(self, exc_type, exc, tb) -> None:
            return None

    def fake_wait_for_event(event: str, predicate=None, timeout: int = 6000):
        assert event == "response"
        if predicate is not None:
            captured_predicates.append(predicate)
        return asyncio.sleep(0, result=resp_ok)

    page.expect_response = MagicMock(side_effect=lambda pred, timeout=6000: _ExpectRespCtx(pred))
    page.wait_for_event = MagicMock(side_effect=fake_wait_for_event)

    steps = [
        {"op": "wait", "url_not_contains": "/edit", "timeout_ms": 5000},
        {"op": "wait_hidden", "css": ".modal", "timeout_ms": 5000},
        {
            "op": "wait_response",
            "url_contains": "/settings/profile",
            "method": "POST",
            "status_ok": True,
            "action": {"op": "click", "target": {"text": "Update profile"}},
        },
        {"op": "wait_response", "url_contains": "/settings/profile"},
    ]
    res = asyncio.run(run_batch_steps(page, steps, compact=False))
    assert res["status"] == "DONE"
    page.wait_for_url.assert_called_once()
    assert len(created_locs) == 1
    created_locs[0].wait_for.assert_called_once_with(state="hidden", timeout=5000)
    assert res["results"][2]["status"] == 200
    assert res["results"][3]["status"] == 200

    pred_post = captured_predicates[0]
    assert pred_post(resp_ok) is True
    assert pred_post(resp_bad_status) is False
    assert pred_post(resp_wrong_method) is False

    pred_any = captured_predicates[1]
    assert pred_any(resp_no_req) is True


def test_repeat_loop_exhaustion_and_human_gate(monkeypatch) -> None:
    page = _make_mock_page("https://x.com/dustinks_dev")
    counts = [1, 1, 1, 0]

    async def fake_count() -> int:
        return counts.pop(0) if counts else 0

    probe_loc = MagicMock()
    probe_loc.first = probe_loc
    probe_loc.count = AsyncMock(side_effect=fake_count)
    page.locator = MagicMock(return_value=probe_loc)

    monkeypatch.setattr(batch_runner, "detect_human_gate", AsyncMock(return_value=None))
    loop_step = [
        {
            "op": "repeat",
            "while_target": {"css": "article [data-testid='caret'] >> nth=0"},
            "max_iters": 10,
            "stop_when_missing": True,
            "steps": [{"op": "press", "key": "Delete"}],
        }
    ]
    res_exhausted = asyncio.run(run_batch_steps(page, loop_step, compact=False))
    assert res_exhausted["status"] == "DONE"
    assert res_exhausted["loop_iters"] == {0: 3}
    assert res_exhausted["results"][0]["stop_reason"] == "target_missing"

    # Gate detection mid-loop pauses safely while preserving completed iteration count
    gate_seq = [None, None, "CAPTCHA"]

    async def fake_gate(_page) -> str | None:
        return gate_seq.pop(0) if gate_seq else "CAPTCHA"

    probe_loc_inf = MagicMock()
    probe_loc_inf.first = probe_loc_inf
    probe_loc_inf.count = AsyncMock(return_value=1)
    page_gate = _make_mock_page("https://x.com/dustinks_dev")
    page_gate.locator = MagicMock(return_value=probe_loc_inf)
    monkeypatch.setattr(batch_runner, "detect_human_gate", AsyncMock(side_effect=fake_gate))

    res_gate = asyncio.run(run_batch_steps(page_gate, loop_step, compact=True))
    assert res_gate["status"] == "HUMAN_GATE"
    assert res_gate["gate"] == "CAPTCHA"
    assert res_gate["loop_iters"] == {0: 2}


def test_screen_batch_ops_click_text_and_type(monkeypatch) -> None:
    page = _make_mock_page("https://www.facebook.com/settings/?tab=pages")
    mock_click = AsyncMock(return_value="clicked")
    mock_type = AsyncMock(return_value="typed")
    mock_ocr = AsyncMock(
        return_value={
            "matches": [{"click_x": 2100, "click_y": 320, "text": "Name", "tags": ""}],
            "total_raw": 12,
            "raw_header": "",
            "origin_xy": (1920, 100),
            "scale": 1.0,
            "stdout": "ok",
        }
    )
    monkeypatch.setattr(batch_runner, "capture_screen_ocr_matches", mock_ocr)
    monkeypatch.setattr(batch_runner, "win32_screen_click", mock_click)
    monkeypatch.setattr(batch_runner, "win32_screen_type", mock_type)

    steps = [
        {"op": "screen_click_text", "query": "Name", "offset_x": 45, "offset_y": -3},
        {"op": "screen_type", "text": "Dustin Dev", "select_all_first": True},
        {"op": "screen_click", "x": 2300, "y": 540},
    ]
    res = asyncio.run(run_batch_steps(page, steps, compact=True))
    assert res["status"] == "DONE"
    assert res["steps_ok"] == 3
    mock_click.assert_any_call(2145, 317, button="left", double_click=False)
    mock_click.assert_any_call(2300, 540, button="left", double_click=False)
    mock_type.assert_awaited_once_with("Dustin Dev", select_all_first=True, press_enter=False)

    monkeypatch.setattr(
        batch_runner,
        "capture_screen_ocr_matches",
        AsyncMock(return_value={"matches": [], "total_raw": 5, "raw_header": "", "origin_xy": (0, 0), "scale": 1.0, "stdout": "x"}),
    )
    res_miss = asyncio.run(
        run_batch_steps(page, [{"op": "screen_click_text", "query": "Nonexistent"}], stop_on_error=True, compact=True)
    )
    assert res_miss["status"] == "ERROR"
    assert "LookupError" in res_miss["error"]


def test_tier2_macros_no_blind_sleeps() -> None:
    names = list_macros()
    assert len(names) >= 21
    for expected in ("x_delete_posts", "youtube_unsubscribe_many", "facebook_page_rename_ocr", "greenhouse_fill_standard"):
        assert expected in names

    sample_params = {
        "first": "Dustin",
        "last": "Smith",
        "email": "dustinkeversmith+jobs@gmail.com",
        "phone": "541-550-6621",
        "resume_path": "deliverables/resumes/Dustin_Kever_Smith_SWE_Resume.pdf",
        "school": "Oregon State University",
        "linkedin": "https://www.linkedin.com/in/dustin-kever-smith/",
        "website": "https://dustinkeversmith-png.github.io",
        "item": "Google Dev",
        "image_path": "assets/brand/headshot_pro_web.jpg",
        "name": "Dustin Smith",
        "bio": "Systems & AI Engineer",
        "location": "US",
        "url": "https://example.com",
        "handle": "dustinks_dev",
        "channel_id": "UC123",
        "page_slug": "dustin",
        "new_name": "Dustin Kever Smith",
        "headline": "Systems & AI Engineer",
        "code": "992041",
    }
    for macro_name in names:
        steps = expand_macro(macro_name, sample_params)
        assert steps
        for s in steps:
            assert not (s.get("op") == "wait" and "ms" in s), f"{macro_name} still uses blind sleep: {s}"

    x_bulk = expand_macro("x_delete_posts", {"max_iters": 5})
    assert x_bulk[0]["op"] == "repeat" and x_bulk[0]["max_iters"] == 5

    yt_bulk = expand_macro("youtube_unsubscribe_many", {"max_iters": 7})
    assert yt_bulk[0]["op"] == "repeat" and yt_bulk[0]["max_iters"] == 7

    fb_ocr = expand_macro("facebook_page_rename_ocr", {"new_name": "Dustin Kever Smith"})
    ops = [s["op"] for s in fb_ocr]
    assert "screen_click_text" in ops and "screen_type" in ops

    gh = expand_macro("greenhouse_fill_standard", sample_params)
    assert any(s["op"] == "select_combobox" for s in gh)


def test_select_combobox_and_greenhouse_macro() -> None:
    page = _make_mock_page("https://job-boards.greenhouse.io/usafacts/jobs/4472154009")
    created_locs: dict[str, MagicMock] = {}
    orig_locator = page.locator.side_effect

    def tracking_locator(sel: str) -> MagicMock:
        loc = orig_locator(sel)
        created_locs[sel] = loc
        return loc

    page.locator = MagicMock(side_effect=tracking_locator)

    steps = [
        {"op": "select_combobox", "target": {"css": "input#school"}, "text": "Oregon State University"},
    ]
    res = asyncio.run(run_batch_steps(page, steps, compact=True))
    assert res["status"] == "DONE"
    assert res["steps_ok"] == 1
    created_locs["input#school"].click.assert_awaited()
    created_locs["input#school"].fill.assert_awaited_with("Oregon State University", timeout=6000)
    opt_key = "[role='option']:visible:has-text('Oregon State University')"
    assert opt_key in created_locs
    created_locs[opt_key].wait_for.assert_awaited_once_with(state="visible", timeout=3000)
    created_locs[opt_key].click.assert_awaited()


def test_password_masking_in_snapshot() -> None:
    pw_item = {"i": 12, "t": "input", "r": "textbox", "ty": "password", "tx": "SuperSecret123!", "lb": "Password*"}
    _, line_compact, sig_compact = format_snapshot_item(pw_item, compact=True)
    assert "SuperSecret123!" not in line_compact
    assert "SuperSecret123!" not in sig_compact
    assert "***" in line_compact

    _, line_full, sig_full = format_snapshot_item(pw_item, compact=False)
    assert "SuperSecret123!" not in line_full
    assert "SuperSecret123!" not in sig_full
    assert "***" in line_full


def test_batch_ergonomics_ref_aliases_and_multi_extract() -> None:
    page = _make_mock_page("https://toyota.wd503.myworkdayjobs.com/test")
    child = MagicMock()
    child.url = "https://picker.example/upload"
    child.is_detached = MagicMock(return_value=False)
    child_loc = page.locator('[data-mcp-idx="4"]')
    child.locator = MagicMock(return_value=child_loc)
    page.frames = [page, child]

    # ref="f1:4" resolves into child frame 1
    loc_child = asyncio.run(resolve_locator(page, {"ref": "f1:4"}, wait_ms=0))
    assert loc_child is child_loc
    child.locator.assert_called_with('[data-mcp-idx="4"]')

    # fill & press accept 'value' alias, and multi-key extract preserves both keys
    created: dict[str, MagicMock] = {}
    orig_loc = page.locator.side_effect

    def track(sel: str) -> MagicMock:
        m = orig_loc(sel)
        m.inner_text = AsyncMock(return_value=f"text:{sel}")
        created[sel] = m
        return m

    page.locator = MagicMock(side_effect=track)
    steps = [
        {"op": "fill", "target": {"ref": "64"}, "value": "01"},
        {"op": "press", "value": "Enter"},
        {"op": "extract", "target": {"css": "form"}, "attr": "innerText", "key": "form_text"},
        {"op": "extract", "target": {"css": "[role='listbox']"}, "attr": "innerText", "key": "options"},
    ]
    res = asyncio.run(run_batch_steps(page, steps, compact=True))
    assert res["status"] == "DONE"
    assert res["steps_ok"] == 4
    created['[data-mcp-idx="64"]'].fill.assert_awaited_with("01", timeout=6000)
    page.keyboard.press.assert_awaited_with("Enter")
    assert res["extracted"] == {"form_text": "text:form", "options": "text:[role='listbox']"}


def test_parse_dks_tsv_pipe_or() -> None:
    tsv = "\n".join(
        [
            "id\tx\ty\tw\th\tkind\tparent\tdepth\tverified\tconfidence\ttext\ttags",
            "0\t10\t20\t80\t20\tText\t0\t1\t1\t0.95\tFinish Profile\t",
            "1\t10\t50\t80\t20\tText\t0\t1\t1\t0.95\tAutofill\t",
            "2\t10\t80\t80\t20\tText\t0\t1\t1\t0.95\tUnrelated\t",
        ]
    )
    filtered = filter_dks_tsv(tsv, kind="Text", query="Finish Profile|Autofill", compact=True)
    assert "Finish Profile" in filtered
    assert "Autofill" in filtered
    assert "Unrelated" not in filtered


def test_profile_backed_ats_macros_and_url_matching() -> None:
    from macros import list_macro_specs, match_macros_for_url

    specs = list_macro_specs()
    assert len(specs) == len(list_macros()) >= 21
    assert any(s.startswith("greenhouse_fill_standard |") for s in specs)

    assert "greenhouse_fill_standard" in match_macros_for_url("https://job-boards.greenhouse.io/usafacts/jobs/1")
    wd_matches = match_macros_for_url("https://toyota.wd503.myworkdayjobs.com/TMNA_College")
    assert {"workday_create_account", "workday_upload_resume", "workday_fill_my_info", "workday_fill_experience"}.issubset(set(wd_matches))
    assert "gforms_upload_picker" in match_macros_for_url("https://docs.google.com/forms/d/e/123/formResponse")

    # Zero-arg expansion via applicant_profile.json
    gh_steps = expand_macro("greenhouse_fill_standard", {})
    assert any(s.get("text") == "Dustin" for s in gh_steps)
    assert any(s.get("text") == "Kever-Smith" for s in gh_steps)
    assert any(s.get("text") == "dustinkeversmith+jobs@gmail.com" for s in gh_steps)

    wd_exp = expand_macro("workday_fill_experience", {})
    assert any(s.get("text") == "Beach Merchant Marketing" for s in wd_exp)
    assert any(s.get("text") == "2022" for s in wd_exp)
    assert any(s.get("text") == "2025" for s in wd_exp)

    gf_steps = expand_macro("gforms_upload_picker", {})
    assert gf_steps[1]["target"]["frame_url"] == "picker"


def test_collect_page_feedback_dom_filter_and_ocr_fallback(monkeypatch) -> None:
    page = _make_mock_page("https://work.mercor.com/login")
    page.evaluate = AsyncMock(
        return_value=[
            {"text": "Email address", "strong": False},
            {"text": "Magic link already sent", "strong": True},
            {"text": "Too many attempts, try again later", "strong": False},
            {"text": "Login", "strong": False},
        ]
    )
    hits = asyncio.run(collect_page_feedback(page, ocr_fallback=True))
    assert hits == ["Magic link already sent", "Too many attempts, try again later"]

    # When DOM returns nothing, fall back to CPU-local dks.exe OCR
    page_empty = _make_mock_page("https://work.mercor.com/login")
    page_empty.evaluate = AsyncMock(side_effect=lambda js, *a: [] if "visitRoot" in js else "Login")
    monkeypatch.setattr(
        batch_runner,
        "capture_screen_ocr_matches",
        AsyncMock(
            return_value={
                "matches": [
                    {"text": "Login"},
                    {"text": "Magic link already sent to your email"},
                ]
            }
        ),
    )
    ocr_hits = asyncio.run(collect_page_feedback(page_empty, ocr_fallback=True))
    assert ocr_hits == ["[ocr] Magic link already sent to your email"]

    # assert_no_error reports OCR-detected error cleanly in batch output
    res_err = asyncio.run(
        run_batch_steps(page_empty, [{"op": "assert_no_error"}], stop_on_error=True, compact=True, auto_scan_feedback=False)
    )
    assert res_err["status"] == "ERROR"
    assert "AssertionError" in res_err["error"]
    assert "Magic link already sent" in res_err["error"]


def test_run_batch_auto_scan_feedback_token_efficient(monkeypatch) -> None:
    page = _make_mock_page("https://work.mercor.com/login")
    monkeypatch.setattr(
        batch_runner,
        "collect_page_feedback",
        AsyncMock(return_value=["Too many attempts, try again later"]),
    )
    res_with_err = asyncio.run(
        run_batch_steps(page, [{"op": "click", "target": {"css": "button"}}], compact=True)
    )
    assert res_with_err["page_feedback"] == ["Too many attempts, try again later"]

    # Clean submit omits page_feedback completely (zero extra tokens)
    monkeypatch.setattr(batch_runner, "collect_page_feedback", AsyncMock(return_value=[]))
    res_clean = asyncio.run(
        run_batch_steps(page, [{"op": "click", "target": {"css": "button"}}], compact=True)
    )
    assert "page_feedback" not in res_clean


def test_wotc_and_oracle_otp_macros() -> None:
    from macros import match_macros_for_url
    import pytest

    assert "ey_wotc_complete" in match_macros_for_url("https://wotcgs.ey.com/Public/Survey/ScoutEntryPage.aspx")
    wotc_steps = expand_macro("ey_wotc_complete", {"auto_esign": True})
    assert any(s.get("op") == "click" and s.get("target", {}).get("css") == 'input[value="eSign and Continue"]' for s in wotc_steps)
    wotc_no_sign = expand_macro("ey_wotc_complete", {"auto_esign": False})
    assert not any(s.get("op") == "click" and s.get("target", {}).get("css") == 'input[value="eSign and Continue"]' for s in wotc_no_sign)

    assert "oracle_portal_email_signin" in match_macros_for_url("https://eofd.fa.us6.oraclecloud.com/hcmUI/CandidateExperience")
    signin_steps = expand_macro("oracle_portal_email_signin")
    assert signin_steps[0]["text"] == "dustinkeversmith+jobs@gmail.com"

    otp_steps = expand_macro("oracle_otp_verify", {"code": "992041"})
    digit_fills = [s for s in otp_steps if s.get("op") == "fill"]
    assert [s["text"] for s in digit_fills] == ["9", "9", "2", "0", "4", "1"]
    with pytest.raises(ValueError):
        expand_macro("oracle_otp_verify", {"code": "123"})

"""Reusable, parameterized browser macro templates learned from live web-ops runs."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Callable

MacroBuilder = Callable[[dict[str, Any]], list[dict[str, Any]]]
_CAREER_ROOT = Path(__file__).resolve().parent.parent
_PROFILE_PATH = _CAREER_ROOT / "deliverables" / "resumes" / "applicant_profile.json"


def _load_profile_defaults(use_osu_email: bool = False) -> dict[str, Any]:
    """Load verified applicant_profile.json defaults for zero-arg ATS macro expansion."""
    if not _PROFILE_PATH.exists():
        return {}
    try:
        prof = json.loads(_PROFILE_PATH.read_text(encoding="utf-8"))
    except Exception:
        return {}

    emails = prof.get("emails") or {}
    loc = prof.get("location") or {}
    links = prof.get("links") or {}
    edus = prof.get("education") or []
    osu = edus[0] if edus else {}
    works = prof.get("work_experience") or []
    work0 = works[0] if works else {}
    wotc = (prof.get("application_defaults") or {}).get("wotc") or {}
    resume_rel = str(prof.get("resume_pdf") or "")
    resume_abs = str((_CAREER_ROOT / resume_rel).resolve()) if resume_rel else ""

    email = str(emails.get("school" if use_osu_email else "jobs") or emails.get("jobs") or "")
    return {
        "first": str(prof.get("first_name") or ""),
        "last": str(prof.get("last_name") or ""),
        "full_name": str(prof.get("full_name") or ""),
        "email": email,
        "phone": str(prof.get("phone") or ""),
        "phone_country_code": str(prof.get("phone_country_code") or "+1"),
        "street_address": str(loc.get("street_address") or ""),
        "city": str(loc.get("city") or ""),
        "state": str(loc.get("state") or ""),
        "zip": str(loc.get("zip") or ""),
        "county": str(loc.get("county") or ""),
        "school": str(osu.get("institution") or "Oregon State University"),
        "degree": "Bachelor",
        "discipline": "Computer Science",
        "grad_month": str(osu.get("expected_graduation_month") or "June"),
        "grad_year": str(osu.get("expected_graduation_year") or "2027"),
        "gpa": str(osu.get("gpa") or "3.1"),
        "linkedin": str(links.get("linkedin") or ""),
        "website": str(links.get("portfolio") or ""),
        "github": str(links.get("github") or ""),
        "resume_path": resume_abs,
        "company": str(work0.get("company") or ""),
        "job_title": str(work0.get("title") or ""),
        "start_month": str(work0.get("start_month") or ""),
        "start_year": str(work0.get("start_year") or ""),
        "end_month": str(work0.get("end_month") or ""),
        "end_year": str(work0.get("end_year") or ""),
        "snap_past_year": bool(wotc.get("snap_past_year", True)),
    }


def _google_rename(p: dict[str, Any]) -> list[dict[str, Any]]:
    authuser = int(p.get("authuser", 0))
    first = str(p["first"])
    last = str(p["last"])
    return [
        {"op": "goto", "url": f"https://myaccount.google.com/u/{authuser}/profile/name/edit"},
        {"op": "wait", "target": {"css": "input[type='text']:visible >> nth=0"}},
        {"op": "fill", "target": {"css": "input[type='text']:visible >> nth=0"}, "text": first},
        {"op": "fill", "target": {"css": "input[type='text']:visible >> nth=1"}, "text": last},
        {"op": "click", "target": {"role": "button", "name": "Save"}},
        {"op": "wait", "url_not_contains": "/name/edit", "timeout_ms": 10000},
    ]


def _google_rotate_password(p: dict[str, Any]) -> list[dict[str, Any]]:
    authuser = int(p.get("authuser", 0))
    item = str(p["item"])
    return [
        {"op": "goto", "url": f"https://myaccount.google.com/u/{authuser}/signinoptions/password"},
        {"op": "wait", "target": {"css": "input[type='password']:visible >> nth=0"}},
        {"op": "vault_fill", "item": item, "field": "password", "target": {"css": "input[type='password']:visible >> nth=0"}},
        {"op": "vault_fill", "item": item, "field": "password", "target": {"css": "input[type='password']:visible >> nth=1"}},
        {"op": "click", "target": {"role": "button", "name": "Change password"}},
        {"op": "wait", "url_not_contains": "/signinoptions/password", "timeout_ms": 12000},
    ]


def _github_upload_avatar(p: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        {"op": "goto", "url": "https://github.com/settings/profile"},
        {"op": "upload", "target": {"css": "input#avatar_upload"}, "path": str(p["image_path"]), "max_kb": int(p.get("max_kb", 950))},
        {"op": "wait", "target": {"role": "button", "name": "Set new profile picture"}, "timeout_ms": 10000},
        {"op": "click", "target": {"role": "button", "name": "Set new profile picture"}},
        {"op": "wait_hidden", "target": {"role": "button", "name": "Set new profile picture"}, "timeout_ms": 10000},
        {"op": "assert_no_error", "css": ".flash-error, [role='alert']"},
    ]


def _github_update_profile(p: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        {"op": "goto", "url": "https://github.com/settings/profile"},
        {"op": "fill", "target": {"label": "Name"}, "text": str(p["name"])},
        {"op": "fill", "target": {"label": "Bio"}, "text": str(p["bio"])},
        {"op": "fill", "target": {"label": "Location"}, "text": str(p["location"])},
        {"op": "fill", "target": {"label": "URL"}, "text": str(p["url"])},
        {
            "op": "wait_response",
            "method": "POST",
            "status_ok": True,
            "timeout_ms": 10000,
            "action": {"op": "click", "target": {"role": "button", "name": "Update profile"}},
        },
        {"op": "assert_no_error", "css": ".flash-error, [role='alert']"},
    ]


def _x_update_profile(p: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        {"op": "goto", "url": "https://x.com/settings/profile"},
        {"op": "wait", "target": {"css": "input[name='displayName']"}},
        {"op": "fill", "target": {"css": "input[name='displayName']"}, "text": str(p["name"])},
        {"op": "fill", "target": {"css": "textarea[name='description']"}, "text": str(p["bio"])},
        {"op": "fill", "target": {"css": "input[name='location']"}, "text": str(p["location"])},
        {"op": "fill", "target": {"css": "input[name='url']"}, "text": str(p["url"])},
        {"op": "click", "target": {"role": "button", "name": "Save"}},
        {"op": "wait_hidden", "target": {"css": "input[name='displayName']"}, "timeout_ms": 10000},
    ]


def _x_change_handle(p: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        {"op": "goto", "url": "https://x.com/settings/screen_name"},
        {"op": "wait", "target": {"css": "input[name='typedScreenName']"}},
        {"op": "fill", "target": {"css": "input[name='typedScreenName']"}, "text": str(p["handle"]).lstrip("@")},
        {
            "op": "wait_response",
            "method": "POST",
            "status_ok": True,
            "timeout_ms": 10000,
            "action": {"op": "click", "target": {"role": "button", "name": "Save"}},
        },
    ]


def _x_delete_top_post(p: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        {"op": "click", "target": {"css": "article [data-testid='caret'] >> nth=0"}},
        {"op": "wait", "target": {"css": "[role='menuitem']:has-text('Delete')"}},
        {"op": "click", "target": {"css": "[role='menuitem']:has-text('Delete')"}},
        {"op": "wait", "target": {"css": "[data-testid='confirmationSheetConfirm']"}},
        {"op": "click", "target": {"css": "[data-testid='confirmationSheetConfirm']"}},
        {"op": "wait_hidden", "target": {"css": "[data-testid='confirmationSheetConfirm']"}, "timeout_ms": 8000},
    ]


def _x_delete_posts(p: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        {
            "op": "repeat",
            "while_target": {"css": "article [data-testid='caret'] >> nth=0"},
            "max_iters": int(p.get("max_iters", 10)),
            "stop_when_missing": True,
            "check_gate_each_iter": True,
            "delay_ms": int(p.get("delay_ms", 250)),
            "steps": _x_delete_top_post(p),
        }
    ]


def _youtube_open_studio(p: dict[str, Any]) -> list[dict[str, Any]]:
    channel_id = str(p["channel_id"])
    section = str(p.get("section", "editing/profile")).lstrip("/")
    email = str(p.get("email", "corphest@gmail.com"))
    target_url = f"https://studio.youtube.com/channel/{channel_id}/{section}"
    return [
        {"op": "goto", "url": f"https://accounts.google.com/AccountChooser?continue={target_url}"},
        {"op": "wait", "target": {"text": email}, "timeout_ms": 8000},
        {"op": "click", "target": {"text": email}},
        {"op": "wait", "url_contains": "studio.youtube.com", "timeout_ms": 15000},
    ]


def _youtube_unsubscribe_one(p: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        {"op": "click", "target": {"css": "button:has-text('Subscribed') >> nth=0"}},
        {"op": "wait", "target": {"text": "Unsubscribe", "visible": True}},
        {"op": "click", "target": {"text": "Unsubscribe", "visible": True}},
        {"op": "wait", "target": {"role": "button", "name": "Unsubscribe"}},
        {"op": "click", "target": {"role": "button", "name": "Unsubscribe"}},
        {"op": "wait_hidden", "target": {"role": "button", "name": "Unsubscribe"}, "timeout_ms": 8000},
    ]


def _youtube_unsubscribe_many(p: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        {
            "op": "repeat",
            "while_target": {"css": "button:has-text('Subscribed') >> nth=0"},
            "max_iters": int(p.get("max_iters", 10)),
            "stop_when_missing": True,
            "check_gate_each_iter": True,
            "delay_ms": int(p.get("delay_ms", 250)),
            "steps": _youtube_unsubscribe_one(p),
        }
    ]


def _facebook_page_update_website(p: dict[str, Any]) -> list[dict[str, Any]]:
    slug = str(p["page_slug"])
    return [
        {"op": "goto", "url": f"https://www.facebook.com/{slug}/about_contact_and_basic_info"},
        {"op": "wait", "target": {"aria": "Edit websites"}},
        {"op": "click", "target": {"aria": "Edit websites"}},
        {"op": "wait", "target": {"css": "input[type='text']:visible, input[type='url']:visible >> nth=0"}},
        {"op": "fill", "target": {"css": "input[type='text']:visible, input[type='url']:visible >> nth=0"}, "text": str(p["url"])},
        {"op": "click", "target": {"role": "button", "name": "Save"}},
        {"op": "wait_hidden", "target": {"role": "button", "name": "Save"}, "timeout_ms": 8000},
    ]


def _facebook_page_upload_avatar(p: dict[str, Any]) -> list[dict[str, Any]]:
    slug = str(p["page_slug"])
    return [
        {"op": "goto", "url": f"https://www.facebook.com/{slug}/"},
        {"op": "wait", "target": {"aria": "Profile picture actions"}},
        {"op": "click", "target": {"aria": "Profile picture actions"}},
        {"op": "wait", "target": {"text": "Choose profile picture"}},
        {"op": "click", "target": {"text": "Choose profile picture"}},
        {"op": "wait", "target": {"text": "Upload photo"}},
        {"op": "upload", "target": {"text": "Upload photo"}, "path": str(p["image_path"]), "max_kb": int(p.get("max_kb", 950))},
        {"op": "wait", "target": {"role": "button", "name": "Save"}, "timeout_ms": 10000},
        {"op": "click", "target": {"role": "button", "name": "Save"}},
        {"op": "wait_hidden", "target": {"role": "button", "name": "Save"}, "timeout_ms": 10000},
    ]


def _facebook_page_rename_ocr(p: dict[str, Any]) -> list[dict[str, Any]]:
    edit_step: dict[str, Any] = {
        "op": "screen_click_text",
        "query": str(p.get("edit_label", "Name")),
        "use_browser_screenshot": True,
    }
    if "offset_x" in p:
        edit_step["offset_x"] = int(p["offset_x"])
    if "offset_y" in p:
        edit_step["offset_y"] = int(p["offset_y"])

    steps: list[dict[str, Any]] = []
    if p.get("navigate", False):
        steps.append({"op": "goto", "url": "https://www.facebook.com/settings/?tab=pages"})
        steps.append({"op": "wait", "target": {"text": "Name"}, "timeout_ms": 8000})

    steps.extend(
        [
            edit_step,
            {"op": "screen_type", "text": str(p["new_name"]), "select_all_first": True},
            {
                "op": "screen_click_text",
                "query": str(p.get("submit_label", "Review change")),
                "use_browser_screenshot": True,
            },
        ]
    )
    return steps


def _linkedin_update_headline(p: dict[str, Any]) -> list[dict[str, Any]]:
    slug = str(p.get("profile_slug", "dustin-kever-smith"))
    return [
        {"op": "goto", "url": f"https://www.linkedin.com/in/{slug}/edit/intro/"},
        {"op": "wait", "target": {"aria": "Headline"}},
        {"op": "fill", "target": {"aria": "Headline"}, "text": str(p["headline"])},
        {"op": "click", "target": {"role": "button", "name": "Save"}},
        {"op": "wait_hidden", "target": {"aria": "Headline"}, "timeout_ms": 10000},
    ]


def _greenhouse_fill_standard(p: dict[str, Any]) -> list[dict[str, Any]]:
    steps: list[dict[str, Any]] = [
        {"op": "fill", "target": {"label": "First Name*"}, "text": str(p["first"])},
        {"op": "fill", "target": {"label": "Last Name*"}, "text": str(p["last"])},
        {"op": "fill", "target": {"label": "Email*"}, "text": str(p["email"])},
        {"op": "fill", "target": {"label": "Phone"}, "text": str(p["phone"])},
        {"op": "upload", "target": {"css": "input[type='file'] >> nth=0"}, "path": str(p["resume_path"]), "max_kb": 0},
        {"op": "select_combobox", "target": {"label": "School*"}, "text": str(p["school"])},
        {"op": "select_combobox", "target": {"label": "Degree*"}, "text": str(p.get("degree", "Bachelor"))},
        {"op": "select_combobox", "target": {"label": "Discipline*"}, "text": str(p.get("discipline", "Computer Science"))},
        {"op": "select_combobox", "target": {"label": "End date month*"}, "text": str(p.get("grad_month", "June"))},
        {"op": "fill", "target": {"label": "End date year*"}, "text": str(p.get("grad_year", "2027"))},
    ]
    if p.get("linkedin"):
        steps.append({"op": "fill", "target": {"label": "LinkedIn Profile"}, "text": str(p["linkedin"])})
    if p.get("website"):
        steps.append({"op": "fill", "target": {"label": "Website"}, "text": str(p["website"])})
    return steps


def _workday_create_account(p: dict[str, Any]) -> list[dict[str, Any]]:
    item = str(p.get("item", "Workday"))
    return [
        {"op": "fill", "target": {"label": "Email Address*"}, "text": str(p["email"])},
        {"op": "vault_fill", "item": item, "field": "password", "target": {"label": "Password*"}},
        {"op": "vault_fill", "item": item, "field": "password", "target": {"label": "Verify New Password*"}},
        {"op": "click", "target": {"role": "button", "name": "Create Account"}},
    ]


def _workday_upload_resume(p: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        {"op": "upload", "target": {"css": "input[type='file'] >> nth=0"}, "path": str(p["resume_path"]), "max_kb": 0},
        {"op": "wait", "target": {"role": "button", "name": "Continue"}, "timeout_ms": 10000},
        {"op": "click", "target": {"role": "button", "name": "Continue"}},
    ]


def _workday_fill_my_info(p: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        {"op": "fill", "target": {"label": "Address Line 1*"}, "text": str(p["street_address"])},
        {"op": "fill", "target": {"label": "Postal Code*"}, "text": str(p["zip"])},
        {"op": "fill", "target": {"label": "County*"}, "text": str(p["county"])},
    ]


def _workday_fill_experience(p: dict[str, Any]) -> list[dict[str, Any]]:
    steps: list[dict[str, Any]] = [
        {"op": "fill", "target": {"label": "Company*"}, "text": str(p["company"])},
        {"op": "fill", "target": {"css": "[data-automation-id='dateSectionMonth-input'] >> nth=0"}, "text": str(p["start_month"])},
        {"op": "fill", "target": {"css": "[data-automation-id='dateSectionYear-input'] >> nth=0"}, "text": str(p["start_year"])},
        {"op": "fill", "target": {"css": "[data-automation-id='dateSectionMonth-input'] >> nth=1"}, "text": str(p["end_month"])},
        {"op": "fill", "target": {"css": "[data-automation-id='dateSectionYear-input'] >> nth=1"}, "text": str(p["end_year"])},
        {"op": "fill", "target": {"label": "Overall Result (GPA)"}, "text": str(p["gpa"])},
    ]
    if p.get("linkedin"):
        steps.append({"op": "fill", "target": {"label": "Please provide your LinkedIn profile URL"}, "text": str(p["linkedin"])})
    return steps


def _gforms_upload_picker(p: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        {"op": "click", "target": {"text": "Add file"}},
        {
            "op": "upload",
            "target": {"css": "input[type='file'] >> nth=0", "frame_url": "picker"},
            "path": str(p["resume_path"]),
            "max_kb": 0,
        },
        {"op": "wait", "target": {"aria": "Remove file"}, "timeout_ms": 12000},
    ]


def _ey_wotc_complete(p: dict[str, Any]) -> list[dict[str, Any]]:
    snap_yes = bool(p.get("snap_past_year", True))
    snap_sel = 'input[type="radio"][value$="Y"], label:has-text("Yes") >> nth=0' if snap_yes else 'input[type="radio"][value$="N"], label:has-text("No") >> nth=0'
    no_sel = 'input[type="radio"][value$="N"], label:has-text("No") >> nth=0'
    next_btn = 'input[value="Next"]'
    steps: list[dict[str, Any]] = [
        {"op": "click", "target": {"css": 'input[type="submit"]'}},
        {"op": "wait", "target": {"css": no_sel}, "timeout_ms": 10000},
        # Q1: Worked for employer previously -> No
        {"op": "click", "target": {"css": no_sel}},
        {"op": "wait", "target": {"css": next_btn}, "timeout_ms": 5000},
        {"op": "click", "target": {"css": next_btn}},
        {"op": "wait", "target": {"css": no_sel}, "timeout_ms": 10000},
        # Q2: Unemployed before applying -> No
        {"op": "click", "target": {"css": no_sel}},
        {"op": "wait", "target": {"css": next_btn}, "timeout_ms": 5000},
        {"op": "click", "target": {"css": next_btn}},
        {"op": "wait", "target": {"css": 'input[value="WOTCTANF2YRN"]'}, "timeout_ms": 10000},
        # Q3: TANF 2 yrs & 18 mos -> No / No
        {"op": "click", "target": {"css": 'input[value="WOTCTANF2YRN"]'}},
        {"op": "wait", "target": {"css": 'input[value="WOTCTANFN"]'}, "timeout_ms": 5000},
        {"op": "click", "target": {"css": 'input[value="WOTCTANFN"]'}},
        {"op": "wait", "target": {"css": next_btn}, "timeout_ms": 5000},
        {"op": "click", "target": {"css": next_btn}},
        {"op": "wait", "target": {"css": snap_sel}, "timeout_ms": 10000},
        # Q4: SNAP in past year -> profile default (Yes)
        {"op": "click", "target": {"css": snap_sel}},
        {"op": "wait", "target": {"css": next_btn}, "timeout_ms": 5000},
        {"op": "click", "target": {"css": next_btn}},
        {"op": "wait", "target": {"css": no_sel}, "timeout_ms": 10000},
        # Q5: Military veteran -> No
        {"op": "click", "target": {"css": no_sel}},
        {"op": "wait", "target": {"css": next_btn}, "timeout_ms": 5000},
        {"op": "click", "target": {"css": next_btn}},
        {"op": "wait", "target": {"css": no_sel}, "timeout_ms": 10000},
        # Q6: Disability agency training -> No
        {"op": "click", "target": {"css": no_sel}},
        {"op": "wait", "target": {"css": next_btn}, "timeout_ms": 5000},
        {"op": "click", "target": {"css": next_btn}},
        {"op": "wait", "target": {"css": no_sel}, "timeout_ms": 10000},
        # Q7: SSI in last 3 months -> No
        {"op": "click", "target": {"css": no_sel}},
        {"op": "wait", "target": {"css": next_btn}, "timeout_ms": 5000},
        {"op": "click", "target": {"css": next_btn}},
        {"op": "wait", "target": {"css": next_btn}, "timeout_ms": 10000},
        # 90% Complete -> Next
        {"op": "click", "target": {"css": next_btn}},
        {"op": "wait", "target": {"css": 'input[value="eSign and Continue"]'}, "timeout_ms": 10000},
    ]
    if p.get("auto_esign", True):
        steps.extend(
            [
                {"op": "click", "target": {"css": 'input[value="eSign and Continue"]'}},
                {"op": "wait_hidden", "target": {"css": 'input[value="eSign and Continue"]'}, "timeout_ms": 10000},
                {"op": "extract", "target": {"css": "body"}, "attr": "innerText", "key": "wotc_confirmation"},
            ]
        )
    return steps


def _oracle_portal_email_signin(p: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        {"op": "fill", "target": {"css": 'input[name="primary-email"]'}, "text": str(p["email"])},
        {"op": "click", "target": {"css": 'button:has-text("NEXT")'}},
        {"op": "wait", "target": {"css": 'input[aria-label*="digit 1"]'}, "timeout_ms": 10000},
    ]


def _oracle_otp_verify(p: dict[str, Any]) -> list[dict[str, Any]]:
    code = str(p.get("code", "")).strip()
    if len(code) != 6 or not code.isdigit():
        raise ValueError(f"oracle_otp_verify requires a 6-digit 'code', got {code!r}")
    steps: list[dict[str, Any]] = [
        {"op": "fill", "target": {"css": f'input[aria-label*="digit {i + 1}"]'}, "text": ch}
        for i, ch in enumerate(code)
    ]
    steps.extend(
        [
            {"op": "click", "target": {"css": 'button:has-text("VERIFY")'}},
            {"op": "wait_hidden", "target": {"css": 'button:has-text("VERIFY")'}, "timeout_ms": 10000},
            {"op": "extract", "target": {"css": "main, body"}, "attr": "innerText", "key": "portal_text"},
        ]
    )
    return steps


MACROS: dict[str, MacroBuilder] = {
    "google_rename": _google_rename,
    "google_rotate_password": _google_rotate_password,
    "github_upload_avatar": _github_upload_avatar,
    "github_update_profile": _github_update_profile,
    "greenhouse_fill_standard": _greenhouse_fill_standard,
    "workday_create_account": _workday_create_account,
    "workday_upload_resume": _workday_upload_resume,
    "workday_fill_my_info": _workday_fill_my_info,
    "workday_fill_experience": _workday_fill_experience,
    "gforms_upload_picker": _gforms_upload_picker,
    "ey_wotc_complete": _ey_wotc_complete,
    "oracle_portal_email_signin": _oracle_portal_email_signin,
    "oracle_otp_verify": _oracle_otp_verify,
    "x_update_profile": _x_update_profile,
    "x_change_handle": _x_change_handle,
    "x_delete_top_post": _x_delete_top_post,
    "x_delete_posts": _x_delete_posts,
    "youtube_open_studio": _youtube_open_studio,
    "youtube_unsubscribe_one": _youtube_unsubscribe_one,
    "youtube_unsubscribe_many": _youtube_unsubscribe_many,
    "facebook_page_update_website": _facebook_page_update_website,
    "facebook_page_upload_avatar": _facebook_page_upload_avatar,
    "facebook_page_rename_ocr": _facebook_page_rename_ocr,
    "linkedin_update_headline": _linkedin_update_headline,
}

MACRO_SPECS: dict[str, dict[str, Any]] = {
    "greenhouse_fill_standard": {"urls": ("greenhouse.io",), "params": (), "summary": "Fill Greenhouse standard contact, resume PDF, OSU edu, links (profile defaults)"},
    "workday_create_account": {"urls": ("myworkdayjobs.com",), "params": ("item",), "summary": "Fill Workday Create Account email + Bitwarden password & submit"},
    "workday_upload_resume": {"urls": ("myworkdayjobs.com",), "params": (), "summary": "Upload resume PDF on Workday autofillWithResume & click Continue"},
    "workday_fill_my_info": {"urls": ("myworkdayjobs.com",), "params": (), "summary": "Fill Workday My Information street address, ZIP, county (profile defaults)"},
    "workday_fill_experience": {"urls": ("myworkdayjobs.com",), "params": (), "summary": "Fill Workday Beach Merchant dates (01/2022-01/2025), GPA 3.1, LinkedIn"},
    "gforms_upload_picker": {"urls": ("docs.google.com/forms",), "params": (), "summary": "Click Add file & upload resume PDF via cross-origin Drive picker"},
    "ey_wotc_complete": {"urls": ("wotcgs.ey.com",), "params": (), "summary": "Complete & eSign EY WOTC tax credit survey using verified profile defaults"},
    "oracle_portal_email_signin": {"urls": ("oraclecloud.com",), "params": (), "summary": "Enter routed email on Oracle Cloud Candidate Portal & trigger OTP"},
    "oracle_otp_verify": {"urls": ("oraclecloud.com",), "params": ("code",), "summary": "Fill 6-digit Oracle Cloud OTP boxes & click VERIFY"},
    "google_rename": {"urls": ("myaccount.google.com",), "params": ("first", "last", "authuser"), "summary": "Rename Google account"},
    "google_rotate_password": {"urls": ("myaccount.google.com",), "params": ("item", "authuser"), "summary": "Rotate Google password via Bitwarden"},
    "github_upload_avatar": {"urls": ("github.com/settings/profile",), "params": ("image_path",), "summary": "Upload GitHub avatar"},
    "github_update_profile": {"urls": ("github.com/settings/profile",), "params": ("name", "bio", "location", "url"), "summary": "Update GitHub profile"},
    "x_update_profile": {"urls": ("x.com/settings/profile",), "params": ("name", "bio", "location", "url"), "summary": "Update X profile"},
    "x_change_handle": {"urls": ("x.com/settings/screen_name",), "params": ("handle",), "summary": "Change X handle"},
    "x_delete_top_post": {"urls": ("x.com",), "params": (), "summary": "Delete top X post"},
    "x_delete_posts": {"urls": ("x.com",), "params": ("max_iters",), "summary": "Loop-delete X posts"},
    "youtube_open_studio": {"urls": ("studio.youtube.com",), "params": ("channel_id",), "summary": "Open YouTube Studio"},
    "youtube_unsubscribe_one": {"urls": ("youtube.com/feed/channels",), "params": (), "summary": "Unsubscribe top YouTube channel"},
    "youtube_unsubscribe_many": {"urls": ("youtube.com/feed/channels",), "params": ("max_iters",), "summary": "Loop-unsubscribe YouTube channels"},
    "facebook_page_update_website": {"urls": ("facebook.com",), "params": ("slug", "website"), "summary": "Update FB Page website"},
    "facebook_page_upload_avatar": {"urls": ("facebook.com",), "params": ("slug", "image_path"), "summary": "Upload FB Page avatar"},
    "facebook_page_rename_ocr": {"urls": ("facebook.com",), "params": ("new_name",), "summary": "Rename FB Page via OCR"},
    "linkedin_update_headline": {"urls": ("linkedin.com",), "params": ("headline",), "summary": "Update LinkedIn headline"},
}


def list_macros() -> list[str]:
    """Return sorted names of all registered browser macros."""
    return sorted(MACROS.keys())


def list_macro_specs() -> list[str]:
    """Return compact 1-line signatures (name | urls | req_params | summary) for all macros."""
    lines: list[str] = []
    for name in sorted(MACROS.keys()):
        spec = MACRO_SPECS.get(name, {})
        urls = ",".join(spec.get("urls") or ()) or "*"
        params = ",".join(spec.get("params") or ()) or "none (profile defaults)"
        summary = spec.get("summary", "")
        lines.append(f"{name} | {urls} | params={params} | {summary}")
    return lines


def match_macros_for_url(url: str) -> list[str]:
    """Return sorted macro names whose url_patterns match the given URL."""
    u = (url or "").lower()
    if not u:
        return []
    matched: list[str] = []
    for name in sorted(MACROS.keys()):
        patterns = (MACRO_SPECS.get(name) or {}).get("urls") or ()
        if any(pat.lower() in u for pat in patterns):
            matched.append(name)
    return matched


def expand_macro(name: str, params: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    """Expand a named macro template with applicant_profile defaults + caller params."""
    builder = MACROS.get(name)
    if builder is None:
        raise KeyError(f"Unknown macro {name!r}. Available: {list_macros()}")
    caller = dict(params or {})
    merged = _load_profile_defaults(use_osu_email=bool(caller.get("use_osu_email", False)))
    merged.update({k: v for k, v in caller.items() if v is not None})
    return builder(merged)

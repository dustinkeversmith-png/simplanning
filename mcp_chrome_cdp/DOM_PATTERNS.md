# Learned DOM Patterns & Selector Shortcuts (`DOM_PATTERNS.md`)

Quick-reference memoization log for platform DOM quirks, hidden-element traps, and verified shortcuts. Whenever a new platform hurdle is solved, record the pattern here and add/update its macro in [macros.py](macros.py).

## Google Accounts (`myaccount.google.com`, `accounts.google.com`)
- **Hidden search input trap:** Top search bar puts an invisible `input[type='text']` at `nth=0`. Always add `visible: true` (or `:visible`) to input selectors.
- **SMS challenge lag (`adb` vs `messages.google.com/web`):** Wait `>= 6000ms` after clicking `Send` or `Get code`, prioritize `adb` (`Row: 0`), and pass `ignore_codes` for previously used codes.
- **Channel / Account routing (`/oops`):** Direct `youtube.com` URLs default to `authuser=0`. Route via `https://accounts.google.com/AccountChooser?continue=<target_url>` and click the target email.

## GitHub (`github.com/settings/profile`)
- **Avatar 1 MB limit:** GitHub silently rejects avatars `> 1 MB`. Always upload with `max_kb: 950` directly to `input#avatar_upload`, wait for the crop modal, click `role="button", name="Set new profile picture"`, and run `assert_no_error` (`.flash-error, [role='alert']`).

## X / Twitter (`x.com`)
- **Search bar vs handle input:** On `/settings/screen_name`, target `input[name='typedScreenName']` explicitly (generic `input[type='text']:visible` hits the search bar).
- **Tweet carets vs Community Notes:** Always scope tweet action menus to `article [data-testid='caret'] >> nth=0` so non-tweet cards are skipped.
- **Profile media:** `input[type='file'] >> nth=0` is the banner; `nth=1` is the avatar; each opens an `Apply` crop modal before `Save`.

## Facebook (`facebook.com`)
- **New Pages `Switch` button:** Use `target: {"aria": "Switch"}` (it is a `div[role="button"]`, not a native `<button>`).
- **Page contact/bio/category:** Edit directly on `https://www.facebook.com/<slug>/about_contact_and_basic_info` (`Edit bio`, `Edit websites`, `Edit categories`).
- **Page Name modal:** Renders inside a cross-origin iframe under `settings/?tab=pages` → `Name`. Use `screen_ocr(use_browser_screenshot=True)` + `screen_click(x, y)` + `screen_type(text, select_all_first=True)` to edit & submit `Review change`.

## YouTube (`youtube.com`, `studio.youtube.com`)
- **Polymer hidden nodes:** YouTube keeps off-screen/closed Polymer menu items in the DOM; scope to visible dropdown containers or `aria-label` attributes.
- **API-First Rule (Bulk Subscriptions):** Clearing 100+ subscriptions via UI Polymer dropdowns is slow and fragile — use **YouTube Data API v3** (`subscriptions.list` + `subscriptions.delete`) via `mcp_gmail/youtube_ops.py` instead.

## Cross-Origin Iframes, Snapshot Diffing & Filtered OCR
- **Shadow DOM & Cross-Origin Iframes:** `browser_snapshot()` traverses open Shadow DOM roots and non-ad `page.frames` via CDP (`f<n>:<idx>` element refs such as `f1:4`), and `browser_click`/`browser_type`/`browser_fill_form`/`browser_select_option`/`browser_vault_autofill`/`browser_find_text` accept `f<n>:<idx>` or `tab_index` directly without extra `browser_select_tab` calls. Inside `browser_run_batch`, `resolve_locator` automatically searches child frames (or target explicitly with `frame_url` / `frame_index`).
- **Terse Monotonic Snapshot Diffs:** Repeated `browser_snapshot(diff=True)` calls on the same URL keep existing `data-mcp-idx` IDs stable and emit only `+added` / `~changed` compact elements (pass `diff=False` for a full listing or `compact=False` for verbose tags).
- **Minimal `compact=True` Batches:** `browser_run_batch(..., compact=True)` returns terminal summary metadata (`status`, `steps_ok`, trimmed `final_url`, hoisted `extracted`/`codes`/`matched_branches`/`loop_iters`) instead of per-step echo logs.
- **Filtered `screen_ocr` & Coordinate Mapping:** `screen_ocr(use_browser_screenshot=True, query=..., roi=..., kind="Text", compact=True)` drops `Container`/`Icon`/empty rows in Python, skips `--packs` unless `with_packs=True`, and translates viewport boxes to desktop `screen_click` coordinates (`click_x,click_y`) using Chrome's screen origin and DPR scale.

## Batch Autonomy, Event Waits & OCR Loops (Tier-2)
- **Event-Driven Waits:** Replace blind sleeps (`wait(ms=...)`) with `wait_hidden`, `wait(url_not_contains=...)`, and `wait_response` (supporting both standalone events and race-free `action` wrappers with `url_contains` / `url_regex` / `method` / `status_ok`).
- **Local Loops (`repeat` / `while_exists`):** Process multi-item UI tasks (`x_delete_posts`, `youtube_unsubscribe_many`) in a single call with `while_target`, `max_iters`, `stop_when_missing=True`, and `check_gate_each_iter=True`.
- **Compound OCR Batch Ops:** Chain `screen_click_text`, `screen_click`, and `screen_type` directly inside `browser_run_batch` and macros (e.g., `facebook_page_rename_ocr`, eliminating per-click LLM turns).
- **Bitwarden In-Memory TTL Cache:** `vault_get_secret` caches non-secret item metadata in RAM for `60s` (never caching TOTP codes) and invalidates automatically on `vault_manage` writes.

## Simplify (`simplify.jobs`)
- **`[role='alert']` false positive:** Simplify renders its page title inside `[role='alert']`, so `assert_no_error` should target form-specific error classes instead of generic `[role='alert']`.
- **Profile Drawers (`?sidebar=...`):** Editing sections opens URL-backed drawers (`?sidebar=personal-info`, `?sidebar=employment-info`, `?sidebar=experience-new`) with `aria="Close"` and `Save`.
- **Employment Info toggles:** `Yes`/`No` radio pills under `Edit Employment Information` match `label:has-text('Yes') >> nth=k` / `label:has-text('No') >> nth=k` (`US = 0`, `Canada = 1`, `UK = 2`, `Sponsorship = 3`).
- **Resume Upload:** `input[type='file']` accepts PDF directly (`max_kb: 0` so PIL image resizing is skipped) and auto-populates Education, Links, and Skills.
- **Right-Side Copilot Widget (`Finish Profile` / `Autofill`):** When DOM clicks on Simplify's injected right-side extension panel fail or miss Shadow DOM buttons, use filtered `screen_ocr(use_browser_screenshot=True, tab_index=..., query="Finish Profile", kind="Text", compact=True)` + `screen_click(x, y)` (or `screen_click_text` in `browser_run_batch`). Clicking `Finish Profile` opens `simplify.jobs/onboarding#onboarding-education`, where `Save and Continue` is gated on required OSU `Start Month` / `Start Year` (and subsequent stepper tabs: `Experience`, `Work Authorization`, `EEO`, `Skills`, `Personal`, `Links`).

## Greenhouse (`job-boards.greenhouse.io`)
- **Async React-Select Dropdowns:** Pressing `Enter` alone on Greenhouse `<input>` comboboxes often misses async-loaded options (like `School*`). Always click the combobox input, fill the search text, wait for `[role="option"]:has-text(...)`, and click it (wrapped in `select_combobox` batch op and `greenhouse_fill_standard` macro).

## Workday (`myworkdayjobs.com`)
- **Account Creation + Bitwarden:** Click `Apply` -> `Autofill with Resume` -> `Create Account`. Generate and save credentials via `browser_vault_manage(action="generate_and_save", ...)` and fill `Password*` / `Verify New Password*` in-memory with `browser_vault_autofill`.
- **Resume Autofill (`apply/autofillWithResume`):** Upload PDF (`max_kb: 0`) to `input[type='file'] >> nth=0` and click `Continue` to auto-populate `My Information` and `My Experience` (`Dustin Kever-Smith`, `Corvallis`, `Oregon`, `541-550-6621`, OSU & Lane CC, Beach Merchant Marketing).
- **Search-Selects & Error Links:** Workday `Country Phone Code*` / `Field of Study` / `How Did You Hear About Us?*` inputs use `[data-automation-id='promptOption']` search popups; clicking `Error-...` buttons at the top of the page scrolls directly to missing fields.
- **`Select One` Dropdowns:** Click the `Select One` button, extract `[role='listbox']:visible` (`attr="innerText"`) if options are unknown, and click `[role='option']:visible:has-text(...)`.
- **`From` / `To` Date Spinbuttons (`MM/YYYY`):** Workday's `Month` / `Year` fields are `[data-automation-id='dateSectionMonth-input']` and `[data-automation-id='dateSectionYear-input']` spinbuttons. `click` can fail with `Element is outside of the viewport`; call `fill` directly on `[data-mcp-idx='...']` with `MM` / `YYYY` digits instead.
- **Unverified Dates:** Workday requires `From*` / `To*` dates for any parsed `Work Experience` block (e.g., Beach Merchant Marketing) before advancing past `My Experience`.

## Google Forms (`docs.google.com/forms`)
- **Cross-Origin Drive Picker (`Add file`):** Clicking `Add file` opens a cross-origin `picker` iframe (`f2:...`). Use `browser_run_batch` `upload` with `frame_url: "picker"` and `target: {"css": "input[type='file'] >> nth=0"}` (`max_kb: 0`) to upload local PDFs directly without manual OS file-dialog interaction.
- **Text & Dropdowns:** `browser_find_text` can return `0` hits on `formResponse` pages; use `extract` on `form` (`attr="innerText"`) to read question prompts, `[role='listbox']` + `[role='option']:visible:has-text(...)` for dropdowns, and `in:date` (`YYYY-MM-DD`) for date inputs.

## `browser_run_batch` & `screen_ocr` Quirks
- **Batch Schema Rules:** `fill` requires `"text"` (not `"value"`); `press` requires `"key"` (not `"value"`); `target` does not accept `{"ref": "..."}` (use `{"css": "[data-mcp-idx='...']"}`); `attr="outerHTML"` returns `null` (HTML attributes only); hidden file inputs should target `input[type='file'] >> nth=0` instead of `[data-mcp-idx='...']`.
- **`screen_ocr` Sequential Rule:** Never call `screen_ocr` in parallel with a `click`/scroll step, on a background tab, or with regex character classes (`[A-Za-z]{4,}`) — run it sequentially on the foreground tab with plain pipe-delimited words (`query="A|B|C"`).

## SimplyHired & Aggregator Redirects (`simplyhired.com`)
- **`/out?r=...` Referer Trap:** Navigating directly to an extracted `/out?r=...` URL drops the `Referer` header and redirects to `https://www.simplyhired.com/`. **Fix:** Either click the job's `Apply` button directly from the live search results pane or go straight to the employer's direct career portal (Oracle Cloud, UKG/SaaShr, Workday), which is 3–5x faster.

## Oracle Cloud Recruiting (`krogerfamilycareers.com`, `egvv.fa.us6.oraclecloud.com`, `eofd.fa.us6.oraclecloud.com`)
- **Hidden Terms Checkbox (`/apply/email`):** The underlying `<input type="checkbox">` is hidden; click `span.apply-flow-input-checkbox__button`. If clicking `label[for='legal-disclaimer-checkbox']` opens a Terms & Conditions modal, click `button:has-text('AGREE')` (all caps) first, then click `NEXT`.
- **6-Digit Email OTP Verification:** Uses 6 separate single-character inputs (`input[aria-label*='digit 1']` through `digit 6`). Oracle emails use the phrase `"one-time pass code"` (not `"verification code"`), so search Gmail with `in:anywhere newer_than:1d` or `"one-time pass code"`. Always use `dustinkeversmith+jobs@gmail.com`; if `"This email address is already used"` appears, click `log in using that email address` and retrieve the 6-digit OTP from Gmail rather than switching to primary email or ad-hoc aliases.
- **Simplify Copilot Drift:** Clicking `Autofill This Page` fills contact/experience/EEO quickly, but can overwrite `Last Name` (`Smith` -> patch to `Kever-Smith`) and `Email Address` (`dustinkeversmith@gmail.com` -> patch to `dustinkeversmith+jobs@gmail.com`).
- **Dependent ZIP/County Autocomplete:** Typing `97333` alone into `ZIP Code *` leaves validation failing (`The ZIP Code field is required`). Select the autocomplete item `97333, Corvallis, Benton, OR` (or `ArrowDown` + `Enter`) so `City`, `State`, and `County` lock cleanly.
- **E-Signature (`Full Name`):** Must match the exact `Legal First Name` + `Last Name` stored in the candidate profile; blur the input (`Tab`) to trigger validation.

## UKG / SaaShr (`secure6.saashr.com` — First Alternative Co-op)
- **Start & Resume Flow:** Click `Type it in myself` -> First/Last/Email -> `Continue` -> `Skip` passkey modal -> Edit Contact & Address (`Save`). Uploading the resume PDF triggers an `"Upload Complete"` modal — click `Populate` to auto-fill Work Experience & Education across the 8-step wizard.
- **Custom Radio Widgets Hidden from DOM Queries:** Some required custom fields (e.g., `Can we contact a current employer?`) do not match standard `<label>`/`<input>` selectors. Scroll the question label into view (`PageDown` or click the label text), run `screen_ocr(use_browser_screenshot=True, query=..., kind="Text", compact=True)` sequentially on the foreground tab, and `screen_click` right below the question label.
- **EEO Step (`4/8`):** Trigger Simplify `Autofill This Page` to populate Gender & Ethnicity automatically, then pick `Citizenship = U.S. Citizen` and `Primary Language = English`.

## Automatic Post-Submit Error & Toast Collector (`mcp_chrome_cdp`)
- **Behavior:** `browser_run_batch(..., auto_scan_feedback=True)` automatically runs `collect_page_feedback(page)` whenever a batch contains a submit action (`click`, `screen_click`, `screen_click_text`, `Enter`) and the URL stays unchanged.
- **Stage 1 (CPU-local DOM + Shadow DOM + Frames):** Scans `[role="alert"]`, `[role="status"]`, `[aria-live]`, `[aria-invalid="true"]`, `[data-sonner-toast]`, `[data-radix-toast-viewport]`, `.Toastify__toast`, `.flash-error`, `.input-row--invalid`, and toast/alert/error/banner/warning classes, filtering by deterministic error/rate-limit keywords (`already sent`, `magic link`, `too many`, `rate limit`, `expired`, `invalid`, etc.).
- **Stage 2 (`dks.exe` Screen OCR Fallback):** If Stage 1 returns nothing, runs `dks.exe` locally with a pipe-OR keyword query on the browser screenshot (`[ocr] ...`) to catch canvas/unlabeled/transient UI messages.
- **Token Efficiency:** Returns `"page_feedback": [...]` **only** when feedback is detected (0 extra tokens on clean submits). Also available explicitly as `{"op": "collect_feedback"}` / `{"op": "scan_errors"}` and inside `assert_no_error`.


### EY WOTC Survey (`wotcgs.ey.com`)
- **ASP.NET Postback Stale DOM:** Clicking any radio option triggers a partial/full postback that detaches `data-mcp-idx` refs. Always use CSS `value` selectors (`input[value="WOTCTANF2YRN"]`, `input[type="radio"][value$="N"]`) + `wait(ms=1200)` between radio clicks, and `input[value="Next"]` / `input[value="eSign and Continue"]` (or `ey_wotc_complete` macro).

### Oracle Cloud 6-Digit OTP (`*.oraclecloud.com`)
- **Individual Digit Boxes:** Never target generic `input[type="text"]` (only fills digit 1). Target `input[aria-label*="digit 1"]`..`digit 6` individually (or `oracle_otp_verify` macro with `params={"code": "123456"}`).

### Gmail Search List (`mail.google.com`)
- **Duplicate Hidden Rows:** Scope thread clicks with `tr.zA:has-text("...") >> visible=true` to avoid scroll-into-view timeouts on background rows.

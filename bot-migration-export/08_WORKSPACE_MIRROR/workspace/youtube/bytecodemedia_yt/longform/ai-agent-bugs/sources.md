# Sources and verification: 5 Bugs AI Coding Agents Ship to Production

## Statistics (only one used, fetched from the primary source on 2026-10-11)
- **Package hallucinations:** Spracklen et al., "We Have a Package for You! A Comprehensive Analysis of Package Hallucinations by Code Generating LLMs", arXiv:2406.10279 (USENIX Security 2025), https://arxiv.org/abs/2406.10279.
  The abstract says: 16 LLMs, 576,000 code samples, "the average percentage of hallucinated packages is at least 5.2% for commercial models and 21.7% for open-source models", with 205,474 unique hallucinated names.
  The narration says: "at least five point two percent ... commercial ... twenty one point seven percent for open source models". On screen: "16 models: 5.2%+ / 21.7% made-up packages".
- **Not used:** the growth plan's Dev Barometer, Stack Overflow and JetBrains figures. They weren't fetched from the primary source for this video, so they're left out.

## Facts (fetched 2026-10-11)
- OWASP Top 10:2025, A01 Broken Access Control is "#1 in the Top Ten" and lists IDOR ("viewing or editing someone else's account by providing its unique identifier"). https://owasp.org/Top10/2025/A01_2025-Broken_Access_Control/ (description line 3 link)
- OWASP Logging Cheat Sheet, "Data to exclude": "Authentication passwords", "Access tokens", "Encryption keys" etc. should usually not be recorded directly in logs. https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html
- PyPI JSON API, 2026-10-11: `flask-jwt-guard` returns 404 (does not exist). `flask-jwt-extended` is at 4.7.4. The video tells viewers not to install unchecked names. The fake name is only shown as the failing example.
- Django `select_related` and SQLAlchemy `selectinload` are the real eager-loading APIs.

## Code: every terminal line on screen is real output
Runnable code is in `verify/` (Python 3 + Flask 3.1.3 + pytest 9.1.1 in `verify/.venv`). Run `verify/run_all.sh` to regenerate `verify/outputs.txt`. `make_script.py` reads the on-screen terminal text straight from that file.
| Bug | Files | Output shown |
|---|---|---|
| 1 | pip (real PyPI) | `ERROR: No matching distribution found for flask-jwt-guard==1.2.0`; `flask-jwt-extended (4.7.4)` |
| 2 | b2/app_bad.py, app_fixed.py, demo.py (Flask test client) | `alice GET /invoices/2 -> 200 {"owner":"bob","total":420}`, then `-> 404`, and `/invoices/1 -> 200` |
| 3 | b3/feed.py (sqlite3, queries counted with set_trace_callback) | `posts: 100  queries: 101`, then `posts: 100  queries: 1` |
| 4 | b4/checkout.py (gateway always declines) | `order 1042 status: paid`, then `WARNING payment declined for order 1042` / `order 1042 status: payment_failed` |
| 5 | b5/auth_bad.py, auth_fixed.py, test_login.py, demo.py | `INFO login request: {'email': 'ana@shop.io', 'password': '<PASSWORD>'}`; `3 passed in 0.08s` (both versions pass, which is the point); `INFO login ok=True user_id=17` |
The diff lines in each PR card match the verify files line for line. The login stand-in uses `X-User`, and the demo compares plaintext passwords; both are commented as demo-only in the code. All data (alice, bob, ana@shop.io, hunter2!) is fictional.

## Assets
- Icons: original vector drawings in pipeline/v5/info.py (new: bot, user, package, terminal, void). The PR-card look is our own drawing in pipeline/v5/pr.py (no GitHub logos or marks).
- Fonts (OFL): Plus Jakarta Sans, Inter, JetBrains Mono, Anton.
- Voice: Kokoro-82M (Apache-2.0), af_heart @ 0.98.
- SFX/music: the self-generated CC0 set from pipeline/assets (whoosh, digital bad/good/reveal, synth_pulse_118bpm). See pipeline/assets/LICENSES.md.
- Thumbnails: no photos, only our own icons and fonts.

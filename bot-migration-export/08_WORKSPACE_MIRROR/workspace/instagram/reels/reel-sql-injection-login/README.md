# reel-sql-injection-login: "SQL injection: one quote logs you in as admin"
Reel B for 2026-10-02 20:00 PKT, Facebook only. Builder: `pipeline/build_reel_v4.py`, format `ide`, voice FIXED en-US-AndrewNeural.

- `build.py`: the spec (5 segments: hook "' OR '1'='1 = LOGGED IN AS ADMIN" → vulnerable f-string query → "OR '1'='1' always true" → placeholder fix + real terminal output → CTA).
- `assets/login.py`: a real, runnable Python **sqlite3** script (in-memory DB with one `admin` user). It defines `login_unsafe` (password pasted into the SQL string) and `login_safe` (`?` placeholders) and tries the password `' OR '1'='1` against both.
- **The build ran the real sqlite3 script and checked its output**: `CodeCheck(["python3", "assets/login.py"], ...)` asserts the output is exactly `login_unsafe -> logged in as admin` and `login_safe -> denied`, and that every code line shown on screen exists verbatim in `assets/login.py`. Result: PASS (see `out/code_check.txt`). The terminal lines shown in the Reel are that real output.
- Outputs: `out/reel.mp4`, `out/cover.png`, `out/caption_seo.txt`, `out/strip_3frames.png`, `out/PREBUILT_READY.md`, QA reports in `out/`.

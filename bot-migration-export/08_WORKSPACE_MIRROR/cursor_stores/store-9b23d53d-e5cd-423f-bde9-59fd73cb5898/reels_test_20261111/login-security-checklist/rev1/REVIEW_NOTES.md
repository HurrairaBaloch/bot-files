# Login security checklist — TEST Reel (Recipe A). NOT POSTED; IG/FB paused. No APPROVE.json written.
- mp4: /workspace/instagram/reels/remotion-login-security-checklist/out/reel.mp4  sha256 eb3680a1629144cb225714e890f9c6bff057af085b6af51e25fd3dfe980722d7  76.30s, 1080x1920, 60fps, -14.0 LUFS / TP -1.4
- Theme: login-paper-redgreen (light #F4F1EA, ink #14161B, fix green #0E9F6E, wrong red #E5383B). deltaE vs career-orchid bg 26.5 / accent 134.3; vs java-rust bg 77.2 / accent 66.0.
- Voice: kokoro af_heart speed 0.85, first word at 0.00s, 168 words / 73.5s = 2.29 wps; music bed lofi_chill_86bpm (CC0, self-generated) at 0.10.
- Renderer: pipeline/remotion/engine/src/ChecklistReel.tsx (new, standalone; shared EndCard from Reel.tsx). Builder/gates: work/tts_align.py, work/make_props.py, work/recipeA_gates.py, work/stills_scan.cjs.

## Timeline (spoken line -> headline)
-   0.00s  hook  "I don't want a vibe-coded login to leak the database,"  ->  Don't leak the database
-   3.36s  hook2 "so before you ship, run these twenty-five checks."  ->  Before you ship: 25 checks
-   6.55s  i01   "Hash passwords with Argon2 or bcrypt."  ->  Hash with Argon2 or bcrypt
-   9.38s  i02   "Use a unique salt per user."  ->  Unique salt per user
-  11.38s  i03   "HTTPS everywhere."  ->  HTTPS everywhere
-  13.38s  i04   "Send HSTS to block downgrades."  ->  HSTS: block downgrades
-  16.14s  i05   "Mark session cookies HttpOnly."  ->  Cookies HttpOnly
-  19.07s  i06   "Add the Secure flag too."  ->  Add the Secure flag
-  21.07s  i07   "Set SameSite to Lax or Strict."  ->  SameSite: Lax or Strict
-  23.39s  i08   "Rotate the session ID on login."  ->  Rotate session ID on login
-  25.86s  i09   "Expire idle sessions automatically."  ->  Expire idle sessions
-  28.41s  i10   "Authorize on the server, every request."  ->  Authorize on the server
-  31.06s  i11   "Check the user owns that record."  ->  User owns that record?
-  33.08s  i12   "Use parameterized queries."  ->  Parameterized queries
-  35.08s  i13   "Validate every input on the server."  ->  Validate every input
-  37.45s  i14   "Give the app a least privilege database user."  ->  Least privilege database user
-  40.33s  i15   "Rate limit login attempts per IP."  ->  Rate limit login attempts
-  42.99s  i16   "Add backoff after repeated failures."  ->  Backoff after failures
-  45.58s  i17   "Keep login errors generic."  ->  Keep errors generic
-  47.58s  i18   "Add CSRF tokens to every form."  ->  CSRF tokens to every form
-  50.43s  i19   "Offer MFA with an authenticator."  ->  Offer MFA
-  52.90s  i20   "Make reset tokens single use."  ->  Reset tokens: single use
-  55.07s  i21   "Keep API secrets out of the repo."  ->  Secrets out of the repo
-  57.61s  i22   "Rotate any key that leaks, right away."  ->  Rotate any key that leaks
-  59.96s  i23   "Add a Content Security Policy."  ->  Content Security Policy
-  62.07s  i24   "Update dependencies and run an audit."  ->  Update dependencies
-  64.76s  i25   "Log failed logins, never passwords."  ->  Failed logins, never passwords
-  67.65s  outro "That's all twenty-five. Not a pentest, just a pre-ship checklist. Save it for your next launch."  ->  That's all 25

## 25 items (final list card)
1. Argon2 / bcrypt hashes
2. Unique salts
3. HTTPS everywhere
4. HSTS header
5. HttpOnly cookies
6. Secure cookies
7. SameSite=Lax/Strict
8. New session ID on login
9. Idle timeout
10. Server-side authz
11. Ownership checks
12. Parameterized SQL
13. Server-side validation
14. Least-privilege DB user
15. Login rate limit
16. Backoff on failures
17. Generic login errors
18. CSRF tokens
19. MFA option
20. Single-use reset tokens
21. No secrets in repo
22. Rotate leaked keys
23. CSP header
24. Updated deps + audit
25. No passwords in logs

## Fact basis (all standard, checkable guidance)
- OWASP Password Storage Cheat Sheet: Argon2id (min m=19 MiB, t=2, p=1 shown on screen) or bcrypt; per-user unique salt (built into both).
- OWASP Session Management Cheat Sheet: HttpOnly, Secure, SameSite cookie attributes; regenerate session ID after login (session fixation); idle timeouts.
- MDN: Strict-Transport-Security (max-age=31536000; includeSubDomains); SameSite=Lax withholds cookies on cross-site POST; Content-Security-Policy script-src 'self' blocks injected external scripts.
- OWASP Authentication Cheat Sheet: generic 'Invalid email or password' errors, rate limiting/backoff, MFA; OWASP Forgot Password Cheat Sheet: single-use, expiring reset tokens.
- OWASP SQL Injection Prevention (parameterized queries), Input Validation, Authorization (server-side checks, IDOR/ownership), Logging (never log passwords) cheat sheets; least-privilege DB accounts.
- lodash 4.17.15 is affected by prototype pollution CVE-2020-8203 (fixed 4.17.19) and CVE-2021-23337 (fixed 4.17.21); `npm audit` output 'found 0 vulnerabilities'.
- IP 203.0.113.7 is the RFC 5737 documentation range; keys/hashes on screen are fake placeholders.

## Gates (work/recipeA_gates.py -> out/gates.json, out/soft_gates.json)
- format_1080x1920_60fps: PASS — 1080x1920 60.0fps
- duration_60_90: PASS — 76.30s
- safe_zone_x40_940_y285_1635: PASS — max_outside_px=0 fail_frames=[] samples=164
- end_card_logo_subscribe: PASS — content ends 74.42s, video 76.30s, grab out/end_card.png
- voice_starts_0s: PASS — first word 'I' at 0.00s
- voice_wps_2.2_2.8: PASS — 168 words / 73.49s voice span = 2.29 wps
- items_25_each_2_to_3s: PASS — n=25 min=2.0 max=2.93
- layout_change_every_4s: PASS — longest stretch without a layout/typography change=2.25s from 68.25s (pixel steps in safe box, 4fps)
- no_hard_cuts_body_scene_0.3: PASS — body cuts=[] (end-card entry cuts=[])
- one_typography_system_headline_cap_70_90: PASS — cap height 76-76px (font 104 Inter Black), second caption tracks=0, samples=84
- headline_max_2_lines_in_safe_no_overlap: PASS — max lines=2 inside_safe=True headline/prop overlaps at frames=[]
- prop_dom_in_safe: PASS — frames with prop DOM outside safe=[]
- hero_45pct_by_1s: PASS — hero (database) width at 1.0s=500px = 46.3% of frame
- counter_n_of_25_in_safe: PASS — counter box {'x': 60, 'y': 1470, 'w': 250, 'h': 120}
- frame0_hook_complete: PASS — frame 0 headline words=4 lines=2, hero+payoff chip '25 checks before you ship'; see out/frame0_180.png
- loudness_-14_LUFS: PASS — I=-14.0 LUFS TP=-1.4 dBFS
- theme_deltaE_vs_prev_reels: PASS — bg sampled #F4F0E8; {'career-orchid': {'bg': 26.5, 'accent': 134.3}, 'java-rust': {'bg': 77.2, 'accent': 66.0}}
- tech_spelling: PASS — clean
- no_comment_word_card: PASS — no "Comment WORD" text in headlines/props (only "injected into a comment" XSS label)
- code_text_min_48px: PASS — monospace sizes used=[48, 50, 52, 56]
- disclaimer_on_screen: PASS — hook2 + final list

## Not run / N/A
- pipeline/gates/checks.py targets the old 35-55s top-caption + bottom-pill layout (duration_35_55, bottom captions, 4-7 word top captions), superseded for Recipe A by the CHANNEL STUDY RULES; its checks were re-implemented above (safe_zone.py reused as-is; top_caption_scan.cjs adapted into the DOM headline scan in stills_scan.cjs).
- No caption/hashtags/YouTube oEmbed line written (test build, not for posting).

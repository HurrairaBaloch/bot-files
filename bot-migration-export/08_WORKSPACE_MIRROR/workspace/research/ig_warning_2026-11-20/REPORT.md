# Instagram box-browser activity, 17–20 Nov 2026 (PKT, UTC+5)

Read-only from saved fb-in transcript slices, Chrome History (Fork-2), Playwright/page screenshots, and store/metrics. Live fb-in SearchTranscripts was not readable from this executor. No instagram.com request was made.

## 1. Warnings and checkpoints

**Automated-behavior warning — first seen 20 Nov 11:49:24 PKT.** The 48h run opened `/bytecodemedia/` and was redirected at 11:49:24–11:49:26 to `https://www.instagram.com/accounts/scraping_warning/` (next=profile). Log: `/tmp/sand-playwright-output/w2/console-2026-11-20T06-49-22-521Z.log`. **No screenshot of that page exists** (`/tmp/computer-use/fdfa5.webp` at 11:49:14 is an empty desktop). Full on-page copy is not in the console or saved slices. Parent-facing wording on file: “We suspect automated behavior on your account,” plus a suggestion to change the password. Remaining boilerplate is **unknown**.

**Suspended / selfie — 20 Nov 10:31:08 PKT.** After Secure-Form login, History went `/accounts/login/` → `/accounts/onetap/?lsrc=ci` → `/accounts/suspended/`. Shot (10:31:11): `/tmp/sand-playwright-output/w2/page-2026-11-20T05-31-11-068Z.png` (also store asset `c0326b353b…831ae.png`). Exact text: “Upload a verification selfie. Upload a photo that clearly shows your face. Make sure the photo is well-lit and isn’t blurry. Don’t include other people in the shot. Upload a photo. Your selfie will be stored securely and deleted within 30 days after we finish confirming your identity. Submit.” Submit was not used.

**Logged out.** First confirmed load is the 19 Nov **10:00** routine (History 10:00:56): `/bytecodemedia/` → `https://www.instagram.com/#` (Log into Instagram / Log in / Forgot password? / Log in with Facebook / Create new account). Same empty page: `/tmp/computer-use/d0985.webp` (clock 10:42; mtime 11:11). No History at ~09:40; a ~09:40 check is **unverified**.

## 2. Chronology (IG only)

Fork-2: **17 IG History visits in-window** (18 Nov 5, 19 Nov 2, 20 Nov 10). Composer steps are in-page, so loads are undercounted. No reference-reel URLs.

**Just before the window:** 17 Nov 10:00:54 and 10:05:02 on the profile (WhatsApp E2EE; PUBLISHED says `2026-11-17 10:00 PKT`, exact second unknown). 11:45:20 `/reels/` and 11:48:26 profile — 48h of Nov 15 (HyperLogLog 1,472). After the **box reset ~15:47** there were no IG visits until 18 Nov 09:52; the session **survived without a re-login**.

- **18 Nov 09:52:17** `/reels/` grid + followers (**35 followers**; views 324 / 187 / 1,473 / 185 / 332). **09:52:34–09:53:47** on `instagram.com/`: brief “Live video” modal; “Create new post” / **Select from computer**; Crop 9:16; a “Discard post?” dialog; cover “Select from computer”; New reel with the caption already complete (580/2,200). **10:00:34** “Sharing…”; **10:00:55** “Your reel has been shared.” **10:00:57–10:01:02** grid, then live `…/reel/Df3tF85t3uJ/` (Snowflake IDs). **11:48:43** `/reels/` 48h of Nov 16: 187 views, median 212.5, followers 35 (`48h_2026-11-16.json`). Nov 17 24h views 324 from the grid. Same session as the morning post.
- **19 Nov 10:00:56** logout redirect; post aborted; no `PUBLISHED_ig_2026-11-19.json`; Nov 17 48h not written. Empty login page seen again ~10:42–11:11.
- **20 Nov 08:01 and 10:19** desktop-only shots; no IG History. **10:30:34–10:31:08** login (Secure Form filled username then password in ~78 ms / ~73 ms), then onetap → selfie. Stopped. **11:49:14–11:55** 48h attempt: profile → scraping_warning. History also has `/` at 11:49:38 and, at **11:53:19**, `/ad_tools/?context=main_navigation` and `/bytecodemedia/`. No shot of those last two; click vs auto-load is **unknown**. No 48h JSON. No IG History after 11:53.

## 3. Network route

**Egress IP unknown.** Nothing names “Route traffic through this computer.” Preferences had no explicit proxy mode. The 18 Nov w2 console logged `net::ERR_PROXY_CONNECTION_FAILED` for instagram.com at **~20:38 PKT** (tab still open after 11:48), so a proxy was in use later that day — not which IP served the 10:00 post.

## 4. How posting was done (18 Nov only)

Not char-by-char in the evidence: the standing rule is clipboard paste (Ctrl+V); the 19 Nov handoff says “paste the caption exactly”; at 09:53:47 the full caption is already in the box. The paste keystroke was not captured. Video and cover used **Select from computer**; the OS file picker was not screenshotted. Share was **not** 10:00:00. The routine reported “Shared at 10:00:01, live ~10:00:07”; screenshots still show Sharing at 10:00:34 and “shared” at 10:00:55; History hits the live URL at 10:01:02.

## 5. 20 Nov Reel and restrictions

**No 20 Nov Reel posted.** No `PUBLISHED_ig_2026-11-20.json`. Geohash build failed (caption only). The approved 19 Nov binary-search Reel is still unposted. No Account Status URL in History. Seen: logged out (19 Nov), `/accounts/suspended/` selfie (20 Nov 10:31), `/accounts/scraping_warning/` (20 Nov 11:49).

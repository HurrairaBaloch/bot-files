# REVIEW_PACK: JWT vs Session logout (long-form)

Producer: ByteCode YouTube. Reviewer: tech expert. Status: **HOLD, awaiting APPROVE for this sha256. Not uploaded.**

## Hash
- video.mp4 sha256: `164da59c59eb4f3f0a3d0f56c90041b6a5ff952335a8d6848ca57be4afce70be`
- Thumbnails: see thumbs.sha256
```
1e8d599d913b68f5be1cbd45cf9fd6a3ef7aa24ea4c2c31c8c057f08ab682a44  thumb_A.png
c56b16f1676f3b9a56d2ccef92139310445b4dad13fbf7e7df99b81c64373911  thumb_B.png
```
- Path: /workspace/youtube/bytecodemedia_yt/longform/jwt-vs-session-logout/video.mp4

## ffprobe
```
codec_name=h264
width=1920
height=1080
r_frame_rate=30/1
codec_name=aac
sample_rate=48000
channels=1
duration=368.500000
bit_rate=743633
```
Duration 368.5 s (6:08). 1920x1080, 30 fps, H.264 + AAC 48 kHz.

## Loudness (ebur128, final mp4)
```
[Parsed_ebur128_0 @ 0x7f254c002f00] Summary:

  Integrated loudness:
    I:         -13.9 LUFS
    Threshold: -24.3 LUFS

  Loudness range:
    LRA:         3.1 LU
    Threshold: -34.3 LUFS
    LRA low:   -15.8 LUFS
    LRA high:  -12.7 LUFS

  True peak:
    Peak:       -2.0 dBFS
```
Target -14 LUFS, true peak at or below -1 dBTP: **PASS** (-13.9 LUFS, -2.0 dBFS TP).

## Black / freeze / silence
blackdetect (d=0.5, pix_th 0.10), freezedetect (n=0.003, d=3), silencedetect (-45 dB, 1.5 s): **0 events** (evidence/black_freeze_silence.txt is empty). YAS mp4 silencedetect (-40 dB, 0.7 s): 0 gaps.

## Frames (re-extracted from THIS mp4)
- 0s: frames/f_000.00.png — "JWT: LOGGED OUT / = STILL 200 OK", fully drawn at frame 0, big phone-readable topic + problem, no terminal.
- 1s: frames/f_001.00.png — same hook card, caption starts.
- 6s: frames/f_006.00.png — hook card (voice: "...answer 200 OK...").
- 13.5s: frames/f_013.50.png — replay curl typed.
- 15s: frames/f_015.00.png — real curl: `HTTP 200 OK  <- after logout!` on screen (appears ~14.0s).
- midpoint 184.25s: frames/f_184.25.png — "REFRESH REUSE DETECTION" scene start (nodes draw on right after).
- end 368.3s: frames/f_368.30.png — end card "REPLAY YOUR OLD TOKEN" + watch-next box.
- Sheet: frames_sheet_v2.png. Contact sheet of every scene: contact_sheet.png.

## Hook (5 scored, out/hooks.txt)
```
5 scored hooks (yt-script/hookscore.py), auto-pick = #1
1. 58 WORKABLE  You clicked logout, but your JWT still works. Watch the server answer 200 OK, and find out why logout can't revoke it.   <- USED
2. 58 WORKABLE  Stop shipping fake logout. Your stolen JWT still gets 200 OK after logout, and here's the one thing that actually revokes it.  (dropped: "fake"/"stolen" framing edges toward calling JWT insecure)
3. 54 WEAK      What if your logout button does nothing? I logged out, replayed my JWT, and the server said 200 OK.
4. 46 WEAK      Logged out, replayed the token: 200 OK. The session version? 401. Here's why.
5. 41 WEAK      I logged out. Then I replayed my old JWT. And the server still said 200 OK.  (v1 hook, replaced)
```

## Title options (yt-package/title.py)
| score | title |
|---|---|
| 84 | **JWT vs Session: Why Logout Still Returns 200 OK** (PICKED, upload_title.txt) |
| 84 | JWT vs Session: Logout Returned 200 OK (Real Demo) |
| 84 | JWT Logout Bug: 200 OK After I Logged Out |
| 84 | Why JWT Logout Doesn't Work (and 3 Real Fixes) |
| 66 | JWT vs Session: Why Logout Doesn't Log You Out (brief's example; flagged no-number) |

## Cover / thumbnail
- thumb_B.png (RECOMMENDED): photoreal sd-turbo key card on a calm, plain navy surface, "STILL / LOGGED IN" + red "200 OK" stamp. 3 words, one subject.
- thumb_A.png: photoreal open padlock, "JWT / LOGOUT BUG" + red "200 OK" stamp. title.py flags A as repeating title words.
- preview.png (side by side), thumb_grid_check.png (feed size). Generated with thumb_real/gen.py (sd-turbo, 4 steps) + thumb_real/compose.py (PIL text). No vendor logos.

## Title / description / tags
- Title: `JWT vs Session: Why Logout Still Returns 200 OK`
- Tags (15): jwt vs session, jwt logout, jwt authentication, session authentication, refresh token rotation, jwt revoke token, node js authentication, express js, web security, coding interview, system design interview, backend development, programming, coding, software engineer
- Description (no '<' or '>', verified grep count 0):
```
JWT vs session logout, tested for real: I log out, replay the old JWT, and the server still answers 200 OK. The same test on an express-session route returns 401. This video is about stateless JWTs, the kind the server checks only by signature and expiry. Deleting the token on the client does not revoke a copy someone already has.

You'll see a real Node.js + Express demo with real curl output, why logout can't revoke a stateless JWT, and 3 real fixes with their trade-offs: short-lived access tokens (5-15 min) with refresh token rotation revoked on the server at logout, a jti denylist in Redis, and a tokenVersion per user. Then when to pick sessions or JWTs.

Chapters
0:00 JWT logout bug: still 200 OK
0:19 Session logout: 401 after destroy
0:31 Stateless JWT: signature + exp only
1:06 How a session is checked
1:24 Why logout can't revoke a JWT
2:07 Fix 1: short expiry + refresh token rotation
3:22 Fix 2: jti denylist (real 401 after logout)
3:52 Fix 3: tokenVersion per user
4:13 Trade-offs and when to pick each
5:16 Interview answer + recap
5:54 Test your own logout

Watch next:
Database index: same query, 228ms to 0.08ms: https://youtu.be/sdnCkl7NwlM
What happens when you type a URL: https://youtu.be/EQ4_VQ7Ktyc

Subscribe for real bugs, real fixes: https://www.youtube.com/@bytecodemedia?sub_confirmation=1

Follow ByteCode Media: Instagram https://www.instagram.com/bytecodemedia/ | Facebook https://www.facebook.com/profile.php?id=61594163806336

#coding #programming #developer #softwareengineer #tech
```
- Not made for kids. AI voice disclosure: yes (Kokoro TTS voice). Captions: captions.srt (English).

## Scene-cut list
| # | start s | dur s | kind | label |
|---|---|---|---|---|
| 1 | 0.00 | 9.16 | hook | JWT: LOGGED OUT / = STILL 200 OK |
| 2 | 9.16 | 9.98 | term | JWT route: logout, then replay the old token |
| 3 | 19.14 | 12.56 | term | Session route: same test |
| 4 | 31.70 | 15.20 | bigtext | NOTHING STORED |
| 5 | 46.90 | 19.08 | flow | HOW A STATELESS JWT IS CHECKED |
| 6 | 65.98 | 18.84 | flow | HOW A SESSION IS CHECKED |
| 7 | 84.82 | 21.46 | list | WHY LOGOUT CAN'T REVOKE A JWT |
| 8 | 106.28 | 20.73 | list | HOW A TOKEN GETS COPIED |
| 9 | 127.01 | 19.04 | bigtext | ADD STATE BACK |
| 10 | 146.05 | 19.98 | flow | FIX 1: SHORT EXPIRY + REFRESH ROTATION |
| 11 | 166.03 | 15.25 | list | FIX 1 TRADE-OFFS |
| 12 | 181.28 | 21.40 | flow | REFRESH REUSE DETECTION |
| 13 | 202.68 | 17.23 | snippet | FIX 2: jti DENYLIST |
| 14 | 219.91 | 12.87 | term | Fixed JWT route: same replay test |
| 15 | 232.78 | 20.59 | snippet | FIX 3: tokenVersion PER USER |
| 16 | 253.37 | 20.70 | list | DENYLIST vs tokenVersion |
| 17 | 274.07 | 19.80 | list | LOGOUT MISTAKES TO CHECK |
| 18 | 293.87 | 22.68 | list | WHEN TO PICK EACH |
| 19 | 316.55 | 21.15 | list | THE INTERVIEW ANSWER |
| 20 | 337.70 | 17.01 | list | RECAP |
| 21 | 354.71 | 13.80 | end | REPLAY YOUR / OLD TOKEN |

## Code check (real run, evidence/code_check.py)
Demo: demo/server.js (Express + jsonwebtoken + express-session), demo/run_demo.sh (curl). Raw: evidence/curl_raw.txt and evidence/curl_raw_check.txt (re-run).
```
JWT      on-screen=[('{"ok":true}', 200), ('{"user":"alice"}', 200)]
         real     =[('{"ok":true}', 200), ('{"user":"alice"}', 200)]  -> PASS
SESSION  on-screen=[('{"ok":true}', 200), ('{"user":"alice"}', 200), ('{"ok":true}', 200), ('{"error":"unauthorized"}', 401)]
         real     =[('{"ok":true}', 200), ('{"user":"alice"}', 200), ('{"ok":true}', 200), ('{"error":"unauthorized"}', 401)]  -> PASS
FIXED    on-screen=[('{"user":"alice"}', 200), ('{"ok":true}', 200), ('{"error":"unauthorized"}', 401)]
         real     =[('{"user":"alice"}', 200), ('{"ok":true}', 200), ('{"error":"unauthorized"}', 401)]  -> PASS
TOKENVER real= [('{"ok":true}', 200), ('{"error":"unauthorized"}', 401)] -> PASS
snippet source 'denylist.add(req.jwt.jti)' in server.js -> PASS
snippet source 'denylist.has(p.jti)' in server.js -> PASS
snippet source 'p.ver !== users[p.sub].tokenVersion' in server.js -> PASS
snippet source 'users.alice.tokenVersion++' in server.js -> PASS
snippet source 'jti: crypto.randomUUID()' in server.js -> PASS
snippet source 'expiresIn: '15m'' in server.js -> PASS
CODE CHECK PASS
```
Notes: on-screen session replay uses `old_jar`; the real script copies the cookie jar to /tmp/old before logout (same thing). Fix 2 and Fix 3 snippets are condensed from server.js (`denylist.add(p.jti)` vs `denylist.add(req.jwt.jti)`); the in-memory Set stands in for Redis and the snippet says "Redis SET + TTL".

## Accuracy requirements (tech expert steering)
1. Stateless JWT verified only by signature + exp is named explicitly (scene 4, "NOTHING STORED"), and clearing the client copy does not revoke an attacker's copy (scenes 7-8). PASS
2. Fixes with trade-offs: short access 5-15 min + refresh rotation revoked server-side on logout (+ reuse detection), jti denylist, tokenVersion bump. Scene 9 says "This is not a JWT flaw"; the word insecure is never used. PASS
3. Session 401 after destroy (scene 3, real) AND JWT 401 after fix (scene 14, real; tokenVersion 401 also in evidence). PASS
4. Curl replay + 200 OK on screen at ~14.0 s, no intro or greeting. PASS (tight margin)
5. JetBrains Mono terminal at 44 px, PIL Layout.BASIC (ligatures off), Kokoro af_heart via /workspace/.venv-ig/bin/python, -13.9 LUFS. PASS

## Transcript
transcript_timestamped.txt (per scene), word timestamps audio/words.json, subtitles captions.srt.
```
[00:00] You clicked logout, but your JWT still works. Watch the server answer 200 OK, and find out why logout can't revoke it.
[00:09] Real Express app. Log in, log out, it says ok. Now I replay the same token. 200 OK. I am still alice, even though I logged out.
[00:19] Same app, but with express session. Log in, log out, then replay the old session cookie. 401. Unauthorized. So why does the session really log you out, and the JWT doesn't?
[00:31] To be precise, this is about stateless JWTs. The server checks only two things: the signature, and the expiry time. Nothing about the token is stored on the server. So when you log out, there is nothing on the server to delete.
[00:47] Here is every request with a JWT. The token arrives in the authorization header. The server recomputes the signature with its secret. Then it checks that the expiry is still in the future. If both pass, you get 200. No database. No lookup. That is why it scales so well.
[01:06] A session works the other way around. The cookie only holds a random session ID. The real data lives in a store on the server, in memory, Redis, or a database. Every request looks that ID up. Logout calls destroy, the row is gone, and the next lookup finds nothing. 401.
[01:24] So what does JWT logout actually do? Usually the client deletes its copy of the token. But that only cleans your browser. If an attacker already copied the token, from a log, an XSS bug, or a stolen laptop, their copy is still valid. It works until it expires. A one hour token means one hour of access.
[01:46] And tokens do get copied. A request logger that prints the authorization header. A cross site scripting bug that reads local storage. A shared computer where someone never closed the tab. A token pasted into a bug report. In every one of these cases, pressing logout in your app does nothing to the copy that already left.
[02:07] This is not a JWT flaw. The token is doing exactly what it was designed to do: prove itself without a lookup. The bug is expecting a stateless token to support instant logout. If you need revocation, you have to add some state back. Here are three real ways, with their trade offs.
[02:26] Fix one. Short lived access tokens, five to fifteen minutes, plus a refresh token. The refresh token is stored on the server. Each time it is used, you issue a new one and kill the old one. That is rotation. On logout, you revoke the refresh token on the server, so no new access tokens can be minted.
[02:46] The trade off: the current access token still works until it expires. With fifteen minutes, that is at most fifteen minutes of exposure, not hours. And you need a refresh endpoint and a refresh store. For most apps, this is the default you want.
[03:01] One more detail makes rotation powerful: reuse detection. Each refresh token can be used exactly once. If an old refresh token ever shows up again, someone copied it. So the server revokes that whole token family, and both the attacker and the real user must log in again. That turns a silent theft into a loud one.
[03:22] Fix two. A deny list. Give every token a unique ID, the jti claim. On logout, add that jti to a deny list, in Redis, with a time to live equal to the token's expiry. On every request, check the list after verifying the signature.
[03:40] Here is the fixed route, real run. The token works. I log out, which adds its jti to the deny list. Now I replay the same token. 401. Logout finally means logout.
[03:52] Fix three. A token version on the user record. Put the user's current version inside the token. On every request, compare it with the database. To log out everywhere, after a password change or a stolen phone, just bump the version. Every old token fails at once. In my demo, that also returned 401.
[04:13] Now the honest trade offs. The deny list adds one fast lookup per request, but it stays small, because entries expire with the tokens. Token version also needs a user read per request, and it logs out every device, not just one. And both of them bring back state, which is the thing JWT was avoiding.
[04:34] Before you pick, check for these mistakes. A logout endpoint that returns ok but changes nothing on the server, like my first route. Access tokens that live for a day or a week. Refresh tokens that are never stored, so they can't be revoked. And forgetting that a password change should kill old tokens too.
[04:54] So which one should you pick? A normal web app on one domain? Use sessions. Instant logout is built in. Mobile apps, or many services verifying tokens? Short lived JWTs with refresh rotation. Need to kill one token right now? Add a jti deny list. Password changed, or log out everywhere? Bump the token version.
[05:16] In an interview, say this. A stateless JWT is verified by signature and expiry, so the server can't revoke it on its own. Logout only deletes the client copy. To revoke, use short expiry with refresh rotation, a jti deny list, or a per user token version, and accept that each adds some state.
[05:37] Quick recap. Sessions log out for real, because the server deletes them. Stateless JWTs stay valid until they expire. Keep access tokens short, rotate refresh tokens, and add a deny list or token version when you need instant logout.
[05:54] Go test your own logout right now. Replay an old token, and tell me in the comments what you got. Then watch how one database index made a query three thousand times faster, and subscribe for more real bugs.
```

## YAS (tools/yas_checks.py --long)
YAS_REPORT.md: no flags. Title 84, hook (2 sentences) 58 WORKABLE, 0 dead-air gaps, 11 chapters VALID.

## Checklist
| item | status |
|---|---|
| hook | PASS: frame 0 = "JWT: LOGGED OUT = STILL 200 OK"; hookscore 58 WORKABLE (best of 5) |
| frames | PASS: 0/1/6/13.5/15/mid/end extracted from this mp4 |
| cover | PASS: thumb_B "STILL LOGGED IN" (3 words, one subject, calm bg); alt thumb_A |
| title | PASS: keyword-first, 84 |
| tags | PASS: 15 |
| pacing | PASS: 21 scenes, avg 17.5 s, 170 wpm, new visual element every ~3-5 s; 6:08 |
| CTA | PASS: one subscribe CTA at the end + comment prompt |
| Related | Long video, no Related field. Watch-next: sdnCkl7NwlM + EQ4_VQ7Ktyc in description; end card names the index video |
| code | PASS: real run, CODE CHECK PASS |
| audio | PASS: af_heart, -13.9 LUFS, TP -2.0, no silence, CC0 bed |
| hash | `164da59c59eb4f3f0a3d0f56c90041b6a5ff952335a8d6848ca57be4afce70be` |

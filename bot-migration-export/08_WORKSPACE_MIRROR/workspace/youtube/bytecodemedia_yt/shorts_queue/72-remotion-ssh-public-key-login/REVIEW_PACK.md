# REVIEW PACK — YouTube Short #72, revision 2
Status: REVISED / NOT UPLOADED. New exact hash requires tech expert approval; no APPROVE issued by producer.
Due: Nov 8 2026, 18:00 PKT. Planned publish: 2026-11-09 11:00 PKT.

## Deliverable
- MP4: /workspace/youtube/bytecodemedia_yt/shorts_queue/72-remotion-ssh-public-key-login/reel.mp4
- Byte-identical copy: /workspace/youtube/bytecodemedia_yt/shorts_queue/72-remotion-ssh-public-key-login/out/reel.mp4
- SHA256: `9ce2137c4280c0527d2c6156ce98d96dd84596c7e5569f46cfa054cfd69ee76f`
- Video runtime: 40.667s; muxed container 40.700000s (audio padding may differ slightly).
- 1080×1920, H.264, 60/1 fps; AAC 48kHz stereo.
- formatId: **terminal**; themeId: network-teal.

## Changes requested by tech expert
- Frame 0: dark full-width F3 terminal, no dotted stage; prefilled SSH command, truthful first debug line, large “0 passwords sent”, three session/signature verification steps. No icon-tile hero or red-x hook.
- RFC 4252 correction in regenerated voice, full-phrase top captions, recap, transcript, SRT, description and pinned comment: laptop signs session data including the session identifier. No server-sent challenge language in current production text.
- Top captions are complete one-line 4–7-word phrases from phrase start; spoken emphasis still lights in time. No lone “Sign” / “Only”.
- Packet diagram is centered higher inside the 1000px content region; checked 21–27s, no collisions with bottom chips. Mid-body password strike appears, not on hook.
- Compare scene uses short lines with auto-fit mono type and nowrap: “password auth: password” / “publickey auth: signature”. No passwo/rd or signa/ture.
- Voice was regenerated locally with the existing af_heart voice at 0.85 speed, then word-aligned. No music added.

## QC and evidence
- Official content-area hold scan: **PASS**, maximum 0.983s from 30.383s. Filter: crop=1080:1350:0:285,scale=360:-1,mpdecimate=hi=64*12:lo=64*5:frac=0.33. `evidence/official_holds.json` and full log. Earlier alternate-crop 4.25/3.75s warnings are superseded, not reused.
- Caption bounds: **PASS** (10fps rendered-pixel official per-row method): top min y=334, bottom max y=1589, allowed y285–1635. Meaningful text visually checked inside x40–940. `evidence/top_caption_fit.json`: all headings 4–7 words and fit one line.
- Integrated loudness: **-14.2 LUFS**, true peak -1.5 dBFS. Full `evidence/ebur128.txt`.
- Blackdetect: Dark-theme detector flags 35.13–35.95s (0.82s). Inspected frame: top caption, animated Keys/or text and spoken chips are visible; not a blank frame. Raw detector log retained. Do not claim detector-clean.
- Freezedetect: raw log in `evidence/freezedetect.txt`; the official content-area scan above is the specified hold gate.
- Word alignment match: 0.952; `evidence/words.json`, captions.srt, transcript.txt. Normal narration, spoken bottom chips remain word-timed. Top phrases appear at phrase start per reviewer instruction, with timed keyword illumination.
- Animated ByteCode logo + SUBSCRIBE → SUBSCRIBED retained (last 1.8s).
- `frames/rev2_contact_sheet.jpg`: frame 0/1/2/3, scene entries, reviewer timestamps, terminal/diagram/code beats and final frame. Exact second PNGs alongside. `evidence/scene_cuts.txt`: detector scene transitions.
- Frame-0 180px preview: `frames/feed_180.png`; comparison vs previous #71: `frames/compare_180_vs_71.png`. Visually distinct silhouettes: previous light editor/session card versus dark terminal plus giant zero-password payoff.
- Same-day formats remain **terminal + quiz**, distinct; no centered icon-tile hero. Source primary-reference notes: `evidence/primary_sources.md`.
- Similarity: `evidence/similarity_last30.json` gives descriptive image-hash distances; it is not a claim of semantic originality. No borrowed logos/watermarks/footage added; existing ByteCode brand end card retained.

## Metadata / SEO
- Title: How SSH Logs You In Without a Password
- Playlist: Linux & DevOps Basics
- Related: j757KujtgXM. After SSH long is Public Nov 9 18:00 PKT, parent should update Related to that long; no live changes performed.
- Description, pinned comment, tags: current files and `SEO.md`. Subscribe link retained; no IG/FB follow line; no angle brackets in description.
- Hashtags: #shorts #coding #programming #developer #softwareengineer #tech
- Not made for kids; Altered content No.

## Reproduction and backup
- Isolated local engine: /workspace/scratch/revise72_73/engine (no repository; shared original engine not modified).
- Build helper: /workspace/scratch/revise72_73/build.py. Current props: work/props.json. Raw render and normalization logs under /workspace/scratch/revise72_73/.
- Immediate render backup and refreshed complete pack: /workspace/backup/72_rev2_20261107/; hash manifest included.
- Original review and rev1 artifacts are historical, not approval for this SHA. No uploads, external sends, or account access performed.

## Remaining review notes
- Pending independent tech expert approval for this new SHA.
- Dark-theme blackdetect false-positive noted above. SSH command/log is an illustrative public-key login, not a recorded prod session.

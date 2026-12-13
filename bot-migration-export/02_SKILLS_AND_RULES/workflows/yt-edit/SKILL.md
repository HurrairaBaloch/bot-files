---
name: yt-edit
description: >-
  Turn a raw recording's transcript into an edit decision list of dead air,
  filler and retakes with timecodes. Use for tightening a video, cutting dead
  space, or shortening footage from a transcript.
---
# yt-edit

From github.com/Jakeschincariol/youtube-agent-skill. Produces an edit decision list from a timestamped transcript; it prints cuts, you apply them.

Tool at `C:\Users\zahid\Downloads\bot-migration-export\bot-migration-export\08_WORKSPACE_MIRROR\workspace\youtube\refs\youtube-agent-skill\skills\yt-edit\deadair.py`:
```bash
python deadair.py transcript.srt              # srt, vtt or whisper json
python deadair.py transcript.srt --floor 0.35 --json
```
No transcript? Make one first (whisper, faster-whisper, or YouTube's caption track on an unlisted upload). Do not guess timings.

## What it finds
- **DEAD**: gaps longer than the floor, trimmed from the MIDDLE so both sides keep a breath.
- **FILLER**: cues that are only "um", "so yeah", "basically".
- **REPEAT**: a restarted sentence, compared against the last real speech cue.

## What it will not do
It does not touch media or judge B-roll. A 40% cut is a cut of SPEECH; check against the footage if there are long silent demos.

## The gate
Nothing publishes by itself. End with: ship it, or change it?

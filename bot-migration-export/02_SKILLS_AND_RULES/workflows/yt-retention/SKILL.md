---
name: yt-retention
description: >-
  Read a YouTube Studio audience-retention export, find where viewers leave, and
  say what to change. Use for 'why do people stop watching', bad retention, a
  retention chart or CSV, or pacing fixes.
---
# yt-retention

From github.com/Jakeschincariol/youtube-agent-skill. The retention graph is the only honest feedback YouTube gives.

Tool at `C:\Users\zahid\Downloads\bot-migration-export\bot-migration-export\08_WORKSPACE_MIRROR\workspace\youtube\refs\youtube-agent-skill\skills\yt-retention\retention.py`:
```bash
python retention.py retention.csv --duration 600
python retention.py retention.csv --transcript transcript.srt
```
Getting the file: Studio, a video, Analytics, Engagement, the audience-retention chart, download icon, "Audience retention".

## Three different problems
- **HOOK LEAK**: what is lost in the first 30 seconds. Under 25% is healthy. Always fix first, and it is always the first fifteen seconds of script, not the edit.
- **CLIFFS**: single steep drops at a moment (unsignposted topic change, sponsor read, long setup). With `--transcript` the tool prints what was said there.
- **SLIDE**: steady bleed across the middle. That is pacing; the fix is cutting, not rewriting.

## What to hand back
Name the single biggest leak and one change for it. If the hook leak is healthy and the slide flat, say the video is fine and the problem is packaging (yt-package).

## The gate
Nothing publishes by itself. End with: ship it, or change it?

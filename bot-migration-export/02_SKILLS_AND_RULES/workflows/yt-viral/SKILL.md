---
name: yt-viral
description: >-
  Find what is working in a YouTube niche by ranking videos by how far each beat
  its own channel's median, then name the formula. Use for 'what's working right
  now', viral videos in a niche, competitor research, or a swipe file.
---
# yt-viral

From github.com/Jakeschincariol/youtube-agent-skill. Raw view counts rank channel size, not ideas. Rank by **multiple over each channel's own median**.

Tool at `C:\Users\zahid\Downloads\bot-migration-export\bot-migration-export\08_WORKSPACE_MIRROR\workspace\youtube\refs\youtube-agent-skill\skills\yt-viral\swipe.py`:
```bash
python swipe.py collected.json --min 2.0
```

## Collecting the input
At least **four videos per channel** or the median means nothing (the tool skips such channels). `yt-dlp --flat-playlist -J <channel URL>` is fastest; a public page or manual list works.
```json
[{"channel":"...","title":"...","views":412000,"url":"...","duration":613}]
```
**Read, do not scrape.** Public listings only, never a logged-in session or the user's credentials.

## Reading the output
The multiple is the signal. The formula line is a judgement about the TITLE, matched against the 21 formulas in `C:\Users\zahid\Downloads\bot-migration-export\bot-migration-export\08_WORKSPACE_MIRROR\workspace\youtube\refs\youtube-agent-skill\skills\yt-script\hooks.json`; say it is not a claim about why the video worked.

Hand back the top five with multiples, the formula each used, the ONE structural thing they share, and which of those the creator could actually make this week with what they have.

## The gate
Nothing publishes by itself. End with: ship it, or change it?

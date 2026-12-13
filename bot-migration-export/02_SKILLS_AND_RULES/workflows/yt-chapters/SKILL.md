---
name: yt-chapters
description: >-
  Write YouTube chapters from a transcript, validated against YouTube's rules so
  they actually render. Use for chapters, timestamps, or breaking a video into
  sections.
---
# yt-chapters

From github.com/Jakeschincariol/youtube-agent-skill. Tool at `C:\Users\zahid\Downloads\bot-migration-export\bot-migration-export\08_WORKSPACE_MIRROR\workspace\youtube\refs\youtube-agent-skill\skills\yt-chapters\chapters.py`:
```bash
python chapters.py transcript.srt --target 8
```

## The rules, not optional
A chapter list that breaks any of these silently does not become chapters:
- The first entry must be **00:00**.
- There must be **at least three**.
- Each must be **at least 10 seconds** long.
The tool checks all three and flags an invalid list.

## Retitle every line
`chapters.py` finds boundaries well (it scores pauses by vocabulary shift). Its titles are topic-word drafts. Rewrite each as the promise of that section, in the creator's voice, three to five words.

Chapters are also a retention check: if a section cannot be named in five words, it is two sections or it is filler.

## The gate
Nothing publishes by itself. End with: ship it, or change it?

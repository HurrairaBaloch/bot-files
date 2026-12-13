---
name: yt-package
description: >-
  Write and lint a YouTube video's title and thumbnail text as one pairing,
  checking truncation, duplication and vagueness. Use for title ideas, thumbnail
  text, bad CTR, or repackaging a video.
---
# yt-package

The title and thumbnail are ONE unit. Writing them separately is why packaging fails: the thumbnail repeats the title and half the click surface says the same thing twice. From github.com/Jakeschincariol/youtube-agent-skill.

Linter at `C:\Users\zahid\Downloads\bot-migration-export\bot-migration-export\08_WORKSPACE_MIRROR\workspace\youtube\refs\youtube-agent-skill\skills\yt-package\title.py`:
```bash
python title.py --title "..." --thumb "AI RAN IT"
python title.py titles.txt            # one per line, ranked
```

## Before you write
1. Use the creator's voice profile if one exists.
2. Never invent a number, a result or a source.

## Rules (the tool enforces them)
- **60 characters** is where desktop search truncates, **40** is the mobile home feed.
- **The thumbnail must not repeat the title.** Different words, same promise.
- **Three words maximum on the thumbnail.** At feed size a fourth word is a grey smear.
- **A number, a name or a date** beats every adjective.
- **Two all-caps words is the ceiling** before a title reads as spam.

## Write ten, keep two
Generate ten titles, run them all through `title.py`, show the top three with scores and the specific issue on each. For the winner, write the thumbnail brief: the expression, the framing, the three words, and what the background must do to hold contrast at feed size.

## The gate
Nothing publishes by itself. End with: ship it, or change it?

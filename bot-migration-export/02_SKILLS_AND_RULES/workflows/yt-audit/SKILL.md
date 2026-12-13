---
name: yt-audit
description: >-
  Audit a YouTube channel end to end (packaging, consistency, the first fifteen
  seconds) and name the one fix to make first. Use for 'audit my channel', 'why
  isn't my channel growing', or reviewing videos.
---
# yt-audit

From github.com/Jakeschincariol/youtube-agent-skill. An audit listing twenty problems avoids the one that matters. This ends in ONE fix.

## Before you write
1. Use the creator's voice profile if one exists.
2. Never invent a number, a result or a source.

## What to look at, in order
1. **The last ten titles, as a set**, the way the channel page shows them. Do they promise different things? Run them through `C:\Users\zahid\Downloads\bot-migration-export\bot-migration-export\08_WORKSPACE_MIRROR\workspace\youtube\refs\youtube-agent-skill\skills\yt-package\title.py`. Same-shape titles everywhere is a format problem.
2. **Thumbnails at feed size.** Shrink them. If three are unreadable, that is the fix.
3. **The first fifteen seconds of the three most recent.** Transcribe and score with `C:\Users\zahid\Downloads\bot-migration-export\bot-migration-export\08_WORKSPACE_MIRROR\workspace\youtube\refs\youtube-agent-skill\skills\yt-script\hookscore.py`.
4. **Upload rhythm**: consistency, not frequency.
5. **Retention shape**, if exportable (yt-retention).

## What to hand back
- The single biggest fix and what to do this week.
- Three specific things already working, so they are not broken.
- What NOT to do yet, and why.
No insincere praise up front, no list of twenty at the end.

## The gate
Nothing publishes by itself. End with: ship it, or change it?

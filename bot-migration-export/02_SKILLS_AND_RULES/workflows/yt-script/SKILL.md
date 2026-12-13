---
name: yt-script
description: >-
  Write a YouTube video script from a raw idea: hook options from 21 formulas,
  scored, then the full spoken script with retention beats marked. Use for a
  video script, a hook, an opening line, or the first fifteen seconds.
---
# yt-script

One idea into a script somebody finishes. From github.com/Jakeschincariol/youtube-agent-skill. Helper tools (run them, do not eyeball the hook) are at `C:\Users\zahid\Downloads\bot-migration-export\bot-migration-export\08_WORKSPACE_MIRROR\workspace\youtube\refs\youtube-agent-skill\skills\yt-script\`:

```bash
python hookscore.py hooks.txt              # rank your hook options
python hookscore.py --hook "one line"      # score a single one
```
The 21 hook formulas are in `hooks.json` there.

## Before you write
1. Use the creator's voice profile if one exists (template: `C:\Users\zahid\Downloads\bot-migration-export\bot-migration-export\08_WORKSPACE_MIRROR\workspace\youtube\refs\youtube-agent-skill\templates\voice.md`). If not, infer the voice from three of their own videos.
2. Never invent a number, a result or a source. If a figure would help and you do not have one, ask or write the line without it.

## The shape
**The first 15 seconds is the whole job.** It must confirm the click the title promised, open a question the viewer cannot close, and prove the payoff exists.
1. **Hook.** Write FIVE against the 21 formulas, score with `hookscore.py`, keep the top two with their scores. Never hand over one hook.
2. **The turn** (0:15-0:45). Say in one sentence what the video will do, and start doing it. No channel intro, no "before we get started", no subscribe pitch; those cause the 0:30 cliff.
3. **The body.** One idea per beat. Mark each beat with what is ON SCREEN, not just what is said.
4. **The payoff.** Deliver what the hook promised, explicitly, and say you are delivering it.
5. **The close.** One ask, not three.

## What to hand back
- the two best hooks with their scored panels
- the script beat by beat, with `[ON SCREEN: ...]` on every beat
- runtime estimate at 150 words per minute
- one line naming which formula the winning hook used and why

## The gate
Nothing here publishes by itself; the output is a block to review. End with: ship it, or change it?

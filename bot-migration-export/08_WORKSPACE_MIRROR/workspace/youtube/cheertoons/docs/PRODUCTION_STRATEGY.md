# CheerToons — Production Strategy (Improved)

**Brand:** CheerToons · **Handle:** @CheerToonsOfficial · **Owner:** Waqas Ahmad (Asia/Karachi)  
**Separate from:** @bytecodemedia — never mix logos, calendars, or voice.  
**Status:** Channel live; **CT-S-001 produced** (awaiting first public upload). Priority = **Shorts pipeline first**.  
**Related kit:** [`CHANNEL_KIT.md`](../CHANNEL_KIT.md) · Pipeline: [`pipeline/`](../pipeline/)

---

## 1. Channel concept

**Pitch (from kit):** Funny cartoons and quick motivational hits that leave you smiling and a little braver.

CheerToons is a **fixed-cast cartoon world** where warm characters fail forward, tease gently, and land on kindness — never cruelty. Shorts are the growth engine; long-form is the loyalty engine. Tone: bright, kind, playful; family-friendly *vibe*, **not** Made for Kids (teens + adults).


### Locked niche (2026-09-23)

See [`NICHE.md`](NICHE.md). **One-liner:** Wholesome cartoon friends who turn everyday struggles into 30-second pep and laughs.

**Two formats (same niche):**
- **Format A — Story cartoons:** 2–3 characters talk/move through a mini scene → punchline or takeaway.
- **Format B — Standing tip / motivation:** One character faces camera with a concrete how-to (brain, habits, health, kind courage). Faster to ship.

### Content pillars (aligned with CHANNEL_KIT)

1. **Funny Toons** — Wholesome gags, character comedy, visual punchlines  
2. **Motivation Hits** — Concrete pep (habits, courage, kindness) — no toxic hustle  
3. **Feel-good Stories** — Tiny narratives with a warm payoff (mostly Phase 2+)

---

## 2. Honesty check on the dream cadence

**Owner target:** 3 Shorts/day (15–60s) + 1 long-form/day (3–4 min).

> **Flag (critical):** For a **solo creator on free tools**, that cadence is **unrealistic until reusable puppets + a BG library exist**. Rigging 8 characters + writing/recording/animating/editing ~25–30 minutes of finished animation *per day* is a multi-person studio load. Pushing it too early burns out the channel before YPP.

**Improvement:** Keep the dream as **Phase 3 north star**, but ship in phases that match [`CHANNEL_KIT.md`](../CHANNEL_KIT.md) (1–2 Shorts/day first).

---

## 3. Phased cadence (honors the vision)

| Phase | Duration (typical) | Cadence | Focus |
|-------|--------------------|---------|--------|
| **0 — Cast + rigs** | 1–3 weeks | 0 public uploads *or* 1 test Short (unlisted) | Model sheets, 2–3 hero puppets, 4–6 BGs, voice + lip-sync pipeline smoke-tested |
| **1 — Shorts-first** | Weeks until ~1k subs *or* strong traction | **1–2 Shorts/day** (min 7/week); long-form **0–1/week** optional | Match CHANNEL_KIT; batch-write Sun; animate Mon–Thu; schedule; YPP Shorts track |
| **2 — Cut Shorts from long-form** | After 2+ puppets reliable | Shorts **5–7/week** + **1 long-form/week** (3–4 min) | One weekly episode → 2–4 Shorts clipped; watch-hours + loyalty |
| **3 — Scale toward daily dream** | After templates + muscle memory | Aim **2–3 Shorts/day**; long-form **3–5/week** only if helpers/templates allow | Still not “1 long every day” unless you add help or extreme reuse |

**YPP path (Shorts-first):** 1,000 subs + **10M Shorts views / 90 days** *or* 1,000 + 4,000 public watch hours / 12 months. Phase 1 optimizes for the Shorts view track.

---

## 4. Character system (CheerToons cast)

Eight core recurring characters (full bible: [`CHARACTER_BIBLE.md`](CHARACTER_BIBLE.md)):

| # | Name | Role | One-line bio |
|---|------|------|--------------|
| 1 | **Sunny Bloom** | Dreamer | Sees the bright version of every plan — sometimes before the plan exists. |
| 2 | **Mira Steady** | Realist | Soft voice, hard numbers; keeps the crew honest without crushing hope. |
| 3 | **Coach Glow** | Mentor | Ex-hustle coach who learned rest is part of winning; pep without shame. |
| 4 | **Pip Try** | Struggler | Tries, trips, tries again — the audience’s favorite “me too” friend. |
| 5 | **Ziggy Giggles** | Comic Relief | Timing weapon; laughs *with* everyone, never punches down. |
| 6 | **Max Spark** | Overachiever | Checklist energy; learns that done > perfect (eventually). |
| 7 | **Luna Drift** | Free Spirit | Follows curiosity; reminds the cast to play on purpose. |
| 8 | **Nova Cheer** | Newcomer | Fresh eyes; asks the question the audience was thinking. |

Optional later: **Nori** (warm narrator) · **Riva** (friendly rival). Do not expand cast until Phase 1 is stable.

**Reuse rule:** Every Short stars **1–3** characters max. Reuse BGs. Swap mouth/expression sheets, not full redraws.

---

## 5. Recommended tool stack (verified 2026 research)

**Primary stack (daily puppet Shorts):**

| Step | Tool | Why |
|------|------|-----|
| Design / parts | **Krita** (GPL) | Strong free painting; export PNG parts for cutouts |
| Animate / puppets | **Synfig Studio** (GPL) | Purpose-built **cutout** groups, pivots, reusable bone-style motion; lighter than full 3D suite for 2D daily |
| Voice | **Piper TTS** (MIT) | Fast local neural TTS; verified install on this box |
| Lip sync | **Rhubarb Lip Sync** (MIT) | CLI mouth cues from WAV; verified v1.13.0 here |
| Edit / captions polish | **Shotcut** (GPL) *or* DaVinci Resolve (free) | Free NLEs; Shotcut in Debian apt |
| Captions / STT | **faster-whisper** + ffmpeg | Local SRT; burn-in with ffmpeg `subtitles` |
| SFX / music | YT Audio Library, Pixabay, Freesound | Check each license; prefer CC0 / YT-cleared |
| Plan | Spreadsheet / Notion | Batch scripts + schedule |

**Fallback primary animator:** **Blender 4.x Grease Pencil** (GPL) — more powerful camera/compositing; steeper for pure cutout daily work. Apt: `blender` 4.3 on Debian trixie.

**Not recommended for this channel’s commercial Shorts:**

- **Pencil2D** — frame-by-frame only; community explicitly points cutout users to OpenToonz / Synfig / Blender  
- **Cascadeur Free** — **3D** tool; free tier **non-commercial** + `.casc`-only export → unsuitable for YouTube monetization path  
- **Coqui TTS** — heavier; Piper is enough for Phase 0–1 voices  

**OpenToonz** remains a strong cutout alternative (Skeleton + IK; Toon Boom–like). Prefer if you already know it; Synfig stays default for lighter daily puppets. Details: [`TOOL_STACK.md`](TOOL_STACK.md).

---

## 6. Weekly batch workflow (Phase 1)

**Karachi evenings recommended** (batch), then schedule uploads for tested peak windows.

| Day | Batch work |
|-----|------------|
| **Sun** | Write 7–14 Short scripts (hooks + dialogue); assign cast + BG; lock CTAs |
| **Mon** | Piper voices for week; Rhubarb JSON; import to Synfig |
| **Tue–Wed** | Animate / render 9:16 masters (reuse actions: nod, shrug, walk-in) |
| **Thu** | Edit in Shotcut/Resolve; burn captions; loudness check |
| **Fri** | Thumbnails (optional for Shorts), titles, schedule in Studio |
| **Sat** | Buffer / Community post / one feel-good Long if energy allows |

**Per Short target time (after puppets exist):** 45–90 minutes end-to-end. If longer, simplify staging (2 shots max).

---

## 7. Quality checklist (every upload)

- [ ] Hook in **first 1 second** (face + on-screen text)  
- [ ] Punchline / payoff by **8–12s** (or clear beat if 30–60s)  
- [ ] On-screen text + captions  
- [ ] Soft CTA (“Follow for daily cheer”) — no spammy hype  
- [ ] Brand colors from `brand/colors.md`; CheerToons logo sting OK at end  
- [ ] **Not** Made for Kids; Entertainment; English  
- [ ] No ByteCode Media marks, handles, or tech framing  
- [ ] Safe for workplace share; no mean-spirited punchlines  

---

## 8. YPP & monetization (Shorts-first)

1. Phase 0 assets → Phase 1 consistent Shorts  
2. Hit eligibility → apply YPP (confirm Pakistan AdSense docs)  
3. Then memberships / Super Thanks / merch (stickers)  
4. Compilations for watch hours once long-form exists  

See CHANNEL_KIT monetization roadmap.

---

## 9. Improvements woven in (vs original)

| Original | Improvement |
|----------|-------------|
| 3 Shorts + 1 long **daily** immediately | Phased cadence; Long daily only as Phase 3 aspirational |
| Tool list as equals | **One primary stack** + fallbacks; Cascadeur/Pencil2D ruled out for this use case |
| Generic roles | Named CheerToons cast + bible + art folders |
| “Pull Shorts from long-form” early | Deferred to **Phase 2** (need a long to cut from) |
| Zero structure | Full `pipeline/` with templates, Week-1 scripts, INSTALL verified notes |

---

## 10. Immediate next action

1. ~~Sunny Bloom concept art~~ — drafted in `pipeline/characters/sunny-bloom/art/`.  
2. **CT-S-001 ready to upload** (Format B standing Short with Sunny) — `pipeline/exports/CT-S-001/CT-S-001_final.mp4` + `UPLOAD_SEO.md`.  
3. Design Pip Try next; then Format A dialogue Shorts.  

Do **not** expand to 8 fully finished puppets before shipping the first 3 Shorts.

---

## 11. Audio copyright rule (mandatory)

- **Never** use copyrighted popular songs, TikTok trend audio, or “personal use only” packs.
- Prefer **YouTube Audio Library** (Attribution not required) for beds; **CC0** (Kenney) for stingers; Freesound **CC0** only; Pixabay only with Content ID awareness.
- Every upload checklist must log: **track name + license + URL** (+ attribution text / license certificate path when applicable).
- Libraries: [`pipeline/audio/MUSIC_LIBRARY.md`](../pipeline/audio/MUSIC_LIBRARY.md) · [`pipeline/audio/SFX_LIBRARY.md`](../pipeline/audio/SFX_LIBRARY.md)

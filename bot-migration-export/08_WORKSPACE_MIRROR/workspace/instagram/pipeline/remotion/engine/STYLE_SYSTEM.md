# LATEST OVERRIDE 2026-10-31 19:40 PKT (Waqas via tech expert) - TOPIC THEMES for every NEW Reel. Nov 1 Reels (senior-code-rules, vpn-how-it-works) post AS-IS; do not rebuild them or touch their APPROVE.json.
DO NOT CHANGE: Inter font, caption style/animation, 60fps ease-out smoothness, safe box, logo + SUBSCRIBE end card.
1. Every topic gets a clearly different look: background TYPE (dark / light / gradient / tinted), accent palette, text + keyword colours. Library: `pipeline/remotion/engine/src/themes.json` (TS: `engine/src/theme.ts` THEMES). Set `"themeId": "<id>"` in spec_src.json; build.py expands it into props.theme (+ themeId).
   security-navy (dark: security/VPN/auth) | network-teal (dark: networking/DNS/HTTP) | ai-purple (deep-purple gradient: AI/LLM/ML) | db-green (light: databases/SQL) | career-amber (warm amber tint: career/jobs) | cloud-sky (light-blue gradient: cloud/devops) | code-graphite (dark: languages/coding) | hardware-copper (dark: hardware/CPU/OS) | web-coral (coral tint: web/frontend) | systems-slate (light slate: system design/linux/CS basics).
2. Never share a background or palette between two Reels in a row or the two Reels of the same day. If two same-day topics map to the same category, pick the neighbouring theme (e.g. security-navy vs network-teal).
3. Subtitle pill is picked automatically by bg luminance (`pillStyle()`): light pill on light bgs (unchanged), dark outlined pill (rgba(8,10,18,.82) + accent ring) on dark/gradient bgs. Never force a light theme to make captions readable.
4. Soft gate `soft_theme_differs_prev3` (gates/theme_diff.py via checks.py): compares theme id, bg (props bgBase + mean bg sampled from the mp4 margin) and accents (CIE76 deltaE, warn < 20) against the previous 3 Reels (calendar-v2-progress.json prebuilt/history + PUBLISHED.json) and the same-day other slot. WARN only; reviewer checks out/theme_diff.json. Log `theme=<id>` for every Reel in rotation-log.md.
5. 8:12 prebuild: choose themeId per slot from topic category BEFORE building, run theme_diff.py, change theme on any WARN, and list the theme in the review pack + rotation-log.
6. checks.py lit metric is now theme-aware (content vs the frame's own bg) so dark themes are not misread as empty frames.

# ByteCode smooth style system (v0.1, pilot)

One style system with a different theme per topic. The motion, type and layout rules stay fixed. The palette, background, icons and accent change to suit each topic.
Code: `pilot/app/src/Pilot.tsx` (engine) and `pilot/app/src/theme.ts` (theme tokens). Built with Remotion 4, 1080x1920 at 60fps.

## Constant (never changes)
- **Motion:** every reveal uses cubic-bezier(0.22,1,0.36,1) ease-out, about 0.6s, no overshoot or bounce. The camera uses a gentle (0.45,0,0.2,1) curve over about 1.1s.
- **Reveal pattern:** fade in and slide up 16–40px. Children stagger 0.09s apart (icon, then title, then subtitle).
- **Camera:** one infinite canvas with pan and zoom only, no scene cuts. It opens close on the hook object and ends by zooming out to the full map.
- **Pacing:** a new visual event every 2–3s, timed to narration word timestamps from Kokoro plus faster-whisper.
- **Type:** Inter. Header is 62px/800 with -1.5 tracking, with the key word in the accent colour and a short accent underline that draws in. Card titles are 40/700 and subtitles 25/500. Captions are 58/700, in chunks of up to 4 words, with the spoken word highlighted in the accent colour.
- **Shapes:** 12px radius cards with soft layered shadows. Icon tiles are 104px squares with a 10% tint of the node colour. Line icons use a 3px stroke with round caps.
- **Connectors:** curved arrows that draw on via stroke-dash, with the arrowhead appearing at the end and a label chip popping in when the line finishes.
- **Layout:** a fixed screen-space header at top-left over a background fade band, the canvas in the middle and captions in the bottom third. A numbered recap appears on the final zoom-out.
- **Voice:** Kokoro af_heart, calm, about 155–170 wpm, written in plain beginner words.

## Per-topic theme tokens (changes)
`bg, bgGrid (background texture), card, ink, sub, accent, accent2, line, shadow, nodes{...}`, plus the icon set and background motif.

| Topic | bg / texture | accent / accent2 | node colours | icon set and motif |
|---|---|---|---|---|
| **Click a link (this pilot)** | #EEF3FB paper-blue, dot grid | indigo #4F5BD5 / teal #12A594 | browser indigo, DNS amber, server sky, DB teal | browser window, phone book, server rack, cylinder; "web/network" feel |
| **Cloud computing** (cf. LPJ1zHDC0Ck) | #FFFFFF white, no texture | violet #6D28D9 / orange #EA580C | provider orange, user violet, scale green | cloud, rack, chart bars, coins; warm "data-centre" feel |
| **Linux / terminal internals** | #0F1419 dark slate, faint 1px line grid | lime #A3E635 / cyan #22D3EE (flat, no glow) | kernel lime, process cyan, file amber | terminal window, folder tree, gear, chip; dark cards #1A2129 with a 0 8px 24px rgba(0,0,0,.4) shadow |
| **Security / passwords** | #FFF8F1 cream, diagonal hatch | crimson #DC2626 / navy #1E3A8A | attacker red, user navy, vault gold | lock, key, shield, mask; "heist" storyboard feel |

Rules for a new theme: keep contrast at 4.5:1 or above for text, use no more than 4 node colours plus 2 accents, use no glow, and keep the shadow soft (dark themes use deeper but still blurred shadows). Choose the palette from the topic's real-world metaphor.

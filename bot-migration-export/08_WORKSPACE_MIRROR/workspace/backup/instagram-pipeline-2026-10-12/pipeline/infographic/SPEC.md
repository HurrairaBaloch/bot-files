# INFOGRAPHIC Reel style — script spec (9:16, 1080x1920)

User rule 2026-10-09 20:18 PKT (via ByteCode YouTube): ALL new IG + FB Reels use this style until Waqas changes it.
Builder: `pipeline/build_reel_infographic.py` · renderer: `pipeline/infographic/info_v.py` (copied + adapted from the
YouTube long video `/workspace/youtube/bytecodemedia_yt/longform/system-design-mistakes/pipeline/v5/info.py`, never
edit the original; `info_ref_16x9.py` here is an untouched copy) · template:
`pipeline/templates/style_infographic_example/script.json` · sample: `reels/_style_tests/infographic-sample/`.

```
/workspace/.venv-ig/bin/python pipeline/build_reel_infographic.py --script reels/<slug>/script.json --out reels/<slug> --platform instagram|facebook --plan          # TTS + word times + cue/beat/duration check (~40 s)
/workspace/.venv-ig/bin/python pipeline/build_reel_infographic.py --script reels/<slug>/script.json --out reels/<slug> --platform instagram|facebook --preview 1.0,12,30   # PNGs -> out/qa/
/workspace/.venv-ig/bin/python pipeline/build_reel_infographic.py --script reels/<slug>/script.json --out reels/<slug> --platform instagram|facebook                  # full build (~1.5-2 min)
```
`--sample` = throwaway test (writes SAMPLE_PREBUILT_READY.md, not logged). `--force-tts` re-synthesises the voice.

## Top-level fields
`title, topic, platform, slot, hook_spoken (= scene-1 narration start), hook_options (5), onscreen_hook (tag + head
of scene 1, DIFFERENT words from the spoken hook), search_phrase, cover_title (<= 3 words, no caption words),
cover_kicker "", cover {nodes: 1-4 [{icon, col, fail?: melt|overload|down}], fix_icon}, caption {line1 (search
phrase first), cta (ONE), hashtags (exactly 5 topic tags)}, alt_text, loop_line, sources (>= 1; facts verified)`.

## Scenes (4-8; voice-first: scene = 0.20 s + voice + 0.50 s; total 30-60 s)
Each scene = `{"narration": "...", "ig": {...}}`. Narration 1-4 sentences, numbers as words, no markdown.
Recommended arc (the sample): 1 HOOK diagram (state bad, fails on screen within the hook) · 2 card 01 THE WRONG WAY ·
3 diagram state bad (the wrong design + failure animation) · 4 card 02 THE FIX · 5 diagram state good (the fix) ·
6 recap (cheat sheet + ONE spoken CTA + loop line). The builder REQUIRES a bad diagram with a fail/stamp event BEFORE
a good diagram, and a recap last.

### ig.kind = "diagram"
`state` bad|good|neutral (red/green glow, tag icon, headline gradient fire/fresh/brand) · `tag` (pill, e.g.
"01 · THE WRONG WAY") · `head` (<= 8 words; wraps to 2 balanced lines) · `nodes` 2-7 · `edges` · `events`.
- node: `{id, icon, label, sub?, col, x, y | pos:[col,row], lab: below|right|left|above, cue?}`. Grid helper `pos`:
  cols x 200/540/880 (fractional ok), rows y 580/780/980/1180. Card is 156 px. Keep nodes within y 500-1180 and
  x 140-940; nothing right of x 965 below y 960 (IG/FB buttons); content must end above y 1330 (caption band).
  Icons (self-drawn, NO vendor logos): users server db cache lb phone card mail doc chart queue inbox shield key
  bell monitor clock edit lock laptop browser package bot skull cookie gear globe worker.
  Colors: cyan blue violet pink amber teal green red gray white orange lime.
- edge: `{a, b, col, flow (packets), cue?, ramp:[cue0,cue1] + to, burst: cue (red packet storm), stop: cue,
  seq: [[cue, seconds, col], ...] (single packets), cut: cue (packet dies with red X), offset, once}`.
- events: `callout {node, text <= 6 words, col, cue, dx, dy}` (pill + leader line) · `chip {x, y, text, col, cue,
  mono?, solid?}` · `fail {node, style melt|overload|down, cue}` (flames/drips/shake/red X) · `stamp {x, y, text,
  cue}` (red rotated stamp: 503, 401, DOUBLE CHARGE) · `check|xmark {node, cue}` · `meter {node, label, t0, until,
  dx?, dy?}` · `math {x?, y, text, cue}` · `clock {x, y, label | from+until+max, cue}` · `ttl {node, t0, cue, secs}` ·
  `waiting {nodes, cue, text?}` · `counter {node, prefix, steps:[[cue, n]]}` · `spof {nodes, cue}` · `steps {x, y,
  col, title, lines, cues, cue}` · `lockbadge {edge, text, cue}` · `zones {boxes:[[x0,y0,x1,y1,label]], cue}` ·
  `tip {text, cue, y?}` · `code {y, x?, title, lines (<= 6, <= 40 chars), output, cue, out_cue?, check:{lang
  python|javascript|sql|bash, setup?: file, lines?: real code if the card is shortened, expect?}}` — every code card
  is RUN by the builder and stdout must equal `output` (else CODE CHECK FAIL).
- `cue` = a word/phrase actually spoken in THAT scene (prefix match per word: "retr" matches "retries"). A number is
  a narration fraction (0.5 = halfway). Missing cue phrases FAIL the build (sync). Scene 1 nodes appear instantly.

### ig.kind = "card"
`{n, of, kicker, head, sub, icon, col, grad?}` big numbered tile (01, 02 ...) + kicker pill + gradient headline.

### ig.kind = "panels"
`{tag?, head, top:{title, icon, col, lines<=3, cues?}, bottom:{..., cue}}` stacked wrong (top) / fix (bottom).

### ig.kind = "recap" (must be last)
`{head, sub?, items: 2-4 [{n, bad, fix, icon, col, cue}], foot?: {text, col, cue}}` cheat-sheet rows: wrong way struck
through in red, the fix with a green check.

## QA (`out/build_summary.json` → `qa_pass` AND `checks.viral_ok`)
viral checks (before TTS; full build stops on FAIL) · code checks · voice af_heart 0.82 · duration 30-60 s ·
1080x1920 H.264/AAC 30 fps · safe zone (top 220, sides 60, right-lower x 965 / y 960, content above y 1330, captions
in 1340-1560) · hook headline drawn at t = 1.0 s · sync (all cues spoken, no beat gap > 3.2 s, no whisper fallback) ·
custom cover (≤ 3 words, 4:5-crop safe) · sources present · loudness ≈ -14 LUFS.
Outputs: `out/reel.mp4, cover.png, caption_seo.txt, caption.txt, alt_text.txt, PREBUILT_READY.md (PLATFORM line),
build_summary.json, safe_zone_report.json, qa/contact_sheet.png`; a failed build writes `out/BUILD_FAILED.md` + exit 1.

## v2 (user rule 2026-10-09 23:11 PKT) — LOCKED style until Waqas changes it
### Topic-relatable icons (self-drawn, no vendor logos)
Original set plus: user cloud container terminal code cpu brain bug warning fire router api token unlock eye search
hourglass firewall envelope/message idcard hacker storage. Pick icons that SHOW the topic: security = lock/key/shield/
hacker/firewall, supply chain = package + skull/bug, login/sessions = cookie/idcard/browser, messaging = queue/mail,
data = db/storage/cache, DevOps = container/cloud/terminal, AI = bot/brain/cpu. Unknown icon names fail validation.
### Flow types (edge fields)
`flow_type`: `request` (default dashed + packets) · `response` (thin green dashes back; auto-offset from the request) ·
`retry` (curved loop with a spinning retry arc, packets keep re-firing) · `conveyor` (queue belt: rails + slow
boxes) · `fanout` (or `"b": ["s1","s2","s3"]`, expanded into one edge per target). `bend` (px) curves any edge.
`packet`: dot (default) cookie package key mail token doc lock skull bug card idcard user (icon-in-a-bubble packets).
### Sound design (`pipeline/infographic/sfx/`, generated by `sfx_gen.py`, CC0/self-made)
Automatic: whoosh on each cut · pop when a node/card/callout appears · tick at each single packet start/end · glitch +
crash on `fail` · stamp + alarm on `stamp` · glitch on `xmark` · riser 0.9 s before a good diagram / fix card · chime on
the green fix and every `check`. Extra per scene: `"sfx": [{"sound": whoosh|pop|tick|glitch|alarm|crash|chime|riser|
stamp, "cue": phrase or fraction, "offset"?: s}]`; `"sfx_off": true` mutes a scene's automatic cues. Music bed
(`"music"`, default synth_pulse_118bpm.wav) is ducked -9 dB and SFX -4 dB while the voice speaks.
### Topic palette (`"palette"`)
`auto` (default, by topic/title/search_phrase keywords) or one of: security (deep crimson/black) · ai (purple/indigo) ·
database (teal) · networking (deep blue) · devops (dark cyan) · frontend (dark magenta) · languages (dark amber) ·
navy (legacy). All are dark so white text, red WRONG and green FIX stay readable; cards are tinted to the palette.
### Extra QA (all part of qa_pass)
`checks.sfx_ok`: a glitch/crash/alarm/stamp within 0.3 s of every fail/stamp cue and a chime within 1.5 s of each good
diagram's start · voice RMS >= 8 dB over music+SFX while speaking (`voice_over_bus_db`) · `checks.palette_ok`: palette
differs from the previous (earlier slot) Reel built for the same platform (non-infographic previous = pass).

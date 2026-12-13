# Workflow: from idea to exported video

All commands run from the studio root folder (the one containing `00_brand-kit`) unless noted. Python is `python` (3.12). Tools are used via
`python -m ...` because pip's script folder is not on PATH.

## 0. Toolchain installed (verified working)

| Tool | Version | Purpose | Check |
|---|---|---|---|
| FFmpeg | 9.0.2 | encode, audio, frames | `ffmpeg -version` |
| yt-dlp | 2026.10.26 | download references | `python -m yt_dlp --version` |
| faster-whisper | 1.2.1 | transcribe + word timings (CPU, int8) | used by scripts |
| Remotion | 4.0.542 | React -> video (main renderer) | `npx remotion versions` in `04_projects/remotion-studio` |
| HyperFrames | 0.9.33 (HeyGen, open source) | HTML -> video, plus `beats`, `measure`, `lint`, `diff` tools | `npx hyperframes --help` in `04_projects/hyperframes-studio` |
| edge-tts | 7.3.1 | neural voice-over (needs internet) | `python -m edge_tts --list-voices` |
| OpenCV / PySceneDetect / Pillow | - | reference analysis | used by scripts |
| Node / npm | 24.19 / 11.19 | runs Remotion/HyperFrames | `node -v` |

Not installed on purpose: a local TTS model. Kokoro was tried; the GitHub model download ran at ~12 KB/s
(hours), so edge-tts is used. If you want fully offline voice later, `huggingface_hub` is installed and
a Hugging Face mirror of Kokoro/Piper is the next thing to try.

## 1. Collect references

```bash
# put URLs (one per line) in 01_references/youtube/urls.txt or 01_references/instagram/urls.txt
cd 01_references/youtube
python -m yt_dlp -a urls.txt -f "bv*[height<=1080]+ba/b[height<=1080]" --merge-output-format mp4 \
  --write-info-json --write-thumbnail --convert-thumbnails jpg -o "%(autonumber)02d_%(id)s.%(ext)s"
```
Private/age-gated Instagram reels need a session: export cookies with a browser extension to a
`cookies.txt` file and add `--cookies cookies.txt`.

## 2. Analyse references

```bash
python 05_scripts/analyze_reference.py            # everything
python 05_scripts/analyze_reference.py youtube    # only names containing "youtube"
python 05_scripts/build_summary.py                # rebuild ALL_SUMMARY.json + table
```
Outputs: `06_transcripts/<name>.{txt,srt,json}` (word timestamps), `01_references/analysis/<name>/`
(contact sheet + analysis.json). Open a contact sheet to *see* the whole video on one page.

## 3. Write the script

Copy `05_scripts/hash-table.script.json`. One object per scene; wrap the words that should get the accent
colour in `*asterisks*`. Follow `STYLE_GUIDE.md` section 3 (hook -> promise -> problem/fix pairs -> twist ->
recap -> question + action). Aim for ~3 words/sec -> a 60 s video is ~180 words.

## 4. Create the video folder (one command)

```bash
python 05_scripts/new_video.py 05_scripts/<id>.script.json
```
This does three things, and is safe to re-run (it never overwrites files you have edited):
1. **Voice-over + timing**: synthesises each scene, stitches them, runs whisper for word timestamps, aligns those
   to *your script words*, writes `src/videos/<id>/data.json` and `public/audio/<id>-vo.mp3`.
   (`--skip-tts` re-aligns only; `--force` re-synthesises. Change voice with `"voice"` in the script JSON.)
2. **Scaffolds `src/videos/<id>/`** with `timeline.ts`, `Video.tsx`, `index.ts` and a *working starter layout*
   (each scene shows its accent words as big type, synced to the voice).
3. **Registers** it in `src/videos/index.ts` -> it appears as a Remotion composition named `<Id>` in PascalCase.

The script JSON also controls the look: `"category"` (top-left tag), `"short"` (top-right label) and
`"theme"` (`mint|cyan|lime|orange|purple|paper|auto`, see `STYLE_GUIDE.md` section 5).

## 5. Build the topic's visuals (this is the creative step)

Each topic gets its **own folder** and its **own scenes**: Docker -> containers on a host, image layers; Redis ->
cache in front of a database with hit/miss and a latency counter; hash table -> slots and arrows
(`src/videos/hash-table/` is the full worked example). Edit `src/videos/<id>/Video.tsx`: replace the starter
`KeywordScene` with custom scene components, and anchor every animation to spoken words with
`wf("<scene>", "<word>")` from `./timeline`, never to hard-coded frame numbers.

```bash
cd 04_projects/remotion-studio
npm run studio                       # live preview at http://localhost:3000
```

Shared, reusable parts (don't copy them, import them):
- `src/brand.ts` themes, fonts, safe zones, `ink()` / `alpha()` colour helpers
- `src/lib.ts` `makeTimeline`, easing, `prog`, `pop`
- `src/ui.tsx` `Background`, `TopBar`, `SceneTitle`, `Captions`, `card`, `Mono`
- `src/shared/VideoShell.tsx` theme + fonts + background + top bar + captions + voice + music + SFX; `SceneSeq`
- `src/shared/KeywordScene.tsx` the starter layout

Always use theme colours (`brand.color.accent`, `ink(0.1)`, `alpha(c.red, 0.2)`) and never hex literals in scenes,
so the video re-themes automatically.

## 6. Check a frame before the long render

```bash
npx remotion still src/index.ts HashTable ../../03_exports/_frames/test.png --frame=600 --scale=0.5
npx tsc --noEmit -p .               # type check
```

## 7. Render

```bash
cd 04_projects/remotion-studio
npx remotion render src/index.ts <Id> ../../03_exports/shorts/<name>_raw.mp4 --codec=h264 --crf=18
```
The 68 s 1080x1920 video is CPU-heavy because of blur/glow effects; expect 15-30 min on this PC.
Faster drafts: add `--scale=0.5`, or `--concurrency=8`. To try GPU compositing: `--gl=angle`.
Run long renders detached (see `project_env_gotchas` notes): PowerShell `Start-Process ... -WindowStyle Hidden`.

### 7b. Finalize for upload (always)

Remotion's raw output is full-range `yuvj420p` and quiet (about -19 LUFS). Fix both:
```bash
python 05_scripts/finalize_video.py 03_exports/shorts/<name>_raw.mp4 03_exports/shorts/<name>.mp4
```
-> yuv420p (TV range, BT.709), two-pass loudnorm to -14 LUFS / -1.5 dBTP, AAC 192k, faststart.
Keep the `_raw` file until you have watched the final once.

## 8. HyperFrames (alternative renderer)

```bash
cd 04_projects/hyperframes-studio
npx hyperframes init my-video --example blank --non-interactive --skip-skills --resolution portrait
cd my-video && npx hyperframes preview      # edit index.html (GSAP timeline), then:
npx hyperframes render . -o ../../../03_exports/shorts/my-video.mp4
```
Useful extras: `hyperframes beats` (detect beats in music), `hyperframes lint/check`,
`hyperframes measure` (measure cuts/motion of a reference video), `hyperframes diff`.
A 10 s test render completed successfully in ~1 min (`03_exports/hyperframes_smoke.mp4`).

## Where things go

| Stage | Folder |
|---|---|
| Brand fonts, colours, logos, music | `00_brand-kit` |
| Downloaded references + analysis | `01_references` |
| Your own raw footage / screen recordings | `02_raw-footage` |
| Finished videos / thumbnails | `03_exports` |
| Remotion / HyperFrames projects | `04_projects` |
| Scripts (video scripts + python tools) | `05_scripts` |
| Transcripts (references + own) | `06_transcripts` |
| Generated audio, images, b-roll, icons | `07_assets` |
| Docs (this folder) | `08_docs` |
| Tool downloads / models | `09_tools` |

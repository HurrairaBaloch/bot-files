# Setup on a new computer

This folder contains the whole studio: docs, scripts, the Remotion + HyperFrames projects, brand fonts, the
generated voice-over, references and the finished first video. It does **not** contain things that are installed
per computer: Python libraries, `node_modules`, FFmpeg, Node.js. Install those once (10-15 minutes), then everything works.

Read first: `README.md` (map of the folder), then `08_docs/STYLE_GUIDE.md` (what the videos look like) and
`08_docs/WORKFLOW.md` (how to make one).

## 1. Install the programs

| Program | Version tested | Windows | macOS | Linux |
|---|---|---|---|---|
| Python | 3.12 (3.10+ should work) | python.org installer | `brew install python` | apt / dnf |
| Node.js | 24 (20+ should work) | `winget install OpenJS.NodeJS` | `brew install node` | nodejs.org |
| FFmpeg (+ffprobe) | 9.0 | `winget install Gyan.FFmpeg` | `brew install ffmpeg` | `apt install ffmpeg` |

Open a **new** terminal afterwards and check: `python --version`, `node -v`, `ffmpeg -version`, `ffprobe -version`.

## 2. Install the libraries

```bash
# from the studio root folder (the one that contains 00_brand-kit)
python -m pip install -r requirements.txt

cd 04_projects/remotion-studio
npm install

# optional - only if you want the HyperFrames renderer too
cd ../hyperframes-studio
npm install
```

## 3. Check that it works (about 2 minutes)

```bash
cd 04_projects/remotion-studio
npx remotion still src/index.ts HashTable ../../03_exports/check.png --frame=1042 --scale=0.4
```
You should get a picture of the hash-table video (the collision scene). The first run downloads a headless Chrome
(about 100 MB) - that is normal.

Preview the whole video live: `npm run studio` (opens http://localhost:3000).

## 4. Make a video

```bash
# 1. copy 05_scripts/hash-table.script.json, edit the text / id / category / theme
# 2. one command: voice-over + timing + new folder + registration
python 05_scripts/new_video.py 05_scripts/my-topic.script.json
# 3. design the topic's visuals in 04_projects/remotion-studio/src/videos/my-topic/  (see WORKFLOW.md)
# 4. render + finalize
cd 04_projects/remotion-studio
npx remotion render src/index.ts MyTopic ../../03_exports/shorts/my-topic_raw.mp4 --codec=h264 --crf=18
cd ../..
python 05_scripts/finalize_video.py 03_exports/shorts/my-topic_raw.mp4 03_exports/shorts/my-topic.mp4
```

## 5. What downloads automatically on first use

- **Whisper model** (from Hugging Face): `small` about 0.5 GB, `base` about 0.15 GB. Needs internet once.
- **Headless Chrome** for Remotion / HyperFrames: about 100 MB, once.
- **edge-tts** sends each script line to Microsoft's speech service to get the voice. Needs internet every time you
  generate voice-over, and the script text leaves the computer. Don't put confidential text in a script.

## 6. Things that went wrong before (so they don't go wrong for you)

- `edge-tts` older than 7.3 fails with HTTP 403 -> `python -m pip install -U edge-tts`. If it says "No audio was received",
  just re-run; the script retries and skips scenes already done.
- faster-whisper 1.2.1 and PyAV 19 don't get along. The scripts already avoid the problem (they decode audio with FFmpeg),
  don't "fix" it by changing `load_audio`.
- If `yt-dlp` is "not recognised", use `python -m yt_dlp ...`.
- Windows PowerShell 5.1 doesn't understand `&&`; run the commands on separate lines, or use PowerShell 7 / Git Bash.
- Rendering 1080x1920 is CPU heavy (blur and glow effects): about 25 minutes for 68 s on a mid-range PC. Use
  `--scale=0.5` for quick drafts.
- Instagram links that need a login can't be downloaded without a `cookies.txt` (see `WORKFLOW.md` step 1).

## 7. Replace the placeholder brand

Channel name `Your Channel` and handle `@yourchannel` are placeholders. Change them in `00_brand-kit/brand.json` **and**
`04_projects/remotion-studio/src/brand.ts` (the renderer reads the latter). Colours come from the theme chosen per video.

## 8. A note on `01_references/`

Those are other creators' videos, kept only as private style study material. If you share this folder further, consider
deleting the `.mp4` files in `01_references/youtube` and `01_references/instagram`: the analysis (contact sheets,
transcripts, `urls.txt`) stays, and the videos can be re-downloaded with yt-dlp.

## 9. Working with Claude Code (optional)

Open Claude Code in this folder and ask it to read `README.md` and everything in `08_docs/`; they contain the decisions
and the workflow. (Claude's private session notes from the original computer are not part of this folder.)

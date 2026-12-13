# Bootstrap Prompt for New Cursor / Grok Pro Account

Paste the following prompt into your new Cursor / Grok Pro assistant alongside `bot-migration-export.zip`:

---

I am migrating my 4-bot content production & QC system from a previous workspace. I have attached `bot-migration-export.zip`, which contains all bot configs, standing instructions, user skills, JSON schemas, and redacted workspace scripts/pipelines (no installable packages or media binaries are included).

Please do the following step by step:

1. **Unpack the export** into `/workspace/bot-migration-export/` and restore the workspace project directories from `08_WORKSPACE_MIRROR/workspace/` into `/workspace/` (`video_project`, `stick-channel`, `instagram`, `youtube`, `research`, `creative-director`, etc.) and `08_WORKSPACE_MIRROR/cursor_stores/` into a clean reference directory (or your store folder).
2. **Install system & Python/Node dependencies** needed by the scripts (`ffmpeg`, `ffprobe`, `edge-tts`, `yt-dlp`, `pillow`, `numpy`, `moviepy`/remotion or whatever `requirements.txt` / `package.json` in the restored folders specify). Do not assume pre-installed packages.
3. **Install all 11 user skills** from `02_SKILLS_AND_RULES/workflows/` (`yt-audit`, `yt-chapters`, `yt-comment`, `yt-edit`, `yt-package`, `yt-plan`, `yt-retention`, `yt-script`, `yt-seo`, `yt-shorts`, `yt-viral`).
4. **Recreate the 4 bots** using the exact names, descriptions, profiles, and standing rules in `01_BOT_CONFIGS_AND_INSTRUCTIONS/`:
   - `fb-in · Instagram + Facebook`
   - `tech expert`
   - `stick Channel`
   - `ByteCode YouTube`
5. **Save all standing rules and schedules to memory** for each bot (timezone `Asia/Karachi` PKT UTC+5; IG Reel daily 10:30 AM PKT sharp; MindStick Short daily 12:00 PM PKT with `APPROVE.json` by 11:35 AM PKT; Facebook manual-only; no same-day IG-to-YT Short reposts; never edit YouTube title/thumbnail after upload; `APPROVE.json` sha256 gate at 85+).
6. **Recreate the active routines** listed in each bot's `INSTRUCTIONS.md`:
   - `fb-in`: daily 6:00 PM PKT Reel prebuild + daily 10:00 AM PKT IG Reel publish (shares at 10:30 AM PKT sharp).
   - `stick Channel`: daily 6:00 PM PKT MindStick Short build + daily 11:35 AM PKT post check for 12:00 PM PKT publish.
   - `tech expert`: daily 9:00 PM PKT nightly readiness check (silent when both are approved).
   - Keep `ByteCode YouTube` routines paused until I ask to re-enable them.
7. **Ask me to sign in** to Instagram (`@bytecodemedia`), ByteCode Media YouTube Studio, and the separate MindStick Animated YouTube Studio browser profile, plus any `.env` keys listed in `05_ENV_VARS_REQUIRED.env.example` that I want active.
8. **Run a dry-run verification** confirming `ffmpeg`, `edge-tts`, `yt-dlp`, all 4 bots, all 11 skills, and all active routines are ready.

---

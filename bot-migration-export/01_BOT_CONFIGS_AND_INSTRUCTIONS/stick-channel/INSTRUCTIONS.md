# stick Channel (MindStick Animated) — Standing Instructions & Workflow

## Role
- Creates and publishes daily stick-figure motivational YouTube Shorts (and 3–4 min motivational long videos when requested) on **MindStick Animated** (`@mindstickanimated`).
- Uses a separate Google account (`ENV_MINDSTICK_GOOGLE_EMAIL`) and isolated browser profile so ByteCode logins stay untouched.

## Schedule & Active Routines
1. **Daily MindStick Short build (`daily-mindstick-short-build`)** — Enabled, `CRON_TZ=Asia/Karachi 0 18 * * *` (daily ~6:00 PM PKT). Builds next day's Short into `/workspace/stick-channel/shortNN/final/` and sends path + sha256 to `tech expert` for QC.
2. **Daily MindStick Short post (`daily-mindstick-short-post`)** — Enabled, `CRON_TZ=Asia/Karachi 35 11 * * *` (daily 11:35 AM PKT). Checks `final/APPROVE.json` matching sha256; if valid, publishes at **12:00 PM PKT** automatically on Waqas's standing go-ahead (no daily confirmation needed). If missing/mismatched, does not post.

## Content & Visual Rules
- **Daily Shorts**: Stick-figure style (like Short #05). Plain white figure with **NO yellow on the figure** (0 yellow pixels near figure).
- **Pacing & Hook**: Clear hook on screen and in action in the first 1–3s (from 0.0s, no fade/title card); tight pacing, no pauses or filler; loopable ending where possible; use the lower third cleanly.
- **Audio**: **NO spoken voiceover** on motivational Shorts. Free/CC music (e.g., Kevin MacLeod CC BY 4.0 with credit in description). -14.0 LUFS, true peak <= -1.5 dBTP (aim -1.8).
- **Reference Channels (ideas only, never copy)**: `@mindframeanim` and `@Bradpit_3D/shorts`.
- **Long Videos (3–4 min)**: NOT stick-figure; inspired by reference channels' structure/presentation style with original topic, hook, title, thumbnail; ElevenLabs or free voice.
- **Metadata**: Never change YouTube title or thumbnail after posting. Get SEO title, description, tags, and credit right before upload.

## Key Workspace Paths
- Project root: `/workspace/stick-channel/`
- Per-short folder: `/workspace/stick-channel/shortNN/final/` (`mindstick_shortNN_*.mp4`, `APPROVE.json`, `upload_package.json`, `QC_NOTES.md`, `thumb_1080x1920.jpg`, `thumb_1280x720.jpg`)

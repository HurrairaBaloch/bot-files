# 4-Bot Migration Export

Generated: 2026-12-11 (Asia/Karachi, UTC+5)
Owner: Waqas Ahmad

## Included
- `01_BOT_CONFIGS_AND_INSTRUCTIONS/`: Verbatim `profile.json`, `settings.json`, and complete standing `INSTRUCTIONS.md` for all 4 bots (`fb-in`, `tech-expert`, `stick-channel`, `bytecode-youtube`).
- `02_SKILLS_AND_RULES/workflows/`: All 11 user-created YouTube skills verbatim from `/home/box/agent-data/workflows/`.
- `03_SCHEMAS_AND_CONFIGS/`: `APPROVE.json` schemas for IG Reels and MindStick Shorts.
- `05_ENV_VARS_REQUIRED.env.example`: Required environment variable placeholders and browser login checklist.
- `06_BOOTSTRAP_PROMPT.md`: Ready-to-paste bootstrap prompt for the new Cursor / Grok Pro account.
- `08_WORKSPACE_MIRROR/`: Complete redacted mirror of 6,926 workspace & store source files, scripts, templates, `MASTER_REEL_INSTRUCTIONS.md`, `SETUP_NOTES.md`, `TEMPLATE.md`, pipelines, and configs.

## Excluded (Lean & Safe)
- No installable packages (`node_modules`, `.venv`, `site-packages`, caches).
- No large binary media (`.mp4`, `.wav`, `.mp3`, `.png`, `.jpg`).
- No secrets, cookies, browser profiles, or credentials (all secret-like values redacted to `ENV_VAR_NAME`).

## Top-Level Tree (depth <= 3)
```
01_BOT_CONFIGS_AND_INSTRUCTIONS/
01_BOT_CONFIGS_AND_INSTRUCTIONS/bytecode-youtube/
01_BOT_CONFIGS_AND_INSTRUCTIONS/bytecode-youtube/INSTRUCTIONS.md
01_BOT_CONFIGS_AND_INSTRUCTIONS/bytecode-youtube/profile.json
01_BOT_CONFIGS_AND_INSTRUCTIONS/bytecode-youtube/settings.json
01_BOT_CONFIGS_AND_INSTRUCTIONS/fb-in/
01_BOT_CONFIGS_AND_INSTRUCTIONS/fb-in/INSTRUCTIONS.md
01_BOT_CONFIGS_AND_INSTRUCTIONS/fb-in/profile.json
01_BOT_CONFIGS_AND_INSTRUCTIONS/fb-in/settings.json
01_BOT_CONFIGS_AND_INSTRUCTIONS/stick-channel/
01_BOT_CONFIGS_AND_INSTRUCTIONS/stick-channel/INSTRUCTIONS.md
01_BOT_CONFIGS_AND_INSTRUCTIONS/stick-channel/profile.json
01_BOT_CONFIGS_AND_INSTRUCTIONS/stick-channel/settings.json
01_BOT_CONFIGS_AND_INSTRUCTIONS/tech-expert/
01_BOT_CONFIGS_AND_INSTRUCTIONS/tech-expert/INSTRUCTIONS.md
01_BOT_CONFIGS_AND_INSTRUCTIONS/tech-expert/profile.json
01_BOT_CONFIGS_AND_INSTRUCTIONS/tech-expert/settings.json
02_SKILLS_AND_RULES/
02_SKILLS_AND_RULES/workflows/
02_SKILLS_AND_RULES/workflows/yt-audit/
02_SKILLS_AND_RULES/workflows/yt-chapters/
02_SKILLS_AND_RULES/workflows/yt-comment/
02_SKILLS_AND_RULES/workflows/yt-edit/
02_SKILLS_AND_RULES/workflows/yt-package/
02_SKILLS_AND_RULES/workflows/yt-plan/
02_SKILLS_AND_RULES/workflows/yt-retention/
02_SKILLS_AND_RULES/workflows/yt-script/
02_SKILLS_AND_RULES/workflows/yt-seo/
02_SKILLS_AND_RULES/workflows/yt-shorts/
02_SKILLS_AND_RULES/workflows/yt-viral/
03_SCHEMAS_AND_CONFIGS/
03_SCHEMAS_AND_CONFIGS/ig_approve.schema.json
03_SCHEMAS_AND_CONFIGS/mindstick_approve.schema.json
05_ENV_VARS_REQUIRED.env.example
06_BOOTSTRAP_PROMPT.md
08_WORKSPACE_MIRROR/
08_WORKSPACE_MIRROR/cursor_stores/
08_WORKSPACE_MIRROR/cursor_stores/store-9b23d53d-e5cd-423f-bde9-59fd73cb5898/
08_WORKSPACE_MIRROR/cursor_stores/store-f28d36d8-c5ed-451f-b0f1-c34fcb0e5124/
08_WORKSPACE_MIRROR/workspace/
08_WORKSPACE_MIRROR/workspace/backup/
08_WORKSPACE_MIRROR/workspace/bytecodemedia/
08_WORKSPACE_MIRROR/workspace/creative-director/
08_WORKSPACE_MIRROR/workspace/instagram/
08_WORKSPACE_MIRROR/workspace/refs/
08_WORKSPACE_MIRROR/workspace/research/
08_WORKSPACE_MIRROR/workspace/scratch/
08_WORKSPACE_MIRROR/workspace/stick-channel/
08_WORKSPACE_MIRROR/workspace/upload_fb/
08_WORKSPACE_MIRROR/workspace/uploads/
08_WORKSPACE_MIRROR/workspace/video_project/
08_WORKSPACE_MIRROR/workspace/what-if-story-engine-src/
08_WORKSPACE_MIRROR/workspace/youtube/
```

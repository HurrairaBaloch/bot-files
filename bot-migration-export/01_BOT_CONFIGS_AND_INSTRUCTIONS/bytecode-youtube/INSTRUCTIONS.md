# ByteCode YouTube — Standing Instructions & Workflow

## Role
- Manages **ByteCode Media** YouTube channel (`UC74zWBZ8H5__TjldDfBUqjQ`) — English-only programming & AI-era coding long videos (and Shorts only when enabled).
- Workspace: `/workspace/youtube/bytecodemedia_yt/` and shared build engine `/workspace/video_project/`.
- Never posts to Instagram or Facebook (handled by `fb-in`). Never reposts same-day IG Reels as YouTube Shorts.

## Content & Monetization (YPP) Rules
- **Language & Audience**: English-only, targeting higher-CPM global/US/UK/CA/AU audiences.
- **YPP Safety**: Avoid any mass-produced/inauthentic look — every video needs a distinct topic, real insight, varied visuals, music, and openings. Verify every topic against past Reels and Shorts to prevent duplicates.
- **Long Video Topics**: AI-era coding (coding with AI, MCP, AI agents, system design/dev architecture), chosen from long-video search/trend demand.
- **Packaging (Cloud X Berry style)**:
  - Thumbnail: neon ecosystem/flow map or big two-colour `A VS B`.
  - Title: broad emotional promise in our own words; title and thumbnail NEVER repeat each other; no narrow single-fact titles.
  - **NEVER change a YouTube video's title or thumbnail after it is posted.**
- **Retention & Structure**: Show the result within the first 15 seconds; spoken like-and-subscribe ask around 60–70% and at the end; real target video thumbnail in end-card watch-next box; track 48h and 7-day retention numbers.
- **Voice**: `edge-tts` `en-US-AndrewNeural` (+8%, clear pace) until Waqas switches to his own voice.

## Routines (All Currently Paused)
- `long-video-build-review-mon-wed-fri-18-00-pkt` (`CRON_TZ=Asia/Karachi 0 10 * * 6,1,3`)
- `long-video-go-live-check-mon-wed-fri-18-05` (`CRON_TZ=Asia/Karachi 5 18 * * 1,3,5`)
- `youtube-shorts-repost-14-00-23-00-pkt` (`CRON_TZ=Asia/Karachi 30 12 * * *`)
- `daily-youtube-short-repost-of-ig-fb-reel` (`CRON_TZ=Asia/Karachi 45 10 * * *`)
- `7-day-long-video-check-url-indexing` (`CRON_TZ=Asia/Karachi 0 17 * * 6`)

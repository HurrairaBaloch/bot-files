# 04_projects

| Project | Use |
|---|---|
| `remotion-studio/` | **Main renderer.** React components -> MP4. One folder per video under `src/videos/`, shared building blocks above it. |
| `hyperframes-studio/` | HeyGen HyperFrames (HTML + GSAP -> MP4) plus its CLI tools (`beats`, `measure`, `lint`, `diff`). `smoke-test/` is a verified 10 s portrait project. |

`remotion-studio/src` layout:
```
brand.ts  lib.ts  ui.tsx  fonts.tsx  Root.tsx      shared: themes, timing helpers, UI, fonts, composition registry
shared/   VideoShell.tsx  KeywordScene.tsx           shared: per-video shell (audio/captions/theme) + starter layout
videos/   index.ts                                   registry (edited by new_video.py)
          hash-table/                                one folder per video: data.json (generated), timeline.ts,
                                                     Video.tsx, index.ts, scenes/ (topic-specific visuals)
```
Create a video: `python 05_scripts/new_video.py 05_scripts/<id>.script.json`. See `08_docs/WORKFLOW.md`.

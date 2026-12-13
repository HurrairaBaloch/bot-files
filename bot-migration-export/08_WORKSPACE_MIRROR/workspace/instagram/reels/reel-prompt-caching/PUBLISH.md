# Prompt Caching Reel — 3:00 PM PKT Sunday Sep 20, 2026

## Status: BUILT + QA PASSED — PUBLISH BLOCKED (no computerUse from this executor)

## Assets
- Video: `/workspace/instagram/reels/reel-prompt-caching/out/reel.mp4`
- Cover: `/workspace/instagram/reels/reel-prompt-caching/out/cover.png` (navy+cyan, Lucide brain SVG, title PROMPT CACHING)
- Named copies: `PROMPT-CACHING.mp4`, `PROMPT-CACHING-cover.png`
- Caption: `/workspace/instagram/reels/reel-prompt-caching/out/caption.txt` (also `.../caption.txt`)
- Demo for review: `/workspace/instagram/reels/reel-prompt-caching/out/reel-demo.mp4` (~11.8s)
- computerUse brief: `/workspace/instagram/reels/reel-prompt-caching/out/COMPUTERUSE_PUBLISH_PROMPT.md`
- Duration: **32.84s** | 1080x1920 | h264+aac | en-US-AndrewNeural
- Folder: `/workspace/instagram/reels/reel-prompt-caching/`

## Topic
LLM Prompt Caching — static shared prefix → cache hit; mutate/reorder prefix → silent cache miss. Qualitative savings only (no fake %).

## Live URLs
- Instagram: **PENDING** (executor has no Task/computerUse tool)
- Facebook: **PENDING**

## Cover confirm
Same file for both platforms when published: `/workspace/instagram/reels/reel-prompt-caching/out/cover.png`

## Caption (short)
Why is the same LLM call suddenly much cheaper? … Static prefix. Append-only remainder. That's the cache.
#llm #promptengineering #aiengineering #backend #softwareengineer

## QA notes
- Hook in first 2–3s (MUCH CHEAPER? / full input tokens) — no logo-first
- Sparse labels only; AndrewNeural; logo end card ~2s
- Left safe-zone overflow on PREFIX label fixed; re-rendered; concept/how/miss frames x0≥80
- Cover: real Lucide brain SVG cached at `/workspace/instagram/assets/icons/lucide-brain.svg`

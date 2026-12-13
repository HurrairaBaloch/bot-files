# Read-only metrics script plan (NOT a routine; do not schedule without user OK)
Script: pipeline/collect_metrics.py (to write later). Read-only: never posts, edits, plays or deletes.
- Inputs: PUBLISHED.json (links, slug, platform, length, style, series #).
- FB: Meta Business Suite Insights / Graph API read (video_insights: views, 3s views, avg watch time, completion, shares, comments) if a token is granted; else read CSV exports from Business Suite.
- IG: Insights read (plays, reach, avg watch, shares, saves, comments) via Graph API or exported CSV.
- YouTube: ask ByteCode YouTube for Studio numbers (views, stayed-to-watch %, avg % viewed, traffic source).
- Output: metrics/metrics.csv (one row per reel per day at 24h/48h/7d) + metrics/weekly.md comparing each reel to channel median, and the A/B length test.
- Never opens/plays the Reel (no view inflation).

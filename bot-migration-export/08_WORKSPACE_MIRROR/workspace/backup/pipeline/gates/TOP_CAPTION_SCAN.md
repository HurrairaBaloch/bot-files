# Render-measured caption gate
Run: node /workspace/instagram/pipeline/gates/top_caption_scan.cjs REEL_DIR
Uses public Remotion rendering and actual Chromium DOM ranges after Inter fonts load; measures full text including unrevealed spans at three samples per caption. All captions require 4–7 words, safe width, and zero bbox intersections. Only index 0 starting at time 0 (the frame-0 opening hook) may have one or two rendered lines. Every later caption must have exactly one line. No other exception applies.
Outputs out/caption_scan.json, caption_scan.txt and sample renders. checks.py invokes this gate for props.captionLayoutGate=true. Exit 0 only on PASS.

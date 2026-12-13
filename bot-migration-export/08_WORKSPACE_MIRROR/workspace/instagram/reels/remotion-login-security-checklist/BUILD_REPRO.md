Local production on the box (not a repository / CloudAgent build). TEST REEL, NOT POSTED (IG/FB paused).
1. TTS + alignment: GAP=0.15 MINITEM=2.0 HOOKGAP=0.0 /workspace/ai_venvs/kokoro/bin/python work/tts_align.py . [--tts]   (af_heart 0.85, voice from 0.00s, segment-first words timed by measured TTS onset)
2. Props: python3 work/make_props.py .   (headline words revealed at their spoken time; hook headline complete on frame 0)
3. Render: cd /workspace/instagram/pipeline/remotion/engine && npx remotion render src/ChecklistReel.tsx ChecklistReel <REEL>/out/reel_raw.mp4 --props=<REEL>/work/props.json --concurrency=4
4. Mix: bash /workspace/instagram/pipeline/remotion/mix_final.sh <REEL> /workspace/instagram/pipeline/assets/music/lofi_chill_86bpm.wav  (bed 0.10, then -14 LUFS)
5. Scans + gates: node work/stills_scan.cjs . work/scan segs --scan; node work/stills_scan.cjs . work/scan_hero 60 --scan; /workspace/ai_venvs/kokoro/bin/python work/recipeA_gates.py .
No APPROVE.json has been written by the builder.

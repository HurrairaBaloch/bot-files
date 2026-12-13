Local production on the box (not a repository / CloudAgent build). TEST REEL, NOT POSTED (IG/FB paused).
1. TTS + alignment: GAP=0.18 MINITEM=2.0 /workspace/ai_venvs/kokoro/bin/python work/tts_align.py . [--tts]   (af_heart, speed 0.85, voice from 0.00s)
2. Props: python3 work/make_props.py .   (headline words revealed at their spoken time; hook headline complete on frame 0)
3. Render: cd /workspace/instagram/pipeline/remotion/engine && npx remotion render src/ChecklistReel.tsx ChecklistReel <REEL>/out/reel_raw.mp4 --props=<REEL>/work/props.json --concurrency=4
4. Mix: bash /workspace/instagram/pipeline/remotion/mix_final.sh <REEL> /workspace/instagram/pipeline/assets/music/lofi_chill_86bpm.wav  (bed 0.10, then -14 LUFS)
5. Gates: python3 work/recipeA_gates.py .
No APPROVE.json has been written by the builder.

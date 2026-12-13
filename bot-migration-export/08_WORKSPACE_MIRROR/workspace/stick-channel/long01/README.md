# MindStick long-form pipeline (16:9, 1920x1080, 30fps) — visual-source agnostic
Run from /workspace/stick-channel/long01 (node_modules symlinked to short06's).
1. Drop visuals (jpg/png/webp stills, mp4/mov clips) in assets/ (optional assets/manifest.json = ordered list of {file, motion, dim, grade, titles}).
2. TTS (ElevenLabs if $ELEVENLABS_API_KEY, else Edge-TTS AndrewNeural; auto-fallback on failure):
   `python3 scripts/tts.py --script script.txt [--engine elevenlabs|edge] [--voice ID] [--list-voices]`
   -> audio/narration.wav, audio/timings.json (word timings), captions.json. Mark gold words in the script with *asterisks*.
3. Cut: `python3 scripts/plan_timeline.py --scene-len 9 [--titles titles.json]` -> timeline.json (plain data; hand-edit freely:
   per scene asset/kind/motion[push-in|push-out|pan-*|drift|static]/motionAmount/transition[crossfade|cut|dip]/dim/grade/titles[]; titles styles kinetic|center|lowerthird|chapter|quote, emphasis words gold).
4. Music + duck + master (-14 LUFS, TP<=-2): `python3 scripts/mix.py` -> audio/master.wav, sets timeline duration from the voiceover.
5. Render: `npx remotion render src/index.ts Long out/raw.mp4 --codec=h264 --pixel-format=yuv420p --crf=18 --concurrency=7`
6. Finalize+QC: `scripts/finalize.sh final/long01.mp4` (mux AAC 256k, ffprobe, ebur128, freezedetect, sha256).
Smoke test: `test/smoke.sh` (placeholder script + visuals; output test/smoke_long_test.mp4).
Captions: fixed overlay, bottom 170px margin (YouTube controls zone >=140px), gold key words.

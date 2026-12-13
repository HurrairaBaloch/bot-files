# QC pack (REVISION 3): Concurrency vs Parallelism, ByteCode Media long video. Rebuilt 2026-12-07 02:55 PKT. NOT uploaded.
- Path: /workspace/youtube/bytecodemedia_yt/longform/concurrency-vs-parallelism/final.mp4
- sha256: 7be5392b058f05f7cb073494abe22bef5dcfbe2772e8e35d613f88290edeb450
- ffprobe: 5:19.6 (319.6 s, 9586 frames), 1920x1080, 30 fps, H.264 yuv420p (BT.709 tv) + AAC 48 kHz stereo 192k, 22.3 MB
- Loudness: -14.0 LUFS integrated, true peak -2.1 dBTP (target <= -1.5), LRA ~2.6 LU
- Voice, script, title, thumbnail: unchanged (AndrewNeural +5%, same audio track).
- Title: Concurrency vs Parallelism: Finally Explained Simply
- Thumbnail: thumbnail.png (1280x720)
- Tags: tags.txt. Pinned comment: pinned_comment.txt. Chapters: chapters.txt (in description).

## Fixes vs revision 2
1. Every scene's first visual now pops ~4 frames after its headline. Frame 0 shows the users + 1-core visual. Visuals stay on screen after they appear.
2. Sparse stretches (promise, serial, map, switch, race, which, interview) got bigger, brighter tiles/cards and faster reveal.
3. Empty progress bars: bar track is hidden until it starts and it starts with a visible fill.
4. True peak -2.1 dBTP at -14.0 LUFS (loudnorm TP target -2.4).

## blackdetect (whole file)
- d=1, pix_th=0.10: no stretches flagged.
- d=1, pix_th=0.15: no stretches flagged. (Old gaps 31-34.7, 64.8-66.8, 103-105.6, 114.7-118.4, 246.7-251.4, 259.5-265.5, 272.7-279 are now all filled; frames checked by eye.)
- d=0.3, pix_th=0.15 (scene-change flashes only, all <= 0.53 s): 23.0-23.4, 103.1-103.6, 126.3-126.8, 149.6-150.0, 182.7-183.1, 272.7-273.0.
- The end card is not flagged (it has the SUBSCRIBE button + text).
(raw output: blackdetect_d1.txt, blackdetect_d03.txt, ebur128.txt)

## Self-review
contact_sheet.png (every 8 s) + frames at the old gap times viewed: text readable, nothing overlapping or cut off. Animations are timed to the voice word timestamps. Sparse scenes now reveal slightly ahead of their spoken words (by up to a few seconds) and then hold.
Known: some small elements (legend, labels) are still small, as in the reference style.

## Description
Concurrency vs parallelism, explained simply. What is the difference? Concurrency means dealing with many tasks at once, by switching between them. Parallelism means doing many tasks at the exact same time, on many CPU cores. In about 5 minutes, you will see both with a simple kitchen example (one cook vs two cooks), a web server, and a photo resize job.

You will learn:
- What a task and a CPU core are
- What concurrency is, and how a context switch works
- What parallelism is, and why it is "up to" 4x faster on 4 cores
- Why concurrency is best for waiting (I/O, async/await) and parallelism for heavy CPU-bound work
- Where threads fit, and how race conditions and locks work
- A short answer for coding interviews

Chapters:
0:00 Concurrency vs parallelism: the short answer
0:40 What is a task and a CPU core?
0:59 One cook, three dishes: what is concurrency?
1:29 What is parallelism?
1:54 Context switch: how one core juggles tasks
2:14 Concurrency for waiting (I/O, async/await)
2:49 Parallelism for CPU-bound work
3:29 Can you have both? Where threads fit
3:56 Race conditions and locks
4:19 Which one do you need?
4:32 Interview answer + recap

Watch next:
How Git works: https://youtu.be/bJT1dtonuAY
What happens when you type a URL: https://youtu.be/EQ4_VQ7Ktyc

Subscribe for simple programming explanations: https://www.youtube.com/@bytecodemedia?sub_confirmation=1

#coding #programming #developer #softwareengineer #tech

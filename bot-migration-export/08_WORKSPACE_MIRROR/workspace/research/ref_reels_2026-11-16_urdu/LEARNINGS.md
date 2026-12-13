# Hindi/Urdu tech Reels study (refs 26–29), 2026-11-16

Waqas sent 4 Reels as the voice + presentation target for an Urdu-voice test on @bytecodemedia.
Downloaded with yt-dlp (single reels, no login/cookies) to `ai-yotube/01_references/instagram/26_*–29_*`.
Per-ref files here: `*_sheet.png` (20 frames across the whole reel), `*_first6s.png` (hook at 2 fps), `*.transcript.txt`
(faster-whisper small, language=hi, so Devanagari; spelling is rough, content is right). `COMPARE.png` = refs vs our sample.

| # | Creator | Topic | Length | Look | Voice | Pace |
|---|---|---|---|---|---|---|
| 26 | @engineeringwithmohit | YouTube streaming (transcoding, chunking, manifest, CDN, ABR) as an interview question | 102 s, 30 fps | Dark, red/teal glow, white UI cards, "STEP N · NAME" mono kicker, chapter-number slam ("03 MANIFEST") | Male, energetic, high-ish (median F0 ≈170 Hz); may be a cloned/AI voice (not verified) | ≈3.4 words/s |
| 27 | @namitkumardev | Vectorless RAG (PageIndex), interview angle | 106 s, 60 fps | Light warm paper/peach, black sans + terracotta accent, big "22 LAKH" number card | Male, calm, explainer (F0 ≈145 Hz) | ≈2.3 w/s |
| 28 | @ai_by_ego | Claude builds a brand kit from 6 reference reels | 48 s | Lavender light grid, "6 REELS = *meri style*" sans + serif-italic, mac windows, phone mockups, branded `<EGO/>` end card | Male (F0 ≈127 Hz), mostly music-led, short lines | short phrases |
| 29 | @interviewtrap.in | "Load balancer kharab hai?" → sticky sessions (EP 14) | 85 s | Dark terminal UI, lime "EP 14" tag + QUESTION/STORY/TRAP/ANSWER stage tracker, typewriter interviewer box, live server CPU cards, bank-counter analogy | Male (F0 ≈145 Hz), story-teller | ≈2.7 w/s |

## Language mix (all four are the same)
- Conversational **Hindustani/Hinglish**: grammar and glue words are Hindi-Urdu ("toh", "phir", "sirf", "matlab", "chalo, main batata hoon",
  "interview mein bolo"), vocabulary is everyday, not shuddh Hindi or formal Urdu. Spoken, it is equally Urdu.
- **Every tech term stays English**: server, load balancer, session, Redis, stateless, sticky, least connections, transcoding, chunk,
  manifest, CDN, bitrate, buffer, RAG, embeddings, vector DB, LLM, prompt, caption, brand kit. Numbers are said in Hindi/Urdu
  ("ninyanve percent", "ek sau chawalis p") but shown as digits.
- Tone: "tum"/"aap" direct address, interviewer framing ("Interviewer ne poocha…"), a reveal ("asli wajah…", "ab asli jaadu"),
  then "interview mein yeh bolo".

## Captions (decides our choice)
- All 4 use **Roman (Latin) script** captions, word-synced, 1–5 words, key words in the accent colour, at the lower-middle.
  Examples: "Ek pe **ninyanve** percent CPU,", "**22 lakh** ki job dila sakta hai.", "6 reels *dikhaye.*", "**Jawab** comment mein likho".
- **No Devanagari and no Nastaliq** anywhere on screen. On-screen labels/kickers are English ("STEP 1 · TRANSCODING", "INTERVIEW QUESTION",
  "LOAD BALANCER", "BRAND KIT").
- Post captions are Roman Hinglish + English hashtags (26, 28, 29), or a single English line (27).
→ We use **Roman Urdu captions + English labels**. It reads for both Pakistani and Indian viewers (Nastaliq excludes India, Devanagari
  excludes Pakistan), the fonts we already ship render it, and it matches all four refs.

## Hooks
- 26: "Interviewer ne poocha: YouTube pe video kabhi 144p, kabhi 4K… par rukti nahi. Yeh system kaise design karoge?" (question + visual that changes 144p→4K)
- 27: "Ye ek concept tumhe **22 lakh** ki job dila sakta hai" (money number card) → name slam "Vectorless RAG".
- 28: "Maine Claude ko 6 reels dikhaye. Ab wo meri style mein edit karta hai." (result first)
- 29: typewriter interviewer box "Do servers. Ek pe 99% CPU, doosre pe 2%. Load balancer kharab hai?" with the two CPU cards live (conflict in frame 1).

## CTAs
- 26: "Jawab comment mein likho, best answer pin karunga. Save kar lo, interview mein kaam aayega. Follow…" + next-question cliffhanger ("Live match mein kaise?").
- 27: asks a question for the comments (next topic teaser "water bucket algorithm").
- 28: "Comment STYLE karo, main prompt DM mein bhej dunga" (keyword lead magnet) + branded end card.
- 29: "Agle episode mein: database slow hai…" series cliffhanger + FOLLOWING ✓ end card.

## How close they are to our base
Our current Reel template already matches the core: dark base + one accent, mono kickers, sans + serif-italic headline, glass cards,
word-synced pill captions with accent key words, ~3 w/s, numbered progress, recap + question CTA. The refs confirm Waqas's point:
**only the language changes**, the format is already right.

## Optional extras worth adding later (not in the sample beyond the stamp)
1. **Interview-trap series frame** (29): "EP N" tag + QUESTION → STORY → TRAP → ANSWER stage tracker; typewriter interviewer box. Builds a binge series.
2. **Everyday analogy beat** (29's bank counters, 26's tunnel): one desi real-life analogy per Reel; works very well in Urdu.
3. **Money/number hook card** (27's "22 LAKH"): a big number card in frame 0 (salary, users, outage minutes).
4. **"Interview mein bolo" checklist** (26/29) ≈ our InterviewSayThis; pair with "best answer pin karunga" CTA.
5. **Comment-keyword lead magnet** (28): "Comment KEY, main DM karunga" (needs a DM workflow first).
6. **Series cliffhanger** at the end ("Agle episode mein…") before the end card.
7. Light themes (27 warm paper, 28 lavender grid) as an occasional palette, already possible via the paper theme.

## TTS for Urdu/Hindi (edge-tts, tested on the box)
- Voices: ur-PK-AsadNeural / UzmaNeural, ur-IN-SalmanNeural / GulNeural, hi-IN-MadhurNeural / SwaraNeural. Multilingual Andrew rejects Devanagari input (no audio).
- Feed the voice its own script: Nastaliq for ur-*, Devanagari for hi-*, with English tech words left in Latin (both voices say them in a desi-English accent, like the refs).
  Exceptions for ur-PK-Asad: it **skipped "iCloud" and "end-to-end"** in Latin and garbled "safe"/"metadata", so those are written in Urdu script
  (آئی‌کلاؤڈ, اینڈ‌ٹو‌اینڈ, سیف, میٹا‌ڈیٹا, joined with ZWNJ). Always check boundaries vs tokens after synthesis.
- edge-tts inserts ~0.9–1.3 s pauses at every sentence end; the new pipeline trims them to 0.32 s (Reels pacing).
- Same text: Asad +8% ≈3.2 w/s (58 s), Madhur +14% ≈2.7 w/s (68 s). Asad's raw level is ~2 dB below our English VO, Madhur ~4 dB above; both are now gain-matched to −20.4 LUFS before mixing.
- New script: `ai-yotube/05_scripts/make_voiceover_multilang.py` (Roman caption text + native-script narration with equal word counts; timings from edge-tts WordBoundary, not Whisper).

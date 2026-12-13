# REVIEW_PACK: ChatGPT Finally Makes Sense (long-form, ByteCode Media)

Producer: ByteCode YouTube. Reviewer: tech expert. Status: **ON HOLD until APPROVE for this sha256. Not uploaded.** Planned publish: 2026-10-26 13:00 PKT.

## Hash
- video.mp4 sha256: `a34951a8b13d5d9f9a2b9717893e31c2a8c6ed6b8da287ce0e264194c0e1c814`
- Path: /workspace/youtube/bytecodemedia_yt/longform/how-chatgpt-works-tokens/video.mp4 (35 MB)
- Thumbnails (thumbs.sha256):
```
d638ccf685c2020930e85accb950a84a6b44f3fbc72578ede602d2e8c91abea7  thumb_A_chatgpt.png
1928b2de32dc05db62f687d940976749ef058dc5f30783b2da80b9c886445c58  thumb_B_explained.png
```
- Demo code hashes: evidence/demo_code.sha256

## ffprobe (evidence/ffprobe.txt)
1920x1080, 30 fps, H.264 + AAC 48 kHz mono, 192 kb/s. Duration **717.6 s (11:57.6)**. 35 scenes, 1,898 words, so about 159 wpm overall.

## Audio (evidence/ebur128.txt)
- Integrated loudness **-14.1 LUFS**, true peak **-1.7 dBTP**, LRA 3.8 LU.
- Voice: Kokoro-82M af_heart (kokoro-onnx v1.0, speed 0.94).
- Music: an ambient pad I synthesized myself in numpy (Dm9, Bbmaj7, Fmaj7, C6sus, 8 s per chord, low-passed, ducked under the voice). It sits about 25 dB below the voice. Soft synthesized pops mark the 7 hook tiles, the map nodes and each chapter start. No third-party audio. This is different from the JWT music bed; MCP had no music.
- Mastering: limiter, then two-pass linear loudnorm (build_audio.py).

## Black / freeze / silence (evidence/black_freeze_silence.txt)
- blackdetect (0.5 s, pix_th 0.05): **0**
- freezedetect (n 0.001, 8 s): **0**. The end card has a gently pulsing glow and a typing bubble.
- silencedetect (-45 dB, 2.5 s): **0**

## Checklist
| Item | Status | Notes |
|---|---|---|
| Frame 0-1 s names the topic | PASS | Fully drawn at frame 0: "HOW CHATGPT WORKS" (WORKS in magenta), "WHAT HAPPENS AFTER YOU PRESS ENTER", the prompt box with an ENTER key. No greeting, logo or intro. |
| Hook adds a tile about every second | PASS | The 7 real o200k token chips (Write 10930 ... mom 3317) pop in from 0.55 s, about 1 per second, until "seven". Then "7 TOKENS" and "NEXT WORD ?" appear. |
| Result or problem by 15 s | PASS | The whole-machine map (one picture) starts at 12.6 s; PROMPT, TOKENS and IDs are on screen at 15 s. |
| One growing neon diagram | PASS | A left spine of 7 nodes (PROMPT, TOKENS, IDs, EMBEDDINGS, ATTENTION xN, PROBABILITIES, NEXT WORD, plus a loop arrow) grows by chapter. From chapter 07, satellites are added: CONTEXT, TEMPERATURE, PRE-TRAIN, RLHF, GUESSES!. |
| Numbered section titles at top left | PASS | Badge 00-12 plus a title with the keyword underlined in lime. |
| Connect-the-dots recap | PASS | Chapter 12 (11:00): a full-screen map that lights each node as the narration names it. |
| Differs from JWT and MCP videos | PASS | Different palette (near-black violet with a dot grid; magenta, lime, cyan, violet, orange), layout (spine plus detail panel), hook (title card plus token tiles), music (own synth pad) and thumbnail (neon words plus bubble). |
| One running example | PASS | "Write a birthday message for my mom" is followed through every chapter. |
| Real tiktoken | PASS | tiktoken 0.14.0, cl100k_base and o200k_base. Each scene is tagged "REAL OUTPUT". See evidence/terminal_run.txt (2026-10-25 13:09 PKT). |
| Toys labelled | PASS | Embeddings, attention weights, next-word bigram and loop are tagged orange "TOY ...". The reply text and probability bars are tagged "ILLUSTRATION ...". The streamed reply is tagged "ILLUSTRATION, NOT REAL CHATGPT OUTPUT". No live LLM, no API key. |
| Typos / overlap / cut-off | PASS | I checked frames at 0.8 of every scene, every section start and the end at full resolution. Fixed: context-window chips spilling over the spine and past the frame; legend cut off; "answer database" box overlapping THE MODEL; toy bar label "birthday" under its bar; CHAT MODEL box touching the right edge; loop text chips empty (a cue-matching bug that also affected token-chip timing; fixed with an in-order cue search); empty first hook tile at 1 s; a 0.5 s near-black at the map start. |
| Captions | PASS | captions.srt (222 cues, word-aligned with faster-whisper, acronyms merged: GPT-4o, GPT-4, GPT-3, RLHF, MCP, AI, IDs). Captions are also burned in on screen (karaoke). |
| Description | PASS | Starts with the exact opening; then the one-prompt line, walk-through, 14 story chapters from 0:00 (all at least 10 s apart), WHO THIS IS FOR, sources, watch-next MCP link, subscribe link, Follow line, 5 hashtags. Contains no < or > (grep count 0). 3,146 chars. |
| Tags | PASS | 14 tags, 261 chars. |
| End screen | PASS | The end card runs from 11:33 to 11:57.6 (24.3 s) with WATCH NEXT and SUBSCRIBE boxes. Suggested elements are below. |

## Frames (taken from THIS mp4) -> contact_sheet.png
| Time | File | What is on screen |
|---|---|---|
| 0 s | frames/f_000.00.png | Title card fully drawn |
| 1 s | frames/f_001.00.png | First tile "Write 10930"; captions start |
| 14.56 / 15 s | frames/f_014.56.png, f_015.00.png | 00 The whole machine (map building) |
| 0:36.7 | frames/f_036.70.png | 01 You press Enter |
| 1:12.8 | frames/f_072.75.png | 02 Your words become tokens (REAL OUTPUT) |
| 2:55.7 | frames/f_175.65.png | 03 Tokens become numbers (IDs) |
| 4:06 | frames/f_245.95.png | 04 Every word looks at the others |
| 5:27 | frames/f_327.22.png | 05 One list of probabilities |
| 6:08 | frames/f_367.97.png | 06 Pick one word, then loop |
| 6:47 | frames/f_407.21.png | 07 Why it forgets |
| 7:42.8 | frames/f_462.77.png | 08 Same prompt, different answer |
| 8:38.5 | frames/f_518.51.png | 09 Where the guesses come from |
| 9:21.7 | frames/f_561.66.png | 10 Teaching it manners |
| 10:03.4 | frames/f_603.44.png | 11 Why it makes things up |
| 11:02.4 | frames/f_662.37.png | 12 Connect the dots |
| 11:57.3 | frames/f_717.30.png | End card |

## 5 hooks (scored /10 on curiosity, clarity, speed to the point, and fit with the visuals)
1. **USED (9.0):** "You type, write a birthday message for my mom, and press Enter. ChatGPT never reads those words. It reads seven numbered pieces. Then it plays one guessing game, over and over." Concrete, matches the on-screen tiles one to one, and says the payoff in 12 s.
2. (8.0) "ChatGPT has never read a single word you typed. Here is what it reads instead." Strong curiosity, but less concrete and no running example.
3. (7.5) "Every answer ChatGPT gives you is built one guess at a time. Watch it happen to one prompt." Clear but softer.
4. (7.0) "Why does ChatGPT forget, change its answer, and make things up? It is all the same trick." Good pain points, but the topic lands later.
5. (6.0) "In the next twelve minutes, the whole machine behind ChatGPT, in one picture." Clear, but reads like an intro.

## Transcript
- transcript.txt (plain), transcript_timestamped.txt (per scene), captions.srt.
- Narration source: script.json (make_script.py). TTS spellings, e.g. "G P T four oh", are merged back for captions.
- TTS QA: evidence/tts_whisper_check.txt and tts_whisper_recheck.txt. Whisper small.en on CPU cut off several scenes and inserted doubled words ("after, after", "a a", "Try it. Try it yourself"). These are recogniser artefacts. Kokoro is non-autoregressive and speaks the given phonemes, and every scene's audio duration matches its full script length. Still, **please listen to the end CTA (11:33) and 5:25 / 7:40 once** to confirm.

## Fact sources
- Tokens: tiktoken 0.14.0, run on the box (evidence/terminal_run.txt, demo/*.py). Mapping: gpt-4 and gpt-3.5-turbo use cl100k_base (100,277 tokens); gpt-4o uses o200k_base (200,019 tokens) (evidence/model_mapping.txt).
  - Prompt = 7 tokens in both encodings. o200k IDs: Write 10930, " a" 261, " birthday" 17715, " message" 3176, " for" 395, " my" 922, " mom" 3317.
  - "birthday" with no space = 117646; " Birthday" = 41769.
  - unbelievable = un/bel/ievable; strawberry = st/raw/berry.
  - Urdu "آپ کیسے ہیں؟" = 16 tokens (cl100k) vs 4 (o200k).
- Transformer and attention: Vaswani et al. 2017, "Attention Is All You Need".
- GPT-3: Brown et al. 2020, Table 2.1: 175B parameters, d_model 12,288, 96 layers, 2,048-token context.
- GPT-4o context window 128,000: OpenAI model docs. Note: GPT-4o is now marked deprecated in the docs; the video uses it only as a well-documented example ("GPT-4o, for example, had...").
- Pre-training, SFT, reward model, RL: Ouyang et al. 2022 (InstructGPT). OpenAI, "Introducing ChatGPT" (2022): RLHF, "same methods as InstructGPT".
- Hallucination: OpenAI, "Why language models hallucinate" (Sept 2025) and arXiv 2509.04664. Accuracy-only grading rewards guessing; birthday example, a guess like "September 10" has a 1-in-365 chance.
- No claims about current ChatGPT model sizes. The narration says OpenAI has not published them.

## Metadata (easy to swap: one file each)
- Title (upload_title.txt): ChatGPT Finally Makes Sense: What Happens After You Press Enter
- Alt titles (upload_title_alternatives.txt):
  - Nobody Showed Me How ChatGPT Works Like This (One Word at a Time)
  - How ChatGPT Actually Writes Answers: The Whole Machine in One Picture
- Description: upload_description.txt (full text below)
- Tags: upload_tags.txt
- Pinned comment: pinned_comment.txt
- End screen: end_screen.txt. WATCH NEXT = EpeMZ5GYpXI (MCP Server Tutorial), SUBSCRIBE element, from about 11:37.
- Thumbnails: thumbs/thumb_A_chatgpt.png (recommended: NEXT WORD + bubble + "CHATGPT") and thumbs/thumb_B_explained.png ("EXPLAINED"). Both 1280x720, dark, no logos. 168 px mobile previews are in thumbs/mobile_*.png; still readable.
- Upload settings for the parent: altered content = No, made for kids = No.

### upload_description.txt
```
How does ChatGPT actually work? In this video, ByteCode Media explains it in plain English, from the moment you press Enter to the last word on your screen.

You type one question, and a second later a full answer streams in, word by word. It feels like it understands you. It doesn't: it plays one guessing game, thousands of times in a row, and once you see that game, everything about AI coding tools starts to make sense.

So instead of definitions, we follow one prompt all the way through: "Write a birthday message for my mom." One neon diagram grows with every chapter until the whole machine fits in one picture.

We start with what happens when you press Enter, and why the reply does not exist yet. Then we cut the prompt into tokens with the real open-source tiktoken library (7 tokens, real IDs), see why spaces, capitals, rare words and other languages change the count, and turn those tokens into numbers and embeddings. Next comes attention and the transformer: how every word looks at the others, layer after layer. Then the surprise: the model only outputs one list of probabilities, picks one word, and loops, which is why answers stream. We finish with the context window (why it forgets), temperature (why the same prompt gives a different answer), training (pre-training, fine-tuning and human feedback), and why it confidently makes things up.

Everything on screen is either a real run on my machine (tiktoken 0.14.0) or clearly labelled as a toy or an illustration. No live AI is called and no ChatGPT output is faked.

CHAPTERS
0:00 Seven numbered pieces
0:12 The whole machine in one picture
0:34 You press Enter, and nothing is waiting
1:10 Your words get chopped into tokens
2:53 Tokens turn into numbers with meaning
4:03 Every word looks at the others
5:25 The surprise: one list of probabilities
6:05 Pick one word, then loop again
6:45 Why it forgets your mom's name
7:40 Same prompt, different birthday message
8:36 Where the guesses come from
9:19 Teaching a text continuer some manners
10:01 Why it confidently makes things up
11:00 Connecting the dots

WHO THIS IS FOR
Developers, students and curious non-coders who use ChatGPT, Claude, Copilot or Cursor every day but have never seen what happens inside. No maths or machine learning background needed. If you have ever wondered why it forgets, why it gives a different answer each time, or why it sounds sure and is still wrong, this one is for you.

Sources: Vaswani et al. 2017, Attention Is All You Need; Brown et al. 2020, Language Models are Few-Shot Learners (GPT-3); Ouyang et al. 2022, Training language models to follow instructions with human feedback (InstructGPT); OpenAI, Introducing ChatGPT; OpenAI model docs (GPT-4o, 128,000-token context window); OpenAI 2025, Why language models hallucinate.

Watch next, build your own MCP server: https://youtu.be/EpeMZ5GYpXI

Subscribe for more: https://www.youtube.com/@bytecodemedia?sub_confirmation=1

Follow ByteCode Media: Instagram https://www.instagram.com/bytecodemedia/ | Facebook https://www.facebook.com/profile.php?id=61594163806336

#coding #programming #developer #softwareengineer #tech
```
### upload_tags.txt
```
how chatgpt works, chatgpt explained, how llms work, large language models, tokens explained, tiktoken, transformer explained, attention mechanism, next token prediction, context window, temperature llm, rlhf explained, ai hallucination, chatgpt for developers
```
### pinned_comment.txt
```
Try it: paste one sentence in your own language into a token counter and reply with the language and the number of tokens. My Urdu test, "آپ کیسے ہیں؟", was 16 tokens on the GPT-4 tokenizer and 4 on the GPT-4o one. Which part surprised you most: tokens, the loop, or why it makes things up?
```

## Reproduce
make_script.py, then voice.py (Kokoro and whisper alignment), render.py (frames to render/video_noaudio.mp4), build_audio.py (audio/final.wav), then ffmpeg mux to video.mp4. Thumbnails: thumb.py. Captions: make_srt.py.

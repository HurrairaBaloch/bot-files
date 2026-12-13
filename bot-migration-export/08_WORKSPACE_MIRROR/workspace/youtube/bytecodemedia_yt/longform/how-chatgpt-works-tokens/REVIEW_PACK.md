# REVIEW_PACK: ChatGPT Finally Makes Sense (long-form, ByteCode Media)

Producer: ByteCode YouTube. Reviewer: tech expert. Status: **v3 (sha 5ecf58e2…) APPROVED by tech expert (score 88); a frozen copy is in _approved_v3/video.mp4. v4 below is a pronunciation-only follow-up and is ON HOLD until APPROVE for its sha256. Not uploaded.** Planned publish: 2026-10-26 13:00 PKT.

## Hash (v4)
- video.mp4 sha256: `7ab1bbd734d3c2317a4ba73fa16854c009d859c3a03b060917c406e03d6f2945`
- Approved v3 `5ecf58e219cc7d041588df62822d1668637b3d9657ee2b7b4616c31775e93575` is frozen read-only at _approved_v3/video.mp4 (sha re-checked) and queued at /cursor/stores/store-c142bea7-8ac6-4906-a03f-baea4a84b247/queued/chatgpt_long_v3_approved.mp4. Older: v2 d0522c28… (_v2/), v1 a34951a8… (_v1/). Not for upload.
- Path: /workspace/youtube/bytecodemedia_yt/longform/how-chatgpt-works-tokens/video.mp4 (37.7 MB)
- **Upload thumbnail: upload_thumbnail.png = thumbs/thumb_C2_map_phone.png** (tech expert's pick). 1280x720 RGB PNG, 357,479 bytes (well under 2 MB), sha256 cf7ecfda07760b81090ac39c9bfd7c4bbe4f3966703e3f8357a6c1913b56f3a4.
- Thumbnails (thumbs.sha256):
```
931cad6865597544ce5a5422d965118a15c60ea20a5b32c647beb656eff1e707  compare_A_vs_C.png
b1f667fbe3ba178e6222656d54dab133d6ffef5764c3e3f29a210e7d537038f4  compare_C_vs_C2.png
2dfb9386bf4ad260974519d5dadb9ec36bbca6ed2cb506b6cb8f7b16e16898bf  mobile_A_chatgpt_168.png
c8c5870b9653c618acafe24c9ab791eb49fa6501d877ea1f5897ac534b9580c1  mobile_B_explained_168.png
e2a55eeee5165c0fa4a0e1004ef4d6072c53f3003404d8c46a3d2f0a9ef66674  mobile_C2_map_phone_168.png
66c81451a8d57e26a57fd5507be0c8fd7c74d1fb0ccd21174749eb89f4d6f7e7  mobile_C_map_168.png
de5d723b947399aa2dfc0ff0622a631e89d1787ae9fa0fc4ae1027ab9f073375  mobile_D_press_enter_168.png
849bf0cfc120a0cc0b6831e3c956da497e9d772e0a4cbe328f9bda5891a067df  thumb_A_chatgpt.png
926f34ee84a630623db6531474fd0db7db3ecd1015f6f9be6752042cadc80c96  thumb_B_explained.png
cf7ecfda07760b81090ac39c9bfd7c4bbe4f3966703e3f8357a6c1913b56f3a4  thumb_C2_map_phone.png
28e0a9102fe027aeeee8e0a05ea8631bd29091fae331434499ceb3c663065eb1  thumb_C_map.png
b711831290d873f75bfe09379dd05b5fa57c7166a53b21237dedd4edd21c19f4  thumb_D_press_enter.png
```
- Demo code hashes: evidence/demo_code.sha256

## Fixes in v4
| # | Item | What changed | Evidence |
|---|---|---|---|
| 1 | "A I" said as "uh-eye" (scenes 1 and 34) | I tested 5 spellings on short clips (evidence/v4_ai_pronunciation_test.txt). "A I" gives phonemes ɐ aɪ, which whisper hears as "eye" and "iTools". "ay eye" gives aɪ aɪ, heard as "I. I" and "II" (wrong). "A.I." gives eɪ.aɪ, which is right, but whisper heard "AI, tools", a small pause. **Plain "AI" gives ˌeɪˈaɪ (ay-eye), which whisper heard as "AI" in both test clips, with no pause.** So the narration now says "No live AI is called here" and "Then watch how AI tools...". | evidence/v4_ai_pronunciation_test.txt |
| 2 | Re-synthesis | Only audio/scene_01.wav (21.04 s to 21.07 s) and scene_34.wav (15.21 s to 15.38 s) were re-made. The other 33 scene WAVs are byte-identical to v3 (cmp against _v3_audio/). The mix and master were rebuilt from them. | _v3_audio/ |
| 3 | Sync | Every scene after scene 1 moves +0.03 s, and the end gets +0.17 s more. The timeline is regenerated, so all visuals stay on their spoken cues. The video is 719.62 s (+0.2 s). | timeline.json |
| 4 | Captions | Regenerated: still 222 cues, and they now read "No live AI is called" and "Then watch how AI tools". | captions.srt, transcript*.txt |
| 5 | Chapters / end screen | **No change.** All chapter timestamps stay on the same second (0:12 ... 11:02). The end card starts at 11:35.1, and the 20 s end-screen window is still about 11:39. | upload_description.txt, end_screen.txt |
| 6 | Whisper on the final mp4 | Scene 1: "...No live AI is called here." ("AI" at 0:27.9). Scene 34: "...Then watch how AI tools connect to your own data..." ("AI" at 11:43.6). | evidence/v4_whisper_ai_scenes.txt, evidence/v4_frames/ |
| 7 | Upload thumbnail | C2 is set as upload_thumbnail.png (see Hash). | upload_thumbnail.png |

v4 checks: -14.1 LUFS, true peak -1.3 dBTP (v3 was -1.7; still under -1 dBTP), LRA 3.8 LU; black, freeze and silence all 0.

## Fixes in v3
| # | Item | What changed | Evidence |
|---|---|---|---|
| 1 | Ch12 recap panel mostly empty at 11:04 | A dim skeleton of the whole map (all 7 nodes and their connectors) now builds from 0.3 s to 1.1 s after the chapter starts. Each node then lights up fully on its spoken cue, as before. Only video frames 19865-20626 (11:02.2-11:27.5) differ from v2; every other frame is identical (framemd5). | evidence/v3_frames/ (+0.5 s, +1.2 s, +2 s, +3.8 s, +12.8 s), contact_v3_recap.png |
| 2 | Audio | **Byte-identical to v2.** The audio stream was copied from the v2 mp4 (`-c copy`). AAC packet md5 is the same in v2 and v3 (9cae7131b49fb4dc79ba3cccd9aad956), and audio/final.wav is unchanged (sha 50de1827...). | evidence/ebur128.txt |
| 3 | Thumbnail C | The v2 "PRESS ENTER / THEN WHAT?" design is renamed to **thumb_D_press_enter.png** (spare, unchanged). The new **thumb_C_map.png** is the ecosystem map: a "HOW CHATGPT WORKS" banner with CHATGPT in neon green. Below it, 6 glowing icon nodes run left to right (YOU, TOKENS, EMBEDDINGS, ATTENTION xN, PROBABILITIES with small bars, NEXT WORD), joined by arrows. The real tiktoken tiles from the video (Write 10930 ... mom 3317) are tied to TOKENS, and a LOOP arrow runs back to YOU. No logos. | thumbs/thumb_C_map.png, thumbs/compare_A_vs_C.png |
| 4 | C at phone size | At 168 px, the banner and the 6-box flow read clearly, but the node labels are only about 5 px tall: legible as shapes, not comfortably readable. Six labels in one 1280 px row cannot be bigger. So I also made an optional **thumb_C2_map_phone.png**: the same pipeline as a 2-row snake (the same layout as the video's recap map), with labels about twice as big that do read at 168 px. | thumbs/compare_C_vs_C2.png |

Unchanged in v3: audio, duration, narration, captions, description, chapters, end screen and the "A I" pronunciation (left alone as asked).

## Fixes in v2
| # | Item | Real? | What changed | Evidence |
|---|---|---|---|---|
| 1 | Doubled words at 5:23 / 7:45 / 11:32 | **Not real** | Nothing. Original audio kept. The doubles came from the faster-whisper small.en check (it repeats words at chunk edges). Phonemes and audio are clean; whisper on video.mp4 itself hears "hold a rich idea", "Because picking", "Try it yourself" once each. | evidence/tts_whisper_recheck.txt, v2_frames 5m23 / 7m45 / 11m32 |
| 2 | 'languge' on end card | **Not real** | Nothing. render.py and the frame say "comment your language + the number". | frames/f_0697.14.png |
| 3 | 'how a AI tools' in captions | **Not real** | Nothing. captions.srt says "AI coding tools"; there is no "a AI". Note: the voice reads "A I" in scenes 1 and 34 as "uh-eye" (espeak phonemes ɐ aɪ); left as is because the brief says keep the original audio. | captions.srt |
| 4 | 2:15-2:34 Urdu chips off the right edge | Real | The 16 byte-token chips now sit on 2 rows of 8, inside the panel; "16 tokens" count is unobstructed. | v2_frames/0140.00 |
| 5 | Ch05 panel empty ~11 s | Real | All probability bars grow in from 0.5 s into the chapter; Happy / Dear / banana light up when spoken. New "banana ≈ 0%" label. | v2_frames/0329.80 |
| 6 | "four times more" line | Changed | Scene 8 now says "...four times more on the older tokenizer, just because...". Only scene 8 was re-synthesised (+1.82 s); all other 34 scene WAVs are byte-identical to v1. Captions updated (cue 54, 2:49-2:52). Whisper on the mp4 hears the new line cleanly. | evidence/v2_scene08_whisper.txt |
| 7 | 128,000 card timing (~7:10) | Real | The card is now cued to the spoken "G" of "GPT-4o" (7:12.7 in v2); before it, only 2,048 shows. | v2_frames/0432.50 and 0433.20 |
| 8 | 7:31 'shorter' overlapping a faint chip | Real | Chips are clipped to the window interior, and dropped tokens now go into a separate, non-overlapping "dropped" pile (struck through, newest on top) to the left of the window. | v2_frames/0452.80 |
| 9 | Chapter transitions | Added | 0.3 s video crossfade (previous scene keeps animating underneath) and a 0.3 s equal-power audio crossfade at every chapter boundary. The voice is already silent at those points, so the audio crossfade mainly smooths the pad and pop; no speech is cut. | v2_frames/0327.19 |
| 10 | Description order | Done | The story paragraph ("You type one question...") is now the first line, and the SEO line comes second. Chapters after 2:53 moved by +2 s because scene 8 is longer. | upload_description.txt |
| 11 | Thumbnails | Done | A: the bubble is about 1.5x the area and moved toward the centre (600-1170 px); it still reads at 168 px. New design "PRESS ENTER / THEN WHAT?" (renamed to thumb_D in v3). Comparison: thumbs/compare_A_vs_C.png (full size, 2x phone, actual 168 px). B was regenerated with the same new bubble. | thumbs/, evidence/v2_frames/thumb_A_v2.png |

Unchanged: style, voice, -14 LUFS target, every other line of narration, facts, title, tags and links.

## ffprobe (evidence/ffprobe.txt)
1920x1080, 30 fps, H.264 + AAC 48 kHz mono, 192 kb/s. Duration **719.62 s (11:59.6)**. 35 scenes, 1,900 words, so about 159 wpm overall.

## Audio (evidence/ebur128.txt)
- Integrated loudness **-14.1 LUFS**, true peak **-1.3 dBTP**, LRA 3.8 LU.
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
| End screen | PASS | The end card runs from 11:35.1 to 11:59.6 (24.5 s) with WATCH NEXT and SUBSCRIBE boxes. Suggested elements are below. |

## Frames (re-taken from THIS v4 mp4; chapter frames are 2 s after each chapter start, so names shift by +0.03 s vs v3) -> frames/contact_sheet.png
| Time | File | What is on screen |
|---|---|---|
| 0 s | frames/f_0000.00.png | Title card fully drawn |
| 1 s | frames/f_0001.00.png | First tile "Write 10930"; captions start |
| 14.56 / 15 s | frames/f_0014.56, f_0015.00.png | 00 The whole machine (map building) |
| 0:36.7 | frames/f_0036.73.png | 01 You press Enter |
| 1:12.8 | frames/f_0072.78.png | 02 Your words become tokens (REAL OUTPUT) |
| 2:57.5 | frames/f_0177.50.png | 03 Tokens become numbers (IDs) |
| 4:07.8 | frames/f_0247.80.png | 04 Every word looks at the others |
| 5:29 | frames/f_0329.07.png | 05 One list of probabilities (bars already in) |
| 6:09.8 | frames/f_0369.82.png | 06 Pick one word, then loop |
| 6:49 | frames/f_0409.06.png | 07 Why it forgets |
| 7:44.6 | frames/f_0464.62.png | 08 Same prompt, different answer |
| 8:40.3 | frames/f_0520.36.png | 09 Where the guesses come from |
| 9:23.5 | frames/f_0563.51.png | 10 Teaching it manners |
| 10:05.3 | frames/f_0605.29.png | 11 Why it makes things up |
| 11:04.2 | frames/f_0664.22.png | 12 Connect the dots (v3: full map skeleton visible, PROMPT lit) |
| 11:37.1 | frames/f_0697.14.png | End card |
| 11:59.1 | frames/f_0719.30.png | Last frame |

v2 fix evidence (evidence/v2_frames/, sheet contact_v2_fixes.png). v1 times map to v2 times as follows: up to 2:34 nothing changes; after scene 8 everything is +1.82 s.
| v1 time | v2 file | Shows |
|---|---|---|
| 2:20 | 0140.00_v1_2m20_urdu_rows.png | Urdu 16 chips on 2 rows |
| 5:23 | 0325.00_v1_5m23_heads_end.png | heads scene, clean audio line |
| (chapter cut) | 0327.19_xfade_into_ch05.png | 0.3 s crossfade mid-blend |
| 5:28 | 0329.80_v1_5m28_ch05_bars.png | bars plus banana ≈ 0% |
| 7:10 | 0432.50 / 0433.20.png | before and on "GPT-4o": the 128,000 card appears |
| 7:31 | 0452.80_v1_7m31_dropped_pile.png | dropped pile, no overlap |
| 7:45 | 0466.80_v1_7m45.png | temperature bars |
| 11:32 | 0693.80_v1_11m32.png | recap map |

## 5 hooks (scored /10 on curiosity, clarity, speed to the point, and fit with the visuals)
1. **USED (9.0):** "You type, write a birthday message for my mom, and press Enter. ChatGPT never reads those words. It reads seven numbered pieces. Then it plays one guessing game, over and over." Concrete, matches the on-screen tiles one to one, and says the payoff in 12 s.
2. (8.0) "ChatGPT has never read a single word you typed. Here is what it reads instead." Strong curiosity, but less concrete and no running example.
3. (7.5) "Every answer ChatGPT gives you is built one guess at a time. Watch it happen to one prompt." Clear but softer.
4. (7.0) "Why does ChatGPT forget, change its answer, and make things up? It is all the same trick." Good pain points, but the topic lands later.
5. (6.0) "In the next twelve minutes, the whole machine behind ChatGPT, in one picture." Clear, but reads like an intro.

## Transcript
- transcript.txt (plain), transcript_timestamped.txt (per scene), captions.srt.
- Narration source: script.json (make_script.py). TTS spellings, e.g. "G P T four oh", are merged back for captions.
- v4: "AI" now said as ay-eye in scenes 1 and 34 (see Fixes in v4).
- TTS QA: evidence/tts_whisper_check.txt and tts_whisper_recheck.txt. The doubled words in those logs ("after, after", "a a", "Try it. Try it yourself") are faster-whisper small.en artefacts, not audio. Whisper on the final mp4 and tech expert's listen confirm each phrase is said once. v2 re-synthesised only scene 8 (evidence/v2_scene08_whisper.txt).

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
- End screen: end_screen.txt. WATCH NEXT = EpeMZ5GYpXI (MCP Server Tutorial), SUBSCRIBE element, from about 11:39.
- Thumbnails: thumbs/thumb_A_chatgpt.png (recommended: NEXT WORD + bubble + "CHATGPT") and thumbs/thumb_B_explained.png ("EXPLAINED"). plus thumbs/thumb_C_map.png (v3 ecosystem map), thumbs/thumb_C2_map_phone.png (optional phone-first map) and thumbs/thumb_D_press_enter.png (spare; was C in v2). All 1280x720, dark, no logos. tech expert first picked A in v2; **final pick (v4): C2, set as upload_thumbnail.png**. Comparisons: thumbs/compare_A_vs_C.png (A vs the new map C) and thumbs/compare_C_vs_C2.png; 168 px previews: thumbs/mobile_*.png; all still readable.
- Upload settings for the parent: altered content = No, made for kids = No.

### upload_description.txt
```
You type one question, and a second later a full answer streams in, word by word. It feels like it understands you. It doesn't: it plays one guessing game, thousands of times in a row, and once you see that game, everything about AI coding tools starts to make sense.

How does ChatGPT actually work? In this video, ByteCode Media explains it in plain English, from the moment you press Enter to the last word on your screen.

So instead of definitions, we follow one prompt all the way through: "Write a birthday message for my mom." One neon diagram grows with every chapter until the whole machine fits in one picture.

We start with what happens when you press Enter, and why the reply does not exist yet. Then we cut the prompt into tokens with the real open-source tiktoken library (7 tokens, real IDs), see why spaces, capitals, rare words and other languages change the count, and turn those tokens into numbers and embeddings. Next comes attention and the transformer: how every word looks at the others, layer after layer. Then the surprise: the model only outputs one list of probabilities, picks one word, and loops, which is why answers stream. We finish with the context window (why it forgets), temperature (why the same prompt gives a different answer), training (pre-training, fine-tuning and human feedback), and why it confidently makes things up.

Everything on screen is either a real run on my machine (tiktoken 0.14.0) or clearly labelled as a toy or an illustration. No live AI is called and no ChatGPT output is faked.

CHAPTERS
0:00 Seven numbered pieces
0:12 The whole machine in one picture
0:34 You press Enter, and nothing is waiting
1:10 Your words get chopped into tokens
2:55 Tokens turn into numbers with meaning
4:05 Every word looks at the others
5:27 The surprise: one list of probabilities
6:07 Pick one word, then loop again
6:47 Why it forgets your mom's name
7:42 Same prompt, different birthday message
8:38 Where the guesses come from
9:21 Teaching a text continuer some manners
10:03 Why it confidently makes things up
11:02 Connecting the dots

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

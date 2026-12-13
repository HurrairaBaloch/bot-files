# BRIEF: CPU vs GPU vs TPU vs NPU (ByteCode Media long video, 4–5 min)
Prepared 2026-10-27 (PKT) for publish **Wed 2026-10-28**. Research only; nothing built or uploaded.
Slug: `cpu-gpu-tpu-npu` · Playlist: **AI for Developers: LLMs, RAG & Agents** · Watch-next: How ChatGPT Works (52Esovl-QW4)

---
## 0. Research summary (why this topic)
TubeAlfred MCP was **not usable** (status `needsAuth`), so the data below comes from `yt-dlp ytsearch20:` (with per-video upload dates) plus YouTube autocomplete (`suggestqueries ds=yt`). Raw files: `/workspace/research/lv28/*.txt`. Views are a snapshot from 2026-10-27.

### Shortlist (each criterion scored 0–10; total out of 30)
| # | Candidate | CXB proof | Search demand (suggestions + competitors) | Fit (dup-safe, 4–5 min, broad, our playlist) | Total |
|---|---|---|---|---|---|
| **1** | **CPU vs GPU vs TPU vs NPU** | 7: "Every Processing Unit Explained" got 39.9k in 427s | **9**: "cpu vs gpu vs tpu" and "...vs npu" are both autocomplete suggestions. Bits & Bytes got 391k in 2 months (Aug 28 2026), Codist 231k in 6 months (Apr 2026), ByteByteGo 56k (Jun 2026), Fireship 2.56M (2023). A fresh upload from Oct 26 sits at 52 views, so it's open ground for a small channel | **9**: CLEAR in used_topics/shorts_queue/longform (only a GIL "CPU work" gotcha exists). AI-hot, links straight to the ChatGPT video, a natural 4-way map | **25** |
| 2 | Unix vs Linux | 9: 170k in 294s | 8: "unix vs linux" is the top suggestion. Bit Byte Talks got 193k (Jun 2026), Gary Explains 1.74M (2018) | 6: CLEAR, but sits next to the **Linux folders** Reel (TOPIC_BANK #1, expected Oct 28 IG). It would feel like "Linux again" the same day, and it's off-playlist | 23 |
| 3 | The whole backend in one map | 10: Backend Ecosystem 447k (762s) | 7: huge but saturated (SuperSimpleDev 3.0M, Mosh 970k, Web Dev Simplified 628k) | 5: overlaps our URL long video and the monolith/cache/queue/LB Reels. CXB needed 12.7 min, so it's hard at 4–5 | 22 |
| 4 | How SSH really works | 7: 76.8k in 227s | 7: many SSH suggestions, but incumbents are 135k–920k (Computerphile, Mental Outlaw, ByteByteGo 2024) | 5: CLEAR, but it's a single-tool topic, which is the "narrow" pattern Waqas rejected | 19 |
| 5 | Junior vs Mid vs Senior developer | 7: 7 Coding Laws 424k, salary Short 14k | 6: "junior vs senior developer" suggested. Top results are old (2018–2021) or memes | 5: close to our long video "7 Senior Dev Rules" (t_uXaF6orNk). Salary lines would need BLS/Levels sources | 18 |

**Pick: #1 CPU vs GPU vs TPU vs NPU.**
- Strongest *recent* search demand of the five: two videos from 2026 passed 230k–390k within months.
- Zero overlap with anything we have posted.
- Rides the AI wave behind our latest long video and gives it a watch-next partner.
- Fits 4–5 minutes cleanly: 4 chips, about 45s each.
- Avoids the Linux-same-day clash.

Dup check done: `instagram/used_topics.json` (185 items), `shorts_queue/` #01–#51, and `longform/` (ai-agent-bugs, claude-code-vs-cursor, database-index-slow-query, how-chatgpt-works-tokens, jev-ai, jwt-vs-session-logout, mcp-server-tutorial, senior-dev-ai, system-design-mistakes, what-happens-type-url). Grep terms: cpu, gpu, tpu, npu, processor, chip. Nearest item is the Python GIL Reel (threads vs CPU-bound work), which is a different subject.

---
## 1. Title (3 options; all our own wording, none copied from CXB)
1. **CPU vs GPU vs TPU vs NPU: Finally Know What Each Chip Does** ⭐ PICK (57 chars; the exact search phrase comes first, then the emotional "finally know" promise)
2. The 4 Chips Running AI, Explained So Simply It Clicks (CPU, GPU, TPU, NPU)
3. CPU vs GPU vs TPU vs NPU: The AI Chip Confusion Ends Here

## 2. Thumbnail concept (neon ecosystem map; does not repeat the title)
- **Text (4 words): `WHICH CHIP RUNS AI?`**. Huge white caps at the top, with **AI** in electric orange #F97316.
- **Visual:** pure black background. A 2×2 map of four glowing chip squares (own vector art, no brand logos):
  - Top-left: a single big core (brain glyph), dim cyan
  - Top-right: a dense grid of tiny cores, **bright orange glow, the "hero"**
  - Bottom-left: a chip with a cloud badge, cyan
  - Bottom-right: a small chip inside a phone outline, cyan
- Thin cyan lines connect all four to a centre node: a small glowing "?" orb.
- **No acronyms on the tiles**, so the thumbnail adds curiosity instead of repeating the title.
- **Palette for this video:** orange #F97316 + cyan #22D3EE on #000. This differs from ChatGPT's lime-on-navy.
- Bottom-right corner kept clear for the timestamp. Must read at 168×94; check the preview before QC.
- A/B option B: a big two-colour split, `GPU` (orange) **VS** `TPU` (cyan) with chip art, 3 words. Use only if Test & Compare is wanted.

## 3. Hook: first 15 seconds, word for word (41 words ≈ 16s at 155 wpm)
> Your laptop, your phone and the servers behind ChatGPT are all doing math. But not on the same chip. CPU, GPU, TPU, NPU. In the next four minutes, you'll know exactly what each one does, and which one matters to you.

On screen during the hook:
- Frame 0 shows three device icons already visible (laptop, phone, server rack), with "MATH" pulses flowing out of each. Never fade in from black.
- On "not on the same chip", the pulses split into four empty chip slots.
- On each acronym, a slot pops in with its label, one beat per acronym.

## 4. Full narration script: 714 words ≈ 4:36 at 155 wpm (af_heart, -14 LUFS)
[S1 HOOK 0:00]
Your laptop, your phone and the servers behind ChatGPT are all doing math. But not on the same chip. CPU, GPU, TPU, NPU. In the next four minutes, you'll know exactly what each one does, and which one matters to you.

[S2 THE ONE IDEA]
First, one idea that makes all of this click. Every chip is a trade-off between flexible and fast. A chip that can do anything is never the fastest at one specific thing. So as we go, watch where each chip sits on that line.

[S3 CPU]
Start with the CPU, the central processing unit. This is the general-purpose brain of every computer. It runs your operating system, your browser, your code editor and the logic inside your programs. A CPU has a small number of very powerful cores. AMD's Ryzen 9 9950X desktop chip, for example, has sixteen. Each core is smart. It can switch between tasks, make decisions on every if-statement, and even guess which way your code will branch next. That makes the CPU brilliant at doing one complicated thing after another, very fast. What it's not built for is doing the same simple math millions of times at once. And that is exactly what graphics and AI need.

[S4 GPU]
Enter the GPU, the graphics processing unit. It was built to colour millions of pixels on your screen, many times every second. Every pixel needs the same small calculation, so instead of a few smart cores, a GPU packs in thousands of simpler ones. NVIDIA's H100 data-center GPU has 16,896 of them, according to NVIDIA's own architecture paper. Here's the twist. Training a neural network is mostly multiplying huge grids of numbers, called matrices. That's the same kind of repetitive, side-by-side work as drawing pixels. So the chip made for video games became the engine of the AI boom. That's why, when a company says it's buying compute for AI, it usually means GPUs.

[S5 TPU]
But a GPU still carries a lot of extra features for graphics and general computing. So Google asked a simple question. What if we built a chip that only does the math neural networks need? That's the TPU, the tensor processing unit. Tensor is just a word for those grids of numbers. Google says its first TPU was already running in its data centers in 2015. At its heart sat one block of 65,536 small multipliers, wired as a grid, so numbers flow through it like water through pipes. Fewer general features, more matrix math for every watt. You can't buy a TPU for your desk. You rent it through Google Cloud, and Google trains its own Gemini models on TPUs.

[S6 NPU]
Now shrink that idea down until it fits in your pocket. That's the NPU, the neural processing unit. It's a small AI engine that sits right next to the CPU and GPU, on the same chip inside your phone or laptop. Apple put one in the iPhone X back in 2017 and called it the Neural Engine. Today, Microsoft says a Copilot+ PC needs an NPU that can do more than 40 trillion operations per second. The NPU isn't about raw power. It's about running AI on your own device while using very little battery. Face unlock, a blurred background on a video call, live captions, all without sending your data to a server.

[S7 THE WHOLE MAP]
So let's put the whole map together. The CPU is the flexible manager that runs everything. The GPU is the parallel workhorse for graphics and for training big AI models. The TPU is Google's specialist, built only for neural network math, living in the cloud. And the NPU is the low-power AI helper inside your own devices. Flexible on one side, specialised on the other. None of them replaces the rest. In fact, many new laptops already put a CPU, a GPU and an NPU on one single chip.

[S8 DEV TAKEAWAY + CTA]
As a developer, here's what that means for you. Your code runs on the CPU by default. AI libraries like PyTorch move the heavy math onto a GPU when you tell them to. And if you've ever wondered what happens inside ChatGPT once all that math starts, I broke it down step by step in the video on screen now. Which chip finally clicked for you today: GPU, TPU or NPU? Tell me in the comments.


## 5. Growing-diagram scene plan
One canvas that keeps growing, with no hard cuts. Neon v3 structure. Every scene has a top-left section badge ("01 CPU" and so on) with an orange underline.

| Scene | Time | What is added to the diagram |
|---|---|---|
| S1 Hook | 0:00 | Laptop, phone and server icons with math pulses, splitting into **4 empty chip slots** in a 2×2 grid |
| S2 One idea | 0:16 | A horizontal **FLEXIBLE ◄────► SPECIALISED** slider bar under the grid. An empty marker waits on it |
| S3 CPU | 0:33 | Slot 1 fills with a **CPU tile showing 16 large cores** (4×4, labelled "16 cores · Ryzen 9 9950X"). A mini flowchart shows an if/else branch. Marker placed at the FLEXIBLE end |
| S4 GPU | 1:17 | Slot 2 fills with a **GPU tile that zooms to a dense grid of tiny cores**, and the counter ticks up to **16,896** ("NVIDIA H100"). A pixel-grid lights up, then morphs into a number matrix (pixels → matrices). Marker sits left of centre |
| S5 TPU | 2:02 | Slot 3 fills with a **TPU tile with a cloud badge**. Inside it, a 256×256 grid with numbers flowing diagonally like water (systolic array); label "65,536 multipliers · 2015". A Google Cloud rental tag. Marker near SPECIALISED |
| S6 NPU | 2:48 | Slot 4 fills with a **small NPU tile inside a phone outline**, next to small CPU and GPU blocks on one die. A "40+ TOPS" badge (Copilot+ PC) and a "2017 · iPhone X Neural Engine" pill. A battery icon stays full. Feature pills: Face unlock · Background blur · Live captions. Marker at SPECIALISED, small |
| S7 Whole map | 3:33 | Camera pulls back. All 4 tiles connect to their homes: **CPU → everything, GPU → training, TPU → cloud, NPU → your device**. All four markers sit on the slider. The final beat collapses CPU, GPU and NPU onto one laptop chip outline |
| S8 Takeaway + CTA | 4:07 | A code card with `model.to("cuda")` and an arrow from the CPU tile to the GPU tile. An end screen shows the ChatGPT video, the subscribe card and the comment question as on-screen text |

Pacing: one new element every 2–3 seconds. Keep every number on screen as long as it is being spoken.

## 6. Description (paste-ready)
CPU, GPU, TPU and NPU explained in plain English: what each chip is built for, why GPUs took over AI, why Google built its own TPU, and what the NPU in your phone and new laptop actually does.

In about 4 minutes you'll see one growing map of all four chips and where each one sits between "flexible" and "specialised".

Chapters
0:00 Four chips, one job: math
0:16 The one idea: flexible vs fast
0:33 CPU: the general-purpose brain
1:17 GPU: thousands of simple cores
2:02 TPU: Google's matrix machine
2:48 NPU: AI inside your phone and laptop
3:33 The whole map in one picture
4:07 What this means for developers

Sources
- AMD Ryzen 9 9950X specs: https://www.amd.com/en/products/processors/desktops/ryzen/9000-series/amd-ryzen-9-9950x.html
- NVIDIA Hopper (H100) architecture: https://developer.nvidia.com/blog/nvidia-hopper-architecture-in-depth/
- Jouppi et al., "In-Datacenter Performance Analysis of a Tensor Processing Unit" (ISCA 2017): https://arxiv.org/abs/1704.04760
- Google, Introducing Gemini (TPU v4/v5e): https://blog.google/technology/ai/google-gemini-ai/
- Apple, iPhone X / A11 Bionic Neural Engine (2017): https://www.apple.com/newsroom/2017/09/the-future-is-here-iphone-x/
- Microsoft, Copilot+ PCs developer guide (40+ TOPS NPU): https://learn.microsoft.com/en-us/windows/ai/npu-devices/

▶ Watch next: How ChatGPT Actually Works (It Finally Makes Sense): https://youtu.be/52Esovl-QW4
🔔 Subscribe for one big tech idea explained clearly, every week.
[Follow links block: same as the ChatGPT pack]

#cpu #gpu #ai #programming #computerscience

## 7. Tags (14)
cpu vs gpu vs tpu vs npu, cpu vs gpu, cpu vs gpu vs tpu, what is a tpu, what is an npu, gpu for ai, ai chips explained, neural processing unit, tensor processing unit, why gpus for ai, copilot plus pc npu, nvidia h100, computer science basics, ai hardware explained

## 8. Pinned comment
> Which chip finally clicked for you today: GPU, TPU or NPU? 👇 And which chip should I break down next?

## 9. Recommended publish time
**Wed Oct 28, 18:00 PKT** (13:00 UTC / 09:00 US Eastern).
- It avoids the 11:00 and 15:00 Shorts slots.
- It catches the Pakistan/India evening and the US morning on day 1.
- This is a judgment call. Our channel has too little data for a proven best hour, so ByteCode should compare it against ChatGPT's 13:00 slot at the 48-hour mark.
- Upload the file earlier as Private and schedule it, so ByteCode can do the end screen, pinned comment and playlist before it goes live.

## 10. Fact sheet (every number in the script)
| Claim in script | Source | Status |
|---|---|---|
| Ryzen 9 9950X has 16 cores | AMD product page (16 cores / 32 threads) | Verified 2026-10-27 |
| H100 has 16,896 (FP32 CUDA) cores | NVIDIA Hopper in-depth blog / H100 whitepaper (H100 SXM5) | Verified. Note that this is the **SXM5** variant; PCIe has 14,592. The script says "H100 data-center GPU", so the on-screen label should read "H100 SXM" |
| First TPU in Google data centers since 2015 | Jouppi et al. 2017 abstract | Verified |
| 65,536 multipliers (8-bit MACs) | Same paper; Google Cloud blog | Verified |
| Gemini trained on TPUs | Google "Introducing Gemini" (TPU v4, v5e) | Verified for Gemini 1.0. The script says "trains its own Gemini models on TPUs", which is general wording |
| Apple Neural Engine in iPhone X, 2017 | Apple Newsroom, Sep 2017 (A11 Bionic) | Verified. It shipped in the A11, which is also in iPhone 8. "iPhone X" is accurate but not exclusive |
| Copilot+ PC NPU > 40 TOPS | Microsoft Learn Copilot+ developer guide; Windows 11 specs | Verified |
| GPUs = thousands of simpler cores; NN training is mostly matrix multiplication | General CS / NVIDIA docs | Conceptual, OK |
| Many new laptops have CPU + GPU + NPU on one chip | Microsoft lists Snapdragon X, Intel Core Ultra 200V, AMD Ryzen AI 300 SoCs | OK. Optionally add the Apple M-series page as a source |
| PyTorch moves math to GPU on request (`.to("cuda")`) | PyTorch docs | Conceptual, OK |

No salary or job claims are used.

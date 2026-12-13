# ByteCode Media: Viral Playbook (Shorts + long-form)

Channel: programming / backend / AI. Shorts every day, plus occasional long-form tutorials. Audience: US/UK/global devs. Goal: YPP.
Fixed: 3 styles (whiteboard doodle · red/green "this vs that" quiz · v5 robot mascot explainer), Kokoro `af_heart` voice, branded kinetic captions, original examples, 2 Shorts/day reposted from IG/FB Reels.

**Sources.** **[YAS:file]** = github.com/Jakeschincariol/youtube-agent-skill (11 Claude skills, MIT). **[YT]** = YouTube Help/policy, used where neither repo covers a topic. **[CH]** = our channel constraints.
`TencentCloudADP/youtu-agent` is a **general LLM agent framework** from Tencent Youtu Lab (deep research, data analysis, RL training). After grepping its configs and prompts, I found **no YouTube, SEO, thumbnail, hook or engagement content**, so nothing in this playbook comes from it.

---
## 0. Before every video (2 min)
- [ ] Keep a one-page **voice file**: who we talk to (one named viewer, e.g. "a junior backend dev who knows Python and wants to understand Redis/RAG without a 40-min course"), words we never use ("unlock", "game-changer", "dive in", "let's get into it"), and claims we won't make. Every script, title and reply follows it. [YAS:templates/voice.md]
- [ ] **Never invent a number, benchmark or source.** If a stat would help and we don't have one, cut the line. [YAS: every SKILL.md]
- [ ] Write the **3 search queries** this video should win (e.g. `redis vs postgres`, `what is RAG`). They drive the title, description and hook. [YAS:yt-seo]

## 1. Titles
- [ ] **≤60 chars** (desktop search cut). Keep the **subject inside the first ~40** (mobile feed cut). Hard limit is 100. [YAS:yt-package/title.py]
- [ ] **Front-load the subject.** The first 3 words can't all be filler (how/what/this/the/your). `Redis vs Postgres: …` beats `Which one should you…`. [YAS:title.py]
- [ ] Carry **a number, a name or a date** (tool, version, count, year). It's the single most reliable fix. [YAS:yt-package]
- [ ] **Banned hype words:** amazing, incredible, insane, crazy, huge, massive, ultimate, best, powerful, secret, revolutionary, epic, perfect, complete, everything. [YAS:title.py]
- [ ] **≤2 ALL-CAPS words**. More reads as spam. [YAS:yt-package]
- [ ] Write **10, keep 2**, scored on the rules above. [YAS:yt-package]
- [ ] Every query word must appear in the title + first 2 description lines. If not, **fix the title**. [YAS:yt-seo]
- [ ] Title must be literally true to the video. A clock ("in 60 seconds") or count must be exact. [YAS:hooks.json "The Clock"/"The List"; YT deceptive-practices]
- [ ] Monthly: read the last 10 titles as a list. If they're all the same shape, it's a format problem. [YAS:yt-audit]
- Formulas mapped to our styles [YAS:hooks.json formulas → CH styles]:
  - **vs-quiz** ("The Comparison"): `{A} vs {B}: which is faster?`. The video must name the loser out loud ("a comparison with no loser is an advert").
  - **whiteboard** ("The Question"/"The Clock"): `How {Tech} actually works` · `{Concept} in 60 seconds` (only if true).
  - **robot** ("The Mistake"/"The List"): `{N} {Tech} mistakes juniors make` · `What is {Term}? ({Tool} example)`.
  - **The Stack**: `{Tool A} + {Tool B} = {outcome}` (the outcome must genuinely need both).
  - **The Deadline**: only for a real, checkable date (deprecations, version EOL). It's the fastest way to lose trust.

## 2. Descriptions, tags, hashtags, chapters
- [ ] **Lines 1–2 = the search snippet and the only lines most people read.** Say what the viewer gets, using the query words. [YAS:yt-seo]
- [ ] Line 3: the resource (repo, gist, docs, or the full tutorial) so it sits above "…more". [YAS:yt-seo]
- [ ] Then chapters (long-form), then the long version: what's covered, who it's for, what it assumes. [YAS:yt-seo]
- [ ] **Tags are a weak signal.** Use them for disambiguation only: spellings (optimization/optimisation), tool names, abbreviations (k8s, LLM, RAG). **≤15**, no unrelated ones (that breaks the terms). [YAS:yt-seo, README] The tag field is capped at 500 chars. [YT]
- [ ] Hashtags: ALWAYS the fixed viral set from LOCKED USER RULES (never topical). Topic keywords go in title/description/tags.
- [ ] **Chapters:** the first starts at `00:00`, at least 3 of them, each at least 10 s, or they silently won't render. Title each one as a **3–5 word promise**, keyword-natural ("Redis caching setup", not "Part 2"). [YAS:yt-chapters]
- [ ] If a section can't be named in 5 words, it's two sections or filler. Re-edit. [YAS:yt-chapters]

## 3. Thumbnails (long-form; Shorts use the first frame / cover)
- [ ] Title + thumbnail are **one unit**. The thumbnail must **not repeat the title's words**: different words, same promise. [YAS:yt-package, title.py "duplicate"]
  - e.g. Title `Redis vs Postgres for caching` → thumb text `10x FASTER?`
- [ ] **≤3 words** on the thumbnail. At feed size a 4th word is "a grey smear". [YAS:yt-package]
- [ ] **Test at feed size**: shrink it. If text or subject is unreadable, nothing else matters yet. [YAS:yt-audit]
- [ ] The background must **hold contrast at feed size**. The brief covers expression, framing, the 3 words and what the background does. [YAS:yt-package]
- [ ] Faces vs icons [CH adaptation]: we have no human face, so the **v5 robot's expression** plays the face role (the YAS brief specifies "the expression"). vs-quiz → the red/green split with 2 big logos. Whiteboard → one bold doodle + ≤3 words.
- [ ] The curiosity gap comes from the title/thumb pair saying different halves of one promise. The video must pay it off. [YAS:yt-package; YT misleading-thumbnail policy]

## 4. Hooks: first 1–3 s (Shorts) / first 15 s (long-form)
- [ ] The hook does **three jobs**: (1) confirm the title's promise in sentence 1, (2) open a question the viewer can't close, (3) prove the payoff exists. A hook that only does (3) is a summary and it leaks. [YAS:hooks.json]
- [ ] **One idea** per hook. **Specific beats big.** **Never open with who we are.** No intro, no "before we start", no subscribe pitch. That's "the single most common cause of the 0:30 cliff". [YAS:hooks.json rules, yt-script]
- [ ] Write **5 hooks, keep 2**, scored on [YAS:yt-script/hookscore.py]:
  - SPECIFICITY: a number, name or duration instead of an adjective.
  - ADDRESS: "you" in the **first 6 words**.
  - STAKES: what it costs them to keep doing it the current way (lose, waste, break, slow).
  - CURIOSITY: why/how/which/but… Don't resolve it in the same sentence (avoid "because…", "which means…").
  - BREVITY: **9–24 words** (~10 s spoken at 150 wpm). For Shorts, get the core in the first ~8 words.
- [ ] If a hook matches no formula, it's "a summary, not a hook". Rewrite it against a formula. [YAS:hookscore.py]
- [ ] Show the artifact (code, diagram, benchmark output) **within 20 s** if we promised one. For Shorts, show it in the first frame. [YAS:hooks.json "The Reveal"/"The Receipt"]
- [ ] **On-screen text for the first 2 s** uses **different words** from the spoken line. [YAS:yt-shorts] → our kinetic caption title card ≠ the af_heart opening line. [CH]
- Examples [CH, original]:
  - vs-quiz: "You're picking Postgres for caching. Redis answers in under a millisecond. Which one wins?"
  - robot: "Your API has a bug you can't see. Ninety percent of juniors ship it."

## 5. Retention & pattern interrupts
- [ ] Script **every beat with `[ON SCREEN: …]`**. A voice with nothing to look at is a podcast. Our interrupts: new doodle element, quiz reveal flip, robot pose change, code zoom, caption emphasis. [YAS:yt-script]
- [ ] **One idea per beat**. Signpost topic changes, because an unsignposted change causes a cliff. [YAS:yt-script, yt-retention]
- [ ] Long-form: say what the video will do in **one sentence** at 0:15–0:45 and start doing it. Announce the payoff when you deliver it ("that's the query, it's in the description"). [YAS:yt-script]
- [ ] Edit: cut dead air **from the middle of the gap** (keep a breath on both sides), cut filler ("um", "so yeah", "basically") and restarted sentences. With TTS, check for long pauses between generated clips. [YAS:yt-edit]
- [ ] **Shorts loop**: the last line sets up what the first line answers. [YAS:yt-shorts]
- [ ] Shorts cut from tutorials: a 20–55 s span that **opens on a complete thought**, has **a turn** (a claim, then proof or complication), and **ends on a line**, not a trail-off. Write a NEW first line, and note what the 9:16 crop loses. [YAS:yt-shorts]

## 6. Engagement
- [ ] **One CTA per video, at the close. Not three.** [YAS:yt-script] Make it specific to the content, e.g. vs-quiz: "Comment A or B before the reveal." Never ask for sub4sub or fake engagement. [YT]
- [ ] Reply in the **first few hours**, since that decides whether a thread becomes a conversation. [YAS:yt-comment]
- [ ] Triage comments: **Questions** → answer, and log repeats as next video topics. **Corrections** → if right, thank them plainly. **Praise** → a few specific replies, not walls of "thanks!". **Bait** → ignore. [YAS:yt-comment]
- [ ] Replies **<30 words**, answer in sentence 1, ask at most 1 genuine question back, never promise a video we haven't committed to. [YAS:yt-comment]
- [ ] **Pin the question most people also have**, not the nicest comment. Heart generously. [YAS:yt-comment] Before organic comments arrive, our own pinned comment can be the quiz answer or the repo link. [CH]
- [ ] End screens: long-form only, last 5–20 s → the related tutorial + subscribe. Shorts: set the **Related video** link to the matching long-form. [YT]

## 7. Posting cadence
- [ ] **Consistency beats frequency.** A burst then silence is worse than a steady rhythm. [YAS:yt-audit] → the 2 Shorts/day slot must be sustainable. Batch a week ahead. [CH]
- [ ] Long-form weeks: **one anchor** video on the day our own analytics say is best (don't assume Tuesday), and Shorts cut from it point back to it. [YAS:yt-plan]
- [ ] Topic ideas: comment questions [YAS:yt-comment], plus outlier research: rank competitor videos by **views ÷ that channel's median** (≥2x, using at least 4 videos per channel), not raw views. Use public listings only. Copy the *structure*, never the content. [YAS:yt-viral]

## 8. Analytics loop: fix ONE thing per cycle
- [ ] Review order [YAS:yt-audit]: (1) last 10 titles as a set → (2) thumbnails at feed size → (3) first 15 s of the 3 latest → (4) upload consistency → (5) retention graph.
- [ ] **Long-form retention** (Studio → video → Analytics → Engagement → retention chart → download CSV) [YAS:yt-retention]:
  - **Hook leak**: loss in the first 30 s. **Under 25% is healthy.** Fix the first 15 s of script, never the edit.
  - **Cliff**: a single steep drop. Find what was said or shown at that timestamp (topic change, long setup).
  - **Slide**: a steady mid-video bleed means pacing. Fix by **cutting**, not rewriting.
  - If the hook is fine and the slide is flat, the video is fine and the problem is **packaging** (title/thumb/CTR).
- [ ] **Shorts**: watch **viewed vs swiped away** (low viewed = first 1–2 s / first frame problem), **average % viewed** (>100% = looping works), and subs gained per Short. [YT] Apply the hook rules in §4.
- [ ] **Long-form**: watch **impressions CTR** (packaging) and **AVD / avg % viewed** (script and edit). Low CTR + good retention → repackage (new title/thumb pair, §1 & §3). Good CTR + hook leak → rewrite hooks. [YAS:yt-retention, yt-package; YT metrics]
- [ ] Report **the single biggest leak and one change**, plus 3 specific things already working (so we don't break them) and what NOT to do yet. Never a 20-item list. [YAS:yt-audit, yt-retention]
- [ ] Track per style (doodle / quiz / robot) so we know which format earns the views. [CH]

## 9. Policy guardrails (YPP) [YT + CH]
- [ ] YPP paths: 1,000 subs + **10M valid public Shorts views in 90 days**, or 1,000 subs + **4,000 public long-form watch hours in 12 months**. Shorts views don't count toward watch hours, which is a reason to keep shipping long-form. [YT]
- [ ] Reels reposts: upload the **clean master** (no IG/FB watermark or UI) with a YouTube-native title and description. They're our own original work, so they're fine. [YT reused-content]
- [ ] **Inauthentic / mass-produced risk**: same voice + templates is OK only if each video carries a **distinct original script, example and visual**. Don't batch-generate near-identical videos with swapped keywords. Rotate the 3 styles and vary the examples. [YT inauthentic-content; CH]
- [ ] TTS voice + doodles/robot is not realistic synthetic media, but turn on the "altered or synthetic content" disclosure if a video ever shows realistic fake people or events. [YT]
- [ ] No misleading titles/thumbnails, no sub4sub, no engagement bait, no fake comments. [YT]

---
## TEMPLATE: Short (fill per upload)
```
Date/slot: ____  Style: [doodle | vs-quiz | robot]   Source Reel: ______ (clean master? [ ])
Target queries (3): 1) ______ 2) ______ 3) ______
Formula (hooks.json): ______
Hook options (9–24 words, "you" in first 6, number/name, stakes, unresolved):
  H1: ______________________________   H2: ______________________________
On-screen text 0–2s (≤3–5 words, ≠ spoken line): ______
Beats: [ON SCREEN: ___] VO: ___ | [ON SCREEN: ___] VO: ___ | payoff: ___
Loop: last line "___" sets up first line "___"
Title (≤60, subject in first 40, number/name, ≤2 CAPS, no hype words, ≠ cover text):
  ______________________________________
Description:
  L1: {what they'll learn, using query words}
  L2: {specific tool/version/example}
  L3: Full tutorial / code: {link}
  #{topic1} #{topic2} #{topic3}
Tags (≤15: spellings, tools, abbreviations): ______
Related video link: ______   Pinned comment: {quiz answer / repo / question}
One CTA: ______
After 48h → viewed vs swiped __%  avg % viewed __%  subs __  → one change next time: ______
```

## TEMPLATE: Long-form tutorial
```
Style: [doodle | vs-quiz | robot]   Runtime target: __ min (~150 wpm)
Target queries (3): 1) ______ 2) ______ 3) ______
Titles (write 10, keep 2):  A: ________________ (__ch)  B: ________________ (__ch)
Thumbnail brief: words (≤3, ≠ title): ____ | robot expression/logos: ____ | background contrast: ____ | feed-size check [ ]
Hook (0–15s) – confirm title + open question + prove payoff; 5 written, keep 2:
  H1: ______________________________   H2: ______________________________
Turn (0:15–0:45): "In this video we ____." (no intro, no subscribe pitch)
Beats (each with [ON SCREEN]): 1) ___ 2) ___ 3) ___ 4) ___
Payoff line ("that's the ___, link below"): ______
Close – ONE ask: ______
Description:
  L1: {outcome, using primary query words}
  L2: {stack/version/example covered}
  Code/resources: {repo}
  Chapters:
  00:00 {3–5 word promise}
  __:__ {3–5 word promise}
  __:__ {3–5 word promise}   (≥3, each ≥10s)
  What's covered / who it's for / assumes: ______
  #{topic1} #{topic2} #{topic3}
Tags (≤15): ______
End screen (last 5–20s): related video ____ + subscribe   Pinned comment: ______
Shorts to cut (20–55s, complete thought → turn → ends on a line, new first line): 1) __ 2) __ 3) __
After 7d → CTR __%  AVD __  30s hook leak __% (<25%?)  biggest cliff @__ (“said: ___”)
  → ONE fix: ______   3 things working: ______   don't touch yet: ______
```

## 10. Skill-repo distillation (2026-10-12). LOCKED USER RULES below still win on any conflict
Sources: github.com/Jakeschincariol/youtube-agent-skill, github.com/adityaarsharma/youtube-marketing-skills,
github.com/ScrapeCreators/social-media-research-skills (cloned in /workspace/youtube/refs/). Vendor "stats" in those repos are not verified, so only the rules are used.

### 10.1 Titles
- Write 10 candidates and keep 2. Check each against the 60 / 40 char limits (`refs/youtube-agent-skill/skills/yt-package/title.py`).
- Use a concrete number, tool name or error ("401", "8ms", "101 queries") instead of adjectives (no "insane", "ultimate", "best").
- Max 2 ALL-CAPS words. Don't open with a bare "How to". Keep the keyword near the front, not at the end.
- Read the last 10 titles together the way the channel page shows them. If they all have the same shape, vary the format.

### 10.2 Descriptions
- Lines 1-2 (first ~150 chars, shown above "...more") hold the 3 search phrases in plain typed words.
- Long videos, in order: lines 1-2, then watch-next links + subscribe link, then chapters, then 5-7 "What you'll learn" bullets (each its own keyword phrase), then the fixed hashtags.
- Chapters only work if they start at 00:00, there are at least 3, and each is at least 10 s. Name each chapter as a 3-5 word promise.
- Never repeat any word 8+ times. Max 15 URLs.

### 10.3 Tags
- Tags are a weak signal. Use 10-15 for disambiguation only: the exact keyword, spelling variants, abbreviations (LB, VM, N+1), tool names, and "<keyword> explained".
- Each tag 30 chars or less, all tags under 450 chars total, no unrelated tags.

### 10.4 Thumbnails (long-form)
- Title and thumbnail are one unit. The thumbnail text must NOT repeat the title. Use different words for the same promise.
- 3 words max. Readable at 120 px wide. One focal point, max 3 colours, dark navy background. Nothing key in the bottom-right (timestamp badge).
- Best formats for us: (B) red broken vs green fixed split, (C) one bold claim plus one glowing icon. No faces by default; the shocked-face format is only OK where Waqas approved it.
- The thumbnail must honestly match the content. High CTR with low watch time gets the video demoted.
- A/B test (Studio Test & Compare) with 2 variants, and judge only after 500+ impressions.

### 10.5 Hooks & retention
- Shorts: the first spoken line is a complete, standalone thought (locked rule: a concrete mistake/bug/interview question within 1 s). On-screen text in the first 2 s uses DIFFERENT words from the voice line.
- Shorts length 20-55 s. End on a punchline, not a trail-off. Build a loop: the last line sets up the first line.
- Long-form: the first 15 s confirm the title's promise, open one question, and show the payoff exists. No channel intro, no "before we start", no subscribe pitch before the turn (that causes the 0:30 cliff).
- 0:15-0:45: say what the video will do in one sentence, then start doing it. Every beat has something new on screen.
- Retention diagnosis (Studio > Analytics > Engagement > retention): hook leak over 25% in the first 30 s means fix the script's first 15 s. A cliff means a specific moment (unsignposted topic change or long setup). A steady slide means cut, not rewrite. Fix ONE leak per video.

### 10.6 End screens / Related video / playlists
- Every Short gets a Related video (see locked IDs). That is the main Shorts-to-long funnel.
- Long videos: end screen = best-for-viewer long video + subscribe element, over the last 10-20 s. Add every long video to its topic playlist.
- Once a long video exists, cut 3 Shorts from it that make sense without the rest of the video, and point their Related video at it.

### 10.7 Engagement / comments
- Reply within the first few hours. Replies under 30 words, answer in the first sentence, no emoji spam, no identical "thanks!" replies.
- Sort comments into questions (answer them, log repeats as topic ideas), corrections (if they're right, thank them plainly), praise (reply to a few with something specific) and bait (ignore).
- Heart generously. On long videos (NOT the system design one) pin the question most people share.
- Never promise a video we haven't committed to. Never argue a fact we can't check.

### 10.8 Upload timing & consistency
- Consistency beats volume: keep 2 Shorts/day at 10:00 + 15:00 PKT (changed by Waqas 2026-10-15) without gaps, and long videos on a steady weekly rhythm.
- After about 30 days of data, move times to the "When your viewers are on YouTube" peak for US/UK viewers in Studio. Don't assume.
- Shorts lose most distribution after about 28-30 days, so post timely topics quickly. Evergreen depth belongs in long videos.

### 10.9 Analytics loop (weekly)
- Diagnose the funnel in order: impressions -> CTR -> retention -> subs.
  - CTR under 3% is a title/thumbnail problem.
  - Good CTR with low watch time is the hook.
  - Good watch time with low subs means the CTA or the topic fit.
- Traffic: low Search % points to SEO, low Suggested % to watch-time signals, low Browse % to subscriber engagement.
- Find outliers by ratio to the median, not raw views. Rank our own and competitor videos by views ÷ that channel's median. Videos at 2x or more are formats to repeat.
- Each cycle ends in ONE change, plus a list of what's working so we don't break it.

### 10.10 Shorts -> long funnel
- Related video on every Short. Shorts that tease a long video name it ("full breakdown linked above").
- Long-video topics come from the Shorts with the best retention/views and from repeated comment questions.
- YPP: Shorts views count separately from long-form watch hours. Long videos drive the 4,000 watch hours, Shorts drive subs and the 10M Shorts views path.


### 10.11 yt-viral: outlier research (run before picking any long-video topic)
- Rank competitor videos by **views ÷ that channel's own median**, never raw views. Need **≥4 videos per channel** or the median is noise (swipe.py skips those channels).
- Collect from public listings only: `yt-dlp --flat-playlist -J <channel>/videos` or the public page. Never a logged-in session or our credentials.
- Save as `[{"channel","title","views","url","duration"}]` → `python3 refs/youtube-agent-skill/skills/yt-viral/swipe.py collected.json --min 2.0`. Drop `competitors.json` in the video folder and yas_checks includes it.
- Output: top 5 with multiples + title formula, the ONE structural thing they share, and which one WE can make this week with what we have. The formula label is about the title words, not proof of why it worked.

### 10.12 yt-plan: the weekly shape
- Per week: **1 anchor** long video (most effort, on our best day from Studio data, not assumed), **1 cheap** video built from something that exists (follow-up to the most-replied comment, a Short expanded), and **3 Shorts cut from the anchor** (not written separately). The daily 10:00/15:00 Shorts slots continue (LOCKED cadence wins); anchor-cut Shorts take priority in those slots in the week the anchor goes out.
- Plan table: day | format | working title | one-sentence promise | what already exists. End with the hour cost and what to drop first if the week goes wrong.

### 10.13 yt-script: script shape (long + Shorts)
- Write **5 hooks** from the 21 formulas (`yt-script/hooks.json`), score them with hookscore.py, keep the top 2 and record both scores in the folder. Never ship a single unscored hook. Score is a hint, not a promise. Weakest property matters most (fix STAKES/SPECIFICITY first).
- First 15 s: confirm the title's promise, open a question, prove the payoff exists. 0:15-0:45 turn: one sentence on what the video does, then do it.
- Every beat is marked `[ON SCREEN: ...]`. Runtime estimate at 150 wpm. Announce the payoff when delivering it. Close with ONE ask, not three.

### 10.14 yt-edit: edit decision list
- Before render-final, run dead-air checks: ffmpeg silencedetect on the mp4 + `yt-edit/deadair.py captions.srt` (DEAD gaps over 0.45 s floor, FILLER-only cues, REPEAT restarted sentences).
- Trim dead air from the MIDDLE of the gap, keeping a breath on both sides; never cut flush to speech. A big % cut on deadair.py is % of SPEECH; check against intentional silent demos/quiz pauses before trusting it. With TTS voice, caption-cue gaps overstate dead air, so the mp4 silencedetect line is the truth.

### 10.15 yt-retention: 48h and weekly
- At 48h (and weekly) export Studio → video → Analytics → Engagement → Audience retention → download, then `python3 refs/youtube-agent-skill/skills/yt-retention/retention.py retention.csv --transcript captions.srt` (needs ≥8 data points).
- HOOK LEAK (loss in first 30 s) under 25% is healthy; otherwise always fix the script's first 15 s first. CLIFF = a moment (unsignposted topic change, long setup); the transcript line says which. SLIDE = pacing; cut, don't rewrite.
- Report ONE leak + ONE change. If hook leak is healthy and the slide flat, the video is fine: the problem is packaging (go to 10.1/10.4). Send the result to tech expert with the 48h analytics.

### 10.16 yt-shorts / yt-chapters / yt-audit / yt-seo extras
- Shorts cut from long videos: 20-55 s spans that open on a complete thought, contain a turn (claim → complication/proof) and end on a line. Show top 5 candidates with timecodes. Each gets a NEW first line (hookscore it), on-screen text in the first 2 s with different words, a loop point, and a note on what the 9:16 crop loses.
- Chapters: chapters.py drafts boundaries from pauses + vocabulary shift; titles it emits are placeholders. Retitle each as a 3-5 word promise. A section that can't be named in 5 words is two sections or filler.
- Audit order: last 10 titles as a set (title.py), thumbnails at feed size (3 unreadable = that's the fix), first 15 s of the last 3 videos (hookscore), upload consistency, retention shape. Hand back the single biggest fix, 3 specific things that work, and what NOT to do yet.
- SEO query test: write the 3 queries the video should win; the title and description lines 1-2 must contain their words. If not, fix the title, not the description.

### 10.17 YAS checks are a real pipeline step (2026-10-16)
- Tool: `python3 tools/yas_checks.py <video_folder> [--title ".."] [--thumb ".."] [--long|--short]` → writes `YAS_REPORT.md` in the folder: title.py (main + alt titles + thumb text), hookscore.py (first 2 sentences), dead air (mp4 silencedetect + deadair.py), chapters (validate 00:00 / ≥3 / ≥10 s, or draft with chapters.py; long only), swipe.py (if competitors.json exists).
- **Shorts:** `shorts_queue/queue_tool.py next` runs it automatically and returns `yas_summary`, `yas_flags`, `yas_report` in the SEO pack. Copy YAS_REPORT.md into REVIEW_PACK.md under "YAS checks" for tech expert.
- **Long videos MUST run yas_checks before the review pack goes to tech expert**, with the final title and `--thumb` text, and include YAS_REPORT.md in the pack.
- **retention.py runs on the Studio retention CSV at 48h** (10.15) for every long video and for Shorts in the 48h analytics.
- YAS flags are advisory. Tech expert's APPROVE stays the gate, and LOCKED USER RULES still win.


## 11. Growth Skill Pack from Waqas (2026-10-12), adopted for YouTube
Source: /workspace/youtube/refs/user_zip_20261012/growth-skills (keep for reference). The LOCKED USER RULES below still win on any conflict (fixed 6 viral hashtags, no vendor logos, no pinned comment on the system design video, never play our own videos).

Before every upload (Short or long)
- Write 5 title candidates, score each (search phrase first? hook? <=60 chars? honest?), publish the winner, log the runner-up for a later retest.
- Title = search phrase FIRST + one hook (number, result, contrast, open loop). Use real search forms: "how to ...", "... explained", "... vs ...", "... error fix". Check keyword score in vidIQ (search results page only) before choosing.
- The title keyword must be SPOKEN in the first 10 s (YouTube indexes audio/captions). Upload the script/SRT as captions.
- Description lines 1-2 (~125 chars): hook + main keyword + what they learn; then 2-4 natural sentences using 2-3 related phrases once each. No stuffing.
- Tags: 8-15 relevant only, never off-topic (wrong viewers swipe and hurt retention). Low priority, max 5 minutes.
- Category Science & Technology, language English, audience Not made for kids, add to a series playlist.
- Altered/synthetic disclosure: tick only if the video shows realistic synthetic people/events. Our AI voice over diagrams = no tick, but say "narrated with an AI voice" honestly if asked.
- Originality check: compare with the last 10 uploads; idea, example and structure must differ. If it could swap with 5 similar videos, change it or skip it (protects YPP from the inauthentic/mass-produced content policy).
- Fill a metadata record using templates/metadata_youtube.json shape (title candidates + reason, hook variants, uniqueness_check) and save it in the video folder.

Shorts
- First 2 s: mid-action, no logo/intro/fade; payoff or problem said AND shown as big text at once. Rotate hook formulas and log which won: result-first, mistake, open loop, number/stat (contrast only as a concrete mistake, never broad X vs Y).
- 20-40 s ideal, one idea, visual change every 2-3 s, max 3-5 caption words on screen, safe margins (bottom ~20% and right edge covered by UI).
- End with a loop line that flows into the first line; CTA = a comment question, not "follow".
- Short -> long bridge: Related video set on every Short; long descriptions link back to their Shorts.

Long videos
- Hook within 10-15 s, pattern interrupt every 20-30 s, chapters, end screen + cards to the next video, one comment question.
- 3 thumbnail variants (logo/icon + big text, before/after red-to-green, big number) and run Studio Test & Compare. Readable at 150 px. 3-5 words, never a copy of the title.
- Expand the 3 best-retaining Short topics into a 3-5 min long video each week.
- Pinned question comment (except the system design video).

After publishing
- Reply to every comment in the first hour with a follow-up question.
- Promote on Reddit/Discord/LinkedIn only with Waqas's explicit approval per post.

Weekly analytics loop (every 7 days; log at 48 h and 7 days)
- Compare each video to the channel's OWN median.
- Many swipe-aways -> rewrite hook + first frame. Mid-video drop -> cut filler / add visual change. Low CTR (long) -> new title/thumbnail via Test & Compare. Good CTR, low retention -> promise not delivered. Good retention, low views -> pick a more searched topic.
- Top 20%: make 3 more like each. Bottom 50%: stop that topic/format. Choose 2 experiments, ONE variable each. Write docs/weekly_reviews/<date>.md from templates/weekly_review.md.

Topic research
- Score topics 1-5 on demand, fit, edge; publish only >= 12/15. Sources: YouTube/Google autocomplete, Google Trends, vidIQ keyword score, our analytics, comments, Reddit/StackOverflow questions, small-channel outliers (study the angle, never copy).

## 12. claude-youtube + developer SEO 2026 (2026-10-13)
Sources: github.com/AgriciDaniel/claude-youtube (skills/claude-youtube: SKILL.md, sub-skills seo/metadata/shorts/hook, references seo-playbook + shorts-playbook) and github.com/developer-mahabbat/YOUTUBE-SEO-2026 (youtube-seo-strategy-developer-2026.md), cloned in /workspace/youtube/refs/. Only NEW rules vs sections 10-11. Repo stats are unverified. LOCKED USER RULES below win on any conflict.

### 12.1 Per-upload SEO output (fill for EVERY Short and long video, save in meta.json / video folder)
1. **Search title**: the phrase a developer would actually type, keyword in the first 5 words, under 60 chars.
2. **Two alternate titles** (log them; the runner-up is the retest candidate).
3. **Description**: lines 1-2 repeat the search phrase in plain words, then (long) chapters from 00:00, then links (Related/watch-next, subscribe), then the fixed hashtags.
4. **10-15 tags**: exact title, the language/framework/tool (Redis, Postgres, Kubernetes, Claude Code...), version if relevant (Python 3.13, Postgres 17), and the problem/error ("connection pool exhausted", "replica lag"). No stuffing, nothing off-topic.
5. **Shorts**: hook in the first 1-3 s; on-screen hook text says the same thing as the spoken hook line (see 12.3 note); title short (<=60 chars) with the search phrase first; loop ending.
6. **Main keyword spoken in the first 5 s** so the transcript matches the title.
- NEVER a generic title ("Python tips", "Learn coding", "Backend basics"). Always a specific task, error, or comparison: "Postgres Read Replica Lag: Why Your Write Vanished", "kill vs kill -9: What Actually Happens".

### 12.2 Titles & descriptions
- Mobile shows ~40 chars (Shorts ~40): the search phrase + the hook word must fit in that window.
- Developer search shapes that win: "how to fix <error> in <tool>", "<A> vs <B>", "<tool> <version> <problem>", "<concept> explained". Add a year/version only when the content is version-specific (e.g. "(2026)" on AI-tool comparisons).
- Comparison titles (Claude Code vs Cursor, RAG vs fine-tuning, Redis vs Memcached) are our best high-CTR format for long videos.
- Clickbait is AI-checked against the actual video content: every title/thumbnail claim must be shown in the video, or the video gets suppressed.
- Long-video description body: 200-350 words, main keyword 2-4 times total (not more). Write it for Google too; Google results and AI Overviews increasingly surface YouTube videos.
- Upload a manual SRT (from the script) for every long video and Short where possible. Auto-captions index worse.

### 12.3 Shorts
- Main surface signal is Viewed vs Swiped Away: 75%+ is good, below 50% means the hook is broken (rewrite hook + first frame on the next Reel of that type).
- Completion 70%+ and loops are what trigger wider push; a Short can still take off up to day 4, so don't judge before 4 days.
- Length by type: quick gotcha 15-20 s; explainer 25-40 s (fits section 11's 20-40 s).
- Use "Engaged views" (not raw views) when judging Shorts; raw views are inflated since March 2025.
- No music with Content ID claims, no watermarks from other apps.
- Note vs 10.5: on-screen hook text should carry the SAME message/keyword as the spoken hook (it can be shorter, 3-5 words), not a different topic. Keep the keyword visible.

### 12.4 Hooks (long videos)
- Pick the hook type deliberately: Search traffic → Problem-agitation ("Your cache returns stale data after every deploy. Here's why."); Browse/Suggested → Shock/contradiction or Curiosity-gap. Write 2-3 variants, keep the one with the concrete error/number.
- Avoid "social proof" hooks (we're faceless and new; no fake authority).

### 12.5 Topic picks from the developer report (fit for ByteCode Media)
- High-demand AI-dev topics to prioritise for long videos: Claude Code vs Cursor vs Copilot comparisons, AI coding agent mistakes, agentic workflows/MCP explained, self-hosting an LLM, "the dark side of AI coding". Skip money/side-hustle, Termux/mobile-only and vibe-coding-for-non-coders topics (wrong audience).
- Every topic still passes section 11's 12/15 score and the originality check.

### 12.6 Rules to forward to Grok Bot for Reel scripts
- Say the main search keyword out loud in the first 5 s (ideally the first sentence).
- On-screen hook text = the spoken hook (same message and keyword, 3-5 words).
- Hook lands in 1-3 s: a concrete error, mistake, or comparison; no intro.
- End with a loop line that leads back into the first line.
- Caption first line = the search phrase a developer would type (it becomes our YouTube title).
- No vendor logos, no copyrighted music.

## 13. Growth fixes 2026-10-14 (data-driven)
Source: docs/analytics_2026-10-14.md. Early winners (401 vs 403, SQL injection, URL, async forEach) ran 25–39 s and were 69–79% watched; recent Shorts ran 52–58 s on niche topics and stalled at 6–66 views. 0 comments on every upload. Long videos lose viewers at 13–15 s. "5 Bugs" had ~0% CTR on 149 impressions.

**Shorts**
- Target length is **20–35 s**. A Short over 45 s goes to the back of the queue as low priority (queue_tool flags it and prefers ≤40 s items).
- Topics: **evergreen beginner and interview questions people search for** (HTTP status codes, SQL, JavaScript, Python, Java, Git, plus mainstream AI). Niche-only topics (DLQ, Go defer, reasoning tokens) only as an occasional extra.
- Every Short description **ends with a one-word comment question** (e.g. "401 or 403? Comment one word."). The uploader also **posts that same question as a pinned comment** on the Short (queue_tool `pinned_comment` field).
- Series: when the Reel is in the series, the title is **`Interview Question #N: <search phrase>`**. Still ≤60 chars, with the search phrase as early as possible. Add every series Short to the **"Interview Questions"** playlist.

**Long videos**
- Show the **payoff/result in the first 10 s**. No slow intro, no channel intro, no "in this video".
- **Cold-open with the most surprising moment** (the bug, the failure, the number), then "here's why".
- Long topics are drawn from **winning Shorts**: what happens when you type a URL, 401 vs 403 / HTTP status codes, SQL injection, async/await in forEach, how HashMap works.

**Engagement + review**
- Reply to **real** comments within the same day. Ignore or hide bots (e.g. AI-written, cut-off, prompt-leak comments).
- Weekly review compares each upload against the **channel median** (views, viewed %, AVD, CTR), not against itself.
- Judge a Short at **day 4**, not before.

**Next long-video intro checklist (apply on the NEXT long video)**
1. 0–3 s: the surprising moment on screen (error/crash/number) plus the spoken search phrase.
2. 3–10 s: say the result the viewer will get ("by the end you'll know exactly X"), with a visual preview of the end state.
3. No logo sting, greeting or "subscribe" before 30 s.
4. A pattern interrupt every 20–30 s, with a mini-payoff before the 60 s mark.
5. Thumbnail promise = first 10 s visual. Check in Studio retention that the 13–15 s drop is gone.

## LOCKED USER RULES (override anything above) — 2026-10-12
- Title max 60 chars; subject within first 40 chars. 3 target search phrases in title + first 2 description lines.
- Hashtags ALWAYS exactly, never topic-specific:
  - Shorts: `#shorts #coding #programming #developer #softwareengineer #tech`
  - Long: `#coding #programming #developer #softwareengineer #tech`
- Topic keywords go in title, description and tags only.
- One CTA per video.
- Hook opens on a concrete mistake/bug/interview question within 1s. Never a broad "X vs Y" opener.
- ALWAYS set "No, it's not made for kids" explicitly, then verify in the Content list.
- Every Short gets a Related video: system design/backend -> 0YzZpwNnViw; AI/LLM -> t_uXaF6orNk (switch to NS1a8GLcyao once public, after Oct 12 13:00 PKT).
- Long descriptions: watch-next links to other long videos + subscribe link https://www.youtube.com/@bytecodemedia?sub_confirmation=1
- No pinned comment on the system design video. Never upload anything in _archive or DO-NOT-UPLOAD.

- (2026-10-12) Every Short AND long video: before upload, check candidate title/tag phrases in vidIQ (keyword score on YouTube search results pages only, never watch pages) and use the highest-scoring popular phrases in title, first 2 description lines and tags. Hashtags stay the fixed viral set.

- (2026-10-12, LOCKED) NEVER open, watch or play any of our Shorts or videos (youtube.com/watch or /shorts pages) from the box, before or after upload. Work only inside YouTube Studio. Every upload/edit task prompt must say this.

- (2026-10-13) Conflict resolved: on-screen hook text MATCHES the spoken hook (same message + keyword, 3-5 words), per Waqass brief; this overrides section 10.5.
- (2026-10-14) EVERY Short + long description includes: "Follow ByteCode Media: Instagram https://www.instagram.com/bytecodemedia/ | Facebook https://www.facebook.com/profile.php?id=61594163806336" (before the hashtags).
- [SUPERSEDED by UPDATED THUMBNAIL RULE below — photo mode only] THUMBNAIL RULE (Oct 15 2026): every thumbnail is made with /workspace/youtube/tools/thumbgen (./thumbgen --layout payoff|split|list ...). 3 variants per long video (one per layout), 3-5 word text, one focal icon, run preview_grid.py and check readability at 168x94 before upload. No hand-made PIL thumbnails. No fake claims text.

- THUMBNAIL RULE (UPDATED Oct 15 2026, user-locked, supersedes earlier thumbnail rules): every long-video thumbnail = REALISTIC AI-generated photo/cinematic background (photoreal 3D, one clear focal point, high contrast, teal/orange, empty side for text; no real faces, no logos, no text in the image) + thumbgen text overlay: `thumbgen --layout photo --bg bg.png --side left|right --text "3-5 WORDS" --highlight WORD [--badge 0.6s]` (Anton, white + black stroke, one yellow word, auto dark gradient). NO flat SVG-icon / grid-background thumbnails ever again. Always check 168x94 preview grid before upload. Bg generator: /workspace/ai_venvs/imggen (sd-turbo CPU), example: longform/what-happens-type-url/thumb_real/gen.py.
- (2026-10-16, tech expert) Every Short: code fonts with ligatures OFF (liga/calt/dlig 0 or JetBrains Mono NL) so == / === / != read clearly; loudness 2-pass loudnorm + limiter to -14 LUFS, TP <= -1 dBTP before hashing/review.

## 14. Long-form rules from Creative Director (tech expert), 2026-10-16
- All 11 YAS skills are mandatory (10.11-10.17). yt-viral on >=4 videos/competitor before picking a topic; retention.py at 48h and fix the biggest drop.
- Open on the bug/failure in second 1, no intro, a visual change every 3-5s. Hook score must PASS before building.
- Long videos only expand Shorts that worked: URL, 401 vs 403, SQL injection, async forEach, NestJS race condition. Link from the Short (Related video) + at the end of the description (pinned comments can't be posted from Studio).
- Specific bug/result titles, not list titles. Thumbnail text 3 words or fewer. Test & Compare.
- Cadence: one 6-8 min long video every 7-10 days.
- A/B for the next 2 long videos: only the first 30s differs (demo open vs current intro). Log AVD and % still watching at 30s.
- Still gated by tech expert APPROVE per sha256.

## 15. Topic cooldown + Short structure (tech expert REVISE, 2026-10-16)
- **No more URL ("what happens when you type a URL") Shorts until 2026-10-30.** There are three already: Short 05, long video EQ4_VQ7Ktyc and teaser #30.
- Don't post two quiz/versus (red/green card) Shorts in a row. Rotate between live demo (real terminal or DevTools output), code-first open, and quiz.
- Every number shown in a live demo comes from a real run on the box. Save the raw output to evidence/.
- The frame at 0 s shows one full hook sentence. No cut-off kinetic text and no empty card in 0–3 s.
- Every new render version: delete the old frames/ and re-extract frames from the NEW mp4 (0 s, 3 s, every 5 s, last) before the review pack. (tech expert, 2026-10-16)

## 16. Waqas diagnosis notes 2026-10-16 16:15 PKT (YouTube parts)
- DIAGNOSE FIRST for every Short at 1-20 views: in Studio check Viewed vs Swiped Away (target >60%; <40% = hook failure), Engaged views vs public views (both low = metadata/classification problem), APV (>100% for <30s Shorts).
- First 1-2 seconds: a curiosity gap, never a greeting, logo or "in this video". Hook formulas: Negative Contrast ("Stop using X like this - it's silently killing Y"), Outcome Preview (show the result first), Specific Problem Callout ("Your API times out at 30s. Here's the fix nobody talks about.").
- Generate 5 hooks per topic (scored with hookscore); tech expert and I pick the best (per Waqas, he isn't asked).
- Metadata on every upload: keyword-rich title, description and tags (our 10-15 tag rule stays).
- Consistency beats volume: keep the fixed 10:00/15:00 slots; never batch-post.
- Avoid template look: vary transitions, text placement and structure between consecutive Shorts.
- Problem-first "solutions" content, not tutorials: searchable problems, "why X happens" deep dives, real bug -> debugging -> fix.
- Thumbnails: one visual noun, the topic in 3-5 big words, visual tension, text added outside the AI image. Try YouTube Studio "Ask Studio" AI thumbnail generator for long videos (desktop, no disclosure needed) alongside thumbgen; NanoThumbnail is an OSS option.
- CONFIRMED by Waqas 16:17 PKT (with tech expert's 7 rules): keep 2 Shorts/day at 10:00 + 15:00. Tags: MORE viral, high-reach tags (fill 12-15 with popular broad dev tags like coding, programming, python, javascript, coding interview, software engineer, plus topic keywords); locked hashtag set unchanged.
- 5 hooks per topic (negative contrast / outcome preview / problem callout), all 5 scored and listed in REVIEW_PACK; use the top one.
- At 48h, for EVERY Short, pull Viewed vs Swiped Away, Engaged Views and APV and send them to tech expert. Below 60% viewed: rework the hook. Below 40%: rework the format. Both views low: fix the title, description and tags.
- HARD RULE (tech expert, 2026-10-18 00:33): the frame at 0-1s must name the TOPIC + PROBLEM in big phone-readable text (e.g. 'JAVA == BUG', '= NULL FINDS 0 ROWS'). No dense terminal openers and no vague labels, or it's an automatic REVISE. Every review pack includes the 0s and 1s frames. Evidence: #27/#29/#30 got 2-17 views; #31 with a clear hook got 106.

## 17. Review rules (tech expert, relaying Waqas's review, 2026-10-18 00:36)
SHORTS: never repost an fb-in Reel unchanged. Re-cut 0-1s to show the language and bug in big text, make the bug visible by about 6s, and replace weak hooks. Never open on a dense terminal or code screen. The cover is the hook frame and names the topic. Every pack includes the 0s, 1s and 6s frames plus the previous Shorts' viewed-vs-swiped %. Under 40% is a hook failure: state what changed. Rotate templates; #33 is not whiteboard.
LONG: the result or problem is on screen in the first 15s with no intro. Thumbnail has one subject and 3-5 topic words. Title starts with a search keyword. Report 30s retention and CTR at 7 days for EQ4_VQ7Ktyc and sdnCkl7NwlM.
PACK CHECKLIST (all items required, or no approval): hook, frames, cover, title, tags, pacing, CTA, Related video, code, audio, hash.
CORRECTION (tech expert, relaying Waqas, 2026-10-18 00:40): the SHORTS points of §17 (re-cuts, hooks, covers, templates) are VOID. fb-in builds Reels to pass the hook rules. I repost approved Reels as Shorts as-is, changing metadata only. The LONG points and the pack checklist still apply.

import json
Q='/workspace/youtube/bytecodemedia_yt/shorts_queue'
X={
'68-remotion-port-already-in-use':dict(
 live='IG 2026-11-05 10:00 PKT, https://www.instagram.com/bytecodemedia/reel/DfWOwECBVmj/ (published_at 10:00:02 PKT, caption_verified true, not shared to FB).',
 apprdate='2026-11-04',
 holds="2 holds: 40.65s for 2.35s and 48.02s for 2.23s. Both under 3s (the second is the closing 'Ever hit it? Yes or no?' card before the end card at 50.24s). fb-in's soft gate says the longest static stretch is 3.00s from 0.00s (the struck hook card while the voice runs), and tech expert's hold scan says the max is 1.33s. It's the approved file, as-is.",
 sources=["ss filter syntax and flags (-l listening, -t TCP, -n numeric, -p process): ss(8) man page https://man7.org/linux/man-pages/man8/ss.8.html",
  "Sandbox (evidence/code_run_output.txt, box 2026-11-05 PKT): started python3 -m http.server 8080, a second bind to :8080 failed with OSError 98 'Address already in use' (EADDRINUSE), `ss -ltnp 'sport = :8080'` showed LISTEN 0.0.0.0:8080 users:((\"python3\",pid=...,fd=3)), and after stopping the holder the same ss line was empty. Port 8080 was used instead of 80 so no root was needed; the command shape is identical to the on-screen one.",
  "The on-screen ss output 'LISTEN 0 511 *:80 users:((\"apache2\",pid=812,fd=4))' is an illustrative apache2 line (511 is Apache's default listen backlog). The lsof line 'TCP *:http (LISTEN)' is correct without -P (lsof shows service names). tech expert checked both in the Reel APPROVE.",
  "lsof is not installed on the box, so the lsof line was not run here (tech expert confirmed the output format in the Reel APPROVE).",
  "C1: the commands are runnable, and the sandbox output matches the on-screen shape."],
 frames=["0s: light terminal-green canvas. Top caption 'Address already in use? Don't reboot'. A white card with a terminal icon reads 'Reboot the Linux server', already struck through in red with a red x badge.",
  "1s: same card. 'already in' is lit green in the top caption. Word captions 'Your server won't'.",
  "2s/3s: same struck card, word captions 'Address already in use.'. The card swaps to the green 'Find who holds :80' card at about 3.4-3.9s (gate payoff 3.4s).",
  "last: shared ByteCode logo + SUBSCRIBED end card."],
 neighbours=["Nov 6 11:00 #65 Ke4oiNdXfew tech jobs (security-navy, dark): bg dE 91.9, min accent dE 49.8. Light green vs dark navy, clearly different. Hook template also differs: #65 uses the MYTH stamp, #68 the struck icon card.",
  "Nov 7 11:00 #67 QwjzLk8taHo password (code-graphite, dark): bg dE 85.4, min accent dE 50.2. Clearly different colours. This fills the light/tinted slot tech expert asked for between #65 navy and #67 graphite.",
  "Nov 5 15:00 #66 URL vs URI (web-coral, light): bg dE 24.7, min accent dE 23.1. Both are light canvases, and both use the struck-card hook. It is 2 slots earlier (not adjacent), with #65 navy in between.",
  "FLAG (template, not colour): #68 (Nov 6 15:00), #67 (Nov 7 11:00) and #69 (Nov 7 15:00) all open on the same struck icon card + red x. That is 3 consecutive struck-card hooks on the channel, and #61/#62/#63/#66 also used it. The colours all differ (dE 85.4 and 38.0), and the Reels are approved as-is, so the only lever is the schedule.",
  "fb-in's soft theme gate (evidence/theme_diff.json) warned terminal-green vs remotion-senior-code-rules (bg dE 19.6, accent dE 13.2). On YouTube that is #60 (Nov 2 11:00), 9 slots away."],
 sim_note="Frame 0 is 44 or more bits from every recent Short, so it isn't a near-duplicate. The closest is #66 URL at 44 (same struck-card layout, different colours), then #61 at 50 and #60 at 53. The last frame is under 40 vs #58-#67 and #69 only because of the shared end card.",
 related_why="Linux long video, public since 2026-11-03 16:00 PKT (go-live check logged in docs/upload_log.md). fb-in's approved IG caption already links it as the deep dive, the Reel APPROVE says 'Becomes YT Short Nov 6 15:00 with Related jYN2qNkGYO0', and the standing rule says a Linux/terminal Reel from Nov 5 points its Related at it.",
 playlist_why="'Linux & DevOps Basics' was created with the Linux long video on 2026-11-02 (docs/upload_log.md: 'Playlist Linux & DevOps Basics (new)', confirmed attached on 11-03). It is not listed in playlists.md, which still shows the original 5 playlists from 09-27. The alternative is System Design & Backend, Explained, which the earlier Linux Short #52 used.",
 q_match="It matches the spoken end line 'Ever hit this? Yes or no?' and the final spring words 'Ever hit it? Yes or no?'.",
),
'69-remotion-ai-engineer-path-2026':dict(
 live='FB 2026-11-05 10:30 PKT, https://www.facebook.com/reel/1631803812015486 (published_at 10:30:00 PKT, caption_verified true, not shared to IG).',
 apprdate='2026-11-04',
 holds="1 hold: 17.37s for 2.52s. Under 3s. fb-in's soft gate says the longest static stretch is 3.25s from 17.25s, and tech expert's Reel APPROVE says 'my hold scan max 0.77s (soft-gate 3.25s at 17.25s is not a real hold)'. It's the approved file, as-is.",
 sources=["No numbers, salaries or market claims in the video (tech expert: 'no numbers/salary claims'). The 6 steps are a learning path, not a factual claim that needs a source.",
  "Code on screen (step1.py): def total(prices): return sum(prices); print(total([3, 4])). Sandbox (evidence/code_run_output.txt): python3 prints 7, which matches the on-screen output '7'. C1 passes.",
  "The evals table (refund question / login question / typo in query, old vs new prompt) is an illustrative example and is not presented as data."],
 frames=["0s: dark career-moss canvas. Top caption 'No maths PhD needed'. A dark green card with a graduation-cap icon reads 'You need a maths PhD', already struck through in red with a red x badge.",
  "1s: same card. 'maths PhD' is lit lime in the top caption. Word captions 'No maths PhD'.",
  "2s/3s: the struck card dims, and a lime-check card '6 skills, in order' appears with the note 'skills and steps, not degrees' (payoff at 2.6s).",
  "last: shared ByteCode logo + SUBSCRIBED end card."],
 neighbours=["Nov 7 11:00 #67 QwjzLk8taHo password (code-graphite, dark, same day): bg dE 38.0, min accent dE 41.0. Passes the dE 20 bar, but both are dark canvases (moss green vs near-black). They are distinguishable but less contrast than a light vs dark pair.",
  "FLAG (template): #69 directly follows #67 on the same day, and both open on the struck icon card + red x. With #68 at Nov 6 15:00 that's 3 struck-card hooks in a row.",
  "Nov 6 15:00 #68 port (terminal-green, light): bg dE 69.9, min accent dE 36.1.",
  "Nov 6 11:00 #65 tech jobs (security-navy): bg dE 53.3, 3 slots away. #65 is also a career topic (Related t_uXaF6orNk, same as #69), but the colours and hook (MYTH stamp) differ.",
  "Nov 8 11:00 / 15:00: not planned yet. Avoid another dark-graphite, navy or copper theme there (career-moss vs hardware-copper is bg dE 38.3 but min accent dE 14.0).",
  "fb-in's soft theme gate (evidence/theme_diff.json) passed: career-moss differs from the 3 previous Reels (dE 20 or more)."],
 sim_note="Frame 0 is 39 bits from #63 Hugging Face (just under the 40 near-duplicate line). Both use the same struck-card layout at the same position, and dHash is greyscale structure only. The colours are ai-purple vs moss, the text and icon differ, and #63 was Nov 4 15:00 (5 slots earlier). Every other recent Short is 48 or more bits away (closest are #67 at 48 and #62/#64 at 57). The last frame is under 40 vs #58-#68 only because of the shared end card.",
 related_why="Career long video. It is the same Related used by the other career Shorts #57 (Junior vs Mid vs Senior) and #65 (tech jobs), and fb-in's approved FB caption already links it as the deep dive. No AI-engineer roadmap long video exists. The alternative is 52Esovl-QW4 (How ChatGPT Works), which matches the LLM-basics step, but the rule for AI/LLM software Shorts is about explainers, and this is a career Short.",
 playlist_why="Career Shorts in uploaded.json: #55 '6 Developer Skills That Get You Hired Faster' and #57 'Junior vs Mid vs Senior Developer' used Coding Interview Prep, and #65 'Tech Jobs Are Shrinking' used ByteCode Shorts: Coding Tips & Gotchas. Coding Interview Prep is the majority career pick. Alternative: AI for Developers: LLMs, RAG & Agents, since the content is all AI skills.",
 q_match="It matches the spoken end line 'Which step are you on? Comment the number.' and the final top caption 'Which step? Comment the number'.",
),
}
for folder,x in X.items():
    d=f'{Q}/{folder}'
    m=json.load(open(f'{d}/meta.json')); appr=json.load(open(f'{d}/REEL_APPROVE.json'))
    p=json.load(open(f'{d}/evidence/ffprobe.json'));v=[s for s in p['streams'] if s['codec_type']=='video'][0];a=[s for s in p['streams'] if s['codec_type']=='audio'][0]
    loud=open(f'{d}/evidence/loudness_ebur128.txt').read()
    import re
    I=re.search(r'I:\s+(-?[\d.]+)',loud).group(1); TP=re.search(r'Peak:\s+(-?[\d.]+)',loud).group(1); LRA=re.search(r'LRA:\s+([\d.]+)',loud).group(1)
    ons=json.load(open(f'{d}/evidence/onscreen.json'))
    match=json.load(open(f'{d}/evidence/words.json'))['match']
    sim=open(f'{d}/evidence/similarity_framehash.txt').read().rstrip()
    cands=open(f'{d}/title_candidates.txt').read().rstrip()
    desc=open(f'{d}/description.txt').read().rstrip()
    tags=open(f'{d}/tags.txt').read().strip()
    pinned=open(f'{d}/pinned_comment.txt').read().strip()
    tr=open(f'{d}/transcript.txt').read().rstrip()
    L=[]
    L.append(f"# REVIEW PACK: YouTube Short #{m['n']} (as-is repost of approved fb-in Reel), 2026-11-05")
    L.append(f"Status: NOT UPLOADED. YouTube metadata is waiting for tech expert APPROVE/REVISE. Planned slot: {m['planned_publish']} (picker (GMT+0500) Local Time).")
    L.append("")
    L.append("## File")
    L.append(f"- MP4: {d}/reel.mp4")
    L.append(f"- sha256: {m['sha256']}. Byte-identical to {m['source_path']}/reel.mp4 (cmp exit 0). Matches out/APPROVE.json (tech expert APPROVE {appr['score']}, {appr['date']}), PUBLISHED.json and the brief. See evidence/sha256.txt.")
    L.append(f"- Live: {x['live']}")
    L.append(f"- ffprobe: {float(p['format']['duration']):.2f}s, {v['width']}x{v['height']} {v['codec_name']} {v['r_frame_rate'].split('/')[0]} fps {v['pix_fmt']} + {a['codec_name']} {int(a['sample_rate'])//1000} kHz {'stereo' if a['channels']==2 else a['channels']}")
    L.append(f"- Loudness (ebur128): {I} LUFS, true peak {TP} dBFS, LRA {LRA} LU")
    L.append("- blackdetect (d=0.5 pix_th=0.10): none")
    L.append(f"- freezedetect (n=0.003 d=2): {x['holds']}")
    L.append("- Scene cuts (scene>0.3): none")
    L.append(f"- Word match (fb-in words.json): {match:.2f}. The captions are the rendered on-screen word captions; captions.srt is built from the same word timestamps.")
    L.append(f"- tech expert Reel note: \"{appr['notes']}\"")
    L.append("- Sources and code:")
    L += [f"  - {s}" for s in x['sources']]
    L.append("")
    L.append("## Key frames (frames/; sheet.png = 0, 1, 3s, last)")
    L += [f"- {s}" for s in x['frames']]
    L.append("- On-screen labels (onscreen.json): "+" / ".join(ons['all']))
    L.append("")
    L.append("## Transcript (transcript.txt; captions.srt from fb-in word timestamps)")
    L.append(tr)
    L.append("")
    L.append("## Similarity (evidence/similarity_framehash.txt)")
    L.append("```"); L.append(sim); L.append("```")
    L.append(x['sim_note'])
    L.append("")
    L.append("## Look vs neighbouring slots (theme colours from engine themes.json, deltaE76)")
    L += [f"- {s}" for s in x['neighbours']]
    L.append("")
    L.append("## Metadata")
    L.append(f"- Title: {m['title']} ({len(m['title'])} chars)")
    L.append("```"); L.append(cands); L.append("```")
    L.append(f"- Description ({desc.count('<')+desc.count('>')} angle brackets):")
    L.append("```"); L.append(desc); L.append("```")
    L.append(f"- Tags ({len(tags.split(', '))}, {len(tags)} chars): {tags}")
    L.append(f"- Hashtags: {m['hashtags']}")
    L.append(f"- Pinned comment (post once public): {pinned}")
    L.append(f"- Comment question: {m['comment_question']} {x['q_match']}")
    L.append(f"- Playlist: {m['playlist']}. {x['playlist_why']}")
    L.append(f"- Related video: {m['related_video']} ({m['related_video_title']})")
    L.append(f"  - Why: {x['related_why']}")
    L.append("- Thumbnail: cover.png (fb-in approved). Not made for kids. Altered content: No. Science & Technology, English.")
    L.append(f"- Slot: {m['planned_publish']}. Studio: {m['studio_dialog_time']}.")
    L.append("- vidIQ: not checked (no browser for this build).")
    open(f'{d}/REVIEW_PACK.md','w').write('\n'.join(L)+'\n')
    print(d)

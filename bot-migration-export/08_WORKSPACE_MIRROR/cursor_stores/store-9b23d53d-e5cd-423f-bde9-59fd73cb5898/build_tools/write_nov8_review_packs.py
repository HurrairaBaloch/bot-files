from pathlib import Path
import json,hashlib,ast,re,subprocess
root=Path('/workspace/instagram/reels')
for slug,rank,slot,title in [('one-language-deeply',31,'10:00','Why learning one language deeply beats learning five'),('is-java-dead',28,'10:30','Is Java dead? Where Java still runs the world')]:
 p=root/('remotion-'+slug);o=p/'out';pr=json.load(open(p/'work/props.json'));gate=json.load(open(o/'gates.json'));soft=json.load(open(o/'soft_gates.json'));probe=json.load(open(o/'ffprobe.json'));de=json.load(open(o/'deltaE_values.json'));audio=ast.literal_eval((o/'audio_normalization.log').read_text().split('FINAL LOUDNORM: ')[1].splitlines()[0]);sha=hashlib.sha256((o/'reel.mp4').read_bytes()).hexdigest();(o/'sha256.txt').write_text(sha+'  reel.mp4\n')
 rows='\n'.join(f"| {x['other']} | {x['bg_dE']:.2f} | {x['primary_accent_dE']:.2f} | {x['secondary_accent_dE']:.2f} |" for x in de['comparisons'])
 warn=[k for k,v in soft.items() if not v['pass']];fps=next(s['r_frame_rate'] for s in probe['streams'] if s['codec_type']=='video');hold=soft['soft_max_hold_3s']['info'];cap=json.load(open(o/'caption_bounds.json'))
 reason='Quiz avoids both possible #70 formats (whiteboard/split) and #71 editor; FB uses terminal, so the two Reels differ.' if rank==31 else 'Terminal avoids both possible #70 formats (whiteboard/split) and #71 editor; IG uses quiz, so the two Reels differ.'
 sources='' if rank==31 else '\n## Fact checks\nJava is #3 in the November 2026 TIOBE index, read live during this build: https://www.tiobe.com/tiobe-index/ . Explicitly popularity, not job openings. Android Java support with Kotlin-first caveat; Spring Java backends; Deutsche Bank Java/Spring listing; Minecraft Java Edition distinguished from other editions. Full URLs and caveats: '+str(o/'SOURCES.md')+'. Actual displayed cat commands executed: '+str(o/'sandbox_output.txt')+'.\n'
 text=f'''# Nov 8 review pack — #{rank}: {title}
Schedule: 2026-11-08 {slot} PKT, {'Instagram' if rank==31 else 'Facebook'} @bytecodemedia. One Reel per platform; no extra 14:00 slot.
Status: AWAITING TECH EXPERT VIDEO APPROVAL. Topic approval is not mp4 approval. Nothing published or marked prebuilt-ready.

MP4: {o/'reel.mp4'}
SHA256: {sha}
Format: {pr['formatId']}. {reason}
Theme: {pr['theme']['id']}; bg {pr['theme']['bgBase']}; accent {pr['theme']['accent']}; accent2 {pr['theme']['accent2']}.
Custom cover: {o/'cover.png'}
180px frame-0 comparison: {o/'frame0_comparison_180.png'}
The left image is a same-topic old-template reference generated only for comparison, not an old published Reel and not a proposed upload. The right image is the actual final mp4 frame 0. Both were visually inspected at 180px.
Review sheet: {o/'review_sheet.png'}

## Caption
{o.joinpath('caption_seo.txt').read_text().strip()}

## QC
- {float(probe['format']['duration']):.2f}s; 1080x1920; {fps} fps; Inter; af_heart 0.85; H.264/AAC.
- Loudness {audio['after_I']:.2f} LUFS; true peak {audio['after_TP']:.2f} dBTP.
- Hard gates: {sum(v['pass'] for v in gate.values())}/{len(gate)} PASS. Details: {o/'gates.json'}.
- {hold}. Empty-frame, frame-0/payoff, spelling, hook, safe-box and end-card gates passed.
- Safe area: max outside pixels 0. Caption top min y={cap['top_min_y']}; bottom max y={cap['bottom_max_y']}. {gate['bottom_caption_no_unspoken_preview']['info']}
- Safe overlay: {o/'safe_zone_overlay.png'}; animated logo/subscribe end card: {o/'end_card.png'}.
- Code/command font >=49px in FB; IG has no code. Native bottom captions and custom dynamic top captions hide unspoken words (frame-0 title exception).
- Custom motions: {', '.join(json.load(open(o/'custom_motion_audit.json'))['custom_motion_kinds'])}.
- Legacy soft warnings: {', '.join(warn)}. These inspect native blocks/motions metadata, whereas this requested redesign uses Nov8Production.tsx. Custom motion audit is supplied; warnings are not hidden or treated as file approval.
- Hook alternatives and scores: {o/'hooks.txt'}. This audit was retrospective, not a claim of pre-render automatic highest-score selection; reviewer should accept that procedural deviation or request a revision.
- Initial concurrent ASR alignment was rejected. Serial re-alignment plus the FB year/acronym float32 repair were applied. Final script-word match approximately 99.1%; word times: {o/'transcript_words.json'}; subtitles: {o/'subtitles.srt'}.
- No black or >=3s full-frame freeze events in black_freeze.log. Own generated visuals and own logo only; no external watermark.
- oEmbed-verified ByteCode long-video link: {o/'youtube_oembed.json'}. No exact-topic long video was in the supplied catalog; a rotating catalog deep dive was used.

## CIE76 deltaE
Threshold 20. Background, primary and secondary accents all clear 20 against the Nov 4–5 Reels and same-day partner.
| Compared Reel | Background | Primary accent | Secondary accent |
|---|---:|---:|---:|
{rows}
Full values: {o/'deltaE_values.json'}.
{sources}
## Approval request
Please review the exact sha above and supply out/APPROVE.json if accepted. The builder has not written APPROVE.json. No PREBUILT_READY.md or calendar prebuilt ready entry will be created until your APPROVE sha matches. Do not publish without it.

Store mirror: /cursor/stores/store-9b23d53d-e5cd-423f-bde9-59fd73cb5898/reels_20261108/remotion-{slug}/
'''
 (o/'REVIEW_PACK.md').write_text(text);(p/'REVIEW_PACK.md').write_text(text)
 json.dump({'status':'AWAITING_TECH_EXPERT_APPROVAL','sha256':sha,'format':pr['formatId'],'publish_allowed':False,'all_hard_gates_pass':all(v['pass'] for v in gate.values())},open(o/'REVIEW_STATUS.json','w'),indent=2)
 print(slug,sha,all(v['pass'] for v in gate.values()))

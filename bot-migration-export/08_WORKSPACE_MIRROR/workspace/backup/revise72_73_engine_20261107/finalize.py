from pathlib import Path
import json,hashlib,shutil,re
from PIL import Image,ImageFont
import numpy as np
Q=Path('/workspace/youtube/bytecodemedia_yt/shorts_queue');font=ImageFont.truetype('/workspace/scratch/revise72_73/engine/public/Inter.ttf',48)
for num in ['72','73']:
 d=next(Q.glob(num+'-*'));p=json.loads((d/'work/props.json').read_text());qc=json.loads((d/'evidence/rev2_qc.json').read_text());m=json.loads((d/'meta.json').read_text());pr=json.loads((d/'evidence/ffprobe.json').read_text());vd=float(pr['streams'][0]['duration']);m['duration_s']=vd;(d/'meta.json').write_text(json.dumps(m,indent=2)+'\n');h=qc['sha256'];assert hashlib.sha256((d/'reel.mp4').read_bytes()).hexdigest()==h
 widths=[]
 for at,c in p['topCaptions']:
  text=c.replace('*','');count=len(text.split());width=sum(font.getlength(x) for x in text.split())+12*(count-1)
  widths.append({'at':at,'text':text,'word_count':count,'nominal_width_px':round(width,1),'pass':4<=count<=7 and width<860})
 (d/'evidence/top_caption_fit.json').write_text(json.dumps(widths,indent=2));assert all(x['pass'] for x in widths)
 # Descriptive similarity evidence, not a substitute for reviewer judgment.
 def ah(im):
  a=np.asarray(im.convert('L').resize((16,16)));return a>a.mean()
 a=ah(Image.open(d/'cover.png'));scores=[]
 for x in sorted(Q.iterdir()):
  if x.name[:2].isdigit() and int(x.name[:2])<int(num) and (x/'cover.png').exists(): scores.append({'folder':x.name,'average_hash_hamming_256':int(np.sum(a!=ah(Image.open(x/'cover.png'))))})
 (d/'evidence/similarity_last30.json').write_text(json.dumps({'method':'16x16 grayscale average-hash Hamming; descriptive only, lower=similar; no semantic/plagiarism claim','comparisons':scores[-30:]},indent=2))
 notes72='''- Frame 0: dark full-width F3 terminal, no dotted stage; prefilled SSH command, truthful first debug line, large “0 passwords sent”, three session/signature verification steps. No icon-tile hero or red-x hook.
- RFC 4252 correction in regenerated voice, full-phrase top captions, recap, transcript, SRT, description and pinned comment: laptop signs session data including the session identifier. No server-sent challenge language in current production text.
- Top captions are complete one-line 4–7-word phrases from phrase start; spoken emphasis still lights in time. No lone “Sign” / “Only”.
- Packet diagram is centered higher inside the 1000px content region; checked 21–27s, no collisions with bottom chips. Mid-body password strike appears, not on hook.
- Compare scene uses short lines with auto-fit mono type and nowrap: “password auth: password” / “publickey auth: signature”. No passwo/rd or signa/ture.
- Voice was regenerated locally with the existing af_heart voice at 0.85 speed, then word-aligned. No music added.
'''
 notes73='''- All top captions are full one-line 4–7-word phrases, including “AI datasets often use JSONL”. Reveal shows “One object per line” immediately rather than a lone “One”.
- Removed quiz question/accent overlay that left the stray orange “streams” behind; topic now lives in the top caption and the unanswered A/B quiz.
- `head -n 2 train.jsonl` shows two short valid objects, each on one physical line: {"prompt":"Hi"} and {"prompt":"Bye"}. Adaptive mono sizing and nowrap prevent mid-word breaks.
- Replaced horizontal overlapping/clipped queue with a clean vertical three-line terminal/list, {"prompt":"Hi"}, {"prompt":"Bye"}, {"prompt":"Next"}. Verified 19.8–21s. `evidence/sandbox.txt` records actual head/cat output and JSON validation.
- Same script and cached narration/word timestamps retained. Reassembled voice padding yields a shorter runtime than rev1; last spoken word at 31.27s precedes the end card at 32.6s, so nothing is cut off.
'''
 black='None.' if not qc['blackdetect_events'] else 'Dark-theme detector flags 35.13–35.95s (0.82s). Inspected frame: top caption, animated Keys/or text and spoken chips are visible; not a blank frame. Raw detector log retained. Do not claim detector-clean.'
 pack=f'''# REVIEW PACK — YouTube Short #{num}, revision 2
Status: REVISED / NOT UPLOADED. New exact hash requires tech expert approval; no APPROVE issued by producer.
Due: Nov 8 2026, 18:00 PKT. Planned publish: {m['planned_publish']}.

## Deliverable
- MP4: {d}/reel.mp4
- Byte-identical copy: {d}/out/reel.mp4
- SHA256: `{h}`
- Video runtime: {vd:.3f}s; muxed container {pr['format']['duration']}s (audio padding may differ slightly).
- 1080×1920, H.264, 60/1 fps; AAC 48kHz stereo.
- formatId: **{m['formatId']}**; themeId: {m['themeId']}.

## Changes requested by tech expert
{notes72 if num=='72' else notes73}
## QC and evidence
- Official content-area hold scan: **PASS**, maximum {qc['official_holds']['max_hold_s']:.3f}s from {qc['official_holds']['from_s']:.3f}s. Filter: crop=1080:1350:0:285,scale=360:-1,mpdecimate=hi=64*12:lo=64*5:frac=0.33. `evidence/official_holds.json` and full log. Earlier alternate-crop 4.25/3.75s warnings are superseded, not reused.
- Caption bounds: **PASS** (10fps rendered-pixel official per-row method): top min y={qc['caption_bounds']['top_min_y']}, bottom max y={qc['caption_bounds']['bottom_max_y']}, allowed y285–1635. Meaningful text visually checked inside x40–940. `evidence/top_caption_fit.json`: all headings 4–7 words and fit one line.
- Integrated loudness: **-14.2 LUFS**, true peak {'-1.5' if num=='72' else '-1.4'} dBFS. Full `evidence/ebur128.txt`.
- Blackdetect: {black}
- Freezedetect: raw log in `evidence/freezedetect.txt`; the official content-area scan above is the specified hold gate.
- Word alignment match: {qc['word_match']:.3f}; `evidence/words.json`, captions.srt, transcript.txt. Normal narration, spoken bottom chips remain word-timed. Top phrases appear at phrase start per reviewer instruction, with timed keyword illumination.
- Animated ByteCode logo + SUBSCRIBE → SUBSCRIBED retained (last 1.8s).
- `frames/rev2_contact_sheet.jpg`: frame 0/1/2/3, scene entries, reviewer timestamps, terminal/diagram/code beats and final frame. Exact second PNGs alongside. `evidence/scene_cuts.txt`: detector scene transitions.
- Frame-0 180px preview: `frames/feed_180.png`; comparison vs previous #{int(num)-1}: `frames/compare_180_vs_{int(num)-1}.png`. Visually distinct silhouettes: {'previous light editor/session card versus dark terminal plus giant zero-password payoff' if num=='72' else 'previous dark terminal versus bright unanswered A/B quiz'}.
- Same-day formats remain **terminal + quiz**, distinct; no centered icon-tile hero. Source primary-reference notes: `evidence/primary_sources.md`.
- Similarity: `evidence/similarity_last30.json` gives descriptive image-hash distances; it is not a claim of semantic originality. No borrowed logos/watermarks/footage added; existing ByteCode brand end card retained.

## Metadata / SEO
- Title: {m['title']}
- Playlist: {m['playlist']}
- Related: {m['related_video']}. {'After SSH long is Public Nov 9 18:00 PKT, parent should update Related to that long; no live changes performed.' if num=='72' else ''}
- Description, pinned comment, tags: current files and `SEO.md`. Subscribe link retained; no IG/FB follow line; no angle brackets in description.
- Hashtags: #shorts #coding #programming #developer #softwareengineer #tech
- Not made for kids; Altered content No.

## Reproduction and backup
- Isolated local engine: /workspace/scratch/revise72_73/engine (no repository; shared original engine not modified).
- Build helper: /workspace/scratch/revise72_73/build.py. Current props: work/props.json. Raw render and normalization logs under /workspace/scratch/revise72_73/.
- Immediate render backup and refreshed complete pack: /workspace/backup/{num}_rev2_20261107/; hash manifest included.
- Original review and rev1 artifacts are historical, not approval for this SHA. No uploads, external sends, or account access performed.

## Remaining review notes
- Pending independent tech expert approval for this new SHA.
- {'Dark-theme blackdetect false-positive noted above. SSH command/log is an illustrative public-key login, not a recorded prod session.' if num=='72' else 'JSON Lines permits any JSON value; objects here are the dataset example. Suitable incremental parsers can also stream JSON arrays; narration says typically loaded whole.'}
'''
 (d/'REVIEW_PACK.md').write_text(pack)
 (d/'out/hooks.txt').write_text('Revision 2 retains the reviewed hook topic. Producer scores are design heuristics, not observed CTR.\n'+ ('9/10 SELECTED: Public-key login sends no password\n8/10: What actually crosses an SSH login?\n8/10: Zero passwords, one signed session\n7/10: Your private key stays home\n7/10: SSH proves you hold the key\n' if num=='72' else '9/10 SELECTED: Which format streams rows?\n8/10: One array or one JSON value?\n8/10: Guess the streaming dataset format\n7/10: Why AI datasets use JSONL\n7/10: Which file appends one record?\n'))
 # Current gate summary explicitly does not promote producer checks to approval.
 gates={'status':'producer_revision_qc_complete_pending_reviewer','sha256':h,'fps_60':True,'resolution_1080x1920':True,'official_holds':qc['official_holds'],'caption_bounds':qc['caption_bounds'],'top_caption_fit':all(x['pass'] for x in widths),'loudness_lufs':-14.2,'visual_timestamp_fixes_checked':True,'blackdetect':black,'APPROVE':False};(d/'out/gates.json').write_text(json.dumps(gates,indent=2));(d/'out/gates.txt').write_text(json.dumps(gates,indent=2));(d/'out/soft_gates.json').write_text(json.dumps({'official_hold_pass':True,'max_hold_s':qc['official_holds']['max_hold_s'],'note':'supersedes alternate-crop rev1 warning'},indent=2))
 # All newly written human text checked for corruption and forbidden description characters.
 for f in ['REVIEW_PACK.md','SEO.md','description.txt','pinned_comment.txt','captions.srt','transcript.txt']:
  t=(d/f).read_text();assert '\ufffd' not in t and '\x00' not in t,f
 desc=(d/'description.txt').read_text();assert '<' not in desc and '>' not in desc;assert 'https://www.youtube.com/@bytecodemedia?sub_confirmation=1' in desc
 b=Path('/workspace/backup')/(num+'_rev2_20261107');shutil.copytree(d,b,dirs_exist_ok=True)
 manifest=''.join(hashlib.sha256(f.read_bytes()).hexdigest()+'  '+str(f.relative_to(b))+'\n' for f in sorted(b.rglob('*')) if f.is_file() and f.name!='MANIFEST.sha256');(b/'MANIFEST.sha256').write_text(manifest)
 print(num,h,vd,'caption widths',widths)
# Back up the exact standalone rendering source once for reproducibility.
b=Path('/workspace/backup/revise72_73_engine_20261107');shutil.copytree('/workspace/scratch/revise72_73/engine/src',b/'src',dirs_exist_ok=True)
for name in ['build.py','qc.py','qc_resume.py','finalize.py']:shutil.copy2(Path('/workspace/scratch/revise72_73')/name,b/name)

from pathlib import Path
import subprocess,json,hashlib,runpy
from PIL import Image,ImageDraw,ImageFont
root=Path('/workspace/instagram/reels');font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',24)
for slug in ['one-language-deeply','is-java-dead']:
 p=root/('remotion-'+slug);o=p/'out';d=o/'revision_after';d.mkdir(exist_ok=True)
 for t in [0,10,25,40]:
  subprocess.run(['ffmpeg','-y','-v','error','-ss',str(t),'-i',str(o/'reel.mp4'),'-frames:v','1',str(d/f'after_{t:02}s.png')],check=True)
  if t:
   im=Image.new('RGB',(1080,1012),'white');dr=ImageDraw.Draw(im)
   for x,folder,name,label in [(0,o/'revision_before',f'before_{t:02}s.png',f'BEFORE {t}s'),(540,d,f'after_{t:02}s.png',f'AFTER {t}s')]:
    im.paste(Image.open(folder/name).convert('RGB').resize((540,960),Image.Resampling.LANCZOS),(x,52));dr.text((x+16,12),label,font=font,fill='black')
   im.save(o/f'revision_compare_{t:02}s.png')
 subprocess.run(['ffmpeg','-y','-v','error','-i',str(o/'reel.mp4'),'-vf','fps=1/4.5,scale=180:320,tile=6x2','-frames:v','1',str(o/'review_sheet.png')],check=True)
 (o/'ffprobe.json').write_bytes(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(o/'reel.mp4')]))
 with open(o/'black_freeze.log','w') as log:subprocess.run(['ffmpeg','-hide_banner','-i',str(o/'reel.mp4'),'-vf','blackdetect=d=0.1:pix_th=0.02:pic_th=0.98,freezedetect=n=-50dB:d=3','-an','-f','null','-'],stdout=log,stderr=log,check=True)
runpy.run_path(str(root/'write_nov8_review_packs.py'))
for slug in ['one-language-deeply','is-java-dead']:
 p=root/('remotion-'+slug);o=p/'out';scan=json.load(open(o/'caption_scan.json'));gate=json.load(open(o/'gates.json'));old=json.load(open(o/'revision_before/props.json'));pr=json.load(open(p/'work/props.json'))
 assert old['productionScenes']==pr['productionScenes'];assert old['theme']==pr['theme'];assert old['topCaptions'][0]==pr['topCaptions'][0]
 lines='\n'.join(f"| {r['text']} | {r['word_count']} | {r['line_count']} | {','.join(r['intersections']) or 'none'} | {'PASS' if r['pass'] else 'FAIL — preserved opening'} |" for r in scan['captions'])
 stills='\n'.join(f"- {t}s before: {o/f'revision_before/before_{t:02}s.png'}\n  after: {o/f'revision_after/after_{t:02}s.png'}\n  side-by-side: {o/f'revision_compare_{t:02}s.png'}" for t in [10,25,40])
 section=f'''## CD revision results — Nov 8 revision request
Status: REVISE / STRICT CAPTION GATE STILL BLOCKED BY PRESERVED OPENING.
All post-opening captions are complete authored phrases, 4–7 words, one measured rendered line, zero intersections. FB terminal/facts/body and both opening title contents/layouts are unchanged. IG spoken caption pills now begin at y1443, tightening the gap below the progress rail without changing frame 0.

The original opening title in each Reel is 2 lines. Because the same request explicitly says to leave frame 0 unchanged, it was preserved, not silently resized or waived. The strict new gate therefore FAILS only that opening title. Tech expert must resolve whether its layout may change or whether the opening hero title is exempt. Neither Reel is publish-ready.

Automated method: actual Chromium DOM Range.getClientRects after Inter fonts load; full authored text measured even while words are unrevealed; 3 samples per caption; caption bbox compared with real terminal/titlebar, question/cards, note/step, rail and spoken-pill element bboxes.
Gate source: /workspace/instagram/pipeline/gates/top_caption_scan.cjs
Full scan: {o/'caption_scan.json'}
Readable scan: {o/'caption_scan.txt'}
Original 10 hard gates: {'PASS' if all(v['pass'] for k,v in gate.items() if k!='top_caption_single_line_4_7_no_overlap') else 'FAIL'}. New strict caption gate: {'PASS' if scan['pass'] else 'FAIL'}.

| Caption | Words | Lines | Intersections | Result |
|---|---:|---:|---|---|
{lines}

### Before/after stills
{stills}

'''
 text=(o/'REVIEW_PACK.md').read_text();text=text.replace('Status: AWAITING TECH EXPERT VIDEO APPROVAL.','Status: REVISE — strict caption gate fails the preserved original opening title.');text=text.replace('## Caption\n',section+'## Caption\n');text=text.replace('Please review the exact sha above and supply out/APPROVE.json if accepted.','Do not publish or mark ready: resolve the opening-title conflict and obtain tech expert review for this new sha. The strict gate has not been waived.')
 (o/'REVIEW_PACK.md').write_text(text);(p/'REVIEW_PACK.md').write_text(text)
 status=json.load(open(o/'REVIEW_STATUS.json'));status.update(status='REVISE_OPENING_TITLE_CONFLICT',publish_allowed=False,caption_scan_pass=scan['pass'],revised_non_opening_captions_pass=scan['revised_non_opening_pass']);json.dump(status,open(o/'REVIEW_STATUS.json','w'),indent=2)
 (o/'frame0.png').write_bytes((o/'revision_after/after_00s.png').read_bytes())
 print(slug,status['sha256'],scan['revised_non_opening_pass'],scan['pass'])

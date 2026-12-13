import json,sys,hashlib,subprocess
D,slot,plat,topic,typ,palette,music,opener,yt=sys.argv[1:10]
V=D+'/out/reel.mp4'; sha=hashlib.sha256(open(V,'rb').read()).hexdigest()
dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',V],capture_output=True,text=True).stdout)
g=json.load(open(D+'/out/gates.json')); cap=open(D+'/out/caption_seo.txt').read()
ok=all(x['pass'] for x in g.values())
L=[f"REVIEW PACK - 2026-10-29 {slot} ({plat} only) - prebuilt, pending tech expert review, NOT published",
f"slot: {slot} (2026-10-29 {slot.split('_')[1]} PKT)",f"topic: {topic}",f"type: {typ}",f"mp4: {V}",f"sha256: {sha}",f"duration: {dur:.2f}s (1080x1920 30fps)",
f"palette: {palette} | music: {music}",f"opener: {opener}","gates (out/gates.json, pipeline/gates/run_all.sh + gates_extra.py): "+("ALL PASS" if ok else "FAIL")]
L+= [f"  {k}: {'PASS' if v['pass'] else 'FAIL'}  {v['info']}" for k,v in g.items()]
L+=[f"cover: {D}/out/cover.png",f"review sheet: {D}/evidence/review_sheet.png",f"evidence: {D}/evidence/EVIDENCE_PACK.json (frames 0/1/2/3/6s + every 4s + last, ffprobe, ebur128, black/freeze, scene cuts, transcript, hooks, code run, sources)",
f"YouTube deep dive: {yt}","ending: spoken verdict that takes a side and loops to frame 0; NO on-screen 1/2 tile, no question card; one-word question in caption only",
"caption (out/caption_seo.txt):","-----",cap.rstrip(),"-----",open(D+'/out/hooks.txt').read().rstrip(),open(D+'/sources.txt').read().rstrip()]
open(D+'/out/REVIEW_PACK.txt','w').write('\n'.join(L)+'\n')
open(D+'/out/PREBUILT_READY.md','w').write(f"neon_motion PREBUILT 2026-10-29\nplatform: {plat} ({plat} only)\nslot: 2026-10-29 {slot.split('_')[1]} PKT ({slot})\nstatus: AWAITING tech expert APPROVE (NOT published)\nmp4: out/reel.mp4 sha256 {sha} ({dur:.1f}s, 1080x1920 30fps)\ncover: out/cover.png  caption: out/caption_seo.txt  gates: out/gates.json ({'ALL PASS' if ok else 'FAIL'} incl. viral_ok + qa_pass)  evidence: evidence/ (review_sheet.png, EVIDENCE_PACK.json)  review: out/REVIEW_PACK.txt\nDo not rebuild. Publish only if out/APPROVE.json sha matches.\n")
print(sha,round(dur,2),ok)

import json,hashlib,subprocess,sys,urllib.request,datetime
R,slot,theme,music,lufs,yt,src,layout,match=sys.argv[1:10]
D=f'/workspace/instagram/reels/{R}'; O=D+'/out'
sha=hashlib.sha256(open(O+'/reel.mp4','rb').read()).hexdigest()
dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',O+'/reel.mp4']))
oe=json.load(urllib.request.urlopen(f'https://www.youtube.com/oembed?url={yt}&format=json'))
now=datetime.datetime.now().strftime('%Y-%m-%d %H:%M PKT')
g=json.load(open(O+'/gates.json')); sg=json.load(open(O+'/soft_gates.json'))
sp=json.load(open(D+'/spec_src.json')); sc=json.load(open(D+'/script.json'))
P=[f"REVIEW PACK reels/{R} ({slot}) style=remotion motion toolkit 1080x1920 60fps, engine pipeline/remotion/engine (Nov 1 rules: XF 0.2s, dynamic top caption, bottom key-glow captions)",
f"mp4: {O}/reel.mp4",f"sha256: {sha}",f"duration: {dur:.1f}s (incl. ~1.8s end card)  LUFS: {lufs} (target -14, TP<=-1), music bed {music}",
f"voice: Kokoro af_heart speed 0.85   whisper word-match: {match}   font: Inter   camera: static   theme: {theme}",
"gates: "+json.dumps(g),"soft gates: "+json.dumps(sg),
f"safe-zone grab: {O}/safe_zone_overlay.png",f"end card grab: {O}/end_card.png",f"contact sheet: {O}/contact_sheet.png   cover: {O}/cover.png",
f"YouTube link: {yt} (oEmbed 200 on {now}: \"{oe['title']}\", author {oe['author_name']})",
"Layout: "+layout,
"top captions: "+" | ".join(f"{c[0]} {c[1]}" for c in sp['topCaptions']),
"script: "+" ".join(s['text'] for s in sc),
"SOURCES (official docs only):"]+[f"- {s}" for s in src.split('||')]+["","CAPTION:",open(O+'/caption_seo.txt').read().strip(),"","APPROVE.json: not written (tech expert only). Not published."]
open(O+'/REVIEW_PACK.txt','w').write("\n".join(P)+"\n"); print(sha, dur)

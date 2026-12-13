from pathlib import Path
import json,hashlib,shutil,re,datetime
Q=Path('/workspace/youtube/bytecodemedia_yt/shorts_queue');d=Q/'74-remotion-design-patterns-plain-english';o=d/'out';e=d/'evidence'
h=hashlib.sha256((d/'reel.mp4').read_bytes()).hexdigest();assert h==hashlib.sha256((o/'reel.mp4').read_bytes()).hexdigest()
qc=json.loads((e/'qc.json').read_text());assert qc['sha256']==h
P=json.loads((d/'work/props.json').read_text());W=json.loads((d/'work/words.json').read_text());sc=json.loads((d/'script.json').read_text())
wh=json.loads((e/'whisper_final.json').read_text())['summary'];wps=json.loads((e/'wps_pre.json').read_text());r2=json.loads((e/'beats.txt').read_text());fit=json.loads((e/'top_caption_fit.json').read_text())
HERO={'split_hook':('F4 split columns: TEXTBOOK UML stack vs YOUR CODE giant 5','puff (UML classes float away on "fluff")','full-bleed 490 + 590 columns'),
'count5':('counter 0-5 + 5 lettered slots + progress bar','count','752px (70%)'),
'singleton_routes':('Config object card (instances: 1) fed by api/worker/cli','travel (3 dots converge on one object)','540px (50%)'),
'editor_same':('code editor app.py: a/b = Config.get() -> same address, a is b True','type + stamp True','760px (70%)'),
'factory_machine':('PaymentFactory machine with gears','drop "card" in, gears spin, CardPayment pops out','740px (69%)'),
'editor_checkout':('code editor checkout.py','swap m value card/paypal/upi while line 3 stays highlighted','760px (70%)'),
'observer_fanout':('OrderPlaced event pill + 3 listeners','fan out (rings + dots, listeners light green)','600px pill (56%) + 860 row'),
'phone_notify':('subscriber phone lock screen (real prop) + 2 ghost phones','press Upload, notifications drop','540px (50%)'),
'strategy_toggle':('shipping strategy card: segmented toggle + price','flip toggle twice, price counts 4.99 -> 14.99 -> 0','760px (70%)'),
'maps_route':('map app card with Drive/Walk/Bike tabs','route redraws per mode, ETA changes','760px (70%)'),
'adapter_plug':('Legacy plug -> Adapter -> New socket','slide plug into adapter, adapter into socket, socket lights','~840px assembly (78%)'),
'xml_to_json':('LegacyERP XML card -> OrderAdapter -> JSON card','packet travels and XML becomes JSON (typed)','760px (70%)'),
'book_dots':('Design Patterns 1994 book prop + 23-dot grid','count 0-23, our 5 dots light green','734px grid (68%)'),
'summary_stack':('5-row recap stack (payoff)','grow 1 -> 5 rows with ticks','760px (70%)'),
'poll_quiz':('comment panel prop + 5 pattern chips (quiz ending)','chip flies into comment box, types, Comment -> Posted','760px (70%)')}
beats=[]
for i,b in enumerate(P['beats']):
    nx=P['beats'][i+1]['t'] if i+1<len(P['beats']) else P['dur']
    hero,motion,wd=HERO[b['layout']]
    beats.append({'id':b['id'],'t_start':round(b['t'],3),'len_s':round(nx-b['t'],2),'voice':b['text'],'headline':b['head'].replace('*',''),'headline_px':b['hs'],'chapter':b['chap'],'layout':b['layout'],'hero':hero,'hero_width':wd,'motion':motion})
spec={'formatId':'split','formatNote':'F4 split comparison is the OPENING grammar + chrome only (R1); body = 15 beats, each its own layout','themeId':'career-amber','themeNote':'dark stage #07090D per R8 (career-amber accent/amber key); semantic red wrong / green fix / amber key / cyan flow / violet notify','date':'2026-11-10','slot':'next open Short slot (plan said Nov 10 11:00 PKT)','engine':'/workspace/scratch/yt_shorts_engine (composition Beats, src/Beats.tsx)','end_card':'existing animated logo + SUBSCRIBE, 1.8s (standing rule; R10 pending Waqas)','caption_system':'one top headline per beat, one line, 76px Inter 900 (>=64 rule), 1 amber keyword; no bottom chips','kicker':P['kicker'],'beats':beats}
(d/'spec_src.json').write_text(json.dumps(spec,indent=1))
(d/'transcript.txt').write_text('\n'.join(s['text'] for s in sc)+'\n')
def ts(t):
    ms=round(t*1000);return f'{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}'
cues=[]
for b in W['beats']:
    ws=[[b['t']+a,b['t']+c,w] for a,c,w in b['w']]
    sents=[];cur=[]
    for w in ws:
        cur.append(w)
        if w[2][-1] in '.?!':sents.append(cur);cur=[]
    if cur:sents.append(cur)
    for sn in sents:
        if len(sn)<=9:cues.append(sn);continue
        cut=min([k for k in range(2,len(sn)-2) if sn[k-1][2][-1] in ',:'] or [len(sn)//2],key=lambda k:abs(k-len(sn)/2))
        cues+= [sn[:cut],sn[cut:]]
srt=''.join(f'{i+1}\n{ts(c[0][0])} --> {ts(min(c[-1][1]+0.15,(cues[i+1][0][0]-0.01) if i+1<len(cues) else c[-1][1]+0.3))}\n'+' '.join(x[2] for x in c)+'\n\n' for i,c in enumerate(cues))
(d/'captions.srt').write_text(srt)
title='Design Patterns in Plain English (5 You Actually Use)'
desc='''Design patterns in plain English: the 5 you already use in real code.

Singleton: one shared object, like your app config.
Factory: ask for a payment and it builds the right class.
Observer: one order event, every listener reacts (like subscriber notifications).
Strategy: swap the algorithm (shipping price, map route) without touching the caller.
Adapter: wrap an old interface (a legacy XML API) so it fits a new one.

All five are in the 1994 "Gang of Four" book, Design Patterns: Elements of Reusable Object-Oriented Software, which catalogs 23 patterns.

Watch next: Backend Finally Makes Sense: Every Layer in One Map: https://youtu.be/_VLi0aG-BO4

Subscribe: https://www.youtube.com/@bytecodemedia?sub_confirmation=1

#shorts #coding #programming #developer #softwareengineer #tech

Which one did you use today? Comment.
'''
tags='design patterns, design patterns explained, design patterns in plain english, singleton pattern, factory pattern, observer pattern, strategy pattern, adapter pattern, gang of four, software design, object oriented programming, oop, software engineering, programming, coding, developer, coding interview'
pin='5 patterns you already ship: Singleton (one config), Factory (builds the right class), Observer (event -> listeners), Strategy (swap logic), Adapter (old API fits new). Which one did you use today? Full backend map: https://youtu.be/_VLi0aG-BO4'
assert '<' not in desc and '>' not in desc and 'instagram' not in desc.lower() and 'facebook' not in desc.lower() and len(title)<=100 and len(tags)<=500
(d/'title.txt').write_text(title+'\n');(d/'description.txt').write_text(desc);(d/'tags.txt').write_text(tags+'\n');(d/'pinned_comment.txt').write_text(pin+'\n')
(o/'caption_seo.txt').write_text(desc)
(d/'SEO.md').write_text(f'# YouTube SEO — #74 (rev 1)\n\nTitle: {title}\n\nDescription:\n{desc}\nPinned comment:\n{pin}\n\nTags:\n{tags}\n\nPlaylist: System Design & Backend, Explained\nRelated video: _VLi0aG-BO4 (Backend Finally Makes Sense: Every Layer in One Map; oEmbed public, checked 2026-11-10 PKT)\nNot made for kids. Altered content: No. Category: Science & Technology.\nNo IG/FB lines; no angle brackets in description; subscribe link present.\n')
(e/'primary_sources.md').write_text('''# Facts on screen / in voice (checked 2026-11-10 PKT)
- "Design Patterns: Elements of Reusable Object-Oriented Software", Gamma, Helm, Johnson, Vlissides ("Gang of Four"), Addison-Wesley, published Oct 1994 (1995 copyright), catalog of 23 patterns: informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780321770462 ; en.wikipedia.org/wiki/Design_Patterns
- Singleton, Adapter, Observer, Strategy are GoF catalog entries by those names. "Factory" = GoF Factory Method / Abstract Factory; the on-screen demo (factory.create(m) picks CardPayment) is the parameterized factory-method form, commonly called a simple factory. Wording says "Factory", not "Factory Method", on purpose.
- Analogies (YouTube notifications = Observer/publish-subscribe; map travel modes = Strategy; travel plug = Adapter; app config = Singleton) are teaching analogies, not claims about how those products are implemented.
- Code on screen is illustrative pseudo-Python (Config.get(), factory.create(m), ship.cost()); "0x7f3a" is an illustrative address. Prices/ETAs ($4.99/$14.99/$0, 12/48/20 min) are illustrative UI values.
''')
(o/'hooks.txt').write_text('Producer heuristics, not CTR data.\n9/10 SELECTED: Think design patterns are just textbook fluff? (contrarian/plausible-wrong check, R6) + split TEXTBOOK | YOUR CODE with giant 5\n8/10: You already ship five design patterns\n8/10: Design patterns in plain English\n7/10: 5 patterns hiding in your code\n')
m={'slug':'remotion-design-patterns-plain-english','n':74,'youtube_first':True,'formatId':'split','formatId_role':'opening grammar + chrome (R1); 15 beat layouts in body','themeId':'career-amber','theme':'dark stage #07090D (R8), amber key / green fix / red wrong / cyan flow','title':title,'playlist':'System Design & Backend, Explained','related_video':'_VLi0aG-BO4','related_video_title':'Backend Finally Makes Sense: Every Layer in One Map','made_for_kids':False,'altered_content':'No','category':'Science & Technology','language':'English','resolution':'1080x1920','fps':60,'duration_s':qc['video_s'],'container_s':qc['container_s'],'sha256':h,'thumbnail':'cover.png (frame 0)','hashtags':'#shorts #coding #programming #developer #softwareengineer #tech','comment_question':'Which one did you use today? Comment.','planned_publish':'next open Short slot after tech expert APPROVE (plan listed 2026-11-10 11:00 PKT, already passed at build time)','status':'review','APPROVE':False,'hook_type':'contrarian question + F4 split (no struck/red-x)','rules':'ANALYSIS.md R1-R15 (2026-11-10) with exceptions: one-line top caption >=64px; existing logo+subscribe end card','n_beats':len(beats),'engine':'/workspace/scratch/yt_shorts_engine (Beats composition)','channel':'UC74zWBZ8H5__TjldDfBUqjQ','revision':1,'built':datetime.datetime.now().strftime('%Y-%m-%d %H:%M PKT'),'audio':'Kokoro af_heart 0.95 + CC0 self-generated synth_pulse_118bpm bed + CC0 SFX (pipeline/assets/LICENSES.md)'}
(d/'meta.json').write_text(json.dumps(m,indent=2)+'\n')
for f in [d/'sha256.txt',o/'sha256.txt']:f.write_text(h+'  reel.mp4\n')
gates={'status':'producer_qc_complete_pending_reviewer','APPROVE':False,'sha256':h,'fps_60':qc['fps']=='60/1','resolution_1080x1920':qc['res']=='1080x1920','length_s':qc['video_s'],'length_35_55':35<=qc['video_s']<=55,'loudness_I_LUFS':qc['loudness_I_LUFS'],'true_peak_dBFS':qc['true_peak_dBFS'],'official_holds':qc['official_holds'],'R2_layout_gate':qc['R2'],'safe_area':qc['safe_area'],'wps':{'pre_mix_energy':wps,'whisper_final':{k:wh[k] for k in ('word_match_vs_script','first_word_s','wps_script_words_over_span','max_word_gap_s(whisper)','diffs')}},'top_caption_one_line_ge64':all(x['one_line'] for x in fit),'caption_systems':1,'min_text_px':{'content_labels':40,'code_mono':40,'notification_header':38,'series_chrome_kicker':34},'blackdetect':qc['blackdetect'],'freeze':qc['freeze'],'formatId':'split','prev_formatIds':{'73':'quiz','72':'terminal'},'centered_icon_tile':False,'struck_red_x_hook':False}
(o/'gates.json').write_text(json.dumps(gates,indent=2));(o/'gates.txt').write_text(json.dumps(gates,indent=2))
for f in ['ebur128.txt','blackdetect.txt','freezedetect.txt']:shutil.copy2(e/f,o/f)
shutil.copy2(e/'ffprobe.json',o/'ffprobe.txt');shutil.copy2(e/'safe_area.json',o/'safe_area.json');shutil.copy2(e/'beats.txt',o/'beats.txt')
(o/'wps.txt').write_text(json.dumps({'pre_mix_energy_vad':wps,'whisper_final':wh},indent=1))
print(h)

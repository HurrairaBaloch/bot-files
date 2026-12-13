import json,sys
sys.path.insert(0,'/workspace/instagram/pipeline/v4/formats'); import neon_motion as N
texts=[s["text"] for s in N.SCENES]
def tile(x,y,color,icon,label,at,w=240,h=240,**k): return dict(type="tile",x=x,y=y,color=color,icon=icon,label=label,at=at,w=w,h=h,**k)
def arrow(a,b,at,color="white",dur=0.45): return {"type":"arrow","from":a,"to":b,"at":at,"color":color,"dur":dur}
S=[
 dict(id="bug_hook",text=texts[0],cap=[["This sum is ","white"],["false","bad"]],items=[
   tile(540,470,"e","js","JAVASCRIPT",0,260,260,anim="pop0",dur=0.5,size=36),
   {"type":"heading","runs":[["0.1 + 0.2","white"]],"size":150,"x":540,"y":750,"at":0,"anim":"rise0","dur":0.7},
   {"type":"heading","runs":[["NOT ","white"],["0.3","e"],["?","white"]],"size":70,"x":540,"y":870,"at":0,"anim":"rise0","dur":0.9},
   tile(270,1080,"a",None,"0.1",1.3,200,150,size=64),
   tile(810,1080,"b",None,"0.2",1.5,200,150,size=64),
   arrow([270,1165],[270,1260],1.8,"a"), arrow([810,1165],[810,1260],1.8,"b"),
   arrow([270,1290],[400,1290],2.05,"a"), arrow([810,1290],[680,1290],2.05,"b"),
   dict(type="pill",runs=[["=== 0.3",None]],color="c",size=60,x=540,y=1290,at=2.0,fail={"at":2.4},runs_fail=[["false",None]]),
   tile(540,470,"e","js","JAVASCRIPT",4.8,260,260,anim="static",size=36,pulse=4.8,until=6.2)]),
 dict(id="wrong",text=texts[1],cap=[["The real ","white"],["output","d"]],items=[
   dict(type="window",kind="terminal",title="node",color="a",w=960,h=430,x=540,y=600,at=0),
   {"type":"line","runs":[["> ","c"],["0.1 + 0.2","white"]],"size":62,"x":360,"y":510,"at":0.0,"draw":"type","dur":0.6},
   {"type":"line","runs":[["0.3000000000000000","white"],["4","bad"]],"size":66,"x":440,"y":630,"at":0.9,"draw":"type","dur":1.3},
   {"type":"line","runs":[["> ","c"],["0.1 + 0.2 === 0.3","white"]],"size":54,"x":400,"y":730,"at":3.2,"draw":"type","dur":0.7},
   tile(300,1000,"e","bits","15 ZEROS",0.15,220,200,size=34),
   arrow([420,1000],[650,1000],0.9,"d"),
   tile(770,1000,"bad",None,"+ 4",1.3,220,200,size=80),
   dict(type="pill",runs=[["false",None]],color="bad",size=80,x=540,y=1300,at=4.0,shake=[4.3,0.35],pulse=4.8)]),
 dict(id="analogy",text=texts[2],cap=[["Like one ","white"],["third","c"]],items=[
   tile(540,470,"c","divide","1 / 3",0,260,260,size=44),
   arrow([540,610],[540,720],0.8,"c"),
   tile(220,820,"a",None,"0.3",1.5,220,150,size=60),
   arrow([335,820],[425,820],2.0,"white"),
   tile(540,820,"b",None,"0.33",2.3,220,150,size=56),
   arrow([655,820],[745,820],2.8,"white"),
   tile(860,820,"d",None,"0.333",3.1,220,150,size=50),
   {"type":"heading","runs":[["...forever","e"]],"size":80,"x":540,"y":1010,"at":3.8},
   dict(type="pill",runs=[["NEVER EXACT",None]],color="bad",size=72,font="head",x=540,y=1230,at=4.7,shake=[5.0,0.35])]),
 dict(id="step1",text=texts[3],cap=[["Why it ","white"],["breaks","a"]],items=[
   dict(type="chip",n=1,text="Stored in binary",color="a",x=540,y=430,at=0.1,until=5.6),
   tile(250,680,"a",None,"0.1",0.1,230,200,size=72,until=6.2),
   arrow([375,680],[700,680],0.5,"a",0.6),
   tile(830,680,"b","bits","BINARY",0.9,230,200,size=34,until=6.2),
   {"type":"line","runs":[["0.0001100110011","white"],["...","grey"]],"size":64,"x":540,"y":900,"at":2.4,"draw":"type","dur":1.6,"until":6.2},
   dict(type="pill",runs=[["ROUNDED",None]],color="d",size=72,font="head",x=540,y=1100,at=4.1,until=6.2),
   dict(type="chip",n=2,text="Errors add up",color="b",x=540,y=430,at=5.7),
   tile(270,670,"c",None,"~0.1",6.0,220,190,size=60),
   tile(810,670,"e",None,"~0.2",6.3,220,190,size=60),
   arrow([270,770],[270,900],7.1,"c"), arrow([810,770],[810,900],7.1,"e"),
   arrow([270,940],[440,940],7.5,"c"), arrow([810,940],[640,940],7.5,"e"),
   tile(540,940,"a","sum","",7.9,180,180),
   arrow([540,1035],[540,1130],8.4,"bad"),
   dict(type="pill",runs=[["0.30000000000000004",None]],color="bad",size=60,x=540,y=1210,at=8.7,shake=[9.0,0.35]),
   {"type":"line","runs":[["tiny error, ","grey"],["real bug","bad"]],"size":56,"font":"head","x":540,"y":1380,"at":9.9}]),
 dict(id="fix",text=texts[4],cap=[["The ","white"],["fix","good"]],items=[
   tile(270,450,"bad","x","a === b",0.1,240,200,size=44),
   arrow([395,450],[660,450],0.8,"white"),
   tile(800,450,"good","ruler","TOLERANCE",1.3,240,200,size=34),
   dict(type="window",kind="terminal",title="fix.js",color="good",w=960,h=380,x=540,y=840,at=2.0),
   {"type":"line","runs":[["Math.abs(a - b)","good"]],"size":64,"x":420,"y":790,"at":2.4,"draw":"type","dur":0.9},
   {"type":"line","runs":[["  < Number.EPSILON","good"]],"size":64,"x":470,"y":880,"at":3.4,"draw":"type","dur":0.9},
   dict(type="pill",runs=[["true",None]],color="good",size=64,x=850,y=960,at=4.6),
   tile(270,1290,"d","coin","10 + 20",6.0,240,200,size=40),
   arrow([395,1290],[660,1290],6.6,"white"),
   tile(800,1290,"c","check","30 CENTS",7.0,240,200,size=36)]),
 dict(id="recap",text=texts[5],cap=[["Quick ","white"],["recap","e"]],items=[
   dict(type="rowtile",color="a",icon="bits",label="0.1 ISN'T EXACT",x=540,y=560,at=0.05,until="end",size=74),
   dict(type="rowtile",color="d",icon="sum",label="ERRORS ADD UP",x=540,y=800,at="f0.32",until="end",size=74),
   dict(type="rowtile",color="good",icon="ruler",label="USE A TOLERANCE",x=540,y=1040,at="f0.62",until="end",size=74),
   dict(type="pill",runs=[["@bytecodemedia",None]],color="b",size=48,font="label",x=540,y=1330,at="f0.82",until="end")]),
]
spec=dict(slug="proto-neon-js-float-0-1-plus-0-2",title="JavaScript 0.1 + 0.2: why it isn't 0.3",stack="JavaScript",series="Interview Question #24",
 palette="neon_a",music="lofi_chill_86bpm.wav",speed=0.85,opener="flow_converge",layout="heading_diagram_result",
 first_frame={"text":"0.1 + 0.2 NOT 0.3 in JavaScript","kicker":"JAVASCRIPT","sub":"0.1 + 0.2 === 0.3 -> false","sub_at":1.3},
 hook_spoken=texts[0],hook_onscreen="0.1 + 0.2 is not 0.3 in JavaScript",
 cover=dict(top="0.1 + 0.2",sub="IN JAVASCRIPT",icon="js",color="e",bottom=[["THE ","white"],["BUG","bad"]],pill="!= 0.3"),scenes=S)
def tx(x): return max(140, min(940, 540 + (x - 540) * 1.12))
def ty(y): return y if y < 400 else min(1560, 400 + (y - 430) * 1.32)
for sc in S:
    for it in sc["items"]:
        if it["type"] == "arrow":
            it["from"] = [tx(it["from"][0]), ty(it["from"][1])]; it["to"] = [tx(it["to"][0]), ty(it["to"][1])]; it["th"] = 10; continue
        if it["type"] == "line" and it.get("draw") == "type": it["x"] = 540
        it["x"], it["y"] = tx(it["x"]), ty(it["y"])
        for k in ("w", "h"):
            if k in it: it[k] = min(980 if it["type"] in ("window","rowtile") else 340, int(it[k] * (1.0 if it["type"] in ("window","rowtile") else 1.3)))
        if "size" in it and it["type"] not in ("heading","rowtile"): it["size"] = int(it["size"] * 1.25)
        if it["type"] == "window": it["h"] = int(it["h"] * 1.25)
    last = [i for i in sc["items"] if i["type"] in ("pill","tile","rowtile")][-1]
    last.setdefault("pulse", (last["at"] if isinstance(last["at"], (int, float)) else 3.0) + 1.0)
json.dump(spec,open('/workspace/instagram/reels/proto-neon-js-float-0-1-plus-0-2/spec_v3.json','w'),indent=1)

import subprocess,os
from PIL import Image,ImageDraw,ImageFont
F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",17)
T=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",30)
def grab(v,t,o):
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",f"dl/{v}.mp4","-frames:v","1",o])
    return Image.open(o).convert("RGB")
def sheet(name,title,items,cols,w):
    ims=[]
    for i,(v,t,cap) in enumerate(items):
        im=grab(v,t,f"/tmp/g{i}.jpg"); im=im.resize((w,int(im.height*w/im.width))); ims.append((im,cap))
    h=max(i.height for i,_ in ims)+70; rows=(len(ims)+cols-1)//cols
    S=Image.new("RGB",(cols*(w+10)+10,rows*h+60),(18,18,24)); d=ImageDraw.Draw(S)
    d.text((12,12),title,font=T,fill="white")
    for k,(im,cap) in enumerate(ims):
        x=10+(k%cols)*(w+10); y=60+(k//cols)*h; S.paste(im,(x,y))
        lines=[cap[j:j+int(w/10)] for j in range(0,len(cap),int(w/10))]
        for n,l in enumerate(lines[:3]): d.text((x,y+im.height+4+n*20),l,font=F,fill=(255,214,90))
    S.save(f"{name}.jpg",quality=88)
sheet("sheet1_shorts_variety","CloudXBerry Shorts: 6 different formats, same black-neon system",[
("RHZZKfprsdk",1,"0:01 Hook = question caption top + 1 icon card; keyword purple"),
("RHZZKfprsdk",11,"0:11 Terminal checklist + big counter 2-3-4 ACTIONS + progress bar"),
("RHZZKfprsdk",31,"0:31 Equation stack: NO / model + ? = AGENT"),
("RHZZKfprsdk",36,"0:36 Ends on reveal emblem (term + 1-line def), no CTA"),
("NTTiQPWZyGo",6,"Jev 0:06 LLM text output shown as word-token chips"),
("NTTiQPWZyGo",24,"0:24 Bar-confidence rows + big mono number 0.93"),
("NTTiQPWZyGo",29,"0:29 Retry ring with orbiting dots"),
("NTTiQPWZyGo",38,"0:38 Dot-grid count 39 (data as objects)"),
("exnQoXafISc",4,"Kimi 0:04 Benchmark bars w/ logo base"),
("exnQoXafISc",23,"0:23 Giant yellow mono number 1,000 API CALLS"),
("exnQoXafISc",25,"0:25 Cost curve line chart, 2 colours"),
("iElvUqfqjAw",15,"No-voice racing line chart, date ticker watermark"),
("l9c2z745LL0",17,"No-voice timeline stack: 5 cards slide in on rail"),
("0lhEORfdXBo",8,"Light lavender meme race: scooters on tracks"),
],7,240)
sheet("sheet2_long_linux_mcp","Long videos (dark): 1 caption + 1 diagram per ~8-12s beat",[
("qvjRcZcW8CY",2,"Linux 0:02 hook: question + terminal typing '/'"),
("qvjRcZcW8CY",8,"0:08 Wrong mental model struck (C:\\) then folders pop"),
("qvjRcZcW8CY",16,"0:16 Windows C:\\ vs Linux / split"),
("qvjRcZcW8CY",25,"0:25 Promise = numbered 3-item agenda"),
("qvjRcZcW8CY",40,"0:40 Tree metaphor for root /"),
("qvjRcZcW8CY",210,"/usr acronym: Unix System Resources tiles, wrong guess struck"),
("qvjRcZcW8CY",443,"Recap: colour-coded 'what lives where' 2-col table"),
("7yNvsFrwpp0",14,"MCP: single glowing API tile = 'APIs already connect apps'"),
("7yNvsFrwpp0",30,"Running scenario: fake orders page calls Orders API"),
("7yNvsFrwpp0",205,"App tile connects + discovers tools"),
("7yNvsFrwpp0",370,"'APIs still do the work' hub flow"),
("29napblOuz0",72,"Partition: real table, date column highlighted"),
("29napblOuz0",160,"'Instance is the bottleneck' red DB card"),
("29napblOuz0",408,"'Work together': BOTH switch between 2 lists"),
("JcYMtYbNUhU",38,"7 Laws: code card, nesting highlighted"),
],5,320)
sheet("sheet3_long_devops_light","Newest long (DevOps, 16.5min): LIGHT theme + one running story with named characters",[
("GwYx0-7o_vg",6,"0:06 Story setup: bank + loan app UI (fake product)"),
("GwYx0-7o_vg",20,"0:20 Character 'Emily' + code + ? of needs"),
("GwYx0-7o_vg",27,"0:27 Dev ∞ Ops icon metaphor"),
("GwYx0-7o_vg",40,"Agile boxes + CI branch with avatars"),
("GwYx0-7o_vg",50,"'DevOps Times 2009' newspaper = history beat"),
("GwYx0-7o_vg",120,"Chapter pill top-right w/ progress bar"),
("GwYx0-7o_vg",300,"Git: file cards + team avatars"),
("GwYx0-7o_vg",560,"Kubernetes: server racks, 3D-ish"),
("GwYx0-7o_vg",900,"'Shared platform': avatar + resources"),
("GwYx0-7o_vg",970,"Recap: roadmap checklist card + soft subscribe line"),
],5,320)

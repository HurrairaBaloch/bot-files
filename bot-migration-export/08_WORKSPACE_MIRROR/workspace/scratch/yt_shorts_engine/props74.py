import json,sys
from PIL import ImageFont
D=sys.argv[1];ENG='/workspace/scratch/yt_shorts_engine'
W=json.load(open(D+'/work/words.json'))
H={'b01':('Patterns = *fluff*?','HOOK','#F87171'),'b02':('You ship *5* already','00 / THE FIVE','#F5B83D'),
'b03':('Singleton: *one* object','01 / SINGLETON','#F5B83D'),'b04':('Same copy *everywhere*','01 / SINGLETON','#38BDF8'),
'b05':('Factory *builds* it','02 / FACTORY','#38BDF8'),'b06':('Checkout stays *simple*','02 / FACTORY','#34D399'),
'b07':('One event, *many* react','03 / OBSERVER','#F5B83D'),'b08':('Upload, *notify* all','03 / OBSERVER','#A78BFA'),
'b09':('Strategy: *swap* logic','04 / STRATEGY','#38BDF8'),'b10':('Same app, *new* route','04 / STRATEGY','#34D399'),
'b11':('Adapter: *make it fit*','05 / ADAPTER','#F5B83D'),'b12':('Old API, *new* shape','05 / ADAPTER','#F87171'),
'b13':('All 5 from *1994*','THE BOOK','#F5B83D'),'b14':('The *5* to know','RECAP','#34D399'),'b15':('Which did *you* use?','YOUR TURN','#A78BFA')}
f=lambda s:ImageFont.truetype(ENG+'/public/Inter.ttf',s)
fit=[]
for b in W['beats']:
    head,chap,vig=H[b['id']];txt=head.replace('*','')
    for s in range(76,63,-1):
        ft=f(s)
        try: ft.set_variation_by_axes([32,900])
        except Exception:
            try: ft.set_variation_by_name('Black')
            except Exception: pass
        wpx=ft.getlength(txt)-1.5*(len(txt)-1)
        if wpx<=860:break
    b.update(head=head,hs=s,chap=chap,vig=vig);fit.append({'id':b['id'],'text':txt,'words':len(txt.split()),'font_px':s,'width_px':round(wpx),'one_line':wpx<=860 and s>=64})
dur=round(W['beats'][-1]['end']+0.25,3)
th=json.load(open(ENG+'/src/themes.json'))['career-amber'];th=dict(th);th.pop('cats',None)
th.update(bg='#07090D',bgBase='#07090D',bgGrid='rgba(245,184,61,0.10)',shadow='0 10px 40px rgba(0,0,0,0.6)',id='career-amber')
props={'audio':None,'dur':dur,'beats':W['beats'],'theme':th,'kicker':'DESIGN PATTERNS · 5 YOU USE'}
json.dump(props,open(D+'/work/props.json','w'))
json.dump(fit,open(D+'/evidence/top_caption_fit.json','w'),indent=1)
for x in fit:print(x)
print('dur',dur,'+1.8 end')

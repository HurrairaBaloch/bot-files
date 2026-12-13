import re,json
txt=open("script.txt").read()
parts=re.split(r"\[S\d ([^\]]+)\]\n",txt)
sc=[]
for k in range(1,len(parts),2):
    sc.append({"tag":parts[k].strip(),"text":parts[k+1].strip()})
SP={"9950X":"ninety-nine fifty X","16,896":"sixteen thousand, eight hundred and ninety-six","65,536":"sixty-five thousand, five hundred and thirty-six","Copilot+ PC":"Copilot Plus PC","data-center":"data center","if-statement":"if statement","iPhone X":"iPhone ten"}
for s in sc:
    t=s["text"]
    for a,b in SP.items(): t=t.replace(a,b)
    s["spoken"]=t
json.dump(sc,open("scenes.json","w"),indent=1)
print(len(sc),sum(len(s["text"].split()) for s in sc))
for s in sc: print(s["tag"],len(s["text"].split()))

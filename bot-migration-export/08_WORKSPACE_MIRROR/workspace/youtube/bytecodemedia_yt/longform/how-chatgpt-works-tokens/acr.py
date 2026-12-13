import re
M=[(["G","P","T","four","oh"],"GPT-4o"),(["G","P","T","four"],"GPT-4"),(["G","P","T","three"],"GPT-3"),(["G","P","T"],"GPT"),
   (["R","L","H","F"],"RLHF"),(["M","C","P"],"MCP"),(["A","P","I"],"API"),(["A","I"],"AI"),(["I","Ds"],"IDs"),(["I","D"],"ID")]
def merge(ws):
    o=[];i=0
    while i<len(ws):
        for pat,rep in M:
            n=len(pat);seg=[w['w'].strip() for w in ws[i:i+n]]
            if len(seg)==n and all(re.sub(r"[^\w]","",a).lower()==p.lower() for a,p in zip(seg,pat)):
                tail=re.sub(r"^[\w']+","",seg[-1]);o.append({'w':rep+tail,'s':ws[i]['s'],'e':ws[i+n-1]['e']});i+=n;break
        else: o.append(ws[i]);i+=1
    return o

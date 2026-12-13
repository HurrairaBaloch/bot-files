import re
M=[(["H","T","T","P"],"HTTP"),(["M","C","P"],"MCP"),(["S","D","K"],"SDK"),(["R","P","C"],"RPC"),(["S","Q","L"],"SQL"),(["U","R","I"],"URI"),(["A","P","I"],"API"),(["J","SON"],"JSON"),(["A","I"],"AI"),(["I","D"],"ID"),(["I","O"],"IO")]
def merge(ws):
    o=[];i=0
    while i<len(ws):
        for pat,rep in M:
            n=len(pat);seg=[w['w'].strip() for w in ws[i:i+n]]
            if len(seg)==n and all(re.sub(r"[^\w]","",a).lower()==p.lower() for a,p in zip(seg,pat)):
                tail=re.sub(r"^[\w']+","",seg[-1]);o.append({'w':rep+tail,'s':ws[i]['s'],'e':ws[i+n-1]['e']});i+=n;break
        else: o.append(ws[i]);i+=1
    return o

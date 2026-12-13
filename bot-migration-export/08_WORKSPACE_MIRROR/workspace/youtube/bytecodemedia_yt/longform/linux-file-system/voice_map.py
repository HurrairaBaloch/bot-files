import re
PR={"etc":"E T C","usr":"user","sbin":"S bin","tmp":"temp","nginx":"engine X","sda":"S D A","proc":"proc","dev":"dev","var":"var","bin":"bin","bash":"bash","log":"log","home":"home","root":"root","null":"null","status":"status"}
WORD={"nginx":"engine X","ls":"L S","journalctl":"journal C T L","usr":"user","sites-available":"sites available","nginx.conf":"engine X dot conf","SSH":"S S H","systemd":"system D","cat":"cat","ss":"S S","-ltnp":"dash L T N P","sudo":"sue doo","cd":"C D"}
def part(p):
    if p in PR: return PR[p]
    if "." in p: a,b=p.split(".",1); return f"{part(a)} dot {b}"
    return p
def spk(tok):
    m=re.match(r"^([^\w/]*)(.*?)([^\w]*)$",tok); pre,core,post=m.groups()
    if core.startswith("/"):
        s=" ".join("slash "+part(x) if x else "slash" for x in core[1:].split("/"))
    elif core in WORD: s=WORD[core]
    else: s=core
    return s+post

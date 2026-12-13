import json,subprocess,sys,concurrent.futures as cf,statistics as st
T={"n+1 query problem":["n+1 query problem","n+1 problem","why is my api slow database"],
"database indexing explained":["database indexing explained","sql index","why is my sql query slow"],
"jwt vs session":["jwt vs session","jwt explained","jwt authentication"],
"git merge vs rebase":["git merge vs rebase","git rebase explained","git rebase"],
"rest vs graphql":["rest vs graphql","graphql explained","rest api explained"],
"rate limiting explained":["rate limiting","rate limiter system design","429 too many requests"],
"javascript event loop":["javascript event loop","event loop explained","settimeout 0"],
"oauth 2.0 explained":["oauth explained","oauth 2.0","login with google how it works"],
"sql joins explained":["sql joins","inner join vs left join","sql joins interview questions"],
"idempotency api":["idempotency","idempotent api","double payment bug"],
"big o notation":["big o notation","time complexity","big o interview"],
"redis caching":["redis caching","cache invalidation","redis explained"]}
def sh(a,t=60):
  try:return subprocess.run(a,capture_output=True,text=True,timeout=t).stdout
  except Exception:return ""
def search(q,n=8):
  o=sh(["yt-dlp","--flat-playlist","-J",f"ytsearch{n}:{q}"])
  try:return json.loads(o)["entries"]
  except:return []
def chan(url):
  o=sh(["yt-dlp","--flat-playlist","--playlist-end","20","-J",url.rstrip('/')+"/videos"],90)
  try:d=json.loads(o)
  except:return None
  v=[e["view_count"] for e in d.get("entries",[]) if e.get("view_count")]
  return {"name":d.get("channel"),"subs":d.get("channel_follower_count"),"n":len(v),"median":st.median(v) if len(v)>=4 else None}
res={}
with cf.ThreadPoolExecutor(8) as ex:
  S={(t,q):ex.submit(search,q) for t,qs in T.items() for q in qs}
  for k,f in S.items(): res[k]=f.result()
  chans={e.get("channel_url") for v in res.values() for e in v[:6] if e.get("channel_url")}
  C=dict(zip(chans,ex.map(chan,chans)))
out={}
for t,qs in T.items():
  ac=json.loads(sh(["python3","-c",f"import sys;sys.argv=['x'];exec(open('/workspace/youtube/tools/ytsuggest/ytsuggest.py').read().split('if __name__')[0])"]) or 'null') if False else None
  rows=[]
  for q in qs:
    for e in res[(t,q)][:6]:
      c=C.get(e.get("channel_url")) or {}
      m=c.get("median");vw=e.get("view_count") or 0
      rows.append({"q":q,"title":e.get("title"),"views":vw,"dur":e.get("duration"),"url":"https://www.youtube.com/watch?v="+e["id"],"channel":e.get("channel"),"subs":c.get("subs"),"median":m,"ratio":round(vw/m,2) if m else None,"n":c.get("n")})
  out[t]=rows
json.dump(out,open("raw.json","w"),indent=1)

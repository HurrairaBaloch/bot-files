import json,sys
p=sys.argv[1]+'/work/props.json'; s=json.load(open(p))
for b in s['blocks']:
    if b['type']=='code' and b['swapAt']>b['at']+0.01: b['swapAt']=round(b['swapAt']-b['at'],2)
    if b.get('off',0)>s['dur']: b['off']=s['dur']
json.dump(s,open(p,'w')); print([(b['type'],b['at'],b.get('swapAt'),b.get('off')) for b in s['blocks']]); print(s['topCaptions'])

import sys,re,json
for f in sys.argv[1:]:
    h=open(f,encoding='utf-8',errors='ignore').read()
    m=re.search(r'ytInitialPlayerResponse\s*=\s*(\{.+?\});(?:var|</script>)',h)
    if not m: print(f,"NO DATA",len(h)); continue
    d=json.loads(m.group(1)); v=d.get('videoDetails',{})
    mf=d.get('microformat',{}).get('playerMicroformatRenderer',{})
    print("=====",v.get('videoId'),v.get('viewCount'),mf.get('publishDate'),v.get('title'))
    print("TAGS:",v.get('keywords'))
    print(v.get('shortDescription'))

import json,urllib.request,concurrent.futures,time,os
UA={'User-Agent':'Mozilla/5.0 (research)'}
def get(p):
    fn=f'/tmp/opnpages/{p}.json'
    if os.path.exists(fn) and os.path.getsize(fn)>1000:
        try:
            json.load(open(fn)); return True
        except: pass
    for a in range(8):
        try:
            u=f'https://www.opntracker.com/api/entries?limit=500&page={p}'
            b=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=120).read()
            json.loads(b)
            open(fn,'wb').write(b); return True
        except Exception as ex:
            time.sleep(1+a)
    return False
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
    ok=list(ex.map(get,range(1,213)))
print("ok",sum(ok),"fail",[i+1 for i,v in enumerate(ok) if not v])

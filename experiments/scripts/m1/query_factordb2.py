import json,urllib.request,urllib.parse,os,time,hashlib,concurrent.futures
UA={'User-Agent':'Mozilla/5.0 (research; AjayConstruction M1)'}
rows=json.load(open('branch-analysis/m1_t2300_classification.json'))
rows=[r for r in rows if 176<=r['c_digits']<=230]
rows.sort(key=lambda r:(r['c_digits'],r['q'],len(r['p'])))
pool=rows[:400]
def q(r):
    c=r['c']; fn='datasets/m1/factordb/'+hashlib.sha256(c.encode()).hexdigest()[:24]+'.json'
    if os.path.exists(fn):
        try: return r,json.load(open(fn))
        except: pass
    for a in range(5):
        try:
            u='https://factordb.com/api?query='+urllib.parse.quote(c)
            d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=90))
            json.dump(d,open(fn,'w')); return r,d
        except Exception: time.sleep(2+2*a)
    return r,None
res=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
    for i,(r,d) in enumerate(ex.map(q,pool)):
        if d is None: r=dict(r); r['fd_status']='ERR'; res.append(r); continue
        r=dict(r); r['fd_status']=d.get('status'); r['fd_factors']=d.get('factors',[])
        prod=1
        for f,e in d.get('factors',[]): prod*=int(f)**int(e)
        c=int(r['c']); r['fd_product_ok']=(prod==c)
        rem=c//prod if prod and c%prod==0 else c
        r['residual']=str(rem); r['residual_digits']=len(str(rem)); r['known_factor_count']=len(d.get('factors',[]))
        res.append(r)
        if (i+1)%50==0: print("q",i+1,flush=True)
json.dump(res,open('datasets/m1/factordb_pool2.json','w'))
from collections import Counter
print("status:",Counter(r.get('fd_status') for r in res))
print("CF examples:",[ (r['line'],r['c_digits'],r['residual_digits'],r['fd_status']) for r in res if r.get('fd_status')=='CF'][:10])

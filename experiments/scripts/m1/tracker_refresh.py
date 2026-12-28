#!/usr/bin/env python3
import json,urllib.request,concurrent.futures,time,datetime,gzip,os
UA={'User-Agent':'Mozilla/5.0 (research; AjayConstruction M1)'}
def get(page):
    for a in range(6):
        try:
            u=f'https://www.opntracker.com/api/entries?limit=500&page={page}'
            return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=90))
        except Exception:
            time.sleep(2+2*a)
    return None
P={}
with concurrent.futures.ThreadPoolExecutor(max_workers=6) as ex:
    for p,r in ex.map(lambda x:(x,get(x)),range(1,213)):
        if r: P[p]=r
print("pages",len(P))
ts=datetime.datetime.utcnow().isoformat()+'Z'
idx={}; n=0
for p in sorted(P):
    for e in P[p].get('entries',[]):
        n+=1
        k=f"{e.get('base')}|{e.get('exponent')}"
        idx.setdefault(k,[]).append({
          'id':e.get('id'),'status':e.get('status'),'sourceFile':e.get('sourceFile'),
          'weight':e.get('weight'),'parsedFactorization':e.get('parsedFactorization'),
          'digitCount':e.get('digitCount'),'originalDigitCount':e.get('originalDigitCount'),
          'smallestCompositeDigits':e.get('smallestCompositeDigits'),
          'largestCompositeDigits':e.get('largestCompositeDigits'),
          'nfsClaims':len(e.get('nfsClaims') or []),'factorSubmissions':len(e.get('factorSubmissions') or []),
          'updatedAt':e.get('updatedAt'),'createdAt':e.get('createdAt')})
out={'retrieved_utc':ts,'n_entries':n,'n_keys':len(idx),'index':idx}
json.dump(out,open('datasets/m1/opntracker_index_m1.json','w'))
print("entries",n,"keys",len(idx))

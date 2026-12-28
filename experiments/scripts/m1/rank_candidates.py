#!/usr/bin/env python3
import json,gmpy2,csv
from collections import Counter
pool={}
for fn in ('datasets/m1/factordb_pool.json','datasets/m1/factordb_pool2.json'):
    for r in json.load(open(fn)): pool[r['line']]=r
recs=[]
for r in pool.values():
    q=int(r['q']); q1=q+1; q1p=bool(gmpy2.is_prime(q1))
    c=int(r['c']); prod=1; known=[]
    for f,e in r.get('fd_factors',[]):
        v=int(f)
        if v==c: continue                       # FactorDB echoes the composite itself
        if not gmpy2.is_prime(v): continue      # composite cofactor is NOT a known prime
        prod*=v**int(e); known.append({'digits':len(f),'exp':int(e),'prime':True})
    rem=c//prod if prod and c%prod==0 else c
    recs.append({'line':r['line'],'p_digits':len(r['p']),'q':q,'q_plus_1':q1,'q1_prime':q1p,
      'c_digits':r['c_digits'],'fd_status':r['fd_status'],'known_factor_count':len(known),
      'known_factors':known,'known_digits':sum(k['digits'] for k in known),
      'residual_digits':len(str(rem)),'residual':str(rem),
      'tracker_class':r.get('tracker_class'),'tracker_source':r.get('tracker_source'),
      'possible_min_factor':(q1+1) if q1p else 2})
unres=[r for r in recs if r['fd_status'] in ('C','CF')]
unres.sort(key=lambda r:(r['residual_digits'], -r['known_factor_count'], not r['q1_prime'], r['p_digits'], r['q']))
for i,r in enumerate(unres,1): r['rank']=i
cols=['rank','line','p_digits','q','q_plus_1','q1_prime','c_digits','fd_status','known_factor_count','known_digits','residual_digits','possible_min_factor','tracker_class','tracker_source']
with open('M1_TOP_20_CANDIDATES.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=cols,extrasaction='ignore'); w.writeheader()
    for r in unres[:40]: w.writerow(r)
json.dump(unres,open('datasets/m1/ranked_candidates.json','w'))
print("unresolved:",len(unres),"| C:",sum(r['fd_status']=='C' for r in unres),"CF:",sum(r['fd_status']=='CF' for r in unres))
print("residual digits min/max:",min(r['residual_digits'] for r in unres),max(r['residual_digits'] for r in unres))
for r in unres[:14]:
    print(r['rank'],"line",r['line'],"p",r['p_digits'],"q",r['q'],"q1p",r['q1_prime'],"c",r['c_digits'],r['fd_status'],"known",r['known_digits'],"resid",r['residual_digits'])

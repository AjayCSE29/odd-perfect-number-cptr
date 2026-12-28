import json,gmpy2
from gmpy2 import mpz,is_prime
# load classification for p,q,c
cls={r['line']:r for r in json.load(open('branch-analysis/m1_t2300_classification.json'))}
pool={}
for fn in ('datasets/m1/factordb_pool.json','datasets/m1/factordb_pool2.json'):
    for r in json.load(open(fn)): pool[r['line']]=r
def phi(p,q):
    # q+1 prime assumed
    n=q+1
    return sum(mpz(p)**k for k in range(n))
out={}
for line in (1425,1472,1436):
    r=cls[line]; fd=pool[line]
    p=int(r['p']); q=int(r['q']); c=int(r['c'])
    q1=q+1
    ph=phi(p,q)
    known=[]; prod=1
    for f,e in fd.get('fd_factors',[]):
        v=int(f)
        if v==c: continue
        if is_prime(v):
            known.append({'value':str(v),'digits':len(f),'exp':int(e)})
            prod*=v**int(e)
    resid=c//prod if prod and c%prod==0 else c
    out[line]={'p':str(p),'q':q,'q1':q1,'q1_prime':bool(is_prime(q1)),'c':str(c),'c_digits':len(str(c)),
      'fd_status':fd['fd_status'],'known':known,'residual':str(resid),'residual_digits':len(str(resid)),
      'c_divides_Phi': (ph % c == 0),'Phi_digits':len(str(ph)),
      'residual_probable_prime':bool(is_prime(resid)) if resid>1 else None}
    print(line, out[line]['c_digits'], out[line]['fd_status'], 'known',[k['digits'] for k in known], 'resid',out[line]['residual_digits'],'c|Phi',out[line]['c_divides_Phi'],'resid prime?',out[line]['residual_probable_prime'])
json.dump(out,open('datasets/m1/finalists_raw.json','w'),indent=1)

#!/usr/bin/env python3
import csv,json,subprocess,time,os,re,threading,urllib.request,urllib.parse,math,datetime
ROOT=os.path.expanduser('~/Ajay-construction'); ECM=f'{ROOT}/factorization/ecm/ecm'
UA={'User-Agent':'Mozilla/5.0 (research; AjayConstruction M2)'}
cls={r['line']:r for r in json.load(open(f'{ROOT}/branch-analysis/m1_t2300_classification.json'))}
rows=list(csv.DictReader(open(f'{ROOT}/M1_TOP_20_CANDIDATES.csv')))
def fd(n):
    u='https://factordb.com/api?query='+urllib.parse.quote(str(n))
    try:
        return json.load(urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=90))
    except Exception as e:
        return {'status':'ERR','error':str(e),'factors':[]}
def trial(n,limit=1000000):
    if n%2==0: return 2
    d=3
    while d<=limit and d*d<=n:
        if n%d==0: return d
        d+=2
    return None
def ecm_run(kind,n,b1,b2,curves,timeout=120):
    args=[ECM]+(['-pm1'] if kind=='pm1' else ['-pp1'] if kind=='pp1' else [])+[str(b1),str(b2)]
    if kind=='ecm': args=[ECM,'-c',str(curves),str(b1),str(b2)]
    t0=time.perf_counter()
    try:
        r=subprocess.run(args,input=str(n)+'\n',capture_output=True,text=True,timeout=timeout,env={**os.environ,'OMP_NUM_THREADS':'1'})
        txt=r.stdout+r.stderr; timed=False
    except subprocess.TimeoutExpired as e:
        txt=((e.stdout or b'')+(e.stderr or b'')).decode() if isinstance(e.stdout,bytes) else ''
        timed=True
    dt=time.perf_counter()-t0
    facs=[int(x) for x in re.findall(r'Factor found in step \d: (\d+)',txt)]
    runs=[int(x) for x in re.findall(r'Run (\d+) out of',txt)]
    return {'kind':kind,'found':bool(facs),'factors':facs,'curves':max(runs) if runs else curves,
            'wall_s':round(dt,3),'timed_out':timed}
def process(row):
    line=int(row['line']); r=cls[line]; p=int(r['p']); q=r['q']; c=int(r['c'])
    rec={'line':line,'p_digits':len(r['p']),'q':q,'c_digits':r['c_digits'],'fd':fd(c)}
    # trial division
    f=trial(c); rec['trial_factor']=str(f) if f else None
    # p-1 / p+1
    rec['pm1']=ecm_run('pm1',c,100000,1000000,1)
    rec['pp1']=ecm_run('pp1',c,100000,1000000,1)
    # ECM
    rec['ecm']=ecm_run('ecm',c,100000,10000000,20,timeout=180)
    rec['wall_s']=round(rec['pm1']['wall_s']+rec['pp1']['wall_s']+rec['ecm']['wall_s'],3)
    return rec
res=[None]*len(rows)
def work(i): res[i]=process(rows[i])
t0=time.perf_counter()
ths=[threading.Thread(target=work,args=(i,)) for i in range(len(rows))]
for t in ths: t.start()
for t in ths: t.join()
wall=time.perf_counter()-t0
out={'utc':datetime.datetime.utcnow().isoformat()+'Z','n':len(rows),'wall_s':round(wall,3),
     'core_seconds_est':round(sum(r['wall_s'] for r in res),1),'results':res}
json.dump(out,open(f'{ROOT}/benchmarks/m2/results/top40_screening.json','w'),indent=1)
from collections import Counter
print("wall",wall,"core-s",out['core_seconds_est'])
print("FD statuses:",Counter(r['fd'].get('status') for r in res))
print("found ecm:",[(r['line'],r['ecm']['factors']) for r in res if r['ecm']['found']])
print("found pm1/pp1:",[(r['line'],r['pm1']['factors'],r['pp1']['factors']) for r in res if r['pm1']['found'] or r['pp1']['found']])
print("trial factors:",[(r['line'],r['trial_factor']) for r in res if r['trial_factor']])

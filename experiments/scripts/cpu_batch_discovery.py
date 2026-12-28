import subprocess,time,json,os,concurrent.futures,re
ECM=os.path.expanduser('~/Ajay-construction/factorization/ecm/ecm')
cfg={40:(3000,2000,12),50:(11000,2000,12),60:(50000,2000,12),70:(250000,1000,4)}
out={}
for k,(b1,ef,nn) in cfg.items():
    fac=json.load(open(f'benchmarks/data/discovery_{k}_factors.json'))[:nn]
    nums=[str(x['N']) for x in fac]
    def run(item):
        i,N=item; t0=time.perf_counter()
        env=dict(os.environ); env['OMP_NUM_THREADS']='1'
        try:
            r=subprocess.run([ECM,'-c',str(ef),str(b1),str(b1*100)],input=N+'\n',
                capture_output=True,text=True,timeout=180,env=env)
            so=r.stdout
        except subprocess.TimeoutExpired:
            so=''
        dt=time.perf_counter()-t0
        found=[int(x) for x in re.findall(r'Factor found in step \d: (\d+)',so)]
        ok=any(f in (fac[i]['p'],fac[i]['q']) for f in found)
        return {'i':i,'found':bool(found),'known_factor_found':ok,'wall_s':round(dt,3)}
    t0=time.perf_counter()
    with concurrent.futures.ThreadPoolExecutor(max_workers=len(nums)) as ex:
        recs=list(ex.map(run,list(enumerate(nums))))
    wall=time.perf_counter()-t0
    out[k]={'b1':b1,'b2':b1*100,'effort':ef,'n':len(nums),'found':sum(r['found'] for r in recs),
            'verified_known':sum(r['known_factor_found'] for r in recs),'batch_wall_s':round(wall,3),
            'per_number':recs}
    print(f"k={k} B1={b1} E={ef} found={out[k]['found']}/{len(nums)} verified={out[k]['verified_known']} batch_wall={wall:.2f}s",flush=True)
json.dump(out,open('benchmarks/results/cpu_batch_discovery.json','w'),indent=1)

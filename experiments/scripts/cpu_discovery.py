import subprocess,time,re,json,os,sys
ECM=os.path.expanduser('~/Ajay-construction/factorization/ecm/ecm')
cfg={40:(3000,500,6),50:(11000,500,6),60:(50000,300,6),70:(250000,120,4)}
out={}
for k,(b1,ef,nn) in cfg.items():
    nums=[l.strip() for l in open(f'benchmarks/data/discovery_{k}.txt') if l.strip()][:nn]
    recs=[]
    for N in nums:
        t0=time.perf_counter()
        try:
            r=subprocess.run([ECM,'-c',str(ef),str(b1),str(b1*100)],input=N+'\n',
                             capture_output=True,text=True,timeout=95)
            so=r.stdout; er=r.stderr; rc=r.returncode
        except subprocess.TimeoutExpired as e:
            so=(e.stdout or b'').decode() if isinstance(e.stdout,bytes) else (e.stdout or '')
            er=''; rc=124
        dt=time.perf_counter()-t0
        found='Factor found' in so
        runs=[int(x) for x in re.findall(r'Run (\d+) out of',so)]
        curves=(max(runs) if runs else ef)
        rec={'bits':len(N)*0+int(N).bit_length(),'found':found,'curves':curves,'wall_s':round(dt,3),'rc':rc}
        recs.append(rec)
    tot=sum(r['wall_s'] for r in recs); cur=sum(r['curves'] for r in recs); fnd=sum(r['found'] for r in recs)
    out[k]={'b1':b1,'b2':b1*100,'effort':ef,'attempted':len(nums),'found':fnd,
            'wall_s':round(tot,3),'curves':cur,'cpu_curves_per_s':round(cur/tot,2) if tot else None,
            'per_number':recs}
    print(f"k={k} B1={b1} found={fnd}/{len(nums)} wall={tot:.2f}s curves={cur} c/s={out[k]['cpu_curves_per_s']}",flush=True)
json.dump(out,open('benchmarks/results/cpu_discovery.json','w'),indent=1)

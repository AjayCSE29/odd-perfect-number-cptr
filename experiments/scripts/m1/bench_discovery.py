#!/usr/bin/env python3
import subprocess,time,os,json,re,threading
ROOT=os.path.expanduser('~/Ajay-construction')
ECM=f'{ROOT}/factorization/ecm/ecm'; GPU=f'{ROOT}/factorization/ecmongpu/build256/bin/cuda-ecm'
def run_cpu(k,b1,effort,n):
    nums=[l.strip() for l in open(f'{ROOT}/benchmarks/data/discovery_{k}.txt') if l.strip()][:n]
    res=[None]*len(nums)
    def work(i,N):
        env=dict(os.environ); env['OMP_NUM_THREADS']='1'
        t0=time.perf_counter()
        r=subprocess.run([ECM,'-c',str(effort),str(b1),str(b1*100)],input=N+'\n',capture_output=True,text=True,env=env)
        dt=time.perf_counter()-t0
        txt=r.stdout+r.stderr
        runs=[int(x) for x in re.findall(r'Run (\d+) out of',txt)]
        res[i]={'found':'Factor found' in txt,'curves':max(runs) if runs else effort,'wall_s':round(dt,3)}
    ths=[threading.Thread(target=work,args=(i,N)) for i,N in enumerate(nums)]
    t0=time.perf_counter()
    for t in ths: t.start()
    for t in ths: t.join()
    wall=time.perf_counter()-t0
    return {'k':k,'b1':b1,'effort':effort,'n':len(nums),'found':sum(r['found'] for r in res),
            'curves':sum(r['curves'] for r in res),'wall_s':round(wall,3),'per_number':res}
def run_gpu(k,b1,effort,n):
    nums=[l.strip() for l in open(f'{ROOT}/benchmarks/data/discovery_{k}.txt') if l.strip()][:n]
    inp=f'{ROOT}/benchmarks/m1/data/disc_{k}_gpu.txt'
    with open(inp,'w') as f:
        for i,N in enumerate(nums,1): f.write(f"{i} {N}\n")
    cfg=f'{ROOT}/benchmarks/m1/configs/disc_{k}_gpu.ini'
    open(cfg,'w').write(f"""[general]
mode = file
loglevel = 3
random = false
logfile = {cfg[:-4]}.log
[file]
input = {inp}
output = {cfg[:-4]}.out
output_abandoned = {cfg[:-4]}.abandoned
[cuda]
streams = 1
threads_per_block = 128
use_const_memory = true
[ecm]
find_all_factors = false
powersmooth = true
b1 = {b1}
b2 = {b1*100}
effort = {effort}
curve_gen = 2
stage1.check_all = true
stage2.check_all = true
stage2.enabled = true
""")
    t0=time.perf_counter(); subprocess.run([GPU,'-c',cfg],capture_output=True,text=True); wall=time.perf_counter()-t0
    out=open(cfg[:-4]+'.out',errors='replace').read().splitlines()
    found=sum(1 for l in out if len(l.split())>=2 and l.split()[1]!='1')
    log=open(cfg[:-4]+'.log',errors='replace').read()
    m=re.findall(r'Total\] Stage 1&2 Performance: (\d+) curves in (\d+)ms',log)
    return {'k':k,'b1':b1,'effort':effort,'n':len(nums),'found':found,'nominal_curves':len(nums)*effort,
            'wall_s':round(wall,3),'log_progress':m[-1] if m else None}
out={}
for k,b1,eff,n in [(50,11000,2000,12),(60,50000,2000,12)]:
    print("CPU",k,flush=True); out[f'cpu_{k}']=run_cpu(k,b1,eff,n); print(out[f'cpu_{k}'],flush=True)
    print("GPU",k,flush=True); out[f'gpu_{k}']=run_gpu(k,b1,eff,n); print(out[f'gpu_{k}'],flush=True)
json.dump(out,open(f'{ROOT}/benchmarks/m1/results/discovery.json','w'),indent=1)
print("done")

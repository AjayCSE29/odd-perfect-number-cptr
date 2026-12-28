#!/usr/bin/env python3
import subprocess,time,os,json,re,statistics,threading
ROOT=os.path.expanduser('~/Ajay-construction')
ECM=f'{ROOT}/factorization/ecm/ecm'
GPU=f'{ROOT}/factorization/ecmongpu/build256/bin/cuda-ecm'
NUMBS=[l.strip() for l in open(f'{ROOT}/benchmarks/m1/data/hard28.txt') if l.strip()]
B1,B2,CURVES=11000,1100000,1024
def cpu_worker(nums):
    env=dict(os.environ); env['OMP_NUM_THREADS']='1'
    tot=0; found=0
    for N in nums:
        r=subprocess.run([ECM,'-c',str(CURVES),str(B1),str(B2)],input=N+'\n',
                         capture_output=True,text=True,env=env)
        if 'Factor found' in r.stdout: found+=1
        runs=[int(x) for x in re.findall(r'Run (\d+) out of',r.stdout)]
        tot += max(runs) if runs else CURVES
    return tot,found
def run_cpu(W):
    chunks=[NUMBS[i::W] for i in range(W)]
    res=[None]*W
    def work(i): res[i]=cpu_worker(chunks[i])
    ths=[threading.Thread(target=work,args=(i,)) for i in range(W)]
    t0=time.perf_counter()
    for t in ths: t.start()
    for t in ths: t.join()
    wall=time.perf_counter()-t0
    curves=sum(r[0] for r in res); found=sum(r[1] for r in res)
    return {'workers':W,'wall_s':round(wall,3),'curves':curves,'curves_per_s':round(curves/wall,2),
            'core_seconds':round(W*wall,2),'found':found}
def gpu_run(effort, sample=False):
    cfg=f'{ROOT}/benchmarks/m1/configs/gpu_e{effort}.ini'
    open(cfg,'w').write(f"""[general]
mode = file
loglevel = 3
random = false
logfile = {cfg[:-4]}.log
[file]
input = {ROOT}/benchmarks/m1/data/hard28_coecm.txt
output = {cfg[:-4]}.out
output_abandoned = {cfg[:-4]}.abandoned
[cuda]
streams = 1
threads_per_block = 128
use_const_memory = true
[ecm]
find_all_factors = false
powersmooth = true
b1 = {B1}
b2 = {B2}
effort = {effort}
curve_gen = 2
stage1.check_all = true
stage2.check_all = true
stage2.enabled = true
""")
    samp=[]
    stop=False
    if sample:
        def sampler():
            while not stop:
                try:
                    o=subprocess.check_output(['nvidia-smi','--query-gpu=utilization.gpu,memory.used,power.draw','--format=csv,noheader,nounits'],text=True).strip()
                    samp.append([float(x) for x in o.split(',')])
                except: pass
                time.sleep(0.5)
        th=threading.Thread(target=sampler); th.start()
    t0=time.perf_counter()
    r=subprocess.run([GPU,'-c',cfg],capture_output=True,text=True)
    wall=time.perf_counter()-t0
    stop=True
    if sample: th.join()
    log=open(cfg[:-4]+'.log',errors='replace').read()
    m=re.findall(r'Total\] Stage 1&2 Performance: (\d+) curves in (\d+)ms',log)
    return {'effort':effort,'n':len(NUMBS),'nominal_curves':len(NUMBS)*effort,'wall_s':round(wall,3),
            'log_progress':m[-1] if m else None,'samples':samp,
            'sample_summary':({'util_mean':statistics.mean(x[0] for x in samp),'vram_max':max(x[1] for x in samp),
                               'power_mean':statistics.mean(x[2] for x in samp)} if samp else None)}
out={'config':{'B1':B1,'B2':B2,'curves_per_number':CURVES,'n':len(NUMBS)},'cpu':[],'gpu':[]}
for W in (1,4,14,28):
    print("CPU workers",W,flush=True); out['cpu'].append(run_cpu(W)); print(out['cpu'][-1],flush=True)
print("GPU short",flush=True); out['gpu'].append(gpu_run(CURVES)); print(out['gpu'][-1],flush=True)
print("GPU sustained+sample",flush=True); out['gpu'].append(gpu_run(20000,sample=True)); print(out['gpu'][-1],flush=True)
json.dump(out,open(f'{ROOT}/benchmarks/m1/results/cpu_gpu_throughput.json','w'),indent=1)
print("done")

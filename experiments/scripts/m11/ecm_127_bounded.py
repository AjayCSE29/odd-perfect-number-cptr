#!/usr/bin/env python3
import subprocess,time,os,json,re,threading
ROOT=os.path.expanduser('~/Ajay-construction')
ECM=f'{ROOT}/factorization/ecm/ecm'; GPU=f'{ROOT}/factorization/ecmongpu/build512/bin/cuda-ecm'
D=json.load(open(f'{ROOT}/benchmarks/m11/data/targets_127.json'))
CFG={20:(100000,50,200),25:(100000,50,200),30:(1000000,50,200),35:(1000000,50,200)}
def cpu(N,b1,eff,timeout=90):
    env=dict(os.environ); env['OMP_NUM_THREADS']='1'; t0=time.perf_counter(); timed=False; txt=''
    try:
        r=subprocess.run([ECM,'-c',str(eff),str(b1),str(b1*100)],input=str(N)+'\n',capture_output=True,text=True,env=env,timeout=timeout)
        txt=r.stdout+r.stderr
    except subprocess.TimeoutExpired as e:
        timed=True
        txt=((e.stdout or b'')+(e.stderr or b'')).decode() if isinstance(e.stdout,bytes) else ''
    dt=time.perf_counter()-t0
    runs=[int(x) for x in re.findall(r'Run (\d+) out of',txt)]
    return {'found':'Factor found' in txt,'curves':max(runs) if runs else eff,'wall_s':round(dt,3),'timed_out':timed}
def gpu(k,N,b1,eff,timeout=120):
    inp=f'{ROOT}/benchmarks/m11/data/g512_{k}.txt'; open(inp,'w').write(f"1 {N}\n")
    cfg=f'{ROOT}/benchmarks/m11/configs/g512_{k}.ini'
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
effort = {eff}
curve_gen = 2
stage1.check_all = true
stage2.check_all = true
stage2.enabled = true
""")
    for s in ('out','log'): 
        try: os.remove(cfg[:-4]+'.'+s)
        except: pass
    t0=time.perf_counter(); timed=False
    try: subprocess.run([GPU,'-c',cfg],capture_output=True,text=True,timeout=timeout)
    except subprocess.TimeoutExpired: timed=True
    dt=time.perf_counter()-t0
    out=open(cfg[:-4]+'.out',errors='replace').read() if os.path.exists(cfg[:-4]+'.out') else ''
    log=open(cfg[:-4]+'.log',errors='replace').read() if os.path.exists(cfg[:-4]+'.log') else ''
    m=re.findall(r'Total\] Stage 1&2 Performance: (\d+) curves in (\d+)ms',log)
    found=any(len(l.split())>=2 and l.split()[1] not in ('1',) for l in out.splitlines())
    return {'found':found,'nominal_curves':eff,'wall_s':round(dt,3),'timed_out':timed,'log_progress':m[-1] if m else None}
out={'config':CFG,'targets':{}}
for k in ('20','25','30','35'):
    kk=int(k); N=D[k]['N']; b1,effc,effg=CFG[kk]
    print("discovery",k,flush=True)
    c=cpu(N,b1,effc); g=gpu(k,N,b1,effg)
    out['targets'][k]={'p_digits':D[k]['p_digits'],'N_digits':127,'b1':b1,'cpu':c,'gpu':g}
    print(" ",c,"|",g,flush=True)
# throughput hard number
N=D['hard']['N']; b1=1000000
print("throughput hard CPU 28x10",flush=True)
def w(i): return cpu(N,b1,10,timeout=120)
t0=time.perf_counter(); res=[None]*28
ths=[threading.Thread(target=lambda i=i: res.__setitem__(i,w(i))) for i in range(28)]
for t in ths: t.start()
for t in ths: t.join()
wall=time.perf_counter()-t0; curves=sum(r['curves'] for r in res)
out['throughput_cpu_28']={'b1':b1,'wall_s':round(wall,3),'curves':curves,'curves_per_s':round(curves/wall,2),'found':sum(r['found'] for r in res)}
print(out['throughput_cpu_28'],flush=True)
out['throughput_gpu']=gpu('hard',N,b1,280,timeout=120)
print(out['throughput_gpu'],flush=True)
json.dump(out,open(f'{ROOT}/benchmarks/m11/results/ecm_127_bounded.json','w'),indent=1)
print("done")

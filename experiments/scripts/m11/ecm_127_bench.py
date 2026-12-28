#!/usr/bin/env python3
import subprocess,time,os,json,re,threading
ROOT=os.path.expanduser('~/Ajay-construction')
ECM=f'{ROOT}/factorization/ecm/ecm'; GPU=f'{ROOT}/factorization/ecmongpu/build256/bin/cuda-ecm'
D=json.load(open(f'{ROOT}/benchmarks/m11/data/targets_127.json'))
CAPS={30:(1000000,200),35:(10000000,200),40:(10000000,200),45:(100000000,60)}
def cpu(k,N,b1,eff,timeout=300):
    env=dict(os.environ); env['OMP_NUM_THREADS']='1'
    t0=time.perf_counter()
    try:
        r=subprocess.run([ECM,'-c',str(eff),str(b1),str(b1*100)],input=str(N)+'\n',capture_output=True,text=True,env=env,timeout=timeout)
        txt=r.stdout+r.stderr
    except subprocess.TimeoutExpired as e:
        txt=((e.stdout or b'')+(e.stderr or b'')).decode() if isinstance(e.stdout,bytes) else str(e.stdout or '')+str(e.stderr or '')
    dt=time.perf_counter()-t0
    runs=[int(x) for x in re.findall(r'Run (\d+) out of',txt)]
    return {'found':'Factor found' in txt,'curves':max(runs) if runs else eff,'wall_s':round(dt,3),'timed_out':dt>=timeout-1}
def gpu(k,N,b1,eff):
    inp=f'{ROOT}/benchmarks/m11/data/gpu_{k}.txt'; open(inp,'w').write(f"1 {N}\n")
    cfg=f'{ROOT}/benchmarks/m11/configs/gpu_{k}.ini'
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
    try: os.remove(cfg[:-4]+'.out')
    except: pass
    t0=time.perf_counter(); subprocess.run([GPU,'-c',cfg],capture_output=True,text=True); dt=time.perf_counter()-t0
    out=open(cfg[:-4]+'.out',errors='replace').read(); log=open(cfg[:-4]+'.log',errors='replace').read()
    m=re.findall(r'Total\] Stage 1&2 Performance: (\d+) curves in (\d+)ms',log)
    found=any(len(l.split())>=2 and l.split()[1] not in ('1',) for l in out.splitlines())
    return {'found':found,'nominal_curves':eff,'wall_s':round(dt,3),'log_progress':m[-1] if m else None}
out={'targets':{},'caps':CAPS}
for k in ('30','35','40','45'):
    kk=int(k); N=D[k]['N']; b1,eff=CAPS[kk]
    print("discovery",k,flush=True)
    c=cpu(kk,N,b1,eff); g=gpu(k,N,b1,eff)
    out['targets'][k]={'p_digits':D[k]['p_digits'],'N_digits':D[k]['digits'],'b1':b1,'effort':eff,'cpu':c,'gpu':g}
    print("  cpu",c,"gpu",g,flush=True)
N=D['hard']['N']; b1=1000000
print("throughput hard",flush=True)
def cpu_w(i): return cpu('hard',N,b1,100,timeout=300)
t0=time.perf_counter(); res=[None]*28
ths=[threading.Thread(target=lambda i=i: res.__setitem__(i,cpu_w(i))) for i in range(28)]
for t in ths: t.start()
for t in ths: t.join()
wall=time.perf_counter()-t0; curves=sum(r['curves'] for r in res)
out['throughput_cpu_28']={'b1':b1,'wall_s':round(wall,3),'curves':curves,'curves_per_s':round(curves/wall,2),'found':sum(r['found'] for r in res)}
print(out['throughput_cpu_28'],flush=True)
out['throughput_gpu']=gpu('hard',N,b1,2000)
print(out['throughput_gpu'],flush=True)
json.dump(out,open(f'{ROOT}/benchmarks/m11/results/ecm_127.json','w'),indent=1)
print("done")

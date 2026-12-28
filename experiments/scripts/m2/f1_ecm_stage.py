#!/usr/bin/env python3
import subprocess,time,os,json,re,threading,sys
ROOT=os.path.expanduser('~/Ajay-construction'); ECM=f'{ROOT}/factorization/ecm/ecm'
stage=sys.argv[1]; B1=int(sys.argv[2]); B2=int(sys.argv[3]); base=int(sys.argv[4]); cw=int(sys.argv[5])
N=open('/tmp/f1_res.txt').read().strip()
OUT=f'{ROOT}/benchmarks/m2/{stage}'; os.makedirs(OUT,exist_ok=True)
lock=threading.Lock(); stop=threading.Event(); state={'completed':0,'core_s':0.0,'found':[],'per_worker':{}}
def worker(w):
    comp=0; core=0.0; found=[]
    log=open(f'{OUT}/worker_{w:02d}.log','w')
    for i in range(cw):
        if stop.is_set(): break
        sigma=base + w*cw + i
        log.write(f"### worker {w} curve {i} sigma=1:{sigma}\n"); log.flush()
        t0=time.perf_counter()
        try:
            r=subprocess.run([ECM,'-c','1','-sigma',f'1:{sigma}',str(B1),str(B2)],
                             input=N+'\n',capture_output=True,text=True,timeout=1200,
                             env={**os.environ,'OMP_NUM_THREADS':'1'})
            txt=r.stdout+r.stderr
        except subprocess.TimeoutExpired:
            txt='TIMEOUT\n'
        dt=time.perf_counter()-t0; core+=dt; comp+=1
        log.write(txt); log.flush()
        facs=[int(x) for x in re.findall(r'Factor found in step \d: (\d+)',txt)]
        if facs:
            found.extend(facs)
            with lock:
                state['found'].extend(facs)
            stop.set()
            break
    with lock:
        state['completed']+=comp; state['core_s']+=core
        state['per_worker'][w]={'curves':comp,'core_s':round(core,3),'found':found}
    log.close()
ths=[threading.Thread(target=worker,args=(w,)) for w in range(28)]
t0=time.perf_counter()
for t in ths: t.start()
for t in ths: t.join()
wall=time.perf_counter()-t0
state.update({'stage':stage,'B1':B1,'B2':B2,'base_sigma':base,'curves_per_worker':cw,
              'curves_requested':28*cw,'wall_s':round(wall,3),'core_s':round(state['core_s'],1),
              'utc':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime())})
json.dump(state,open(f'{OUT}/stage.json','w'),indent=1)
print(json.dumps({k:state[k] for k in ('stage','B1','B2','curves_requested','completed','wall_s','core_s','found')}))

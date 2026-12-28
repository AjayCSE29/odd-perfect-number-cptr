#!/usr/bin/env python3
"""Join t2300.txt to the OPN Tracker index and emit unresolved/shortlist files."""
import json, os, csv, statistics
try:
    import gmpy2
except Exception:
    gmpy2=None
IDX='datasets/opntracker_index.json'
if not os.path.exists(IDX):
    sys.exit("run the tracker fetch first (see LITERATURE_AND_DATASET_AUDIT.md §3.4)")
idx=json.load(open(IDX))['index']
rows=[l.split() for l in open('datasets/raw/t2300.txt') if len(l.split())==3]
stat={}; unresolved=[]
for ln,(p,q,c) in enumerate(rows,1):
    es=idx.get(f"{p}|{q}")
    if not es: stat['not_in_tracker']=stat.get('not_in_tracker',0)+1; continue
    sts=[e['status'] for e in es]
    s='composite' if 'composite' in sts else ('factored' if 'factored' in sts else sts[0])
    stat[s]=stat.get(s,0)+1
    if s=='composite':
        e=min(es,key=lambda e:(e.get('smallestCompositeDigits') or 10**9))
        unresolved.append({'line':ln,'p_digits':len(p),'q':int(q),'c_digits':len(c),
            'tracker_source':e.get('sourceFile'),'smallestCompositeDigits':e.get('smallestCompositeDigits'),
            'originalDigitCount':e.get('originalDigitCount'),'c_head':c[:40]})
unresolved.sort(key=lambda r:(r['c_digits'],r['p_digits']))
json.dump({'stats':stat,'unresolved_count':len(unresolved),'unresolved_sorted':unresolved},
          open('branch-analysis/t2300_unresolved.json','w'),indent=1)
top=unresolved[:60]
for r in top:
    c=open('datasets/raw/t2300.txt').readlines()[r['line']-1].split()[2]
    r['c_head_40']=r.pop('c_head')
    r['gmpy2_probable_prime']=bool(gmpy2.is_prime(int(c))) if gmpy2 is not None else None
    r['note']='composite (probable-prime test False)' if r['gmpy2_probable_prime'] is False else 'check'
with open('branch-analysis/t2300_shortlist.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(top[0].keys())); w.writeheader()
    for r in top: w.writerow(r)
print("stats:",stat,"| unresolved:",len(unresolved))
print("median c digits:", statistics.median(r['c_digits'] for r in unresolved))

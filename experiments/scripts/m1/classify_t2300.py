import json,re,csv,collections
idx=json.load(open('datasets/m1/opntracker_index_m1.json'))['index']
rows=[]
for ln,l in enumerate(open('datasets/m1/refresh_2026-12-27/t2300.txt'),1):
    t=l.split()
    if len(t)==3: rows.append((ln,t[0],int(t[1]),t[2]))
def parse(pf):
    if not pf: return 0,0,0
    P=len(re.findall(r'P\d+',pf)); C=len(re.findall(r'C\d+',pf))
    Cdig=max([int(x) for x in re.findall(r'C(\d+)',pf)] or [0])
    return P,C,Cdig
stat=collections.Counter(); recs=[]
for ln,p,q,c in rows:
    es=idx.get(f'{p}|{q}')
    if not es:
        cls='5_not_in_tracker'; recs.append((ln,p,q,c,cls,None)); stat[cls]+=1; continue
    sts={e['status'] for e in es}
    Ps=sum(parse(e.get('parsedFactorization'))[0] for e in es)
    Cs=sum(parse(e.get('parsedFactorization'))[1] for e in es)
    best=es[0]
    if 'factored' in sts and 'composite' in sts:
        cls='6_conflicting'
    elif sts<= {'factored','removed'}:
        cls='2_factored_probable'
    elif 'composite' in sts:
        cls='3_partial' if Ps>0 else '4_unresolved'
    else:
        cls='6_conflicting'
    stat[cls]+=1; recs.append((ln,p,q,c,cls,best))
print(dict(stat))
lens=[len(c) for _,_,_,c,_,_ in recs]
import statistics
print("c_digits min/median/max",min(lens),statistics.median(lens),max(lens))
print("<=200:",sum(1 for x in lens if x<=200),"<=160:",sum(1 for x in lens if x<=160),"<=150:",sum(1 for x in lens if x<=150))
print("q distribution top:",collections.Counter(q for _,_,q,_,_,_ in recs).most_common(12))
# write compact classification
out=[{'line':ln,'p':p,'q':q,'c':c,'c_digits':len(c),'tracker_class':cls,
      'tracker_status':(best['status'] if best else None),'tracker_source':(best['sourceFile'] if best else None),
      'tracker_parsed':(best.get('parsedFactorization') if best else None),
      'tracker_smallestC':(best.get('smallestCompositeDigits') if best else None),
      'tracker_original_digits':(best.get('originalDigitCount') if best else None)}
     for ln,p,q,c,cls,best in recs]
json.dump(out,open('branch-analysis/m1_t2300_classification.json','w'))
print("wrote branch-analysis/m1_t2300_classification.json")

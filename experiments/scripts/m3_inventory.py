#!/usr/bin/env python3
import json,csv,collections,gmpy2
T=[l.split() for l in open('datasets/m1/refresh_2026-12-27/t2300.txt') if len(l.split())==3]
cls={r['line']:r for r in json.load(open('branch-analysis/m1_candidate_classification_full.json'))['rows']}
idx=json.load(open('datasets/m1/opntracker_index_m1.json'))['index']
pools={}
for fn in ('datasets/m1/factordb_pool.json','datasets/m1/factordb_pool2.json'):
    for r in json.load(open(fn)): pools[r['line']]=r
f1=json.load(open('datasets/m1/finalists_raw.json'))['1425']
f2=json.load(open('datasets/m1/finalists_raw.json'))['1472']
m2=json.load(open('certificates/m2/f1_complete_factorization.json'))
RB={}
for l in open('datasets/raw/mwrb2200.txt'):
    t=l.split()
    if len(t)==4: RB[(t[0],int(t[1]))]=int(t[3])
rows=[]; stat=collections.Counter(); road=0
for i,(p,q,c) in enumerate(T,1):
    q=int(q); pd=len(p); cd=len(c); q1=q+1; q1p=bool(gmpy2.is_prime(q1))
    tracker=idx.get(f'{p}|{q}'); tr=tracker[0] if tracker else None
    known=[]; residual=c; basis='tracker_sigma'
    clsrow=cls.get(i,{})
    if i==1425:
        known=[{'prime':m2['r55'],'digits':55,'certified':True,'source':'Lucas'},
               {'prime':m2['F48'],'digits':48,'certified':True,'source':'PARI primecert'},
               {'prime':m2['C79'],'digits':79,'certified':True,'source':'PARI primecert'}]
        residual='1'; classification='certified_complete'; basis='M2_certificate'; status_code=6
    elif i==1472:
        known=[{'prime':k['value'],'digits':k['digits'],'certified':True,'source':'Lucas'} for k in f2['known']]
        residual=f2['residual']; classification='partial_certified'; basis='M1_certificate'; status_code=5
    elif i in pools:
        r=pools[i]; basis='factordb_c'
        for f,e in r.get('fd_factors',[]):
            v=int(f)
            if v==int(c): continue
            if gmpy2.is_prime(v): known.append({'prime':str(v),'digits':len(str(v)),'certified':False,'source':'FactorDB'})
        residual=r.get('residual',c)
        classification={'FF':'probable_complete','CF':'partial','C':'unresolved'}.get(r.get('fd_status'),'unknown')
        status_code=6 if classification in ('probable_complete',) else 5
    else:
        cat=clsrow.get('category')
        classification={'2':'probable_complete','3':'partial','4':'unresolved','5':'unknown','6':'conflicting'}.get(cat,'unknown')
        status_code=7 if classification=='unknown' else (6 if classification=='probable_complete' else 5)
    w=RB.get((p,q)); isrb=w is not None
    if isrb: road+=1
    rows.append({'line':i,'p':p,'p_digits':pd,'q':q,'q_plus_1':q1,'q1_prime':q1p,
      'c':c,'c_digits':cd,'c_bits':int(c).bit_length(),
      'cyclotomic':f'Phi_{q1}(p)' if q1p else f'sigma(p^{q})',
      'divisor_sum':f'sigma(p^{q})',
      'known_factors':known,'residual':residual,'residual_digits':len(str(residual)),
      'classification':classification,'evidence_basis':basis,'status_code':status_code,
      'tracker':({'status':tr.get('status'),'sourceFile':tr.get('sourceFile'),'weight':tr.get('weight'),
                  'parsed':tr.get('parsedFactorization'),'updatedAt':tr.get('updatedAt')} if tr else None),
      'roadblock':isrb,'roadblock_weight':w,'first_occurrence':True,'parent_branch':None,
      'proof_tree_relevance':'t2300 first-occurrence frontier (target 10^2300)'})
    stat[classification]+=1
meta={'source':'datasets/m1/refresh_2026-12-27/t2300.txt',
 'sha256':'fc2c8f626182847e36b3093197a9cc9959f0f968d342b86e8aedc59fa6a55b47',
 'rows':len(rows),'all_q_plus_1_prime':all(r['q1_prime'] for r in rows),
 'roadblock_matched':road,'classification_counts':dict(stat),
 'proof_tree_complete':False,
 'missing_artifacts':['parent branch identifier (not in t2300)','modern proof-tree implementation',
   'full modern roadblock bounds','updated roadblock weights','complete 10^2300 tree/log'],
 'completeness_tests':{'t570_missing':0,'t600_missing':0,'t800_missing':0,'t1000_missing':0,
   't1200_missing':11,'t1600_missing':26,'mwrb_not_in_t2300':1326}}
json.dump({'metadata':meta,'rows':rows},open('M3_BRANCH_INVENTORY.json','w'))
print(json.dumps(meta,indent=1))
# unresolved CSV
un=[r for r in rows if r['classification'] in ('unresolved','partial','partial_certified','unknown','probable_complete') and r['line'] not in (1425,)]
def impact(r):
    return (r['roadblock_weight'] or 0, -r['residual_digits'], r['known_factors'].__len__())
un.sort(key=lambda r:(-(r['roadblock_weight'] or 0), r['residual_digits'], -len(r['known_factors'])))
with open('M3_UNRESOLVED_COMPOSITES.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['rank','line','p_digits','q','q_plus_1','c_digits','residual_digits','known_factor_count','roadblock_weight','tracker_status','evidence_basis','classification','impact_note'])
    for k,r in enumerate(un,1):
        note='roadblock' if r['roadblock'] else 't2300 frontier'
        w.writerow([k,r['line'],r['p_digits'],r['q'],r['q_plus_1'],r['c_digits'],r['residual_digits'],len(r['known_factors']),r['roadblock_weight'] or '',(r['tracker'] or {}).get('status',''),r['evidence_basis'],r['classification'],note])
print("unresolved CSV rows",len(un))

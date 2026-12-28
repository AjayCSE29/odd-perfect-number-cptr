import json,datetime,glob
idx={}; n=0
for p in range(1,213):
    d=json.load(open(f'/tmp/opnpages/{p}.json'))
    for e in d.get('entries',[]):
        n+=1
        k=f"{e.get('base')}|{e.get('exponent')}"
        idx.setdefault(k,[]).append({
          'id':e.get('id'),'status':e.get('status'),'sourceFile':e.get('sourceFile'),
          'weight':e.get('weight'),'parsedFactorization':e.get('parsedFactorization'),
          'digitCount':e.get('digitCount'),'originalDigitCount':e.get('originalDigitCount'),
          'smallestCompositeDigits':e.get('smallestCompositeDigits'),
          'largestCompositeDigits':e.get('largestCompositeDigits'),
          'nfsClaims':len(e.get('nfsClaims') or []),'factorSubmissions':len(e.get('factorSubmissions') or []),
          'updatedAt':e.get('updatedAt'),'createdAt':e.get('createdAt')})
out={'retrieved_utc':datetime.datetime.utcnow().isoformat()+'Z','n_entries':n,'n_keys':len(idx),'index':idx}
json.dump(out,open('datasets/m1/opntracker_index_m1.json','w'))
print("entries",n,"keys",len(idx))

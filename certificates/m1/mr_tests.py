#!/usr/bin/env python3
import sys
sys.path.insert(0,'certificates')
import cert_framework as cf
# Known strong pseudoprimes to the first k prime bases (published).
tests=[
 (2047,1),(1373653,2),(25326001,3),(3215031751,4),
 (2152302898747,5),(3474749660383,6),(341550071728321,7),
 (3825123056546413051,9),(318665857834031151167461,12),
]
ok=True
for n,k in tests:
    r12=cf._mr(n,cf.MR_BASES_12)
    r13=cf._mr(n,cf.MR_BASES)
    cert=cf.mr_certified(n)
    print(f"SPSP n={n} (first {k} bases): 12-base MR={r12} 13-base MR={r13} mr_certified={cert}")
    # every SPSP must be rejected as composite by the certification predicate
    if cert: ok=False; print("  ERROR: certified a known composite")
# boundary: the 12-base bound itself
n12=cf.MR_BOUND_12
print(f"12-base bound {n12}: 12-MR={cf._mr(n12,cf.MR_BASES_12)} 13-MR={cf._mr(n12,cf.MR_BASES)} mr_certified={cf.mr_certified(n12)}")
print(f"13-base bound {cf.MR_BOUND}: 13-MR={cf._mr(cf.MR_BOUND,cf.MR_BASES)} mr_certified={cf.mr_certified(cf.MR_BOUND)} (must be False: bound is strict)")
# known primes
for p in [2,3,5,7,11,41,65537,1000000007,1000000009,9999999967]:
    assert cf.mr_certified(p), p
print("known primes certified OK")
# known composites
for n in [1,4,9,15,21,25,49,341,561,1105,1729,2465,2821,6601,8911,10585]:
    assert not cf.mr_certified(n), n
print("known composites rejected OK")
print("RESULT", "PASS" if ok else "FAIL")

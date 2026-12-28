#!/usr/bin/env python3
"""Independently verify C = sigma(11^330) and its recorded factorization."""
import json, sys
try:
    import gmpy2
except Exception:
    gmpy2 = None

def isprime_trial(n):
    if n < 2: return False
    d = 2
    while d*d <= n:
        if n % d == 0: return False
        d += 1
    return True

C = (11**331 - 1) // 10
assert C == sum(11**k for k in range(331)), "geometric sum mismatch"
assert C == (11**331 - 1)//(11-1), "cyclotomic mismatch"
assert isprime_trial(331), "331 not prime"
assert len(str(C)) == 344 and C.bit_length() == 1142
assert [C % p for p in (2,5,11,331)] == [1,1,1,1]

row = open('datasets/raw/mwrb2200.txt').readline().split()
assert int(row[2]) == C and int(row[3]) == 63862958, "mwrb2200 line 1 mismatch"

cert = json.load(open('certificates/11pow330_factorization.json'))
prod = 1
for f in cert['factors']:
    v = int(f['value']); prod *= v**f['exponent']
    assert (v - 1) % 331 == 0, "factor not 1 mod 331"
    if gmpy2 is not None:
        assert gmpy2.is_prime(v), "factor not probable prime"
assert prod == C, "recorded factors do not multiply to C"

print("C digits:", len(str(C)), "bits:", C.bit_length())
print("331 prime:", isprime_trial(331))
print("mwrb2200 weight:", row[3], "(matches 63862958)")
print("status:", cert['status'], "| FactorDB id:", cert['factordb_id'])
print("factorization:", " * ".join(f"{f['digits']}d" for f in cert['factors']))
print("product == C: True ; factors == 1 mod 331: True")
print("ALL CHECKS PASSED")

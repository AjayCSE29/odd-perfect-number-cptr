# M3.1-C — F1 Reproducibility

## 1. Environment

Ubuntu 22.04.5, Lean 4.37.1, Mathlib v4.37.1 (`58f6e1ab…`), GMP-ECM 7.0.6,
PARI/GP 2.13.3, Python 3.10 with gmpy2/sympy/mpmath.

## 2. Reproduce the arithmetic

```bash
cd ~/Ajay-construction
python3 experiments/verify_candidate.py     # M0 identity check
python3 - <<'PY'
import json
m=json.load(open('certificates/m2/f1_complete_factorization.json'))
P,F,C,c,p=int(m['r55']),int(m['F48']),int(m['C79']),int(m['c']),int(m['p'])
assert P*F*C==c
assert (p*p+p+1) % c == 0
assert c%P==0 and c%(P*P)!=0
assert c%F==0 and c%(F*F)!=0
assert c%C==0 and c%(C*C)!=0
assert pow(p,3,P)==1 and p%P!=1
assert pow(p,3,F)==1 and p%F!=1
print('F1 arithmetic verified')
PY
```

## 3. Reproduce the primality certificates

```bash
gp -q <<'GP'
c=read("M2_FACTORIZATION_CERTIFICATES/p_primecert.gp");
f=read("M2_FACTORIZATION_CERTIFICATES/f1_F48_primecert.gp");
g=read("M2_FACTORIZATION_CERTIFICATES/f1_C79_primecert.gp");
print(primecertisvalid(c),primecertisvalid(f),primecertisvalid(g));
GP
python3 - <<'PY'
import json,sys; sys.path.insert(0,'certificates')
import cert_framework as cf
c=json.load(open('M2_FACTORIZATION_CERTIFICATES/P55_lucas_certificate.json'))['P55_lucas']
cf.verify(c); print('P55 Lucas verified')
PY
```

The PARI certificates were regenerated and checked in a **fresh** GP process.

> **Public erratum (2026-12-28):** the original checkpoint text wrote the cyclotomic
> divisibility test as `c % (p*p+p+1)==0`; the correct orientation is
> `(p*p+p+1) % c == 0`. The mathematical statement `c ∣ p²+p+1` in the reports is correct;
> only this reproduction snippet was mis-oriented.

## 4. Reproduce Lean

```bash
cd formalization/ajay-opn
lake build
lake env lean AjayOpn/Audit.lean
```

## 5. Independence from search

The search (M2 ECM) produced the factor. Verification uses only the saved integers and
certificates; it never reruns the search and never trusts a search log. Certificate files
and hashes are in `certificates/m31/M31_SHA256SUMS.txt`.

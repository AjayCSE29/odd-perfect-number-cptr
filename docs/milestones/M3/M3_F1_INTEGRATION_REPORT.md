# M3-D — Integration of the M2 F1 Factorisation

## 1. Original branch

- t2300 line **1425**, source `t1600` (tracker).
- Branch assumption: `p² || N` (the row has `q=2`, so the exact exponent is 2).
- `p` (136 digits) is **certified prime** by PARI/GP `primecert`.
- `σ(p²) = 1+p+p²` has 272 digits; `c` (181 digits) divides it.
- `d = σ(p²)/c` has 92 digits; `gcd(d,r)=1`; `v_r(σ(p²))=1`.

## 2. Certified factorisation

```
c = P55 · F48 · C79
```

| Prime | Digits | Certificate |
|---|---|---|
| `P55 = 1750873003478316340279547941031164036142834369489993803` | 55 | Lucas (`P55_lucas_certificate.json`) |
| `F48 = 252132821529385021815008590984116347088891551647` | 48 | PARI `primecert` |
| `C79 = 6481170166994655534079413069897739378010012542847499220409027211257025205541317` | 79 | PARI `primecert` |

Exact products verified: `F48·C79 = C127`, `P55·F48·C79 = c`.

Residues / valuations (independently recomputed):

| prime | `mod 4` | `mod 3` | `v(σ(p²))` | `v(c)` | `gcd(d, ·)` | `ord_p(·)` |
|---|---|---|---|---|---|---|
| P55 | 3 | 1 | 1 | 1 | 1 | 3 |
| F48 | 3 | 1 | 1 | 1 | 1 | 3 |
| C79 | 1 | 1 | 1 | 1 | 1 | 3 |

`q+1 = 3` is prime and `3 ∤ c`; `p ≡ 1 (mod 3)`, so the exceptional prime `3` lies in
`d`, not in `c`. Every prime factor of `c` has order 3 and is `≡1 (mod3)`.

## 3. Forced-prime implications

Assume the branch (`p² || N`, `N` odd perfect). Since `σ(p²) | σ(N) = 2N`, every odd prime
dividing `c` divides `N`:

```
P55, F48, C79  are three distinct prime divisors of N (all ≠ p).
```

- `P55 ≡ 3 (mod4)` and `F48 ≡ 3 (mod4)` cannot be the Euler prime (`≡1 mod4`); each has
  even exponent in `N`. Since `σ(p²)` supplies exactly one of each, **another component
  must contribute** `P55` (resp. `F48`). This is `f1_branch_lemma_odd` in Lean.
- `C79 ≡ 1 (mod4)` may be the Euler prime or a non-special prime. If it is not special,
  its exponent is even and another component must also contribute `C79`.

## 4. Structural change

| Item | Change |
|---|---|
| t2300 frontier nodes resolved | **+1** (line 1425) |
| Mathematical branches closed | **0** |
| New certified prime divisors forced into `N` | **3** |
| New forced extra components (conditional) | **≥2** (from P55 and F48; C79 additional unless special) |
| New roadblocks | **cannot be enumerated**: parent branch and `σ(s^b)` states are absent from the public artifacts |
| Remaining factorisation of `c` | **none** |
| Remaining mathematical work | close the forced components / the parent branch |

## 5. What this does *not* mean

Factoring `c` resolves the **composite node**. It does not close the branch: no
contradiction has been derived, and the forced components may generate new roadblocks.
No global bound is claimed.

## 6. Reproducibility

- `certificates/m2/f1_complete_factorization.json`
- `M2_FACTORIZATION_CERTIFICATES/` (p, P55, F48, C79)
- `formalization/ajay-opn/AjayOpn/F1Branch.lean` (`f1_branch_lemma_odd`)

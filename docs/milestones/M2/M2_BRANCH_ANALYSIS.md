# M2 — Branch Analysis after the F1 Factorisation

## 1. Complete F1 record (conditional on the `p² || N` branch)

```
p  = 541569960694286203976623757085362913942851398366187198235202273638
      7247118909703592581287602628494498843115962466632296791463116469182037   (136 digits, certified)
r  = 1750873003478316340279547941031164036142834369489993803                  (55 digits, certified)
F  = 252132821529385021815008590984116347088891551647                          (48 digits, certified)
C  = 6481170166994655534079413069897739378010012542847499220409027211257025205541317 (79 digits, certified)
c  = r · F · C                                                               (181 digits)
σ(p²) = c · d,   d = 92 digits,   gcd(d,r)=gcd(d,F)=gcd(d,C)=1
```

All three primes are certified (P55 Lucas; F48, C79 PARI `primecert`; `p` PARI
`primecert`). `v_r(σ)=v_F(σ)=v_C(σ)=1`.

## 2. Forced primes in a hypothetical odd perfect `N`

Assume the branch: `p² || N` and `N` odd perfect. Since `σ(p²) = 1+p+p²` divides
`σ(N) = 2N`, every odd prime factor of `σ(p²)` divides `N`. Hence

```
r, F, C  are three distinct prime divisors of N (all ≠ p).
```

So this single t2300 node forces **three specific large primes** into `N` (55, 48, 79
digits), in addition to the base `p`.

### 2.1 Two `≡3 mod 4` primes force extra components

`r ≡ 3 (mod 4)` and `F ≡ 3 (mod 4)`, with `v_r(σ)=v_F(σ)=1`. By Euler’s theorem the
special prime is `≡1 mod4`, so neither `r` nor `F` can be special; each must occur in `N`
to an **even** exponent. Since the `p²` component contributes exactly one copy of each,
some **other** prime component must also have `r | σ(s^b)` (respectively `F | σ(s^b)`).

This is exactly `f1_branch_lemma_odd` (Lean), applied twice. The two forced components
could in principle be the same `s^b`; the lemma does not assert distinctness.

### 2.2 The `≡1 mod 4` prime `C`

`C ≡ 1 (mod 4)`, so `C` **may** be the Euler special prime (odd exponent) or a
non-special prime. If `C` is not special, its exponent is even; since the `p²` component
supplies exactly one `C`, another component must contribute `C` as well. Thus either
`C` is the special prime, or a further branch is forced.

### 2.3 Multiplicative order

For `ℓ = 3`, `p ≡ 1 (mod 3)`, but `3 ∤ c`; every prime factor of `c` is `≠3`.
Direct verification gives `p³ ≡ 1 (mod X)` and `p ≢ 1 (mod X)` for `X ∈ {r,F,C}`, so

```
ord_r(p) = ord_F(p) = ord_C(p) = 3,   hence  r,F,C ≡ 1 (mod 3).
```

The exceptional prime `ℓ=3` lies in `d = σ/c`, not in `c`, and is not covered by this
congruence; it must be handled separately if `d` is used.

## 3. Proof-tree status

- The t2300 line-1425 composite `c` is **resolved**: `c = r·F·C` with all three primes
  certified. This is a **non-redundant proof-tree reduction** (the node no longer contains
  a composite).
- It is **not** a branch closure: no contradiction has been derived, and the remaining
  structure (the forced components and the rest of the OPN tree) is open.
- **No global lower bound is claimed.** In particular, `N > 10^2300` is **not** proved.

## 4. Formalisation

- `f1_branch_lemma_odd` (`AjayOpn/F1Branch.lean`) proves: if `N` is odd perfect,
  `p^a || N`, `r` is an odd prime with `r ≡ 3 (mod 4)` and `v_r(σ(p^a))` **odd**, then
  another component `s^b || N` (`s ≠ p`) has `r | σ(s^b)`.
- The `=1` specialization is `f1_branch_lemma`.
- Applying it to `r` and `F` requires the external primality certificates and the numeric
  congruence checks; those are not Lean objects (documented limitation).

## 5. Priority

An **active NFS claim** on the same 127-digit residual exists on the OPN Tracker
(“Rich Smith”, claimed 2026-12-27T00:16:10Z). FactorDB/tracker still list the residual as
unfactored at M2 query time. Our ECM result is independent and certified, but no public
priority claim is made and nothing was submitted.

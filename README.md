# Cyclotomic Proof-Tree Reduction for Odd Perfect Numbers

**Computational Number Theory, Prime-Factor Constraints, and Lean-Verified Proofs**

## RESEARCH STATUS: IN PROGRESS

**The conjecture remains unresolved.**

**The global `N > 10^2300` lower bound has NOT been established by this project.**

F1 is a completely factored first-occurrence composite from Ochem's `t2300` dataset. It
resolves one computational frontier node but does **not** close the global proof. An
independent NFS priority claim on the same residual has been reported by a third party;
**this project claims no priority of discovery**.

## 1. The problem

An odd perfect number is an odd `N` with `σ(N) = 2N`, where `σ(N)=∑_{d|N}d`. Existence is
open. Euler's structural theorem says an odd perfect number has the form

```
N = p^e m^2,  p prime, p ∤ m, p ≡ e ≡ 1 (mod 4), m odd.
```

## 2. Cyclotomic factorisation

For prime `q+1`,

```
σ(p^q) = 1 + p + ... + p^q = Φ_{q+1}(p) = (p^{q+1}-1)/(p-1).
```

Every t2300 row is `(p,q,c)` with `q+1` prime and `c` a composite factor of `Φ_{q+1}(p)`.
Hence every prime `r | c`, `r ≠ q+1`, has `ord_r(p)=q+1` and `r ≡ 1 (mod q+1)`; the
exceptional `r=q+1` case is handled separately.

## 3. Proof-tree methodology

Branches assume an exact component `p^a || N`. Since `σ(p^a) | σ(N)=2N`, odd prime factors
of `σ(p^a)` divide `N`; exact branchings, abundancy/size contradictions and certified
roadblock circumvention are used. A branch is **never** closed merely because a search
returned no factor.

## 4. Factorisation methodology

CPU GMP-ECM (primary at 127 digits), GPU co-ecm only where validated, Pollard rho/p−1/p+1
screening, and CADO-NFS only for appropriately sized survivors. M2 used CPU ECM.

## 5. Lean 4 architecture

Lean 4.37.1 + Mathlib v4.37.1. The project contains a kernel-checked Euler structural
theorem, the F1 odd-valuation branch lemma, F1 arithmetic/valuation/order checks, a
certificate module set (`AjayOpn/Certificates/`) and a 10^1735 end-game arithmetic
certificate. Audit: 37 theorems, no `sorry`/`admit`/custom axioms. PARI/Lucas primality of
the 136-digit `p` and 48/79-digit F1 factors remains **external** (Mathlib has no ECPP);
this limitation is explicit.

## 6. Existing results / milestones

- **M0** infrastructure, environment and benchmarks.
- **M1** candidate discovery, Euler theorem formalised.
- **M1.1** Miller–Rabin correction, cyclotomic audit, F1 branch theorem.
- **M2** complete F1 factorisation `c = P55 · F48 · C79`, all certified.
- **M3** historical 10^1500 baseline, t2300 inventory, modern-methodology audit, rigorous
  10^1735 end-game.
- **M3.1** certificate-first architecture, independent F1 verification, source recovery.

See `docs/milestones/` for the original reports in chronological order.

## 7. F1

`c = P55 · F48 · C79` (55+48+79 digits), all certified externally (Lucas/PARI). `P55` and
`F48` are `≡3 (mod 4)` and force additional components; `C79 ≡1 (mod 4)` may be special or
force another. Factoring `c` resolved the frontier node, not the branch.

## 8. Reproducibility

```bash
cd formalization/ajay-opn
lake build
lake env lean AjayOpn/Audit.lean
```

Certificates and verification commands are in `certificates/` and
`docs/milestones/M3.1/`. Third-party datasets are **not bundled**; see `datasets/` for
source URLs, hashes and retrieval instructions.

## 9. Citation

See `CITATION.cff`. Cite the public archive and the original external sources; do not cite
this project as proving the 10^2300 bound.

## 10. Limitations

The global theorem is open. The modern Ochem tree/implementation and inputs (`l.pf`,
`emin`), parent-branch data and complete 10^2300 records are not public; no substitute is
presented. The end-game reaches 10^1735, not 10^2300. No claim of global branch closure,
no priority claim.

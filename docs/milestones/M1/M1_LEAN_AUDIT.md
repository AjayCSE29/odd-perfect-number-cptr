# M1-B2 — Lean 4 Audit

**Project:** `formalization/ajay-opn` — Lean `4.37.1`, Mathlib `v4.37.1`
(commit `58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf`).
**Build:** `lake build` → *Build completed successfully (18455 jobs)*.
**Audit:** `lake env lean AjayOpn/Audit.lean` → 26 theorems, all reporting exactly
`[propext, Classical.choice, Quot.sound]`. Full output:
`certificates/m1/lean_axiom_audit.txt`.

## Forbidden constructs

```
grep -rnE '\bsorry\b|\badmit\b|^\s*axiom ' AjayOpn/*.lean
```

returns no theorem-level occurrence (only the phrase “no `sorry`” in a docstring).
There are **no** custom axioms.

## Definitions audited

| Definition | Intended meaning | Verdict |
|---|---|---|
| `Nat.Perfect N` (Mathlib) | sum of proper divisors = `N`, `N > 0` | standard |
| `Odd`, `Even` (Mathlib) | `∃k, n=2k+1` / `∃k, n=2k` | standard |
| `ArithmeticFunction.sigma 1 N` | sum of positive divisors | standard |
| `Nat.factorization` | prime exponent vector | standard |
| `IsEulerForm` (M0) | `N=p^e m²`, `p` prime, `e%4=1`, `p∤m`, `N` odd | predicate only; the **existence** is now `odd_perfect_euler_form` |

## Theorem inventory (26 audited)

**M0 core (`OPN.lean`)**
`sigma_one_apply'`, `perfect_iff_sigma_one_eq_two_mul`, `sigma_one_prime_pow`,
`sigma_one_prime_pow_geom`, `sigma_eleven_pow_330`, `ten_mul_sigma_eleven_pow_330`,
`sigma_one_mul_of_coprime`, `sigma_one_prime_pow_odd_iff`,
`eulerForm_exp_odd`, `eulerForm_special_prime_dvd`, `eulerForm_special_prime_odd`,
`odd_prod_of_odd`, `odd_perfect_not_square`.

**Euler (`Euler.lean`)**
`two_mul_mod_four_of_odd`, `cast_zmod4_eq_two_of_factorization_two_eq_one`,
`sigma_prime_pow_cast_zmod4`, `sum_neg_one_zmod4_even_length`,
`prime_exp_mod_four_of_factorization_two_eq_one`, `prime_dvd_prod`,
`exists_eq_one_of_sum_eq_one`, `eq_one_unique_of_sum_eq_one`,
**`odd_perfect_euler_form`**.

**Branch (`Branch.lean`)**
`perfect_sigma_dvd_two_mul`, `odd_prime_dvd_of_perfect`,
`geom_sum_dvd_pow_sub_one`, `dvd_pow_sub_one_of_dvd_geom`,
`pow_modEq_one_of_dvd_geom`.

## Hidden-assumption review

- No `fact`, `opaque`, `axiom`, `sorry`, `admit`, `native_decide`, or `unsafe` in proofs.
- Classical logic is used (`Classical.choice`), standard for this development.
- `Nat.Perfect` requires `0 < N`; the theorem `odd_perfect_euler_form` inherits it.
- The proof does **not** assume `N` is composite or any bound on `N`.
- `IsEulerForm` in M0 was only a predicate; M1's theorem is the existence statement and
  does not use `IsEulerForm` as an assumption.

## Dependencies

Lean 4.37.1, Mathlib v4.37.1 (pinned in `lean-toolchain`, `lakefile.toml`,
`lake-manifest.json`). Reproduce:

```bash
cd formalization/ajay-opn
lake build
lake env lean AjayOpn/Audit.lean
```

## Known gaps (not hidden)

1. Multiplicative-order implication `ord_r(p)=n ⇒ n ∣ r−1` is not a Lean theorem yet;
   only `p^n ≡ 1 (mod r)` is formalised.
2. Pocklington/Lucas primality certificates are Python-verified, not Lean objects.
3. The Euler theorem says nothing about existence/nonexistence of OPNs.
4. `odd_perfect_not_square` is a corollary, not a replacement for Euler's full theorem
   (which is now proved separately).

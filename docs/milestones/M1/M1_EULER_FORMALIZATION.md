# M1-B1 — Euler's Structural Theorem, Formalised

## Statement (Lean)

```lean
theorem odd_perfect_euler_form {N : ℕ} (hperf : Nat.Perfect N) (hodd : Odd N) :
    ∃ p e m : ℕ, N = p ^ e * m ^ 2 ∧ p.Prime ∧ p % 4 = 1 ∧ e % 4 = 1 ∧
      ¬ p ∣ m ∧ Odd m
```

This is `AjayOpn.odd_perfect_euler_form` in `formalization/ajay-opn/AjayOpn/Euler.lean`.
It is proved, not assumed: `#print axioms` reports only
`[propext, Classical.choice, Quot.sound]`.

## Mathematical proof

Let `N` be odd and perfect. Then `σ(N) = 2N` and `N ≠ 0`.

**(1) The 2-adic valuation of `σ(N)` is 1.**
`2N` is even but not divisible by 4 (because `N` is odd), so `v₂(σ(N)) = 1`.
In Lean this is `hfac2 : (σ 1 N).factorization 2 = 1`, obtained from
`Nat.factorization_mul`, `Nat.Prime.factorization_self`, and
`Nat.factorization_eq_zero_of_not_dvd` (using `2 ∤ N`).

**(2) Factor `σ` over the prime factors of `N`.**
By multiplicativity and the prime-power formula,

```
σ(N) = ∏_{p ∈ primeFactors N} σ(p^{e_p}),   e_p = N.factorization p.
```

Every factor is non-zero. Hence

```
1 = v₂(σ(N)) = ∑_{p} v₂(σ(p^{e_p})).
```

**(3) Each term is 0 or ≥ 1; exactly one term is 1.**
For odd `p`, `σ(p^e) = 1 + p + … + p^e` is a sum of `e+1` odd numbers, so it is odd
exactly when `e` is even. Thus

```
v₂(σ(p^{e_p})) = 0  ⇔  e_p even.
```

Since the sum of the non-negative terms is 1, exactly one term equals 1, all others are 0
(Lean: `exists_eq_one_of_sum_eq_one` and `eq_one_unique_of_sum_eq_one`). Therefore:

- exactly one exponent `e_p` is odd;
- for that `p`, `v₂(σ(p^{e_p})) = 1`.

**(4) The special prime and exponent are `1 mod 4`.**
`v₂(σ(p^e)) = 1` means `σ(p^e) ≡ 2 (mod 4)`.
Work modulo 4 (`ZMod 4`), with `p` odd:

- if `p ≡ 3 (mod 4)`, then for odd `e`, the terms pair as
  `(1 + p) + p²(1 + p) + … ≡ 0`, so `σ ≡ 0 (mod 4)` — contradiction;
- hence `p ≡ 1 (mod 4)`, and then every term is `≡ 1`, so
  `σ(p^e) ≡ e + 1 (mod 4)`. From `σ ≡ 2` we get `e ≡ 1 (mod 4)`.

Lean: `prime_exp_mod_four_of_factorization_two_eq_one`, supported by
`cast_zmod4_eq_two_of_factorization_two_eq_one`, `sigma_prime_pow_cast_zmod4`,
`sum_neg_one_zmod4_even_length`, and `two_mul_mod_four_of_odd`.

**(5) Construct `m`.**
All exponents other than `e_p` are even. Write

```
m = ∏_{q ∈ primeFactors N \ {p}} q^{e_q / 2}.
```

Then `N = p^{e_p} · m²` by `Nat.prod_factorization_pow_eq_self`. Moreover `p ∤ m`
(`p` is not among the factors of `m`, and a prime dividing a product of primes must equal
one of them), and `m` is odd (a product of odd prime powers).

## Why this is the complete theorem

The proof uses only:
prime factorisation, multiplicativity of `σ`, `σ(N) = 2N`, 2-adic valuation additivity,
the parity of `σ(p^e)`, and a mod-4 computation. No analytic input is assumed and the
Euler form is **not** a hypothesis.

## Definitions and correspondence

| Lean | Mathematics |
|---|---|
| `Nat.Perfect N` | `∑ properDivisors N = N` and `N > 0` |
| `Odd N` / `Even N` | `∃ k, N = 2k+1` / `∃ k, N = 2k` |
| `ArithmeticFunction.sigma 1 N` | `∑_{d ∣ N} d` |
| `Nat.factorization p` | exponent of prime `p` in `N` |
| `ZMod 4` | arithmetic modulo 4 |

## Supporting lemmas (all proved)

- `sigma_one_prime_pow_odd_iff` — `σ(p^e)` odd ⇔ `e` even (odd `p`).
- `two_mul_mod_four_of_odd` — `(2k) % 4 = 2` for odd `k`.
- `cast_zmod4_eq_two_of_factorization_two_eq_one` — `v₂(n)=1 ⇒ n ≡ 2 (mod 4)`.
- `sigma_prime_pow_cast_zmod4` — cast of `σ(p^e)` is the geometric sum in `ZMod 4`.
- `sum_neg_one_zmod4_even_length` — alternating sum of even length vanishes.
- `prime_exp_mod_four_of_factorization_two_eq_one` — `p ≡ e ≡ 1 (mod 4)`.
- `prime_dvd_prod`, `exists_eq_one_of_sum_eq_one`, `eq_one_unique_of_sum_eq_one`.
- `odd_perfect_euler_form` — the theorem.

## Honest scope

- The theorem is **complete** for the Euler decomposition.
- It does **not** prove anything about the existence of odd perfect numbers.
- Formalised multiplicative-order implications are in `Branch.lean` only at the level of
  `p^n ≡ 1 (mod r)`; the full `orderOf` ⇒ `n ∣ r−1` implication is derived
  mathematically in `M1_FINALISTS.md` but is not yet a Lean theorem.
- Primality certificates are verified in Python; they are **not** yet Lean objects.

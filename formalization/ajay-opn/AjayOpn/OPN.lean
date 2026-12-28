import Mathlib

/-!
# The Ajay Construction — M0 formalization

Foundational, machine-checked results about divisor sums (`σ`), prime powers,
multiplicativity, Euler's structural form for odd perfect numbers, and the
specific identity `σ(11^330) = (11^331 - 1) / 10`.

All theorems below are fully proved (no `sorry`, no `admit`, no new axioms).
-/

open scoped ArithmeticFunction.sigma
open Finset

namespace AjayOpn

/-! ## 1. Divisors and divisor sums -/

/-- `σ 1 n` is the sum of the positive divisors of `n`. -/
theorem sigma_one_apply' (n : ℕ) :
    ArithmeticFunction.sigma 1 n = ∑ d ∈ n.divisors, d :=
  ArithmeticFunction.sigma_one_apply n

/-- A number is perfect iff `σ 1 n = 2 n` (for positive `n`). -/
theorem perfect_iff_sigma_one_eq_two_mul {n : ℕ} (hn : 0 < n) :
    Nat.Perfect n ↔ ArithmeticFunction.sigma 1 n = 2 * n := by
  rw [Nat.perfect_iff_sum_divisors_eq_two_mul hn, sigma_one_apply']

/-! ## 2. Prime-power divisor sums -/

/-- For a prime `p`, `σ 1 (p^i) = 1 + p + ... + p^i`. -/
theorem sigma_one_prime_pow (p i : ℕ) (hp : p.Prime) :
    ArithmeticFunction.sigma 1 (p ^ i) = ∑ j ∈ range (i + 1), p ^ j :=
  ArithmeticFunction.sigma_one_apply_prime_pow hp

/-- Closed geometric form of the prime-power divisor sum. -/
theorem sigma_one_prime_pow_geom (p i : ℕ) (hp : p.Prime) (hp2 : 2 ≤ p) :
    ArithmeticFunction.sigma 1 (p ^ i) = (p ^ (i + 1) - 1) / (p - 1) := by
  rw [sigma_one_prime_pow p i hp, Nat.geomSum_eq hp2]

/-- Hypothesis-free numeric form for `p = 11`: `σ(11^330) = (11^331 - 1)/10`. -/
theorem sigma_eleven_pow_330 :
    ArithmeticFunction.sigma 1 (11 ^ 330) = (11 ^ 331 - 1) / 10 := by
  rw [sigma_one_prime_pow 11 330 (by norm_num)]
  simpa using Nat.geomSum_eq (m := 11) (by norm_num) 331

/-- The exact integer identity in the form used by the factorization pipeline:
`10 * σ(11^330) = 11^331 - 1`. -/
theorem ten_mul_sigma_eleven_pow_330 :
    10 * ArithmeticFunction.sigma 1 (11 ^ 330) = 11 ^ 331 - 1 := by
  have h := sigma_eleven_pow_330
  have hlt : 10 ∣ 11 ^ 331 - 1 := by
    have : (11 - 1 : ℕ) ∣ 11 ^ 331 - 1 :=
      Nat.sub_one_dvd_pow_sub_one 11 331
    simpa using this
  rw [h]
  exact Nat.mul_div_cancel' hlt

/-! ## 3. Multiplicativity of `σ` -/

/-- `σ` is multiplicative on coprime arguments. -/
theorem sigma_one_mul_of_coprime {m n : ℕ} (h : m.Coprime n) :
    ArithmeticFunction.sigma 1 (m * n) =
      ArithmeticFunction.sigma 1 m * ArithmeticFunction.sigma 1 n :=
  ArithmeticFunction.isMultiplicative_sigma.map_mul_of_coprime h

/-! ## 4. Parity of prime-power divisor sums -/

/-- For an odd prime `p`, `σ 1 (p^e)` is odd exactly when `e` is even. -/
theorem sigma_one_prime_pow_odd_iff {p e : ℕ} (hp : p.Prime) (hpo : Odd p) :
    Odd (ArithmeticFunction.sigma 1 (p ^ e)) ↔ Even e := by
  rw [sigma_one_prime_pow p e hp]
  have hodd : ∀ j ∈ range (e + 1), Odd (p ^ j) := by
    intro j _
    exact hpo.pow
  have hfilter : {x ∈ range (e + 1) | Odd (p ^ x)} = range (e + 1) := by
    ext x
    simp only [mem_filter, mem_range]
    constructor
    · rintro ⟨hx, _⟩; exact hx
    · intro hx; exact ⟨hx, hpo.pow⟩
  rw [Finset.odd_sum_iff_odd_card_odd, hfilter, card_range]
  constructor
  · rintro ⟨k, hk⟩
    exact ⟨k, by omega⟩
  · rintro ⟨k, hk⟩
    exact ⟨k, by omega⟩

/-! ## 5. Euler's structural form (predicate and basic consequences) -/

/-- Euler's form for an odd perfect number: `N = p^e * m^2` with `p` prime,
`e ≡ 1 (mod 4)`, and `p ∤ m`.  `N` is odd by construction. -/
def IsEulerForm (N p e m : ℕ) : Prop :=
  Odd N ∧ N = p ^ e * m ^ 2 ∧ p.Prime ∧ e % 4 = 1 ∧ ¬ p ∣ m

/-- The `e % 4 = 1` condition forces `e` to be odd. -/
theorem eulerForm_exp_odd {N p e m : ℕ} (h : IsEulerForm N p e m) : Odd e := by
  have he : e % 4 = 1 := h.2.2.2.1
  obtain ⟨k, hk⟩ : ∃ k, e = 4 * k + 1 := by
    refine ⟨e / 4, ?_⟩
    have := Nat.mod_add_div e 4
    omega
  exact ⟨2 * k, by omega⟩

/-- In Euler's form the special prime divides `N`. -/
theorem eulerForm_special_prime_dvd {N p e m : ℕ} (h : IsEulerForm N p e m) :
    p ∣ N := by
  rw [h.2.1]
  obtain ⟨k, hk⟩ := eulerForm_exp_odd h
  exact dvd_mul_of_dvd_left (dvd_pow_self p (by omega)) _

/-- The special prime is odd. -/
theorem eulerForm_special_prime_odd {N p e m : ℕ} (h : IsEulerForm N p e m) :
    Odd p := by
  rcases h.2.2.1.eq_two_or_odd with hp2 | hpmod
  · exfalso
    obtain ⟨k, hk⟩ := eulerForm_exp_odd h
    have he0 : 0 < e := by omega
    have h2dvd : 2 ∣ N := by
      rw [h.2.1, hp2]
      exact dvd_mul_of_dvd_left (dvd_pow_self 2 (by omega)) _
    exact (Nat.not_even_iff_odd.mpr h.1) (even_iff_two_dvd.mpr h2dvd)
  · exact Nat.odd_iff.mpr hpmod


/-! ## 6. A structural corollary: an odd perfect number is not a square -/

/-- The product of an odd-valued function over a finite set is odd. -/
theorem odd_prod_of_odd {ι : Type*} (s : Finset ι) (f : ι → ℕ)
    (h : ∀ x ∈ s, Odd (f x)) : Odd (∏ x ∈ s, f x) := by
  classical
  induction s using Finset.induction with
  | empty => simp
  | insert a s ha ih =>
      rw [Finset.prod_insert ha]
      exact Odd.mul (h a (by simp)) (ih (fun x hx => h x (by simp [hx])))

/-- **Euler-style structural corollary.** No odd perfect number is a perfect square.
If `N` were a square, every prime exponent in `N` would be even; because `σ` is
multiplicative and `σ(p^e)` is odd for even `e`, `σ(N)` would be odd, contradicting
`σ(N) = 2N`. -/
theorem odd_perfect_not_square {N : ℕ} (hperf : Nat.Perfect N) (hodd : Odd N) :
    ¬ IsSquare N := by
  intro hsq
  have hN0 : N ≠ 0 := by have := hperf.2; omega
  have hsigma : ArithmeticFunction.sigma 1 N = 2 * N :=
    (perfect_iff_sigma_one_eq_two_mul hperf.2).mp hperf
  have hprod := ArithmeticFunction.sigma_eq_prod_primeFactors_sum_range_factorization_pow_mul
      (k := 1) (n := N) hN0
  have hsigma_eq :
      ArithmeticFunction.sigma 1 N =
        ∏ p ∈ N.primeFactors,
          ∑ i ∈ range (N.factorization p + 1), p ^ i := by
    simpa using hprod
  have hfactor_odd : ∀ p ∈ N.primeFactors,
      Odd (∑ i ∈ range (N.factorization p + 1), p ^ i) := by
    intro p hp
    have hpprime : p.Prime := (Nat.mem_primeFactors.mp hp).1
    have hpodd : Odd p := by
      rcases hpprime.eq_two_or_odd' with h2 | ho
      · exfalso
        have h2dvd : 2 ∣ N := by
          have hpdvd : p ∣ N := (Nat.mem_primeFactors.mp hp).2.1
          rwa [h2] at hpdvd
        exact (Nat.not_even_iff_odd.mpr hodd) (even_iff_two_dvd.mpr h2dvd)
      · exact ho
    have heven : Even (N.factorization p) :=
      Nat.isSquare_iff_even_factorization.mp hsq p hpprime
    have hodd_sigma : Odd (ArithmeticFunction.sigma 1 (p ^ N.factorization p)) :=
      (sigma_one_prime_pow_odd_iff hpprime hpodd).mpr heven
    simpa [sigma_one_prime_pow p (N.factorization p) hpprime] using hodd_sigma
  have hOddSigma : Odd (ArithmeticFunction.sigma 1 N) := by
    rw [hsigma_eq]
    exact odd_prod_of_odd N.primeFactors _ hfactor_odd
  rw [hsigma] at hOddSigma
  exact (Nat.not_even_iff_odd.mpr hOddSigma) (even_two_mul N)

end AjayOpn

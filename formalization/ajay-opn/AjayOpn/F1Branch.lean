import Mathlib
import AjayOpn.OPN
import AjayOpn.Euler
import AjayOpn.Branch

open scoped ArithmeticFunction.sigma
open Finset

namespace AjayOpn

/-- **F1 branching lemma.**  Let `N` be odd perfect, let `p^a` be an exact prime-power
component of `N`, and let `r` be an odd prime with `r ≡ 3 (mod 4)` and
`v_r(σ(p^a)) = 1`.  Then some *other* prime component `s^b || N` (`s ≠ p`) also has
`r ∣ σ(s^b)`.

This is the formal content of the F1 “forced extra branch”: an `r ≡ 3 (mod 4)` prime
cannot be the Euler prime, so its exponent in `N` is even; the single copy contributed
by `σ(p^a)` must be matched by another component. -/
theorem f1_branch_lemma {N p a r : ℕ}
    (hperf : Nat.Perfect N) (hodd : Odd N)
    (hp : p.Prime) (ha : N.factorization p = a) (ha0 : 0 < a)
    (hr : r.Prime) (hro : Odd r) (hr4 : r % 4 = 3)
    (hv : (ArithmeticFunction.sigma 1 (p ^ a)).factorization r = 1) :
    ∃ s b : ℕ, s ≠ p ∧ s.Prime ∧ N.factorization s = b ∧ 0 < b ∧
      r ∣ ArithmeticFunction.sigma 1 (s ^ b) := by
  classical
  have hN0 : N ≠ 0 := by have := hperf.2; omega
  have hsigma : ArithmeticFunction.sigma 1 N = 2 * N :=
    (perfect_iff_sigma_one_eq_two_mul hperf.2).mp hperf
  -- Euler form
  obtain ⟨P, E, m, hN, hP, hP4, hE4, hPm, hm⟩ := odd_perfect_euler_form hperf hodd
  have hm0 : m ≠ 0 := by obtain ⟨k, hk⟩ := hm; omega
  have hrP : r ≠ P := by
    intro h
    rw [h] at hr4
    omega
  -- r does not divide P^E
  have hrpow : (P ^ E).factorization r = 0 := by
    apply Nat.factorization_eq_zero_of_not_dvd
    intro hd
    have hdP : r ∣ P := hr.dvd_of_dvd_pow hd
    have hPr : P = r := (hP.dvd_iff_eq hr.ne_one).mp hdP
    exact hrP hPr.symm
  -- r does not divide 2
  have hr2 : r ≠ 2 := by
    intro h
    obtain ⟨k, hk⟩ := hro
    rw [h] at hk
    omega
  have h2fac : (2 : ℕ).factorization r = 0 := by
    apply Nat.factorization_eq_zero_of_not_dvd
    intro hd
    rcases (by norm_num : Nat.Prime 2).eq_one_or_self_of_dvd r hd with h1 | h2
    · exact hr.ne_one h1
    · exact hr2 h2
  have hmsq : (m ^ 2).factorization r = 2 * m.factorization r := by
    rw [Nat.factorization_pow]
    simp [smul_apply]
  -- v_r(N) is even (Euler form: r ≠ P, so r comes only from m^2)
  have hvr_even : Even (N.factorization r) := by
    have hNfac : N.factorization r = (P ^ E).factorization r + (m ^ 2).factorization r := by
      rw [hN, Nat.factorization_mul (pow_ne_zero _ hP.ne_zero) (pow_ne_zero 2 hm0)]
      rfl
    rw [hrpow, hmsq] at hNfac
    exact ⟨m.factorization r, by omega⟩
  -- v_r(σ(N)) = v_r(N)
  have hsigfac : (ArithmeticFunction.sigma 1 N).factorization r = N.factorization r := by
    rw [hsigma, Nat.factorization_mul (by norm_num) hN0]
    simp [h2fac]
  -- factor σ(N) over prime factors
  have hprod : ArithmeticFunction.sigma 1 N =
      ∏ q ∈ N.primeFactors, ArithmeticFunction.sigma 1 (q ^ N.factorization q) := by
    rw [ArithmeticFunction.sigma_eq_prod_primeFactors_sum_range_factorization_pow_mul
      (k := 1) (n := N) hN0]
    apply Finset.prod_congr rfl
    intro q hq
    rw [sigma_one_prime_pow q (N.factorization q) (Nat.mem_primeFactors.mp hq).1]
    simp [mul_comm]
  have hnonzero : ∀ q ∈ N.primeFactors,
      ArithmeticFunction.sigma 1 (q ^ N.factorization q) ≠ 0 := by
    intro q hq h
    rw [ArithmeticFunction.sigma_eq_zero] at h
    exact pow_ne_zero _ (Nat.mem_primeFactors.mp hq).1.ne_zero h
  -- p is a genuine component
  have hpdvd : p ∣ N := Nat.dvd_of_factorization_pos (by omega)
  have hp_mem : p ∈ N.primeFactors := hp.mem_primeFactors hpdvd hN0
  -- the sum of v_r over components equals v_r(N)
  let T : ℕ → ℕ := fun q =>
    (ArithmeticFunction.sigma 1 (q ^ N.factorization q)).factorization r
  have hsum : ∑ q ∈ N.primeFactors, T q = N.factorization r := by
    have h := hsigfac
    rw [hprod] at h
    rw [Nat.factorization_prod hnonzero] at h
    simpa [T, Finset.sum_apply] using h
  have hterm_p : T p = 1 := by
    simp [T, ha, hv]
  have hsplit := Finset.add_sum_erase N.primeFactors T hp_mem
  rw [hterm_p, hsum] at hsplit
  let S : ℕ := ∑ q ∈ N.primeFactors.erase p, T q
  have hSne : S ≠ 0 := by
    intro hS0
    have h1 : N.factorization r = 1 := by
      dsimp [S] at hS0
      omega
    have hodd1 : Odd (N.factorization r) := by rw [h1]; norm_num
    exact (Nat.not_even_iff_odd.mpr hodd1) hvr_even
  have hex : ∃ q ∈ N.primeFactors.erase p, T q ≠ 0 := by
    by_contra h
    have hall : ∀ q ∈ N.primeFactors.erase p, T q = 0 := by
      intro q hq
      by_contra hq0
      exact h ⟨q, hq, hq0⟩
    have hS0 : S = 0 := by
      dsimp [S]
      exact Finset.sum_eq_zero (fun q hq => hall q hq)
    exact hSne hS0
  obtain ⟨q, hq, hTq⟩ := hex
  have hq_mem : q ∈ N.primeFactors := (Finset.mem_erase.mp hq).2
  have hq_ne : q ≠ p := (Finset.mem_erase.mp hq).1
  have hq_prime : q.Prime := (Nat.mem_primeFactors.mp hq_mem).1
  have hq_dvd : q ∣ N := (Nat.mem_primeFactors.mp hq_mem).2.1
  have hb0 : 0 < N.factorization q := hq_prime.factorization_pos_of_dvd hN0 hq_dvd
  have hdvd : r ∣ ArithmeticFunction.sigma 1 (q ^ N.factorization q) :=
    Nat.dvd_of_factorization_pos hTq
  exact ⟨q, N.factorization q, hq_ne, hq_prime, rfl, hb0, hdvd⟩


/-- **F1 branching lemma, odd-valuation form.**  If `v_r(σ(p^a))` is **odd** and
`r ≡ 3 (mod 4)`, then some other prime component `s^b || N` also has `r ∣ σ(s^b)`.
This strictly generalises `f1_branch_lemma` (where the valuation is `1`). -/
theorem f1_branch_lemma_odd {N p a r : ℕ}
    (hperf : Nat.Perfect N) (hodd : Odd N)
    (hp : p.Prime) (ha : N.factorization p = a) (ha0 : 0 < a)
    (hr : r.Prime) (hro : Odd r) (hr4 : r % 4 = 3)
    (hv : Odd ((ArithmeticFunction.sigma 1 (p ^ a)).factorization r)) :
    ∃ s b : ℕ, s ≠ p ∧ s.Prime ∧ N.factorization s = b ∧ 0 < b ∧
      r ∣ ArithmeticFunction.sigma 1 (s ^ b) := by
  classical
  have hN0 : N ≠ 0 := by have := hperf.2; omega
  have hsigma : ArithmeticFunction.sigma 1 N = 2 * N :=
    (perfect_iff_sigma_one_eq_two_mul hperf.2).mp hperf
  obtain ⟨P, E, m, hN, hP, hP4, hE4, hPm, hm⟩ := odd_perfect_euler_form hperf hodd
  have hm0 : m ≠ 0 := by obtain ⟨k, hk⟩ := hm; omega
  have hrP : r ≠ P := by intro h; rw [h] at hr4; omega
  have hrpow : (P ^ E).factorization r = 0 := by
    apply Nat.factorization_eq_zero_of_not_dvd
    intro hd
    have hdP : r ∣ P := hr.dvd_of_dvd_pow hd
    have hPr : P = r := (hP.dvd_iff_eq hr.ne_one).mp hdP
    exact hrP hPr.symm
  have hr2 : r ≠ 2 := by
    intro h; obtain ⟨k, hk⟩ := hro; rw [h] at hk; omega
  have h2fac : (2 : ℕ).factorization r = 0 := by
    apply Nat.factorization_eq_zero_of_not_dvd
    intro hd
    rcases (by norm_num : Nat.Prime 2).eq_one_or_self_of_dvd r hd with h1 | h2
    · exact hr.ne_one h1
    · exact hr2 h2
  have hmsq : (m ^ 2).factorization r = 2 * m.factorization r := by
    rw [Nat.factorization_pow]; simp [smul_apply]
  have hvr_even : Even (N.factorization r) := by
    have hNfac : N.factorization r = (P ^ E).factorization r + (m ^ 2).factorization r := by
      rw [hN, Nat.factorization_mul (pow_ne_zero _ hP.ne_zero) (pow_ne_zero 2 hm0)]
      rfl
    rw [hrpow, hmsq] at hNfac
    exact ⟨m.factorization r, by omega⟩
  have hsigfac : (ArithmeticFunction.sigma 1 N).factorization r = N.factorization r := by
    rw [hsigma, Nat.factorization_mul (by norm_num) hN0]
    simp [h2fac]
  have hprod : ArithmeticFunction.sigma 1 N =
      ∏ q ∈ N.primeFactors, ArithmeticFunction.sigma 1 (q ^ N.factorization q) := by
    rw [ArithmeticFunction.sigma_eq_prod_primeFactors_sum_range_factorization_pow_mul
      (k := 1) (n := N) hN0]
    apply Finset.prod_congr rfl
    intro q hq
    rw [sigma_one_prime_pow q (N.factorization q) (Nat.mem_primeFactors.mp hq).1]
    simp [mul_comm]
  have hnonzero : ∀ q ∈ N.primeFactors,
      ArithmeticFunction.sigma 1 (q ^ N.factorization q) ≠ 0 := by
    intro q hq h
    rw [ArithmeticFunction.sigma_eq_zero] at h
    exact pow_ne_zero _ (Nat.mem_primeFactors.mp hq).1.ne_zero h
  have hpdvd : p ∣ N := Nat.dvd_of_factorization_pos (by omega)
  have hp_mem : p ∈ N.primeFactors := hp.mem_primeFactors hpdvd hN0
  let T : ℕ → ℕ := fun q =>
    (ArithmeticFunction.sigma 1 (q ^ N.factorization q)).factorization r
  have hsum : ∑ q ∈ N.primeFactors, T q = N.factorization r := by
    have h := hsigfac
    rw [hprod] at h
    rw [Nat.factorization_prod hnonzero] at h
    simpa [T, Finset.sum_apply] using h
  have hterm_p : Odd (T p) := by
    simpa [T, ha] using hv
  have hsplit := Finset.add_sum_erase N.primeFactors T hp_mem
  rw [hsum] at hsplit
  let S : ℕ := ∑ q ∈ N.primeFactors.erase p, T q
  have hSne : S ≠ 0 := by
    intro hS0
    have heq : N.factorization r = T p := by
      dsimp [S] at hS0; omega
    have hoddN : Odd (N.factorization r) := by rw [heq]; exact hterm_p
    exact (Nat.not_even_iff_odd.mpr hoddN) hvr_even
  have hex : ∃ q ∈ N.primeFactors.erase p, T q ≠ 0 := by
    by_contra h
    have hall : ∀ q ∈ N.primeFactors.erase p, T q = 0 := by
      intro q hq; by_contra hq0; exact h ⟨q, hq, hq0⟩
    have hS0 : S = 0 := by
      dsimp [S]; exact Finset.sum_eq_zero (fun q hq => hall q hq)
    exact hSne hS0
  obtain ⟨q, hq, hTq⟩ := hex
  have hq_mem : q ∈ N.primeFactors := (Finset.mem_erase.mp hq).2
  have hq_ne : q ≠ p := (Finset.mem_erase.mp hq).1
  have hq_prime : q.Prime := (Nat.mem_primeFactors.mp hq_mem).1
  have hq_dvd : q ∣ N := (Nat.mem_primeFactors.mp hq_mem).2.1
  have hb0 : 0 < N.factorization q := hq_prime.factorization_pos_of_dvd hN0 hq_dvd
  have hdvd : r ∣ ArithmeticFunction.sigma 1 (q ^ N.factorization q) :=
    Nat.dvd_of_factorization_pos hTq
  exact ⟨q, N.factorization q, hq_ne, hq_prime, rfl, hb0, hdvd⟩

end AjayOpn

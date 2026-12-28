import Mathlib
import AjayOpn.OPN

open scoped ArithmeticFunction.sigma
open Finset

namespace AjayOpn

theorem two_mul_mod_four_of_odd {k : ℕ} (hk : Odd k) : (2 * k) % 4 = 2 := by
  have hk2 : k % 2 = 1 := Nat.odd_iff.mp hk
  have hk4 : k % 4 = 1 ∨ k % 4 = 3 := by omega
  rw [Nat.mul_mod]
  rcases hk4 with h | h <;> rw [h] <;> norm_num

theorem cast_zmod4_eq_two_of_factorization_two_eq_one {n : ℕ}
    (h : n.factorization 2 = 1) : (n : ZMod 4) = 2 := by
  have hn : n ≠ 0 := by rintro rfl; simp at h
  have h2dvd : 2 ∣ n := Nat.dvd_of_factorization_pos (by omega)
  have h4not : ¬ 4 ∣ n := by
    intro h4
    have hle : 2 ≤ n.factorization 2 := by
      have := (Nat.Prime.pow_dvd_iff_le_factorization (p := 2) (k := 2) (n := n)
        (by norm_num) hn).mp (by simpa using h4)
      simpa using this
    omega
  obtain ⟨k, rfl⟩ := h2dvd
  have hkodd : Odd k := by
    rcases Nat.even_or_odd k with hkE | hkO
    · exfalso
      obtain ⟨j, hj⟩ := hkE
      apply h4not
      rw [hj]
      exact ⟨j, by ring⟩
    · exact hkO
  have hmod4 : (2 * k) % 4 = 2 := two_mul_mod_four_of_odd hkodd
  rw [show (2 : ZMod 4) = ((2 : ℕ) : ZMod 4) by norm_num]
  rw [ZMod.natCast_eq_natCast_iff']
  simpa using hmod4

theorem sigma_prime_pow_cast_zmod4 {p e : ℕ} (hp : p.Prime) :
    ((ArithmeticFunction.sigma 1 (p ^ e) : ℕ) : ZMod 4)
      = ∑ j ∈ range (e + 1), (p : ZMod 4) ^ j := by
  rw [ArithmeticFunction.sigma_one_apply_prime_pow hp]
  push_cast
  rfl

theorem sum_neg_one_zmod4_even_length (k : ℕ) :
    (∑ j ∈ range (2 * k + 2), (-1 : ZMod 4) ^ j) = 0 := by
  induction k with
  | zero => norm_num
  | succ k ih =>
      rw [show 2 * (k + 1) + 2 = (2 * k + 2) + 2 by ring]
      rw [Finset.sum_range_succ, Finset.sum_range_succ]
      rw [ih]
      have h1 : (-1 : ZMod 4) ^ (2 * k + 2) = 1 := by
        apply Even.neg_one_pow; exact ⟨k + 1, by ring⟩
      have h2 : (-1 : ZMod 4) ^ (2 * k + 2 + 1) = -1 := by
        apply Odd.neg_one_pow; exact ⟨k + 1, by ring⟩
      rw [h1, h2]; ring

theorem prime_exp_mod_four_of_factorization_two_eq_one {p e : ℕ}
    (hp : p.Prime) (hpo : Odd p) (he : Odd e)
    (h2 : (ArithmeticFunction.sigma 1 (p ^ e)).factorization 2 = 1) :
    p % 4 = 1 ∧ e % 4 = 1 := by
  have hcast : ((ArithmeticFunction.sigma 1 (p ^ e) : ℕ) : ZMod 4) = 2 :=
    cast_zmod4_eq_two_of_factorization_two_eq_one h2
  have hpodd : p % 2 = 1 := Nat.odd_iff.mp hpo
  have hp4 : p % 4 = 1 ∨ p % 4 = 3 := by omega
  rcases hp4 with hp41 | hp43
  · have hpc : (p : ZMod 4) = 1 := by
      rw [show (1 : ZMod 4) = ((1 : ℕ) : ZMod 4) by norm_num]
      rw [ZMod.natCast_eq_natCast_iff']; simpa using hp41
    have hsum : (∑ j ∈ range (e + 1), (p : ZMod 4) ^ j) = (e + 1 : ZMod 4) := by
      have : ∀ j ∈ range (e + 1), (p : ZMod 4) ^ j = 1 := by
        intro j _; rw [hpc]; simp
      rw [Finset.sum_congr rfl this]
      simp
    have he1 : (e + 1 : ZMod 4) = 2 := by
      rw [← hsum, ← sigma_prime_pow_cast_zmod4 hp]; exact hcast
    have hemod : (e + 1) % 4 = 2 := by
      have h1 : ((e : ZMod 4) + 1) = ((e + 1 : ℕ) : ZMod 4) := by push_cast; ring
      have := congrArg ZMod.val he1
      rw [h1, ZMod.val_natCast] at this
      norm_num at this
      exact this
    have heodd : e % 2 = 1 := Nat.odd_iff.mp he
    exact ⟨hp41, by omega⟩
  · have hpc3 : (p : ZMod 4) = ((3 : ℕ) : ZMod 4) := by
      rw [ZMod.natCast_eq_natCast_iff']; simpa using hp43
    have h3 : ((3 : ℕ) : ZMod 4) = -1 := by decide
    have hpc : (p : ZMod 4) = -1 := by rw [hpc3, h3]
    have hsum : (∑ j ∈ range (e + 1), (p : ZMod 4) ^ j) = 0 := by
      obtain ⟨k, hk⟩ := he
      have hlen : e + 1 = 2 * k + 2 := by omega
      rw [hlen]
      rw [Finset.sum_congr rfl (fun j _ => by rw [hpc])]
      exact sum_neg_one_zmod4_even_length k
    have hzero : ((ArithmeticFunction.sigma 1 (p ^ e) : ℕ) : ZMod 4) = 0 := by
      rw [sigma_prime_pow_cast_zmod4 hp]; exact hsum
    rw [hcast] at hzero
    exact absurd hzero (by decide)


/-- A prime dividing a finite product divides one of the factors. -/
theorem prime_dvd_prod {p : ℕ} (hp : p.Prime) {ι : Type*} {s : Finset ι} {f : ι → ℕ}
    (h : p ∣ ∏ x ∈ s, f x) : ∃ x ∈ s, p ∣ f x := by
  classical
  induction s using Finset.induction with
  | empty =>
      rw [Finset.prod_empty] at h
      exact absurd (Nat.dvd_one.mp h) hp.ne_one
  | insert a s ha ih =>
      rw [Finset.prod_insert ha] at h
      rcases (hp.dvd_mul).mp h with h1 | h2
      · exact ⟨a, by simp, h1⟩
      · obtain ⟨x, hx, hpx⟩ := ih h2
        exact ⟨x, by simp [hx], hpx⟩

/-- A finite sum of naturals equal to `1` has a term equal to `1`. -/
theorem exists_eq_one_of_sum_eq_one {ι : Type*} [DecidableEq ι] {s : Finset ι} {f : ι → ℕ}
    (h : ∑ x ∈ s, f x = 1) : ∃ a ∈ s, f a = 1 := by
  classical
  by_contra hno
  have hzero : ∀ a ∈ s, f a = 0 := by
    intro a ha
    have hle : f a ≤ 1 := by
      have := Finset.single_le_sum (s := s) (f := f)
        (fun i _ => Nat.zero_le (f i)) ha
      omega
    by_contra hne
    exact hno ⟨a, ha, by omega⟩
  have hsum0 : (∑ x ∈ s, f x) = 0 := by
    apply Finset.sum_eq_zero
    intro x hx
    exact hzero x hx
  omega

/-- In a sum of naturals equal to `1`, a term equal to `1` is unique. -/
theorem eq_one_unique_of_sum_eq_one {ι : Type*} [DecidableEq ι] {s : Finset ι} {f : ι → ℕ}
    (h : ∑ x ∈ s, f x = 1) {a b : ι} (ha : a ∈ s) (hfa : f a = 1)
    (hb : b ∈ s) (hfb : f b = 1) : a = b := by
  classical
  by_contra hne
  have hrest : ∑ x ∈ s.erase a, f x = 0 := by
    have := Finset.add_sum_erase s f ha
    omega
  have hb' : b ∈ s.erase a := Finset.mem_erase.mpr ⟨Ne.symm hne, hb⟩
  have hbz : f b = 0 :=
    (Finset.sum_eq_zero_iff_of_nonneg (fun _ _ => Nat.zero_le _)).mp hrest b hb'
  omega

/-- **Euler's structural theorem.** An odd perfect number has the form
`N = p^e * m^2` with `p` an odd prime, `p ∤ m`, `p ≡ 1 (mod 4)`, `e ≡ 1 (mod 4)`,
and `m` odd. -/
theorem odd_perfect_euler_form {N : ℕ} (hperf : Nat.Perfect N) (hodd : Odd N) :
    ∃ p e m : ℕ, N = p ^ e * m ^ 2 ∧ p.Prime ∧ p % 4 = 1 ∧ e % 4 = 1 ∧
      ¬ p ∣ m ∧ Odd m := by
  classical
  have hN0 : N ≠ 0 := by have := hperf.2; omega
  have hsigma : ArithmeticFunction.sigma 1 N = 2 * N :=
    (perfect_iff_sigma_one_eq_two_mul hperf.2).mp hperf
  -- (1) the 2-adic valuation of sigma(N) is exactly 1
  have hnot2dvdN : ¬ 2 ∣ N := by
    intro h
    exact (Nat.not_even_iff_odd.mpr hodd) (even_iff_two_dvd.mpr h)
  have hNfac2 : N.factorization 2 = 0 := Nat.factorization_eq_zero_of_not_dvd hnot2dvdN
  have hfac2 : (ArithmeticFunction.sigma 1 N).factorization 2 = 1 := by
    rw [hsigma, Nat.factorization_mul (by norm_num) hN0]
    simp [Nat.Prime.factorization_self (by norm_num : Nat.Prime 2), hNfac2]
  -- (2) factor sigma(N) over the prime factors of N
  have hprod : ArithmeticFunction.sigma 1 N =
      ∏ p ∈ N.primeFactors, ArithmeticFunction.sigma 1 (p ^ N.factorization p) := by
    rw [ArithmeticFunction.sigma_eq_prod_primeFactors_sum_range_factorization_pow_mul
      (k := 1) (n := N) hN0]
    apply Finset.prod_congr rfl
    intro p hp
    rw [sigma_one_prime_pow p (N.factorization p) (Nat.mem_primeFactors.mp hp).1]
    simp [mul_comm]
  have hnonzero : ∀ p ∈ N.primeFactors,
      ArithmeticFunction.sigma 1 (p ^ N.factorization p) ≠ 0 := by
    intro p hp h
    rw [ArithmeticFunction.sigma_eq_zero] at h
    exact pow_ne_zero _ (Nat.mem_primeFactors.mp hp).1.ne_zero h
  have hsum : ∑ p ∈ N.primeFactors,
      (ArithmeticFunction.sigma 1 (p ^ N.factorization p)).factorization 2 = 1 := by
    have h := hfac2
    rw [hprod] at h
    rw [Nat.factorization_prod hnonzero] at h
    simpa [Finset.sum_apply] using h
  -- (3) every term is at most 1, and is zero exactly for even exponents
  have hle : ∀ p ∈ N.primeFactors,
      (ArithmeticFunction.sigma 1 (p ^ N.factorization p)).factorization 2 ≤ 1 := by
    intro p hp
    have := Finset.single_le_sum
      (s := N.primeFactors)
      (f := fun q => (ArithmeticFunction.sigma 1 (q ^ N.factorization q)).factorization 2)
      (fun _ _ => Nat.zero_le _) hp
    omega
  have hzero_iff : ∀ p ∈ N.primeFactors,
      ((ArithmeticFunction.sigma 1 (p ^ N.factorization p)).factorization 2 = 0 ↔
        Even (N.factorization p)) := by
    intro p hp
    have hpp : p.Prime := (Nat.mem_primeFactors.mp hp).1
    have hσnz : ArithmeticFunction.sigma 1 (p ^ N.factorization p) ≠ 0 := hnonzero p hp
    have hpo : Odd p := by
      rcases hpp.eq_two_or_odd' with h2 | ho
      · exfalso
        have hpdvd : p ∣ N := (Nat.mem_primeFactors.mp hp).2.1
        rw [h2] at hpdvd
        exact (Nat.not_even_iff_odd.mpr hodd) (even_iff_two_dvd.mpr hpdvd)
      · exact ho
    have hiff : ¬ 2 ∣ ArithmeticFunction.sigma 1 (p ^ N.factorization p) ↔
        Even (N.factorization p) := by
      rw [← even_iff_two_dvd, Nat.not_even_iff_odd]
      exact sigma_one_prime_pow_odd_iff hpp hpo
    constructor
    · intro h0
      have hnot : ¬ 2 ∣ ArithmeticFunction.sigma 1 (p ^ N.factorization p) := by
        intro hd
        have hpos : 0 < (ArithmeticFunction.sigma 1 (p ^ N.factorization p)).factorization 2 :=
          Nat.Prime.factorization_pos_of_dvd (by norm_num : Nat.Prime 2) hσnz hd
        omega
      exact hiff.mp hnot
    · intro he
      exact Nat.factorization_eq_zero_of_not_dvd (hiff.mpr he)
  -- (4) a unique prime carries an odd exponent
  obtain ⟨p0, hp0s, hp0one⟩ := exists_eq_one_of_sum_eq_one hsum
  have huniq : ∀ q ∈ N.primeFactors,
      (ArithmeticFunction.sigma 1 (q ^ N.factorization q)).factorization 2 = 1 → q = p0 := by
    intro q hq hqone
    exact eq_one_unique_of_sum_eq_one (a := q) (b := p0) hsum hq hqone hp0s hp0one
  have hp0odd : Odd (N.factorization p0) := by
    have hne : ¬ Even (N.factorization p0) := by
      intro he
      have hz := (hzero_iff p0 hp0s).mpr he
      omega
    exact Nat.not_even_iff_odd.mp hne
  have hother_even : ∀ q ∈ N.primeFactors, q ≠ p0 → Even (N.factorization q) := by
    intro q hq hqp
    have hqle := hle q hq
    have hqne1 : (ArithmeticFunction.sigma 1 (q ^ N.factorization q)).factorization 2 ≠ 1 := by
      intro h1
      exact hqp (huniq q hq h1)
    have hzero : (ArithmeticFunction.sigma 1 (q ^ N.factorization q)).factorization 2 = 0 := by
      omega
    exact (hzero_iff q hq).mp hzero
  -- (5) the special prime and exponent are 1 mod 4
  have hp0prime : p0.Prime := (Nat.mem_primeFactors.mp hp0s).1
  have hp0oddp : Odd p0 := by
    rcases hp0prime.eq_two_or_odd' with h2 | ho
    · exfalso
      have hpdvd : p0 ∣ N := (Nat.mem_primeFactors.mp hp0s).2.1
      rw [h2] at hpdvd
      exact (Nat.not_even_iff_odd.mpr hodd) (even_iff_two_dvd.mpr hpdvd)
    · exact ho
  obtain ⟨hp0mod4, he0mod4⟩ :=
    prime_exp_mod_four_of_factorization_two_eq_one hp0prime hp0oddp hp0odd hp0one
  -- (6) construct m from the even exponents
  let m : ℕ := ∏ q ∈ N.primeFactors.erase p0, q ^ (N.factorization q / 2)
  have hNprod : N = ∏ q ∈ N.primeFactors, q ^ N.factorization q := by
    rw [← Nat.prod_factorization_eq_prod_primeFactors (fun p e => p ^ e)]
    exact (Nat.prod_factorization_pow_eq_self hN0).symm
  have hsq : m ^ 2 = ∏ q ∈ N.primeFactors.erase p0, q ^ N.factorization q := by
    rw [show m = ∏ q ∈ N.primeFactors.erase p0, q ^ (N.factorization q / 2) from rfl]
    rw [← Finset.prod_pow]
    apply Finset.prod_congr rfl
    intro q hq
    have hqmem : q ∈ N.primeFactors := (Finset.mem_erase.mp hq).2
    have hqne : q ≠ p0 := (Finset.mem_erase.mp hq).1
    obtain ⟨k, hk⟩ := hother_even q hqmem hqne
    have hdiv : (k + k) / 2 = k := by omega
    rw [hk, hdiv, ← pow_mul]
    congr 1
    omega
  have hdecomp : N = p0 ^ N.factorization p0 * m ^ 2 := by
    calc
      N = ∏ q ∈ N.primeFactors, q ^ N.factorization q := hNprod
      _ = p0 ^ N.factorization p0 *
            (∏ q ∈ N.primeFactors.erase p0, q ^ N.factorization q) :=
          (Finset.mul_prod_erase N.primeFactors
            (fun q => q ^ N.factorization q) hp0s).symm
      _ = p0 ^ N.factorization p0 * m ^ 2 := by rw [hsq]
  -- (7) p0 does not divide m
  have hp0not : ¬ p0 ∣ m := by
    intro hdvd
    obtain ⟨q, hq, hpq⟩ := prime_dvd_prod hp0prime hdvd
    have hqmem : q ∈ N.primeFactors := (Finset.mem_erase.mp hq).2
    have hqne : q ≠ p0 := (Finset.mem_erase.mp hq).1
    have hqprime : q.Prime := (Nat.mem_primeFactors.mp hqmem).1
    have hp0dvdq : p0 ∣ q := hp0prime.dvd_of_dvd_pow hpq
    rcases hqprime.eq_one_or_self_of_dvd p0 hp0dvdq with h1 | heq
    · exact hp0prime.ne_one h1
    · exact hqne heq.symm
  -- (8) m is odd
  have hm_odd : Odd m := by
    apply odd_prod_of_odd
    intro q hq
    have hqmem : q ∈ N.primeFactors := (Finset.mem_erase.mp hq).2
    have hqprime : q.Prime := (Nat.mem_primeFactors.mp hqmem).1
    have hqodd : Odd q := by
      rcases hqprime.eq_two_or_odd' with h2 | ho
      · exfalso
        have hqdvd : q ∣ N := (Nat.mem_primeFactors.mp hqmem).2.1
        rw [h2] at hqdvd
        exact (Nat.not_even_iff_odd.mpr hodd) (even_iff_two_dvd.mpr hqdvd)
      · exact ho
    exact hqodd.pow
  exact ⟨p0, N.factorization p0, m, hdecomp, hp0prime, hp0mod4, he0mod4, hp0not, hm_odd⟩

end AjayOpn

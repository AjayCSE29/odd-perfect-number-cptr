import Mathlib
import AjayOpn.OPN

open scoped ArithmeticFunction.sigma
open Finset

namespace AjayOpn

/-! ## Branch and divisibility lemmas for the OPN tree -/

/-- If `N` is perfect and `r ∣ σ(N)`, then `r ∣ 2N`. -/
theorem perfect_sigma_dvd_two_mul {N r : ℕ} (hperf : Nat.Perfect N)
    (hr : r ∣ ArithmeticFunction.sigma 1 N) : r ∣ 2 * N := by
  have h : ArithmeticFunction.sigma 1 N = 2 * N :=
    (perfect_iff_sigma_one_eq_two_mul hperf.2).mp hperf
  rwa [h] at hr

/-- If `N` is perfect, `r` is an odd prime and `r ∣ σ(N)`, then `r ∣ N`. -/
theorem odd_prime_dvd_of_perfect {N r : ℕ} (hperf : Nat.Perfect N)
    (hr : r.Prime) (hro : Odd r) (hd : r ∣ ArithmeticFunction.sigma 1 N) : r ∣ N := by
  have h2N : r ∣ 2 * N := perfect_sigma_dvd_two_mul hperf hd
  rcases (hr.dvd_mul).mp h2N with h | h
  · rcases (by norm_num : Nat.Prime 2).eq_one_or_self_of_dvd r h with h1 | h2
    · exact absurd h1 hr.ne_one
    · exact absurd (by rw [h2]; exact even_two) (Nat.not_even_iff_odd.mpr hro)
  · exact h

/-- The prime-power divisor sum divides `p^n - 1` (cyclotomic divisibility). -/
theorem geom_sum_dvd_pow_sub_one {p n : ℕ} (hp : 2 ≤ p) :
    (∑ k ∈ range n, p ^ k) ∣ p ^ n - 1 := by
  have hS : (∑ k ∈ range n, p ^ k) = (p ^ n - 1) / (p - 1) :=
    Nat.geomSum_eq hp n
  have hdvd : (p - 1) ∣ p ^ n - 1 := Nat.sub_one_dvd_pow_sub_one p n
  refine ⟨p - 1, ?_⟩
  rw [hS]
  exact (Nat.div_mul_cancel hdvd).symm

/-- If `r` divides a prime-power divisor sum, then `r ∣ p^n - 1`. -/
theorem dvd_pow_sub_one_of_dvd_geom {p n r : ℕ} (hp : 2 ≤ p)
    (hr : r ∣ ∑ k ∈ range n, p ^ k) : r ∣ p ^ n - 1 :=
  dvd_trans hr (geom_sum_dvd_pow_sub_one hp)

/-- If `r` divides a prime-power divisor sum, then `p^n ≡ 1 (mod r)`. -/
theorem pow_modEq_one_of_dvd_geom {p n r : ℕ} (hp : 2 ≤ p)
    (hr : r ∣ ∑ k ∈ range n, p ^ k) : p ^ n ≡ 1 [MOD r] := by
  have hdvd : r ∣ p ^ n - 1 := dvd_pow_sub_one_of_dvd_geom hp hr
  have hp1 : 1 ≤ p ^ n := by
    have : 0 < p ^ n := pow_pos (by omega) n
    omega
  have h1 : 1 ≡ p ^ n [MOD r] := (Nat.modEq_iff_dvd' hp1).mpr hdvd
  exact h1.symm

end AjayOpn

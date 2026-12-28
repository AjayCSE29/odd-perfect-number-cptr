import Mathlib
namespace AjayOpn
def ExactValuation (n p a : ℕ) : Prop := n.factorization p = a
theorem ExactValuation.pos {n p a : ℕ} (h : ExactValuation n p a) (ha : 0 < a) : p ∣ n :=
  Nat.dvd_of_factorization_pos (by rw [h]; omega)
theorem ExactValuation.not_dvd_succ {n p a : ℕ} (hp : p.Prime) (hn : n ≠ 0)
    (h : ExactValuation n p a) : ¬ p ^ (a + 1) ∣ n := by
  intro hd
  have hle := (hp.pow_dvd_iff_le_factorization hn).mp hd
  rw [h] at hle
  omega
end AjayOpn

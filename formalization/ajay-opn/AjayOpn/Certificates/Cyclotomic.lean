import AjayOpn.OPN
import AjayOpn.Branch
namespace AjayOpn
/-- `Φ_n(p)` as the geometric sum (used for `n` prime in the t2300 rows). -/
def CyclotomicValue (p n : ℕ) : ℕ := ∑ k ∈ Finset.range n, p ^ k
theorem cyclotomic_dvd_pow_sub_one {p n : ℕ} (hp : 2 ≤ p) :
    CyclotomicValue p n ∣ p ^ n - 1 := by
  simpa [CyclotomicValue] using geom_sum_dvd_pow_sub_one hp
theorem cyclotomic_eq_sigma_prime_pow {p q : ℕ} (hp : p.Prime) :
    CyclotomicValue p (q + 1) = ArithmeticFunction.sigma 1 (p ^ q) := by
  rw [CyclotomicValue, ArithmeticFunction.sigma_one_apply_prime_pow hp]
end AjayOpn

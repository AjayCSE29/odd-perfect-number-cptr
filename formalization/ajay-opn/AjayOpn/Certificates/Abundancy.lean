import Mathlib
namespace AjayOpn
def componentAbundancy (p a : ℕ) : ℚ :=
  (∑ i ∈ Finset.range (a + 1), (p : ℚ) ^ i) / (p : ℚ) ^ a
def AbundancyBound (ab : ℚ) : Prop := ab < 2
theorem componentAbundancy_pos {p a : ℕ} (hp : 2 ≤ p) : 0 < componentAbundancy p a := by
  unfold componentAbundancy
  positivity
end AjayOpn

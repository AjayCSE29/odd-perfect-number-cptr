import Mathlib
namespace AjayOpn
structure FactorEntry where
  prime : ℕ
  exp : ℕ
deriving DecidableEq, Repr
def FactorEntry.value (e : FactorEntry) : ℕ := e.prime ^ e.exp
structure FactorizationCertificate (n : ℕ) where
  factors : List FactorEntry
  product_eq : n = (factors.map FactorEntry.value).prod
  prime : ∀ e ∈ factors, Nat.Prime e.prime
  positive : ∀ e ∈ factors, 0 < e.exp
theorem FactorizationCertificate.product {n} (c : FactorizationCertificate n) :
    n = (c.factors.map FactorEntry.value).prod := c.product_eq
theorem FactorizationCertificate.factor_prime {n} (c : FactorizationCertificate n)
    {e : FactorEntry} (he : e ∈ c.factors) : Nat.Prime e.prime := c.prime e he
end AjayOpn

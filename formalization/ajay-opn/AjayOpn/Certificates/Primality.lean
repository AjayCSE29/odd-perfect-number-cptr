import Mathlib
namespace AjayOpn
/-- A certificate is just a kernel proof of primality; there is no trusted "test". -/
structure PrimalityCertificate (n : ℕ) where
  isPrime : Nat.Prime n
theorem PrimalityCertificate.sound {n} (c : PrimalityCertificate n) : Nat.Prime n := c.isPrime
/-- Mathlib's Lucas criterion can discharge a certificate whose p-1 factorisation is supplied. -/
theorem lucas_certificate_sound (p : ℕ) (a : ZMod p)
    (ha : a ^ (p - 1) = 1)
    (hd : ∀ q : ℕ, q.Prime → q ∣ p - 1 → a ^ ((p - 1) / q) ≠ 1) : p.Prime :=
  lucas_primality p a ha hd
end AjayOpn

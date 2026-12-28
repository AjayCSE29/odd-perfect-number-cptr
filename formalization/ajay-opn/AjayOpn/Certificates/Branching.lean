import AjayOpn.F1Branch
import AjayOpn.Certificates.Valuation
namespace AjayOpn
/-- A concrete F1 transition certificate: exact parent component plus an odd valuation
of a `3 mod 4` prime. -/
structure F1BranchCertificate (N p a r : ℕ) where
  hperf : Nat.Perfect N
  hodd : Odd N
  hp : p.Prime
  hexact : ExactValuation N p a
  ha : 0 < a
  hr : r.Prime
  hro : Odd r
  hr4 : r % 4 = 3
  hval : Odd ((ArithmeticFunction.sigma 1 (p ^ a)).factorization r)
theorem F1BranchCertificate.sound {N p a r} (c : F1BranchCertificate N p a r) :
    ∃ s b : ℕ, s ≠ p ∧ s.Prime ∧ N.factorization s = b ∧ 0 < b ∧
      r ∣ ArithmeticFunction.sigma 1 (s ^ b) :=
  f1_branch_lemma_odd c.hperf c.hodd c.hp c.hexact c.ha c.hr c.hro c.hr4 c.hval
end AjayOpn

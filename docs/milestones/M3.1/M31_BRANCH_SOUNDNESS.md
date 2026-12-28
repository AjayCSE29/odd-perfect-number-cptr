# M3.1-D — Branch Soundness

## 1. Kernel theorem

```lean
structure F1BranchCertificate (N p a r : ℕ) where
  hperf : Nat.Perfect N
  hodd  : Odd N
  hp    : p.Prime
  hexact: ExactValuation N p a
  ha    : 0 < a
  hr    : r.Prime
  hro   : Odd r
  hr4   : r % 4 = 3
  hval  : Odd ((σ 1 (p^a)).factorization r)

theorem F1BranchCertificate.sound (c) :
  ∃ s b, s ≠ p ∧ s.Prime ∧ N.factorization s = b ∧ 0 < b ∧ r ∣ σ 1 (s^b)
```

Proof: `f1_branch_lemma_odd` (Euler form + parity of `v_r(N)` + multiplicativity).
Axioms: `[propext, Classical.choice, Quot.sound]`.

## 2. Elementary transition soundness

`AjayOpn.odd_prime_dvd_of_perfect` proves: if `N` is perfect, `r` is an odd prime and
`r | σ(N)`, then `r | N`. `perfect_sigma_dvd_two_mul` proves `r | σ(N) ⇒ r | 2N`.
These are the core reasons a discovered prime may be inserted into the tree.

## 3. What is not proved

No completeness theorem is claimed. `TreeCertificate.AllJustified` is only a predicate
saying every leaf carries a proof. Instantiating it requires:

- the complete modern branching specification;
- parent edges and branch ordering;
- a certified leaf status for every branch;
- the missing modern inputs (`l.pf`, `emin`) and implementation.

The public artifacts do not provide these; therefore the global coverage theorem remains
**open**. No branch is declared closed merely because a search found no factor.

# M3.1-B — Certificate-First Architecture

## 1. Separation of trust

| Layer | Component | Trusted? |
|---|---|---|
| 1. Untrusted search | ECM/PARI/FactorDB/Python search | **no** |
| 2. Certificate generation | JSON/GP/Lucas witnesses | **no** |
| 3. Certificate parsing | `certificates/cert_framework.py`, GP reader | **no** |
| 4. Independent verification | Python arithmetic + PARI `primecertisvalid` + Lean | mixed |
| 5. Lean theorem construction | `AjayOpn/**` | **kernel** |
| 6. Global composition | `TreeCertificate`, branch certificates | **kernel, only if instantiated** |

Search execution never confers a proof. A factor is accepted only after independent
certificate verification; a branch is never closed because a search returned no factor.

## 2. Lean modules (implemented)

```
AjayOpn/Certificates/Primality.lean      # PrimalityCertificate + Mathlib Lucas bridge
AjayOpn/Certificates/Factorization.lean  # exact product + positive exponents + prime fields
AjayOpn/Certificates/Cyclotomic.lean     # Φ_n(p) = geometric sum; divisibility
AjayOpn/Certificates/Valuation.lean      # exact valuation; no p^(a+1) division
AjayOpn/Certificates/Branching.lean      # F1BranchCertificate + soundness
AjayOpn/Certificates/Roadblock.lean      # closure requires an explicit proof field
AjayOpn/Certificates/Abundancy.lean      # component abundancy / bound predicates
AjayOpn/Certificates/Endgame.lean        # wraps the M3 end-game certificate
AjayOpn/Certificates/Completeness.lean   # LeafStatus/TreeCertificate spec
```

They **reuse** `AjayOpn.OPN`, `Euler`, `Branch`, `F1Branch`, `Endgame`; they do not
duplicate those theorems.

## 3. Mathlib support investigated

- `Mathlib/NumberTheory/LucasPrimality.lean`: `lucas_primality` (Lucas/Pratt criterion).
- `Mathlib/Tactic/Primality/*`: certificate producers, Pollard rho, Lucas tactic support.
- `Nat.Prime`, `Nat.factorization`, `ZMod`, order theory: used directly.
- **No ECPP checker** in Mathlib.

Consequences:

- small primes and Lucas chains can be kernel-checked;
- the 136-digit `p` and 48/79-digit F1 primes are currently **externally** certified
  (PARI `primecert`/`primecertisvalid`, our Lucas verifier); they are not promoted to Lean
  theorems. This is an explicit limitation, not an axiom.
- The Lean kernel checks the exact product, cyclotomic divisibility, valuations and orders
  (see `M31_F1_LEAN_AUDIT.md`).

## 4. No custom axioms

The project contains no `axiom`, `sorry` or `admit`. Audit: 37 theorems, all with only
`[propext, Classical.choice, Quot.sound]` (several only `propext`).

## 5. Global composition

`TreeCertificate.AllJustified` is a **definition**, not a theorem about any actual tree.
Completeness is a claim that would have to be instantiated with the full modern branching
specification and every leaf proof; the public artifacts do not permit that instantiation.

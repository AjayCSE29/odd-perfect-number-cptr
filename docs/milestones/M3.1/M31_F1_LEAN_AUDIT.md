# M3.1-C — F1 Lean Audit

## 1. Kernel-checked statements

| Lean theorem | Statement | Axioms |
|---|---|---|
| `f1_product` | `P55 * F48 * C79 = cF1` | `propext` |
| `f1_c_dvd_Phi` | `cF1 ∣ pF1^2 + pF1 + 1` | `propext` |
| `f1_P55_dvd_c`, `f1_P55_sq_not_dvd_c` | exact P55 valuation 1 in `c` | `propext` |
| `f1_F48_dvd_c`, `f1_F48_sq_not_dvd_c` | exact F48 valuation 1 in `c` | `propext` |
| `f1_C79_dvd_c`, `f1_C79_sq_not_dvd_c` | exact C79 valuation 1 in `c` | `propext` |
| `f1_order_P55`, `f1_order_P55_ne` | `p^3 % P55 = 1`, `p % P55 ≠ 1` | `propext` |
| `f1_order_F48`, `f1_order_F48_ne` | `p^3 % F48 = 1`, `p % F48 ≠ 1` | `propext` |

These are **kernel evaluations on explicit numerals**, not search outputs.

## 2. Architecture theorems

- `F1BranchCertificate.sound` — if the certificate fields hold (odd valuation,
  `r ≡ 3 mod 4`, exact parent component), then another component exists. Axioms:
  `[propext, Classical.choice, Quot.sound]`.
- `FactorizationCertificate` / `CyclotomicValue` / `ExactValuation` — reusable
  certificate structures and lemmas.
- `endgameCertificate` — wraps the M3 end-game theorems.
- `TreeCertificate.AllJustified` — a definition only; no global completeness claim.

## 3. What is *not* kernel-checked

- primality of `p`, `P55`, `F48`, `C79` (external PARI/Lucas certificates);
- the numeric F1 branch instance (it uses the external `p` prime and valuations);
- the selection/order optimisation of the end-game (interval arithmetic external);
- any global tree completeness.

No `sorry`, `admit`, `axiom`, or `native_decide` is used.

## 4. Build/audit

`lake build` → **18,479 jobs, success**. Audit → **37 theorems**, all only
`[propext, Classical.choice, Quot.sound]` (several only `propext`).
Full output: `certificates/m31/lean_axiom_audit.txt`.

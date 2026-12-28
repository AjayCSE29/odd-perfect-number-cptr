# M3.1-C — Independent F1 Certificate Verification

## 1. Objects

```
c = P55 · F48 · C79
P55 = 1750873003478316340279547941031164036142834369489993803
F48 = 252132821529385021815008590984116347088891551647
C79 = 6481170166994655534079413069897739378010012542847499220409027211257025205541317
p   = 5415699606942862039766237570853629139428513983661871982352022736387247118909703592581287602628494498843115962466632296791463116469182037
```

## 2. Verification layers

| Claim | Independent check | Result |
|---|---|---|
| `P55·F48·C79 = c` | Python bignum; Lean `f1_product` | **verified** |
| `c ∣ p²+p+1` | Python; Lean `f1_c_dvd_Phi` | **verified** |
| `P55 ∣ c`, `P55² ∤ c` | Python valuation; Lean two theorems | **verified** |
| `F48 ∣ c`, `F48² ∤ c` | Python; Lean | **verified** |
| `C79 ∣ c`, `C79² ∤ c` | Python; Lean | **verified** |
| `p³ ≡ 1 (mod P55)`, `p ≢ 1` | Python; Lean `f1_order_P55*` | **verified** |
| `p³ ≡ 1 (mod F48)`, `p ≢ 1` | Python; Lean `f1_order_F48*` | **verified** |
| `p` prime | PARI `primecert`, fresh `primecertisvalid=1` | **external cert** |
| `P55` prime | Lucas certificate, fresh verifier | **external cert** |
| `F48` prime | PARI `primecert`, fresh `primecertisvalid=1` | **external cert** |
| `C79` prime | PARI `primecert`, fresh `primecertisvalid=1` | **external cert** |
| `v_r(σ(p²)) = 1` for r=P55,F48,C79 | `gcd(d,·)=1`, `v(c)=1`; Lean square-nondivisibility | **verified** |

## 3. Conversion of PARI certificates to Lean

PARI `primecert` objects are GP expressions (Pocklington/ECPP-style data). Mathlib has
`lucas_primality` and a primality tactic, but **no ECPP certificate checker**. We did not
silently accept PARI as Lean:

- `p` (136 digits), `F48`, `C79` remain **external certificates**;
- the Lean file checks only the exact arithmetic/consequences;
- the 55-digit `P55` also remains external (Lucas JSON), though Mathlib’s Lucas theorem
  could in principle check a supplied chain.

**Limitation:** full kernel-only primality of F1 is not achieved. This is documented in
`M31_F1_LEAN_AUDIT.md`; no custom axiom is introduced.

## 4. Valuation/order consequences

`d = σ(p²)/c`, `gcd(d,·)=1`, and `c` contains each of P55,F48,C79 exactly once. Hence
`v_P55(σ)=v_F48(σ)=v_C79(σ)=1`. All three satisfy `ord_p(·)=3` and `≡1 (mod3)`.
`P55,F48 ≡3 (mod4)` and `C79 ≡1 (mod4)`; the forced-branch theorem applies to P55 and F48.

## 5. Artifacts

`certificates/m2/f1_complete_factorization.json`,
`M2_FACTORIZATION_CERTIFICATES/` (p, P55, F48, C79),
`formalization/ajay-opn/AjayOpn/F1Certificate.lean`,
`certificates/m31/lean_axiom_audit.txt`.

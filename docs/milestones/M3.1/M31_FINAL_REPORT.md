# M3.1 — Final Report

## 1. Scope and status

M3.1 improves the certificate architecture, independently verifies F1, recovers/identifies
all public proof-tree sources, and specifies the branch/end-game certificate interfaces.

**The primary objective `N > 10^2300` remains unproved.** No global completeness or target
claim is made.

## 2. Workstream results

### A — Source recovery
Available: t2300, mwrb2200, checkfacts, 540.log, efficiency, bound_on_m, abundant, E_q_k,
opn24/OddPerfect24, Rao source. **Missing:** modern implementation, `l.pf`, `emin`, complete
10^2300 log, parent branches, current roadblock closures. `540.log` is a 540-target trace.
t2300 is not a complete tree (11 t1200 and 26 t1600 rows missing; 1,326 roadblocks absent).

### B — Certificate architecture
Nine Lean modules under `AjayOpn/Certificates/` separate untrusted search from kernel
proofs. `lake build` succeeds; **37 theorems audited**, no custom axioms. Mathlib Lucas
support is used; ECPP is absent and documented.

### C — F1
Independently verified: exact product, cyclotomic divisibility, valuations, orders; PARI/Lucas
primality certificates verified in fresh processes. Lean checks the arithmetic facts and
`F1BranchCertificate.sound`. Full kernel-only primality is **not** achieved (no ECPP);
documented, not axiomatised.

### D — Branch certificates
Transition schema includes parent, assumptions, selected component, exponent, divisibility,
new primes, cofactors, justification, certificate refs, children and terminal status.
Soundness is kernel-proved for the F1 transition. Global completeness is **not** claimed.

### E — End-game
Rigorous interval/exact-arithmetic reproduction of the published `1.997859878…`,
`10^1735.67` end-game; Lean checks `abundancy < 2` and `10^1735 < product`.
This is not 10^2300; additional modern tree/roadblock/special-prime constraints are
required. Inputs were not altered.

### F — External review
Three drafts prepared (Ochem, Rao, Buzzard); nothing sent.

## 3. Acceptance criteria

| Criterion | Status |
|---|---|
| M3 results reproducible | yes (tag `m3-reconstruction-complete` preserved) |
| F1 independently verifiable | yes at arithmetic/certificate level; primality external |
| No custom axioms/sorry/admit | yes (37 audited) |
| Certificate validation independent of search | yes |
| Branch transitions justified | yes for F1; schema for general |
| Missing info identified | yes (`M31_SOURCE_RECOVERY.md`, CSV/JSON) |
| No unsupported global completeness | yes |
| 10^2300 remains primary target | yes |

## 4. Checkpoint

Branch `m3.1-certificate-architecture`, tag `m3.1-certificate-architecture`; M0–M3
checkpoints untouched. Stop for human review before M4.


## 5. Storage / compute used in M3.1

- Repository size: **21G**; root filesystem: `/dev/vda1       291G   42G  250G  15% /`.
- Source probes/downloads: ~130 MB (Rao facts), 24 MB (`540.log`), small Ochem extras.
- Lean: `lake build` 18,479 jobs; audit 37 theorems.
- No factorisation campaign, no GNSS, no new cloud instance changes.

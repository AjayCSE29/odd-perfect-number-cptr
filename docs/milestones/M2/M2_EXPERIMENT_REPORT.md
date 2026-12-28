# M2 — Controlled Production Factorisation of F1

**Result: F1 is completely factored, with all three primes rigorously certified.**
No GNFS was run. No claim is made that `N > 10^2300` has been proved.

## Phase 0 — mathematical gate

| Check | Result |
|---|---|
| Ochem provenance | t2300 line 1425, `p q c` exact; `q=2` so the component is `p²` |
| `p` prime | **certified**: PARI/GP `primecert`, fresh `primecertisvalid=1` (`p_primecert.gp`) |
| branch assumption | `q=2`: the branch assumes the exact component `p² || N` |
| known factor `r` | **55 digits**, Lucas-certified (`P55_lucas_certificate.json`) |
| `σ(p²)` | 272 digits; `c` (181 digits) divides it |
| `d = σ(p²)/c` | 92 digits |
| `gcd(d,r)` | **1** |
| `v_r(σ(p²))` | **1** (independent `while` division; `r² ∤ σ`) |
| `r mod 4` | **3** |
| F1 branch lemma applies | **yes**: odd valuation `1`, `r≡3 mod4`, `p² || N` |

Lean: the lemma was **generalised** from `v_r(σ)=1` to **any odd valuation**
(`f1_branch_lemma_odd`); the `=1` case is a special case. Build success; 28 theorems
audited, all only `[propext, Classical.choice, Quot.sound]`.

## Phase 1 — top-40 screening (cap 4 CPU-h)

- Live FactorDB status for all 40: 38 `C`, 2 `CF` (F1 and F2).
- Trial division to 10⁶, p−1/p+1 at B1=10⁵, ECM B1=10⁵ (20 curves) on each.
- **No factor found**; **192.1 core-seconds** (0.053 CPU-h), wall 9.3 s.
- Updated list: `M2_TOP_CANDIDATES.csv` (F1 resolved, 39 unresolved).

## Phase 2 — F1 production ECM (cap 33 CPU-h)

Target: the **127-digit residual** `C127 = c / P55`. Primary engine: CPU GMP-ECM.
No GPU (M1.1 showed co-ecm BW512 is slower than one CPU core on 127 digits).

Each curve was run as an explicit, reproducible command:

```
OMP_NUM_THREADS=1 ecm -c 1 -sigma 1:<sigma> <B1> <B2> < C127
```

| Stage | B1 | B2 | base sigma | curves | completed | wall | core-hours | cap | result |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 10⁶ | 10⁸ | 10,000,000 | 2,772 | 2,772 | 106.1 s | **0.822** | 1 | no factor |
| 2 | 10⁷ | 10⁹ | 20,000,000 | 2,296 | 2,296 | 810.0 s | **6.288** | 8 | no factor |
| 3 | 10⁸ | 10¹⁰ | 30,000,000 | 728 | 728 | 2506.0 s | **19.404** | 24 | **FOUND** |

**Total 26.514 CPU-hours**, within the 33-hour cap. Exact per-curve sigmas and outputs are
preserved in `benchmarks/m2/stage{1,2,3}/worker_*.log`; stage summaries in `stage.json`.

### Discovery

Stage 3 found

```
F48 = 252132821529385021815008590984116347088891551647
```

at **worker 1, curve 25, sigma = 1:30000051**. The exact curve was re-run in a fresh
process and reproduced F48 and the 79-digit cofactor.

## Phase 3 — verification

- `F48 ∣ C127` exactly; `C79 = C127 / F48`; **`F48·C79 = C127`** and
  **`P55·F48·C79 = c`**.
- `P55`: Lucas certificate (existing).
- `F48`, `C79`: PARI/GP `primecert` certificates, **fresh-process `primecertisvalid=1`**.
- No probable-prime-only result is called certified.
- Complete record: `certificates/m2/f1_complete_factorization.json`;
  certificates in `M2_FACTORIZATION_CERTIFICATES/`.

**F1 is now completely factored:**

```
c = P55 · F48 · C79      (55 + 48 + 79 = 182 digit product; c is 181 digits)
```

## Stopping rule triggered

Production stopped on **successful discovery and certification**. No further stages or
GNFS were run.

## Priority / external status (important)

The OPN Tracker entry for this residual carries an **active NFS claim by “Rich Smith”**
(claimed `2026-12-27T00:16:10Z`, expires `2027-01-26`). FactorDB still shows the residual
as `C` and the tracker as `composite` at M2 query time; no published factorisation was
found. Our ECM discovery is independent and certified, but **priority must be reviewed
with the claimer before any public submission**. No factors were submitted to FactorDB or
the tracker in M2.

## Reproduction

```bash
# exact discovery curve
OMP_NUM_THREADS=1 ecm -c 1 -sigma 1:30000051 100000000 10000000000 < C127

# certificates
gp -q < M2_FACTORIZATION_CERTIFICATES/f1_F48_primecert.gp
gp -q < M2_FACTORIZATION_CERTIFICATES/f1_C79_primecert.gp
```

## Limitations

- PARI `primecert`/`primecertisvalid` is the certification authority for `p`, F48 and C79;
  the P55 certificate is our Lucas implementation. These are not (yet) Lean objects.
- The active NFS claim means this is not an unconflicted priority claim.
- Factoring `c` resolves the t2300 node but does **not** prove `N > 10^2300` or close the
  OPN branch.

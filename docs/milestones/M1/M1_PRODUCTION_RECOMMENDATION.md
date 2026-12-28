# M1-C3 — Production Scheduling Recommendation (not executed)

**The 100–120 h production campaign has NOT been launched.** This is a plan for human
review before M2.

## 1. Objective and scope

Produce **non-redundant** t2300 proof-tree reductions by factoring selected first-encounter
composites, with every claimed prime rigorously certified. Success means *verified new
factors*, **not** a claim that `N > 10^2300` has been achieved. No such claim is made.

## 2. Phase 0 — triage (cheap, mandatory)

1. Re-pull `t2300`, OPN Tracker and FactorDB; drop the **480** stale tracker-factored rows.
2. Resolve the **2,971** rows absent from tracking (query FactorDB on `c`; stay at “unknown”
   if still absent).
3. Re-query the finalists and the top 40 for newly published factorisations.
4. Re-certify any newly reported prime with `certificates/cert_framework.py`.

## 3. Phase 1 — CPU screening

For the top ~40 unresolved candidates:

- trial division to 10⁶ (seconds);
- GMP-ECM p−1/p+1 at `B1 = 10⁵–10⁶` (minutes);
- small ECM ladder `B1 = 10⁴–10⁵` with a few hundred curves.

Run **28 independent single-thread workers**, one candidate chunk per worker. This
exploits the measured near-linear CPU scaling (≈3,200 curves/s aggregate at `B1=11k`) and
stops early on easy factors.

## 4. Phase 2 — GPU ECM

- Engine: co-ecm, `BITWIDTH=256`, `sm_89`, batch-aware `effort`.
- Ladder: `B1 = 10⁶ → 10⁷ → 10⁸`, `B2 ≈ 100·B1`, **effort matched** to the expected curve
  count for the target factor size; keep batches full.
- Never run a GPU batch whose `effort × n` is far above the planned curve budget: the M1
  data show up to 150× wasted curves on easy targets.
- After every hit: re-certify the prime, recompute the residual, update the certificate.

## 5. Phase 3 — CADO-NFS (only after review)

- Use only for residuals that survive ECM, and only with an explicit budget approval.
- 127/138-digit residuals are **large** GNFS jobs; 181 digits is out of scope for M2.
- The 64-digit CADO run (52 s) only validates the build; it says nothing about 127+ digits.

## 6. Workload → engine mapping

| Workload | Engine |
|---|---|
| trial division / p−1 / p+1 / tiny ECM | **CPU**, 28 workers |
| small batches of easy factors | **CPU** (early stop beats GPU batching) |
| large hard ECM ladders | **GPU co-ecm** |
| medium hard batches, many candidates | **GPU co-ecm** with tuned effort |
| ECM survivors, small enough for NFS | **CADO-NFS** after review |
| verification / certificates | **CPU** (Python framework), then Lean where applicable |

## 7. Proposed budget (for approval, not yet spent)

| Resource | Proposed cap |
|---|---|
| CPU | ≤ 60 core-hours screening |
| GPU | ≤ 40 GPU-hours ECM |
| NFS | **0 h until separate review** |
| Storage | < 50 GB scratch |

Stop immediately on: a verified factor, budget exhaustion, a conflicting published record,
or any certificate failure.

## 8. Integrity controls

- Certified primes only; probable primes are labelled as such and never promoted.
- Original datasets untouched; all refreshes hashed and timestamped.
- The withdrawn Mantovanelli closures are not used.
- “Unresolved in tracker” and “no known factorisation” are recorded as such, never as
  “proved irreducible”.
- No claim that the 10^2300 bound has been achieved.

## 9. Recommended first action after review

Start with **Finalist 1 (line 1425)**: it has the smallest residual (127 digits), a certified
55-digit factor (which already forces a branch), and a clean `r ≡ 1 (mod 3)` restriction.
Run Phase 1 on the top 40, then a bounded GPU ladder on Finalist 1 only, and report before
touching Finalists 2–3.

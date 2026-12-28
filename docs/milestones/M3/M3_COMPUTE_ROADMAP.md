# M3-H — Compute Roadmap

## 1. Counts

| Quantity | Value |
|---|---|
| t2300 rows | 78,001 |
| resolved t2300 nodes (fully factored, certified) | **1** (F1) |
| partial with certified factor | 1 (F2, P45; C138 remains) |
| residual composites | **76,820** |
| tracker-unknown rows | 2,971 |
| published roadblocks (`mwrb2200`) | 1,629 |
| roadblocks matched to t2300 | 303 |
| roadblocks with a certified bound/closure | **0** |

Residual-size buckets (composite rows):

| Residual digits | Rows |
|---|---|
| ≤150 | 1 |
| 151–180 | 682 |
| 181–200 | 1,178 |
| 201–250 | 4,388 |
| 251–400 | 16,565 |
| >400 | 54,006 |

Median residual: **532 digits**; maximum 1,147.

## 2. Roadblocks are not factorisation targets

The 303 matched roadblocks have residuals **233–1,099 digits** (median 595). Even the
smallest is far beyond ECM (useful factors usually ≤ 60 digits) and beyond any GNFS that
this project can run (M2 already showed a 127-digit ECM job at 26.5 CPU-h). **No roadblock
is closed by factoring.** They require the mathematical circumvention of M3-E, whose
bounds need the missing tree state.

## 3. Actionable factorisation set

Only rows with residual ≤ 200 digits are plausible ECM targets, and even those are not
guaranteed:

- **1,861** rows (none is a weighted roadblock);
- smallest: F2 (line 1472, 138 digits, P45 already known) and line 389 (157 digits,
  tracker-partial);
- 200-digit ECM is already a large campaign (M2: 127 digits took 26.5 CPU-h to split;
  cost grows steeply with factor size).

M2 measured CPU ECM on 127-digit inputs: ~1 s/curve at `B1=10^6`, ~12 s at `10^7`,
~118 s at `10^8`; 28-core aggregate ~26.5 curves/s at `10^6`. GPU co-ecm BW512 was
**slower than one CPU core** at 127 digits, so CPU is the engine for this size class.

## 4. Projected effort (rough, not a commitment)

- A 127-digit full ECM campaign: ~26 CPU-h (M2 actual).
- 150–180 digits: weeks of CPU per target if factors are 40–50 digits; not bounded.
- 200 digits: months of CPU for ECM; GNFS is a major compute project.
- 1,861 actionable rows: **years of CPU** even at optimistic rates; the 76,820-row
  frontier is not a computational campaign, it is a mathematical proof-tree problem.

GNFS candidates: none should be started. A 127-digit GNFS is already a large job; the
actionable frontier is mostly ≥150 digits.

## 5. Ranking (impact first, difficulty second)

Ranking rule used:

1. **Mathematical impact**: weighted roadblock (published weight), then tracker-partial
   with a certified factor, then plain frontier.
2. **Certified factor already known** (reduces residual).
3. **Residual size** (feasibility only; not the sole criterion).

Top of the list (full ranking in `M3_UNRESOLVED_COMPOSITES.csv`):

| Rank | line | roadblock weight | residual digits | class |
|---|---|---|---|---|
| 1 | 24375 | 25,238,981 | 404 | unresolved |
| 2 | 25564 | 6,295,335 | 415 | unresolved |
| 3 | 24878 | 4,457,944 | 409 | unknown |
| … | … | … | … | … |
| actionable | 1472 | — | 138 | partial, P45 certified |
| actionable | 389 | — | 157 | partial |

The top “impact” rows are **not** recommended for factorisation: their residuals are
hundreds of digits. The actionable rows have no published roadblock weight, and their
**actual contribution cannot be computed** because the parent branch is missing.

## 6. Checkpoints and stopping

For any future campaign:

- re-query tracker/FactorDB and discard stale rows before spending compute;
- cap each target (CPU-hours and curves) and checkpoint after every stage;
- certify every factor (Lucas/Pocklington/ECCM-style certificate) before recording it;
- stop on factor+certificate, budget, newly published factorisation, certificate failure,
  or >2× cost overrun;
- **no GNFS without separate human approval**;
- do not claim a branch closed from factorisation alone.

## 7. Bottom line

The computational bottleneck is not a single hard composite; it is the **missing modern
proof tree**. Factoring more t2300 rows can reduce the frontier, but without parent
branches and roadblock state it cannot close the global proof. The correct next step is to
obtain the modern implementation/inputs (or a complete checkable tree), not to launch a
large factorisation campaign.

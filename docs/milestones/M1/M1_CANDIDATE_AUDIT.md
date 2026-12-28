# M1-A1/A2 — Candidate Audit and Ranking

**All M1 inputs retrieved 2026-12-27 (UTC).** Raw refresh in
`datasets/m1/refresh_2026-12-27/`; hashes in `datasets/m1/refresh_2026-12-27/SHA256SUMS.txt`.

## 1. Refresh result — inputs are unchanged

| Input | M1 SHA256 | Relation to M0 |
|---|---|---|
| `t2300.txt` (48,242,377 B) | `fc2c8f626182847e36b3093197a9cc9959f0f968d342b86e8aedc59fa6a55b47` | **identical** to M0 |
| `mwrb2200.txt` (787,233 B) | `63b990631e7a4c6046ccb0e26cf12f696df2f74ee15709908f87c1ae3b929438` | **identical** |
| `checkfacts.txt.gz` (698,719,834 B) | `ff1e84b119949ffcce57b29616d57ed5d03793ad3e4f74f1b203ad0e809f4119` | **identical** |
| Ochem index | `87a3797272a496d56ff60f94c0b3460d03aec3d17957741d9a9381e4f781d2b0` | **identical** |

So the Ochem data did not change between M0 and M1. The only moving source is the
OPN Tracker / FactorDB: a fresh full tracker index was pulled (212 pages, **105,909**
entries) into `datasets/m1/opntracker_index_m1.json`.

Checkfacts `11 331 f`: still **absent** (the M0 candidate is factored; snapshot predates
the 2026-09-03 factorisation).

## 2. Classification method (six categories)

There are two different objects:

- `c` (the t2300 candidate, a composite factor of `σ(p^q)`), and
- the **full** `σ(p^q)` recorded by the OPN Tracker.

The tracker usually records the factorization state of the full `σ(p^q)`, not of `c`.
For the **800 smallest `c`** (`c_digits ≤ 230`) we queried FactorDB directly on `c`;
for the remaining 77,201 rows we use the tracker state of `σ(p^q)` as a **proxy** and
say so explicitly.

Category definitions:

1. completely factored, all factors **certified** prime;
2. completely factored, **probable-prime** factors only;
3. partially factored (known factors + residual composite);
4. unresolved (no known factorisation of `c` / tracker `C`);
5. not present in any tracking database;
6. uncertain or conflicting.

**Absence of a factorisation record is not evidence that an integer is unfactored.**
FactorDB status `C` means “no known factors”, not “proved irreducible”.

## 3. Results over all 78,001 t2300 rows

| Category | Count |
|---|---|
| 1 certified complete | **0** |
| 2 factored, probable only | **518** |
| 3 partially factored | **70,966** |
| 4 unresolved | **3,546** |
| 5 not in tracking DB | **2,971** |
| 6 uncertain / conflicting | **0** |

Basis: 800 rows classified by **FactorDB on `c`**; 77,201 rows by **tracker state of
`σ(p^q)`**. Full per-row record: `branch-analysis/m1_candidate_classification_full.json`.

### 3.1 FactorDB spot-audit of the 800 smallest candidates

| `c` status | Count | Meaning |
|---|---|---|
| `FF` | 136 | complete; factors are **probable** primes (not certified) |
| `CF` | 2 | partial: one certified prime + composite cofactor |
| `C` | 662 | no known factorisation (unresolved) |

No category-6 conflicts were found among these 800 (`tracker factored` vs FactorDB `C`).

### 3.2 Staleness quantified

- **480** t2300 rows have tracker status `factored` yet remain in the 2/2025 file.
- **3,022** rows were absent from the tracker; after the FactorDB spot-check, **2,971** remain category 5 (unknown, not “open”).
- The two partial rows are lines **1425** and **1472**; their known primes have been
  **certified** in M1 (see `M1_CERTIFICATE_SPEC.md`).

## 4. Ranking (A2)

`M1_TOP_20_CANDIDATES.csv` contains **40** unresolved candidates (≥20 required). Ranking
is a **feasibility ordering**, not a success probability. The sort key is:

1. residual composite size (after removing certified/known prime factors),
2. known partial factorisation first,
3. `q+1` prime (cyclotomic/order structure known),
4. smaller base `p` (cheaper exact cyclotomic arithmetic),
5. smaller `q`.

It deliberately does **not** use decimal length alone: known factors, residual size,
`q+1` primality, order restrictions, and ECM/GNFS profile all enter the table.

### Top of the list

| rank | line | p digits | q | q+1 | residual digits | known | profile |
|---|---|---|---|---|---|---|---|
| 1 | 1425 | 136 | 2 | 3 | **127** | P55 | ECM-friendly |
| 2 | 1472 | 61 | 4 | 5 | **138** | P45 | ECM-first |
| 3 | 10 | 52 | 4 | 5 | 147 | — | ECM-first |
| 4 | 15 | 52 | 4 | 5 | 147 | — | ECM-first |
| 5 | 23 | 59 | 4 | 5 | 147 | — | ECM-first |
| 6 | 8 | 69 | 4 | 5 | 147 | — | ECM-first |
| 7 | 18 | 79 | 2 | 3 | 147 | — | ECM-first |
| 8 | 22 | 79 | 2 | 3 | 147 | — | ECM-first |
| … | … | … | … | … | … | … | … |

All listed rows have `q+1` prime and `c ∣ Φ_{q+1}(p)`, so **every prime `r ∣ c` satisfies
`r ≡ 1 (mod q+1)`** (with the standard edge case `r=q+1`, which does not occur here).

### Ranking caveats

- Row 1/2 residuals are smaller only because a large prime is known; the *unknown* part is
  still 127/138 digits and may contain a hard factor.
- No ECM success probability is claimed. FactorDB `C` only says no factor is recorded.
- ECM suitability is a function of the **unknown** factor size, which is unknown; the
  labels describe workload shape and order restrictions, not predicted outcomes.
- GNFS feasibility estimates are order-of-magnitude only (see `M1_FINALISTS.md`).

## 5. Integrity notes

- Original Ochem files were not modified; M1 refresh is stored separately.
- Tracker/FactorDB are third-party; their dates and statuses are recorded, not trusted as
  mathematical proofs.
- Only the two known primes of the finalists were promoted to **certified** (Lucas
  certificates, `certificates/m1/known_factor_certs.json`). No other factor is certified.
- The withdrawn Mantovanelli branch closures are not used anywhere.

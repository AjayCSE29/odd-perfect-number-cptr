# M3-C — t2300 Tree Reconstruction

## 1. Provenance

| Item | Value |
|---|---|
| File | `datasets/m1/refresh_2026-12-27/t2300.txt` |
| SHA256 | `fc2c8f626182847e36b3093197a9cc9959f0f968d342b86e8aedc59fa6a55b47` |
| Size / rows | 48,242,377 bytes / **78,001** |
| Format | `p q c` |

The hash matches the M1 manifest and a fresh public re-download. The file is **not modified**.

## 2. Record semantics

Each row is a triple:

- `p` — a prime base (the branch's prime);
- `q` — an exponent; **every one of the 78,001 rows has `q+1` prime** (checked);
- `c` — a **composite factor** of `σ(p^q) = σ(p^{q})`.

Since `q+1` is prime, `σ(p^q) = Φ_{q+1}(p)`, so every row is a cyclotomic value (or a
factor of it). `c` is not necessarily all of `Φ`; the complementary factor is not in the
row. The Ochem page defines `t2300` as the composites that appear **first on their
respective branch** while targeting `N > 10^2300`; this is the only notion of
“first-occurrence” that the dataset itself supports. The dataset does **not** contain a
parent-branch identifier.

## 3. Is t2300 a complete proof tree?

**No.** Three independent tests:

1. **Sibling datasets are not all contained.** Comparing by `(p,q)`:
   `t570/t600/t800/t1000` rows are all present, but **11 `t1200` rows and 26 `t1600`
   rows are missing** from `t2300`. A `t2300`-only file is therefore not a superset of
   the lower-target frontiers.
2. **Roadblocks are a separate set.** `mwrb2200.txt` has 1,629 rows; only **303** match
   `t2300` by `(p, exponent)`; **1,326 are absent**. Roadblocks cannot be reconstructed
   from `t2300` alone.
3. **No tree structure.** There is no parent edge, no branch-ordering record, no
   contradiction status, and no roadblock bound. `t2300` is a *frontier of composites*,
   not a proof tree.

Consequently, the file is useful for **target selection**, not for a completeness proof.

## 4. Inventory (`M3_BRANCH_INVENTORY.json`)

For every row the inventory records:

`line, p, p_digits, q, q_plus_1, q1_prime, c, c_digits, c_bits, cyclotomic,
divisor_sum, known_factors, residual, residual_digits, classification,
evidence_basis, status_code, tracker, roadblock, roadblock_weight,
first_occurrence, parent_branch, proof_tree_relevance`.

- `parent_branch` is `null` for every row: **missing source information**.
- `first_occurrence` is `true` by the dataset definition.
- `status_code` follows M3-G’s seven statuses; `6` means “awaiting a mathematical
  lemma”, `5` “awaiting factorisation”, `7` “missing source information”.

### Classification counts (78,001 rows)

| Class | Count |
|---|---|
| certified complete | **1** (F1) |
| partial, certified factor(s) | **1** (line 1472, P45 certified) |
| factored, probable primes only | 518 |
| partial (tracker/FactorDB) | 70,964 |
| unresolved | 3,546 |
| unknown / not in tracker | 2,971 |
| conflicting | 0 |

Roadblock flag: 303 rows; weights are the published `mwrb2200` weights. The largest
matched weight is 25,238,981 (line 24375).

## 5. Tracker / FactorDB integration

The OPN Tracker index (M1, 105,909 entries) and the FactorDB spot-audit (800 smallest `c`)
are joined by `(p,q)`. For rows outside that sample, the tracker state of the **full
`σ(p^q)`** is used as a proxy; this is explicitly recorded in `evidence_basis`. Tracker
absence is recorded as `unknown`, never as “unfactored”.

## 6. F1/F2

- **F1 (line 1425):** `c = P55 · P48 · P79`, all certified (M2). `c` now has **no residual
  composite**; the t2300 node is resolved.
- **F2 (line 1472):** `c = P45 · C138`, P45 certified, C138 composite.

F1’s branch is **not** closed merely by factoring `c` (see `M3_F1_INTEGRATION_REPORT.md`).

## 7. Scale

- Residual composites: **76,820** rows.
- Median residual size: **532 digits**; maximum 1,147 digits.
- Only **1,861** rows have residual ≤ 200 digits; none of those is a weighted roadblock.
- Matched roadblocks have residuals **233–1,099 digits** (median 595), i.e. far outside
  ECM/GNFS feasibility in this environment.

## 8. Conclusion

`t2300` is an authentic, verified **frontier dataset**, not a complete proof tree and not a
complete roadblock list. The inventory is complete for the frontier rows but the global
completeness proof requires the missing modern tree/implementation.

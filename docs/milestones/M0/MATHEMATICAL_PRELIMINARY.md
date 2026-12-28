# M0-C — Mathematical Preliminary: `C = σ(11^330)`

## 1. Definitions and the identity

For `n ∈ ℕ`, `σ(n) = ∑_{d ∣ n} d` (i.e. Mathlib's `ArithmeticFunction.sigma 1 n`).
For a prime `p` and `e ∈ ℕ`,

```
σ(p^e) = 1 + p + … + p^e = (p^{e+1} − 1)/(p − 1) = Φ_{e+1}(p)   (e+1 prime, p ≠ 1).
```

Take `p = 11`, `e = 330`. Since `331` is prime,

```
C := σ(11^330) = (11^331 − 1)/10 = Φ_331(11).
```

### Independently checked (exact bignum arithmetic, Python 3.10 / gmpy2)

| Property | Result |
|---|---|
| Decimal digits | **344** |
| Bit length | **1142** |
| `331` prime | **yes** (trial division by 2…18) |
| `C` = geometric sum `∑_{k=0}^{330} 11^k` | **yes** |
| `C` = `(11^331 − 1)/10` | **yes** |
| `C` = `Φ_331(11)` | **yes** |
| `C mod 2, 5, 11, 331` | `1, 1, 1, 1` |
| `C` equals mwrb2200 line 1 composite | **yes** (exact) |
| Reported mwrb weight | **63,862,958** (matches file) |

```
head: 502318053760495966318206858662107962291779357539385529111868…
tail: …230908288781474418503703449380725550307006218226204967040981
```

## 2. The congruence `r ≡ 1 (mod 331)` for every prime `r ∣ C`

**Theorem.** If `r` is prime and `r ∣ C`, then `r ≡ 1 (mod 331)`.

**Proof.** From `C = ∑_{k=0}^{330} 11^k` we have `(11 − 1)·C = 11^331 − 1`, so

```
11^331 ≡ 1 (mod r).                                             (1)
```

* `r ≠ 11`: reducing `C` modulo `11` gives `C ≡ 1 (mod 11)` (only the `k = 0` term
  survives), so `11 ∤ C`.

Hence `11` is invertible mod `r`. Let `d = ord_r(11)`. By (1), `d ∣ 331`. As `331` is
prime, `d ∈ {1, 331}`.

* If `d = 1`, then `11 ≡ 1 (mod r)`, so `r ∣ 10`, i.e. `r ∈ {2, 5}`. But `C` is odd
  and `11 ≡ 1 (mod 5)` gives `C ≡ 331 ≡ 1 (mod 5)`, so neither `2` nor `5` divides `C`.
  Contradiction.

Therefore `d = 331`. Since the multiplicative order divides `φ(r) = r − 1`
(Lagrange/Fermat), we get `331 ∣ r − 1`, i.e. **`r ≡ 1 (mod 331)`**. ∎

*Consistency check on the known factors:* both `P136` and `P209` below satisfy
`P ≡ 1 (mod 331)` (and `P ≡ 1 (mod 4)`), as predicted. Also `331 ∤ C`
(Fermat: `11^331 ≡ 11`, so `C ≡ (11−1)/10 ≡ 1 (mod 331)`), so `331` itself is not one of
the `r ≡ 1 (mod 331)` divisors.

## 3. Current factorisation status — **RESOLVED, NOT ACTIVE**

The M0 brief warned that the candidate must be cross-checked before being marked active.
It is **not** an open roadblock:

| Field | Value |
|---|---|
| OPN Tracker status | **factored** |
| FactorDB id | `1000000000043590355`, status **FF** |
| Factorisation | **`C344 = P136 × P209`** |
| Recorded | `updatedAt = 2026-09-03T10:38:42.452Z` |
| Factor submission | `2026-09-03T10:38:42.192Z` (accepted) |
| `checkfacts.txt.gz` (`11 331 f`) | **absent** — snapshot predates 2026-09-03 |
| `mwrb2200.txt` | still lists it — **stale** |

```
P136 = 4430846974881282458576305306275299267803558513190420498353196875372229
299069071572187853350349351721816194984586423957772963949687017317
P209 = 1133684048689031479403255760895986302831619372826652908183758670148616
6437930282744836829943727770582091213875616984397275548049092194046001
698425309465943848550352458828194439770494240269696008098233721116593
```

Independently re-checked in M0:

* `P136 × P209 == C` (exact Python bignum equality) — **verified**.
* `P136`, `P209` pass `gmpy2.is_prime` — **probable primes** (BPSW/MR), not ECPP
  certificates. FactorDB's `P` label is the same kind of assertion.
* Both are `≡ 1 (mod 331)` and `≡ 1 (mod 4)`.

**Conclusion.** `C` is *no longer relevant as an open target*. Its row in `mwrb2200`
must not be counted as a live roadblock. It remains relevant only as a historical node
of the proof tree.

## 4. t2300 shortlist (still-unresolved, tree-reducing)

`t2300.txt` (2/2025) is, by construction, the set of first-encountered composites on each
branch of the search for `N > 10^2300`; factoring any one row reduces that tree. Matching
all 78,001 rows to the OPN Tracker (full 212-page index) gives:

```
unresolved (tracker composite) : 74,529
already factored (stale rows)  :    481
not found in tracker (unknown) :  2,991
```

Smallest unresolved candidates (all `c` confirmed composite by probable-prime test;
full list in `branch-analysis/t2300_unresolved.json`,
top 60 in `branch-analysis/t2300_shortlist.csv`):

| line | p digits | q | c digits | tracker source | σ(p^q) digits |
|---|---|---|---|---|---|
| 10 | 52 | 4 | 147 | t1200 | 205 |
| 15 | 52 | 4 | 147 | t1200 | 206 |
| 23 | 59 | 4 | 147 | t1200 | 233 |
| 8  | 69 | 4 | 147 | t1600 | 275 |
| 18 | 79 | 2 | 147 | t1000 | 158 |
| 22 | 79 | 2 | 147 | t1000 | 157 |
| 19 | 84 | 2 | 147 | t1200 | 167 |
| 24 | 85 | 2 | 147 | t1200 | 169 |
| 17 | 91 | 2 | 147 | t1200 | 182 |
| 30 | 92 | 2 | 147 | t1200 | 184 |

Selection rule used: unresolved by tracker, then ascending `c` size, then ascending
`p` size. This is a *feasibility* ordering, not a claim that these are the highest-weight
branches. The 2,991 unmatched rows are unknown and must be re-queried before any campaign.

## 5. Integrity classification

| Claim | Status |
|---|---|
| `C` integer, digit/bit count, `331` prime, `σ`/cyclotomic identities | **independently verified arithmetic** |
| `r ≡ 1 (mod 331)` derivation | **proved** (above; no computation needed) |
| `P136 × P209 = C` | **independently verified arithmetic** |
| `P136`, `P209` prime | **unverified certificate** (probable prime only) |
| FactorDB/Tracker provenance and dates | third-party record, **not independently verified** |
| `t2300` status join | **computed** from retrieved inputs (reproducible) |
| Lean theorems | **formally verified** (see `formalization/`) |

## 6. Reproduction

```bash
python3 experiments/verify_candidate.py     # exact identities + factor product
python3 experiments/audit_t2300.py          # tracker join + shortlist
```

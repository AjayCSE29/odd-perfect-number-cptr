# M0-B — Literature and Dataset Audit

**Retrieval date for all primary inputs: 2026-12-27 (UTC).**
Full hashes: `datasets/raw/SHA256SUMS.txt`. Raw files are preserved unmodified in
`literature/raw/` and `datasets/raw/`; dataset derivation is in `datasets/` and
`branch-analysis/`.

## 1. Provenance table

| Input | URL | Retrieved (UTC) | Bytes | SHA256 (prefix) |
|---|---|---|---|---|
| Ochem OPN index | `lirmm.fr/~ochem/opn/` | 2026-12-27T15:06Z | 10,150 | `87a3797272a4…` |
| t2300 (2/2025) | `…/t2300.txt` | 2026-12-27T15:06Z | 48,242,377 | `fc2c8f626182…` |
| mwrb2200 | `…/mwrb2200.txt` | 2026-12-27T15:06Z | 787,233 | `63b990631e7a…` |
| checkfacts.txt.gz | `…/checkfacts.txt.gz` | 2026-12-27T15:06Z | 698,719,834 | `ff1e84b11994…` |
| OPN Tracker | `opntracker.com/` | 2026-12-27T15:06Z | 9,141 | `21739cd403a7…` |
| Mersenne Forum f=183 | `mersenneforum.org/…f=183` | 2026-12-27T15:06Z | 5,115 | HTTP **403** |
| arXiv 2607.04365 | `arxiv.org/abs/2607.04365` | 2026-12-27T15:07Z | 41,339 | `360b1b3c7daa…` |
| Ochem `opn.pdf` | `…/opn.pdf` | 2026-12-27T15:53Z | 151,308 | `d40f10d66def…` |
| Ochem `opnf.pdf` | `…/opnf.pdf` | 2026-12-27T15:53Z | 83,803 | `1793b1e92270…` |
| Clayton–Hansen `x79.pdf` | `math.colgate.edu/…/x79.pdf` | 2026-12-27T15:53Z | 297,740 | `dd53512f3dd6…` |
| Ochem–Rao slides | `…/opn_slide.pdf` | 2026-12-27T15:53Z | 66,718 | `e88acb471709…` |
| Ochem `opn24.py` | `…/opn24.py` | 2026-12-27T15:07Z | 17,289 | `ccd5029b49c7…` |
| Ochem `OddPerfect24.lean` | `…/OddPerfect24.lean` | 2026-12-27T15:07Z | 35,513 | `c37bc5f90436…` |

## 2. Ochem research page — findings and dates

The page describes a proof-tree search for a lower bound on an odd perfect number `N`,
with the current published target **`N > 10^2200`** (and `Ω(N) ≥ 121`,
largest component `> 10^62`, `Ω(N) ≥ 2ω(N)+55`; an unpublished bound `m > 10^1000`).
The listed datasets are dated **2/2025** for `t570 … t2300`. The page states that
`tXXXX` contains *all and only* the composites that appear first on their respective
branch when targeting `10^XXXX`, in the format

```
p q c        # c is a composite factor of sigma(p^q)
```

and that **factoring any one of them reduces the proof tree**. The page also states the
roadblock weights are “not updated very often” and that factored composites are normally
removed within a few days. **The data below shows this is not true for all rows in 2026.**

Page artifacts newly relevant to 2026:
- `opn24.py` and `OddPerfect24.lean`: a 24-state binary Turing machine that halts iff an
  OPN exists. The Lean file is annotated “Checked with Lean 4.19.0” and, in our copy,
  contains **zero `sorry`s** (grep-verified). This is a statement about a machine, **not**
  a proof that no OPN exists; the page's “GPT 6.2 Astra” attribution is an unverified
  claim and is not used as a mathematical result here.

## 3. Dataset audit

### 3.1 `t2300.txt` (2/2025)
- 78,001 lines, exactly 3 whitespace-separated fields (`p q c`); 78,001 distinct `(p,q)`.
- `c` is a composite **factor** of `σ(p^q)`, not necessarily all of `σ(p^q)`.
- Cross-referenced against the **full** OPN Tracker index (212 API pages, 105,909 entries):

| Status (tracker) | Rows |
|---|---|
| composite / unresolved | **74,529** |
| factored | 481 |
| not present in tracker (unknown) | **2,991** |

  So **481 rows already resolved in the tracker remain in the 2/2025 file** — direct evidence
  of staleness. The 2,991 unmatched rows are **unknown**, not assumed open.
- 2,979 rows match more than one tracker entry (the same composite can first appear in an
  earlier `tXXXX` file); the audit treats any `composite` status as unresolved.
- Shortlist of unresolved, smallest-first candidates: `branch-analysis/t2300_shortlist.csv`
  (60 rows, all independently confirmed composite by a probable-prime test; full list
  `branch-analysis/t2300_unresolved.json`).

### 3.2 `mwrb2200.txt` (roadblocks)
- 1,629 lines, format `p q-1 composite weight` (4 fields).
- Top weight is line 1: `11 330 … 63862958` — the M0 candidate (see §5).
- The page says factored rows are removed “within days”; line 1 is **factored**
  (OPN Tracker, 2026-09-03) yet remains in the file. **Treat mwrb2200 weights as stale.**

### 3.3 `checkfacts.txt.gz` (known factors)
- Page labels it “12/2022, 2.5 Gb, 660 Mb”. The actual file:
  - compressed **698,719,834 B** (667 MiB); uncompressed **2,692,966,126 B** (2.51 GiB);
  - gzip internal name `checkfacts2.txt`, **internal mtime 2025-09-20T07:45:31Z**;
  - **106,206,170 lines**.
- Format (Brent convention): `p q+1 f`, with `p`, `q+1`, `f` prime.
- `p=11` appears in 779 lines; **there is no `11 331 …` line**, i.e. the snapshot contains
  no recorded factor of `σ(11^330)`. This is consistent with the file predating the
  2026-09-03 factorisation, and cannot be used to claim the number is still open.
- The “12/2022” label is therefore **not the file's true generation date** (2025-09-20).

### 3.4 OPN Tracker (`opntracker.com`)
Public JSON API discovered in the page bundle: `/api/status-summary`, `/api/entries`,
`/api/search`. Summary retrieved 2026-12-27:

```
factored 6863 | composite 99020 | removed 26 | reserved 5 | total 105914
mwrb2200: factored 86 | composite 1608 | removed 20
t2300:    factored 153 | composite 43180
```

`lastUpdated` values run through 2026 (e.g. `o31`/`o41` 2026-01-27, `o15`/`o17`/`o19`
2026-06-10, `w61`/`w71` 2026-07-11). The tracker is the most current public signal used
here. Its per-dataset counts do not equal the raw file counts because entries are keyed by
first appearance; the `(p,q)` join in §3.1 is the reproducible comparison.

## 4. Literature (verified metadata)

| Work | Venue / date | Verification |
|---|---|---|
| P. Ochem, M. Rao, *Odd perfect numbers are greater than 10^1500* | Math. Comp. (PDF created 2011; published 2012) | PDF title page |
| P. Ochem, M. Rao, *On the number of prime factors of an odd perfect number* | 2012 preprint (`opnf.pdf`) | PDF title page |
| G. Clayton, C. Hansen, *On inequalities involving counts of the prime factors of an odd perfect number* | INTEGERS 23 (2023) #A79, published 2023-11-06 | PDF title page |
| G. Hare, *New techniques for bounds on the total number of prime factors of an odd perfect number* | Math. Comp. 76 (2007) | Crossref `10.1090/S0025-5718-07-02033-9` |
| P. Ochem, M. Rao, *Lower bounds on odd perfect numbers* (slides) | 2014-07-01 | PDF metadata |
| M. Mantovanelli, *Certified Minimal-Prime Branch Closures for Odd Perfect Numbers* | arXiv:2607.04365v1 2026-07-05; **v2 withdrawn 2026-11-13** | arXiv abs page |

Brent–Cohen–te Riele (1991) and Nielsen are referenced by the Ochem page; their PDFs were
not fetched in M0 and are therefore cited only as background, not as audited inputs.

## 5. ⚠ Mantovanelli withdrawal (must not be used)

arXiv:2607.04365 **was withdrawn by the author on 13 November 2026** (v2, 00:12:35 UTC).
The recorded comment is:

> “Withdrawn due to a gap in Section 7, in the applications of Lemma 7.3 through
> Definition 7.4. The lower bound B = 59 for remaining support primes and the upper
> bound M = 18 for their number are unproved. The numerical checks do not establish
> them. Thus the claimed closures for minimal primes q = 5, 7, 11, 13, 17 remain
> unproved.”

**Consequence:** the exclusions of `q ∈ {5,7,11,13,17}` as least prime factors are **not
established results** and are excluded from every branch analysis in this repository.

## 6. Known limitations recorded for M0

1. Roadblock weights in `mwrb2200.txt` are stale (proven by `11^330`).
2. `t2300.txt` is stale (481 resolved rows still present) and is **not** a live list.
3. `checkfacts.txt.gz` is mislabelled “12/2022”; its gzip mtime is 2025-09-20.
4. OPN Tracker is third-party and may be incomplete; unmatched rows are unknown.
5. Mersenne Forum was inaccessible (HTTP 403); no forum claims were used.
6. AMS MCom PDF blocked (403); metadata via Crossref only.
7. FactorDB “P” status is a probable-prime assertion, not an ECPP certificate.

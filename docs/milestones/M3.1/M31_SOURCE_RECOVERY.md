# M3.1-A — Source Recovery

**Retrieval date:** 2026-12-28 (UTC). All public probes were read-only.

## 1. What is publicly available

| Artifact | SHA256 | Availability |
|---|---|---|
| `t2300.txt` | `fc2c8f…a55b47` | public |
| `mwrb2200.txt` | `63b990…b929438` | public |
| `checkfacts.txt.gz` | `ff1e84…09f4119` | public |
| `540.log` | `5588dd…f6de67` | public (target 540) |
| `efficiency.txt` | `cf596b…1998f` | public |
| `bound_on_m.txt` | `47cc96…c48a7` | public |
| `abundant.txt` | `7df021…5f35` | public |
| `E_q_k.c` | `021367…7eb898` | public |
| `opn24.py` | `ccd502…bfb618` | public (TM, not tree) |
| `OddPerfect24.lean` | `c37bc5…955f45` | public (TM, not tree) |
| Rao `pfn` source | `4edf0b…1cf65a` | public (historical 10^1500) |

## 2. What is missing

The following returned **HTTP 404** and are **not in the Wayback CDX index** for
`lirmm.fr/~ochem/opn/*`:

- `l.pf`
- `emin`
- `rb1000.txt`
- any `t2300.log`, `proof2300`, `2300.log`, `opn2300`
- any modern proof-tree source archive

No public GitHub repository containing the modern Ochem tree/implementation was found.
Searches for `t2300`, `l.pf`, `odd perfect proof tree`, `Ochem opn` returned only
unrelated or third-party projects. The `PascalOchem` account has `opn25` (a Lean-verified
Turing machine), `index_indecide`, and `prove2me_workspace` — **none is the proof tree**.
Third-party OPN/Lean repositories (e.g. `batchatco/opn-prime-factors`) are not the modern
Ochem computation and are not substituted for it.

`540.log` is an authentic public proof-tree **trace**, but for the 540 target. Its header
shows modern-tool inputs `readp l.pf`, `read emin`, `read checkfacts.txt`; the first two
inputs are missing. It is **not** a 10^2300 record.

## 3. Relationship t1200 / t1600 / t2300

The Ochem page gives only a one-line definition: `tXXXX` contains the composites encountered
when targeting `10^XXXX`, i.e. first-occurrence factors on their branches. There is **no
published document** giving parent branches or a formal relation between the files.

An empirical test (M3) shows the files are target-specific, not nested:

- `t570`, `t600`, `t800`, `t1000`: all rows present in `t2300` (by `(p,q)`);
- `t1200`: **11 rows missing** from `t2300`;
- `t1600`: **26 rows missing** from `t2300`;
- `mwrb2200`: only **303 / 1,629** roadblocks are in `t2300`; 1,326 are absent.

## 4. Consequence

The public artifacts are sufficient for:

- the historical Rao 10^1500 baseline;
- a t2300 **frontier inventory**;
- the 10^1735-class end-game;
- F1 integration and certificate architecture.

They are **not** sufficient for exact reconstruction of the modern 10^2300 proof tree:
the implementation, `l.pf`, `emin`, parent branches, complete roadblock state and the
10^2300 computation record are missing. No approximate data is substituted.

## 5. Provenance

`M31_SOURCE_PROVENANCE.json` and `M31_MISSING_ARTIFACTS.csv` record every item, source,
retrieval date, hash (where available), availability, relevance and whether it blocks exact
reconstruction. The `Wayback`/GitHub/arXiv probe files are retained under `m31/source/`.

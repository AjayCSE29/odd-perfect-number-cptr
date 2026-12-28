# M3-B — Modern Ochem Methodology Reconstruction

## 1. Sources actually available

| Artifact | SHA256 | Status |
|---|---|---|
| `opn.pdf` (Ochem–Rao, 10^1500) | `d40f10d66def…` | public |
| `opnf.pdf` (prime-factor counts) | `1793b1e92270…` | public |
| `efficiency.txt` (Maple end-game) | `cf596bc5d8c8…` | public |
| `t570…t2300` | hashes in `m3/ochem` | public |
| `mwrb2200.txt` | `63b990631e7a…` | public |
| `checkfacts.txt.gz` | `ff1e84b11994…` | public |
| `540.log` (24 MB tree trace) | `5588dda730c3…` | public output |
| Rao `pfn` source (2011) | `4edf0b5916fa…` | public |

**Missing:** the modern proof-tree implementation, `l.pf`, `emin`, the complete 10^2300
tree/log, current roadblock weights, and a machine-readable statement of every modern
branch rule. `540.log` shows the tool’s inputs (`readp l.pf`, `read emin`,
`read checkfacts.txt`) but neither `l.pf` nor `emin` is published.

## 2. The nine modern ingredients

1. **Forbidden-prime ordering.** `opn.pdf` uses
   `S = {127, 19, 7, 11, 331, 31, 97, 61, 13, 398581, 1093, 3, 5, 307, 17}`, in that
   order. Rao’s binary prints the same list for the 2011 run. The modern list/order is
   explicit; the modern **factor chains** are not fully published.
2. **Branching on the overall largest available prime.** `opn.pdf` §3: “we branch on the
   overall largest available prime factor”, unlike the older “largest from the previous
   line” rule. The exact tie-breaking/ordering code is missing.
3. **Exact exponent representatives.** Only `q+1` prime is considered, because
   `σ(p^a) | σ(p^{(a+1)t-1})`. Exact branchings: special `p^1`, `3^2`, `3^4`, `7^2`;
   standard: `3^8, 3^{14}, 3^{24}, 3^{p-1}`, and `7^8`; `p^{q-1}` for other `q`.
   Special prime: `p^{4k+1}` is handled by `p^{q-1}` with `q | 2k+1`.
4. **Abundancy contradictions.** Reject when current abundancy `> 2` (`opn.pdf` §3).
   Exact branchings use `σ^{-1}(p^a)`; standard branchings use
   `σ^{-1}(p^∞) = p/(p-1)`.
5. **Size contradictions.** Reject when the current number exceeds `10^2300` (the
   historical `pfn` uses `-SIZE 1500`; the 540 trace uses `BE=540`).
6. **Roadblock detection.** A roadblock is a contradiction-free state where every known
   prime’s multiplicity has been supposed and all remaining numbers are composites
   (`opn.pdf` §3).
7. **Recursive circumvention.** Compute an abundancy upper bound `a < 2`; let `t_a(p)` be
   the number of new distinct prime factors forced; derive
   `b = max{p : p^{2 t_a(p)-1} ≤ 10^{2300}/M}`; branch on every prime `≤ b` not dividing
   `M` and not already forbidden, starting with `S`; recurse on new roadblocks.
8. **Component efficiency.** `efficiency.txt` defines
   `eff(p,a) = ln(σ(p^a)/p^a) / ln(p^a)`; chooses the least `a` with
   `gcd(σ(p^a), x)=1` (with `x` the forbidden product), sorts by decreasing efficiency,
   and multiplies components while the abundancy remains `< 2`.
9. **Special-prime treatment.** `p^1` is always an **exact** branching; the special prime
   is `≡1 (mod4)` with exponent `≡1 (mod4)`, and `p^{4k+1}` is covered by `p^{q-1}`.

## 3. Rao 2011 vs modern: what the source does and does not contain

The Rao source exposes `-SIZE`, `-NBRP`, `-COMP`, `-X2/-X4`, `-crb`, `-F`, `-as`,
`-rbcomp`, `-U`. It can reproduce the **historical** modes. It does **not** contain

- the modern 10^2300 target logic;
- the modern roadblock bound/circumvention code as used in the 540 trace;
- the `l.pf`/`emin` inputs;
- the efficiency end-game (that is a separate Maple script);
- a machine-readable branch/parent structure.

Therefore the 2011 source is **not** sufficient to reproduce the modern methodology
exactly. We do not relabel any Rao output as an Ochem 10^2300 computation.

## 4. Reproduction status

- Historical `pfn` 10^1500 baseline: see `M3_HISTORICAL_REPRODUCTION.md`.
- Modern 10^2300: **not reproducible** from public artifacts. Missing items are listed
  above and in `M3_GLOBAL_COMPLETENESS_AUDIT.md`.
- End-game efficiency: reimplemented independently with rigorous interval arithmetic and
  exact rationals (`M3_ENDGAME_PROOF.md`); it reproduces the published
  `1.997859878…`, `log10 ≈ 1735.673672` result, but that is a **10^1735**-class bound,
  not 10^2300.

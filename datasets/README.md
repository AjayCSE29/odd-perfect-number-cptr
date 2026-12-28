# Datasets

`raw/` holds the original downloaded research inputs **unmodified**, with `.headers`
files and the retrieval timestamp `_retrieval.txt`. Do not edit anything in `raw/`.
`raw/SHA256SUMS.txt` is the integrity manifest.

Derived artifacts live outside `raw/`:
- `opntracker_index.json` — full index of the OPN Tracker `/api/entries` (212 pages).
- `known_factors_11_331.txt` — grep of `checkfacts.txt.gz` for `11 331` (empty).
- `../branch-analysis/t2300_unresolved.json`, `t2300_shortlist.csv`.

Provenance, dates and known staleness are documented in
`../LITERATURE_AND_DATASET_AUDIT.md`.

**Review mirror note.** The three large raw inputs (`checkfacts.txt.gz` 667 M,
`t2300.txt` 47 M, `mwrb2200.txt` 787 K) live on the research VM at
`~/Ajay-construction/datasets/raw/`. A local review copy may contain only their
`.headers` and the hashes in `SHA256SUMS.txt`.

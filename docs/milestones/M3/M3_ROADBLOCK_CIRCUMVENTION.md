# M3-E — Roadblock Circumvention Reconstruction

## 1. Method (as published in `opn.pdf`)

A **roadblock** `M` is a contradiction-free state where every known prime’s multiplicity
has been fixed and all remaining numbers are composite. Ochem–Rao compute an upper bound
`a` on the abundancy of the current number (using exact/standard branchings) and require
`a < 2`.

For such an `M`, let `p` be the smallest prime dividing a hypothetical OPN `N` but not
`M`. The number of new distinct prime factors is at least

```
t_a(p) = floor( ln(2/a) / ln( p^2/(p-1) ) )        (as printed in opn.pdf)
```

(up to one special prime with multiplicity one). Define

```
b = max { p : p^{2 t_a(p)-1} ≤ 10^{2300} / M }.
```

Then branch on every prime `≤ b` that does not divide `M` and is not already forbidden,
starting with the forbidden set `S`, and recurse on any new roadblock.

The end-game target is `10^2300`; the historical paper uses `10^1500`.

## 2. What can and cannot be reconstructed

To compute `a`, `t_a(p)` and `b` for a given roadblock one needs:

- the exact set of supposed prime powers in `M`;
- the exact/standard branch classification of each component;
- the composites’ trial-division bound (`α = 10^8` in the paper);
- the parent branch and the current abundancy.

`t2300` records contain only `(p,q,c)`; they do **not** contain `M`, the parent branch, or
the abundancy state. `mwrb2200` gives a weight but not the state. Therefore **no roadblock
bound is computed here**. We do not manufacture a replacement and do not call any
roadblock resolved.

## 3. Machine-readable record

`m3/results/roadblock_records.json` contains all **1,629** published roadblocks:

- original `p`, exponent, composite, digit size, published weight;
- matched `t2300` line (303 matched; 1,326 not in `t2300`);
- tracker status/classification where available;
- `upper_bound_on_smallest_prime: null`;
- `primes_requiring_investigation: null`, `branches: []`, `subsequent_roadblocks: []`;
- `status: unresolved_source_missing`;
- `closure_condition: certified branch contradiction or certified bound; not available`.

**Resolved roadblocks: 0.** No bound is claimed.

## 4. Scale and consequence

Matched roadblocks have residual sizes **233–1,099 digits** (median 595). These are not
ECM/GNFS targets in this environment; they are **mathematical circumvention** targets.
The 1,326 roadblocks absent from `t2300` cannot even be placed on the frontier without the
missing tree state.

## 5. Required missing artifacts

1. `l.pf` / `emin` (modern tool inputs);
2. the modern tree state (`M`, abundancy, exact/standard flags);
3. the modern implementation or a complete machine-readable 10^2300 proof log;
4. current roadblock weights (the public list is explicitly not frequently updated).

Without these, M3-E cannot certify a single circumvention.

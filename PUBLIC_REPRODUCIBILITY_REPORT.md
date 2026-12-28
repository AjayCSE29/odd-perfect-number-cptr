# Reproducibility Report (fresh public clone)

## Clone

```bash
git clone https://github.com/AjayCSE29/odd-perfect-number-cptr.git
cd odd-perfect-number-cptr
git tag
sha256sum -c archive/SHA256SUMS.txt
```

## Results

- Six milestone tags present.
- `archive/SHA256SUMS.txt` verifies after the final manifest regeneration.
- F1 reconstruction: `P55*F48*C79 = c`, `(p²+p+1) % c = 0`, exact valuations 1,
  orders 3 — **verified**.
- Lean: `lake update && lake exe cache get && lake build` → **18,479 jobs, success**;
  `lake env lean AjayOpn/Audit.lean` → **37 theorems**, only standard axioms.
- No original `.lake` cache was reused: a fresh clone fetched Mathlib and downloaded the
  cache independently.
- The final publication/metadata commit changes documentation only; the Lean tree is
  identical to the commit that was clean-built.

> Erratum: the original M3.1 reproduction snippet wrote `c % (p*p+p+1)==0`; the correct
> orientation is `(p*p+p+1) % c == 0`. The public copy is corrected; the canonical
> checkpoint remains as-is and this is recorded as an erratum.

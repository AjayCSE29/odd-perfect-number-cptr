# M3-F — Rigorous End-Game Reconstruction

## 1. Formula and forbidden set

```
eff(p,a) = ln(σ(p^a)/p^a) / ln(p^a)
x = 4·127·19·7·11·331·97·61·31·13·398581·1093·3·5·307·17
```

For odd primes `p ≤ 10000` with `gcd(p,x)=1`, choose the smallest `a ≥ 1` with
`gcd(σ(p^a), x) ≤ 2` (the published Maple condition is `> 2`; `gcd=2` is admissible).
Sort by decreasing efficiency and multiply components while the abundancy
`∏ p/(p−1)` remains `< 2`.

## 2. Independent rigorous computation

- Exponents and abundancy: **exact integer / rational arithmetic** (`fractions.Fraction`).
- Efficiency ordering: **`mpmath.iv` interval logarithms at 160 decimal digits**;
  every adjacent pair of the 1,214 components has disjoint intervals
  (**0 ordering collisions**). The ordering is therefore certified by outward-rounded
  interval arithmetic, not by floating-point comparison alone.
- Result (matches the published Maple output):

```
components considered : 1214
selected components   : 200
abundancy             = 1.9978598780056278…  (exact rational < 2)
product               = 1736 decimal digits
log10(product)        ∈ [1735.67367166412814600…, 1735.67367166412814601…]
```

This reproduces `efficiency.txt`’s stated `1.997859878`, `1735.673672`.

Certificate: `m3/results/efficiency_certificate.json` (forbidden `x`, all selected
`(p,a)`, interval bounds, exact abundancy numerator/denominator, exact product).

## 3. Lean verification

`formalization/ajay-opn/AjayOpn/Endgame.lean` defines the exact numerator/denominator and
product and proves, with `norm_num`:

```lean
theorem endgame_abundancy_lt_two :
    (endgameAbunNum : ℚ) / endgameAbunDen < 2

theorem endgame_product_gt_10_1735 :
    (10 : ℕ) ^ 1735 < endgameProduct
```

This is Lean-checked final arithmetic. The **selection/ordering** is certified by the
interval computation, not by Lean; that scope is stated explicitly.

## 4. What this end-game does *not* prove

The product is `10^{1735.67…}`, which is **below** `10^2300`. Therefore this end-game
alone does **not** establish the M3 target. The modern 10^2300 proof needs additional
constraints (roadblock circumvention, branch ordering, special-prime structure, factors
introduced by recursive branches) that are not present in the published end-game script.
No 10^2300 claim is made.

Additional limitations:
- the Maple script uses `p ≤ 10000`, minimal `a`, and the forbidden product `x`; it does
  not by itself enforce the Euler special-prime `p ≡ 1 (mod4)`, `a ≡ 1 (mod4)` condition;
- it uses `p^a` representatives but not the full modern `q+1` prime branching;
- it does not account for factors created by recursive roadblock branches.

Any use of the 1735-class bound must therefore be embedded in the full modern tree, which
is unavailable.

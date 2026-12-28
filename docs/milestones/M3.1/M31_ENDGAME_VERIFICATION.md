# M3.1-E — End-Game Verification Review

## 1. M3 reconstruction (reviewed)

- `eff(p,a) = ln(σ(p^a)/p^a) / ln(p^a)`.
- Forbidden product `x = 4·127·19·7·11·331·97·61·31·13·398581·1093·3·5·307·17`.
- For odd `p ≤ 10000`, `gcd(p,x)=1`, least `a` with `gcd(σ(p^a),x) ≤ 2`.
- Sort by efficiency, multiply while abundancy `< 2`.

M3 implementation:
- exact rational abundancy and integer product;
- 160-digit `mpmath.iv` interval logarithms;
- 0 ordering collisions among 1,214 components;
- result `1.9978598780056278…`, product 1,736 digits,
  `log10 ∈ [1735.67367166412814600…, 1735.67367166412814601…]`;
- matches `efficiency.txt` (`1.997859878`, `1735.673672`).

## 2. Lean verification

`AjayOpn/Endgame.lean` checks:

```lean
endgame_abundancy_lt_two : (endgameAbunNum : ℚ) / endgameAbunDen < 2
endgame_product_gt_10_1735 : 10^1735 < endgameProduct
```

`Certificates/Endgame.lean` packages these into `EndgameCertificate`.
Kernel-checked: final rational inequality and integer lower bound.
External: the selection/order (interval arithmetic) and the Maple comparison.

## 3. Why this is not 10^2300

`10^1735.67 < 10^2300`. The published end-game alone cannot reach the target. Additional
mathematical restrictions are required, including:

- the modern special-prime exact branching (`p^1`, `p ≡ 1 mod4`, `p^{4k+1}`);
- recursive branch factors and roadblock circumvention;
- the complete `q+1` prime representative branching and forbidden order;
- the full tree’s size/abundancy contradictions.

We did **not** alter the forbidden set, exponent rule or input data to force 2300. Any
attempt to do so would be a different, unverified computation.

## 4. Status

The 10^1735 result is rigorously reproduced and Lean-checked at the arithmetic level. It is
**not** a proof of the primary 10^2300 objective, and no such claim is made.

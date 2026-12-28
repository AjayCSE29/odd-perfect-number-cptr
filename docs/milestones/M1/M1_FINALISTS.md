# M1-A3/A4 — Three Finalist Candidates

Selected 2026-12-27 from the refreshed audit. They are chosen for **different computational
profiles**, not because success is predicted. FactorDB was queried for `c` itself before
selection; none has a complete published factorisation. The two known primes are
**certified** by Lucas certificates; all other primes (including any future factor) are at
best probable until certified.

## Common mathematical framework (derived, conditional)

Let `N` be an odd perfect number and `p^a ‖ N`. Then `σ(N) = 2N` and
`σ(p^a) ∣ σ(N)`.

1. If `r` is prime and `r ∣ σ(p^a)`, then `r ∣ 2N`.
2. If additionally `r` is odd, then `r ∣ N`.
3. More sharply, `v_r(N) = v_r(σ(N)) ≥ v_r(σ(p^a))`; so every discovered prime of `c`
   divides `N` with at least the multiplicity it has in `c`.
4. Under Euler's form (`N = P^E m^2`, `P ≡ E ≡ 1 mod 4`), any new prime `r ≡ 3 (mod 4)`
   must occur in `N` to an **even** exponent; only the unique special prime may have odd
   exponent.

These are divisibility implications, **not** new existence theorems. Lemma 1–2 are
formalised in `AjayOpn/Branch.lean`; the exponent-parity consequence uses Euler's theorem
(`odd_perfect_euler_form`).

---

## Finalist 1 — ECM-friendly: t2300 line 1425

### Provenance
- t2300 line **1425** (p, q, c all taken verbatim from the 2/2025 file).
- `p` (136 digits): `5415699606942862039766237570853629139428513983661871982352022736387247118909703592581287602628494498843115962466632296791463116469182037`
- `q = 2`, `q+1 = 3` (prime: **True**).
- `c` (181 digits): `2861129100487185268145810044497410808847810974059673824558404585509319511792309951255173518891615394142327234426364864388737655664993395106667935483670409867174191924393074629283497`
- Tracker source file: `?`; tracker class `?`.
- `c ∣ Φ_{3}(p)` verified (Φ has 272 digits).

### Known factorisation and residual
- known prime (55 digits, exponent 1): `1750873003478316340279547941031164036142834369489993803`
- residual composite (127 digits): `1634115721016438001971952647864587768545980096632775829534446363409695538633953899726422639136988157091757279458955770697899099`
- FactorDB status: **CF** (as of 2026-12-27); no complete published factorisation of `c`.
- M1 certificate: exact product verified; every listed prime is **Lucas-certified**
  (`certificates/m1/finalist_certificates.json`).

### Mathematical restrictions
- `q+1 = 3` is prime and `c ∣ Φ_{3}(p)`, so every prime `r ∣ c` satisfies
  `r ≡ 1 (mod 3)` (edge case `r=3` excluded; it does not occur).
- `p` itself does not divide `c` (`p ∤ Φ_n(p)`), so every `r ∣ c` is a prime **new** relative to
  the base `p`.

### Recommended algorithm and estimates
- **Recommended:** GPU co-ecm first (B1 ≈ 1e6–1e7, B2 ≈ 1e8–1e9) on the 127-digit residual; CPU p−1/p+1 presieve; if no factor, escalate to CADO-NFS only after review.
- **Rough planning estimates (not predictions):** ECM: hours to a few GPU-days for the stated B1 range. Full GNFS at 127 digits is a major computation (~10^3–10^4 core-hours class), not scoped for M2 without review. Memory: ECM < 1 GB; GNFS several GB.


### Induced-prime consequence for Finalist 1
The certified prime `r` (55 digits) satisfies `r ≡ 3 (mod 4)`, `r ≡ 1 (mod 3)`, and
`v_r(c) = v_r(Φ_3(p)) = 1`. In any odd perfect `N` with this component, `r ∣ N`; since
`r ≡ 3 (mod 4)`, its exponent in `N` is even, hence at least 2. The `σ(p^2)` component
supplies only one copy of `r`, so **some other prime component of `N` must also have `r`
in its divisor sum** — a forced additional branch, not merely one new prime.

---

## Finalist 2 — medium difficulty: t2300 line 1472

### Provenance
- t2300 line **1472** (p, q, c all taken verbatim from the 2/2025 file).
- `p` (61 digits): `2267484752431378289741373169495928917808122381148139172440559`
- `q = 4`, `q+1 = 5` (prime: **True**).
- `c` (182 digits): `17879705839875819891631524467899595263885604133259836677162593222267551349866797525252569134664649593121371172755660144859583377109035586080263218887580691039373593385755512598398941`
- Tracker source file: `?`; tracker class `?`.
- `c ∣ Φ_{5}(p)` verified (Φ has 242 digits).

### Known factorisation and residual
- known prime (45 digits, exponent 1): `124492503471650275158169705268636593783116241`
- residual composite (138 digits): `143620742946561665343534414452598343708240934630227240827611874126798930616775925883190963105769052845265348529308951739154371344140954701`
- FactorDB status: **CF** (as of 2026-12-27); no complete published factorisation of `c`.
- M1 certificate: exact product verified; every listed prime is **Lucas-certified**
  (`certificates/m1/finalist_certificates.json`).

### Mathematical restrictions
- `q+1 = 5` is prime and `c ∣ Φ_{5}(p)`, so every prime `r ∣ c` satisfies
  `r ≡ 1 (mod 5)` (edge case `r=5` excluded; it does not occur).
- `p` itself does not divide `c` (`p ∤ Φ_n(p)`), so every `r ∣ c` is a prime **new** relative to
  the base `p`.

### Recommended algorithm and estimates
- **Recommended:** GPU co-ecm on the 138-digit residual at B1 ≈ 1e6–1e7; CPU screening; CADO-NFS is the fallback for a full solve.
- **Rough planning estimates (not predictions):** ECM: hours to GPU-days. Full GNFS at 138 digits: roughly an order of magnitude beyond 127 digits (~10^4–10^5 core-hours class). Memory: ECM < 1 GB; GNFS ~8–16 GB.


### Induced-prime consequence for Finalist 2
The certified prime `r` (45 digits) satisfies `r ≡ 1 (mod 4)`, `r ≡ 1 (mod 5)`, and
`v_r(Φ_5(p)) = 1`. In an odd perfect `N`, `r ∣ N`. Because `r ≡ 1 (mod 4)`, `r` **may** be
the Euler special prime (odd exponent) or a non-special prime (even exponent). In either
case, if `v_r(N) ≥ 2` then another component must contribute an `r`, because this component
contributes exactly one.

---

## Finalist 3 — difficult: t2300 line 1436

### Provenance
- t2300 line **1436** (p, q, c all taken verbatim from the 2/2025 file).
- `p` (7 digits): `2409829`
- `q = 42`, `q+1 = 43` (prime: **True**).
- `c` (181 digits): `4738863440831443873154695601758391283265279500137890067994721257986323466296201317508090662276938029823428873392587326117241608389003422736133947886624574651508759523956509661529871`
- Tracker source file: `?`; tracker class `?`.
- `c ∣ Φ_{43}(p)` verified (Φ has 269 digits).

### Known factorisation and residual
- no known prime factor
- residual composite (181 digits): `4738863440831443873154695601758391283265279500137890067994721257986323466296201317508090662276938029823428873392587326117241608389003422736133947886624574651508759523956509661529871`
- FactorDB status: **C** (as of 2026-12-27); no complete published factorisation of `c`.
- M1 certificate: exact product verified; every listed prime is **Lucas-certified**
  (`certificates/m1/finalist_certificates.json`).

### Mathematical restrictions
- `q+1 = 43` is prime and `c ∣ Φ_{43}(p)`, so every prime `r ∣ c` satisfies
  `r ≡ 1 (mod 43)` (edge case `r=43` excluded; it does not occur).
- `p` itself does not divide `c` (`p ∤ Φ_n(p)`), so every `r ∣ c` is a prime **new** relative to
  the base `p`.

### Recommended algorithm and estimates
- **Recommended:** ECM only for factors of moderate size (e.g. ≤ 60 digits); a full GNFS at 181 digits is not a realistic M2 target. Do not commit without human review.
- **Rough planning estimates (not predictions):** ECM: GPU-days for a limited B1 ladder. Full GNFS at 181 digits is far beyond this environment/budget (order 10^7+ core-hours class). Memory: ECM < 1 GB; GNFS would need tens of GB.


### Structural remark for Finalist 3
`p = 2409829` is small (7 digits), so `Φ_43(p)` (269 digits) is cheap to recompute exactly;
`c` (181 digits) divides it. Any prime `r ∣ c` satisfies `r ≡ 1 (mod 43)`. No factor is
known, so no induced prime is currently forced; this is the clean “hard unknown” profile.

---

## Selection rationale

| | Finalist 1 (1425) | Finalist 2 (1472) | Finalist 3 (1436) |
|---|---|---|---|
| residual digits | 127 | 138 | 181 |
| known certified prime | P55 (≡3 mod 4) | P45 (≡1 mod 4) | none |
| `q+1` | 3 | 5 | 43 |
| order restriction | `r ≡ 1 mod 3` | `r ≡ 1 mod 5` | `r ≡ 1 mod 43` |
| profile | ECM-friendly / forced branch | medium | difficult |

> These are **planning classes**, not claims that any candidate is factorable. The M1
> benchmark shows ECM throughput, not ECM success probability; no probability is asserted.

# M3.1-D — Branch Certificate Specification

## 1. Transition record (JSON)

```json
{
  "parent_id": "string|null",
  "assumptions": ["p^a || N", "N odd perfect", "..."],
  "selected_prime": "p",
  "exponent": 2,
  "divisibility": ["c | sigma(p^2)", "c = P55*F48*C79"],
  "new_primes": [{"prime": "...", "certificate": "ref", "certified": true}],
  "remaining_cofactors": [{"value": "...", "composite": true}],
  "justification": "sigma(p^a)|sigma(N)=2N; odd prime factors divide N",
  "certificate_refs": ["..."],
  "children": ["id"],
  "terminal_status": null
}
```

Allowed terminal statuses are exactly M3-G’s seven. `terminal_status` **must** be
accompanied by a proof/certificate reference; it may never be inferred from a failed search.

## 2. Soundness rule

A transition from a state containing `p^a || N` may add a prime `r` to the state only if:

1. `r` is prime (certificate);
2. `r | σ(p^a)` (exact divisibility certificate);
3. `r` is odd (or the factor 2 is handled separately);
4. `σ(p^a) | 2N` (from `N` perfect);
hence `r | N` (Lean: `odd_prime_dvd_of_perfect`).

A transition may declare a child **closed** only with one of:

- an abundancy `> 2` proof;
- a size `> 10^2300` proof;
- a mathematical contradiction;
- a certified roadblock circumvention (with bound and all sub-branches certified).

## 3. F1 example

```json
{
  "parent_id": null,
  "assumptions": ["N odd perfect", "p^2 || N"],
  "selected_prime": "5415...2037",
  "exponent": 2,
  "divisibility": ["c | p^2+p+1", "c = P55*F48*C79"],
  "new_primes": [
    {"prime":"1750...3803","certified":true,"certificate":"P55 Lucas"},
    {"prime":"2521...1647","certified":true,"certificate":"PARI primecert"},
    {"prime":"6481...1317","certified":true,"certificate":"PARI primecert"}
  ],
  "remaining_cofactors": [],
  "justification": "sigma(p^2)|2N; odd prime factors divide N; P55,F48 are 3 mod 4 and force extra components",
  "children": ["P55-forced", "F48-forced", "C79-special-or-forced"],
  "terminal_status": null
}
```

`terminal_status` is `null`: **factoring `c` does not close the branch**.

## 4. Machine representation

The inventory is `M3_BRANCH_INVENTORY.json`; transitions are not instantiated because
parent branches are missing. The Lean API is
`AjayOpn.Certificates.Branching.F1BranchCertificate` (finite transition soundness) and
`AjayOpn.Certificates.Completeness.TreeCertificate` (shape only). No global tree object is
claimed to be complete.

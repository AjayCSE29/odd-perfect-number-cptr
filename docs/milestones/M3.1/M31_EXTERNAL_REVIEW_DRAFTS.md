# M3.1-F — External Review Drafts (not sent)

## Draft 1 — to Pascal Ochem (modern tree / missing artifacts)

**Subject:** Request for the modern 10^2300 proof-tree artifacts (`l.pf`, `emin`, tree log)

Dear Dr Ochem,

We are independently reconstructing the public OPN proof architecture. We have reproduced
the historical Rao 10^1500 baseline and built a full t2300 frontier inventory. The public
page exposes `t2300.txt`, `mwrb2200.txt`, `checkfacts`, `540.log` and `efficiency.txt`, but
we cannot locate:

1. the modern proof-tree implementation;
2. the `l.pf` and `emin` inputs referenced by `540.log`;
3. parent-branch information / a complete 10^2300 computation log;
4. current roadblock closure records.

Could you confirm whether these are publicly available, and if so where? We will not
substitute approximate data or relabel the 2011 Rao implementation as your modern method.
Our audit is in `M31_SOURCE_RECOVERY.md` / `M31_MISSING_ARTIFACTS.csv`.

Respectfully,
The Ajay Construction research team

## Draft 2 — to Michael Rao (historical `pfn`)

**Subject:** Historical `pfn` 10^1500 baseline — input substitution and output semantics

Dear Dr Rao,

We built `pfnth` from the 2011 source (link-order fix only) and ran
`pfnth -t 28 -SIZE 1500 -X4 3 -X2 7` on the published
`facts.size1500.ver2.BETA2.txt` (ver1 is not published). The run terminated with `END`,
28/28 thread results `RET=1`, no `RET=0`, exit 0, wall 1:40:05, peak RSS 2.39 GB.

Questions:
1. Is `RET=1` the intended “all branches closed” signal, and is the absence of
   `forceds_fail`/`RET=0` sufficient to read the run as the 10^1500 closure?
2. Is `ver2.BETA2` a valid substitute for `ver1`, or are the datasets semantically different?
3. Is there a published output hash/record we can compare against?

We do not use this as evidence for 10^2300.

## Draft 3 — to Kevin Buzzard (Lean / certificate architecture)

**Subject:** Certificate-first OPN formalisation: trust boundaries and ECPP gap

Dear Professor Buzzard,

We have a Lean 4.37.1/Mathlib project with 37 audited theorems (no `sorry`/`axiom`), a
kernel-checked Euler structural theorem, an F1 branch lemma for odd valuations, and
kernel-checked F1 arithmetic/valuation/order facts. Our certificate architecture separates
untrusted search, certificate generation/parsing, independent verification, Lean theorem
construction and global composition.

The current gap: Mathlib has `lucas_primality` but no ECPP checker. F1’s 136-digit `p` and
48/79-digit factors are certified by PARI `primecert`/`primecertisvalid`, not by Lean.
We would value your review of (a) whether converting Pocklington/Lucas chains to Lean is
the right next step, and (b) what ECPP support would be needed for kernel-only
certification. We have not introduced any custom axioms or `native_decide`.

Drafts only; nothing has been sent.

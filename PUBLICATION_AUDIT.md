# Publication Audit — `odd-perfect-number-cptr`

## Repository

- URL: https://github.com/AjayCSE29/odd-perfect-number-cptr
- Visibility: **PUBLIC**
- Owner: AjayCSE29
- Default branch: `main`
- Publication history is a **new sanitised snapshot history**, not the canonical private history.

## Milestones and refs

| Milestone | Original SHA | Public tag | Public commit |
|---|---|---|---|
| M0 | `597301960dbb87c1d6a9b9eba9107bf0fe3df80a` | `m0-baseline` | `ce8da72703ebaad9831c95cb3c3f244b2b842497` |
| M1 | expected `4ba01c9a…`; tag actually `6b246d11…` | `m1-complete` | `74f2d444f0700ab268491e9396db4bc135037440` |
| M1.1 | `2955c476…` | `m1.1-complete` | `a4b153752794ff31e0acbe67685bdd0655a72f04` |
| M2 | `a0fff258…` | `m2-f1-complete` | `fa2e5ce8a1a89d488401673504531c137cab5863` |
| M3 | `711eb508…` | `m3-reconstruction-complete` | `6eab0c536a1bd2524f2401b273fcbe7a3265445f` |
| M3.1 | `8ef42a7a…` | `m3.1-certificate-architecture` | final `main` commit (tag) |

**M1 discrepancy:** the canonical tag `m1-complete` points to `6b246d1`, not the expected
`4ba01c9`. `4ba01c9` is its immediate documentation-clarification child. The public M1
snapshot uses `4ba01c9`; the canonical tag was **not** rewritten.

## Gates

- Secret scan: **PASS** (Gitleaks history + worktree: 0 findings in public repo).
- Licensing: **PASS with exclusions**; raw third-party datasets/sources not bundled.
- Size: ~13 MB Git tree; no file >50 MB; no LFS.
- Fresh clone: tags, manifests, F1 reconstruction, Lean build verified.
- No `N > 10^2300` claim; no branch-closure/priority claim.

## Excluded from public repo

Raw Ochem datasets (`t2300`, `mwrb2200`, `checkfacts`), Rao/co-ecm/CADO sources and
builds, `.lake`/compiled artifacts, `M3_BRANCH_INVENTORY.json` (raw p,q,c), environment
credentials/IPs, and private infrastructure details. These remain in the private offline
archive; hashes/URLs and retrieval instructions are public.

## Limitations

The global theorem is open. Modern Ochem inputs (`l.pf`, `emin`), implementation and
complete 10^2300 record are not public. The end-game reaches 10^1735, not 10^2300.
PARI/Lucas primality of F1's large primes is externally verified, not kernel-checked.

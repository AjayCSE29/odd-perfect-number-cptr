# Security Audit

## Scans

| Scan | Result |
|---|---|
| Gitleaks `git` on canonical history (7 commits, ~377 MB) | 0 leaks |
| Gitleaks `dir` on canonical worktree | 3 generic-api-key hits, all excluded third-party/build false positives |
| Gitleaks `git` on public history | **0 leaks** |
| Gitleaks `dir` on public tree | **0 leaks** |
| Manual key/token regex (SSH/PGP/GitHub/AWS/Slack) | none |
| Private IP/hostname/SSH fingerprint search | none after sanitisation |

The three canonical-worktree hits were:

1. GMP-ECM’s `howto-gitlab-making-releases.txt` (a documentation token placeholder);
2. two Mathlib `.lake` trace/build files (false positives).

None is in the public repository.

## Sanitisation

Public copies replace research-VM IPs, hostnames, private LAN addresses and home paths
with placeholders (`<research-vm>`, `<research-vm-host>`, `<private-lan>`, `~`).
No credentials, private keys, cloud tokens, shell histories, or authentication files were
ever tracked. The canonical repository is unchanged.

## Remaining findings

**None unresolved.** The public tree was scanned again after the final erratum/metadata
changes.

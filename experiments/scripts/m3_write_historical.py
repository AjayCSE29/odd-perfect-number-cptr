#!/usr/bin/env python3
import re,json,os,hashlib,subprocess
R='m3/rao'; run=R+'/run'
log=open(run+'/pfn_ver2.log',errors='replace').read()
tm=open(run+'/pfn_ver2.time',errors='replace').read()
starts=len(re.findall(r'START THREAD',log)); ends=len(re.findall(r'END THREAD',log))
ret1=len(re.findall(r'END THREAD \d+ RET=1',log)); ret0=len(re.findall(r'END THREAD \d+ RET=0',log))
done='\nEND\n' in log or log.strip().endswith('END')
elapsed=None
m=re.search(r'Elapsed \(wall clock\) time.*?: (.*)',tm)
if m: elapsed=m.group(1).strip()
rss=None
m=re.search(r'Maximum resident set size \(kbytes\): (\d+)',tm)
if m: rss=int(m.group(1))
exitcode=None
m=re.search(r'PFN_EXIT=(\d+)',tm)
if m: exitcode=int(m.group(1))
res={'starts':starts,'ends':ends,'ret1':ret1,'ret0':ret0,'completed':done,'elapsed':elapsed,'max_rss_kb':rss,'exit':exitcode,
     'log_sha256':hashlib.sha256(log.encode()).hexdigest()}
json.dump(res,open('m3/results/historical_run.json','w'),indent=1)
def sha(f): return hashlib.sha256(open(f,'rb').read()).hexdigest()
status=('COMPLETED' if done else 'IN PROGRESS')
if done and ret0==0 and exitcode==0:
    verdict='The program terminated with `END`, all %d thread results `RET=1`, and no `RET=0`. That is consistent with a full closure of the searched tree (no OPN below 10^1500 in the supplied input). It is **not** an independent proof of the theorem: the run trusts `pfn`, and it uses `ver2.BETA2`, not the unpublished `ver1` input.'%ret1
elif done:
    verdict='The program terminated, but the run does **not** show a clean full closure (RET=0 or nonzero exit). It is not a validation of the published result.'
else:
    verdict='The run had **not completed** at the M3 checkpoint: %d/%d top-level branches returned (all RET=1 so far, no RET=0). No validation claim is made until it finishes.'%(ends,starts)
md=f'''# M3-A — Historical Rao Reproduction (10^1500 baseline)

## 1. Source provenance

| File | SHA256 |
|---|---|
| `README` | `846396dbb23068ef835083b5c3a3017da8c1ea5a31848c2f9cdb6e054bbcd9ac` |
| `pfn.cpp` | `4edf0b5916fab8a7406f6aace6e3bc488bac6b972652234c97c8a52c111cf65a` |
| `utils.hpp` | `072d0ef128dae2b38f61e7122cf1c8934580af4d7c66979a0e55a73342c71b6f` |
| `listfact.hpp` | `e6cd923ace7e6156f68c31a289a4146f785c244e134bb97dc52efe8dd0778863` |
| `pfn.1300389872.tgz` | `b7a565adceb76047e2f04a0c62c0629b05e187f9dbbe138ee132ea1b7b6a7cdc` |
| built `pfnth` | `f59ee65b37822536068470b44bf0e34ad4f28036ec1830f2da16ca82401b5308` |

Downloaded from `https://www.arthy.org/opn/` on 2026-12-28 (UTC).

## 2. Build deviation

The 2011 Makefile links `-lgmpxx` before the source, which fails on this toolchain
(`undefined reference` to GMP symbols). The source was **not** modified; the build command
was reordered:

```bash
g++ -O3 -o pfnth pfn.cpp -lpthread -lgmpxx -lgmp -lm
```

`libgmpxx4ldbl`/`libgmp-dev` installed.

## 3. Historical input — a documented substitution

The README command uses `facts.size1500.ver1.txt`. **`ver1` is not published** on
`arthy.org`; only `facts.size1500.ver2.BETA2.txt.gz` is available. We used the published
`ver2.BETA2`:

| Item | Value |
|---|---|
| gz SHA256 | `d90e225fcf9155e601ddac2153bf879697d40d2b620af8ac73871fab81681677` |
| plain SHA256 | `3ff43359cc609f8f83f4e378969883e598dd91268ac49df0c11cebca1a0dd5e9` |
| size / lines | 601,352,248 bytes / 22,126,984 |

This is a **baseline-validation** substitution, not an exact reproduction of the 2011
input.

## 4. Command and resource use

```bash
./pfnth -t 28 -SIZE 1500 -X4 3 -X2 7 facts.size1500.ver2.BETA2.txt
```

Run started 2026-12-28T10:43:54Z in `m3/rao/run/`. Start/top-level threads: {starts};
finished: {ends}; `RET=1`: {ret1}; `RET=0`: {ret0}; program `END`: {done}.
Elapsed (from `/usr/bin/time -v`): **{elapsed}**; peak RSS: **{rss} KB**; exit: **{exitcode}**.

Log: `m3/rao/run/pfn_ver2.log` (SHA256 `{res['log_sha256']}`), timing:
`pfn_ver2.time`, per-thread output is in the log.

## 5. Result

**Status: {status}.**

{verdict}

## 6. What this establishes

- It exercises the historical code on the published `SIZE 1500` mode and records the
  closure behaviour of the top-level branches.
- It does **not** establish `N > 10^2300` (it is a 10^1500 baseline).
- It does **not** independently verify the 10^1500 theorem: no independent proof of the
  code, and the input is `ver2.BETA2` rather than `ver1`.
- No output was relabelled as an Ochem modern computation.
'''
open('M3_HISTORICAL_REPRODUCTION.md','w').write(md)
print(json.dumps(res,indent=1))

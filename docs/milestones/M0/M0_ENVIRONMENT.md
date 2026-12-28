# M0 — Environment Inventory

**VM:** `<research-vm-host>` at `<research-vm>` (Ubuntu user `ubuntu`, passwordless sudo).
**Inventory captured:** 2026-12-27, 15:05–15:54 UTC. Tool versions and commits in
`certificates/toolchain_versions.json`; raw command output in
`certificates/environment_capture.txt`.

## 1. Actual machine vs. expected

| Item | Expected | Actual | Verdict |
|---|---|---|---|
| GPU | NVIDIA L4, ~22 GB | L4, 23,034 MiB (22.5 GiB) | matches |
| RAM | ~124 GB | 121 GiB usable, 0 B swap | matches (GiB vs GB) |
| Storage | 300 GB SSD | `/dev/vda` 300 GB, ext4, 291 G usable | matches |
| OS | Linux | Ubuntu 22.04.5 LTS, kernel 5.15.0-202-generic x86_64 | matches |
| CUDA | — | runtime 13.0, toolkit 13.0.48 (`/usr/local/cuda`), driver 580.196.07 | **newer than expected** |

## 2. CPU

- AMD EPYC 9554 64-Core Processor (virtualised): **28 vCPUs**, 1 thread/core.
- `lscpu` reports 28 sockets / 1 core / 1 thread per core (VM topology), 28 logical CPUs.
- Flags include `avx512f`, `avx512vl`, `avx512dq`, `avx512ifma`, `avx512vbmi`, `vaes`, `sha_ni`.
- `nproc = 28`.

## 3. Memory and storage (start / end of M0)

- RAM: 121 GiB total, ~119 GiB available at start; no swap.
- Root filesystem at start: 17 G used, 275 G available (6%).
- Root filesystem at final check: **33 G used, 259 G available (12%)**.
- Repo size at final check: **13 G** total (`du` includes co-ecm test/benchmark builds):
  - `formalization/ajay-opn/.lake` (Mathlib oleans/sources) 7.8 G
  - `datasets/` 749 M (incl. `checkfacts.txt.gz` 667 M, `t2300.txt` 47 M)
  - `factorization/` ~1.5 G (CADO 315 M, co-ecm builds + test binaries, GMP-ECM)
  - `branch-analysis/` 23 M, `literature/` 6 M, `benchmarks/` 368 K.

## 4. GPU / CUDA

- `NVIDIA L4`, 23,034 MiB, compute capability 8.9 (`sm_89`), 0 MiB used at idle.
- Driver 580.196.07; `nvidia-smi` reports CUDA 13.0.
- `nvcc` present at `/usr/local/cuda/bin/nvcc` (13.0.48), **not on `PATH`**.
- Under load (co-ecm): ~41% mean SM utilisation (bursty, peaks 100%), 2.6 GiB VRAM,
  41 W mean / 64 W peak, 43 °C, SM clock ~2025 MHz.

## 5. Toolchain (before → after)

Initially present: gcc/g++ 11.4.0, make 4.3, git 2.34.1, python 3.10.12, `nvcc` 13.0.48,
`nvidia-smi`. **Missing:** cmake, pip, GMP headers, autotools, any math software.

Installed for M0 (all via apt / pip / source, no infra changes):
`libgmp-dev`, `libecm-dev`, `cmake` 3.22.1, `python3-pip`, `autoconf`, `automake`,
`libtool`, `m4`, `pkg-config`, `python3-flask`, `python3-requests`, `poppler-utils`,
`gmpy2` 2.3.2, `sympy` 1.14.0, `elan` 4.5.0, Lean 4.37.1.

## 6. Existing mathematical software

**None** pre-installed: no SageMath, PARI/GP, GMP-ECM binary, YAFU, msieve,
CADO-NFS, Lean/Lake, Magma or Maple. Only `libecm1`/`libecm-dev` 7.0.4 were present
as libraries. All tools used in M0 were built or installed from source/packages.

## 7. Network and access notes

- General egress works (`lirmm.fr`, `github.com`, `arxiv.org` reachable).
- **INRIA GitLab blocks automated downloads** for this host: `git clone` of
  `gitlab.inria.fr/zimmerma/ecm` and `.../cado-nfs` fails, and archive URLs return a
  522-byte HTML bot page. Mirrors used instead:
  `github.com/sethtroisi/gmp-ecm` (7.0.6-dev) and `github.com/cado-nfs/cado-nfs`.
- Mersenne Forum returns **HTTP 403** to this client (Cloudflare); forum content was
  not ingested. This is recorded as a literature-access limitation.
- AMS `mcom` PDF returned **403**; the paper was identified via Crossref instead.

## 8. Deviations / blockers

1. CUDA is 13.0, not the CUDA 10 named in co-ecm's README. co-ecm nevertheless
   compiles and runs on `sm_89` (see `FACTORIZATION_BENCHMARK.md`).
2. No `cmake`/`pip`/GMP headers initially — installed, not pre-provisioned.
3. INRIA GitLab download block (mirrors used; commit IDs recorded).
4. Mersenne Forum 403 (not used as a primary source in M0).
5. No CPU/GPU temperature or ECC telemetry beyond `nvidia-smi`; L4 has no ECC.

No SSH configuration, partition table, or cloud infrastructure was modified.

# M0-D — Factorisation Benchmarking

All benchmarks are small, synthetic and bounded. **No production factorisation was
launched.** Raw records: `benchmarks/results/`, configs `benchmarks/configs/`,
generators `experiments/`, data `benchmarks/data/`.

## 1. Hardware / software

| | |
|---|---|
| CPU | AMD EPYC 9554, 28 vCPUs |
| GPU | NVIDIA L4, 23,034 MiB, `sm_89` |
| CUDA / driver | 13.0.48 / 580.196.07 |
| GMP-ECM | 7.0.6-dev, commit `8ea5e214`, `--enable-openmp --enable-asm-redc` |
| co-ecm | commit `b81f7ff5`, built with CMake 3.22 + CUDA 13, `BITWIDTH ∈ {192,256,384}` |
| CADO-NFS | commit `692ecb7e` |
| GMP | 6.2.1 |

## 2. Build reliability

| Tool | Result |
|---|---|
| GMP-ECM 7.0.6 | **builds** (autoreconf/configure/make); `make check` **4/4 pass** |
| co-ecm (BW 192, 256, 384) | **builds** on CUDA 13 / `sm_89`; `ctest` **38/38 pass** |
| CADO-NFS | builds after installing `python3-flask`; 64-digit GNFS run succeeds |

**CUDA-10 compatibility note:** co-ecm's README names CUDA 10, but it compiles and its
full test-suite passes with **CUDA 13.0.48**. Required build choices here:
`GPU_ARCH=sm_89` (the auto-detect path calls a `deviceQuery` binary that no longer
exists) and an explicit `BITWIDTH`. A `make test` before `make all` reports tests
“Not Run”; build all targets first. INRIA GitLab blocked automated source download, so
GitHub mirrors were used (commits pinned above).

## 3. Throughput (controlled, hard composites)

Workload: four 190-bit semiprimes with ~95-bit least prime factors, so no factor is found
within the allocated effort. `B1=11,000`, `B2=1,100,000`, `8,192` curves/number =
**32,768 curves** = one co-ecm batch.

| Engine | Stage-1 c/s | Stage-1+2 c/s | Wall | Peak RSS |
|---|---|---|---|---|
| co-ecm BW192 | 115,657 | **36,141** | 1.30 s | 131 MB |
| co-ecm BW256 | 72,490 | **26,343** | 1.58 s | 145 MB |
| co-ecm BW384 | 28,934 | **13,274** | 2.82 s | 182 MB |
| GMP-ECM, 1 core | — | **119.4** | 68.64 s | 4.6 MB |
| GMP-ECM, `OMP_NUM_THREADS=28` | — | **119.2** | 68.65 s | 4.6 MB |

Findings:
- **GPU is ~220× a single CPU core** at 256-bit width (26,343 / 119.4), ~300× at 192-bit.
- GMP-ECM's OpenMP does **not** parallelise curves: 1 and 28 threads took identical time.
  A 28-*process* CPU campaign is bounded by ~28 × 119 ≈ 3,340 c/s, i.e. the GPU is still
  ~8× the 28-core aggregate (theoretical; not directly measured under memory contention).
- **Caveat on BW192:** the tool's own comment asks for `BITWIDTH` to be 32 bits wider than the
  modulus. The 190-bit workload at BW192 is therefore at the documented safety margin. It
  reproduced known factors, but **BW256 is the recommended production build**.
- co-ecm cost is fixed by **compile-time `BITWIDTH`**, not by the actual input size inside
  it: 192→256→384 bits costs 1.00 : 1.47 : 2.72 in wall time for the same 32k curves.

## 4. Discovery of known factors

Synthetic semiprimes with known `k`-bit prime factors; factors were verified against the
generator's primes (GPU: 12/12 at every size; CPU: all found). `B2 = 100·B1`.

| k (bits) | B1 | effort | GPU n/found | GPU wall | GPU curves | GPU c/s | CPU n/found | CPU wall* |
|---|---|---|---|---|---|---|---|---|
| 40 | 3,000 | 2,000 | 12/12 | 0.73 s | 24,000 | 59,776 | 12/12 | 0.10 s |
| 50 | 11,000 | 2,000 | 12/12 | 1.14 s | 24,000 | 29,712 | 12/12 | 0.25 s |
| 60 | 50,000 | 2,000 | 12/12 | 3.56 s | 24,000 | 8,840 | 12/12 | 0.53 s |
| 70 | 250,000 | 1,000 | 12/12 | 10.38 s | 12,000 | 1,958 | 4/4 | 2.65 s |

\* CPU = 12 concurrent single-thread GMP-ECM processes (4 for k=70).

**Honest conclusion — GPU is not always faster in wall-clock.** co-ecm executes the
*whole* allocated effort per batch even when a factor is found early, whereas GMP-ECM
stops at the first factor. On these small, easy batches the CPU campaign finished
7×–20× sooner despite ~200× lower per-curve throughput. The GPU wins when the workload
is large or the factors are hard (many curves must actually be run), not for short
“easy-factor” batches with the default batch granularity. Tuning `effort`/batch size is
required to realise GPU throughput on easy inputs.

## 5. Resource use (sustained GPU run)

Workload: 4 hard 190-bit numbers, `effort=100,000`; 316,384 curves executed in 11.8 s
(26,778 c/s). Sampled with `nvidia-smi` every 0.5 s:

| Metric | Value |
|---|---|
| SM utilisation | mean **41 %**, peak 100 % (bursty: kernel launches + host checks) |
| Memory-controller utilisation | mean 16.7 % |
| VRAM | **2.6 GiB** peak (of 23.0 GiB) |
| Board power | mean 41 W, peak 64 W |
| Temperature | 43 °C |
| SM clock | ~2025 MHz |
| Host CPU | 33 % of one job (`/usr/bin/time`) |
| Host RSS | **158 MB** |

## 6. Pollard rho, p−1, p+1

Pollard–Brent rho (own GMP implementation, `experiments/rho_bench.c`), single core:

| Least factor | Steps | Wall |
|---|---|---|
| 40-bit | 336,127 | **0.09 s** |
| 50-bit | 10,787,455 | **2.79 s** |
| 60-bit | 191,155,199 | **48.33 s** |

p−1 / p+1 on crafted numbers whose special prime is smooth (126-bit `p` with `p−1`
100-smooth; 123-bit `p` with `p+1` smooth; ~276-bit composites), `B1=5,000`, `B2=500,000`:

| Method | Factor | Wall |
|---|---|---|
| GMP-ECM `-pm1` | 38-digit prime | **0.01 s** |
| GMP-ECM `-pp1` | 37-digit prime | **0.00 s** |

These confirm the expected shape: rho is `O(√p)`; p−1/p+1 are instantaneous only when the
group order is smooth.

## 7. CADO-NFS (GNFS sanity run)

64-digit semiprime (two 32-digit primes, product verified):
**52.3 s wall**, 928.6 CPU-s, 43.6 MB peak RSS, 28 threads. Both output factors equal the
generator's primes exactly. This validates the NFS build; it is not a production run.

## 8. Recommended production strategy (for M1, not executed here)

1. **Triage first:** re-query the OPN Tracker live; drop the 481 stale `t2300` rows and
   resolve the 2,991 unmatched rows before spending compute.
2. **CPU** for small batches / easy factors and for p−1/p+1 presieving; GMP-ECM is
   efficient and stops early.
3. **GPU (co-ecm)** for hard, large-`B1/B2` stages and large candidate batches; size
   `effort` to the expected curve count and keep batches full. Build the smallest
   `BITWIDTH` that safely exceeds the largest input (256-bit covers all 190-bit work and
   is ~1.5× cheaper than 384-bit).
4. **CADO-NFS** only for composites that survive ECM at the appropriate level; the
   64-digit run shows the build is sound, but GNFS cost grows steeply (M0 did not attempt
   any production-size NFS).
5. Do **not** assume a GPU speed-up for a specific batch: measure `effort`-matched
   wall-clock first. The M0 data show the crossover is workload-dependent.

## 9. Integrity notes

- All test composites are synthetic and their factors are known a priori; success was
  verified against those primes.
- ECM “factors found” are prime factors only up to probable-primality (GMP/co-ecm output);
  no ECPP certificates were produced.
- Throughput numbers are single-run and machine-specific; treat as order-of-magnitude.

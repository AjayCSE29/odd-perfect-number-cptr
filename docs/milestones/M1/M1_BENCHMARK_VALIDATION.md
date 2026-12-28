# M1-C — Fair CPU/GPU Benchmark Validation

Raw records: `benchmarks/m1/results/cpu_gpu_throughput.json`,
`benchmarks/m1/results/discovery.json`; configs in `benchmarks/m1/configs/`.
All tests use synthetic composites with **known** factors; success was checked against the
generator's primes. No production campaign was run.

## 1. Configuration

| | |
|---|---|
| CPU | AMD EPYC 9554, 28 vCPUs |
| GPU | NVIDIA L4, 23,034 MiB, `sm_89`, CUDA 13.0.48 |
| GMP-ECM | 7.0.6-dev, commit `8ea5e214`, `OMP_NUM_THREADS=1` per worker |
| co-ecm | commit `b81f7ff5`, `BITWIDTH=256`, `GPU_ARCH=sm_89` |
| CADO-NFS | commit `692ecb7e` |

## 2. Equal-effort throughput

28 hard 190-bit semiprimes (least factor ≈95 bits), `B1=11,000`, `B2=1,100,000`,
**1,024 curves/number (28,672 curves nominal)**. The factors are hard enough that almost no
worker finds one; actual curves executed are recorded.

| Engine | Workers | Wall (s) | Curves executed | Curves/s | Core-seconds |
|---|---|---|---|---|---|
| GMP-ECM | 1 | 237.46 | 28,672 | **120.75** | 237.5 |
| GMP-ECM | 4 | 59.13 | 28,115 | 475.5 | 236.5 |
| GMP-ECM | 14 | 17.10 | 27,547 | 1,611 | 239.4 |
| GMP-ECM | 28 | **8.75** | 28,109 | **3,214** | 244.9 |
| co-ecm (256) | 1 GPU | 1.40 | 28,672 | **20,450** | — |

- CPU scaling is near-linear: 4→3.9×, 14→13.3×, 28→26.6×.
- GPU short run: wall 1.40 s (includes startup); kernel log **28,672 curves / 999 ms =
  28,700 c/s**.
- **GPU vs 28 CPU workers: 6.4× wall-clock** (8.75/1.40); **8.2×** on sustained
  curves/s (below). **GPU vs 1 core: ≈170–220×.**

### Sustained GPU resource run

`effort=20,000` on 28 numbers (560,000 nominal curves), 21.1 s wall; 556,384 curves in
20.78 s = **26,771 c/s**.

| Metric | Value |
|---|---|
| SM utilisation | mean **67 %**, peaks 100 % |
| VRAM | **2,606 MiB** peak |
| Power | mean **57 W** (peak ~67 W) |
| Host RSS | ~160 MB |
| Host CPU | one coordinating thread |

## 3. Discovery, with full-batch accounting

12 semiprimes per size, known `k`-bit least factor, `B2 = 100·B1`, CPU = 12 concurrent
single-thread GMP-ECM workers; GPU = one co-ecm batch.

| k | B1 | effort | CPU curves | CPU wall | GPU nominal curves | GPU wall | CPU faster by |
|---|---|---|---|---|---|---|---|
| 50 | 11,000 | 2,000 | **158** | **0.40 s** | 24,000 | 1.20 s | 3.0× |
| 60 | 50,000 | 2,000 | **207** | **0.95 s** | 24,000 | 3.56 s | 3.8× |

Both resolved 12/12. **co-ecm executed 116–152× more curves than the CPU needed**, because
it runs the whole allocated batch even after an early factor. This is the key caveat:
per-curve GPU throughput does **not** imply lower wall-clock on easy batches.

## 4. Pollard rho, p−1, p+1

| Method | Input | Result |
|---|---|---|
| Pollard–Brent rho | 40-bit least factor | 0.09 s |
| Pollard–Brent rho | 50-bit least factor | 2.77 s |
| Pollard–Brent rho | 60-bit least factor | 48.53 s |
| GMP-ECM p−1 | smooth 126-bit prime | 0.01 s |
| GMP-ECM p+1 | smooth 123-bit prime | 0.01 s |

## 5. Conclusions (measured, not assumed)

1. **GPU wins throughput** by ~8× over all 28 CPU cores on hard ECM workloads and is the
   right engine for long stage-1/2 ladders.
2. **CPU wins small/easy batches** because it stops at the first factor while co-ecm
   completes its batch. For 12 easy targets, 12 CPU workers were 3–4× faster in wall-clock.
3. **Match `effort` to the expected curve count** and keep GPU batches full; otherwise most
   GPU work is wasted.
4. Rho/p−1/p+1 are cheap screening tools, not competitors to ECM for large factors.
5. The 28-core CPU is a serious resource: ~3,200 curves/s aggregate at `B1=11k`.

## 6. What this does NOT establish

- No factorisation probability is inferred.
- No claim that the finalists are factorable.
- Results are single-machine, single-run order-of-magnitude measurements.

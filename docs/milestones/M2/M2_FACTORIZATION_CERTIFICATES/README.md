# M2 F1 Factorisation Certificates

All primes are certified; none is probable-only.

| File | Meaning |
|---|---|
| `p_primecert.gp` | PARI/GP `primecert` for the 136-digit base prime `p` |
| `P55_lucas_certificate.json` | Lucas certificate for the 55-digit known factor `r` |
| `f1_F48_primecert.gp` | PARI/GP `primecert` for the new 48-digit factor |
| `f1_C79_primecert.gp` | PARI/GP `primecert` for the new 79-digit cofactor (prime) |
| `f1_complete_factorization.json` | exact `c = P55·P48·P79`, valuations, residues |
| `f1_phase0.json` | `p`, `c`, `r`, residual, `d = σ(p²)/c`, `gcd(d,r)`, `v_r` |

## Verification

```bash
gp -q <<'GP'
c1=read("M2_FACTORIZATION_CERTIFICATES/p_primecert.gp");
c2=read("M2_FACTORIZATION_CERTIFICATES/f1_F48_primecert.gp");
c3=read("M2_FACTORIZATION_CERTIFICATES/f1_C79_primecert.gp");
print(primecertisvalid(c1), primecertisvalid(c2), primecertisvalid(c3));
GP

python3 - <<'PY'
import json,sys; sys.path.insert(0,'certificates')
import cert_framework as cf
c=json.load(open('M2_FACTORIZATION_CERTIFICATES/P55_lucas_certificate.json'))['P55_lucas']
cf.verify(c); print('P55 Lucas certificate verified')
PY
```

The three PARI certificates were also verified in a **fresh** GP process. The complete
factorisation identity `c = P55·P48·P79` and `F48·C79 = 127-digit residual` were
independently recomputed with Python big integers.

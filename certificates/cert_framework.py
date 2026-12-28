#!/usr/bin/env python3
"""
Rigorous factorisation / primality certificate framework (M1).

A FactorCertificate records n = cofactor * prod(p_i^e_i).  Verification checks:
  1. e_i > 0,
  2. exact multiplication back to n,
  3. every p_i is proved prime by one of:
       - deterministic Miller-Rabin for n < 3317044064679887385961981
         using the first 13 prime bases (2,...,41),
       - a Lucas certificate: a^(p-1)=1 mod p and a^((p-1)/q)!=1 mod p for every
         prime q | p-1, with the full factorisation of p-1 recursively certified.
Probable-prime tests are NEVER accepted as proofs; unproved nodes are reported.
"""
import json, math, random, urllib.request, urllib.parse

# Deterministic Miller-Rabin sets and their published bounds:
#   first 12 prime bases (2..37):  n < 318665857834031151167461
#   first 13 prime bases (2..41):  n < 3317044064679887385961981
# We use the 13-base set, which covers the largest leaf in the M1 certificate
# chain (~1.56e24) with a rigorous bound.
MR_BASES_12 = [2,3,5,7,11,13,17,19,23,29,31,37]
MR_BOUND_12 = 318665857834031151167461
MR_BASES = MR_BASES_12 + [41]
MR_BOUND = 3317044064679887385961981

def _mr(n, bases):
    if n < 2: return False
    for p in bases:
        if n % p == 0: return n == p
    d, s = n-1, 0
    while d % 2 == 0: s += 1; d //= 2
    for a in bases:
        x = pow(a, d, n)
        if x in (1, n-1): continue
        for _ in range(s-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True

def mr_certified(n):
    """Deterministic primality for n < 3317044064679887385961981 (first 13 prime bases)."""
    return n < MR_BOUND and _mr(n, MR_BASES)

def factordb(n):
    u = 'https://factordb.com/api?query=' + urllib.parse.quote(str(n))
    r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent':'Mozilla/5.0 (research)'}), timeout=90))
    return r.get('status'), [(int(f), int(e)) for f, e in r.get('factors', [])]

def build_lucas(p, cache, depth=0):
    """Return a certificate dict for p, or raise if no rigorous chain is available."""
    if p in cache: return cache[p]
    if mr_certified(p):
        cert = {'n': str(p), 'method': 'deterministic-MR', 'bases': MR_BASES}
        cache[p] = cert; return cert
    status, facs = factordb(p-1)
    if status != 'FF':
        raise RuntimeError(f'p-1 not fully factored for {len(str(p))}-digit p (status {status})')
    # recursive certificates for all prime factors of p-1
    sub = []
    for q, e in facs:
        sub.append({'q': str(q), 'exp': e, 'cert': build_lucas(q, cache, depth+1)})
    prod = 1
    for q, e in facs: prod *= q**e
    if prod != p-1: raise RuntimeError('p-1 product mismatch')
    qs = [q for q, e in facs]
    witness = None
    for a in range(2, 20000):
        if pow(a, p-1, p) != 1: continue
        if all(pow(a, (p-1)//q, p) != 1 for q in qs):
            witness = a; break
    if witness is None: raise RuntimeError('no Lucas witness found')
    cert = {'n': str(p), 'method': 'Lucas', 'witness': witness,
            'factors_of_p_minus_1': sub}
    cache[p] = cert; return cert

def verify(cert, _seen=None):
    """Rigorously verify a certificate. Returns True or raises."""
    _seen = _seen or set()
    n = int(cert['n'])
    if n in _seen: return True
    _seen.add(n)
    if cert['method'] == 'deterministic-MR':
        assert mr_certified(n), f'{n} not MR-certified'
        return True
    if cert['method'] == 'Lucas':
        prod = 1; qs = []
        for s in cert['factors_of_p_minus_1']:
            q = int(s['q']); e = int(s['exp'])
            assert e > 0
            verify(s['cert'], _seen)
            prod *= q**e; qs.append(q)
        assert prod == n-1, 'p-1 product mismatch'
        a = int(cert['witness'])
        assert pow(a, n-1, n) == 1, 'Fermat witness failed'
        for q in qs:
            assert pow(a, (n-1)//q, n) != 1, 'Lucas condition failed'
        return True
    raise ValueError('unknown method')

def verify_factorisation(n, factors, cofactor=1, cache=None):
    """factors: list of [pstr,exp]; checks product and primality certificates."""
    cache = cache or {}
    prod = cofactor
    report = []
    for pstr, e in factors:
        p = int(pstr); assert e > 0
        cert = build_lucas(p, cache)
        verify(cert)
        prod *= p**e
        report.append({'prime': pstr, 'exp': e, 'digits': len(pstr), 'method': cert['method'], 'cert': cert})
    assert prod == n, 'product does not equal n'
    return {'n': str(n), 'factors': report, 'cofactor': str(cofactor),
            'verified_exact_product': True, 'all_factors_certified': True}

# ---------------------------------------------------------------------------
# Pocklington certificates (partial factorisation of p-1)
# ---------------------------------------------------------------------------

def pocklington_verify(p, F_factors, R, witness, cache):
    """Verify a Pocklington certificate.

    F_factors: [(q,e), ...] fully factored part F of p-1 (each q certified in cache).
    Requires F * R == p-1 and F*F > p.  Then p is prime.
    """
    F = 1
    for q, e in F_factors:
        assert e > 0
        assert q in cache and verify(cache[q]), f'{q} not certified'
        F *= q ** e
    assert F * R == p - 1, 'F*R != p-1'
    assert F * F > p, 'F not large enough (> sqrt(p))'
    a = int(witness)
    assert pow(a, p - 1, p) == 1, 'Fermat check failed'
    for q, e in F_factors:
        assert math.gcd(pow(a, (p - 1) // q, p) - 1, p) == 1, f'Pocklington gcd failed for q={q}'
    return True

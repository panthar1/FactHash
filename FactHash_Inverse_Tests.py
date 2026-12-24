# FactHash_Inverse_Tests.py — Copyright 2011-2026 Bobby Kramer
# Licensed under the Apache License, Version 2.0 — see LICENSE and NOTICE
"""
Preimage (inverse) tests for FactHash: how hard is it to recover the message
from its digest?

The published digest is H = Fin(kappa XOR T): kappa is the factoradic
keystream, T is the message hex tiled from the left to kappa's hex width (the
2011 combiner), and Fin is the final mix _finalize.
X = kappa XOR T is the value before that mix.

Single block, message of L bytes, block size B bytes, message value n0:

    N      = L * 256^B + n0 * 256^(B-L)        injective block integer
    N      = sum c_k * k!,  k = m..1           factoradic digits
    u_k    = (m+1) * c_k + k + 1
    s, p   = n0, 1;  then (s, p) <- (s*u_k + p, s)  for k = m..1
    kappa  = s - (2m*n0 + 1)
    X      = kappa XOR tile(message hex)
    H      = _finalize(X, 8L, B)               published digest

Sections (run all by default, or name some on the command line):

  model      closed-form digest (kappa, XOR, final mix) matches FactHash.py
  monotonic  is kappa increasing in n0?  (if so, binary search would invert it)
  example    reverse "Hi" (B=2) from kappa by brute force and by digit search
  bruteavg   brute force vs digit search on kappa, averaged over random messages
  modular    bottom-up modular attack (CRT on low digits) run on kappa
  xor        the same CRT attack, run on the published digest H
  leak       bits the digit search leaks about kappa at large B (Knuth estimates)

The example, bruteavg, modular and leak sections attack the keystream kappa,
which the published digest does not reveal.  They measure how much structure
kappa alone leaks.

"Bits leaked" = log2(brute-force work / attack work).  1 bit = 2x less work.

Usage:
  py -3 FactHash_Inverse_Tests.py                 # all sections
  py -3 FactHash_Inverse_Tests.py example leak    # chosen sections
  py -3 FactHash_Inverse_Tests.py leak --big      # also 32-, 64- and 128-byte blocks
"""
from __future__ import annotations

import math
import random
import sys
import time

from FactHash import FactHash, _finalize

FACT = [1]
for _i in range(1, 1200):
    FACT.append(FACT[-1] * _i)


# ---------------------------------------------------------------------------
# Model
# ---------------------------------------------------------------------------
def top_fact(N: int) -> int:
    """Largest m with m! <= N (N >= 1)."""
    m = 1
    while FACT[m + 1] <= N:
        m += 1
    return m


def model_kappa(n0: int, L: int, B: int) -> int:
    N = L * 256 ** B + n0 * 256 ** (B - L)
    m = top_fact(N)
    s, prev, rem = n0, 1, N
    for k in range(m, 0, -1):
        c, rem = divmod(rem, FACT[k])
        u = (m + 1) * c + k + 1
        s, prev = s * u + prev, s
    return s - (2 * n0 * m + 1)


def format_kappa(x: int) -> str:
    return format(x, "x") if x >= 0 else "-" + format(-x, "x")


def parse_digest(hx: str) -> int:
    return -int(hx[1:], 16) if hx.startswith("-") else int(hx, 16)


def tile_xor(kappa: int, msg_hex: str) -> int:
    """XOR kappa with the message hex tiled to kappa's hex width (sign included)."""
    if not msg_hex:
        return kappa
    width = len(format_kappa(kappa))
    blk = msg_hex
    while len(blk) <= width:
        blk += blk
    return int(blk[:width], 16) ^ kappa


def digest_model(n0: int, L: int, B: int) -> int:
    """X = kappa XOR tile, the value the final mix is applied to."""
    return tile_xor(model_kappa(n0, L, B), n0.to_bytes(L, "big").hex())


def published_model(n0: int, L: int, B: int) -> int:
    """Published single-block digest: the final mix of X."""
    return _finalize(digest_model(n0, L, B), 8 * L, B)


def oracle_digest(fh: FactHash, n0: int, L: int) -> int:
    return parse_digest(fh.facthash_digest_string(n0.to_bytes(L, "big").decode("latin-1")))


def hash_ops(B: int, L: int) -> int:
    """Big-integer operations in one model_kappa evaluation."""
    return 4 * top_fact(L * 256 ** B) + 5


# ---------------------------------------------------------------------------
# Digit-search attack tree (top-down factoradic digits with kappa bounds)
# ---------------------------------------------------------------------------
class DigitTree:
    """Pruned search tree for one target digest and one digit count m.

    Children of a node choose the next digit c_j.  A child survives if its block
    integer can still land in M_L and the target can still lie in the interval
    of kappa over all completions.  At j = 1 children are complete messages."""

    def __init__(self, B: int, L: int, target: int, m: int):
        self.m, self.target = m, target
        self.step = 256 ** (B - L)
        self.base = L * 256 ** B
        self.Nlo = self.base
        self.Nhi = self.base + (256 ** L - 1) * self.step
        # The t lowest free digits send the state (s, p) to s*F_t + p*G_t, where
        # F_t = u_t F_{t-1} + G_{t-1}, G_t = F_{t-1} (continuants, increasing in
        # every u).  Bounds use all-minimum and all-maximum digits.
        self.Fmin, self.Gmin = [1] * (m + 1), [0] * (m + 1)
        self.Fmax, self.Gmax = [1] * (m + 1), [0] * (m + 1)
        for t in range(1, m + 1):
            umin, umax = t + 1, (m + 1) * t + t + 1
            self.Fmin[t] = umin * self.Fmin[t - 1] + self.Gmin[t - 1]
            self.Fmax[t] = umax * self.Fmax[t - 1] + self.Gmax[t - 1]
            self.Gmin[t], self.Gmax[t] = self.Fmin[t - 1], self.Fmax[t - 1]

    def n0_range(self, Nlo, Nhi):
        lo, hi = max(Nlo, self.Nlo), min(Nhi, self.Nhi)
        if lo > hi:
            return None
        a = -(-(lo - self.base) // self.step)
        b = (hi - self.base) // self.step
        return (a, b) if a <= b else None

    def possible(self, lo, hi, st, t):
        """st = (sa, sb, pa, pb): the state after the top digits is
        s = sa*n0 + sb, p = pa*n0 + pb.  kappa = s*F_t + p*G_t - 2m*n0 - 1."""
        m = self.m
        sa, sb, pa, pb = st

        def kap(n, F, G):
            return (sa * n + sb) * F + (pa * n + pb) * G - 2 * m * n - 1

        kmin = min(kap(n, self.Fmin[t], self.Gmin[t]) for n in (lo, hi))
        kmax = max(kap(n, self.Fmax[t], self.Gmax[t]) for n in (lo, hi))
        return kmin <= self.target <= kmax

    def children(self, j, Npre, st):
        out = []
        sa, sb, pa, pb = st
        crange = range(1, self.m + 1) if j == self.m else range(0, j + 1)
        for c in crange:
            u = (self.m + 1) * c + j + 1
            Npre2 = Npre + c * FACT[j]
            rng = self.n0_range(Npre2, Npre2 + FACT[j] - 1)
            if rng is None:
                continue
            st2 = (sa * u + pa, sb * u + pb, sa, sb)
            if j == 1 or self.possible(rng[0], rng[1], st2, j - 1):
                out.append((rng[0], Npre2, st2))
        return out

    def search(self, stats):
        """Depth-first search, stop at the first match.  Returns n0 or None."""
        m = self.m

        def dfs(j, Npre, st):
            stats["nodes"] += 1
            for lo, Npre2, st2 in self.children(j, Npre, st):
                if j == 1:
                    stats["candidates"] += 1
                    if st2[0] * lo + st2[1] - 2 * m * lo - 1 == self.target:
                        return lo
                else:
                    r = dfs(j - 1, Npre2, st2)
                    if r is not None:
                        return r
            return None

        return dfs(m, 0, (1, 0, 0, 1))

    def probe(self, rng) -> int:
        """Knuth random probe: unbiased estimate of complete candidates tested
        by a full (no early stop) search."""
        weight = 1
        j, Npre, st = self.m, 0, (1, 0, 0, 1)
        while j >= 1:
            S = self.children(j, Npre, st)
            if not S:
                return 0
            weight *= len(S)
            _, Npre, st = rng.choice(S)
            j -= 1
        return weight


def digit_counts(B: int, L: int):
    base = L * 256 ** B
    return range(top_fact(base), top_fact(base + (256 ** L - 1) * 256 ** (B - L)) + 1)


def digit_search(target: int, B: int, L: int):
    stats = {"nodes": 0, "candidates": 0}
    for m in digit_counts(B, L):
        found = DigitTree(B, L, target, m).search(stats)
        if found is not None:
            return found, stats
    return None, stats


def brute_force(target: int, B: int, L: int):
    for n0 in range(256 ** L):
        if model_kappa(n0, L, B) == target:
            return n0, n0 + 1
    return None, 256 ** L


# ---------------------------------------------------------------------------
# Bottom-up modular attack
# ---------------------------------------------------------------------------
def inv_mod(a: int, n: int) -> int:
    r0, r1, s0, s1 = n, a % n, 0, 1
    while r1:
        q = r0 // r1
        r0, r1, s0, s1 = r1, r0 - q * r1, s1, s0 - q * s1
    return s0 % n


def crt(a1, n1, a2, n2):
    g = math.gcd(n1, n2)
    if (a2 - a1) % g:
        return None
    lcm = n1 // g * n2
    m2 = n2 // g
    if m2 == 1:
        return a1 % lcm, lcm
    k = ((a2 - a1) // g * inv_mod((n1 // g) % m2, m2)) % m2
    return (a1 + n1 * k) % lcm, lcm


def modular_attack(target: int, B: int):
    """Fix low digits c_1..c_j (full-length block, L = B).  With D = u_1..u_j:
        kappa = -2m*n0 + S - 1  (mod D),  S = 1 + u_1 + u_1 u_2 + ...
        n0    = R - base        (mod (j+1)!),  R = sum_{k<=j} c_k k!
    Combine by CRT, cut inconsistent branches, and once n0 is pinned below
    256^B test it with one hash.  Returns (n0, work)."""
    L = B
    M = 256 ** L
    base = L * 256 ** B
    m = top_fact(base + M // 2)
    st = {"work": 0, "found": None}

    class Found(Exception):
        pass

    def dfs(j, R, D, S):
        st["work"] += 1
        a = 2 * m
        g = math.gcd(a, D)
        rhs = (S - 1 - target) % D
        Fj = FACT[j + 1]
        res, mod = (R - base) % Fj, Fj
        if D > 1:
            if rhs % g:
                return
            Dr = D // g
            r1 = ((rhs // g) * inv_mod((a // g) % Dr, Dr)) % Dr if Dr > 1 else 0
            comb = crt(r1, Dr, res, mod)
            if comb is None:
                return
            res, mod = comb
        if mod >= M or (M + mod - 1) // mod <= 2:
            x = res % mod
            while x < M:
                st["work"] += 1
                if model_kappa(x, L, B) == target:
                    st["found"] = x
                    raise Found
                x += mod
            return
        j2 = j + 1
        for c in range(1 if j2 == m else 0, (m if j2 == m else j2) + 1):
            u = (m + 1) * c + j2 + 1
            dfs(j2, R + c * FACT[j2], D * u, S + D)

    try:
        dfs(0, 0, 1, 0)
    except Found:
        pass
    return st["found"], st["work"]


# ---------------------------------------------------------------------------
# Sections
# ---------------------------------------------------------------------------
def section_model():
    print("\n== model: closed-form digest (kappa, XOR, final mix) vs FactHash.py ==")
    for B in (2, 3, 4):
        fh = FactHash(B)
        rng = random.Random(B)
        for L in range(1, B + 1):
            for _ in range(30):
                n0 = rng.randrange(256 ** L)
                assert published_model(n0, L, B) == oracle_digest(fh, n0, L), (B, L, n0)
        print(f"  B={B}: lengths 1..{B}, 30 random messages each -- match")


def section_monotonic():
    print("\n== monotonic: could binary search invert kappa? ==")
    for B in (2, 3, 4):
        L = B
        prev = model_kappa(0, L, B)
        brk = None
        for n0 in range(1, 5000):
            cur = model_kappa(n0, L, B)
            if cur <= prev:
                brk = n0
                break
            prev = cur
        verdict = ("monotonic over the first 5000 values" if brk is None
                   else f"not monotonic (breaks at n0={brk}) -> binary search fails")
        print(f"  B={B}, L={L}: {verdict}")


def section_example(message=b"Hi", B=2):
    print(f"\n== example: reverse {message!r} from its keystream kappa, B={B} ==")
    L = len(message)
    n0 = int.from_bytes(message, "big")
    target = model_kappa(n0, L, B)
    print(f"  kappa = {target:,} ({target.bit_length()} bits),"
          f" {256 ** L:,} messages of {L} bytes")
    found, hashes = brute_force(target, B, L)
    print(f"  brute force : {hashes:,} hashes"
          f" (~{hashes * hash_ops(B, L):,} big-int ops) -> {found.to_bytes(L, 'big')!r}")
    found, st = digit_search(target, B, L)
    print(f"  digit search: {st['nodes']:,} partial guesses,"
          f" {st['candidates']:,} complete candidates -> {found.to_bytes(L, 'big')!r}")


def section_bruteavg(trials_by_B=((2, 40),)):
    print("\n== bruteavg: digit search vs brute force, random messages ==")
    for B, trials in trials_by_B:
        L = B
        M = 256 ** L
        rng = random.Random(100 + B)
        work = 0
        t0 = time.time()
        for _ in range(trials):
            n0 = rng.randrange(M)
            found, st = digit_search(model_kappa(n0, L, B), B, L)
            assert found == n0
            work += st["nodes"] + st["candidates"]
        avg = work / trials
        print(f"  B={B}: {trials} messages, digit search avg {avg:,.0f} steps"
              f" vs brute force avg {M // 2:,} hashes"
              f" -> {math.log2(M / 2 / avg):.2f} bits leaked  ({time.time() - t0:.0f}s)")


def section_modular(B=2, trials=100):
    print("\n== modular: bottom-up CRT attack on the low digits ==")
    M = 256 ** B
    rng = random.Random(7 + B)
    recovered = wrong = 0
    work = 0
    t0 = time.time()
    for _ in range(trials):
        n0 = rng.randrange(M)
        found, w = modular_attack(model_kappa(n0, B, B), B)
        work += w
        if found == n0:
            recovered += 1
        elif found is not None:
            wrong += 1
    print(f"  B={B}: {trials} messages, recovered {recovered}/{trials}"
          f" (wrong preimages {wrong}), avg {work / trials:,.0f} steps"
          f"  ({time.time() - t0:.0f}s)")
    print("  the congruence kappa = -2m*n0 + S - 1 (mod u_1...u_j) needs a product"
          " mix; s*u + previous s does not satisfy it")


def section_xor(B=2, trials=100):
    print("\n== xor: the CRT attack run on the published digest H ==")
    M = 256 ** B
    rng = random.Random(7 + B)
    recovered = wrong = 0
    work = 0
    t0 = time.time()
    for _ in range(trials):
        n0 = rng.randrange(M)
        found, w = modular_attack(published_model(n0, B, B), B)
        work += w
        if found == n0:
            recovered += 1
        elif found is not None:
            wrong += 1
    print(f"  B={B}: {trials} messages, recovered {recovered}/{trials}"
          f" (wrong preimages {wrong}), avg {work / trials:,.0f} steps"
          f"  ({time.time() - t0:.0f}s)")
    print("  the attack already fails on kappa (see modular); H = Fin(kappa XOR T)"
          " is a further mix on top")


def section_leak(big=False):
    print("\n== leak: digit-search bits leaked at larger blocks (Knuth estimates) ==")
    print("  full-search candidates estimated by random probes; no full search run")
    print(f"  {'B':>5} {'digits':>7} {'probes':>7} {'nominal':>8} {'leaked':>7} {'left':>8} {'secs':>5}")
    plan = [(2, 40, 10), (3, 40, 10), (4, 30, 10), (8, 30, 10), (16, 20, 10)]
    if big:
        plan += [(32, 20, 10), (64, 10, 8), (128, 6, 5)]
    for B, targets, probes in plan:
        L = B
        M = 256 ** L
        rng = random.Random(1000 + B)
        t0 = time.time()
        total = n = 0
        ms = list(digit_counts(B, L))
        for _ in range(targets):
            target = model_kappa(rng.randrange(M), L, B)
            trees = [DigitTree(B, L, target, m) for m in ms]
            for _ in range(probes):
                total += sum(t.probe(rng) for t in trees)
                n += 1
        left = math.log2(total) - math.log2(n)
        nominal = 8 * L
        print(f"  {B:>5} {ms[-1]:>7} {n:>7} {nominal:>8} {nominal - left:>7.2f}"
              f" {left:>8.1f} {time.time() - t0:>5.0f}")


SECTIONS = {
    "model": section_model,
    "monotonic": section_monotonic,
    "example": section_example,
    "bruteavg": section_bruteavg,
    "modular": section_modular,
    "xor": section_xor,
    "leak": section_leak,
}


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    big = "--big" in sys.argv
    unknown = [a for a in args if a not in SECTIONS]
    if unknown:
        sys.exit(f"unknown section(s): {unknown}; choose from {list(SECTIONS)}")
    for name in args or list(SECTIONS):
        if name == "leak":
            section_leak(big=big)
        else:
            SECTIONS[name]()

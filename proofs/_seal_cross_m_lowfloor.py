#!/usr/bin/env python3
"""
Lemma 28 low-floor hard pairs:
- Lattice forbids high floors (odd(i!) | N/γ ⇒ odd(i!) ≤ (L+1)256^L)
- High-floor odd-budget is vacuous whenever i0 > imax
- ND-X enum all L=3 two-chamber pairs (2^24 seeds) with chamber-split sets
- Subfactorial / factorial floor constraints for L>=4 packaging
"""
from __future__ import annotations

from math import factorial as fac


def odd(n: int) -> int:
    while n % 2 == 0:
        n //= 2
    return n


def subfact(n: int) -> int:
    if n <= 1:
        return 1 - n
    a, b = 1, 0
    for k in range(1, n):
        a, b = b, k * (a + b)
    return b


def c_gap(g: int) -> int:
    return g * subfact(g - 1) * fac(g + 1)


def mixQ(us: list[int]) -> int:
    x = 0
    for u in us:
        x = x * u + 1
    return x


# Precomputed factorials for speed (m up to ~80 covers B<=40 two-chamber).
_FACTS = [1]
for _i in range(1, 96):
    _FACTS.append(_FACTS[-1] * _i)


def factoradic(N: int) -> list[int]:
    if N <= 0:
        return []
    k = 1
    while _FACTS[k] <= N:
        k += 1
        if k >= len(_FACTS) - 1:
            break
    m = k - 1
    rest = N
    digits: list[int] = []
    for j in range(m, 0, -1):
        f = _FACTS[j]
        q = rest // f
        rest -= q * f
        digits.append(q)
    return digits


def Us(cs: list[int]) -> list[int]:
    m = len(cs)
    a = m + 1
    return [a * cs[m - k] + k + 1 for k in range(m, 0, -1)]


def kappa_N(N: int, L: int, B: int) -> tuple[int, int]:
    g = 256 ** (B - L)
    n = (N - L * (256**B)) // g
    cs = factoradic(N)
    m = len(cs)
    us = Us(cs)
    P = 1
    for u in us:
        P *= u
    return n * (P - 2 * m) + mixQ(us) - 1, m


def chambers(lo: int, hi: int) -> list[int]:
    ms = []
    m = 1
    while True:
        a, b = fac(m), fac(m + 1)
        if a >= hi:
            break
        if b > lo:
            ms.append(m)
        m += 1
        if m > 8000:
            break
    return ms


def lattice_imax(L: int, m: int) -> int:
    lim = (L + 1) * (256**L)
    imax = 1
    for i in range(1, m + 1):
        if odd(fac(i)) <= lim:
            imax = i
        else:
            break
    return imax


def seed_i0(L: int, m: int) -> int | None:
    lim = (m + 2) * (256**L)
    for i in range(1, m + 1):
        if odd(fac(i)) > lim:
            return i
    return None


def enum_L3(B: int, L: int = 3) -> int:
    """Chamber-split κ set intersection. Returns cross-m hit count."""
    assert L == 3
    g = 256 ** (B - L)
    lo = L * (256**B)
    hi = (L + 1) * (256**B)
    ms = chambers(lo, hi)
    assert len(ms) == 2
    m = ms[0]
    bound = fac(m + 1)
    # seeds in chamber m: N in [lo, bound)
    n_m_hi = (min(bound, hi) - 1 - lo) // g
    # seeds in chamber m+1: N in [bound, hi)
    n_p_lo = (bound - lo + g - 1) // g
    n_p_hi = (hi - 1 - lo) // g

    # Store smaller side in a set
    size_m = max(0, n_m_hi + 1)
    size_p = max(0, n_p_hi - n_p_lo + 1)
    cross = 0
    if size_m <= size_p:
        seen = set()
        for n in range(0, n_m_hi + 1):
            N = lo + n * g
            if N >= bound:
                break
            k, mm = kappa_N(N, L, B)
            assert mm == m
            seen.add(k)
        for n in range(n_p_lo, n_p_hi + 1):
            N = lo + n * g
            if N >= hi:
                break
            k, mm = kappa_N(N, L, B)
            if mm != m + 1:
                continue
            if k in seen:
                cross += 1
                if cross <= 3:
                    print(f"  HIT B={B} n_p={n} kappa={k}")
    else:
        seen = set()
        for n in range(n_p_lo, n_p_hi + 1):
            N = lo + n * g
            if N >= hi:
                break
            k, mm = kappa_N(N, L, B)
            if mm == m + 1:
                seen.add(k)
        for n in range(0, n_m_hi + 1):
            N = lo + n * g
            if N >= bound:
                break
            k, mm = kappa_N(N, L, B)
            if mm == m and k in seen:
                cross += 1
                if cross <= 3:
                    print(f"  HIT B={B} n_m={n} kappa={k}")
    return cross


def main() -> None:
    print("=== Lattice vs seed-budget (vacuity of high-floor) ===")
    hard = []
    for B in range(1, 40):
        for L in range(1, B + 1):
            lo = L * (256**B)
            hi = (L + 1) * (256**B)
            ms = chambers(lo, hi)
            if len(ms) != 2:
                continue
            m = ms[0]
            if 256**L <= 2**16:
                continue
            im = lattice_imax(L, m)
            i0 = seed_i0(L, m)
            vac = i0 is None or i0 > im
            print(
                f"B={B} L={L} m={m} imax={im} i0={i0} vacuous={vac} "
                f"c_{min(im,7)}={c_gap(min(im,7))}"
            )
            hard.append((B, L, m, vac))
    assert all(v for *_, v in hard), "expected all hard pairs highfloor-vacuous"

    print("\n=== Subfactorial floor package samples ===")
    for g in range(3, 9):
        print(
            f"  !{g}={subfact(g)} c_g={c_gap(g)} odd(g!)={odd(fac(g))} "
            f"(g+1)!={fac(g+1)}"
        )

    print("\n=== ND-X L=3 hard enums ===")
    l3 = [(B, L, m) for B, L, m, _ in hard if L == 3]
    print("L=3 pairs:", l3)
    for B, L, m in l3:
        print(f"enum B={B} L={L} m={m} ...")
        cross = enum_L3(B, L)
        print(f"  cross-m hits={cross}")
        assert cross == 0

    print("\n=== Lattice lemma: odd(i!)| (L*256^L + n) for floor i ===")
    # Quick check on B=12 L=3 sample seeds
    B, L = 12, 3
    gstep = 256 ** (B - L)
    lo = L * (256**B)
    for n in [0, 1, 100, 10000]:
        N = lo + n * gstep
        cs = factoradic(N)
        # floor among lower
        cs_asc = list(reversed(cs))
        fl = len(cs_asc)
        for k, c in enumerate(cs_asc[:-1], start=1):
            if c != 0:
                fl = k
                break
        u = L * (256**L) + n
        assert N // gstep == u
        if fl <= len(cs_asc) - 1:
            assert u % odd(fac(fl)) == 0 or fl == len(cs_asc), (fl, u, odd(fac(fl)))
        print(f"  n={n} floor={fl} odd(floor!)|u={u % odd(fac(min(fl,12))) == 0}")


if __name__ == "__main__":
    main()

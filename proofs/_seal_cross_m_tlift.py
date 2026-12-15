#!/usr/bin/env python3
"""Lemma 28(iv) T-lift: floor congruence + enum all easy two-chamber pairs."""
from __future__ import annotations

from collections import defaultdict
from math import factorial as fac


def odd(n: int) -> int:
    while n % 2 == 0:
        n //= 2
    return n


def mixQ(us: list[int]) -> int:
    x = 0
    for u in us:
        x = x * u + 1
    return x


def S(m: int) -> int:
    return sum(fac(j) for j in range(1, m + 1))


def factoradic(N: int) -> list[int]:
    if N <= 0:
        return []
    k = 1
    while fac(k) <= N:
        k += 1
    m = k - 1
    rest = N
    digits: list[int] = []
    for j in range(m, 0, -1):
        q = rest // fac(j)
        rest %= fac(j)
        digits.append(q)
    return digits


def Us(cs: list[int]) -> list[int]:
    m = len(cs)
    a = m + 1
    return [a * cs[m - k] + k + 1 for k in range(m, 0, -1)]


def floor_of(cs_asc: list[int]) -> int:
    """Lowest nonzero index among c1..c_{m-1}; m if all lower zero."""
    m = len(cs_asc)
    for k in range(m - 1):
        if cs_asc[k] != 0:
            return k + 1
    return m


def phi_of(N: int, L: int, B: int):
    g = 256 ** (B - L)
    n = (N - L * (256**B)) // g
    cs = factoradic(N)  # c_m .. c_1
    m = len(cs)
    cs_asc = list(reversed(cs))  # c1..cm
    us = Us(cs)
    P = 1
    for u in us:
        P *= u
    R = (mixQ(us) - S(m)) // (m + 1)
    P1 = P // (m + 1)
    Phi = n * (P1 - 2) + R
    return Phi, n, m, cs_asc, floor_of(cs_asc)


def verify_floor_congruence(m: int = 10, maxc: int = 2) -> None:
    """Φ + 2n ≡ 0 (mod odd(i!)) whenever floor = i."""
    import itertools

    a = m + 1
    ranges = [range(0, min(k, maxc) + 1) for k in range(1, m)]
    bad = 0
    tot = 0
    for cm in range(1, min(m, maxc) + 1):
        for lower in itertools.product(*ranges):
            cs_asc = list(lower) + [cm]
            i = floor_of(cs_asc)
            Oi = odd(fac(i))
            us = [a * cs_asc[k - 1] + k + 1 for k in range(m, 0, -1)]
            P = 1
            for u in us:
                P *= u
            R = (mixQ(us) - S(m)) // a
            P1 = P // a
            for n in range(0, 6):
                Phi = n * (P1 - 2) + R
                tot += 1
                if Oi > 1 and (Phi + 2 * n) % Oi != 0:
                    bad += 1
    print(f"floor congruence m={m}: tot={tot} bad={bad}")
    assert bad == 0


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


def enum_pair(B: int, L: int, m: int) -> int:
    """Return cross-m collision count for one (B,L,m)."""
    g = 256 ** (B - L)
    lo = L * (256**B)
    hi = (L + 1) * (256**B)
    bucket: dict[int, list[int]] = defaultdict(list)
    for n in range(256**L):
        N = lo + n * g
        if N >= hi:
            break
        cs = factoradic(N)
        mm = len(cs)
        us = Us(cs)
        P = 1
        for u in us:
            P *= u
        Q = mixQ(us)
        k = n * (P - 2 * mm) + Q - 1
        bucket[k].append(mm)
    cross = 0
    for ms in bucket.values():
        if len(ms) > 1 and len(set(ms)) > 1:
            cross += 1
    return cross


def main() -> None:
    print("=== T-lift floor congruence ===")
    for m in (6, 8, 10):
        verify_floor_congruence(m)

    print("\n=== Enum all easy two-chamber (seeds <= 2^20) ===")
    easy_cross = []
    for B in range(1, 35):
        for L in range(1, B + 1):
            lo = L * (256**B)
            hi = (L + 1) * (256**B)
            ms = chambers(lo, hi)
            if len(ms) != 2:
                continue
            m = ms[0]
            seeds = 256**L
            if seeds > 2**20:  # skip > 1M for this quick pass; 2^16 done fully
                o = odd(fac(m))
                lim = (m + 2) * seeds
                print(
                    f"SKIP B={B} L={L} m={m} seeds={seeds} "
                    f"odd_beats={o > lim}"
                )
                continue
            cross = enum_pair(B, L, m)
            print(f"ENUM B={B} L={L} m={m} seeds={seeds} cross-m={cross}")
            easy_cross.append((B, L, m, cross))
            assert cross == 0, (B, L, m, cross)
    print("all easy enums empty:", all(c == 0 for *_, c in easy_cross))

    print("\n=== Floor budget threshold i_* for hard pairs ===")
    for B, L, m in [(9, 5, 22), (12, 3, 27), (15, 6, 32)]:
        lim = (m + 2) * (256**L)
        for i in range(1, m + 1):
            if odd(fac(i)) > lim:
                print(f"B={B} L={L} m={m} need i_* >= {i} (odd({i}!)={odd(fac(i))} lim={lim})")
                break
        else:
            print(f"B={B} L={L} m={m} even odd(m!)={odd(fac(m))} vs lim={lim}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Enumerate small two-chamber (B,L) for cross-m kappa collisions."""
from __future__ import annotations

from collections import defaultdict
from math import factorial as fac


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


def kappa_from_N(N: int, L: int, B: int):
    g = 256 ** (B - L)
    base = L * (256**B)
    if N < base or (N - base) % g != 0:
        return None
    n = (N - base) // g
    if n < 0 or n >= 256**L:
        return None
    cs = factoradic(N)
    m = len(cs)
    us = Us(cs)
    P = 1
    for u in us:
        P *= u
    Q = mixQ(us)
    return n * (P - 2 * m) + Q - 1, m, n


def scan(B: int, L: int) -> None:
    g = 256 ** (B - L)
    lo = L * (256**B)
    hi = (L + 1) * (256**B)
    bucket: dict[int, list] = defaultdict(list)
    for n in range(256**L):
        N = lo + n * g
        if N >= hi:
            break
        out = kappa_from_N(N, L, B)
        assert out is not None
        k, m, n0 = out
        bucket[k].append((m, n0, N))
    cross = 0
    multi = 0
    for k, vs in bucket.items():
        if len(vs) > 1:
            multi += 1
            ms = {v[0] for v in vs}
            if len(ms) > 1:
                cross += 1
                if cross <= 5:
                    print("CROSS", k, vs[:4])
    print(
        f"B={B} L={L} msgs={sum(len(v) for v in bucket.values())} "
        f"multi={multi} cross-m={cross}"
    )


if __name__ == "__main__":
    scan(3, 2)
    # B=4 L=1 has only 256 messages — also tiny
    scan(4, 1)
    scan(5, 1)

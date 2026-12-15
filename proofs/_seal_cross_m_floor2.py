#!/usr/bin/env python3
"""
Lemma 28: B>L ⇒ every C8 lattice fibre has floor ≥ 2.

N = L·256^B + n·256^{B-L} is even (both summands even for B>L≥0, B≥1),
so 2!|N, hence floor(c) ≥ 2.  Combined with L-divisibility:
  - 3∤L ⇒ residual i★ ∈ {2} only (i★=1 vacuous)
  - 3|L  ⇒ residual i★ ∈ {2,3,4}
And for 3∤L with i★=2, both floors are exactly 2.
"""
from __future__ import annotations

from math import factorial as fac


def odd(n: int) -> int:
    while n % 2 == 0:
        n //= 2
    return n


def chamber_of(N: int) -> int:
    m = 1
    while fac(m + 1) <= N:
        m += 1
    return m


def factoradic_floor(N: int) -> int:
    k = 1
    while fac(k) <= N:
        k += 1
    m = k - 1
    rest = N
    cs = []
    for j in range(m, 0, -1):
        cs.append(rest // fac(j))
        rest %= fac(j)
    # cs = [c_m,...,c_1]
    for j in range(1, m):
        if cs[m - j] != 0:
            return j
    return m


HARD = [
    (9, 5, 22),
    (12, 3, 27),
    (15, 6, 32),
    (17, 4, 35),
    (19, 3, 38),
    (23, 4, 44),
    (25, 7, 47),
    (21, 3, 41),
    (27, 14, 50),
    (30, 7, 54),
    (33, 4, 58),
    (36, 3, 62),
    (38, 16, 65),
    (39, 4, 66),
]


def main() -> None:
    print("=== B>L: N even on all lattice fibres (spot-check) ===")
    fail = 0
    tot = 0
    for B in range(2, 31):
        for L in range(1, B):
            g = 256 ** (B - L)
            lo = L * (256**B)
            assert lo % 2 == 0 and g % 2 == 0
            for n in (0, 1, 2, 7, 99, 10**6):
                N = lo + n * g
                tot += 1
                if N % 2 != 0:
                    fail += 1
                fl = factoradic_floor(N)
                if fl < 2:
                    fail += 1
                    print(f"  FAIL floor={fl} at B={B} L={L} n={n}")
    print(f"  checked {tot} fibres; fails={fail}")

    print("\n=== Hard pairs: residual after L-div + floor≥2 ===")
    for B, L, m in HARD:
        allow = [g for g in range(1, 8) if L % odd(fac(g)) == 0]
        if B > L:
            allow_eff = [g for g in allow if g >= 2]
        else:
            allow_eff = allow
        both2 = allow_eff == [2]
        print(
            f"  ({B},{L},{m}): B>L={B>L} L-div={allow} "
            f"effective={allow_eff} both_floors_exact_2={both2}"
        )

    print("\n=== Corollary counts B<=40 two-chamber hard same-L ===")
    only2 = 0
    with34 = 0
    eqBL = 0
    for B in range(1, 41):
        for L in range(1, B + 1):
            if L < 3:
                continue  # easy
            lo = L * (256**B)
            hi = (L + 1) * (256**B)
            ml, mh = chamber_of(lo), chamber_of(hi - 1)
            if mh != ml + 1:
                continue
            allow = [g for g in range(1, 8) if L % odd(fac(g)) == 0]
            if B > L:
                allow_eff = [g for g in allow if g >= 2]
                if allow_eff == [2]:
                    only2 += 1
                else:
                    with34 += 1
            else:
                eqBL += 1
    print(f"  hard B>L only i*=2: {only2}")
    print(f"  hard B>L i* in {{2,3,4}}: {with34}")
    print(f"  hard B=L: {eqBL}")

    print("\nOK: B>L forces floor≥2; i*=1 vacuous; 3∤L ⇒ only i*=2")


if __name__ == "__main__":
    main()

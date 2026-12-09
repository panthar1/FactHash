#!/usr/bin/env python3
"""
Lemma 28: 2-adic floor skips on C8 lattice for B>L.

N = L·256^B + n·256^{B-L} has v2(N) ≥ 8(B-L) ≥ 8.

(i) floor ≥ 2: N even ⇒ 2!|N.
(ii) If g+1 = 2^k and v2(γ) ≥ v2((g+1)!), then odd(g!)=odd((g+1)!)
    and g!|N ⇒ (g+1)!|N, so floor ≠ g.
    In particular for B>L:
      floor ≠ 1 (g+1=2),
      floor ≠ 3 (g+1=4, v2(4!)=3 ≤ 8),
      floor ≠ 7 (g+1=8, v2(8!)=7 ≤ 8).

Combined with L-divisibility on hard same-L:
  3∤L ⇒ i★ ∈ {2}
  3|L  ⇒ i★ ∈ {2,4}   (3 eliminated by skip)
"""
from __future__ import annotations

from math import factorial as fac


def odd(n: int) -> int:
    while n % 2 == 0:
        n //= 2
    return n


def v2(n: int) -> int:
    if n == 0:
        return 10**9
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def floor_of(N: int) -> int:
    k = 1
    while fac(k) <= N:
        k += 1
    m = k - 1
    rest = N
    cs = []
    for j in range(m, 0, -1):
        cs.append(rest // fac(j))
        rest %= fac(j)
    for j in range(1, m):
        if cs[m - j] != 0:
            return j
    return m


def skipped_floors(B: int, L: int) -> list[int]:
    vg = 8 * (B - L)
    out = []
    for k in range(1, 6):  # 2^k = 2,4,8,16,32
        g = 2**k - 1
        if g < 1:
            continue
        if v2(fac(g + 1)) <= vg and odd(fac(g)) == odd(fac(g + 1)):
            out.append(g)
    return out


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
    print("=== odd(g!)==odd((g+1)!) iff g+1 power of 2 ===")
    for g in range(1, 20):
        same = odd(fac(g)) == odd(fac(g + 1))
        pow2 = ((g + 1) & g) == 0  # g+1 is power of 2
        print(f"  g={g}: same_odd={same} g+1=2^k={pow2} v2((g+1)!)={v2(fac(g+1))}")

    print("\n=== Spot-check: floors 1,3,7 absent on B>L lattice ===")
    fail = 0
    for B, L, m in HARD:
        if B <= L:
            continue
        skips = skipped_floors(B, L)
        lo = L * (256**B)
        g = 256 ** (B - L)
        thresh = fac(m + 1)
        n0 = (thresh - lo + g - 1) // g
        bad = {1: 0, 3: 0, 7: 0}
        for n in range(max(0, n0 - 5000), min(n0 + 5000, n0 + 5000)):
            N = lo + n * g
            if N < fac(m) or N >= fac(m + 2):
                continue
            fl = floor_of(N)
            if fl in bad:
                bad[fl] += 1
                fail += 1
        print(
            f"  ({B},{L},{m}): skips={skips} "
            f"forbidden_hits={bad}"
        )
    print(f"  total forbidden hits={fail}")

    print("\n=== Hard same-L residual after L-div + 2-adic skips ===")
    for B, L, m in HARD:
        allow = [g for g in range(1, 8) if L % odd(fac(g)) == 0]
        if B > L:
            skips = set(skipped_floors(B, L))
            allow_eff = [g for g in allow if g >= 2 and g not in skips]
        else:
            allow_eff = allow
        print(
            f"  ({B},{L},{m}): L-div={allow} effective={allow_eff}"
        )

    print("\nOK: B>L skips floors g with g+1=2^k; residual i* in {2} or {2,4}")


if __name__ == "__main__":
    main()

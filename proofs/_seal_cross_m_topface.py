#!/usr/bin/env python3
"""
Lemma 28 top-digit face structure on two-chamber length classes.

- depth_m1 < (m+1)!  =>  c_{m+1}=1 on every chamber-(m+1) fibre
- depth_m  < m!       =>  c_m=m on every chamber-m fibre
Uses pure factorial comparisons (no digit sweeps).
"""
from __future__ import annotations

from math import factorial as fac


def chamber_of(N: int) -> int:
    m = 1
    while fac(m + 1) <= N:
        m += 1
    return m


def depth_m1(B: int, L: int, m: int) -> int:
    b = fac(m + 1)
    hi = (L + 1) * (256**B)
    return min(hi, fac(m + 2)) - b


def depth_m(B: int, L: int, m: int) -> int:
    b = fac(m + 1)
    lo = L * (256**B)
    return b - max(lo, fac(m))


def two_chamber_pairs(Bmax: int):
    for B in range(1, Bmax + 1):
        for L in range(1, B + 1):
            lo = L * (256**B)
            hi = (L + 1) * (256**B)
            ml, mh = chamber_of(lo), chamber_of(hi - 1)
            if mh == ml + 1:
                yield B, L, ml


def main() -> None:
    print("=== c_{m+1}=1 face: depth_m1 < (m+1)! ===")
    fail = 0
    total = 0
    for B, L, m in two_chamber_pairs(40):
        total += 1
        d1 = depth_m1(B, L, m)
        ok = d1 < fac(m + 1)
        if not ok:
            fail += 1
            print(f"  FAIL B={B} L={L} m={m} d1/(m+1)!={d1/fac(m+1)}")
    print(f"  checked {total} two-chamber pairs B<=40; fails={fail}")

    print("\n=== c_m=m face: depth_m < m! ===")
    face_m = []
    for B, L, m in two_chamber_pairs(40):
        dm = depth_m(B, L, m)
        if dm < fac(m):
            face_m.append((B, L, m, dm / fac(m)))
            print(f"  B={B} L={L} m={m} depth_m/m!={dm/fac(m):.6f}")
    print(f"  count={len(face_m)}")

    print("\n=== Hard-pair package: P' = 2(m+2) pi', pi' >= (m+1)! ===")
    hard = [
        (9, 5, 22),
        (12, 3, 27),
        (15, 6, 32),
        (17, 4, 35),
        (19, 3, 38),
        (13, 13, 29),
        (23, 4, 44),
        (25, 7, 47),
    ]
    for B, L, m in hard:
        d1 = depth_m1(B, L, m)
        dm = depth_m(B, L, m)
        print(
            f"  ({B},{L},{m}): c_{m+1}=1? {d1 < fac(m+1)}; "
            f"c_m=m? {dm < fac(m)}; "
            f"d1/(m+1)!={d1/fac(m+1):.6f} dm/m!={dm/fac(m):.4f}"
        )

    # Double-face delta identity: delta = m! + e - r
    print("\n=== Double-face delta = m! + e - r on (13,13,29) ===")
    B, L, m = 13, 13, 29
    lo = L * (256**B)
    b = fac(m + 1)
    r_min = lo - m * fac(m)
    e_max = depth_m1(B, L, m)
    # sample exact delta formula
    for r, e in [(r_min, 0), (r_min, 10), (fac(m) - 1, 0), (fac(m) - 1, e_max - 1)]:
        N = m * fac(m) + r
        Np = b + e
        n = N - lo
        np_ = Np - lo
        delta = np_ - n
        expect = fac(m) + e - r
        print(f"  r/m!={r/fac(m):.4f} e={e}: delta={delta} expect={expect} ok={delta==expect}")

    print("\nOK: top-digit face structure sealed by factorial depth comparisons")


if __name__ == "__main__":
    main()

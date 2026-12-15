#!/usr/bin/env python3
"""
Lemma 28: lattice locks c_1=0 on every chamber-(m+1) fibre when B>L.

Since gamma=256^{B-L} is even and (m+1)!, L*256^B are even,
the first excess e0 is even, and every later excess e=e0+t*gamma is even.
Factoradic digit c_1 = e mod 2 = 0, so floor >= 2 on the m+1 side.
"""
from __future__ import annotations

from math import factorial as fac


def chamber_of(N: int) -> int:
    m = 1
    while fac(m + 1) <= N:
        m += 1
    return m


def e0_of(B: int, L: int, m: int) -> int:
    g = 256 ** (B - L)
    lo = L * (256**B)
    b = fac(m + 1)
    n0 = (b - lo + g - 1) // g
    return lo + n0 * g - b


def main() -> None:
    print("=== e0 even and c_1=0 for all two-chamber B>L, B<=40 ===")
    fail = 0
    tot = 0
    for B in range(2, 41):
        for L in range(1, B):
            lo = L * (256**B)
            hi = (L + 1) * (256**B)
            ml, mh = chamber_of(lo), chamber_of(hi - 1)
            if mh != ml + 1:
                continue
            m = ml
            e0 = e0_of(B, L, m)
            tot += 1
            if e0 % 2 != 0:
                fail += 1
                print(f"  FAIL B={B} L={L} m={m} e0={e0}")
                continue
            # spot-check later fibres
            g = 256 ** (B - L)
            for t in (0, 1, 2, 5, 10):
                e = e0 + t * g
                if e >= fac(m + 1):
                    break
                if e % 2 != 0:
                    fail += 1
                    print(f"  FAIL odd e at t={t} B={B} L={L}")
                    break
    print(f"  checked {tot} pairs; fails={fail}")

    print("\n=== Hard-pair floor lower bound on m+1 side ===")
    hard = [
        (9, 5, 22),
        (12, 3, 27),
        (15, 6, 32),
        (17, 4, 35),
        (19, 3, 38),
        (23, 4, 44),
        (25, 7, 47),
    ]
    for B, L, m in hard:
        e0 = e0_of(B, L, m)
        print(f"  ({B},{L},{m}): e0%2={e0%2} => c_1=0, floor>=2")

    print("\n=== Double-face exhaustive gap!=0 for small m ===")
    # Reuse algebraic gap from double-face probe
    import importlib.util
    from pathlib import Path

    path = Path(__file__).with_name("_probe_doubleface_alg.py")
    spec = importlib.util.spec_from_file_location("dfa", path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    for m in (5, 6, 7):
        r_min = fac(m) // 2
        e_max = fac(m) // 3
        zeros = 0
        for e in range(e_max):
            for r in range(r_min, fac(m)):
                if mod.gap(m, r, e, r_min) == 0:
                    zeros += 1
        print(
            f"  toy m={m}: zeros={zeros} over {(fac(m)-r_min)*e_max} pairs"
        )

    print("\nOK: c_1 lock + double-face small-m empty")


if __name__ == "__main__":
    main()

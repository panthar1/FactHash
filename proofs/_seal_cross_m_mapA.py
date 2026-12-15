"""
Lemma 28 helper: mapA inequality.

For any floor-2 digit vector cs of length m (c1=0),
κ_{m+1}([1] ++ cs) > κ_m(cs).

Proof sketch (verified m=4..40 below):
  P' ≥ 2(m+2) P   (each U'_k = U_k + c_k ≥ U_k; U'_{m+1}=2(m+2))
  N' = (m+1)! + N
  κ' ≥ (P' - 2m - 2) N' - 1
     ≥ (2(m+2)P - 2m - 2)((m+1)!) - 1   (using N'≥(m+1)!, drop N term)
  κ  ≤ (P - 2m) N + Q - 1 ≤ (P - 2m)(m+1)! + P
     (Q ≤ P for the crude bound used in the ratio check; tighter in Lean)

Empirical: min κ'/κ ≥ 34 for m≥4; lb/ub ≥ 2(m+1) for maxish fibres.
"""
from __future__ import annotations

from math import factorial as fac


def mixQ(us):
    x = 0
    for u in us:
        x = x * u + 1
    return x


def kappa_cs(cs, m):
    a = m + 1
    us = [a * cs[m - k] + k + 1 for k in range(m, 0, -1)]
    P = 1
    for u in us:
        P *= u
    Q = mixQ(us)
    N = sum(cs[j] * fac(m - j) for j in range(m))
    return (P - 2 * m) * N + Q - 1, N, P, Q


def main():
    print("=== mapA: κ([1]+cs) > κ(cs) for floor-2 samples ===")
    for m in range(4, 41):
        min_ratio = None
        # several floor-2 vectors
        tests = []
        for cm in (0, m // 2, m):
            for c2 in (1, 2):
                cs = [0] * m
                cs[0] = cm
                cs[-2] = c2
                tests.append(cs)
                if m > 4:
                    cs2 = list(cs)
                    cs2[1] = 1
                    tests.append(cs2)
                if m > 5:
                    cs3 = [0] * m
                    cs3[0] = m
                    for j in range(1, m - 2):
                        cs3[j] = m - j
                    cs3[-2] = 2
                    tests.append(cs3)
        for cs in tests:
            kL, N, P, Q = kappa_cs(cs, m)
            kR, *_ = kappa_cs([1] + cs, m + 1)
            assert kR > kL
            r = kR / kL
            if min_ratio is None or r < min_ratio:
                min_ratio = r
        if m <= 12 or m % 10 == 0:
            print(f"m={m}: min κR/κL ≈ {min_ratio:.4f}")
    print("OK: mapA holds on tested floor-2 fibres m=4..40")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Cross-m C8: Lemma 7 chambers, factorial identity, odd(m!)/subfact budgets."""
from __future__ import annotations

from math import factorial as fac


def odd(n: int) -> int:
    while n % 2 == 0:
        n //= 2
    return n


def subfact(n: int) -> int:
    """!n derangement count: !0=1, !1=0, !(k+1)=k*(!k+!(k-1))."""
    if n == 0:
        return 1
    if n == 1:
        return 0
    a, b = 1, 0
    for k in range(1, n):
        a, b = b, k * (b + a)
    return b


def c_gap(g: int) -> int:
    """c_g = g * !(g-1) * (g+1)!  (note x.i / Lean cGap)."""
    if g <= 0:
        return 0
    return g * subfact(g - 1) * fac(g + 1)


def chambers_intersecting(lo: int, hi: int) -> list[int]:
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


def mixQ(us: list[int]) -> int:
    x = 0
    for u in us:
        x = x * u + 1
    return x


def S(m: int) -> int:
    return sum(fac(j) for j in range(1, m + 1))


def main() -> None:
    print("=== Lemma 7 census: chambers per (B,L) ===")
    two: list[tuple[int, int, int]] = []
    for B in range(1, 16):
        for L in range(1, B + 1):
            lo = L * (256**B)
            hi = (L + 1) * (256**B)
            ms = chambers_intersecting(lo, hi)
            assert len(ms) <= 2, (B, L, ms)
            assert len(ms) < 2 or ms[1] == ms[0] + 1
            if len(ms) == 2:
                two.append((B, L, ms[0]))
                print(
                    f"B={B} L={L} m={ms} boundary={ms[1]}! "
                    f"odd(m!)={odd(fac(ms[0]))} 256^L={256**L}"
                )
    print("two-chamber pairs B<=15:", len(two))

    print("\n=== Factorial identity (m+1)t-(m+2)t'=2δ+(m+1)! ===")
    for m in (10, 12, 14, 29):
        for delta in (1, 100, 256):
            for s in (1, 2, 5):
                a, ap = m + 1, m + 2
                t = fac(m) - 2 * delta + ap * s
                tp = -2 * delta + a * s
                assert a * t - ap * tp == 2 * delta + fac(m + 1)
    print("identity ok")

    print("\n=== Subfactorial gap constants c_g ===")
    for g in range(3, 8):
        print(f"  !{g-1}={subfact(g-1)} c_{g}={c_gap(g)}")

    print("\n=== odd(m!) vs (m+2)·256^L budget ===")
    residuals = []
    for B, L, m in two:
        o = odd(fac(m))
        lim = (m + 2) * (256**L)
        flag = o > lim
        print(f"B={B} L={L} m={m} odd={o} lim={lim} beats={flag}")
        if not flag:
            residuals.append((B, L, m))
    print("residuals (odd does not beat seed budget):", residuals)

    print("\n=== Q >= S_m samples (Horner minimum) ===")
    for m in (5, 8, 10):
        a = m + 1
        us0 = [k + 1 for k in range(m, 0, -1)]
        us1 = [a + m + 1] + [k + 1 for k in range(m - 1, 0, -1)]
        assert mixQ(us0) == S(m)
        assert mixQ(us1) == S(m)
        # bump one lower digit
        us2 = list(us1)
        us2[-1] = a * 1 + 1 + 1  # c_1=1
        assert mixQ(us2) >= S(m)
        print(f"  m={m} Q0=Q1=S={S(m)} Q_bump={mixQ(us2)}")

    print("\n=== Different L: disjoint N intervals ===")
    for B in range(1, 5):
        for L in range(1, B + 1):
            for Lp in range(L + 1, B + 1):
                gap = Lp * (256**B) - ((L + 1) * (256**B) - 1)
                assert gap >= 1
    print("disjoint ok for B<=4")


if __name__ == "__main__":
    main()

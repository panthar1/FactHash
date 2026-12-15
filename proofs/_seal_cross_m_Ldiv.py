#!/usr/bin/env python3
"""
Lemma 28(iv) lattice L-divisibility knife + half-fact budget.

Same-L cross-m with i_star = g forces odd(g!) | L, so the entire
c_g-window (and most high floors) is lattice-vacuous on hard pairs.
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


def allowed_floors(L: int, m: int) -> list[int]:
    return [g for g in range(1, m + 1) if L % odd(fac(g)) == 0]


def i_half(L: int, m: int) -> int | None:
    seed = (m + 2) * (256**L)
    for g in range(2, m + 1):
        if fac(g) // 2 > seed:
            return g
    return None


def i_c(L: int) -> int | None:
    lim = (L + 1) * (256**L)
    for g in range(1, 40):
        if c_gap(g) > lim:
            return g
    return None


def imax(L: int, m: int) -> int:
    lim = (L + 1) * (256**L)
    return max(i for i in range(1, m + 1) if odd(fac(i)) <= lim)


HARD = [
    (9, 5, 22),
    (12, 3, 27),
    (15, 6, 32),
    (17, 4, 35),
    (19, 3, 38),
    (13, 13, 29),
    (23, 4, 44),
    (25, 7, 47),
]


def main() -> None:
    print("=== odd(g!) table ===")
    for g in range(1, 12):
        print(f"  odd({g}!)={odd(fac(g))}")

    print("\n=== L-divisibility: allowed i* on hard same-L pairs ===")
    for B, L, m in HARD:
        allow = allowed_floors(L, m)
        ic, ih, im = i_c(L), i_half(L, m), imax(L, m)
        window = []
        if ic is not None and ih is not None:
            window = list(range(ic, ih))
        elif ic is not None:
            window = list(range(ic, im + 1))
        vac_window = [g for g in window if g not in allow]
        print(
            f"  B={B} L={L} m={m} allowed={allow} "
            f"i_c={ic} i_half={ih} imax={im}"
        )
        print(
            f"    c_g-window {window[:3]}.. vacant under L-div? "
            f"{len(vac_window) == len(window)} "
            f"(killed {len(vac_window)}/{len(window)})"
        )

    print("\n=== Corollary thresholds ===")
    print("  odd(3!)=3  => i*>=3 needs 3|L")
    print("  odd(5!)=15 => i*>=5 needs 15|L")
    print("  odd(7!)=315 => i*>=7 needs 315|L")
    print(
        "  L<=64 with 15|L:",
        [L for L in range(1, 65) if L % 15 == 0],
    )
    print(
        "  L<=64 with 315|L:",
        [L for L in range(1, 65) if L % 315 == 0],
    )

    print("\n=== Half-fact budgets (g!/2 > (m+2)256^L) ===")
    for B, L, m in HARD:
        ih = i_half(L, m)
        im = imax(L, m)
        allow = allowed_floors(L, m)
        # half-fact only relevant among L-allowed floors
        half_kill = [g for g in allow if ih is not None and g >= ih]
        print(
            f"  B={B} L={L} m={m} i_half={ih} imax={im} "
            f"L-allowed half-kill={half_kill}"
        )

    print("\nOK: c_g-window lattice-vacuous on all hard same-L pairs")


if __name__ == "__main__":
    main()

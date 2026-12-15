#!/usr/bin/env python3
"""Low-floor / lattice / different-L / subfactorial probes for Lemma 28."""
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


def chamber_of(N: int) -> int:
    m = 1
    while fac(m + 1) <= N:
        m += 1
    return m


def factoradic(N: int) -> list[int]:
    k = 1
    while fac(k) <= N:
        k += 1
    m = k - 1
    rest = N
    digits = []
    for j in range(m, 0, -1):
        q = rest // fac(j)
        rest %= fac(j)
        digits.append(q)
    return digits


def main() -> None:
    print("=== Different L: chamber gap at n=n'=0 ===")
    big_gap = 0
    for B in range(1, 10):
        for L in range(1, B + 1):
            for Lp in range(L + 1, B + 1):
                N = L * (256**B)
                Np = Lp * (256**B)
                m, mp = chamber_of(N), chamber_of(Np)
                dm = mp - m
                if dm >= 2:
                    big_gap += 1
                    print(f"  B={B} L={L}<L'={Lp} m={m} m'={mp} dm={dm}")
                elif B <= 4:
                    print(f"  B={B} L={L}<L'={Lp} m={m} m'={mp} dm={dm}")
    print(f"pairs with m'-m>=2 for B<=9: {big_gap}")

    print("\n=== Lattice: odd(i!)|u for floor i (B=9,L=5) ===")
    B, L = 9, 5
    g = 256 ** (B - L)
    lo = L * (256**B)
    for n in [0, 1, 2, 100, 10**6, 10**9]:
        N = lo + n * g
        cs_asc = list(reversed(factoradic(N)))
        fl = len(cs_asc)
        for k, c in enumerate(cs_asc[:-1], 1):
            if c != 0:
                fl = k
                break
        u = L * (256**L) + n
        print(
            f"  n={n} floor={fl} odd(fl!)={odd(fac(fl))} "
            f"|u={u % odd(fac(fl)) == 0}"
        )

    print("\n=== High-floor vacuity (hard pairs) ===")
    for B, L, m in [(9, 5, 22), (12, 3, 27), (17, 4, 35), (13, 13, 29)]:
        lim_lat = (L + 1) * (256**L)
        lim_seed = (m + 2) * (256**L)
        imax = max(i for i in range(1, m + 1) if odd(fac(i)) <= lim_lat)
        i0s = [i for i in range(1, m + 1) if odd(fac(i)) > lim_seed]
        i0 = i0s[0] if i0s else None
        print(
            f"  B={B} L={L} m={m} imax={imax} i0={i0} "
            f"vacuous={i0 is None or i0 > imax}"
        )
        print(
            f"    odd(imax!)={odd(fac(imax))} c_gap(imax)="
            f"{c_gap(imax) if imax >= 1 else 'NA'}"
        )

    print("\n=== Subfactorial: c_g vs lattice lim for L=5 ===")
    lim = 6 * (256**5)
    for g in range(3, 20):
        print(
            f"  g={g} !{g-1}={subfact(g-1)} c_g={c_gap(g)} "
            f"c_g>lim={c_gap(g) > lim} odd(g!)>lim={odd(fac(g)) > lim}"
        )

    print("\n=== Different-L m'=m+1: Phi lower vs seed ===")
    # For L<L', m'=m+1, need Phi >= roughly m! from same identity
    # Compare m!(m+3) bound for m'>=m+2 against max Phi proxy n_max*(2m!-2)
    for B in range(2, 6):
        for L in range(1, B):
            Lp = L + 1
            N = L * (256**B)
            Np = Lp * (256**B)
            m, mp = chamber_of(N), chamber_of(Np)
            if mp < m + 2:
                continue
            Sdiff = sum(fac(j) for j in range(m + 1, mp + 1))
            phi_lo = (Sdiff - 2 * (256**B)) // (m + 1)
            # crude Phi max: n < 256^L, P1 >= 2m! so not upper
            # upper: at all-max digits P1_max
            P = 1
            for k in range(1, m + 1):
                P *= k * (m + 2) + 1
            P1 = P // (m + 1)
            phi_hi = (256**L - 1) * (P1 - 2)
            print(
                f"  B={B} L={L}<{Lp} m={m}<{mp} Sdiff={Sdiff} "
                f"phi_lo~{phi_lo} phi_hi~{phi_hi} kill={phi_lo > phi_hi}"
            )


if __name__ == "__main__":
    main()

"""Verify audit fixes 1-8 inequalities / finite inventories."""
from __future__ import print_function
import math


def R_bullet(m):
    a = m + 1
    Umax = (a + 1) * (m - 1) + 1
    P = (m - 3) + (m - 2) ** 2 + (m - 1) ** 2 * (m - 2)
    return (m - 3) + (m - 2) * Umax + (m - 3) * Umax + m * (2 * P) // a


def floor2(m):
    return 2 * (m - 2) * (m - 1)


def Q0(O):
    return 256 * O - 1


def item1_band():
    print("=== Item1: floor2*767 > R• on 64..383 ===")
    fails = []
    for m in range(64, 384):
        if floor2(m) * 767 <= R_bullet(m):
            fails.append(m)
    print("fails", fails[:10], "count", len(fails))
    # m<=300 (M_256): always ok for O>=3
    fails300 = [m for m in range(64, 301) if floor2(m) * 767 <= R_bullet(m)]
    print("fails m<=300", fails300)


def item1_sparse_odd():
    print("=== Item1: (m,cm) where floor2*Q0(odd(Um)) <= R•, 64<=m<=512 ===")
    rows = []
    for m in range(64, 513):
        a = m + 1
        Rb = R_bullet(m)
        f2 = floor2(m)
        for cm in range(0, m + 1):
            Um = a * (cm + 1)
            O = Um >> ((Um & -Um).bit_length() - 1) if Um else 0
            # odd part
            x = Um
            while x % 2 == 0:
                x //= 2
            O = x
            if f2 * Q0(O) <= Rb:
                rows.append((m, cm, O, Um))
    print("count", len(rows), "first", rows[:15], "last", rows[-5:])
    # group by odd(m+1)
    us = set()
    for m, cm, O, Um in rows:
        x = m + 1
        while x % 2 == 0:
            x //= 2
        us.add(x)
    print("odd parts of m+1 appearing", sorted(us)[:40], "n", len(us))


def item5_nd10_sharp():
    print("=== Item5: sharp ND10 — possible DeltaN for k<=6 ===")
    vals = set()
    for i in range(1, 5):
        for j in range(i + 1, 6):
            for k in range(j + 1, 7):
                for Di in range(-i, i + 1):
                    if Di == 0:
                        continue
                    for Dj in range(-j, j + 1):
                        if Dj == 0:
                            continue
                        for Dk in range(-k, k + 1):
                            if Dk == 0:
                                continue
                            dN = Di * math.factorial(i) + Dj * math.factorial(j) + Dk * math.factorial(k)
                            if dN != 0:
                                vals.add(dN)
    print("distinct nonzero residual DeltaN", len(vals), "maxabs", max(abs(x) for x in vals))
    # For each (m,c) with d<=5016, check whether any dN is 0 mod d
    # Sample: count how many (m,c) have SOME dN divisible by d
    MAXD = 5016
    hit = 0
    total = 0
    survivors = []
    for m in range(5, 200):  # sample bound; full to m_max from d<=5016
        for c in range(1, m):
            U = (m + 1) * (c + 1) - 1
            g = math.gcd(U, 2 * m)
            d = U // g
            if d > MAXD or d <= 1:
                continue
            total += 1
            if any(dN % d == 0 for dN in vals):
                hit += 1
                if len(survivors) < 20:
                    survivors.append((m, c, U, d))
    print("sample m<200: candidates", total, "with some d|dN", hit, "survivors", survivors[:10])


def item8_bertrand():
    print("=== Bertrand: prime in (k+1, m] with p!~m for k<=6,m>=12 ===")

    def is_prime(n):
        if n < 2:
            return False
        if n % 2 == 0:
            return n == 2
        d = 3
        while d * d <= n:
            if n % d == 0:
                return False
            d += 2
        return True

    missing = []
    for k in range(2, 7):
        for m in range(12, 200):
            found = False
            for p in range(k + 2, m + 1):
                if is_prime(p) and m % p != 0:
                    found = True
                    break
            if not found:
                missing.append((k, m))
    print("missing in m<=200", missing)


if __name__ == "__main__":
    item1_band()
    item1_sparse_odd()
    item5_nd10_sharp()
    item8_bertrand()
    print("=== DONE ===")

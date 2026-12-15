"""Is Case II + verr>=8 empty for large m on pack-gated reversing locus?"""
from __future__ import print_function
import random


def U(a, c, k):
    return a * c + k + 1


def v2(n):
    if n == 0:
        return 999
    n = abs(int(n))
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def sod(x):
    if x == 0:
        return 0, 999
    s = 1 if x > 0 else -1
    ax = abs(x)
    e = v2(ax)
    return s * (ax >> e), e


def pack_ok(a, Di, Dj, Dk, m):
    pack = Di + Dj * (m - 2) + Dk * (m - 2) * (m - 1)
    if pack <= 0 or (2 * pack) % a != 0:
        return None
    return pack, 2 * pack // a


def scan_m(m, trials=200000, seed=0):
    random.seed(seed + m)
    i, j, k = m - 3, m - 2, m - 1
    a = m + 1
    n_rev = 0
    n_ii = 0
    n_high = 0
    max_r = 0.0
    for _ in range(trials):
        Di = random.randint(-i, i)
        if Di == 0:
            continue
        Dj = random.randint(-j, j)
        if Dj == 0:
            continue
        Dk = random.randint(-k, k)
        if Dk == 0:
            continue
        po = pack_ok(a, Di, Dj, Dk, m)
        if po is None:
            continue
        pack, mu = po
        cip = random.randint(0, i)
        ci = cip + Di
        if not (0 <= ci <= i):
            continue
        cjp = random.randint(0, j)
        cj = cjp + Dj
        if not (0 <= cj <= j):
            continue
        ckp = random.randint(0, k)
        ck = ckp + Dk
        if not (0 <= ck <= k):
            continue
        Ui = U(a, ci, i)
        Ujp = U(a, cjp, j)
        V = Ui * U(a, cj, j) * U(a, ck, k)
        Vp = U(a, cip, i) * U(a, cjp, j) * U(a, ckp, k)
        if V >= Vp or (Vp - V) % a:
            continue
        n_rev += 1
        R1 = Di + Dj * Ui + Di * Ujp - m * mu
        delta1 = (Vp - V) // a
        if v2(R1) != v2(delta1) or R1 == 0:
            continue
        n_ii += 1
        er, e = sod(R1)
        ed, _ = sod(delta1)
        verr = v2(er - ed)
        if verr >= 8:
            n_high += 1
            r = abs(R1) / float(abs(delta1))
            max_r = max(max_r, r)
    return n_rev, n_ii, n_high, max_r


def full_small_delta(m):
    """Enumerate all pack-gated with |Di|,|Dj|,|Dk| <= 3 for large m."""
    i, j, k = m - 3, m - 2, m - 1
    a = m + 1
    n_high = 0
    max_r = 0.0
    for Di in range(-3, 4):
        if Di == 0:
            continue
        for Dj in range(-3, 4):
            if Dj == 0:
                continue
            for Dk in range(-3, 4):
                if Dk == 0:
                    continue
                po = pack_ok(a, Di, Dj, Dk, m)
                if po is None:
                    continue
                pack, mu = po
                for cip in [0, 1, i // 2, i - 1, i]:
                    ci = cip + Di
                    if not (0 <= ci <= i):
                        continue
                    for cjp in [0, 1, j // 2, j - 1, j]:
                        cj = cjp + Dj
                        if not (0 <= cj <= j):
                            continue
                        for ckp in [0, 1, k // 2, k - 1, k]:
                            ck = ckp + Dk
                            if not (0 <= ck <= k):
                                continue
                            Ui = U(a, ci, i)
                            Ujp = U(a, cjp, j)
                            V = Ui * U(a, cj, j) * U(a, ck, k)
                            Vp = U(a, cip, i) * U(a, cjp, j) * U(a, ckp, k)
                            if V >= Vp or (Vp - V) % a:
                                continue
                            R1 = Di + Dj * Ui + Di * Ujp - m * mu
                            delta1 = (Vp - V) // a
                            if v2(R1) != v2(delta1) or R1 == 0:
                                continue
                            er, e = sod(R1)
                            ed, _ = sod(delta1)
                            if v2(er - ed) >= 8:
                                n_high += 1
                                r = abs(R1) / float(abs(delta1))
                                max_r = max(max_r, r)
    return n_high, max_r


if __name__ == "__main__":
    for m in [64, 65, 70, 80, 100]:
        n_rev, n_ii, n_high, max_r = scan_m(m, trials=500000)
        print(
            "rand m",
            m,
            "rev",
            n_rev,
            "II",
            n_ii,
            "high",
            n_high,
            "max_r",
            max_r,
        )
        nh, mr = full_small_delta(m)
        print("  small-delta high", nh, "max_r", mr)

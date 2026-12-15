"""Prove |R1| <= 4*m*|delta1| on Case II verr>=8 pack-gated locus; seek analytic form."""
from __future__ import print_function
import math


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


def lin_part(Di, Dj, Dk, Uip, Ujp, Ukp):
    """Leading (degree-2) part of (V-V')/a before a-quad terms."""
    return Di * Ujp * Ukp + Dj * Uip * Ukp + Dk * Uip * Ujp


def main():
    worst = 0.0
    worst_at = None
    fail_4m = 0
    # Also test sharper bound |R1| <= |lin| + lower order vs |delta1|
    for m in range(13, 40):
        i, j, k = m - 3, m - 2, m - 1
        a = m + 1
        local_max = 0.0
        for Di in range(-i, i + 1):
            if Di == 0:
                continue
            for Dj in range(-j, j + 1):
                if Dj == 0:
                    continue
                for Dk in range(-k, k + 1):
                    if Dk == 0:
                        continue
                    po = pack_ok(a, Di, Dj, Dk, m)
                    if po is None:
                        continue
                    pack, mu = po
                    # corner + mid digits only for m large
                    step = 1 if m <= 22 else max(1, i // 3)
                    for cip in range(0, i + 1, step):
                        ci = cip + Di
                        if not (0 <= ci <= i):
                            continue
                        for cjp in range(0, j + 1, step):
                            cj = cjp + Dj
                            if not (0 <= cj <= j):
                                continue
                            for ckp in range(0, k + 1, step):
                                ck = ckp + Dk
                                if not (0 <= ck <= k):
                                    continue
                                Ui = U(a, ci, i)
                                Uip = U(a, cip, i)
                                Uj = U(a, cj, j)
                                Ujp = U(a, cjp, j)
                                Uk = U(a, ck, k)
                                Ukp = U(a, ckp, k)
                                V = Ui * Uj * Uk
                                Vp = Uip * Ujp * Ukp
                                if V >= Vp or (Vp - V) % a != 0:
                                    continue
                                R1 = Di + Dj * Ui + Di * Ujp - m * mu
                                delta1 = (Vp - V) // a
                                if v2(R1) != v2(delta1) or R1 == 0:
                                    continue
                                er, e = sod(R1)
                                ed, _ = sod(delta1)
                                if v2(er - ed) < 8:
                                    continue
                                ratio = abs(R1) / float(abs(delta1))
                                local_max = max(local_max, ratio)
                                if ratio > 4 * m:
                                    fail_4m += 1
                                # Analytic comparison pieces
                                lin = lin_part(Di, Dj, Dk, Uip, Ujp, Ukp)
                                # delta1 = -lin - a*quad - a^2*cub  (when V-V' expansion)
                                # check identity
                                quad = Di * Dj * Ukp + Di * Dk * Ujp + Dj * Dk * Uip
                                cub = Di * Dj * Dk
                                d_exp = -(lin + a * quad + a * a * cub)
                                assert d_exp == delta1, (d_exp, delta1)
                                # R1 vs -lin / something
                                # Key claim: |R1| <= |lin| when? or |R1| < 4m |delta1|
                                if ratio > worst:
                                    worst = ratio
                                    worst_at = (
                                        m,
                                        ratio,
                                        4 * m,
                                        R1,
                                        delta1,
                                        lin,
                                        abs(R1) / float(abs(lin)) if lin else None,
                                        abs(delta1) / float(abs(lin)) if lin else None,
                                    )
        print("m", m, "local_max_ratio", local_max, "4m", 4 * m, "ok", local_max <= 4 * m)
    print("FAIL 4m count", fail_4m)
    print("worst", worst_at)

    # Prove envelope: |R1| / |delta1| <= 4m analytically via |delta1| >= |lin|/(2m) or similar
    print("\n=== envelope check: |delta1| vs |lin| ===")
    for m in [13, 15, 20, 30]:
        i, j, k = m - 3, m - 2, m - 1
        a = m + 1
        min_d_over_l = 10 ** 9
        max_R_over_l = 0
        for Di in [-i, -1, 1, i]:
            for Dj in [-j, -1, 1, j]:
                for Dk in [-k, -1, 1, k]:
                    po = pack_ok(a, Di, Dj, Dk, m)
                    if po is None:
                        continue
                    pack, mu = po
                    for cip in [0, i]:
                        ci = cip + Di
                        if not (0 <= ci <= i):
                            continue
                        for cjp in [0, j]:
                            cj = cjp + Dj
                            if not (0 <= cj <= j):
                                continue
                            for ckp in [0, k]:
                                ck = ckp + Dk
                                if not (0 <= ck <= k):
                                    continue
                                Uip, Ujp, Ukp = U(a, cip, i), U(a, cjp, j), U(a, ckp, k)
                                Ui, Uj, Uk = U(a, ci, i), U(a, cj, j), U(a, ck, k)
                                V, Vp = Ui * Uj * Uk, Uip * Ujp * Ukp
                                if V >= Vp or (Vp - V) % a:
                                    continue
                                R1 = Di + Dj * Ui + Di * Ujp - m * mu
                                delta1 = (Vp - V) // a
                                lin = lin_part(Di, Dj, Dk, Uip, Ujp, Ukp)
                                if lin == 0:
                                    continue
                                min_d_over_l = min(min_d_over_l, abs(delta1) / float(abs(lin)))
                                max_R_over_l = max(max_R_over_l, abs(R1) / float(abs(lin)))
        print(
            "m",
            m,
            "min|d|/|lin|",
            min_d_over_l,
            "max|R|/|lin|",
            max_R_over_l,
            "=> ratio<=",
            max_R_over_l / min_d_over_l if min_d_over_l else None,
        )


if __name__ == "__main__":
    main()

"""
m>=64 Case II + verr>=8 + secondary => empty, via:
  ed | (Um * F' * mu * Vp)  with F'=F/2^{e+1}.
"""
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


def fact_v2(n):
    v, p = 0, 2
    while p <= n:
        v += n // p
        p *= 2
    return v


def pack_ok(a, Di, Dj, Dk, m):
    pack = Di + Dj * (m - 2) + Dk * (m - 2) * (m - 1)
    if pack <= 0 or (2 * pack) % a != 0:
        return None
    return pack, 2 * pack // a


def e_max(m):
    a = m + 1
    Umax = a * (m - 1) + (m - 1) + 1
    return int(math.log(2 * Umax ** 3) / math.log(2)) + 1


def main():
    print("=== v2(F) vs e_max ===")
    for m in [64, 80, 100, 200, 500]:
        print(
            "m",
            m,
            "v2(F)",
            fact_v2(m - 3),
            "e_max",
            e_max(m),
            "ok",
            fact_v2(m - 3) > e_max(m),
        )

    # Verify identity: secondary => ed | Um*F'*mu*Vp
    # on all secondary Case II hits m=5..20
    print("\n=== verify ed | Um F' mu Vp on secondary Case II ===")
    for m in range(5, 18):
        i, j, k = m - 3, m - 2, m - 1
        a = m + 1
        F = math.factorial(m - 3)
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
                    for cip in range(i + 1):
                        ci = cip + Di
                        if not (0 <= ci <= i):
                            continue
                        for cjp in range(j + 1):
                            cj = cjp + Dj
                            if not (0 <= cj <= j):
                                continue
                            for ckp in range(k + 1):
                                ck = ckp + Dk
                                if not (0 <= ck <= k):
                                    continue
                                Ui = U(a, ci, i)
                                Ujp = U(a, cjp, j)
                                V = Ui * U(a, cj, j) * U(a, ck, k)
                                Vp = (
                                    U(a, cip, i)
                                    * U(a, cjp, j)
                                    * U(a, ckp, k)
                                )
                                if V >= Vp or (Vp - V) % a:
                                    continue
                                R1 = Di + Dj * Ui + Di * Ujp - m * mu
                                delta1 = (Vp - V) // a
                                if v2(R1) != v2(delta1) or R1 == 0:
                                    continue
                                er, e = sod(R1)
                                ed, _ = sod(delta1)
                                Diff = er - ed
                                if (F * mu * Vp) % (1 << (e + 1)) != 0:
                                    continue
                                Fprime = F // (1 << (e + 1))
                                for cm in range(0, m + 1):
                                    if (R1 - delta1) % (cm + 1) != 0:
                                        continue
                                    L = (R1 - delta1) // (cm + 1)
                                    mod = abs(a * delta1)
                                    if not mod or (F * pack * Vp + L) % mod != 0:
                                        continue
                                    Um = U(a, cm, m)
                                    # secondary hit
                                    assert Diff % Um == 0
                                    prod = Um * Fprime * mu * Vp
                                    if prod % ed != 0:
                                        print(
                                            "FAIL",
                                            m,
                                            cm,
                                            ed,
                                            prod % ed,
                                            e,
                                            v2(Diff),
                                        )
                                        return
    print("all secondary Case II satisfy ed | Um F' mu Vp")

    # For m>=64 analytic: p|ed, p>m-3 => p|Um or p|mu or p|Vp
    # Bound |ed| <= |delta1| <= 2*Umax^3/a <= 2*(m+2)^3
    # If p|Vp, p|Uip or Ujp or Ukp, each U <= Umax = (m+2)(m-1)+1
    # So p <= Umax
    # Show contradiction with verr>=8 secondary structure for m>=64
    print("\n=== p|ed big prime cases ===")
    print("Umax(64)", (66) * 63 + 1)


if __name__ == "__main__":
    main()

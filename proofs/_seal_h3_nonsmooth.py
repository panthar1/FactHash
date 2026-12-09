"""Harden non-smooth Case II: p|ed, p>m-3 => secondary fails."""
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


def factor_big(n, bound):
    n = abs(n)
    big = []
    p = 2
    while p * p <= n:
        while n % p == 0:
            if p > bound:
                big.append(p)
            n //= p
        p += 1
    if n > 1 and n > bound:
        big.append(n)
    return big


def main():
    # For secondary candidates with Um|Diff, Sok, verr>=8, big p|ed:
    # check FT + q ≡ 0 mod p never holds
    print("=== non-smooth congruence ===")
    for m in range(13, 22):
        i, j, k = m - 3, m - 2, m - 1
        a = m + 1
        F = math.factorial(m - 3)
        n_big = 0
        n_cong_hold = 0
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
                                if V >= Vp or (Vp - V) % a != 0:
                                    continue
                                R1 = Di + Dj * Ui + Di * Ujp - m * mu
                                delta1 = (Vp - V) // a
                                if v2(R1) != v2(delta1) or R1 == 0:
                                    continue
                                er, e = sod(R1)
                                ed, _ = sod(delta1)
                                Diff = er - ed
                                if v2(Diff) < 8:
                                    continue
                                bigs = factor_big(ed, m - 3)
                                if not bigs:
                                    continue
                                if (F * mu * Vp) % (1 << (e + 1)) != 0:
                                    continue
                                S = (F * mu * Vp) // (1 << (e + 1))
                                for cm in range(0, min(m, 4) + 1):
                                    Um = U(a, cm, m)
                                    if Diff % Um != 0:
                                        continue
                                    q = Diff // Um
                                    n_big += 1
                                    p = bigs[0]
                                    # FT + q ≡ S + q mod p; need ≠ 0 for kill
                                    if (S + q) % p == 0:
                                        n_cong_hold += 1
                                        # Does full ed|(S+q)?
                                        if (S + q) % ed == 0:
                                            print(
                                                "FULL SEC CRITERION?",
                                                m,
                                                cm,
                                                p,
                                                ed,
                                                S + q,
                                            )
        print("m", m, "big-p Um|Diff configs", n_big, "S+q≡0 mod p", n_cong_hold)

    # Analytic identity check: S + q ≡ F*mu*V*inv2 + er*inv(Um) mod p
    # when ed≡0, Vp≡V, Diff≡er mod p
    print("\n=== prove S+q ≢ 0: use p|ed => ed≡0, Diff≡er ===")
    # Claim: F mu V / 2^{e+1} + er/Um ≢ 0 mod p
    # Multiply by Um 2^{e+1}: Um F mu V + er 2^{e+1} ≢ 0 mod p
    # If p nmid Um: F mu V Um + er 2^{e+1} ≢ 0
    # er = R1/2^e, so 2^e er = R1
    # Um F mu V + R1 2 ≢ 0 mod p ? times 2^e:
    # Need: Um F mu V + 2^{e+1} er ≢ 0 mod p


if __name__ == "__main__":
    main()

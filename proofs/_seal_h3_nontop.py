"""Find any non-top / non-consec H3 reversing secondary (zero-deep)."""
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


def Q_of(d, m, a):
    acc = 0
    for kk in range(m, 0, -1):
        acc = acc * U(a, d[kk], kk) + 1
    return acc


def scan(m_lo, m_hi, cap=None):
    hits = []
    for m in range(m_lo, m_hi + 1):
        a = m + 1
        for cm in range(0, (min(m, 4) if cap is None else min(m, cap)) + 1):
            for i in range(1, m - 2):
                for j in range(i + 1, m - 1):
                    for k in range(j + 1, m):
                        top_consec = (i, j, k) == (m - 3, m - 2, m - 1)
                        # digit caps for speed
                        bi = i if m <= 9 else min(i, 4)
                        bj = j if m <= 9 else min(j, 4)
                        bk = k if m <= 9 else min(k, 4)
                        Pi = (
                            U(a, cm, m)
                            * math.factorial(m)
                            // ((i + 1) * (j + 1) * (k + 1))
                        )
                        for ci in range(bi + 1):
                            for cip in range(bi + 1):
                                if ci == cip:
                                    continue
                                for cj in range(bj + 1):
                                    for cjp in range(bj + 1):
                                        if cj == cjp:
                                            continue
                                        for ck in range(bk + 1):
                                            for ckp in range(bk + 1):
                                                if ck == ckp:
                                                    continue
                                                dN = (
                                                    (ci - cip) * math.factorial(i)
                                                    + (cj - cjp) * math.factorial(j)
                                                    + (ck - ckp) * math.factorial(k)
                                                )
                                                if dN <= 0:
                                                    continue
                                                V = (
                                                    U(a, ci, i)
                                                    * U(a, cj, j)
                                                    * U(a, ck, k)
                                                )
                                                Vp = (
                                                    U(a, cip, i)
                                                    * U(a, cjp, j)
                                                    * U(a, ckp, k)
                                                )
                                                if V >= Vp:
                                                    continue
                                                d = [0] * (m + 1)
                                                dp = [0] * (m + 1)
                                                d[m] = dp[m] = cm
                                                d[i], dp[i] = ci, cip
                                                d[j], dp[j] = cj, cjp
                                                d[k], dp[k] = ck, ckp
                                                R = Q_of(d, m, a) - Q_of(dp, m, a) - 2 * m * dN
                                                if R % Pi != 0:
                                                    continue
                                                L = R // Pi
                                                if (dN * Vp + L) % (V - Vp) != 0:
                                                    continue
                                                N = sum(d[t] * math.factorial(t) for t in range(1, m + 1))
                                                Np = sum(
                                                    dp[t] * math.factorial(t) for t in range(1, m + 1)
                                                )
                                                Cs = (N * V - Np * Vp + L) // (V - Vp)
                                                hits.append(
                                                    dict(
                                                        m=m,
                                                        cm=cm,
                                                        ijk=(i, j, k),
                                                        dig=(ci, cj, ck),
                                                        digp=(cip, cjp, ckp),
                                                        Cs=Cs,
                                                        v=v2(Cs) if Cs else 999,
                                                        top=top_consec,
                                                        nontop=k <= m - 2,
                                                        consec=(j == i + 1 and k == j + 1),
                                                    )
                                                )
        print("m", m, "hits so far", len(hits))
    return hits


if __name__ == "__main__":
    hits = scan(5, 11)
    print("TOTAL", len(hits))
    print("top_consec", sum(1 for h in hits if h["top"]))
    print("nontop", sum(1 for h in hits if h["nontop"]))
    print("nonconsec", sum(1 for h in hits if not h["consec"]))
    print("pos", sum(1 for h in hits if h["Cs"] > 0))
    for h in hits:
        if not h["top"]:
            print("NON-TOP/NONSTD", h)

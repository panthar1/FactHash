"""H3 secondary: kill positive C* by v2 not in C8 set, using factorials."""
import math
import itertools


def U(a, c, k):
    return a * c + k + 1


def N_of(d, m):
    return sum(d[k] * math.factorial(k) for k in range(1, m + 1))


def Q_of(d, m, a):
    acc = 0
    for k in range(m, 0, -1):
        acc = acc * U(a, d[k], k) + 1
    return acc


def v2(n):
    if n == 0:
        return 999
    n = abs(n)
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


C8_V2 = {v2(B) + 8 * B for B in range(1, 40)}


def scan_all_h3_secondary(m_max=11, i_max=None):
    """All H3 zero-deep reversing secondary; report C* sign and v2."""
    hits = []
    for m in range(5, m_max + 1):
        a = m + 1
        im = min(m - 2, i_max) if i_max else m - 2
        for cm in range(0, min(m, 4) + 1):
            for i in range(1, im + 1):
                for j in range(i + 1, m):
                    for k in range(j + 1, m):
                        Pi = 1
                        S = {i, j, k}
                        for r in range(1, m + 1):
                            if r in S:
                                continue
                            Pi *= U(a, cm, m) if r == m else (r + 1)
                        for ci, cip in itertools.product(range(i + 1), repeat=2):
                            if ci == cip:
                                continue
                            for cj, cjp in itertools.product(range(j + 1), repeat=2):
                                if cj == cjp:
                                    continue
                                for ck, ckp in itertools.product(range(k + 1), repeat=2):
                                    if ck == ckp:
                                        continue
                                    d = [0] * (m + 1)
                                    dp = [0] * (m + 1)
                                    d[m] = dp[m] = cm
                                    d[i], dp[i] = ci, cip
                                    d[j], dp[j] = cj, cjp
                                    d[k], dp[k] = ck, ckp
                                    N, Np = N_of(d, m), N_of(dp, m)
                                    if N <= Np:
                                        continue
                                    V = U(a, ci, i) * U(a, cj, j) * U(a, ck, k)
                                    Vp = U(a, cip, i) * U(a, cjp, j) * U(a, ckp, k)
                                    if V >= Vp:
                                        continue
                                    Q, Qp = Q_of(d, m, a), Q_of(dp, m, a)
                                    R = (Q - Qp) - 2 * m * (N - Np)
                                    if Pi == 0 or R % Pi != 0:
                                        continue
                                    L = R // Pi
                                    if ((N - Np) * Vp + L) % (V - Vp) != 0:
                                        continue
                                    Cs = N + ((N - Np) * Vp + L) // (V - Vp)
                                    hits.append(
                                        dict(
                                            m=m,
                                            cm=cm,
                                            i=i,
                                            j=j,
                                            k=k,
                                            Cs=Cs,
                                            v2=v2(Cs) if Cs else 999,
                                            c8_v=v2(Cs) in C8_V2 if Cs > 0 else False,
                                            top=(k, j, i) == (m - 1, m - 2, m - 3),
                                        )
                                    )
    return hits


hits = scan_all_h3_secondary(10)
pos = [h for h in hits if h["Cs"] > 0]
neg = [h for h in hits if h["Cs"] < 0]
print(f"total {len(hits)}, pos {len(pos)}, neg {len(neg)}")
print(f"pos with C8 valuation: {sum(1 for h in pos if h['c8_v'])}")
print("pos details:")
for h in pos:
    print(h)
from collections import Counter
print("neg v2 sample:", Counter(h["v2"] for h in neg))

# Among pos, all have v2 < 8?
print("pos v2 values:", sorted(set(h["v2"] for h in pos)))
print("all pos v2 < 8?", all(h["v2"] < 8 for h in pos))

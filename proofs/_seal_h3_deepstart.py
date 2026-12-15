"""
H3 shared-deep start: Π_shared now includes nontrivial U_r = a c_r + r+1
for deep slots r < i. Factorial/subfactorial content still in N via r!.

Mirror Lemma 25: secondary ⇒ Π | (Q-Q'-2m ΔN), then C* = (NV-N'V'+L)/(V-V').
"""
import math
import itertools
from collections import Counter


def U(a, c, k):
    return a * c + k + 1


def v2(n):
    if n == 0:
        return 10**9
    n = abs(int(n))
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def N_of(d, m):
    return sum(d[k] * math.factorial(k) for k in range(1, m + 1))


def Q_of(d, m, a):
    acc = 0
    for k in range(m, 0, -1):
        acc = acc * U(a, d[k], k) + 1
    return acc


def P_of(d, m, a):
    P = 1
    for k in range(1, m + 1):
        P *= U(a, d[k], k)
    return P


def scan_shared_deep_top(m_max=10, deep_cap=2, cm_cap=2):
    """
    Top consecutive (m-3,m-2,m-1) with shared deep digits below i,
    each deep digit in 0..min(r, deep_cap).
    """
    hits = []
    for m in range(6, m_max + 1):
        a = m + 1
        i, j, k = m - 3, m - 2, m - 1
        deep_slots = list(range(1, i))
        # enumerate shared deep assignments
        deep_ranges = [range(0, min(r, deep_cap) + 1) for r in deep_slots]
        if not deep_slots:
            deep_asg = [()]
        else:
            deep_asg = list(itertools.product(*deep_ranges))
        for cm in range(0, min(m, cm_cap) + 1):
            for deep in deep_asg:
                deep_map = dict(zip(deep_slots, deep))
                # Π = product U_r for r not in {i,j,k}
                Pi = 1
                for r in range(1, m + 1):
                    if r in (i, j, k):
                        continue
                    if r == m:
                        Pi *= U(a, cm, m)
                    else:
                        Pi *= U(a, deep_map.get(r, 0), r)
                for ci, cip in itertools.product(range(i + 1), repeat=2):
                    if ci == cip:
                        continue
                    for cj, cjp in itertools.product(range(min(j, 4) + 1), repeat=2):
                        if cj == cjp:
                            continue
                        for ck, ckp in itertools.product(range(min(k, 4) + 1), repeat=2):
                            if ck == ckp:
                                continue
                            d = [0] * (m + 1)
                            dp = [0] * (m + 1)
                            d[m] = dp[m] = cm
                            for r, val in deep_map.items():
                                d[r] = dp[r] = val
                            d[i], dp[i] = ci, cip
                            d[j], dp[j] = cj, cjp
                            d[k], dp[k] = ck, ckp
                            N, Np = N_of(d, m), N_of(dp, m)
                            if N <= Np:
                                continue
                            P, Pp = P_of(d, m, a), P_of(dp, m, a)
                            if P >= Pp:
                                continue
                            Q, Qp = Q_of(d, m, a), Q_of(dp, m, a)
                            R = (Q - Qp) - 2 * m * (N - Np)
                            if R % Pi != 0:
                                continue
                            L = R // Pi
                            V = U(a, ci, i) * U(a, cj, j) * U(a, ck, k)
                            Vp = U(a, cip, i) * U(a, cjp, j) * U(a, ckp, k)
                            if (N - Np) * Vp + L == 0 and V == Vp:
                                continue
                            if V == Vp or ((N - Np) * Vp + L) % (V - Vp) != 0:
                                continue
                            Cs = (N * V - Np * Vp + L) // (V - Vp)
                            hits.append(
                                dict(
                                    m=m,
                                    cm=cm,
                                    deep=deep,
                                    dig=(ci, cj, ck),
                                    digp=(cip, cjp, ckp),
                                    Cs=Cs,
                                    vCs=v2(Cs),
                                    L=L,
                                    zero_deep=all(x == 0 for x in deep),
                                )
                            )
    return hits


hits = scan_shared_deep_top(9, deep_cap=2, cm_cap=2)
print(f"shared-deep top hits m≤9: {len(hits)}")
print("zero_deep subset:", sum(1 for h in hits if h["zero_deep"]))
print("nonzero deep:", sum(1 for h in hits if not h["zero_deep"]))
print("vCs:", Counter(h["vCs"] for h in hits))
print("signs:", Counter("+" if h["Cs"] > 0 else "-" for h in hits))
print("max vCs:", max((h["vCs"] for h in hits), default=None))
print("any>=8?", any(h["vCs"] >= 8 for h in hits))
nz = [h for h in hits if not h["zero_deep"]]
print(f"nonzero deep details ({len(nz)}):")
for h in nz[:30]:
    print(
        f"  m={h['m']} cm={h['cm']} deep={h['deep']} "
        f"{h['dig']}→{h['digp']} Cs={h['Cs']} vCs={h['vCs']}"
    )

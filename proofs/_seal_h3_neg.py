"""Prove C*<0 for H3 zero-deep secondary, or find positive counterexample."""
import math
import itertools
import random


def U(a, c, k):
    return a * c + k + 1


def N_of(d, m):
    return sum(d[k] * math.factorial(k) for k in range(1, m + 1))


def P_of(d, m, a):
    P = 1
    for k in range(1, m + 1):
        P *= U(a, d[k], k)
    return P


def Q_of(d, m, a):
    acc = 0
    for k in range(m, 0, -1):
        acc = acc * U(a, d[k], k) + 1
    return acc


def Cstar(N, Np, P, Pp, Q, Qp, m):
    den = P - Pp
    if den == 0:
        return None
    num = (N - Np) * (Pp - 2 * m) + (Q - Qp)
    if num % den != 0:
        return None
    return N + num // den


def random_scan(m_max=14, trials=50000):
    """Random H3 zero-deep pairs; collect secondary C*."""
    pos = []
    neg = []
    for _ in range(trials):
        m = random.randint(5, m_max)
        a = m + 1
        # pick 3 distinct slots
        slots = sorted(random.sample(range(1, m), 3))
        i, j, k = slots
        d = [0] * (m + 1)
        dp = [0] * (m + 1)
        for s in (i, j, k):
            d[s] = random.randint(0, s)
            dp[s] = random.randint(0, s)
            while dp[s] == d[s]:
                dp[s] = random.randint(0, s)
        # optional cm
        if random.random() < 0.3:
            cm = random.randint(0, m)
            d[m] = dp[m] = cm
        N, Np = N_of(d, m), N_of(dp, m)
        if N == Np:
            continue
        # orient N > Np
        if N < Np:
            d, dp = dp, d
            N, Np = Np, N
        P, Pp = P_of(d, m, a), P_of(dp, m, a)
        Q, Qp = Q_of(d, m, a), Q_of(dp, m, a)
        Cs = Cstar(N, Np, P, Pp, Q, Qp, m)
        if Cs is None:
            continue
        rec = (m, i, j, k, Cs, N, Np, P > Pp)
        if Cs > 0:
            pos.append(rec)
        else:
            neg.append(rec)
    return pos, neg


pos, neg = random_scan(16, 80000)
print("secondary pos:", len(pos), "neg:", len(neg))
print("pos sample:", pos[:10])
print("neg sample:", neg[:5])

# Also: with product reversal (N>Np but P<Pp) — needed for collision strip
pos_rev = [x for x in pos if not x[7]]
print("pos with P<Pp (reversing):", len(pos_rev))
print("rev sample:", pos_rev[:10])

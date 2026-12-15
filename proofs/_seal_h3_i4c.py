"""H3 i≤4: require product reversal first; census secondary C* sign."""
import math
import itertools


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


def scan(m_lo, m_hi, i_max=4):
    hits = []
    for m in range(m_lo, m_hi + 1):
        a = m + 1
        for i in range(1, min(i_max, m - 2) + 1):
            for j in range(i + 1, m):
                for k in range(j + 1, m):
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
                                d[i], dp[i] = ci, cip
                                d[j], dp[j] = cj, cjp
                                d[k], dp[k] = ck, ckp
                                N, Np = N_of(d, m), N_of(dp, m)
                                if N <= Np:
                                    continue
                                P, Pp = P_of(d, m, a), P_of(dp, m, a)
                                if (N - Np) * (P - Pp) >= 0:
                                    continue  # need reversal
                                Q, Qp = Q_of(d, m, a), Q_of(dp, m, a)
                                Cs = Cstar(N, Np, P, Pp, Q, Qp, m)
                                if Cs is None:
                                    continue
                                hits.append((m, i, j, k, Cs, N, Np, P, Pp))
    return hits


for hi in (7, 8, 9):
    h = scan(5, hi)
    pos = [x for x in h if x[4] > 0]
    neg = [x for x in h if x[4] < 0]
    print(f"m<= {hi}: secondary reversing {len(h)}, pos {len(pos)}, neg {len(neg)}")
    if pos:
        print("  POS!", pos[:5])
    if neg:
        print("  neg sample", neg[:3])

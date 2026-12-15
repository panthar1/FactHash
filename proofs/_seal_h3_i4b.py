"""Fuller H3 i≤4 zero-deep secondary census for small m."""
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


def affine_Cstar(N, Np, P, Pp, Q, Qp, m):
    den = P - Pp
    if den == 0:
        return None
    num = (N - Np) * (Pp - 2 * m) + (Q - Qp)
    if num % den != 0:
        return None
    return N + num // den


def is_c8(C, Bmax=12):
    if C <= 0:
        return False
    for B in range(1, Bmax + 1):
        if C == B * (256**B):
            return True
    return False


def scan(m_max=7):
    hits = []
    for m in range(5, m_max + 1):
        a = m + 1
        for i in range(1, min(4, m - 2) + 1):
            for j in range(i + 1, m):
                for k in range(j + 1, m):
                    # full digit ranges at i,j,k; rest zero; cm=0
                    for ci, cip in itertools.product(range(i + 1), repeat=2):
                        if ci == cip:
                            continue
                        for cj, cjp in itertools.product(range(j + 1), repeat=2):
                            if cj == cjp:
                                continue
                            for ck, ckp in itertools.product(range(k + 1), repeat=2):
                                if ck == ckp:
                                    continue
                                # orientation: N > Np to halve
                                d = [0] * (m + 1)
                                dp = [0] * (m + 1)
                                d[i], dp[i] = ci, cip
                                d[j], dp[j] = cj, cjp
                                d[k], dp[k] = ck, ckp
                                N, Np = N_of(d, m), N_of(dp, m)
                                if N <= Np:
                                    continue
                                P, Pp = P_of(d, m, a), P_of(dp, m, a)
                                Q, Qp = Q_of(d, m, a), Q_of(dp, m, a)
                                Cs = affine_Cstar(N, Np, P, Pp, Q, Qp, m)
                                if Cs is None:
                                    continue
                                T = math.factorial(i)
                                hits.append(
                                    (m, i, j, k, ci, cip, cj, cjp, ck, ckp, Cs, T, Cs % T == 0, is_c8(Cs))
                                )
    return hits


h = scan(7)
print("secondary hits m<=7:", len(h))
print("T|C*:", sum(1 for x in h if x[12]))
print("C8:", sum(1 for x in h if x[13]))
print("positive:", sum(1 for x in h if x[10] > 0))
print("negative:", sum(1 for x in h if x[10] < 0))
pos = [x for x in h if x[10] > 0]
print("pos sample:", pos[:12])
if pos:
    print("min pos C*:", min(x[10] for x in pos))
    print("max pos C*:", max(x[10] for x in pos))

# Extend m=8 for i<=2 only (smaller)
h8 = scan(8)
# filter m==8
h8 = [x for x in h8 if x[0] == 8]
print("\nm=8 secondary:", len(h8), "pos:", sum(1 for x in h8 if x[10] > 0), "C8:", sum(1 for x in h8 if x[13]))

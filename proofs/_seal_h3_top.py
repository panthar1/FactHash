"""
Top-triple H3 (slots m-1,m-2,m-3): secondary census + sign + reduced form.

Secondary ⇔ (V-V') | ((N-N')V' + L), L=(Q-Q'-2m(N-N'))/Π
C*<0 ⇔ NV - N'V' + L > 0
Π = (m-3)! * U_m
"""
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


def scan_top(m_lo, m_hi, cm_max=2):
    hits = []
    for m in range(m_lo, m_hi + 1):
        a = m + 1
        i, j, k = m - 3, m - 2, m - 1
        if i < 1:
            continue
        for cm in range(0, min(cm_max, m) + 1):
            Pi = math.factorial(m - 3) * U(a, cm, m) if m >= 3 else 1
            # verify Pi formula
            Pi2 = 1
            S = {i, j, k}
            for r in range(1, m + 1):
                if r in S:
                    continue
                Pi2 *= U(a, cm, m) if r == m else (r + 1)
            assert Pi == Pi2, (m, cm, Pi, Pi2)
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
                            continue  # need P<P' i.e. V<Vp
                        Q, Qp = Q_of(d, m, a), Q_of(dp, m, a)
                        R = (Q - Qp) - 2 * m * (N - Np)
                        if R % Pi != 0:
                            continue
                        L = R // Pi
                        # reduced secondary: (V-V') | ((N-N')V' + L)
                        if ((N - Np) * Vp + L) % (V - Vp) != 0:
                            continue
                        Cs = N + ((N - Np) * Vp + L) // (V - Vp)
                        # Note: C* = N + ((N-N')V'+L)/(V-V')
                        # Under V<V', den_red = V-V'<0; check matches full formula
                        sign = N * V - Np * Vp + L
                        hits.append(
                            dict(
                                m=m,
                                cm=cm,
                                dig=(ci, cj, ck),
                                digp=(cip, cjp, ckp),
                                L=L,
                                sign=sign,
                                Cs=Cs,
                                N=N,
                                Np=Np,
                                V=V,
                                Vp=Vp,
                            )
                        )
    return hits


# Fix modulo check - in Python (-3)%5 = 2, so !=0 works for divisibility if we use %
# Actually x % m == 0 works for negative x in Python. Good.

hits = scan_top(5, 10, cm_max=3)
print("top-triple secondary hits:", len(hits))
for h in hits:
    print(h)
print("all C*<0?", all(h["Cs"] < 0 for h in hits))
print("all sign>0?", all(h["sign"] > 0 for h in hits))

# Closed form for L on top-triple?
# From hits: L=-112 for m=6, L=-64 for m=7
print("\nL values:", sorted(set(h["L"] for h in hits)))

# Try L = -something with factorials
# m=6: 112 = 16*7 = 2^4 * 7 = 2^4 * (m+1)
# m=7: 64 = 2^6
# Not obvious. Digits matter for L.

# Symbolic: for top-triple, express Q in terms of U_i,U_j,U_k,U_m and A=(m-3)!

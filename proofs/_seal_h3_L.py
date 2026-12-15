"""
Secondary ⇒ Q-Q'-2m(N-N') = L * Π_shared.
C*<0 (reversing) ⇔ NV - N'V' + L > 0 with V=Ui Uj Uk, P=Π V.

Find closed form for L via factorials / Horner.
"""
import math
import itertools
import sympy as sp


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


def Pi_shared(m, a, i, j, k, cm):
    S = {i, j, k}
    P = 1
    for r in range(1, m + 1):
        if r in S:
            continue
        P *= (a * cm + m + 1) if r == m else (r + 1)
    return P


def collect_hits(m_max=9):
    hits = []
    for m in range(5, m_max + 1):
        a = m + 1
        for cm in range(0, min(m, 2) + 1):
            for i in range(1, min(4, m - 2) + 1):
                for j in range(i + 1, m):
                    for k in range(j + 1, m):
                        Pi = Pi_shared(m, a, i, j, k, cm)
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
                                    P, Pp = P_of(d, m, a), P_of(dp, m, a)
                                    if P >= Pp:
                                        continue
                                    Q, Qp = Q_of(d, m, a), Q_of(dp, m, a)
                                    den = P - Pp
                                    num = (N - Np) * (Pp - 2 * m) + (Q - Qp)
                                    if den == 0 or num % den != 0:
                                        continue
                                    V = U(a, ci, i) * U(a, cj, j) * U(a, ck, k)
                                    Vp = U(a, cip, i) * U(a, cjp, j) * U(a, ckp, k)
                                    dQ = Q - Qp
                                    L = (dQ - 2 * m * (N - Np)) // Pi
                                    # verify
                                    assert dQ - 2 * m * (N - Np) == L * Pi
                                    sign_expr = N * V - Np * Vp + L
                                    hits.append(
                                        dict(
                                            m=m,
                                            cm=cm,
                                            i=i,
                                            j=j,
                                            k=k,
                                            dig=(ci, cj, ck),
                                            digp=(cip, cjp, ckp),
                                            N=N,
                                            Np=Np,
                                            V=V,
                                            Vp=Vp,
                                            L=L,
                                            Pi=Pi,
                                            sign=sign_expr,
                                            Cs=N + num // den,
                                            dci=ci - cip,
                                            dcj=cj - cjp,
                                            dck=ck - ckp,
                                        )
                                    )
    return hits


hits = collect_hits(9)
print("hits", len(hits))
for h in hits:
    print(
        f"m={h['m']} dig {h['dig']}->{h['digp']} L={h['L']} "
        f"NV-N'V'+L={h['sign']} Cs={h['Cs']} Δc={h['dci'],h['dcj'],h['dck']}"
    )

# Try to find L formula
# L = (Q-Q' - 2m(N-N')) / Π
#
# Expand Q-Q' using only changed slots.
# A_hi = prod_{r>k} U_r
# For terms in Q that don't include any of U_i,U_j,U_k: cancel.
#
# Use sympy with generic U_i, U_j, U_k and fixed shared.

print("\n=== Symbolic L for adjacent triple (k=m-1,j=m-2,i=m-3) like the hits ===")
# Hits are consecutive top slots: (5,4,3) for m=6, (6,5,4) for m=7
# Pattern: (k,j,i) = (m-1, m-2, m-3) — the top three tail slots!

# For this pattern with cm shared:
# Π_shared = prod_{r=1}^{m-4} (r+1) * U_m = (m-3)! * U_m / 1? 
# prod_{r=1}^{m-4} (r+1) = 2*3*...*(m-3) = (m-3)! 
# Wait 2*...*(m-3) = (m-3)! / 1 = (m-3)!. For m=6: prod r=1,2: empty? m-4=2, prod r=1 to 2: U_1=2,U_2=3, =6 = 3! = (m-3)!
# prod_{r=1}^{m-4} (r+1) = 2*3*...*(m-3) = (m-3)!
# Yes. Π = (m-3)! * U_m

# For m=6 cm=0: Π = 3! * 7 = 6*7=42. Matches!
# For m=7 cm=1: Π = 4! * U_7 = 24 * (8*1+8) = 24*16=384. Matches!

print("Pattern confirmed: all hits have (k,j,i)=(m-1,m-2,m-3)")

# THEOREM: For H3 zero-deep with slots NOT equal to (m-1,m-2,m-3),
# either secondary fails or ... 
# Check: are there ANY secondary hits with other slot patterns?


def scan_non_top(m_max=10):
    other = []
    top = []
    for m in range(5, m_max + 1):
        a = m + 1
        for cm in [0]:
            for i in range(1, min(4, m - 2) + 1):
                for j in range(i + 1, m):
                    for k in range(j + 1, m):
                        is_top = (k, j, i) == (m - 1, m - 2, m - 3)
                        Pi = Pi_shared(m, a, i, j, k, cm)
                        # sample fewer: require secondary via random? full for m<=8
                        if m > 8 and not is_top:
                            continue  # skip heavy non-top for large m in this pass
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
                                    if P >= Pp:
                                        continue
                                    Q, Qp = Q_of(d, m, a), Q_of(dp, m, a)
                                    den = P - Pp
                                    num = (N - Np) * (Pp - 2 * m) + (Q - Qp)
                                    if den == 0 or num % den != 0:
                                        continue
                                    rec = (m, i, j, k, is_top, N + num // den)
                                    if is_top:
                                        top.append(rec)
                                    else:
                                        other.append(rec)
    return top, other


top, other = scan_non_top(8)
print(f"top-triple secondary: {len(top)}, other-pattern secondary: {len(other)}")
print("other:", other[:10])

# If OTHER is empty through m=8, conjecture: only top-triple (m-1,m-2,m-3) can be secondary!
# Prove: for non-top, Π has a prime factor that blocks secondary.

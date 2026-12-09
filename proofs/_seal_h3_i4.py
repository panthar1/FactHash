"""H3 residual i≤4: enumerate affine C* and test C8 / T|C* / secondary."""
import math
import itertools


def v2(n):
    if n == 0:
        return 999
    n = abs(int(n))
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def odd_part(n):
    n = abs(int(n))
    while n % 2 == 0:
        n //= 2
    return n


def is_c8(C, Bmax=20):
    if C <= 0:
        return False
    for B in range(1, Bmax + 1):
        if C == B * (256**B):
            return True
    return False


def U(a, c, k):
    return a * c + k + 1


def build_lists(m, a, slots, digits, digits_p, cm):
    """digits/digits_p map slot->c; cm shared top."""
    d = [0] * (m + 1)
    dp = [0] * (m + 1)
    d[m] = dp[m] = cm
    for k in range(1, m):
        if k in digits:
            d[k] = digits[k]
            dp[k] = digits_p[k]
        else:
            d[k] = dp[k] = 0  # zero elsewhere for zero-deep scan
    return d, dp


def N_of(d, m):
    """Factoradic value with digits d[1..m], d[k] in 0..k."""
    N = 0
    for k in range(m, 0, -1):
        N = N * (k + 1) + d[k]  # wrong order?
    # Standard: N = sum d[k] * k!
    N = 0
    fact = 1
    for k in range(1, m + 1):
        # k! for coefficient of d[k]? Factoradic: N = sum c_k * k! with c_k <= k
        # Actually c_k is coeff of k!, with 0 <= c_k <= k
        pass
    # Recompute properly
    N = 0
    for k in range(1, m + 1):
        N += d[k] * math.factorial(k)
    return N


def P_of(d, m, a):
    P = 1
    for k in range(1, m + 1):
        P *= U(a, d[k], k)
    return P


def Q_of(d, m, a):
    """Horner Q used in FactHash — match Thm forms.
    Q = (...((0)*U_m + 1)*U_{m-1} + 1)*... roughly.
    From code: coeMult = (coeMult * UniqueVal) + 1
    Starting from highest."""
    # Match FactHash __find_coe_hex_string loop direction
    # Typically: start 1, for k from m down to 1: acc = acc * U_k + 1
    acc = 0
    for k in range(m, 0, -1):
        acc = acc * U(a, d[k], k) + 1
    return acc


def affine_Cstar(N, Np, P, Pp, Q, Qp, m):
    """C* = N + ((N-Np)*(Pp-2m) + (Q-Qp)) / (P-Pp) when divides."""
    den = P - Pp
    if den == 0:
        return None
    num = (N - Np) * (Pp - 2 * m) + (Q - Qp)
    if num % den != 0:
        return None
    return N + num // den


def scan_i4(m_max=10, cm=0):
    """Zero-deep H3 with i<=4: check secondary + C*."""
    hits = []
    c8_hits = []
    for m in range(5, m_max + 1):
        a = m + 1
        # Choose i<=4, j, k with 1<=i<j<k<=m-1
        for i in range(1, min(4, m - 1) + 1):
            for j in range(i + 1, m):
                for k in range(j + 1, m):
                    # Digit ranges: c_r in 0..r
                    for ci, ci_p in itertools.product(range(i + 1), repeat=2):
                        if ci == ci_p:
                            continue
                        for cj, cj_p in itertools.product(range(j + 1), repeat=2):
                            if cj == cj_p:
                                continue
                            for ck, ck_p in itertools.product(range(k + 1), repeat=2):
                                if ck == ck_p:
                                    continue
                                # orientation: optional skip half
                                digits = {i: ci, j: cj, k: ck}
                                digits_p = {i: ci_p, j: cj_p, k: ck_p}
                                d, dp = build_lists(m, a, (k, j, i), digits, digits_p, cm)
                                # Ensure Hamming-3
                                diff = sum(1 for t in range(1, m + 1) if d[t] != dp[t])
                                if diff != 3:
                                    continue
                                N = N_of(d, m)
                                Np = N_of(dp, m)
                                if N == Np:
                                    continue
                                P = P_of(d, m, a)
                                Pp = P_of(dp, m, a)
                                Q = Q_of(d, m, a)
                                Qp = Q_of(dp, m, a)
                                Cs = affine_Cstar(N, Np, P, Pp, Q, Qp, m)
                                if Cs is None:
                                    continue
                                T = math.factorial(i)
                                hits.append(
                                    dict(
                                        m=m,
                                        i=i,
                                        j=j,
                                        k=k,
                                        Cs=Cs,
                                        T=T,
                                        Tdiv=Cs % T == 0 if Cs else False,
                                        c8=is_c8(Cs) if Cs and Cs > 0 else False,
                                        v2=v2(Cs) if Cs else None,
                                    )
                                )
                                if Cs and is_c8(Cs):
                                    c8_hits.append(hits[-1])
    return hits, c8_hits


# Smaller scan first: fix gaps and smaller ranges
def scan_i4_fast(m_max=8):
    hits = []
    for m in range(5, m_max + 1):
        a = m + 1
        for i in range(1, min(4, m - 2) + 1):
            for j in range(i + 1, m):
                for k in range(j + 1, m):
                    # Sample: only differ by ±1 at each slot to reduce
                    for sci, scj, sck in itertools.product([-1, 1], repeat=3):
                        # base all mid
                        ci0 = i // 2
                        cj0 = j // 2
                        ck0 = k // 2
                        ci, cip = ci0, ci0 + sci
                        cj, cjp = cj0, cj0 + scj
                        ck, ckp = ck0, ck0 + sck
                        if not (0 <= cip <= i and 0 <= cjp <= j and 0 <= ckp <= k):
                            continue
                        if not (0 <= ci <= i and 0 <= cj <= j and 0 <= ck <= k):
                            continue
                        d = [0] * (m + 1)
                        dp = [0] * (m + 1)
                        d[i], dp[i] = ci, cip
                        d[j], dp[j] = cj, cjp
                        d[k], dp[k] = ck, ckp
                        N, Np = N_of(d, m), N_of(dp, m)
                        P, Pp = P_of(d, m, a), P_of(dp, m, a)
                        Q, Qp = Q_of(d, m, a), Q_of(dp, m, a)
                        Cs = affine_Cstar(N, Np, P, Pp, Q, Qp, m)
                        if Cs is None:
                            continue
                        T = math.factorial(i)
                        hits.append((m, i, j, k, Cs, T, Cs % T == 0, is_c8(Cs) if Cs > 0 else False))
    return hits


h = scan_i4_fast(9)
print("fast hits (secondary ok):", len(h))
print("T|C*:", sum(1 for x in h if x[6]))
print("C8:", sum(1 for x in h if x[7]))
print("sample:", h[:15])
print("positive C* sample:", [x for x in h if x[4] > 0][:10])
print("min positive C*:", min((x[4] for x in h if x[4] > 0), default=None))

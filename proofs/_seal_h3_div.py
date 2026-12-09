"""
Derive: for H3 zero-deep, secondary ⇒ Π_shared divides a small factorial quantity.
Then kill by primes in (k, m] for m large; residual finite → C*<0.
"""
import math
import itertools
from collections import Counter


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


def check_div(m_max=10):
    rows = []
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
                                    dN = N - Np
                                    dQ = Q - Qp
                                    rows.append(
                                        dict(
                                            m=m,
                                            cm=cm,
                                            i=i,
                                            j=j,
                                            k=k,
                                            Pi=Pi,
                                            dN=dN,
                                            dQ=dQ,
                                            num=num,
                                            Pi_dN=dN % Pi == 0,
                                            Pi_num=num % Pi == 0,
                                            Pi_dQ=dQ % Pi == 0,
                                            Cs=N + num // den,
                                        )
                                    )
    return rows


rows = check_div(9)
print("hits", len(rows))
for r in rows:
    print(
        f"m={r['m']} cm={r['cm']} slots=({r['k']},{r['j']},{r['i']}) Pi={r['Pi']} dN={r['dN']} "
        f"Pi|dN={r['Pi_dN']} Pi|dQ={r['Pi_dQ']} Pi|num={r['Pi_num']} Cs={r['Cs']}"
    )

# Structural lemma attempt:
# Q = sum_{t=1}^m prod_{r=t+1}^m U_r
# Split terms that include none/{some} of the changed slots.
#
# Terms where the product starts AFTER k (t >= k): prod uses only slots >k,
# which are all shared (unchanged). These terms IDENTICAL in Q and Q'.
# So they cancel in Q-Q'.
#
# Terms with t < k may include changed U_k, U_j, U_i.
#
# Write Q - Q' = Π_{>k} * (stuff with changes) where Π_{>k} = prod_{r=k+1}^m U_r
# is part of Π_shared (when i,j,k are the only changes).
#
# Π_shared = (prod_{r<i} (r+1)) * (prod_{i<r<j} (r+1)) * (prod_{j<r<k} (r+1)) * (prod_{r>k} U_r)
#          =: A_lo * A_mid1 * A_mid2 * A_hi
#
# Q-Q' is divisible by A_hi = prod_{r>k} U_r.
# Is it divisible by full Π_shared? Not always — only A_hi for sure.


def factor_Q_diff(m, a, i, j, k, d, dp):
    """Compute gcd of (Q-Q') with pieces of Π_shared."""
    Q = Q_of(d, m, a)
    Qp = Q_of(dp, m, a)
    dQ = Q - Qp
    A_hi = 1
    for r in range(k + 1, m + 1):
        A_hi *= U(a, d[r], r)  # shared, same in d and dp
    A_lo = math.factorial(i)  # prod_{r=1}^{i-1} (r+1) = i! / 1 = i!? 
    # prod_{r=1}^{i-1} (r+1) = 2*3*...*i = i!
    A_lo = math.factorial(i) if i >= 1 else 1
    # Actually 2*...*i = i!/1 = i!; for i=1, prod empty = 1, and 1!=1. For i=2, prod=2, 2!=2. For i=3, 2*3=6=3!. OK.
    return dQ, A_hi, A_lo, dQ % A_hi == 0, (dQ % A_lo == 0 if A_lo else True)


print("\n=== Q-Q' divisible by A_hi? ===")
for r in rows:
    m, i, j, k, cm = r["m"], r["i"], r["j"], r["k"], r["cm"]
    a = m + 1
    # need digits — re-find from Cs match (unique enough)
    # just compute A_hi from cm
    A_hi = 1
    for rr in range(k + 1, m):
        A_hi *= rr + 1
    if m not in (i, j, k):
        A_hi *= a * cm + m + 1
    print(f"m={m} k={k} A_hi={A_hi} dQ={r['dQ']} A_hi|dQ={r['dQ']%A_hi==0}")

# BETTER THEOREM from H2 packaging style:
# num = (N-N')(P'-2m) + (Q-Q')
# P' = Π_shared * U'_i U'_j U'_k
# den = Π_shared * dU
#
# num / Π_shared = (N-N')(U'_i U'_j U'_k * Π? wait P'/Π = U'i U'j U'k) * something
#
# P' = Π * V' where V' = U'i U'j U'k
# P = Π * V
# den = Π(V - V')
# num = (N-N')(Π V' - 2m) + (Q-Q')
#
# For Π|num: need (N-N')(Π V' - 2m) + (Q-Q') ≡ 0 (mod Π)
# ≡ (N-N')(-2m) + (Q-Q') ≡ 0 (mod Π)
# since Π V' ≡ 0 (mod Π)
#
# So: Q - Q' - 2m(N-N') ≡ 0 (mod Π)
# I.e. Π | (Q - Q' - 2m(N-N'))
#
# And φ(N)-φ(N') = NP+Q - N'P' - Q' - 2m(N-N') = ...
# Wait we need φ(N)>φ(N') separately.
#
# KEY LEMMA: Secondary ⇒ Π_shared | (Q - Q' - 2m(N-N'))
# Also from ≡ : Q-Q' ≡ 2m(N-N') (mod Π)

print("\n=== KEY: Π | (Q-Q' - 2m(N-N')) on secondary? ===")
for r in rows:
    rem = (r["dQ"] - 2 * r["m"] * r["dN"]) % r["Pi"]
    print(f"m={r['m']} rem={rem} (should be 0)")

# Combined with Q-Q' ≡ 2m(N-N') (mod Π),
# look at size: |Q-Q'| < P + P' ≤ 2 Π V_max
# |2m(N-N')| ≤ 2m * (i*i!+j*j!+k*k!) 
#
# Write Q-Q' - 2m(N-N') = L * Π
# |L * Π| = |Q-Q'-2m dN| ≤ |Q-Q'| + 2m|dN| < 2 Π Vmax + 2m max_dN
# |L| < 2 Vmax + 2m max_dN / Π
#
# For large m, Π ~ m!/O(m^3), so 2m max_dN / Π → 0 if max_dN = O((m-1)!)
# max_dN ≤ k*k! ≤ (m-1)*(m-1)! = m! - (m-1)! wait (m-1)*(m-1)! = (m-1)! * (m-1) = m! * (m-1)/m = m!(1-1/m)
# Π = (m+1)! / ((i+1)(j+1)(k+1)) = (m+1) m! / O(m^3)
# 2m max_dN / Π ≤ 2m * m! / ((m+1) m! / O(m^3)) = 2m O(m^3) / (m+1) = O(m^4)
# Still large! Not vanishing.
#
# But if k ≤ m-2, max_dN ≤ (m-2)! *O(m), Π ~ m!/m^3, ratio → 0.
# So when k ≤ m-2, |L| < 2 Vmax for large m, and L must be exact.

print("\n=== When k≤m-2, size forces L small ===")
for m in range(8, 20):
    for i in range(1, 5):
        for j in range(i + 1, m - 1):
            k = m - 2  # max under k≤m-2
            if k <= j:
                continue
            Pi = math.factorial(m + 1) // ((i + 1) * (j + 1) * (k + 1))
            max_dN = i * math.factorial(i) + j * math.factorial(j) + k * math.factorial(k)
            Vmax = ((m + 2) * i + 1) * ((m + 2) * j + 1) * ((m + 2) * k + 1)
            bound = 2 * Vmax + 2 * m * max_dN / Pi
            print(f"m={m} i={i} j={j} k={k} |L|bound≈{bound:.2f} Vmax={Vmax} 2m dN/Pi={2*m*max_dN/Pi:.4f}")
            break
        break

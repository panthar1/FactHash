"""
H3 zero-deep secondary via factorial packaging.

P - P' = Π_shared * (U_i U_j U_k - U'_i U'_j U'_k)
N - N' = Δc_i * i! + Δc_j * j! + Δc_k * k!   (+ 0 for shared cm)

Π_shared = prod_{r ∉ {i,j,k}} U_r
With zero deep and c_m shared (=0 or c):
  For r not in S={i,j,k} and r < m: U_r = r+1
  U_m = a c_m + m + 1

Π_shared = U_m * (m! / (i! ? no)
prod_{r=1}^m (r+1) = (m+1)!
Π_shared = (m+1)! / ((i+1)(j+1)(k+1)) * (U_m/(m+1))
         = m! * (m+1) / ((i+1)(j+1)(k+1)) * (U_m/(m+1))
         = m! / ((i+1)(j+1)(k+1)) * U_m

When c_m=0: U_m=m+1, Π_shared = m! * (m+1) / ((i+1)(j+1)(k+1)) = (m+1)! / ((i+1)(j+1)(k+1))

Secondary: Π_shared * ΔU | (N-N')(P'-2m) + (Q-Q')

Often Π_shared is huge (factorial), so must divide a combination that also has factorial content.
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
    """Product of U_r for r not in {i,j,k}."""
    S = {i, j, k}
    P = 1
    for r in range(1, m + 1):
        if r in S:
            continue
        if r == m:
            P *= U(a, cm, m)
        else:
            P *= r + 1  # c_r=0
    return P


def analyze_hits():
    """On known secondary hits, factor P-P' and check Π_shared."""
    hits = [
        # m, cm, i,j,k, (ci,cj,ck), (cip,cjp,ckp)
        (6, 0, 3, 4, 5, (0, 3, 2), (1, 4, 0)),
        (6, 0, 3, 4, 5, (1, 0, 2), (2, 1, 0)),
        (7, 1, 4, 5, 6, None, None),  # need to find digits
    ]
    # Find m=7 hit digits
    m, a, cm = 7, 8, 1
    found = []
    for i, j, k in [(4, 5, 6)]:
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
                    if (N - Np) * (P - Pp) >= 0:
                        continue
                    Q, Qp = Q_of(d, m, a), Q_of(dp, m, a)
                    den = P - Pp
                    num = (N - Np) * (Pp - 2 * m) + (Q - Qp)
                    if num % den == 0:
                        Cs = N + num // den
                        found.append((ci, cip, cj, cjp, ck, ckp, Cs, N, Np, P, Pp))
    print("m=7 hits:", found)

    for m, cm, i, j, k, dig, digp in hits[:2]:
        a = m + 1
        ci, cj, ck = dig
        cip, cjp, ckp = digp
        d = [0] * (m + 1)
        dp = [0] * (m + 1)
        d[m] = dp[m] = cm
        d[i], dp[i] = ci, cip
        d[j], dp[j] = cj, cjp
        d[k], dp[k] = ck, ckp
        N, Np = N_of(d, m), N_of(dp, m)
        P, Pp = P_of(d, m, a), P_of(dp, m, a)
        Pi = Pi_shared(m, a, i, j, k, cm)
        dU = U(a, ci, i) * U(a, cj, j) * U(a, ck, k) - U(a, cip, i) * U(a, cjp, j) * U(a, ckp, k)
        print(f"\nm={m} digits {dig}->{digp}")
        print(f"  P-P'={P-Pp}, Pi_shared={Pi}, dU={dU}, Pi*dU={Pi*dU}")
        print(f"  match:", Pi * dU == P - Pp)
        print(f"  N-N'={N-Np}")
        print(f"  i!,j!,k! = {math.factorial(i)},{math.factorial(j)},{math.factorial(k)}")
        # gcd of Pi_shared with N-N'
        g = math.gcd(abs(Pi), abs(N - Np))
        print(f"  gcd(Pi, N-N')={g}, Pi/g={Pi//g}")


analyze_hits()

# THEOREM SKETCH:
# Secondary ⇒ Π_shared | something involving (N-N') and Q-diff.
# Q-Q' is divisible by... ?

# Expand Q-Q' for three-slot change.
# Q = sum_{s=2}^{m+1} π_s with π_s = prod_{r=s}^m U_r
# When changing U_i, U_j, U_k, the π_s that include those factors change.

print("\n=== Secondary obstruction: Π_shared size vs numerator ===")
# |num| = |(N-N')(P'-2m)+(Q-Q')| ≤ |N-N'|(|P'|+2m) + |Q|+|Q'|
# < |N-N'|(|P'|+2m) + P + P'   (since Q<P)
# For Π_shared | den wait den = P-P' = Π_shared * dU
# Secondary always means den|num, so |den| ≤ |num| unless num=0
# |Π_shared * dU| ≤ |num|

# |dU| ≥ 1 when digits differ
# Π_shared = (m+1)! / ((i+1)(j+1)(k+1)) * U_m/(m+1) roughly ~ m! / O(m^3)

# |N-N'| ≤ i*i! + j*j! + k*k! + 0 ≤ (i+1)! + (j+1)! + (k+1)! 
# Actually |Δc_s| ≤ s, so |N-N'| ≤ sum s * s! = sum (s+1-1)s! = sum ((s+1)! - s!) 
# ≤ (k+1)! 


def size_obstruction(m_max=20):
    """When is |Π_shared| > max possible |num|/|dU|_min?"""
    results = []
    for m in range(5, m_max + 1):
        a = m + 1
        for i in range(1, min(4, m - 2) + 1):
            for j in range(i + 1, m):
                for k in range(j + 1, m):
                    # c_m=0: Pi = (m+1)! / ((i+1)(j+1)(k+1))
                    Pi = math.factorial(m + 1) // ((i + 1) * (j + 1) * (k + 1))
                    # max |N-N'|
                    max_dN = i * math.factorial(i) + j * math.factorial(j) + k * math.factorial(k)
                    # max P' < (a*m + m + 1)^m rough; better: each U ≤ a*r + r + 1 = (a+1)r + 1 ≤ (m+2)m
                    # P_max = prod_{r=1}^m (a*r + r + 1) = prod ((a+1)r + 1)
                    Pmax = 1
                    for r in range(1, m + 1):
                        Pmax *= (a + 1) * r + 1
                    # |num| ≤ max_dN * (Pmax + 2m) + 2*Pmax
                    max_num = max_dN * (Pmax + 2 * m) + 2 * Pmax
                    # Need |Pi * dU| ≤ max_num for secondary possible; |dU| can be large too
                    # Min |dU| for some digit change: at least 1
                    # If Pi > max_num, impossible!
                    # But dU can be 1 while Pi is huge — then impossible when Pi > max_num
                    impossible_dU1 = Pi > max_num
                    results.append((m, i, j, k, Pi, max_num, impossible_dU1, Pi / max_num if max_num else 0))
    return results


# The Pmax bound is too loose (exponential). Use better:
# For zero-deep, P = Π_shared * U_i U_j U_k ≤ Π_shared * U_i_max * U_j_max * U_k_max
# U_s_max = a*s + s + 1 = (a+1)s + 1


def size_obstruction_tight(m_max=25):
    rows = []
    for m in range(5, m_max + 1):
        a = m + 1
        for i in range(1, min(4, m - 2) + 1):
            for j in range(i + 1, m):
                for k in range(j + 1, m):
                    Pi = math.factorial(m + 1) // ((i + 1) * (j + 1) * (k + 1))  # cm=0
                    Ui_max = (a + 1) * i + 1
                    Uj_max = (a + 1) * j + 1
                    Uk_max = (a + 1) * k + 1
                    Pmax = Pi * Ui_max * Uj_max * Uk_max
                    max_dN = i * math.factorial(i) + j * math.factorial(j) + k * math.factorial(k)
                    max_num = max_dN * (Pmax + 2 * m) + 2 * Pmax
                    # |den| = |Pi * dU|; |dU| ≤ Ui_max Uj_max Uk_max (crude)
                    # For impossibility with |dU|≥1: Pi > max_num
                    ratio = Pi / max_num
                    rows.append((m, i, j, k, Pi, max_num, ratio, ratio > 1))
    return rows


rows = size_obstruction_tight(15)
# When does Pi > max_num?
killed = [r for r in rows if r[7]]
print(f"\nSize-kill (Pi > max_num) count: {len(killed)} of {len(rows)}")
print("First kills:", killed[:10])
print("Still possible (ratio<=1) sample:")
alive = [r for r in rows if not r[7]]
print("alive count", len(alive))
# Group by m
from collections import Counter

print("alive by m:", Counter(r[0] for r in alive))
print("alive by i:", Counter(r[1] for r in alive))
# For large m, max_num ~ max_dN * Pmax ~ k! * Pi * O(m^3) 
# Pi ~ m! / m^3, so Pi / max_num ~ (m!/m^3) / (k! * m! / m^3 * m^3) = 1/(k! m^3) → 0
# So size kill with |dU|≥1 NEVER fires for large m — Pi << max_num!

print("\nRatio Pi/max_num for large patterns:")
for r in rows:
    if r[0] in (5, 8, 12, 15) and r[1] == 4 and r[3] == r[0] - 1:
        print(r)

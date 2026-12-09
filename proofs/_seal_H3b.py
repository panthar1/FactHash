"""H≥3: factorial content bound => finite t; kill secondary."""
import math
import sympy as sp


def v2(x):
    x = abs(int(x))
    if x == 0:
        return 999
    v = 0
    while x % 2 == 0:
        x //= 2
        v += 1
    return v


# Zero-deep H3 at (m-1,m-2,m-3):
# delta = (m-3)! * D, D = s1(m-1)(m-2)+s2(m-1)+s3
# D ≡ 6 s1 - 2 s2 + s3 (mod a), a=m+1
# |s1|≤m-1, |s2|≤m-2, |s3|≤m-3, all nonzero for true H3? 
# Actually H3 means exactly 3 differ, so all si ≠ 0.


def content_bound(m):
    return 6 * (m - 1) + 2 * (m - 2) + (m - 3)


def scan_primary(m_max=80):
    """Find (m,s1,s2,s3) with a|D or a|2D, all si≠0."""
    hits = []
    for m in range(6, m_max + 1):
        a = m + 1
        bound = content_bound(m)
        for s1 in range(-(m - 1), m):
            if s1 == 0:
                continue
            for s2 in range(-(m - 2), m - 1):
                if s2 == 0:
                    continue
                for s3 in range(-(m - 3), m - 2):
                    if s3 == 0:
                        continue
                    D = s1 * (m - 1) * (m - 2) + s2 * (m - 1) + s3
                    # primary: a|2D typically (from a|2d1 style)
                    if D % a == 0 or (2 * D) % a == 0:
                        # factoradic: need c, c' valid
                        # c1 in [0,m-1], c1'=c1-s1 in [0,m-1]
                        hits.append((m, s1, s2, s3, D, D % a, (2 * D) % a))
    return hits


# Faster: D ≡ 6s1-2s2+s3 ≡ 0 mod a, with |6s1-2s2+s3|≤bound
# So 6s1-2s2+s3 = t*a with |t*a|≤bound, |t|≤bound/a ≈ 9


def scan_primary_fast(m_max=200):
    hits = []
    for m in range(6, m_max + 1):
        a = m + 1
        bound = content_bound(m)
        tmax = bound // a + 1
        for t in range(-tmax, tmax + 1):
            target = t * a  # 6s1-2s2+s3 = target for a|D_res
            # Also 6s1-2s2+s3 = target/2 if a|2D but a odd and D odd? 
            # Solve 6s1 - 2s2 + s3 = target, si≠0 in range
            for s1 in range(-(m - 1), m):
                if s1 == 0:
                    continue
                for s2 in range(-(m - 2), m - 1):
                    if s2 == 0:
                        continue
                    s3 = target - 6 * s1 + 2 * s2
                    if s3 == 0 or abs(s3) > m - 3:
                        continue
                    # Exact D
                    D = s1 * (m - 1) * (m - 2) + s2 * (m - 1) + s3
                    if D % a != 0:
                        # check 2D
                        if (2 * D) % a != 0:
                            continue
                    hits.append((m, s1, s2, s3, D, t))
    return hits


hits = scan_primary_fast(60)
print("primary H3 hits through m=60:", len(hits))
# Sample
for h in hits[:15]:
    print(h)

# Group by t
from collections import Counter
print("t distribution", Counter(h[5] for h in hits))

# For each hit, check secondary: need P-P' | delta(P'-2m)+(Q-Q')
# With zero deep U_k=1 for k<=m-4, U_m = c_m+1 shared


def U_prod(coeffs_high_to_low):
    """P and Q from digits [c_m, c_{m-1}, ..., c_1]."""
    P = 1
    Q = 0
    for c in coeffs_high_to_low:
        U = c + 1
        Q = Q * U + (P)  # ? standard Horner for FactHash
        # Looking at FactHash UniqueVal / kappa construction
        P = P * U
    return P, Q


# Read FactHash kappa construction
print("\nNeed FactHash Horner structure for secondary check")

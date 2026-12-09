"""Hamming-3 zero-deep top slots: factorial secondary kill."""
import sympy as sp
import math

# Slots (m-1, m-2, m-3) all differ; deep digits zero/shared as 0
# N = c_{m-1}(m-1)! + c_{m-2}(m-2)! + c_{m-3}(m-3)!
# N' similar
# delta = s1(m-1)! + s2(m-2)! + s3(m-3)! with si = c_i - c'_i ≠ 0, |si|≤i

# U_k = c_k+1, U'_k = c'_k+1
# P = U_m U_{m-1} U_{m-2} U_{m-3} * T, T=(m-4)! for zero deep below
# (zero deep means c_k=0 for k<=m-4, U_k=1)

# For zero deep: T=1 (product of U_k=1)
# Actually U_k=c_k+1=1 when c_k=0.

a, m = sp.symbols("a m", integer=True, positive=True)
# a = m+1
s1, s2, s3 = sp.symbols("s1 s2 s3", integer=True)
# U_{m-1} = e1, U'_{m-1}=e1-s1? c differs by s, U differs by s
# Let e1 = U_{m-1}, e1p = U'_{m-1}, e1 - e1p = s1, etc.

e1, e1p, e2, e2p, e3, e3p = sp.symbols("e1 e1p e2 e2p e3 e3p", integer=True)
Um = sp.symbols("Um", integer=True)  # shared top U_m = c_m+1

# P = Um * e1 * e2 * e3  (T=1)
# Pp = Um * e1p * e2p * e3p
# Q = Um*e1*e2 + Um*e1 + Um + 1? Horner: 
# R = 1/P + 1/(Um e1 e2 e3)... standard Q = sum of partial products

# FactHash Q = sum_{k=1}^{m} prod_{j=k}^{m} U_j / something - use recursive:
# Q = ((...(U_m+1)U_{m-1}+1)...)+1 style
# From the codebase: Q is the "cofactoradic" sum

# Secondary: P-Pp | delta*(Pp - 2m) + (Q - Qp)
# kappa - kappa' = Um*(n P - n' Pp) + (Q-Qp) - 2m delta
# For same n (fixed L seed collision type) or general

# Size kill for C8: |P-Pp| >= min product differences
# P - Pp = Um (e1 e2 e3 - e1p e2p e3p)

# Expand e1 e2 e3 - e1p e2p e3p with ei = eip + si
def expand_diff():
    e1p, e2p, e3p, s1, s2, s3 = sp.symbols("e1p e2p e3p s1 s2 s3")
    e1, e2, e3 = e1p + s1, e2p + s2, e3p + s3
    d = sp.expand(e1 * e2 * e3 - e1p * e2p * e3p)
    print("prod diff=", d)
    return d


expand_diff()

# For zero-deep H3, also d1-style:
# delta = s1(m-1)! + s2(m-2)! + s3(m-3)!
# = (m-3)! * (s1(m-1)(m-2) + s2(m-1) + s3)

# Primary a | 2 delta / gcd stuff for same fibre

# Approach: reduce H3 to effective gap-2 by absorbing one slot into modified v
# Slot (m-3) difference s3 contributes v_eff = s3 + (terms)? 

# Better: use the master identity and C* packaging for H3
# C* = N + T*... similar to Lemma 24 but with 3 slots

print("\n=== factorial delta ===")
m_s = sp.symbols("m", integer=True, positive=True)
delta = s1 * sp.factorial(m_s - 1) + s2 * sp.factorial(m_s - 2) + s3 * sp.factorial(m_s - 3)
print(sp.factor(delta))

# For C8 with M packaging, |M| ~ |delta| * poly / (a * P_shared)
# P_shared contains Um and shared deep =1
# |P-Pp| ~ Um * |prod diff| >= 1 * 1 (minimum)

# Strongest factorial angle: N and N' both in [(m-1)!, m!-1] if c_m >=1? 
# For same c_m, both have same top digit.

# Lemma: if Hamming-3 zero-deep at (m-1,m-2,m-3), then
# a = m+1 divides delta's "content" for primary:
# delta / (m-3)! = s1(m-1)(m-2)+s2(m-1)+s3
# Primary for collision often needs a | 2 delta / (something with pi)

# Check small m for any H3 C8 collision via brute force
print("\n=== brute small m H3 C8 ===")

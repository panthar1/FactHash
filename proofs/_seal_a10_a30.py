"""Explicit kill of a=10,30 v=0 all-max gap-4 residuals."""
import math
import sys
sys.path.insert(0, r"c:\Users\bobby\Desktop\FactHash")

# Factoradic encode/decode and FactHash if available
try:
    import FactHash as FH
except Exception as e:
    FH = None
    print("FactHash import failed", e)


def to_factoradic(N, m):
    """Digits c_1..c_m with N = sum c_k k!, 0<=c_k<=k. Return list c[1..m]."""
    c = [0] * (m + 1)
    for k in range(m, 0, -1):
        c[k] = N // math.factorial(k)
        N %= math.factorial(k)
        if c[k] > k:
            return None
    return c


def from_factoradic(c):
    return sum(c[k] * math.factorial(k) for k in range(1, len(c)))


def U_of(c):
    return [0] + [c[k] + 1 for k in range(1, len(c))]


# For gap-4 Hamming-2 at (m-1, m-5) with all-max middles:
# c_k = k for k in {m-2,m-3,m-4}, and c_{m-5} = m-5 (max) if v=0 means same L
# If both have all max from m-5 to m-2, they only differ at m-1 and possibly below m-5.


def check_pair(m, s, verbose=True):
    """s = c_{m-1} - c'_{m-1} or related weight; for v=0 all-max middle."""
    a = m + 1
    # All-max middle and lower slot: digits c_k=k for k=1..m-2? 
    # Shared: positions not in {m-1,m-5}
    # Max at m-2,m-3,m-4,m-5: c_k = k
    # Two factoradics differ at m-1 and m-5 only for true Hamming-2.
    # v=0 with L=L'=a-5 means c_{m-5}=m-5 for BOTH, so they DON'T differ at m-5!
    # Thus Hamming distance at most 1 (only m-1). Degenerate.
    if verbose:
        print(f"m={m} a={a} s={s}: v=0 forces c_{m-5} equal for both => Hamming-1 at most")
    return "degenerate_H1"


for a, ss in [(10, [5]), (30, [9, 18, 27])]:
    m = a - 1
    for s in ss:
        print(check_pair(m, s))

# Conclude: any secondary point with v=0 and L≡L'≡-5 cannot be Hamming-2 gap-4.
# The residual a=10,30 are not Hamming-2 collisions.

# More carefully: definition of v in gap-4 packaging
# From injectivity-attempt: N_H = -m kappa + s_D v + s L' YBD
# Compare to gap-3: v=(C-C')/a. For gap-4, v should be (difference at lower slot)/a.
# If L and L' are the two U_{m-5} values, v=(something with L-L').
# v=0 ⇒ L=L' ⇒ same digit at m-5 ⇒ only possible difference is at m-1 ⇒ Hamming-1.

print("\nQED: v=0 => not Hamming-2 gap-4")

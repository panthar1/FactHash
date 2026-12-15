"""M<0 k>=8: |M|<=O(m^3 (m-1)(m-2)(m-3)) vs m1 >= ((m-1)! - C*)/2^k."""
import math


def v2(x):
    x = abs(int(x))
    if x == 0:
        return 999
    v = 0
    while x % 2 == 0:
        x //= 2
        v += 1
    return v


def k_of(B):
    return v2(B) + 8 * B


def Cstar(B):
    return B * (256**B)


# Secondary bound: |M| <= (const * m^C * (m-1)!) / (a * (m-4)!) 
# a = m+1, (m-1)!/(m-4)! = (m-1)(m-2)(m-3)
# Use generous |M| <= m^6 * (m-1)(m-2)(m-3) as upper (poly from Z0)
# Lower: m1 >= max(1, ((m-1)! - C*)/2^k)


def upper_M(m):
    return (m**6) * (m - 1) * (m - 2) * (m - 3)


def find_m0(B, m_max=200):
    k = k_of(B)
    C = Cstar(B)
    for m in range(8, m_max + 1):
        fac = math.factorial(m - 1)
        if fac <= C:
            continue  # N >= fac > C needed for M<0 with N > C*
        lower = (fac - C) / (2**k)  # m1 lower bound
        upper = upper_M(m) / (2**k)  # m1 upper from |M|
        if lower > upper:
            return m
    return None


print("B | k | m0 | C*")
for B in range(1, 16):
    m0 = find_m0(B)
    print(B, k_of(B), m0, Cstar(B))

# For each B, finite check m < m0: just size that m1 range nonempty is OK;
# actual empty is from secondary le_target census already done.
# Verify upper bound is generous enough that m0 exists for all B<=20

"""M<0 k>=8: use N = sum c_j j! with c_{m-1}>=1, v2(N - C*) = v2(C*)."""
import math


def v2(x):
    if x == 0:
        return 999
    x = abs(int(x))
    v = 0
    while x % 2 == 0:
        x //= 2
        v += 1
    return v


def v2_fact(n):
    """v2(n!)."""
    v = 0
    p = 2
    while p <= n:
        v += n // p
        p *= 2
    return v


# C8 values
def c8(B):
    return B * (256**B)


def k_of(B):
    return v2(B) + 8 * B


# For M<0 C8: N >= (m-1)!, C* = c8(B), |M| = N - C*, v2(|M|)=k_of(B)
# N = 2^k (c1 + m1) with c1 = odd(B), m1 odd
# So N ≡ 0 (mod 2^k) and N/2^k ≡ c1 + m1 (even, since both odd sum even), so N ≡ 0 (mod 2^{k+1})
# Actually c1+m1 even means N = 2^k * even = 2^{k+1} * integer. Yes N ≡ 0 mod 2^{k+1}.

# Also N = sum_{j=0}^{m-1} c_j j! with 0 <= c_j <= j, c_{m-1} >= 1.

# Key lemma: if N >= (m-1)! and N ≡ 0 (mod 2^{k+1}), and v2(N - C*) = k,
# with C* = c8(B), k = k_of(B).

# For B=1: C*=256, k=8, need N ≡ 0 mod 512, v2(N-256)=8
# N-256 = 256*m1, m1 odd => N = 256(m1+1) with m1+1 even => N = 512 * r with r = (m1+1)/2
# v2(N-256)=8+v2(m1)=8 ok.
# For r odd: v2(N)=9; for r even: higher.
# v2(N) > 8 always since N=512*r.

# Digit form: N = c_{m-1}(m-1)! + R with 0 <= R < (m-1)!
# Actually R = sum_{j<m-1} c_j j! < (m-1)!
# Standard: 0 <= R <= sum j*j! = (m-1)! - 1, so N = c_{m-1}(m-1)! + R with 0<=R<(m-1)!
# and c_{m-1} >= 1, so N >= (m-1)!.

# v2(N) = v2(c_{m-1}(m-1)! + R).

def analyze_B1(m_max=40):
    """For B=1, can N = c(m-1)! + R with v2(N-256)=8 and N>=(m-1)! exist?"""
    results = []
    Cstar = 256
    k = 8
    for m in range(8, m_max + 1):
        # N must be >= (m-1)!, N = 512*r >= (m-1)!, and v2(N-256)=8
        # N-256=512*r-256=256(2r-1), need 2r-1 odd (yes) and v2=8 so 2r-1 odd (v2 of 256*odd=8). OK always.
        # So ANY N=512*r works for valuation! Need N realizable as factoradic digit integer with c_{m-1}>=1.
        # Factoradic: every N in [0, m!-1] has unique factoradic of length <=m.
        # But our N is the shared digit integer of length m with top digit c_{m-1}>=1,
        # so N in [(m-1)!, m! - 1]? 
        # Max N = sum j*j! = (m)! - 1, yes. Min with c_{m-1}>=1: (m-1)!.
        # So N in [(m-1)!, m! - 1].
        # Need some N in that range with N ≡ 0 (mod 512) and C* = N - |M| = 256,
        # i.e. |M| = N - 256, so we need N > 256 (true for m>=8).
        # WAIT: C* = 256 means N - |M| = 256, so for ANY N>256 with v2(N-256)=8, we could have C*=256.
        # The secondary condition is the obstruction, not just the digit form of N!
        # So we need M = 256 - N < 0 to equal (Z0-R)/(aXYS) from packaging.
        results.append((m, (m - 1), math.factorial(m - 1), "N in [{}, {}]".format(math.factorial(m-1), math.factorial(m)-1)))
    return results


# Stronger: |M| = N - C* = N - 256.
# From packaging M = (Z0 - R)/(a X Y S).
# |a X Y S| >= a * X_min * Y_min * |S|_min.
# For gap-2, X = U_m = m + a c_m >= m, actually X = a c_star with c_star = c_m+1 >=1, X>=a?
# From writeup X = a c_star.

# Bound |M| from (iv): |C*| < m*m! + 2 m^7 T with T=(m-3)!
# C* = N + M => |M| = N - C* when M<0 and C*>0
# N < m! (since N <= m! - 1)
# So |M| < m! - 0 = m!

# For B>=2, C* >= 131072, k>=17, |M| >= 2^17 = 131072
# N = C* + |M| >= 2 C* = 2 B * 256^B for |M|>=C* when m1 >= c1... not always.

# Use odd-part kill similar to (v):
# odd(C*) = c1 = odd(B)
# When M<0 and v2(|M|)=v2(C*)=k, we don't get odd(C*)=odd(|M|).

# From N = 2^k (c1 + m1) >= (m-1)!
# m1 = N/2^k - c1
# |M| = m1 2^k = N - c1 2^k = N - C*

# The secondary M has the form (Z0-R)/(aXYS) and aXYS divides Z0-R.
# Moreover |YS| >= |u|(Y+1) on epsilon=0 from Lemma 25.

# PRACTICAL ANALYTIC KILL for all B:
# Since N >= (m-1)! and C* = N - |M| < N, for C* to be exactly B*256^B:
# |M| = N - B*256^B.
# Require v2(N - B*256^B) = v2(B)+8B.
#
# Write N = c (m-1)! + R, 1<=c<=m-1, 0<=R<(m-1)!.
# For m large enough that v2((m-1)!) > k = v2(B)+8B, then
# v2(N) = v2(c(m-1)! + R). If v2(R) > v2((m-1)!) or R=0, v2(N)=v2(c)+v2((m-1)!).
# If R=0 and c odd, v2(N)=v2((m-1)!).
# Then v2(N - C*): if v2(N) > k = v2(C*), then v2(N-C*)=k, GOOD valuation-wise when v2(N)>k.
# If v2(N)=v2((m-1)!) > k, then v2(N-C*)=k always when the odd parts don't cancel further... 
# When v2(N)>v2(C*), v2(N-C*)=v2(C*)=k. Perfect, valuation always holds!
# So the valuation condition is AUTOMATIC when v2((m-1)!) > k!

# That means for large m, valuation doesn't kill. Need odd-part or size of M.

# Size of M = (Z0-R)/(aXYS):
# From TZ0 - 2m T0 delta1 = M a X Y S T
# M = Z0/(aXYS) - 2m T0 delta1/(a X Y S T)
# C* = N + M = N + Z0/(aXYS) - 2m T0 delta1/(aXYS T)

# For zero-deep T=T0=(m-3)!, 
# M = Z0/(aXYS) - 2m delta1/(a X Y S)

print("=== B=1: when does v2((m-1)!) > 8? ===")
for m in range(8, 25):
    print(m, "v2((m-1)!)=", v2_fact(m - 1), ">(8)?", v2_fact(m - 1) > 8)

print("\n=== B=2: k=17; v2((m-1)!)>17? ===")
for m in range(8, 40):
    if v2_fact(m - 1) > 17:
        print("first m=", m, "v2=", v2_fact(m - 1))
        break

print("\n=== C8 list and (m-1)! comparison ===")
for B in range(1, 6):
    C = c8(B)
    k = k_of(B)
    # smallest m with (m-1)! > C (so N > C always, |M|=N-C>0 possible)
    m0 = 8
    while math.factorial(m0 - 1) <= C:
        m0 += 1
    print("B", B, "C*", C, "k", k, "first m with (m-1)!>C*", m0, "v2((m0-1)!)", v2_fact(m0 - 1))

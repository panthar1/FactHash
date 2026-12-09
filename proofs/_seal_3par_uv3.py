"""Finish n=1 (9|s) and n=3; general Bp with gcd(Bp,M)."""
import sympy as sp

a2, s = sp.symbols("a2 s", integer=True, positive=True)

# n=1, eps=0, 9|s: write s=9 s1
# z1 = 9 s1 (317 a2 - 5)/(12 a2^2) = 3 s1 (317 a2 - 5)/(4 a2^2)
# Need 4 a2^2 | 3 s1 (317 a2 - 5) for z1/3? z1 integer:
# 12 a2^2 | 9 s1 (317 a2 - 5) => 4 a2^2 | 3 s1 (317 a2 - 5)
# gcd(4,3)=1 so 4 | s1 (317a2-5). gcd(4, 317a2-5)=gcd(4, a2-1) since 317≡1 mod 4, 5≡1.
# 317=79*4+1, 5=4+1, so 317a2-5≡a2-1 (mod 4).

# t = s(432 a2^3 - 360 a2^2 + 57 a2 - 5)/(12 a2^2)
# With s=9 s1: t = 9 s1 (3K-5)/(12 a2^2) = 3 s1 (3K-5)/(4 a2^2)
# 3|t automatic. Dangerous!

# Also need kappa≡960s, vf from eps=0: eps=5s - a2 vf1 =0 => vf1=5s/a2
# So a2|5s. With s=9 s1, a2|45 s1. Since 3∤a2, a2|5 s1 or a2|s1 with factors of 5.

# v = -120 s + 2 a vf1 with a=12 a2, vf1=5s/a2
# v = -120 s + 24 a2 * (5 s / a2) = -120 s + 120 s = 0
# v=0 again! Hamming-1!

print("n=1 eps=0 => vf1=5s/a2 => v=0 => Hamming-1")

# n=3 eps=0: similarly eps=5s-a2 vf1=0 => vf1=5s/a2 => v=0 again!
print("n=3 eps=0 => same v=0")

# GENERAL: whenever eps=0, vf1=5s/a2, v=-120s+2a*(5s/a2)=-120s+24 a2*5s/a2=-120s+120s=0
# So ANY point with eps=0 has v=0 and is Hamming-1!

print("All eps=0 => v=0 => excluded")

# Therefore Bp|Num with |eps|<a2/2 and eps≠0:
# Need Bp | (s M + eps(24a2-1)) with 0<|eps|<a2/2

# Let s M = Q Bp + rho, 0 ≤ |rho| < |Bp| (choose centered |rho|≤|Bp|/2)
# Then eps(24a2-1) ≡ -rho (mod Bp)
# eps ≡ -rho * inv(24a2-1) (mod Bp)
# Unique representative with |eps|<a2/2 requires
# ||rho * inv(24a2-1)||_Bp < a2/2

# Since |Bp| ≥ 4a2-1 > a2 for a2≥1, this means the centered residue of
# -rho*inv must lie in (-a2/2, a2/2).

# When gcd(Bp, M)=1: Q = s M * inv(Bp) not integer typically.
# rho = s M mod Bp ≠ 0.
# |rho| ≥ 1, and typically |rho| is uniformly distributed.

# Stronger: Num = s M + eps(24a2-1) = K Bp
# |K Bp - s M| = |eps|(24a2-1) < (a2/2)*(24a2-1) = 12 a2^2 - a2/2
# So s M is within 12 a2^2 of a multiple of Bp.

# Factorial form of M: M = (3a2-1)(4a2-1)(m-4)m with m=12a2-1
# Note (m-1)! / (m-5)! = (m-1)(m-2)(m-3)(m-4)
# Related but not identical to M.

# Use: for Bp to nearly divide s M, write
# continued fraction / Farey: |s M / Bp - K| < 12 a2^2 / |Bp|
# < 12 a2^2 / (4 a2 n - 1) ≤ 12 a2^2 / (4 a2 - 1) < 3 a2 for n≥1

# |s M - K Bp| < 12 a2^2
# Take K closest.

# From polynomial division perspective with zeta not exactly zeta0:
# Already have: need Bp | (s M + eps(24a2-1))
# = need |s M mod Bp| compensated by small eps.

# PROOF STRUCTURE:
# Lemma A: eps=0 => v=0 => Hamming-1. Done.
# Lemma B: n=1 or n=3 with Bp|M => requires eps=0 (size) => Lemma A. 
#   For n=1: Bp=4a2-1, need (4a2-1)/gcd(,5)|eps. For a2≥3, force eps=0.
#   For n=3: m|eps force eps=0.
# Lemma C: general n, gcd(Bp,M)=d.
#   Bp/d must nearly divide s M/d; size |Bp/d| ≤ |s| * |M/d| / something + ...

# Check a2=1,2 for n=1 edge cases
print("\nEdge a2=1,2 for n=1:")
for a2v in [1, 2]:
    Bp = 4 * a2v - 1
    g = math.gcd(Bp, 5)
    thresh = Bp // g
    print(f"a2={a2v}: Bp={Bp}, gcd5={g}, thresh={thresh}, a2/2={a2v/2}, force_eps0={thresh > a2v/2}")

import math

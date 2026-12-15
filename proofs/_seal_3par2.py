"""Careful 3-adic analysis of Delta = 24 a2 vf1 - 120 s on 3∥a1."""
import sympy as sp

a2, s, z1, Delta = sp.symbols("a2 s z1 Delta", integer=True)

# Exact: 24 a2 vf1 = 120 s + Delta, with |Delta| <= 12 a2 - 5
# 12 a2 z1 = 317 s - vf1
# Eliminate vf1: vf1 = (120 s + Delta)/(24 a2)
# 12 a2 z1 = 317 s - (120 s + Delta)/(24 a2)
# Multiply by 24 a2:
# 288 a2^2 z1 = 7608 a2 s - 120 s - Delta

# So Delta = 7608 a2 s - 120 s - 288 a2^2 z1
Delta_expr = 7608 * a2 * s - 120 * s - 288 * a2**2 * z1
print("Delta=", sp.factor(Delta_expr))
# = 24(317 a2 s - 5 s - 12 a2^2 z1)

# Now Delta mod 9:
print("Delta mod 9 poly:", sp.Poly(sp.expand(Delta_expr), a2, s, z1, modulus=9).as_expr())

# Since z1 integer and 3∤a2, what is forced on s?
# Also vf1 = 317 s - 12 a2 z1 must equal (120 s + Delta)/(24 a2)
# Check consistency: already built in.

# For 3|t with 3∤Bp: z1 ≡ s(1-n) (mod 3)
# Substitute z1 = s(1-n)+3 zeta into Delta and into |Delta| bound

n, zeta = sp.symbols("n zeta", integer=True)
Delta_bad = sp.expand(Delta_expr.subs(z1, s * (1 - n) + 3 * zeta))
print("Delta under z1=s(1-n)+3zeta:", sp.factor(Delta_bad))

# Delta = 24(317 a2 s - 5 s - 12 a2^2 (s(1-n)+3 zeta))
# = 24(317 a2 s - 5 s - 12 a2^2 s + 12 a2^2 n s - 36 a2^2 zeta)
# Bound |Delta| <= 12 a2 - 5
# So |317 a2 s - 5 s - 12 a2^2 s + 12 a2^2 n s - 36 a2^2 zeta| <= (12 a2 - 5)/24

# zeta is chosen so this is small: zeta ≈ s(317 a2 - 5 - 12 a2^2 + 12 a2^2 n)/(36 a2^2)
# ≈ s(12 a2^2 n)/(36 a2^2) = s n / 3   for large a2 when n large
# More carefully the dominant canceling terms are -12 a2^2 s + 12 a2^2 n s = 12 a2^2 s(n-1)
# vs 36 a2^2 zeta, so zeta ≈ s(n-1)/3 + lower

# Exact zeta solving Delta=0 (ideal):
# 317 a2 s - 5 s - 12 a2^2 s + 12 a2^2 n s - 36 a2^2 zeta = 0
# 36 a2^2 zeta = s(317 a2 - 5 - 12 a2^2 + 12 a2^2 n)
zeta0 = s * (317 * a2 - 5 - 12 * a2**2 + 12 * a2**2 * n) / (36 * a2**2)
print("zeta0=", sp.simplify(zeta0))

# For Delta small, zeta near zeta0. Write zeta = floor/ceil of zeta0
# Then z1 = s(1-n)+3 zeta must also equal (317s-vf1)/(12 a2) with vf1 from window

# Use: |Delta| <= 12 a2 - 5 and Delta = 24 * residual
# residual = 317 a2 s - 5 s - 12 a2^2 z1
# |12 a2^2 z1 - s(317 a2 - 5)| <= (12 a2 - 5)/24 < a2/2

# So z1 is uniquely determined as the integer nearest to s(317 a2 - 5)/(12 a2^2)
# = s(317 a2 - 5)/(12 a2^2) = 317 s /(12 a2) - 5s/(12 a2^2)

z1_center = s * (317 * a2 - 5) / (12 * a2**2)
print("z1_center=", sp.simplify(z1_center))

# For contradiction z1 ≡ s(1-n) (mod 3):
# s(1-n) is determined by n. Distance from z1_center to nearest int ≡ s(1-n) mod 3
# vs the window radius < a2/2 / (12 a2^2) = 1/(24 a2) for z1!
# |12 a2^2 z1 - s(317a2-5)| < a2/2
# |z1 - center| < (a2/2)/(12 a2^2) = 1/(24 a2) < 1/24

# *** CRITICAL: |z1 - z1_center| < 1/(24 a2) < 1 ***
# So z1 is THE UNIQUE integer closest to z1_center (within distance <1/24)!

print("\nRadius for z1:", "1/(24 a2)")

"""Express rem via residual ε; prove 3|t impossible for 3∤Bp."""
import sympy as sp

a2, s, n, eps = sp.symbols("a2 s n eps", integer=True)
# residual eps = 12 a2^2 z1 - (317 a2 - 5) s, |eps| <= a2/2 - 5/24
# z1 = ((317 a2 - 5) s + eps) / (12 a2^2)

z1 = ((317 * a2 - 5) * s + eps) / (12 * a2**2)
rem = sp.simplify(
    576 * a2**3 * s
    - 624 * a2**2 * s
    + 96 * a2**2 * z1
    - 2300 * a2 * s
    - 4 * a2 * z1
    + 110 * s
)
print("rem=", sp.factor(sp.together(rem)))
# Clear denominator 12 a2^2
rem_c = sp.simplify(rem * 12 * a2**2)
print("12 a2^2 rem=", sp.factor(sp.expand(rem_c)))

# Under z1 ≡ s(1-n) (mod 3): eps ≡ 12 a2^2 s(1-n) - (317 a2 - 5)s (mod 36 a2^2)
# More: z1 = s(1-n) + 3 zeta, so
# 12 a2^2 (s(1-n)+3 zeta) = (317 a2 - 5)s + eps
# eps = 12 a2^2 s(1-n) + 36 a2^2 zeta - (317 a2 - 5)s

eps_bad = 12 * a2**2 * s * (1 - n) + 36 * a2**2 * sp.symbols("zeta") - (317 * a2 - 5) * s
# For |eps| <= a2/2, zeta must be nearest making this small = zeta0

# rem under exact z1 = s(1-n)+3zeta with |eps| minimized
# Use polynomial: rem as function of n when z1=s(1-n)+3zeta and require Bp|rem
# From seal21: when z1=s(1-n)+3zeta, rem = quo*Bp + r, need Bp|r
# r = 576 a2^3 s - 528 a2^2 s + 288 a2^2 zeta - 2328 a2 s - 12 a2 zeta + 111 s
# (from seal21 with the rem for H/4 clearing - that was different rem!)

# Our rem (R = -(qD+v)):
R = rem  # as above with z1 symbolic
Bp = 4 * a2 * n - 1
# Substitute z1 = s(1-n)+3 zeta
zeta = sp.symbols("zeta", integer=True)
R_bad = sp.expand(rem.subs(z1, s * (1 - n) + 3 * zeta))
print("\nR_bad=", sp.factor(R_bad))

# Divide R_bad by Bp as polys in n
# R_bad should be linear in n (from s(1-n))
print("R_bad as poly in n:", sp.Poly(sp.numer(sp.together(R_bad * 12 * a2**2)), n))

# Use cleared version
Rc = sp.expand(R_bad * 12 * a2**2)  # integer poly
print("Rc=", sp.factor(Rc))
quo, r = sp.div(sp.Poly(Rc, n), sp.Poly(Bp, n), domain=sp.QQ[a2, s, zeta])
print("quo=", quo)
print("remainder r=", sp.factor(r.as_expr()))
# Bp|R (in Z) with 3∤a2: since Rc = 12 a2^2 R and Bp|R => Bp|Rc.
# Conversely if Bp|Rc and gcd(Bp, 12 a2^2)=gcd(4a2 n-1, 12 a2^2)=gcd(-1,12 a2^2)=1,
# then Bp|R.
# So need Bp|r (r independent of n!).
# Thus 4 a2 n - 1 divides r(a2,s,zeta)!
print("\nr independent of n:", r.as_expr().free_symbols)

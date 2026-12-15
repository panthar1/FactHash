"""
Prove: under bad cong + |eps|<a2/2 + vf1∈Z + Bp|Num ⇒ eps=0.

Key identity: gcd(C,Bp)=gcd(C,n-6)=:d, C=24a2-1, Bp=4a2 n-1.
Num = sM + eps C = 0 (mod Bp)
⇔ sM/d + eps C1 ≡ 0 (mod Bp1)
⇔ eps ≡ - (sM/d) C1^{-1} (mod Bp1)

Also eps = s Pn + 36 a2² ζ with Pn=12a2²(1-n)-317a2+5,
and eps ≡ 5s (mod a2).
"""
import math
import sympy as sp

a2, n, s, eps = sp.symbols("a2 n s eps", integer=True)
C = 24 * a2 - 1
Bp = 4 * a2 * n - 1
M = (3 * a2 - 1) * (4 * a2 - 1) * (12 * a2 - 5) * (12 * a2 - 1)
Pn = 12 * a2**2 * (1 - n) - 317 * a2 + 5

# Eliminate: from eps ≡ 5s (mod a2): eps = 5s - a2 vf1
vf1 = sp.symbols("vf1", integer=True)
eps_vf = 5 * s - a2 * vf1

# Bad cong: eps = s Pn + 36 a2^2 zeta
zeta = sp.symbols("zeta", integer=True)
eps_bad = s * Pn + 36 * a2**2 * zeta

# Equate: 5s - a2 vf1 = s Pn + 36 a2^2 zeta
# a2 vf1 = 5s - s Pn - 36 a2^2 zeta
# vf1 = (s(5 - Pn) - 36 a2^2 zeta)/a2

# 5 - Pn = 5 - 12a2^2(1-n) + 317 a2 - 5 = -12a2^2(1-n) + 317 a2
# = 12 a2^2 (n-1) + 317 a2
# vf1 = s(12 a2 (n-1) + 317) - 36 a2 zeta   [dividing by a2]
vf1_form = sp.simplify((s * (5 - Pn) - 36 * a2**2 * zeta) / a2)
print("vf1=", vf1_form)
# = 12 a2 s (n-1) + 317 s - 36 a2 zeta

# Now Num = s M + eps C with eps = 5s - a2 vf1
Num = s * M + (5 * s - a2 * vf1) * C
Num = sp.expand(Num)
print("Num=", Num)

# Substitute vf1 form:
Num2 = sp.expand(Num.subs(vf1, 12 * a2 * s * (n - 1) + 317 * s - 36 * a2 * zeta))
print("Num2=", sp.factor(Num2))

# Need Bp|Num2
# Num2 should factor nicely

Num2f = sp.factor(Num2)
print("factored:", Num2f)

# Try: Num2 / something
# Collect in zeta
print("as poly zeta:", sp.Poly(sp.expand(Num2), zeta))

# Also: since Bp = 4 a2 n - 1, reduce n = (Bp+1)/(4 a2)
# Or compute Num2 mod Bp with n related.

# Euclidean: express Num2 in terms of Bp
# n = (Bp + 1)/(4 a2) symbolically
Num3 = sp.simplify(Num2.subs(n, (Bp + 1) / (4 * a2)))
# Better keep as polynomial in n and reduce mod (4a2 n - 1)

poly_n = sp.Poly(sp.expand(Num2), n)
print("deg_n Num2:", poly_n.degree())
# Rem when dividing by 4a2 n - 1: set 4a2 n = 1, n=1/(4a2)
rem = sp.simplify(sp.expand(Num2.subs(n, sp.Rational(1, 4) / a2)))
print("Num2 at n=1/(4a2) [rem if monic]:", rem)
# For exact division in Z: Num2 = Q * Bp + R(a2,s,zeta) with R independent of n.
# R = Num2 evaluated after reducing powers of n via 4a2 n ≡ 1.

# Since deg in n may be >1, do polynomial division by (4a2 n - 1)
quo, rem_poly = sp.div(sp.Poly(sp.expand(Num2), n), sp.Poly(4 * a2 * n - 1, n), domain=sp.QQ)
print("quo=", quo.as_expr())
print("rem=", rem_poly.as_expr())

# For Bp|Num2 need rem=0 when specialized (rem is in QQ(a2)[s,zeta], constant in n)
# rem should be of form rational_fn(a2) * (stuff with s,zeta)
R = sp.together(rem_poly.as_expr())
print("R together:", R)
R_num, R_den = sp.fraction(R)
print("R_num factored:", sp.factor(sp.expand(R_num)))
print("R_den:", sp.factor(R_den))

# Clear: Bp|Num2 for integer a2 iff R_den * Num2_integer... 
# Actually for integer values, Num2 ≡ R_num/R_den (mod Bp) only if R_den inv exists mod Bp.
# Better: R_den * Num2 - R_num = Bp * (something with den cleared)
# Check R_den * rem = R_num as identity with rem = R_num/R_den

# Compute R_den * Num2 and divide by Bp in Z[a2,n,s,zeta] after clearing

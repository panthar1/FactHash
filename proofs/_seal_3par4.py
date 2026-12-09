"""Bp|R under z1=s(1-n)+3zeta => Bp|r with r independent of n; size kill."""
import sympy as sp

a2, s, n, zeta = sp.symbols("a2 s n zeta", integer=True)
z1 = s * (1 - n) + 3 * zeta
R = (
    576 * a2**3 * s
    - 624 * a2**2 * s
    + 96 * a2**2 * z1
    - 2300 * a2 * s
    - 4 * a2 * z1
    + 110 * s
)
R = sp.expand(R)
print("R=", R)
Bp = 4 * a2 * n - 1
quo, r = sp.div(sp.Poly(R, n), sp.Poly(Bp, n), domain=sp.QQ[a2, s, zeta])
print("quo=", quo.as_expr())
print("r=", sp.factor(r.as_expr()))
# R = quo * Bp + r, so Bp|R iff Bp|r
# r = r(a2,s,zeta) independent of n

# Also |eps| bound: eps = 12 a2^2 z1 - (317 a2 - 5)s
eps = sp.expand(12 * a2**2 * z1 - (317 * a2 - 5) * s)
print("eps=", sp.factor(eps))
# |eps| <= a2/2 - 5/24 < a2/2
# eps = 12 a2^2 s(1-n) + 36 a2^2 zeta - 317 a2 s + 5 s
# = 12 a2^2 s - 12 a2^2 n s + 36 a2^2 zeta - 317 a2 s + 5 s

# Solve for zeta to minimize |eps|: 
# 36 a2^2 zeta ≈ 12 a2^2 n s - 12 a2^2 s + 317 a2 s - 5 s
# zeta ≈ s(12 a2^2 (n-1) + 317 a2 - 5)/(36 a2^2)  [note sign of (n-1)]
# Wait: eps = -12 a2^2 n s + 12 a2^2 s + 36 a2^2 zeta - 317 a2 s + 5 s
# = 36 a2^2 zeta + 12 a2^2 s(1-n) + s(5 - 317 a2)
# For eps≈0: zeta ≈ -s(1-n)/3 - s(5-317 a2)/(36 a2^2)
# = s(n-1)/3 + s(317 a2 - 5)/(36 a2^2)

zeta0 = s * (n - 1) / 3 + s * (317 * a2 - 5) / (36 * a2**2)
print("zeta0=", sp.simplify(zeta0))

# Write zeta = s(n-1)/3 + eta when 3|s(n-1), or more generally
# For |eps|<a2/2: |36 a2^2 (zeta - zeta0)| < a2/2
# |zeta - zeta0| < (a2/2)/(36 a2^2) = 1/(72 a2)

# So zeta is UNIQUE if zeta0 is within 1/(72 a2) of an integer,
# which is equivalent to z1 being s(1-n)+3zeta for the true z1.

# Now r in terms of zeta0 ≈ 
r_expr = r.as_expr()
print("r=", r_expr)

# Substitute zeta ≈ s(n-1)/3 + s(317 a2 - 5)/(36 a2^2)
# But r must be divisible by Bp = 4 a2 n - 1, and |r| >= |Bp| unless r=0
# Express r at the zeta that makes eps small

# Exact: zeta = zeta0 + delta_z with |delta_z| < 1/(72 a2)
# For zeta to be integer, ||zeta0|| < 1/(72 a2)

# Plug zeta = s(n-1)/3 + s(317 a2 - 5)/(36 a2^2) into r (as rational)
r0 = sp.simplify(r_expr.subs(zeta, zeta0))
print("r at zeta0=", sp.factor(sp.together(r0)))
print("r0 simplified=", sp.simplify(r0))

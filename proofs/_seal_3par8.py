"""Reduce M mod Bp; impose ||s M||_Bp < 12 a2^2 and z1≡s(1-n)."""
import sympy as sp

a2, s, n = sp.symbols("a2 s n", integer=True)
Bp = 4 * a2 * n - 1
M = (3 * a2 - 1) * (4 * a2 - 1) * (12 * a2 - 5) * (12 * a2 - 1)

# Polynomial division: M = q(n) * Bp + r, but M doesn't depend on n!
# So M mod Bp = M (as constant), and Bp| (s M + eps(24a2-1)) means
# s M + eps(24a2-1) ≡ 0 mod Bp
# i.e. Bp | (s M + eps(24a2-1))
# Since this must hold and |eps(24a2-1)| < 12 a2^2 - a2/2,
# we need s M ≡ -eps(24a2-1) (mod Bp), so the centered residue of s M mod Bp
# has absolute value < 12 a2^2.

# That means: there exists integer K with |s M - K Bp| < 12 a2^2.
# I.e. K = round(s M / Bp), and |s M / Bp - K| < 12 a2^2 / |Bp|.

# s M / Bp = s(3a2-1)(4a2-1)(12a2-5)(12a2-1)/(4a2 n - 1)
# For this to be nearly integer:

# Use continued: write exact
# Also include eps: s M + eps(24a2-1) = K Bp exactly.

# Express eps from z1 unique and z1=s(1-n)+3ζ:
# eps = 12 a2^2 z1 - (317 a2 - 5)s = 12 a2^2 s(1-n) + 36 a2^2 ζ - (317 a2 - 5)s
# Then s M + eps(24a2-1) should equal K (4a2 n - 1)

# Compute s M + eps_b (24a2-1) explicitly and divide by Bp
zeta = sp.symbols("zeta", integer=True)
eps_b = 12 * a2**2 * s * (1 - n) + 36 * a2**2 * zeta - (317 * a2 - 5) * s
expr = sp.expand(s * M + eps_b * (24 * a2 - 1))
print("expr=", sp.factor(expr))
quo, rem = sp.div(sp.Poly(expr, n), sp.Poly(Bp, n), domain=sp.QQ[a2, s, zeta])
print("quo=", sp.factor(quo.as_expr()))
print("rem=", sp.factor(rem.as_expr()))
# For Bp|expr we need rem=0 (rem independent of n)!
# So rem(a2,s,zeta)=0 is the condition!

rem_e = rem.as_expr()
print("rem expanded=", sp.expand(rem_e))
# Solve rem=0 for zeta
zeta_sol = sp.solve(rem_e, zeta)
print("zeta from rem=0:", zeta_sol)

# Check if this zeta can meet |eps|<a2/2
if zeta_sol:
    zs = zeta_sol[0]
    eps_at = sp.simplify(eps_b.subs(zeta, zs))
    print("eps at rem0=", sp.factor(sp.together(eps_at)))
    # |eps| < a2/2 ⇒ bound on n

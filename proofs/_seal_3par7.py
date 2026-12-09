"""Show |paren| < |Bp| under unique-z1 bad lift, or paren=0 impossible."""
import sympy as sp

a2, s, n = sp.symbols("a2 s n", positive=True, integer=True)
zeta0 = s * (12 * a2**2 * (n - 1) + 317 * a2 - 5) / (36 * a2**2)
paren = (
    4 * a2 * (24 * a2 - 1) * sp.symbols("zeta")
    + s * (192 * a2**3 - 176 * a2**2 - 776 * a2 + 37)
)
paren0 = sp.simplify(paren.subs(sp.symbols("zeta"), zeta0))
print("paren0=", sp.factor(sp.together(paren0)))
print("paren0=", sp.simplify(paren0))

# paren0 * 9 a2 should be polynomial
p9 = sp.simplify(paren0 * 9 * a2)
print("9 a2 paren0=", sp.factor(p9))

# Bp = 4 a2 n - 1
# Compare paren0 / Bp
ratio = sp.simplify(paren0 / (4 * a2 * n - 1))
print("paren0/Bp=", sp.factor(sp.together(ratio)))

# Exact division?
quo, rem = sp.div(
    sp.Poly(sp.expand(p9), n),
    sp.Poly(4 * a2 * n - 1, n),
    domain=sp.QQ[a2, s],
)
print("quo of 9a2 paren0 by Bp:", quo.as_expr())
print("rem:", rem.as_expr())

# So 9 a2 paren0 = quo * Bp + rem
# paren0 = quo * Bp / (9 a2) + rem/(9 a2)
# For Bp|paren (approx), need Bp|paren0 approximately
# rem/(9a2) is the obstruction

# With delta = zeta - zeta0, |delta|<1/(72 a2):
# paren = paren0 + 4 a2(24 a2 - 1) delta
# |4 a2(24 a2 - 1) delta| < 4 a2(24 a2 - 1)/(72 a2) = (24 a2 - 1)/18 < (24 a2)/18 = 4 a2 / 3

delta = sp.symbols("delta")
paren_d = sp.expand(paren0 + 4 * a2 * (24 * a2 - 1) * delta)
print("\ncorrection bound < 4 a2 / 3")

# For Bp to divide paren, since paren = paren0 + corr,
# and paren0 = [quo * Bp + rem]/(9 a2),
# 9 a2 paren = quo Bp + rem + 9 a2 * 4 a2(24 a2-1) delta
# = quo Bp + rem + 36 a2^2 (24 a2 - 1) delta

# Need Bp | paren, with gcd(Bp, 9 a2)=1 (when 3∤Bp), so Bp|9a2 paren, so
# Bp divides (rem + 36 a2^2 (24 a2 - 1) delta)

rem_e = rem.as_expr()
print("rem=", sp.factor(rem_e))
# rem is independent of n! 
# |rem + 36 a2^2 (24 a2-1) delta| must be >= |Bp| or 0 for Bp to divide it
# |36 a2^2 (24 a2-1) delta| < 36 a2^2 (24 a2-1)/(72 a2) = a2(24 a2-1)/2 = 12 a2^2 - a2/2

# So the divisible quantity has size about |rem| + O(a2^2)
print("rem size ~", rem_e)

# Expand rem
print("rem expanded=", sp.expand(rem_e))

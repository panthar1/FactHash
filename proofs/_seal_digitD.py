"""Gap-4: only digit-feasible D=a-4, B=a-3, Y=a-2. Kill D|W0 or cascade."""
import sympy as sp

a, s, k, v1 = sp.symbols("a s k v1", integer=True)
# From (x.b):
# v = s(634a - 120) - a^2 k
# kappa = 2a^3 s - 28 a^2 s - 2 a k + 142 a s + 960 s
# W0 = -m kappa + v, m=a-1
# W0 = -(a-2)*bracket
# bracket = 2a^3 s - 26 a^2 s - a k + 118 a s + 420 s

m = a - 1
v = s * (634 * a - 120) - a**2 * k
kappa = 2 * a**3 * s - 28 * a**2 * s - 2 * a * k + 142 * a * s + 960 * s
W0 = sp.expand(-m * kappa + v)
print("W0=", sp.factor(W0))
bracket = 2 * a**3 * s - 26 * a**2 * s - a * k + 118 * a * s + 420 * s
print("-(a-2)*bracket=", sp.factor(sp.expand(-(a - 2) * bracket)))
print("match", sp.expand(W0 + (a - 2) * bracket) == 0)

# D = a-4 digit-feasible. Need (a-4)|W0.
# W0 = -(a-2)*bracket, so (a-4)|((a-2)*bracket)
# Write bracket mod (a-4):
br_mod = sp.expand(bracket.subs(a, sp.symbols("t") + 4).subs(sp.symbols("t"), a - 4))
# simpler:
br_a4 = sp.rem(sp.Poly(bracket, a), sp.Poly(a - 4, a), domain=sp.QQ[s, k])
print("bracket mod (a-4)=", sp.factor(br_a4.as_expr()))

# a-2 mod (a-4) = 2
# So (a-2)*bracket ≡ 2 * br_a4 (mod a-4)
# (a-4)|W0 iff (a-4)|(2 * br_a4) since W0=-(a-2)bracket

# For a≡0 mod 4, a-4≡0 mod 4, v2(a-4)≥2, while 2 has v2=1, so need (a-4)/gcd(a-4,2) | br_a4
# i.e. (a-4)/2 | br_a4 when v2(a-4)=2? More carefully use exact division.

# br_a4 value:
# bracket at a=4: 2*64 s - 26*16 s - 4 k + 118*4 s + 420 s = 128s - 416s - 4k + 472s + 420s
# = (128-416+472+420)s - 4k = 604 s - 4k?
print("br at a=4:", sp.expand(bracket.subs(a, 4)))

# General rem: expand bracket = q(a)*(a-4) + rem
print("br_a4 expanded", sp.expand(br_a4.as_expr()))

# For even a=4 a1: use a=4 a1
a1 = sp.symbols("a1", integer=True)
W0_e = sp.expand(W0.subs(a, 4 * a1))
D = 4 * a1 - 4  # a-4 = 4(a1-1)
print("\nD=a-4=", D)
print("W0 for a=4a1:", sp.factor(W0_e))
# W0 / D 
quo, rem = sp.div(sp.Poly(W0_e, a1), sp.Poly(4 * a1 - 4, a1), domain=sp.QQ[s, k])
# 4a1-4=4(a1-1)
print("rem of W0 by 4(a1-1):", rem.as_expr())

# Better divide by (a1-1):
quo2, rem2 = sp.div(sp.Poly(W0_e, a1), sp.Poly(a1 - 1, a1), domain=sp.QQ[s, k])
print("W0/(a1-1) rem:", rem2.as_expr())
print("W0/(a1-1) quo:", sp.factor(quo2.as_expr()))

# So (a1-1)|W0 iff rem2=0. rem2 should be in s,k only.
# For full D=4(a1-1)|W0, need more.

# Also check B=a-3, Y=a-2 cascade when D|W0

"""Prove theta odd whenever v2(r)>=2 on a≡0 mod 4 gap-3 locus."""
import sympy as sp

a1, s, n, j, vf, kappa1 = sp.symbols("a1 s n j vf kappa1", integer=True)
a = 4 * a1
m = 4 * a1 - 1
v = 24 * s + a * vf
kappa = 72 * s + a * kappa1
B = a * n - 3
Y = a * j - 2
W = sp.expand(-m * kappa + (B + 1) * v)
theta = sp.expand((W - 4 * s * B * Y) / a)
print("theta=", theta)

# theta = kappa1 - 2 vf - 72 s + 32 n s + 12 j s - 16 a1 j n s - 4 a1 kappa1 + 4 a1 n vf
# Collect
print("theta collected:", sp.collect(sp.expand(theta), [kappa1, vf, s]))

# Mod 2:
# kappa1 - 0 - 0 + 0 + 0 - 0 - 0 + 0 = kappa1  when all even coeffs vanish mod 2
# 32n s even, 72s even, 2vf even, 16... even, 4... even
# 12 j s ≡ 0 mod 2
# So theta ≡ kappa1 (mod 2)

th2 = sp.Poly(sp.expand(theta), kappa1, vf, s, n, j, a1, modulus=2).as_expr()
print("theta mod 2 =", th2)

# So theta odd iff kappa1 odd.

# Now relate kappa1 to the kappa≡72s lift and bracket/B forms
# Exact kappa from d1:
# d1 = s(m-1)(m-2)(m-3)+v
# kappa = 2 d1 / a
P = (m - 1) * (m - 2) * (m - 3)
d1 = s * P + v
kappa_exact = sp.together(2 * d1 / a)
print("\nkappa_exact=", sp.factor(sp.together(kappa_exact.subs(m, 4 * a1 - 1))))
ke = sp.expand(kappa_exact.subs({m: 4 * a1 - 1, v: 24 * s + 4 * a1 * vf}))
print("ke=", sp.factor(ke))
# kappa1 = (kappa - 72 s)/a
k1 = sp.together((ke - 72 * s) / a)
print("kappa1=", sp.factor(sp.together(k1.subs(a, 4 * a1))))
k1e = sp.expand(k1.subs(a, 4 * a1))
print("kappa1 expand=", k1e)
print("kappa1 mod 2=", sp.Poly(k1e, a1, s, vf, modulus=2).as_expr())

# kappa1 ≡ ? mod 2
# If kappa1 always odd on excess, or relate to v2(W)

# W mod higher powers of 2
print("\nW=", W)
print("W mod 8:", sp.Poly(sp.expand(W), a1, s, n, j, vf, kappa1, modulus=8).as_expr())
print("W mod 4:", sp.Poly(sp.expand(W), a1, s, n, j, vf, kappa1, modulus=4).as_expr())

# On a=4a1 with a1 odd (a≡4 mod 8): 
# On a1 even (a≡0 mod 8):

# Use Y≡2 mod 4 (v2(Y)=1), B odd ≡1 or 3 mod 4
# r=W/(BY), v2(r)=v2(W)-1

# Express W in terms of theta: W = a theta + 4 s B Y
# v2(W) = v2(4 a1 theta + 4 s B Y) = 2 + v2(a1 theta + s B Y)
# v2(r) = 1 + v2(a1 theta + s B Y)
# Excess v2(r)>=2 iff v2(a1 theta + s B Y) >= 1 iff a1 theta + s B Y even

# B odd, Y≡2 mod 4 so Y/2 odd, s B Y: v2(s BY)=v2(s)+1
# a1 theta + s B Y even

# Case theta odd:
# a1 theta has parity a1 (mod 2)
# s B Y: Y even, so s B Y even. Always!
# So a1 theta + sBY ≡ a1 theta ≡ a1 (mod 2) when theta odd
# Excess needs this even: a1 even!
# So: theta odd + excess ⇒ a1 even (a≡0 mod 8)

# Case theta even:
# a1 theta even always, sBY even always, sum even always — excess possible for any a1

# For a|(r-4s): need v2(theta)>=1 (theta even) OR odd part of a divides (r-4s)/2^{v2}
# When theta odd: v2(r-4s)=v2(a)-1, a does not divide — KILLED
# When theta even: need further kill

# So OPEN: theta even + excess

# Prove theta never even on the Y|qv locus with factoradic constraints
# From kappa1 mod 2:

"""Prove u odd on a≡0 (mod 4) excess hits; analytic odd-composite Y|qv."""
import sympy as sp

a, s, n, j, v, u, w, m = sp.symbols("a s n j v u w m", integer=True)
# From (ix.d)(3):
# theta = -m u - 72 s + w(B+1) + 4 s (8 n - j B)
# B = a n - 3, Y = a j - 2
# Need parity of theta vs u when v2(r)>=2 excess

B = a * n - 3
Y = a * j - 2
theta = -m * u - 72 * s + w * (B + 1) + 4 * s * (8 * n - j * B)
print("theta=", sp.expand(theta))

# a=4 a1, m=a-1 odd
a1 = sp.symbols("a1", integer=True)
theta4 = sp.expand(theta.subs({a: 4 * a1, m: 4 * a1 - 1}))
print("theta(a=4a1)=", theta4)
# Mod 2:
print("theta mod 2:", sp.Poly(theta4, u, w, s, n, j, a1, modulus=2).as_expr())

# What are u, w in terms of v, kappa?
# Need the definitions of u, w from closed forms

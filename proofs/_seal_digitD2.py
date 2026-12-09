"""Seal gap-4: forced D=a-4 never divides W0 under secondary."""
import sympy as sp

a, s, vf, kappa1 = sp.symbols("a s vf kappa1", integer=True)
# v = -120 s + a vf, |v|<=a-5 so | -120s/a + vf | <= 1 - 5/a < 1
# Thus vf = round(120 s / a) uniquely when the window is nonempty.

# From a|N_H: kappa + 9 v + 120 s ≡ 0 (mod a)
# kappa = -9 v - 120 s + a kappa1  (kappa1 free for now)
# But also kappa = 2 (s P4 + v)/a * something? Primary packaging gives kappa even etc.

# W0 = -m kappa + v = -(a-1)kappa + v
v = -120 * s + a * vf
kappa = -9 * v - 120 * s + a * kappa1
kappa = sp.expand(kappa)
W0 = sp.expand(-(a - 1) * kappa + v)
print("kappa=", kappa)
print("W0=", sp.factor(W0))

# Rem W0 mod (a-4)
quo, rem = sp.div(sp.Poly(W0, a), sp.Poly(a - 4, a), domain=sp.QQ[s, vf, kappa1])
print("W0 mod (a-4)=", sp.factor(rem.as_expr()))
# For (a-4)|W0 need rem=0

rem_e = sp.expand(rem.as_expr())
print("rem=", rem_e)
# Solve rem=0
# Also use kappa from factoradic: on gap-4, d1 = s P4 + v with P4=(a-2)(a-3)(a-4)(a-5)
# and kappa = 2 d1 / a  when a|d1 (primary/secondary hybrid)
P4 = (a - 2) * (a - 3) * (a - 4) * (a - 5)
d1 = s * P4 + v
# a|d1 required for kappa=2d1/a integer in the c4 packaging
# d1 mod a = s P4 + v mod a
# P4 = (a-2)(a-3)(a-4)(a-5) ≡ (-2)(-3)(-4)(-5)=120 (mod a)
# d1 ≡ 120 s + v (mod a) = 120 s - 120 s + a vf = a vf ≡ 0 (mod a)
# So a|d1 ALWAYS when v=-120s+a vf! Nice.
kappa_d = 2 * d1 / a
kappa_d = sp.simplify(kappa_d)
print("\nkappa from d1=", sp.factor(sp.together(kappa_d)))

# Set kappa = kappa_d (the packaging kappa)
W0_d = sp.expand(-(a - 1) * kappa_d + v)
print("W0_d=", sp.factor(W0_d))
# This should match -(a-2)*bracket form

quo, rem = sp.div(
    sp.Poly(sp.expand(W0_d * a), a),  # clear den
    sp.Poly(a - 4, a),
    domain=sp.QQ[s, vf],
)
# W0_d = -(a-2)*Stuff/a from (x.f) area
print("W0_d*", sp.factor(sp.together(W0_d)))

# Exact: W0_d = -(a-2)*(2(a-1)s(a-3)(a-4)(a-5)+v)/a
Stuff = 2 * (a - 1) * s * (a - 3) * (a - 4) * (a - 5) + v
W0_check = -(a - 2) * Stuff / a
print("match W0", sp.simplify(W0_d - W0_check))

# (a-4)|W0_d: since W0_d = -(a-2)*Stuff/a,
# and Stuff = 2(a-1)s(a-3)(a-4)(a-5) + v = (a-4)*[...]+ v
# W0_d * a = -(a-2)*Stuff
# For a-4 to divide W0_d in Z: a-4 | W0_d.
# Note gcd(a-4, a)=gcd(-4,a)=gcd(4,a). For a≡0 mod 4, gcd=4.

a1, vf1 = sp.symbols("a1 vf1", integer=True)
# a=4 a1, v=-120s+4 a1 vf, with vf=2 vf1 for even case from knife
W0_a = sp.simplify(W0_d.subs(a, 4 * a1))
print("\nW0(a=4a1)=", sp.factor(sp.together(W0_a)))
D = 4 * a1 - 4  # = 4(a1-1)
# Clear: compute W0_a * (4 a1) / something to get integer poly
num, den = sp.fraction(sp.together(W0_a))
num = sp.expand(num)
den = sp.expand(den)
print("num=", sp.factor(num))
print("den=", den)
# W0 = num/den. Need D|W0 i.e. num/den = D * int, so num = D * den * int
# With den = a = 4 a1, D=4(a1-1):
# num / (4 a1) ≡ 0 mod 4(a1-1)
# i.e. num / (4 a1) = 4(a1-1) * T, num = 16 a1 (a1-1) T
# Equiv: num / (4 a1) divisible by 4(a1-1)
# Since we're in Z, check num/(4 a1) mod (a1-1) and mod 4.

# rem of num with respect to (a1-1), using v=-120s+4 a1 vf
num_v = sp.expand(num.subs(v, -120 * s + 4 * a1 * vf) if False else num)
# num already in s, vf from W0_a
print("num with symbols", num.free_symbols)

quo, rem = sp.div(sp.Poly(num, a1), sp.Poly(a1 - 1, a1), domain=sp.QQ[s, vf])
print("num mod (a1-1)=", rem.as_expr())
# For (a1-1)|W0 with W0=num/(4 a1), need (a1-1)|num since gcd(a1-1,4 a1)=gcd(a1-1,4)
# gcd(a1-1, a1)=1, gcd(a1-1,4) may be 1,2,or 4.

rem_e = rem.as_expr()
print("rem factor", sp.factor(rem_e))
# rem=0 for necessary condition when gcd(a1-1,4)=1

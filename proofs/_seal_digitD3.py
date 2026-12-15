"""Finish: D=a-4|W0 impossible under |v|<=a-5 for a=4a1>=12."""
import sympy as sp

a1, s, vf = sp.symbols("a1 s vf", integer=True)
W0 = -2 * (2 * a1 - 1) * (128 * a1**3 * s - 416 * a1**2 * s + 472 * a1 * s - 214 * s + vf)
D = 4 * (a1 - 1)

# W0 mod D via division in a1
# Also substitute vf near 30 s / a1: write  a1 vf = 30 s - eps, |eps| < a1 * (1 - 5/(4a1)) = a1 - 5/4
# From |4 a1 vf - 120 s| <= 4 a1 - 5
# |a1 vf - 30 s| <= (4 a1 - 5)/4 = a1 - 5/4
# Let delta = a1 vf - 30 s, |delta| <= a1 - 5/4
# vf = (30 s + delta)/a1
# For vf integer, a1| (30 s + delta)

W0_d = sp.expand(W0.subs(vf, (30 * s + sp.symbols("delta")) / a1))
print("W0 approx=", sp.factor(sp.together(W0_d)))

delta = sp.symbols("delta", integer=True)
num, den = sp.fraction(sp.together(W0.subs(vf, (30 * s + delta) / a1)))
num = sp.expand(num)
print("num=", sp.factor(num))
print("den=", den)
# den should be a1; W0 = num/a1 with num = -2(2a1-1)(128 a1^3 s - ... + (30s+delta)/... wait)

# Exact W0 with delta:
# inner = 128 a1^3 s - 416 a1^2 s + 472 a1 s - 214 s + (30 s + delta)/a1
# = (128 a1^4 s - 416 a1^3 s + 472 a1^2 s - 214 a1 s + 30 s + delta)/a1
inner_num = 128 * a1**4 * s - 416 * a1**3 * s + 472 * a1**2 * s - 214 * a1 * s + 30 * s + delta
W0_exact_num = -2 * (2 * a1 - 1) * inner_num  # W0 = W0_exact_num / a1
print("inner_num=", sp.factor(inner_num))

# D|W0 means a1 W0 = W0_exact_num / 1 is divisible by D? 
# W0 = W0_exact_num / a1, so D|W0 iff W0_exact_num / a1 = D * T iff W0_exact_num = D * a1 * T
# Since D=4(a1-1), need 4(a1-1) a1 | W0_exact_num? No: W0_exact_num = 4(a1-1) * a1 * T
# Yes.

# Simpler: W0 = -2(2a1-1) * inner_num / a1
# gcd(2a1-1, a1)=gcd(-1,a1)=1, so a1|inner_num for W0 in Z (true when vf int).
# D=4(a1-1)|W0.

# Compute W0_exact_num mod 4(a1-1) and mod a1 separately.

# First reduce inner_num mod (a1-1):
quo, rem = sp.div(sp.Poly(inner_num, a1), sp.Poly(a1 - 1, a1), domain=sp.QQ[s, delta])
print("inner_num mod (a1-1)=", rem.as_expr())
# At a1=1: inner = 128s - 416s + 472s - 214s + 30s + delta = (128-416+472-214+30)s + delta = 0*s + delta?
print("check", 128 - 416 + 472 - 214 + 30)

# rem = delta? Then W0_exact_num = -2(2a1-1)inner_num ≡ -2(2-1)delta = -2 delta (mod a1-1) if 2a1-1≡1
# For (a1-1)|W0_exact_num/(something)

# Direct: require W0/D integer. Scan formula:
# When delta=0 and a1|30s, vf=30s/a1:
# W0 = -2(2a1-1)(128 a1^3 s - 416 a1^2 s + 472 a1 s - 214 s + 30s/a1)
# still need a1|30s.

# BEST APPROACH: (a-4)|W0 with W0=-(a-2)*(2a^3 s-26a^2 s+118 a s-214 s+vf)
# Rem of Stuff = 2a^3s-26a^2s+118as-214s+vf mod (a-4):
Stuff = 2 * a1**0  # use a
a = sp.symbols("a", integer=True)
Stuff = 2 * a**3 * s - 26 * a**2 * s + 118 * a * s - 214 * s + vf
# Stuff mod (a-4) = Stuff(4) = 2*64 s - 26*16 s + 118*4 s - 214 s + vf = 128s - 416s + 472s - 214s + vf
# = (128-416+472-214)s + vf = (-30)s + vf? 128-416=-288; -288+472=184; 184-214=-30.
# So Stuff ≡ vf - 30 s (mod a-4)

# W0 = -(a-2)*Stuff
# a-2 ≡ 2 (mod a-4)
# W0 ≡ -2 (vf - 30 s) (mod a-4)

# Therefore (a-4)|W0 iff (a-4)|2(vf - 30 s)
# I.e. 2(vf - 30 s) = (a-4) * L for some L.

# Now |v|<=a-5: |a vf - 120 s| <= a-5
# Want to relate vf - 30 s.

# Note 30 s = 120 s / 4. For a=4 a1:
# (a-4)|2(vf-30s) means 4(a1-1)|2(vf-30s) i.e. 2(a1-1)|(vf-30s)
# So vf - 30 s = 2(a1-1) L for some L.

# |a vf - 120 s| <= a-5
# a vf - 120 s = 4 a1 vf - 120 s = 4(a1 vf - 30 s)
# |4(a1 vf - 30 s)| <= 4 a1 - 5
# |a1 vf - 30 s| <= a1 - 5/4

# vf - 30 s = 2(a1-1)L
# Then a1 vf - 30 s = a1(30 s + 2(a1-1)L) - 30 s = 30 s a1 + 2 a1 (a1-1) L - 30 s
# = 30 s (a1 - 1) + 2 a1 (a1 - 1) L
# = (a1 - 1)(30 s + 2 a1 L)

# |a1 vf - 30 s| = |a1-1| |30 s + 2 a1 L| <= a1 - 5/4

# For a1 >= 2, |a1-1| >= 1. If a1 > 2, |a1-1| >= 2, then
# |30 s + 2 a1 L| <= (a1 - 5/4)/(a1 - 1) < 1 for a1 >= 2?
# (a1 - 5/4)/(a1 - 1) = 1 - (1/4)/(a1-1) < 1
# So |30 s + 2 a1 L| = 0 is the only integer possibility!
# Thus 30 s + 2 a1 L = 0, so L = -30 s / (2 a1) = -15 s / a1
# L must be integer ⇒ a1 | 15 s.

# Also |a1 vf - 30 s| = 0, so a1 vf = 30 s, vf = 30 s / a1.

# Then L = -15 s / a1, and vf = 30 s / a1.
# From vf - 30 s = 2(a1-1)L:
# 30s/a1 - 30s = 2(a1-1)(-15s/a1)
# 30s(1/a1 - 1) = -30s(a1-1)/a1
# 30s(1-a1)/a1 = -30s(a1-1)/a1
# Yes identity. So the ONLY candidates are when a1|15s and a1|30s (same), vf=30s/a1,
# and |a1 vf - 30 s|=0 <= a1-5/4 OK.

# Now plug into W0 and check D|W0 (should hold for the (a1-1) part) and full 4(a1-1)|W0,
# then continue cascade with B=a-3, Y=a-2.

print("\n=== residual a1|15s case ===")
# vf = 30 s / a1, assume a1|30s, write s = a1 s1 / gcd? Let 30 s = a1 vf exactly.
# W0 = -2(2a1-1)(128 a1^3 s - 416 a1^2 s + 472 a1 s - 214 s + 30s/a1)
# = -2(2a1-1)/a1 * (128 a1^4 s - 416 a1^3 s + 472 a1^2 s - 214 a1 s + 30 s)

poly = 128 * a1**4 * s - 416 * a1**3 * s + 472 * a1**2 * s - 214 * a1 * s + 30 * s
print("poly=", sp.factor(poly))
W0c = -2 * (2 * a1 - 1) * poly / a1
print("W0=", sp.factor(sp.together(W0c)))

# D=4(a1-1). Check W0/D
ratio = sp.simplify(W0c / (4 * (a1 - 1)))
print("W0/D=", sp.factor(sp.together(ratio)))

# For a1>=2, factor (a1-1) in poly?
print("poly mod (a1-1)=", sp.expand(poly.subs(a1, 1)))
# poly(1)=128s-416s+472s-214s+30s=(128-416+472-214+30)s=0. Yes (a1-1)|poly.

# So W0/D is... 
# Also need B=a-3=4a1-3 |(qD+v), Y=a-2=4a1-2|qB.

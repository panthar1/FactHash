"""Analytic 3∥a1 seal: unique z1 vs congruence; 3|Bp => t≡-1 or 3∤t."""
import sympy as sp

a2, s, n, z1, Bp1 = sp.symbols("a2 s n z1 Bp1", integer=True)

# H4 mod higher powers of 3
H4 = (
    288 * a2**2 * n * z1
    + 144 * a2**2 * s
    - 7608 * a2 * n * s
    - 156 * a2 * s
    - 48 * a2 * z1
    + 110 * n * s
    + 1327 * s
    - z1
)
Bp = 4 * a2 * n - 1

# When 3|Bp: n = (3 Bp1 + 1)/(4 a2), substitute
H4_3 = sp.expand(H4.subs(n, (3 * Bp1 + 1) / (4 * a2)))
print("H4 on 3|Bp:", sp.together(H4_3))
# Clear: H4 * 4 a2 should be poly
H4c = sp.expand(H4 * 4 * a2)
H4c_3 = sp.expand(H4c.subs(n, (3 * Bp1 + 1) / (4 * a2)))
print("4a2 H4:", sp.factor(sp.together(H4c_3)))

# t = H4/Bp = H4/(3 Bp1)
# Also use z1 = (317 s - vf1)/(12 a2), vf1 near 5s/a2
vf1 = sp.symbols("vf1", integer=True)
H4_vf = sp.expand(H4_3.subs(z1, (317 * s - vf1) / (12 * a2)))
print("\nH4(vf1):", sp.factor(sp.together(H4_vf)))
num, den = sp.fraction(sp.together(H4_vf))
num = sp.expand(num)
print("num=", sp.factor(num))
print("den=", den)

# t = H4/(3 Bp1) = num/(den * 3 Bp1)
# For 3∤t need v3(num) = v3(den*3*Bp1) exactly when den*3*Bp1 | num,
# or show num/(den*3*Bp1) ≢ 0 mod 3.

# From seal_3par: t+1 = num_tp / (36 Bp1 a2) with
# num_tp = -216 Bp1 a2 vf1 + 36 Bp1 a2 + 990 Bp1 s + 1728 a2^3 s - 1872 a2^2 s + 708 a2 s - 24 a2 vf1 + 13 s + vf1
# And H4+Bp = num_tp/(12 a2), Bp=3 Bp1, so
# 3 Bp1 (t+1) = num_tp/(12 a2)
# t+1 = num_tp/(36 Bp1 a2)

num_tp = (
    -216 * Bp1 * a2 * vf1
    + 36 * Bp1 * a2
    + 990 * Bp1 * s
    + 1728 * a2**3 * s
    - 1872 * a2**2 * s
    + 708 * a2 * s
    - 24 * a2 * vf1
    + 13 * s
    + vf1
)
# Group by vf1 and not
print("\nnum_tp=", sp.collect(sp.expand(num_tp), vf1))

# Write vf1 = 5 s / a2 + Delta/(24 a2) with |Delta| <= 12 a2 - 5
# More: 24 a2 vf1 = 120 s + Delta, so vf1 = (120 s + Delta)/(24 a2)
Delta = sp.symbols("Delta", integer=True)
num_D = sp.expand(num_tp.subs(vf1, (120 * s + Delta) / (24 * a2)))
print("num_tp(Delta)=", sp.factor(sp.together(num_D)))
nd, dd = sp.fraction(sp.together(num_D))
print("nd=", sp.factor(sp.expand(nd)))
print("dd=", dd)

# t+1 = num_tp/(36 Bp1 a2) = nd/(dd * 36 Bp1 a2)
# Want to show 3∤t i.e. t+1 ≡ 1 (mod 3) OR show v3(t)=0 another way.

# Since Bp|H4 on DB and we're on integer locus, t integer.
# Key: show num_tp / (12 a2) = H4+Bp ≡ 0 (mod 9) when 3|Bp?
# If H4+Bp ≡ 0 (mod 9) and Bp ≡ 0 (mod 3) but Bp ≢ 0 (mod 9), then
# Bp(t+1)≡0 (mod 9) ⇒ t+1 ≡ 0 (mod 3) ⇒ t≡-1 ⇒ 3∤t.  *** SAME AS 9|a1 ***

# So prove: when 3∥a1 and 3|Bp (with 3∤a2), one has 9|(H4+Bp).

# H4+Bp = num_tp/(12 a2). Need 9 | num_tp/(12 a2) in Z, i.e. num_tp / (12 a2) ≡ 0 (mod 9)
# Since 12 a2 = 4*3 a2 and 3∤a2, v3(12 a2)=1, so need v3(num_tp) ≥ 1+2 = 3, i.e. 27|num_tp?
# Wait carefully: H4+Bp is integer. 9|(H4+Bp) means v3(H4+Bp)≥2.
# H4+Bp = num_tp/(12 a2), v3(12 a2)=1, so need v3(num_tp) ≥ 3.

print("\n=== 3-adic of num_tp ===")
# Reduce num_tp mod 27 with 3|Bp => Bp1 integer, and relations on vf1,s,a2
# a2 ≢ 0 (mod 3). vf1 ≡ 2s (mod 3) from earlier (317s - vf1 = 12 a2 z1 ≡ 0 mod 3;
# 317≡2, so 2s ≡ vf1 mod 3).

# Mod 9: use 24 a2 vf1 ≡ 120 s + Delta, |Delta|<12 a2
# Reduce nd mod 27*dd or work with integers.

# Substitute Delta and clear:
# nd = ? from above
nd_exp = sp.expand(nd)
print("nd expanded=", nd_exp)
# Factor out obvious 3s
print("nd /3 =", sp.factor(nd_exp / 3))
print("nd /9 =", sp.factor(nd_exp / 9))
print("nd /27=", sp.factor(nd_exp / 27))

# nd should be examined mod 27 under constraints
# Bp = 3 Bp1, and 4 a2 n = 3 Bp1 + 1, n integer
# Also Delta = 24(317 a2 s - 5 s - 12 a2^2 z1) from seal2

# Express everything in a2,s,z1,Bp1 without vf1/Delta
num_tp_z = sp.expand(
    num_tp.subs(vf1, 317 * s - 12 * a2 * z1)
)
print("\nnum_tp(z1)=", sp.factor(num_tp_z))
print("num_tp(z1)/3=", sp.factor(num_tp_z / 3))
print("num_tp(z1)/9=", sp.factor(num_tp_z / 9))
print("num_tp(z1)/27=", sp.factor(num_tp_z / 27))

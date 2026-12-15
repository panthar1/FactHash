"""H4 mod 9 on 3|Bp: show H4≢0 mod 9 (i.e. v3(H4)=1=v3(Bp))."""
import sympy as sp

a2, s, eps, Bp1 = sp.symbols("a2 s eps Bp1", integer=True)
z1 = ((317 * a2 - 5) * s + eps) / (12 * a2**2)
n = (3 * Bp1 + 1) / (4 * a2)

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
H4s = sp.together(sp.expand(H4))
print("H4=", sp.factor(H4s))
num, den = sp.fraction(H4s)
num = sp.expand(num)
den = sp.expand(den)
print("den=", den)
print("num=", sp.factor(num))

# H4 = num/den. den = 48 a2^3? Check v3(den) and v3(num)
print("den factor=", sp.factor(den))
# For H4 ≢ 0 mod 9: v3(num/den)=0? No we want v3(H4)=1.
# H4 = Bp * t = 3 Bp1 * t. If 3∤t and 3∤Bp1, v3(H4)=1.
# Equivalent: H4/3 is integer not divisible by 3.
# H4/3 = num/(3 den). 

# Reduce num mod 27 or 81 given 3∤a2
# Write num = num0 + eps * num_eps
print("num collect eps:", sp.collect(num, eps))

ne0 = sp.expand(num.subs(eps, 0))
nec = sp.expand(sp.diff(num, eps))  # coefficient of eps (linear)
print("nec=", sp.factor(nec))
print("ne0=", sp.factor(ne0))
print("ne0/3=", sp.factor(ne0/3))
print("ne0/9=", sp.factor(ne0/9))
print("ne0/27=", sp.factor(ne0/27))
print("nec/3=", sp.factor(nec/3))
print("nec/9=", sp.factor(nec/9))

# den = 48 a2^3 = 16*3 a2^3, v3(den)=1 if 3∤a2
# num = ne0 + eps*nec
# H4 = num/(48 a2^3)
# v3(H4) = v3(num) - 1
# Want v3(H4)=1 ⇒ v3(num)=2 ⇒ 9|num but 27∤num (or at least 9|num for v3≥1 for H4... wait)
# v3(H4)≥1 always since 3|Bp and Bp|H4.
# So v3(num)-1 ≥ 1 ⇒ v3(num)≥2 always on DB.
# Want v3(H4)=1 ⇒ v3(num)=2 exactly ⇒ 9|num, 27∤num.

# Actually proving v3=1 exactly: show 27∤num (given we know 9|num from DB).
# OR show H4/3 ≢ 0 mod 3, i.e. num/(3 den) ≢ 0 mod 3
# num/(3*48 a2^3) = num/(144 a2^3)
# Since 3∤(48/3? 48=16*3, den=48 a2^3, 3 den = 144 a2^3, v3(3den)=2
# H4/3 = num/(3 den), v3(H4/3)=v3(num)-2
# Want v3(H4/3)=0 i.e. v3(num)=2

# Simpler computational identity: evaluate (H4/3) mod 3 = H4/3 mod 3
# Using that a2 invertible mod 3

# Reduce ne0 + eps*nec mod 27, with eps bound - not a congruence.
# Use vf1 ≡ ? mod 9 from the window.

# Key: eps = 12 a2^2 z1 - (317 a2 - 5)s, and z1 integer, so
# eps ≡ -(317 a2 - 5)s (mod 12 a2^2) — exact equality with the chosen z1.

# Try: express everything in vf1 where vf1 = 317 s - 12 a2 z1 (integer)
vf1 = 317 * s - 12 * a2 * z1
# But z1 still in terms of eps: vf1 = 317 s - ((317 a2 - 5)s + eps)/a2
# = 317 s - (317 a2 - 5)s/a2 - eps/a2
# = [317 s a2 - (317 a2 - 5)s - eps]/a2 = (5 s - eps)/a2
# So eps = 5 s - a2 vf1, and |eps|<a2/2 ⇒ |5s - a2 vf1| < a2/2
# ⇒ vf1 = round(5s/a2) uniquely!

print("\neps = 5s - a2 vf1 relation check:")
# From z1=(317s-vf1)/(12 a2) and eps=12 a2^2 z1-(317a2-5)s:
# eps= a2(317s-vf1)-(317a2-5)s = 317 a2 s - a2 vf1 - 317 a2 s + 5 s = 5s - a2 vf1
# YES! eps = 5s - a2 vf1

# |5s - a2 vf1| < a2/2 - 5/24 < a2/2
# So vf1 is the UNIQUE integer with |vf1 - 5s/a2| < 1/2 - 5/(24 a2) < 1/2
# i.e. vf1 = round(5s/a2) (strictly unique)

# Substitute eps = 5s - a2 vf1 into num:
vf1 = sp.symbols("vf1", integer=True)
num_v = sp.expand(num.subs(eps, 5 * s - a2 * vf1))
print("num(vf1)=", sp.factor(num_v))
print("num(vf1)/9=", sp.factor(num_v / 9))
print("num(vf1)/27=", sp.factor(num_v / 27))

# t = H4/(3 Bp1) = num_v / (3 Bp1 * 48 a2^3) = num_v / (144 Bp1 a2^3)
# Show num_v / (144 Bp1 a2^3) ≢ 0 (mod 3)
# i.e. v3(num_v) = v3(144 Bp1 a2^3) = v3(144)+v3(Bp1)+v3(a2^3) = 2 + 0 + 0 = 2
# 144=16*9, v3=2. Yes want v3(num_v)=2.

"""Uniform gap-4: forced Y=a-2,B=a-3,D=a-4; D|W0 => v=0; a|(r-5s) impossible."""
import sympy as sp

a, s = sp.symbols("a s", integer=True, positive=True)
# On v=0, vf=120s/a (so a|120s), W0=-(a-2)*(2a^3s-26a^2s+118as-214s)
# Actually Stuff with vf=120s/a:
# From W0=-(a-2)*(2a^3s-26a^2s+118as-214s+vf)
# Better use closed form with v=0:
# kappa=2(s P4)/a with P4=(a-2)(a-3)(a-4)(a-5), v=0
# W0=-m kappa = -(a-1)*2*s*P4/a

P4 = (a - 2) * (a - 3) * (a - 4) * (a - 5)
W0 = sp.simplify(-(a - 1) * 2 * s * P4 / a)
print("W0=", sp.factor(W0))
D = a - 4
qD = sp.simplify(W0 / D)
print("qD=", sp.factor(qD))
# B=a-3, v=0: qB = qD/B
B = a - 3
qB = sp.simplify(qD / B)
print("qB=", sp.factor(qB))
Y = a - 2
r = sp.simplify(qB / Y)
print("r=", sp.factor(r))
# r-5s
diff = sp.factor(sp.together(r - 5 * s))
print("r-5s=", diff)
# (r-5s)/a
print("(r-5s)/a=", sp.factor(sp.together(diff / a)))

# Exact formulas when a|120s and D|W0 (auto when v=0?):
# Check D|W0 when v=0:
# W0 = -2s(a-1)(a-2)(a-3)(a-4)(a-5)/a
# W0/D = -2s(a-1)(a-2)(a-3)(a-5)/a
# Need a|2s(a-1)(a-2)(a-3)(a-5). Since a|(120s) and gcd(a,a-j)=gcd(a,j):
# gcd(a,a-1)=1, gcd(a,a-2)=gcd(a,2), gcd(a,a-3)=gcd(a,3), gcd(a,a-5)=gcd(a,5).

r_exact = -2 * s * (a - 1) * (a - 5) / a
# From print: r should be that if Y|qB
print("expected r", sp.factor(r_exact))

# r-5s = -2s(a-1)(a-5)/a - 5s = -s[2(a-1)(a-5) + 5a]/a
# 2(a-1)(a-5)+5a = 2(a^2-6a+5)+5a = 2a^2 - 12a + 10 + 5a = 2a^2 - 7a + 10
# (r-5s)/a = -s(2a^2-7a+10)/a^2

poly = 2 * a**2 - 7 * a + 10
print("poly=", poly)
print("gcd style: poly mod a =", 10)

# a^2 | s poly for a|(r-5s) (up to sign), with a|120 s.
# gcd(a, poly)=gcd(a,10). So a/gcd(a,10) must divide s appropriately.

# Write a = g b with g=gcd(a,10), gcd(b,10)=1? Not quite if 4|a etc.
# Valuation: for p|a, need 2 v_p(a) <= v_p(s) + v_p(poly)

# Size kill like before:
# Let g=gcd(a, poly)=gcd(a,10). Then a^2 / g must divide s * (poly/g), and gcd(a/g? 
# Since poly/g may still share factors with a only through g's primes.

# Simplest size: s poly / a^2 ∈ Z ⇒ |s| >= a^2 / poly ≈ a^2 / (2a^2) = 1/2, weak.

# Use: a|120s ⇒ s = a t / d with d|120... 
# From a^2 | s poly and gcd(a,poly)|10:
# a / gcd(a,10) | s, roughly a_odd_part large.

# Write required: s = a^2 u / gcd(a^2, poly)_content
# Minimal |s| when u=1 and max cancellation gcd(a^2,poly)=gcd(a,10):
# min |s| = a^2 / gcd(a,10) / (something with poly)? 

# Actually s poly = a^2 T. Min positive s when T=poly/gcd(poly,a^2), s=a^2/gcd(poly,a^2).
# gcd(poly,a^2)=gcd(10,a) since poly≡10 mod a? poly=2a^2-7a+10≡10 (mod a).
# Yes gcd(a,poly)=gcd(a,10).
# Does gcd(a^2,poly)=gcd(a,10)? Yes if no squared factors: need v_p(poly)=1 for p|gcd(a,10).
# For p=2: poly=2a^2-7a+10. If 2|a, poly ≡ 10 ≡ 2 (mod 4)? a=2mod4: 2*4-7*2+10=8-14+10=4≡0 mod4, could be higher.
# a≡0 mod4: 2a^2≡0 mod16, -7a≡0 mod4, +10. Analyze separately.

# SIZE: s >= a^2 / |poly| is wrong direction.
# From s = a^2 T / poly, for s to be int, poly|a^2 T.

# Use a|120s and a^2|s poly:
# Let s = (a / gcd(a,120)) * s1  minimally from a|120s... 

# CONTRADICTION via s < a-1 (=m):
# From a^2 | s poly <= s * poly for poly>0 (a>=5: 2a^2-7a+10>0)
# a^2 <= s poly < (a-1) poly = (a-1)(2a^2-7a+10)
# a^2 < (a-1)(2a^2-7a+10) always true - no contradiction!

# Need stronger: combine a|120s so s has limited multiples.

# s = a k / g where g|120 and g = gcd(a,120), k such that... 
# Standard: s = a * x / gcd(a,120) * something. The general solution of a|120s is 
# s = (a / gcd(a,120)) * t  for t integer? 
# a|120s ⇔ (a/gcd(a,120)) | (120/gcd(a,120)) s ⇔ (a/gcd)|s since a/gcd coprime to 120/gcd.
# Yes: a/gcd(a,120) | s.
# Let a' = a/gcd(a,120). Then a'|s, s=a' s'.
# Now a^2 | s poly = a' s' poly
# a^2 / gcd(a^2, a' poly) | s'

# Since a' | a, a = a' * gcd(a,120), a^2 = a'^2 * gcd^2.
# a^2 | a' s' poly ⇒ a' * gcd^2 | s' poly  (divide one a')
# Since gcd(a', 120)=1, gcd(a', poly)=gcd(a',10)=1 (because a' coprime to 2,3,5 as divisor of a/gcd(a,120) and 120=2^3*3*5).
# Actually a' could be coprime to 10: yes gcd(a',120)=1 ⇒ gcd(a',2)=gcd(a',3)=gcd(a',5)=1 ⇒ gcd(a',10)=1.
# Thus gcd(a', poly)=1, so a' | s' from a' gcd^2 | s' poly? We have a' * gcd(a,120)^2 | s' poly, and gcd(a',poly)=1 so a'|s'.

# Thus a'|s' and s=a' s' ⇒ a'^2 | s.
# Also gcd^2 | s' poly.

# Then s >= a'^2.
# m = a-1. Need a'^2 < a for possibility.

# a' = a/gcd(a,120). Maximize gcd to minimize a'.
# If gcd(a,120)=120, a'=a/120, s>=a^2/14400, compare to a.

print("\n=== size with a'=a/gcd(a,120) ===")
# Also need gcd(a,120)^2 | s' poly with s'=s/a' >= a'.

# Full: a' * G^2 | s' poly with G=gcd(a,120), and a'|s', let s'=a' s2, s=a'^2 s2
# Then a' G^2 | a' s2 poly ⇒ G^2 | s2 poly
# Min s2: need G^2 | s2 poly. Since gcd(G, a')=1 and G|120=2^3*3*5, and poly≡10 mod a so mod G.

G = sp.symbols("G")
# Numeric scan for contradictions
import math

def min_s(a):
    G = math.gcd(a, 120)
    ap = a // G
    # s = ap^2 s2 with G^2 | s2 * poly
    poly = 2*a*a - 7*a + 10
    # min s2>0 with G^2 | s2*poly and s=ap^2 s2 < a  (s < m =a-1, use <a)
    g2 = G * G
    # s2 * poly ≡ 0 mod g2
    # s2 ≡ 0 mod (g2 / gcd(g2, poly))
    need = g2 // math.gcd(g2, abs(poly))
    s2 = need  # minimal positive
    return ap * ap * s2, ap, G, need, poly

print("examples:")
for av in [7, 11, 12, 13, 15, 16, 20, 24, 30, 36, 48, 60, 120, 180, 240]:
    ms, ap, G, need, poly = min_s(av)
    print(f"a={av}: min_s={ms}, m={av-1}, ap={ap}, G={G}, need_s2={need}, impossible={ms>=av-1}")

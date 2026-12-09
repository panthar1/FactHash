"""Prove a∤(r-5s) on the v=0 digit-forced residual."""
import sympy as sp
import math

a1, s, u = sp.symbols("a1 s u", integer=True, positive=True)
poly = 16 * a1**2 - 14 * a1 + 5

# Need 8 a1^2 | s * poly, with a1|30 s, and 2 a1 | s(4a1-5)(4a1-1) (Y|qB)

# gcd(a1^2, poly): since poly = 16 a1^2 - 14 a1 + 5,
# gcd(a1, poly) = gcd(a1, 5).
# Hence gcd(a1^2, poly) = gcd(a1, 5)  (because any p^2||a1 with p|poly would need p|5)

def gcd_a1_poly_powers(a1v):
    return math.gcd(a1v, 5)


# So s * poly / (8 a1^2) in Z iff s / (8 a1^2 / gcd(a1^2, poly)) * (poly/gcd) in Z
# Since poly/gcd coprime to a1 (mostly), need:
# 8 a1^2 / gcd(a1^2, poly) | s * (poly/gcd) with the poly/gcd part canceling only gcd content

# Cleaner valuation proof:
# Let g = gcd(a1, 5) ∈ {1,5}.
# Write a1 = g * b. Then gcd(b, poly)=1? 
# poly = 16 g^2 b^2 - 14 g b + 5. Mod b: ≡ 5 (mod b). gcd(b,5)|g? Since b=a1/g and g=gcd(a1,5), gcd(b,5)=1. So gcd(b,poly)=1.

# 8 a1^2 | s poly ⇒ 8 g^2 b^2 | s poly
# Since gcd(b, poly)=1, b^2 | s.
# Also a1|30s ⇒ g b | 30 s.

# So b^2 | s and g b | 30 s.
# Write s = b^2 s2.
# Then g b | 30 b^2 s2 ⇒ g | 30 b s2. Since gcd(g,b)=1 (g|5, gcd(b,5)=1), g|30 s2.
# g∈{1,5},  g|30 always. So OK: always true for s2!

# Wait: g b | 30 b^2 s2 ⇒ g | 30 b s2, yes gcd(g,b)=1 so g|30 s2. And g|30. So s2 free from this!

# Only constraint from a1|30s with s=b^2 s2:
# g b | 30 b^2 s2 ⇒ g|30 b s2 ⇒ g|30 s2. OK automatically if g|30.

# And 8 g^2 b^2 | s poly = b^2 s2 poly
# ⇒ 8 g^2 | s2 poly
# With gcd(b,poly)=1 already used. Now s2 poly / (8 g^2) ∈ Z.

# Also Y|qB: 2 a1 | s(4a1-5)(4a1-1) = 2 g b | b^2 s2 (4gb-5)(4gb-1)
# ⇒ g | b s2 (4gb-5)(4gb-1)  (divide 2? carefully)
# 2 g b | b^2 s2 (4gb-5)(4gb-1)
# Divide both by b (b>0): 2 g | b s2 (4gb-5)(4gb-1)
# gcd(g,b)=1, so 2g | s2 (4gb-5)(4gb-1) * (portion of b)? 
# 2g | b * [s2 (4gb-5)(4gb-1)]. Since gcd(g,b)=1, g|s2(4gb-5)(4gb-1).
# And v2: need v2(b)+v2(s2)+v2(odds) ≥ 1 + v2(g)=1.

# Main: 8 g^2 | s2 poly.
# g=1: 8|s2 poly. poly odd, so 8|s2. s2≥8, s=b^2 s2≥8.
# g=5: 8*25=200 | s2 poly. poly = 16*25 b^2 - 14*5 b + 5 = 400 b^2 - 70 b + 5 = 5(80 b^2 - 14 b + 1)
# 80b^2-14b+1 is odd, not div by 5? mod 5: 1 (mod 5). So v5(poly)=1.
# 200=8*25 | s2 poly ⇒ v5(s2)+v5(poly)≥2 ⇒ v5(s2)+1≥2 ⇒ 5|s2.
# And 8|s2 poly ⇒ 8|s2.

# Also need (r-5s)/a = -s poly/(8 a1^2) = -b^2 s2 poly / (8 g^2 b^2) = -s2 poly/(8 g^2)
# which is integer by above. So a|(r-5s) EQUIVALENT to 8 g^2 | s2 poly!

# I was wrong that HIT count is 0 - maybe my check required a1|30s AND Y|qB AND a|r-5s,
# but with s=b^2 s2, a1=g b |30 s = 30 b^2 s2.
# For g=1: b|30 b^2 s2 always; need b|30 s? a1=b|30 s = 30 b^2 s2 always true!

# WAIT. If b^2|s and a1=b (g=1), then a1|30s automatically!
# So the residual for a|(r-5s) is just: write a1=b (5∤a1), s=b^2 s2 with 8|s2, and Y|qB, and s<m.

# Then HIT should exist? But scan found 0. So Y|qB or s<m kills them.

# Check Y|qB with s=b^2 s2, a1=b:
# 2 b | b^2 s2 (4b-5)(4b-1)
# 2 | b s2 (4b-5)(4b-1)
# (4b-5)(4b-1) odd always. So 2 | b s2.
# If b odd: 2|s2. But we need 8|s2 from a|(r-5s), stronger.
# If b even: OK for the factor 2.

# So a|(r-5s) + digit cascade reduces to s = a1^2 s2 with 8|s2 (when 5∤a1), s < 4 a1 - 1.
# s = a1^2 s2 < 4 a1 - 1.
# a1^2 s2 < 4 a1 ⇒ a1 s2 < 4 ⇒ since s2≥8, a1*8 < 4 ⇒ a1 < 0.5 impossible!

# *** CONTRADICTION! ***
# s2 ≥ 8, s ≥ 8 a1^2 ≥ 8*4 = 32 for a1≥2, but m = 4 a1 - 1 ≤ 4 a1, and 8 a1^2 ≤ 4 a1 ⇒ 2 a1 ≤ 1 impossible for a1≥1.

print("=== Case 5∤a1: s≥8 a1^2 vs m=4a1-1 ===")
print("8 a1^2 < 4 a1 - 1? for a1>=2:", [(a1v, 8*a1v**2, 4*a1v-1) for a1v in range(2, 6)])

# Case 5|a1: a1=5b, gcd(b,5)=1, s=b^2 s2, 8|s2, 5|s2 so 40|s2, s2≥40
# s = b^2 s2 ≥ 40 b^2
# m = 4 a1 - 1 = 20 b - 1
# 40 b^2 < 20 b - 1 ⇒ 40 b < 20 - 1/b ⇒ impossible for b≥1

print("=== Case 5|a1: s≥40 b^2 vs m=20b-1 ===")
print("impossible for b>=1")

# What about a1=1 (g=1,b=1)? s≥8, m=3, gap-4 needs m>=5, a=4, m=3 too small.
# a1=5, b=1,g=5: s≥40, m=19, 40<19 false.

print("\nAll cases impossible for m>=5")

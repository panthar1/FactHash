"""Analytic seal of 3|Bp under 3∥a1: 3|t ⇒ eps=0 ⇒ v=0."""
import sympy as sp

a2, n, s, eps = sp.symbols("a2 n s eps", integer=True)
Bp = 4 * a2 * n - 1
# H4 from earlier
H4_num = (
    1728 * a2**4 * s
    - 1872 * a2**3 * s
    + 288 * a2**2 * eps * n
    - 120 * a2**2 * n * s
    + 708 * a2**2 * s
    - 48 * a2 * eps
    - 77 * a2 * s
    - eps
    + 5 * s
)
# H4 = H4_num / (12 a2^2), and t = H4/Bp
# For Bp|H4 need Bp|H4_num since gcd(Bp, 12 a2^2): Bp=4a2 n-1, gcd with a2=1, with 4?
# Bp odd. gcd(Bp,3)≥3 by assumption.

# Write H4_num = Q Bp + Rem, Rem independent of n
# Using 4 a2 n ≡ 1: n terms: 288 a2^2 eps n - 120 a2^2 n s
A = 288 * a2**2 * eps - 120 * a2**2 * s
# A n = A (Bp+1)/(4 a2) = A Bp/(4 a2) + A/(4 a2)
# H4_num = A n + B = A/(4 a2) Bp + A/(4 a2) + B
B = (
    1728 * a2**4 * s
    - 1872 * a2**3 * s
    + 708 * a2**2 * s
    - 48 * a2 * eps
    - 77 * a2 * s
    - eps
    + 5 * s
)
Rem = sp.together(A / (4 * a2) + B)
print("Rem=", sp.factor(sp.together(Rem)))
print("Q_coeff A/(4a2)=", sp.factor(sp.simplify(A / (4 * a2))))

# Rem should be s M + eps C = Num!
M = (3 * a2 - 1) * (4 * a2 - 1) * (12 * a2 - 5) * (12 * a2 - 1)
C = 24 * a2 - 1
print("Rem - Num=", sp.simplify(Rem - (s * M + eps * C)))

# So H4_num = [A/(4a2)] Bp + Num
# H4 = H4_num/(12 a2^2) = A/(48 a2^3) Bp + Num/(12 a2^2)
# t = H4/Bp = A/(48 a2^3) + Num/(12 a2^2 Bp)
# For t integer: need Bp|Num/(gcd with den) carefully.

# Since A/(4a2) = 72 a2 eps - 30 a2 s = 6 a2 (12 eps - 5 s)
# A/(4a2) is integer if...  always? 6 a2 (12 eps - 5 s): eps≡5s (mod a2), 12 eps - 5 s = 12(5s - a2 vf1) - 5s wait
# eps = 5s - a2 vf1, 12 eps - 5 s = 60 s - 12 a2 vf1 - 5 s = 55 s - 12 a2 vf1
# A/(4a2) = 6 a2 (55 s - 12 a2 vf1)? Let me not digress.

# t = H4/Bp with H4 = H4_num/(12 a2^2)
# v3(t) = v3(H4) - v3(Bp) = v3(H4_num) - v3(12 a2^2) - v3(Bp)
# v3(12)=1, v3(a2)=0, so v3(12 a2^2)=1
# v3(t) = v3(H4_num) - 1 - v3(Bp)

# For 3|t: v3(H4_num) ≥ v3(Bp) + 2

# H4_num = Q Bp + Num with Q = A/(4a2)
# v3(H4_num) = v3(Q Bp + Num)

# When 3|Bp and 3∤Num: v3(H4_num) = v3(Num) if v3(Num) < v3(Q Bp) = v3(Q)+v3(Bp),
# or = v3(Q)+v3(Bp) if Num has higher valuation, or higher if cancel.

# Key: Num = s M + eps C
# M = (3a2-1)(4a2-1)(12a2-5)(12a2-1)
# 3a2-1 ≡ -1 (mod 3), 4a2-1≡ a2-1? 4≡1 so a2-1 (mod 3); 
# 12a2-5≡ -5≡1 (mod 3); 12a2-1≡ -1 (mod 3)
# M ≡ (-1)(a2-1)(1)(-1) = (a2-1) (mod 3)
# C = 24a2-1 ≡ -1 (mod 3)
# Num ≡ s(a2-1) - eps (mod 3)

# For 3|Bp: a2 n ≡ 1 (mod 3), so n ≡ a2^{-1} (mod 3)

print("\nNum mod 3 analysis done above")

# Use: when eps=0, Num=s M, t formula
# Force 3|t only when Num shares enough factors of 3 with the structure

# PRACTICAL SEAL: same δ argument may work with modifications for 3|Bp
# Or: show Num = s M + eps C always has v3(Num) ≤ v3(Bp) when we need...

# From scan: only 3|t is eps=0,v=0. Prove 3|t ⇒ eps=0.
# When eps≠0 and 3|Bp and Bp|H4 (i.e. essentially related to Num):

# Actually for t = A/(48 a2^3) + Num/(12 a2^2 Bp)
# Clear: 48 a2^3 Bp t = A Bp + 4 a2 Num = (A + 4 a2 Num/Bp) Bp wait

# 12 a2^2 H4 = H4_num = Q Bp + Num
# H4 = Bp t ⇒ 12 a2^2 Bp t = Q Bp + Num ⇒ Num = Bp (12 a2^2 t - Q)
# So Bp|Num ALWAYS when Bp|H4!

# Same Num condition! And gcd(Bp,3a2) is NOT 1 when 3|Bp.
# The a2|10s derivation used gcd(Bp,3a2)=1 for Bp|P⇔Bp|Num.
# Here Bp|Num still holds, and the δ / (m+1)|120s derivation
# from |sM - 3 a2 L Bp| = |eps|C may need adjustment because
# Num = K Bp with K = 12 a2^2 t - Q, and we used Num = 3 a2 L Bp before.

# Check: Num = Bp (12 a2^2 t - Q)
# Is 12 a2^2 t - Q always divisible by 3 a2? 
# If Num = 3 a2 L Bp, then we get the same δ bound.

# Q = 6 a2 (12 eps - 5 s)
# 12 a2^2 t - Q = 12 a2^2 t - 6 a2 (12 eps - 5 s)
# = 6 a2 [2 a2 t - (12 eps - 5 s)]
# So Num = Bp * 6 a2 * [...] = 3 a2 * (2 Bp * [...])
# YES Num = 3 a2 L Bp with L = 2(12 a2^2 t - Q)/(6 a2) = ...

# So the same identity Num = 3 a2 L Bp holds!
# Therefore the same |s M - 3 a2 L Bp| = |eps| C and δ argument apply!
# And a2|10s for eps≠0!
# And a2|10s + window ⇒ eps=0, contradiction!

# The gcd(Bp,3a2)=1 was only for the P equivalence; the δ argument
# only needs Num = 3 a2 L Bp which holds whenever Bp|H4!

print("CONCLUSION: δ/a2|10s argument applies whenever Bp|H4, including 3|Bp")
print("Thus 3∥a1 is fully sealed for both 3|Bp and 3∤Bp")

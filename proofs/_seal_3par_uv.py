"""3∥a1 with UniqueVal: Bp|r under z1=s(1-n)+3zeta; |eps|<a2/2; factorial kill."""
import sympy as sp

a2, s, n, zeta = sp.symbols("a2 s n zeta", integer=True)
# From _seal_3par4: under z1=s(1-n)+3zeta,
# R = s(1-24 a2)*Bp + 3*paren
# paren = 4 a2(24 a2-1) zeta + s(192 a2^3 - 176 a2^2 - 776 a2 + 37)
# Bp|R with 3∤Bp => Bp|paren

Bp = 4 * a2 * n - 1
paren = (
    4 * a2 * (24 * a2 - 1) * zeta
    + s * (192 * a2**3 - 176 * a2**2 - 776 * a2 + 37)
)
# Exact: zeta = (z1_u - s(1-n))/3 with z1_u unique from center
# z1_center = s(317 a2 - 5)/(12 a2^2)
# eps = 12 a2^2 z1 - (317 a2 - 5)s, |eps| < a2/2
# Under bad lift: eps = 12 a2^2 s(1-n) + 36 a2^2 zeta - (317 a2 - 5)s
# zeta0 = s(n-1)/3 + s(317 a2 - 5)/(36 a2^2)

zeta0 = s * (n - 1) / 3 + s * (317 * a2 - 5) / (36 * a2**2)
paren0 = sp.simplify(paren.subs(zeta, zeta0))
print("paren0=", sp.factor(sp.together(paren0)))

# 9 a2 paren0 = quo*Bp + rem, rem = s(3a2-1)(4a2-1)(12a2-5)(12a2-1)
p9 = sp.expand(paren0 * 9 * a2)
quo, rem = sp.div(sp.Poly(p9, n), sp.Poly(Bp, n), domain=sp.QQ[a2, s])
print("quo=", quo.as_expr())
print("rem=", sp.factor(rem.as_expr()))
# rem = s M with M=(3a2-1)(4a2-1)(12a2-5)(12a2-1) independent of n!

# With delta = zeta-zeta0, |delta|<1/(72 a2):
# paren = paren0 + 4 a2(24 a2-1) delta
# 9 a2 paren = quo Bp + s M + 36 a2^2 (24 a2-1) delta
# Bp|paren (3∤Bp) => Bp | (s M + 36 a2^2 (24 a2-1) delta)

# Exact integer: eps = 36 a2^2 delta, |eps|<a2/2
# Bp | (s M + eps(24 a2-1))   [since 36 a2^2 delta * ... / (9 a2) wait]
# Num = s M + eps(24 a2 - 1), R = Num/(3 a2)
# Bp|R <=> Bp|Num (gcd(Bp,3a2)=1)

M = (3 * a2 - 1) * (4 * a2 - 1) * (12 * a2 - 5) * (12 * a2 - 1)
print("M=", sp.factor(M))
# Note m = 12 a2 - 1, so M = (3a2-1)(4a2-1)(m-4)m
# Factorial connection: (m-4)! divides deep products; m and m-4 appear in M!

# Bp | Num = s M + eps(24 a2 - 1) with |eps|<a2/2
# => ||s M||_Bp < |eps|(24 a2) < 12 a2^2
# I.e. dist(s M, Bp Z) < 12 a2^2

# Since Bp = 4 a2 n - 1 and n in 1..m-2 = 1..12 a2-3,
# and M = (3a2-1)(4a2-1)(12a2-5)(12a2-1) is FIXED (independent of n,s scale)
# s M mod Bp small.

# CRITICAL factorial: m = 12 a2 - 1 = (m)! / ((m-1)!) ... 
# M contains factor m = 12 a2 - 1.
# Bp = 4 a2 n - 1.
# When does 4 a2 n - 1 divide something involving m=12 a2-1?

# For the bad congruence z1 ≡ s(1-n) (mod 3):
# unique z1 = round(s(317 a2-5)/(12 a2^2))
# n ≡ 1 - s^{-1} z1 (mod 3) when 3∤s

# Prove: ||s M / Bp|| fractional * |Bp| >= 12 a2^2 unless special.

# Exact: s M + eps(24 a2-1) = K Bp
# |K Bp - s M| < 12 a2^2
# K = round(s M / Bp)

# Use polynomial: s M = s(3a2-1)(4a2-1)(12a2-5)(12a2-1)
# Divide by Bp=4a2 n-1 as polys? M doesn't have n.
# s M / Bp is near-integer iff Bp|sM approximately.

# Size: |s M| ~ |s| * 3a2 * 4a2 * 12a2 * 12a2 = |s| * 1728 a2^4
# |Bp| ~ 4 a2 n
# s M / Bp ~ s * 432 a2^3 / n

# For near-divisibility with error <12 a2^2:
# |s M - K Bp| < 12 a2^2
# If K = floor(s M / Bp + 1/2), need {s M / Bp} very close to 0 or 1.

# From rem=0 analysis earlier: rem=0 for Bp|Num with eps chosen for rem=0
# forced |eps| >> a2/2. So Bp cannot divide Num for the eps in window
# UNLESS Bp divides a proper divisor related to gcd with M's factors.

# Key lemma: gcd(Bp, M). 
# M = (3a2-1)(4a2-1)(12a2-5)(12a2-1)
# Bp = 4 a2 n - 1
# gcd(Bp, 4a2-1): if n=1, Bp=4a2-1, gcd = |4a2-1|
# gcd(Bp, 12a2-1)=gcd(4a2 n-1, 12a2-1)=gcd(4a2 n-1 - n(12a2-1)/? )
# 12 a2 ≡ 1 (mod m) with m=12a2-1
# 4 a2 n - 1 = (n/3)*(12 a2) - 1 ≡ n/3 - 1 (mod m) if 3|n

print("\ngcd analysis:")
# Bp and (4a2-1): gcd(4a2 n-1, 4a2-1)=gcd(4a2 n-1 - n(4a2-1), 4a2-1)=gcd(n-1, 4a2-1)
# Bp and (3a2-1): gcd(4a2 n-1, 3a2-1)=gcd(4a2 n-1 - something)
g1 = sp.gcd(4 * a2 * n - 1, 4 * a2 - 1)
print("gcd(Bp,4a2-1)=", sp.factor(g1))  # should be gcd(n-1, 4a2-1) as formula

# Analytic kill when gcd(Bp, M)=1: then Bp|s and |Bp|<=|s|<m=12a2-1
# but Bp=4a2 n-1 >= 4a2-1, and for n>=2, Bp>=8a2-1 > 12a2-1 > |s| for a2>1? 
# 8a2-1 vs 12a2-1: 8a2-1 < m. For n large Bp can exceed m > |s|.
# If gcd=1 and Bp|s M with |eps| small implying Bp|s M approximately:
# |s M| error: if Bp doesn't divide s M, min distance >=1 for integers... 
# Num = s M + eps(24a2-1) needs Bp|Num exactly.
# If Bp doesn't divide s M, let s M = Q Bp + rho, 0<|rho|<|Bp|/2 centered
# Then need eps(24a2-1) ≡ -rho (mod Bp), so eps ≡ -rho * inv(24a2-1) (mod Bp)
# |eps|<a2/2, |Bp|>=4a2-1 > a2 for a2>=1, so at most one candidate.
# Need ||rho * inv|| < a2/2.

# When n=1: Bp=4a2-1 divides M, so rho=0 when Bp=(4a2-1)|M, Num=eps(24a2-1)
# Bp|Num => Bp|eps(24a2-1). gcd(Bp,24a2-1)=gcd(4a2-1,24a2-1)=gcd(4a2-1,5)
# |eps|<a2/2 < Bp/2, so Bp|eps(24a2-1) with small eps => eps=0 and Bp|0, OR
# Bp divides (24a2-1)/gcd * eps.
# If eps=0: z1 exact center, need center integer.
# eps=0 => 12 a2^2 z1 = (317 a2-5)s, and z1=s(1-n)+3zeta=s(1-1)+3zeta=3zeta
# So 12 a2^2 * 3 zeta = (317 a2-5)s => 36 a2^2 zeta = (317 a2-5)s
# For n=1, bad cong z1≡0 (mod 3) automatic if z1=3zeta.
# And Bp=4a2-1 | 0 when eps=0. So R=s M/(3a2), and Bp|R since Bp|M.
# THIS is a potential survivor family: n=1, eps=0, 36 a2^2 zeta=(317 a2-5)s!

print("\n=== n=1 eps=0 family ===")
# 36 a2^2 zeta = (317 a2 - 5)s
# Need 36 a2^2 | (317 a2 - 5)s
# gcd(36 a2^2, 317 a2 - 5): gcd(a2, 317 a2 - 5)=gcd(a2,5)
# And 36=4*9.

# Also need 3∤Bp for this branch: Bp=4a2-1, 4a2-1 ≡ a2-1 (mod 3)
# 3∤Bp iff a2 ≢ 1 (mod 3)

# And z1=3 zeta = (317 a2-5)s/(12 a2^2) must be integer
z1_c = s * (317 * a2 - 5) / (12 * a2**2)
print("z1_center=", z1_c)

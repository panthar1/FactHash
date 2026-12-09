"""Finish rem identity: Bp|Num ⇔ Bp|Rem(s,zeta,a2)."""
import sympy as sp

a2, n, s, zeta = sp.symbols("a2 n s zeta", integer=True)
Bp = 4 * a2 * n - 1

Inner = (
    288 * a2**3 * s
    - 48 * a2**2 * n * s
    - 264 * a2**2 * s
    + 144 * a2**2 * zeta
    + 2 * a2 * n * s
    - 1152 * a2 * s
    - 6 * a2 * zeta
    + 55 * s
)
# Num2 = 6 a2 Inner; gcd(6a2,Bp)=1 when 3∤Bp ⇒ Bp|Inner

# 2 Inner = s(1-24 a2)(4 a2 n) + 2 S_without_n
# Extract
S = sp.expand(Inner - n * (2 * a2 * s * (1 - 24 * a2)))
print("S (n-free)=", S)
# Check
print("check Inner:", sp.expand(Inner - (n * 2 * a2 * s * (1 - 24 * a2) + S)))

# 2 Inner = s(1-24 a2)(4 a2 n) + 2 S ≡ s(1-24 a2) + 2 S (mod Bp)
Rem = sp.expand(s * (1 - 24 * a2) + 2 * S)
print("Rem=", Rem)
Rem_f = sp.factor(Rem)
print("Rem factored=", Rem_f)

# Rem = 576 a2³ s - 528 a2² s + 288 a2² zeta - 2328 a2 s - 12 a2 zeta + 111 s
# Group zeta: zeta(288 a2² - 12 a2) + s(576 a2³ - 528 a2² - 2328 a2 + 111)
Rem2 = sp.collect(sp.expand(Rem), zeta)
print("Rem collect=", Rem2)

# Bp|Inner ⇔ Bp|(Rem * inv(2)) ⇔ Bp|Rem (Bp odd)
# So need Rem ≡ 0 (mod Bp)

# Now impose |eps|<a2/2 with eps = s Pn + 36 a2² zeta
Pn = 12 * a2**2 * (1 - n) - 317 * a2 + 5
eps = s * Pn + 36 * a2**2 * zeta

# Solve Rem=0 for zeta in Q:
# zeta * 12 a2 (24 a2 - 1) + s * (...) = 0
# 288 a2² - 12 a2 = 12 a2 (24 a2 - 1) = 12 a2 C
C = 24 * a2 - 1
assert sp.expand(288 * a2**2 - 12 * a2 - 12 * a2 * C) == 0

coeff_s = 576 * a2**3 - 528 * a2**2 - 2328 * a2 + 111
# Rem = 12 a2 C * zeta + s * coeff_s
# For Rem≡0 mod Bp: 12 a2 C zeta + s coeff_s ≡ 0 (mod Bp)

# When n≠6, d=gcd(C,Bp)=gcd(C,n-6) < C typically
# Exact Rem=0 (over Z, not just mod Bp) would give:
zeta_exact = sp.simplify(-s * coeff_s / (12 * a2 * C))
print("zeta for Rem=0 exactly:", zeta_exact)

# Compare to zeta0 for eps≈0:
# zeta0 = -s Pn / (36 a2²)
# At the eps-minimizing zeta, Rem should be evaluated

# Express Rem in terms of eps and n:
# From eps = s Pn + 36 a2² zeta ⇒ zeta = (eps - s Pn)/(36 a2²)
zeta_eps = (eps - s * Pn) / (36 * a2**2)
Rem_eps = sp.simplify(sp.expand(Rem.subs(zeta, zeta_eps)))
print("Rem(eps)=", sp.factor(Rem_eps))

# This eliminates zeta and gives Rem as f(eps,s,n,a2)
# Then Bp|Rem(eps)

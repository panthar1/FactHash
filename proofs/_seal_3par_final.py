"""
Final seal of 3∥a1 (3∤Bp, bad cong):
  Bp|Num with |eps|<a2/2 under bad cong ⇒ eps=0 ⇒ v=0.

Proof structure:
(1) eps=0 ⇒ v=0 (Hamming-1).
(2) If Bp|sM then Bp|Num ⇔ Bp|eps C; size ⇒ eps=0 (except n=6, sealed by ||zeta0||).
(3) If Bp∤sM: show bad-cong lattice never hits the required eps residue.
"""
import math
import sympy as sp
from collections import Counter

a2, n, s, zeta = sp.symbols("a2 n s zeta", integer=True)
C = 24 * a2 - 1
Bp = 4 * a2 * n - 1
M = (3 * a2 - 1) * (4 * a2 - 1) * (12 * a2 - 5) * (12 * a2 - 1)
Pn = 12 * a2**2 * (1 - n) - 317 * a2 + 5

# From uv: paren = 4 a2 C zeta + s (192 a2^3 - 176 a2^2 - 776 a2 + 37)
# Bp|paren (since Bp|R and R = s(1-24a2)Bp + 3 paren, 3∤Bp)
paren = 4 * a2 * C * zeta + s * (192 * a2**3 - 176 * a2**2 - 776 * a2 + 37)

# Exact eps = s Pn + 36 a2^2 zeta
# Solve zeta = (eps - s Pn)/(36 a2^2)
# paren in eps:
paren_e = sp.together(paren.subs(zeta, (sp.symbols("eps") - s * Pn) / (36 * a2**2)))
eps = sp.symbols("eps", integer=True)
paren_e = sp.simplify(paren.subs(zeta, (eps - s * Pn) / (36 * a2**2)))
print("paren(eps)=", sp.factor(sp.together(paren_e)))

# Clear: 36 a2^2 paren = 4 a2 C (eps - s Pn) + 36 a2^2 s coeff
coeff = 192 * a2**3 - 176 * a2**2 - 776 * a2 + 37
cleared_paren = sp.expand(4 * a2 * C * (eps - s * Pn) + 36 * a2**2 * s * coeff)
print("cleared_paren=", sp.factor(cleared_paren))
# Bp|paren ⇔ Bp|cleared_paren (gcd(36 a2^2, Bp)=1? Bp odd, gcd(a2,Bp)=1; gcd(36,Bp) may be >1)
# Safer: Bp|paren directly with integer zeta.

# Reduce cleared_paren mod Bp:
cp_red = sp.expand(cleared_paren.subs(n, 1 / (4 * a2)))
print("cp_red=", sp.factor(sp.together(cp_red)))

# Check quotient is integer-valued
A = sp.Poly(sp.expand(cleared_paren), n).coeff_monomial(n)
B = sp.expand(cleared_paren - A * n)
print("A=", sp.factor(A))
print("Q=A/(4a2)=", sp.factor(sp.simplify(A / (4 * a2))))
rem = sp.expand(B + A / (4 * a2))
print("rem=", sp.factor(sp.together(rem)))
# rem should equal cp_red

# Bp|cleared_paren ⇔ Bp|rem (if Q∈Z)
# rem independent of n!

rem_f = sp.together(rem)
print("rem factored=", sp.factor(rem_f))

# rem = ? in terms of eps, s, a2
# For Bp|paren we need rem ≡ 0 (mod Bp), i.e. rem = L Bp for some L.
# But rem doesn't depend on n or Bp! So rem = L Bp means either L=0 and rem=0, or Bp|rem with rem fixed.

# CRITICAL: rem is independent of n (hence of Bp). So Bp|rem with |Bp|=4a2 n-1.
# If rem ≠ 0, then |Bp| ≤ |rem|, which bounds n.

rem_exp = sp.expand(rem_f * sp.denominator(sp.together(rem)))  # handle den
num_rem, den_rem = sp.fraction(sp.together(rem))
print("num_rem=", sp.factor(sp.expand(num_rem)))
print("den_rem=", den_rem)

# For integer a2, rem = num_rem/den_rem. Bp|paren with Q integer means
# cleared_paren = Q Bp + rem, and Bp|cleared_paren ⇒ Bp|rem.
# If den_rem divides num_rem in the sense rem ∈ Z, then Bp|rem (as integers).

# Compute rem explicitly as poly in eps,s,a2:
# Expect rem = const * (s M + eps C) or similar
print("num_rem / (sM + eps C) =", sp.simplify(sp.expand(num_rem) / (s * M + eps * C)))

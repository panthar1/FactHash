"""Seal n=6 family: Bp=24 a2 - 1; 3|t via z1≡s (mod 3); factorial kill."""
import sympy as sp
import math

a2, s, eps, z1 = sp.symbols("a2 s eps z1", integer=True)
n = 6
Bp = 24 * a2 - 1
# z1 = ((317 a2 - 5)s + eps)/(12 a2^2)
# Bad: z1 ≡ s(1-6) ≡ -5s ≡ s (mod 3)  [since -5≡1]

# Exact H4 and t = H4/Bp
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
H4 = sp.expand(H4)
H4e = sp.simplify(H4.subs(z1, ((317 * a2 - 5) * s + eps) / (12 * a2**2)))
print("H4=", sp.factor(sp.together(H4e)))
t = sp.simplify(H4e / Bp)
print("t=", sp.factor(sp.together(t)))
num_t, den_t = sp.fraction(sp.together(t))
print("num_t=", sp.factor(sp.expand(num_t)))
print("den_t=", sp.factor(sp.expand(den_t)))

# For 3|t: need v3
# Also R = Num/(3a2) with Num = s M + eps Bp, so R = s M/(3a2) + eps Bp/(3a2)
# Bp|R automatically? R = s M/(3a2) + eps (24a2-1)/(3a2)
# (24a2-1)/(3a2) not integer. But R must be integer on locus.
# Cleared: 3 a2 R = s M + eps Bp, and Bp|R means R = L Bp, so
# 3 a2 L Bp = s M + eps Bp => Bp (3 a2 L - eps) = s M => Bp | s M
# Which we know holds for n=6? Check M % (24a2-1)

M = (3 * a2 - 1) * (4 * a2 - 1) * (12 * a2 - 5) * (12 * a2 - 1)
print("\nM mod Bp=", sp.rem(sp.Poly(M, a2), sp.Poly(24 * a2 - 1, a2)))
# rem of M at a2=1/24:
print("M at a2=1/24:", sp.simplify(M.subs(a2, sp.Rational(1, 24))))

# Actually for n=6, is Bp|M? From scan, n=6 appeared in not_forced with Bp|sM via Bp_p.
# M mod (24a2-1): 
quo, rem = sp.div(sp.Poly(sp.expand(M), a2), sp.Poly(24 * a2 - 1, a2), domain=sp.QQ)
print("quo=", quo.as_expr())
print("rem=", rem.as_expr())

# rem should be constant. If rem≠0, Bp doesn't divide M.
# Then Bp|s M requires Bp|s * (M/gcd) or Bp divides s times rem structure.

# Compute t mod 3 with z1 ≡ s (mod 3)
# H4 ≡ s(2n+1) - z1 (mod 3) from earlier
# n=6≡0, H4 ≡ s(1) - z1 ≡ s - z1 (mod 3)
# Bad z1≡s => H4≡0 (mod 3). So 3|H4. With 3∤Bp, 3|t. DANGEROUS!

print("\n=== n=6 always gives 3|t when z1≡s ===")

# Kill: show no factoradic point with n=6, 3∥a1, eps in window, z1≡s mod 3
# Unique z1 from center: z1 = round(s(317a2-5)/(12 a2^2))
# Need this ≡ s (mod 3)

# z1_c = s(317a2-5)/(12 a2^2)
# 12 a2^2 z1 ≈ s(317 a2 - 5)
# Mod 3: careful with denominators.

# Use eps = 12 a2^2 z1 - (317 a2-5)s with z1 = s + 3 zeta
# (bad cong z1≡s mod 3 means z1 = s+3 zeta)
eps_bad = 12 * a2**2 * (s + 3 * sp.symbols("zeta")) - (317 * a2 - 5) * s
eps_bad = sp.expand(eps_bad)
print("eps with z1=s+3zeta:", sp.factor(eps_bad))
# = 12 a2^2 s + 36 a2^2 zeta - 317 a2 s + 5 s
# = 36 a2^2 zeta + s(12 a2^2 - 317 a2 + 5)
# For |eps|<a2/2: zeta near -s(12 a2^2 - 317 a2 + 5)/(36 a2^2)
zeta0 = -s * (12 * a2**2 - 317 * a2 + 5) / (36 * a2**2)
print("zeta0=", sp.simplify(zeta0))
# = -s/3 + s(317 a2 - 5)/(36 a2^2)

# |36 a2^2 (zeta - zeta0)| < a2/2 => |zeta-zeta0|<1/(72 a2)
# For zeta integer, ||zeta0|| < 1/(72 a2)

# zeta0 = -s/3 + s(317 a2 - 5)/(36 a2^2)
# For this to be near an integer: s/3 near integer + small, so 3|s typically.

# Exact: | -s/3 + s(317 a2 - 5)/(36 a2^2) - zeta | < 1/(72 a2)
# Multiply by 36 a2^2: | -12 a2^2 s + s(317 a2 - 5) - 36 a2^2 zeta | < 36 a2^2 /(72 a2) = a2/2
# Which is |eps| < a2/2, circular.

# Use v = -120 s + 2 a vf1, eps = 5s - a2 vf1
# z1 = (317 s - vf1)/(12 a2)
# z1 ≡ s (mod 3)
# (317 s - vf1)/(12 a2) ≡ s (mod 3)
# 317 s - vf1 ≡ 12 a2 s (mod 36 a2)  ? Need careful clearing.

# Exact integer condition: z1 - s = 3 zeta
# (317 s - vf1)/(12 a2) - s = 3 zeta
# 317 s - vf1 - 12 a2 s = 36 a2 zeta
# -vf1 + s(317 - 12 a2) = 36 a2 zeta
# vf1 = s(317 - 12 a2) - 36 a2 zeta

# Also |5s - a2 vf1| < a2/2
# |5s - a2 s(317-12 a2) + 36 a2^2 zeta | < a2/2
# |5s - 317 a2 s + 12 a2^2 s + 36 a2^2 zeta| < a2/2
# |s(12 a2^2 - 317 a2 + 5) + 36 a2^2 zeta| < a2/2

# Same as before.

# FACTORIAL KILL for n=6:
# B = a n - 3 = 12 a2 * 6 - 3 = 72 a2 - 3 = 3(24 a2 - 1) = 3 Bp
# So B = 3 Bp, and Bp = B/3. Interesting! 3|B always anyway.
# UniqueVal: B = U_{m-3} = a c_B + (m-2) = a c_B + (a-2)
# a n - 3 = a c_B + a - 2 => a n - a + 2 - 3 = a c_B => a(n-1) -1 = a c_B?
# B = a n - 3 = a c + (a-2) => a n - 3 = a c + a - 2 => a n - a c = a + 1 => a(n-c)=a+1
# a divides a+1? Never! 

# WAIT. For gap-4, B is U at position m-3.
# Position k=m-3: U = a c + (m-2) = a c + (a-2) = a(c+1) - 2
# So U ≡ -2 (mod a), NOT -3!

# I had the wrong residue for B!
# Middles for gap-4 slots (m-1, m-5):
# m-2: Y, residue (m-2)+1=m-1≡-2, U=a j - 2
# m-3: B, residue (m-3)+1=m-2≡-3, U=a n - 3
# m-4: D, residue (m-4)+1=m-3≡-4, U=a n_D - 4

# Check UniqueVal: U_k = a c_k + k + 1
# For k=m-3: U = a c + m-2 = a c + a - 2 = a(c+1) - 2
# That gives ≡ -2 (mod a), NOT -3!

# DISCREPANCY: UniqueVal U_k = a c_k + k + 1 ≡ k+1 (mod a)
# For k=m-3: ≡ m-2 ≡ -3 + (m+1) -1 wait: m-2 = (m+1) - 3 = a - 3 ≡ -3 (mod a).
# U = a c + (m-2) ≡ m-2 ≡ -3 (mod a). Yes!
# U = a c + a - 3? m-2 = a - 3? a = m+1, a-3 = m-2. Yes!
# U = a c + (a-3) = a(c+1) - 3. So B = a n - 3 with n=c+1. Good!

# For k=m-3: U = a c + m - 2 = a c + a - 3 = a(c+1)-3. Correct.

# Earlier wrong check: I wrote m-2 = a-2, but m-2 = a-3. Fixed.

# n=6: B = a*6 - 3 = 6a - 3 = 3(2a - 1)
# With a=12 a2, B = 72 a2 - 3 = 3(24 a2 - 1) = 3 Bp. Yes.

# Digit: n = c+1 = 6, c=5. Need c ≤ k = m-3 = 12 a2 - 4. 5 ≤ 12 a2 - 4 for a2≥1. OK.

# Continue kill for n=6.

"""Size of R at unique z1; Bp|R with z1≡s(1-n) forces contradiction."""
import sympy as sp

a2, s, eps, n, zeta = sp.symbols("a2 s eps n zeta", integer=True)
# z1 = ((317 a2 - 5)s + eps)/(12 a2^2), |eps| <= (12 a2 - 5)/24 = a2/2 - 5/24
z1 = ((317 * a2 - 5) * s + eps) / (12 * a2**2)
R = sp.expand(
    576 * a2**3 * s
    - 624 * a2**2 * s
    + 96 * a2**2 * z1
    - 2300 * a2 * s
    - 4 * a2 * z1
    + 110 * s
)
print("R=", sp.factor(sp.together(R)))
# R = (something with eps)/(3 a2) from seal3
Rc = sp.together(R)
print("R together=", Rc)
num, den = sp.fraction(Rc)
print("num=", sp.factor(sp.expand(num)))
print("den=", den)

# num = 1728 a2^4 s - 1872 a2^3 s + 708 a2^2 s + 24 a2 eps - 107 a2 s - eps + 5 s
# from earlier seal3: rem=(1728 a2^4 s - 1872 a2^3 s + 708 a2^2 s + 24 a2 eps - 107 a2 s - eps + 5 s)/(3 a2)
# Wait that had an extra a2 in some terms - check degree

num_e = sp.expand(num)
print("num collect eps:", sp.collect(num_e, eps))
# Dominant: 1728 a2^4 s / (3 a2) = 576 a2^3 s for R
# |R| ≈ 576 a2^3 |s|

# For Bp|R: |Bp| <= |R|. Bp = 4 a2 n - 1, n <= m-2 = 12 a2 - 3, so Bp <= 4 a2(12 a2-3)-1 = 48 a2^2 - 12 a2 - 1
# vs |R| ~ 576 a2^3 |s| which is larger - no contradiction from size alone.

# Exact R = [1728 a2^4 s - 1872 a2^3 s + 708 a2^2 s - 107 a2 s + 5 s + eps(24 a2 - 1)] / (3 a2)
# Write R = s * Q(a2) + eps(24 a2 - 1)/(3 a2)
# For this to be integer, 3 a2 | (s*... + eps(24a2-1))

# Now impose z1 ≡ s(1-n) (mod 3) AND Bp|R.
# Since z1 = ((317a2-5)s + eps)/(12 a2^2)
# z1 - s(1-n) ≡ 0 (mod 3)
# ((317a2-5)s + eps)/(12 a2^2) ≡ s(1-n) (mod 3)
# ((317a2-5)s + eps) ≡ 12 a2^2 s(1-n) (mod 36 a2^2)
# Because multiply by 12 a2^2: need care that we're in Q.

# Better: 12 a2^2 z1 = (317a2-5)s + eps exactly (eps chosen so z1 integer, so eps ≡ -(317a2-5)s mod 12 a2^2)
# And z1 = s(1-n) + 3 ζ
# So (317a2-5)s + eps = 12 a2^2 s(1-n) + 36 a2^2 ζ
# eps = 12 a2^2 s(1-n) - (317a2-5)s + 36 a2^2 ζ

# Plug into R:
eps_b = 12 * a2**2 * s * (1 - n) - (317 * a2 - 5) * s + 36 * a2**2 * zeta
R2 = sp.expand(
    (
        1728 * a2**4 * s
        - 1872 * a2**3 * s
        + 708 * a2**2 * s
        - 107 * a2 * s
        + 5 * s
        + eps_b * (24 * a2 - 1)
    )
    / (3 * a2)
)
print("\nR2=", sp.factor(sp.together(R2)))

# Divide by Bp=4a2*n-1
Bp = 4 * a2 * n - 1
# Use integer cleared form
R2c = sp.expand(sp.together(R2) * 3 * a2)  # should be the numerator
print("R2 num=", sp.factor(R2c))
quo, rem = sp.div(sp.Poly(R2c, n), sp.Poly(Bp, n), domain=sp.QQ[a2, s, zeta])
print("quo=", quo.as_expr())
print("rem=", sp.factor(rem.as_expr()))

# rem independent of n: Bp|R2 iff Bp|rem/(3a2) iff Bp|rem (gcd(Bp,3a2)=1)
r = rem.as_expr()
print("r=", r)

# Now use |eps|<=a2/2-5/24 to constrain zeta near zeta0
# eps_b = 12 a2^2 s(1-n) - (317a2-5)s + 36 a2^2 zeta
# |eps_b| < a2/2
# |36 a2^2 (zeta - zeta0)| < a2/2 with zeta0 = s(n-1)/3 + s(317a2-5)/(36 a2^2)
# |zeta - zeta0| < 1/(72 a2)

# Exact r in terms of zeta:
# From output we'll see. Then substitute zeta = s(n-1)/3 + s(317a2-5)/(36 a2^2) + delta
# with |delta|<1/(72 a2)
# Get r ≈ r0(n), require 4a2 n - 1 divides r0.

# ALTERNATIVE: eliminate zeta using the UNIQUE z1 (independent of n!)
# z1_u fixed => for EACH n with z1_u ≡ s(1-n) (mod 3), zeta_n = (z1_u - s(1-n))/3
# R is FIXED = R(z1_u). So we need 4a2 n - 1 | R_fixed, AND n ≡ n0 (mod 3) for the residue class.

# Express R at eps small:
# R = s*(1728 a2^4 - 1872 a2^3 + 708 a2^2 - 107 a2 + 5)/(3 a2) + eps(24 a2 - 1)/(3 a2)
R_main = s * (1728 * a2**4 - 1872 * a2**3 + 708 * a2**2 - 107 * a2 + 5) / (3 * a2)
R_eps_coef = (24 * a2 - 1) / (3 * a2)
print("\nR_main=", sp.factor(sp.together(R_main)))
print("R_eps_coef=", sp.simplify(R_eps_coef))

# Simplify R_main = s(576 a2^3 - 624 a2^2 + 236 a2 - 107/3 + 5/(3a2)) — not always integer form
# Better keep as s(1728 a2^3 - 1872 a2^2 + 708 a2 - 107)/(3) + 5s/(3a2) + ...

# For integer R, since |eps|<a2/2, the correction |eps|*|24a2-1|/(3a2) < (a2/2)*(24a2)/(3a2) = 4 a2
# roughly < 4 a2.

# Exact factorization of main term:
poly = 1728 * a2**4 - 1872 * a2**3 + 708 * a2**2 - 107 * a2 + 5
print("poly factor:", sp.factor(poly))

# Check poly mod 3 a2 — 

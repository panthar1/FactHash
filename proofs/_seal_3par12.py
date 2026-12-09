"""Show v3(U)=2: U/9 ≢ 0 mod 3, with vf1=round(5s/a2)."""
import sympy as sp

a2, s, vf1, Bp1, eps = sp.symbols("a2 s vf1 Bp1 eps", integer=True)

U = (
    -216 * Bp1 * a2 * vf1
    + 990 * Bp1 * s
    + 1728 * a2**3 * s
    - 1872 * a2**2 * s
    + 708 * a2 * s
    - 24 * a2 * vf1
    + 13 * s
    + vf1
)
# Substitute a2 vf1 = 5s - eps
U2 = sp.expand(U.subs(vf1, (5 * s - eps) / a2))
print("U=", sp.factor(sp.together(U2)))
Un, Ud = sp.fraction(sp.together(U2))
Un = sp.expand(Un)
print("Un=", sp.factor(Un))
print("Ud=", Ud)
# U = Un/(a2). Want v3(U)=2. If 3∤a2, v3(Un)=2.

print("Un/9=", sp.factor(Un / 9))
print("Un/27=", sp.factor(Un / 27))

# Un = ? 
# Factor Un / 9 and reduce mod 3
U9 = sp.simplify(Un / 9)
print("U9=", sp.factor(U9))
# Reduce U9 mod 3: need U9 ≢ 0 (mod 3) as integer
# Un = 9 * U9, show 3∤U9

# Expand U9 mod 3 with 3∤a2, eps = 5s - a2 vf1
# Since we're in Z and 3∤a2, work Poly mod 3
U9e = sp.expand(U9)
print("U9 expand=", U9e)

# Mod 3: 990≡0, 1728≡0, 1872≡0, 708≡0, 216≡0, 24≡0, 13≡1, 9≡0 etc.
# Better: substitute into U directly mod 27 using sympy

def reduce_mod(expr, mod, *gens):
    return sp.Poly(sp.expand(expr), *gens, modulus=mod).as_expr()

print("\nU mod 3:", reduce_mod(U, 3, a2, s, vf1, Bp1))
print("U mod 9:", reduce_mod(U, 9, a2, s, vf1, Bp1))
print("U mod 27:", reduce_mod(U, 27, a2, s, vf1, Bp1))

# U mod 3: vf1 + 13 s ≡ vf1 + s (mod 3)
# And vf1 ≡ 5 s * a2^{-1} (mod 3)? From |a2 vf1 - 5s| < a2/2, not a mod 3 constraint alone.
# From eps = 5s - a2 vf1 and |eps|<a2/2: a2 vf1 ≡ 5s (mod ... no exact).

# Exact: a2 vf1 = 5s - eps, |eps|<a2/2
# U = vf1(1 - 24 a2(1+9 Bp1)) + s(990 Bp1 + 1728 a2^3 - 1872 a2^2 + 708 a2 + 13)
# Mod 9: many terms vanish
# 216≡0 mod 9, 990≡0 mod 9 (990/9=110), 1728≡0, 1872≡0, 708≡0 (708/9=78.666? 7+0+8=15, 708-78*9=708-702=6!)
# 708 ÷ 9: 9*78 = 702, rem 6. So 708≡6 (mod 9)
# 24≡6 (mod 9), 13≡4 (mod 9)
# 216≡0 mod 9

# U ≡ -6 a2 vf1 + 6 a2 s + 4 s + vf1 (mod 9)? 
# From: -24 a2 vf1 ≡ -6 a2 vf1, +708 a2 s ≡ 6 a2 s, +13 s ≡ 4 s, +vf1
# And -216 Bp1 a2 vf1 ≡ 0, 990 Bp1 s ≡ 0 (990=110*9)
print("\nManual U mod 9:")
U_m9 = vf1 - 24 * a2 * vf1 + 708 * a2 * s + 13 * s  # other terms 0 mod 9?
# Check 990 Bp1 s mod 9 = 0 yes; 1728=192*9; 1872=208*9
# 216=24*9
print(reduce_mod(-216 * Bp1 * a2 * vf1 + 990 * Bp1 * s + 1728 * a2**3 * s - 1872 * a2**2 * s + 708 * a2 * s - 24 * a2 * vf1 + 13 * s + vf1, 9, a2, s, vf1, Bp1))

# U ≡ vf1(1 - 24 a2) + s(708 a2 + 13) (mod 9)
# ≡ vf1(1 - 6 a2) + s(6 a2 + 4) (mod 9)  
# Since a2 vf1 = 5s - eps:
# Need to eliminate vf1: multiply approach
# U ≡ vf1 - 6 a2 vf1 + 6 a2 s + 4 s (mod 9)
# = vf1 - 6(5s - eps) + 6 a2 s + 4 s (mod 9)? ONLY if 6 a2 vf1 = 6(5s-eps), yes exact!
# -6 a2 vf1 = -6(5s - eps) = -30 s + 6 eps ≡ 0*s + 6 eps (mod 9) since 30≡3? 30=3*10≡3 (mod 9)! 
# -30 s ≡ -3 s ≡ 6 s (mod 9)
# -6 a2 vf1 = -6(5s-eps) = -30s + 6eps ≡ 6s + 6eps (mod 9)? -30≡ -3 ≡ 6 (mod 9), so -30s ≡ 6s. Yes.

# U ≡ vf1 + 6s + 6eps + 6 a2 s + 4 s (mod 9)
# = vf1 + 6eps + 6 a2 s + 10 s (mod 9)
# = vf1 + 6eps + 6 a2 s + s (mod 9)
# Still have vf1!

# U ≡ vf1(1-6a2) + 6 a2 s + 4 s (mod 9)
# Without substituting fully.

# From a2 vf1 = 5s - eps, vf1 is not determined mod 9 from this unless a2 invertible mod 9 (gcd(a2,9)=1 which is true since 3∤a2).

print("\nWith vf1 = a2^{-1}(5s-eps) mod 9:")
# a2 U ≡ (5s-eps)(1-6a2) + 6 a2^2 s + 4 a2 s (mod 9)
a2U = (5 * s - eps) * (1 - 6 * a2) + 6 * a2**2 * s + 4 * a2 * s
a2U_e = sp.expand(a2U)
print("a2U=", a2U_e)
print("a2U mod 9:", reduce_mod(a2U_e, 9, a2, s, eps))
print("a2U mod 27:", reduce_mod(a2U_e, 27, a2, s, eps))

# Exact Un with eps (U = Un/a2, Un from earlier):
# From U2 substitution
Un_eps = sp.expand(sp.together(U.subs(vf1, (5 * s - eps) / a2)) * a2)
print("Un_eps=", sp.factor(Un_eps))
# Show Un_eps / 9 mod 3 != 0
print("Un_eps/9=", sp.factor(Un_eps / 9))
U9 = sp.expand(Un_eps / 9)
print("U9 mod 3:", reduce_mod(U9, 3, a2, s, eps, Bp1))
print("U9=", sp.factor(U9))

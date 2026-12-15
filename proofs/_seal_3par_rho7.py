"""Rem in terms of eps; seal Bp|Rem with |eps|<a2/2."""
import sympy as sp

a2, n, s, zeta, eps = sp.symbols("a2 n s zeta eps", integer=True)
C = 24 * a2 - 1
Bp = 4 * a2 * n - 1
Pn = 12 * a2**2 * (1 - n) - 317 * a2 + 5

Rem = (
    576 * a2**3 * s
    - 528 * a2**2 * s
    + 288 * a2**2 * zeta
    - 2328 * a2 * s
    - 12 * a2 * zeta
    + 111 * s
)
# Rem = 12 a2 C zeta + s * coeff_s
# zeta = (eps - s Pn)/(36 a2^2)
Rem_e = sp.expand(Rem.subs(zeta, (eps - s * Pn) / (36 * a2**2)))
Rem_e = sp.simplify(sp.together(Rem_e))
print("Rem(eps)=", Rem_e)
print("factored=", sp.factor(sp.together(Rem_e)))

num, den = sp.fraction(sp.together(Rem_e))
print("num=", sp.factor(sp.expand(num)))
print("den=", den)

# Clear den: for integer a2, den should be 36 a2^2 or similar
# Bp|Rem means Rem=K Bp; with Rem=num/den, need Bp | num/den
# I.e. num/den ≡ 0 mod Bp ⇒ num ≡ 0 mod Bp when den invertible mod Bp

# den = 36 a2^2? check gcd(den, Bp)=gcd(36 a2^2, 4a2 n-1)=1 typically

poly = sp.expand(num)
# Reduce num mod Bp by setting 4 a2 n ≡ 1
# First expand num in n
print("num as poly n deg:", sp.degree(sp.Poly(sp.expand(num), n)))
num_at = sp.simplify(sp.expand(num.subs(n, 1 / (4 * a2))))
print("num |_{4a2 n=1}=", sp.factor(sp.together(num_at)))

# Since deg_n of original Rem was 0 (Rem independent of n!), 
# Rem itself doesn't depend on n! So Rem(eps) after sub of Pn which HAS n, depends on n.

# Pn has n, so Rem_e depends on n.
# When we need Rem ≡ 0 (mod Bp), and Rem_e = f(eps,s,n,a2),
# reducing n via Bp gives a condition on eps,s,a2 only.

num_red = sp.together(num_at)
print("reduced num=", num_red)
nr, dr = sp.fraction(num_red)
print("nr=", sp.factor(sp.expand(nr)))
print("dr=", dr)

# The condition Bp|Rem for the actual Rem (independent of how we write eps)
# is Rem ≡ 0 mod Bp, i.e. 12 a2 C zeta + s coeff_s ≡ 0 (mod Bp)

# With eps = s Pn + 36 a2^2 zeta small:
# Let's compute Rem explicitly in eps and (n via Pn):
# 12 a2 C zeta = 12 a2 C (eps - s Pn)/(36 a2^2) = C (eps - s Pn)/(3 a2)
# Rem = C(eps - s Pn)/(3 a2) + s coeff_s
# = C eps/(3 a2) - C s Pn/(3 a2) + s coeff_s

coeff_s = 576 * a2**3 - 528 * a2**2 - 2328 * a2 + 111
expr = sp.together(C * eps / (3 * a2) - C * s * Pn / (3 * a2) + s * coeff_s)
expr = sp.simplify(expr)
print("\nexpr=", sp.factor(expr))

# Multiply by 3 a2 to clear:
cleared = sp.expand(C * eps - C * s * Pn + s * coeff_s * 3 * a2)
print("cleared=", sp.factor(cleared))
# Rem = cleared / (3 a2), and gcd(3a2,Bp)=1 ⇒ Bp|Rem ⇔ Bp|cleared

cleared_f = sp.factor(cleared)
print("cleared factored=", cleared_f)

# Expand Pn:
cleared2 = sp.expand(C * eps - C * s * Pn + 3 * a2 * s * coeff_s)
print("cleared2=", cleared2)
# Collect eps, s, and reduce mod Bp
cleared_red = sp.expand(cleared2.subs(n, 1 / (4 * a2)))
print("cleared reduced=", sp.factor(sp.together(cleared_red)))

cr_num, cr_den = sp.fraction(sp.together(cleared_red))
print("cr_num=", sp.factor(sp.expand(cr_num)))
print("cr_den=", cr_den)

# For integer a2: cleared ≡ cr_num/cr_den (mod Bp) when 4a2n=1
# Bp|cleared ⇔ cr_num/cr_den ≡ 0 mod Bp
# If cr_den | cr_num as polynomials after, or:

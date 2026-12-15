"""Compute Ψ, δ mod 9 on 3|Bp & unique eps; show 3|(t+1)."""
import sympy as sp

a2, s, eps, Bp1 = sp.symbols("a2 s eps Bp1", integer=True)

# Exact identities with z1 = ((317a2-5)s + eps)/(12 a2^2)
# n = (3 Bp1 + 1)/(4 a2)
z1 = ((317 * a2 - 5) * s + eps) / (12 * a2**2)
n = (3 * Bp1 + 1) / (4 * a2)

delta = sp.together(z1 - s * (1 - n) - a2 * n + 1)
print("delta=", sp.factor(sp.together(delta)))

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
Bp = 3 * Bp1
H4Bp = sp.together(H4 + Bp)
print("H4+Bp=", sp.factor(H4Bp))

# 3Ψ = H4+Bp+delta, Ψ = (H4+Bp+delta)/3
Psi3 = sp.together(H4Bp + delta)
print("3Ψ=", sp.factor(Psi3))
Psi = sp.together(Psi3 / 3)
print("Ψ=", sp.factor(Psi))

# δ = 3 δ1 on 3|Bp; compute δ/3
d1 = sp.together(delta / 3)
print("δ1=", sp.factor(d1))

# Need Ψ ≡ δ1 (mod 3) i.e. Ψ - δ1 ≡ 0 (mod 3)
diff = sp.together(Psi - d1)
print("Ψ-δ1=", sp.factor(diff))
# Clear denominators and reduce mod 3
num, den = sp.fraction(sp.together(diff))
num = sp.expand(num)
den = sp.expand(den)
print("num=", sp.factor(num))
print("den=", den)
print("num/3=", sp.factor(num/3))
print("num/9=", sp.factor(num/9))

# den should be invertible mod 3 if 3∤a2 and 3∤Bp1
# Show num ≡ 0 (mod 3 * den's 3-free part) 

"""Prove 9|(H4+Bp) when 3|Bp, 3∤a2; and Bp∤R when 3∤Bp & z1≡s(1-n)."""
import sympy as sp

a2, s, z1, Bp1, eps = sp.symbols("a2 s z1 Bp1 eps", integer=True)

# N such that H4+Bp = N/(2 a2), need 9|N (since gcd(2a2,9)=1)
N = (
    432 * Bp1 * a2**2 * z1
    - 11412 * Bp1 * a2 * s
    + 6 * Bp1 * a2
    + 165 * Bp1 * s
    + 288 * a2**3 * s
    - 312 * a2**2 * s
    + 48 * a2**2 * z1
    - 1150 * a2 * s
    - 2 * a2 * z1
    + 55 * s
)

# z1 = ((317 a2 - 5)s + eps)/(12 a2^2)
N_eps = sp.expand(N.subs(z1, ((317 * a2 - 5) * s + eps) / (12 * a2**2)))
print("N(eps)=", sp.factor(sp.together(N_eps)))
num, den = sp.fraction(sp.together(N_eps))
num = sp.expand(num)
print("num=", sp.factor(num))
print("den=", den)
# den should be 12 a2^2; H4+Bp = N/(2a2) = num/(2a2 * 12 a2^2) = num/(24 a2^3)
# Wait that can't be right if N is supposed to already make H4+Bp = N/(2a2).

# Check: after sub, N becomes rational. Clear:
# Actually H4+Bp = N/(2a2) with N as poly in z1. After sub:
# H4+Bp = N_eps/(2a2). For 9|(H4+Bp) need analysis of N_eps/(2a2) mod 9.

print("num/3=", sp.factor(num/3))
print("num/9=", sp.factor(num/9))
print("num/27=", sp.factor(num/27))
print("num/81=", sp.factor(num/81))

# Reduce num mod 27 with 3∤a2. Symbols a2 invertible mod 27? Not always - a2 could be 1,2,4,5,7,8,...
# Use: Delta = 24(317 a2 s - 5 s - 12 a2^2 z1) = -24 eps, since eps = 12 a2^2 z1 - (317a2-5)s
# So eps = -Delta/24, |Delta|<=12a2-5

# For 3|Bp case we also have 4 a2 n = 3 Bp1 + 1, so 4 a2 n ≡ 1 (mod 3).
# n ≡ 4^{-1} a2^{-1} ≡ a2^{-1} (mod 3) since 4≡1.

# Try mod 9 on num with eps symbolic and a2≢0 mod 3
# num = ? collect
print("\nnum collect eps:", sp.collect(num, eps))

# From factor output we'll see structure
# Goal: show v3(H4+Bp)≥2

# Direct: H4+Bp = 3Ψ - δ, δ = z1 - s(1-n) - a2 n + 1
# When 3|Bp: n = (3 Bp1+1)/(4 a2), δ = z1 - s(1-n) - a2 n + 1
# Bp(t+1) = 3Ψ - δ
# H4+Bp = 3Ψ - δ
# For 9|(H4+Bp): need 3Ψ - δ ≡ 0 (mod 9), i.e. δ ≡ 3Ψ (mod 9)

# Compute δ under 3|Bp and unique z1
n = (3 * Bp1 + 1) / (4 * a2)
delta = sp.together(z1 - s * (1 - n) - a2 * n + 1)
print("\ndelta=", sp.factor(delta))
delta_e = sp.expand(delta.subs(z1, ((317 * a2 - 5) * s + eps) / (12 * a2**2)))
print("delta(eps)=", sp.factor(sp.together(delta_e)))

# Ψ from H4+Bp = 3Ψ - δ, so Ψ = (H4+Bp+δ)/3
# Maybe compute H4+Bp+δ and show div by 27?

H4Bp = N / (2 * a2)
expr9 = sp.together(H4Bp + delta)  # = 3Ψ
print("\nH4+Bp+delta=", sp.factor(expr9.subs(z1, ((317 * a2 - 5) * s + eps) / (12 * a2**2)).subs(n, (3*Bp1+1)/(4*a2))))

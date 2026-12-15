"""Kill Bp|sM families n=1 and n=3; then general gcd."""
import math
import sympy as sp


def subfactorial(n):
    """!n derangement count."""
    return sum((-1) ** k * math.factorial(n) // math.factorial(k) for k in range(n + 1))


# c4 = 4 * !3 * 5!
print("c4=", 4 * subfactorial(3) * math.factorial(5), "check", 4 * 2 * 120)

a2, s, eps = sp.symbols("a2 s eps", integer=True)
M = (3 * a2 - 1) * (4 * a2 - 1) * (12 * a2 - 5) * (12 * a2 - 1)
Num = s * M + eps * (24 * a2 - 1)

# === Family n=1: Bp = 4a2-1 ===
Bp1 = 4 * a2 - 1
# Num = s M + eps(24a2-1) = s(3a2-1)(4a2-1)(12a2-5)(12a2-1) + eps(24a2-1)
# Bp1|Num automatically for the s M part. Need Bp1 | eps(24a2-1)
# gcd(Bp1, 24a2-1) = gcd(4a2-1, 24a2-1) = gcd(4a2-1, 24a2-1 - 6*(4a2-1)) = gcd(4a2-1, 5)
g = sp.gcd(4 * a2 - 1, 24 * a2 - 1)
print("gcd(4a2-1,24a2-1)=", g)  # symbolic may give 1; actual gcd(4a2-1,5)

# So (4a2-1)/gcd(4a2-1,5) | eps
# |eps|<a2/2, and (4a2-1)/gcd >= (4a2-1)/5
# For a2>=2: (4a2-1)/5 >= 7/5 > a2/2? For a2=2: 7/5=1.4, a2/2=1 — borderline
# For a2>=3: (4a2-1)/5 vs a2/2: 2(4a2-1)=8a2-2 vs 5 a2: 8a2-2 > 5a2 for a2>2/3. Yes
# So |(4a2-1)/gcd| > |eps| bound unless eps=0 (or gcd=5 and small a2)

# eps=0: z1 = s(317a2-5)/(12 a2^2) integer
# z1 ≡ s(1-1)=0 (mod 3), so 3|z1 — automatic if we need bad cong for 3|t
# For 3|t with 3∤Bp: need z1 ≡ 0 (mod 3). z1 = s(317a2-5)/(12 a2^2)
# 317a2-5 ≡ 2a2 - 2 (mod 3)? 317≡2, 5≡2, so 2a2-2=2(a2-1) (mod 3)
# 12a2^2 ≡ 0 (mod 3). Careful - we're in Q.

# Also need 3∤Bp=4a2-1: a2 ≢ 1 (mod 3)

# For 4B|H need 3|t. On n=1, Bp=4a2-1: compute t mod 3 via H4.

print("\n=== n=1: H4/Bp mod 3 ===")
z1 = sp.symbols("z1", integer=True)
n = 1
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
Bp = 4 * a2 - 1
# t = H4/Bp; with z1 = s(317a2-5)/(12 a2^2) exact (eps=0)
H4e = sp.simplify(H4.subs(z1, s * (317 * a2 - 5) / (12 * a2**2)))
print("H4(eps0)=", sp.factor(sp.together(H4e)))
t_e = sp.simplify(H4e / Bp)
print("t=", sp.factor(sp.together(t_e)))

# === Family n=3: Bp = 12 a2 - 1 = m ===
print("\n=== n=3: Bp=m ===")
# Num = s M + eps(24a2-1) = s(3a2-1)(4a2-1)(12a2-5)m + eps(24a2-1)
# Bp=m divides s M part. Need m | eps(24a2-1)
# gcd(m, 24a2-1)=gcd(12a2-1, 24a2-1)=gcd(12a2-1, 1)=1? 
# 24a2-1 - 2*(12a2-1) = 24a2-1-24a2+2=1. Yes gcd=1!
# So m|eps. |eps|<a2/2, m=12a2-1 > a2/2 for a2>=1. Thus eps=0.
print("gcd(m,24a2-1)=1 => eps=0 on n=3")

# eps=0, n=3, z1 = s(317a2-5)/(12 a2^2)
# Bad cong: z1 ≡ s(1-3) = s(-2) ≡ -2s (mod 3)
H4_n3 = sp.expand(H4.subs(n, 3))
H4e3 = sp.simplify(H4_n3.subs(z1, s * (317 * a2 - 5) / (12 * a2**2)))
Bp3 = 12 * a2 - 1
t3 = sp.simplify(H4e3 / Bp3)
print("t(n=3)=", sp.factor(sp.together(t3)))

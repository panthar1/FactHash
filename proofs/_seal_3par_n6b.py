"""Seal n=6: Bp = 24*a2 - 1. When does Bp|sM? And can eps≠0 survive?"""
import math
import sympy as sp

a2, s, eps = sp.symbols("a2 s eps", integer=True)
Bp = 24 * a2 - 1
M = (3 * a2 - 1) * (4 * a2 - 1) * (12 * a2 - 5) * (12 * a2 - 1)
# M = poly; rem when divided by Bp is 105/64 in Q[a2], so
# 64 M - 105 = (24 a2 - 1) * Q for some Q in Z[a2]? Check clearing.

# Compute 64*M - 105 and see if divisible by 24a2-1
poly = sp.expand(64 * M - 105)
quo, rem = sp.div(sp.Poly(poly, a2), sp.Poly(24 * a2 - 1, a2), domain=sp.ZZ)
print("64M-105 divisible by Bp?", rem.as_expr() == 0)
print("quo=", quo.as_expr())
# So 64 M ≡ 105 (mod Bp) as integers when a2 integer:
# Bp | (64 M - 105) always for integer a2.
# Thus Bp | s M  iff  Bp | (s * 64 M) and we use:
#   s M ≡ s * 105 * inv(64)  (mod Bp)
# Need s * 105 * 64^{-1} ≡ 0 (mod Bp)
# I.e. Bp | s * 105 * inv64, or: 64 s M ≡ 105 s ≡ 0 (mod Bp) when Bp|sM
# More carefully: if Bp|sM then there is K with sM = K Bp.
# From 64M = Q Bp + 105: 64 s M = s Q Bp + 105 s
# If Bp|sM: 64 K Bp = s Q Bp + 105 s => Bp (64K - s Q) = 105 s
# Hence Bp | 105 s.

print("So Bp|sM => Bp|105 s")
print("105=3*5*7; Bp=24a2-1 ≡ -1 (mod 3) so 3∤Bp")
print("gcd(Bp,105)|35. Cases: Bp|s, or Bp shares 5/7 with 105 and Bp/(gcd)|s")

# Scan: when Bp|105s for |s|<m


def scan_Bp_div_sM(a2_max=200):
    hits = []
    for a2 in range(1, a2_max + 1):
        if a2 % 3 == 0:
            continue
        Bp = 24 * a2 - 1
        M = (3 * a2 - 1) * (4 * a2 - 1) * (12 * a2 - 5) * (12 * a2 - 1)
        m = 12 * a2 - 1
        # Bp|105s => s ≡ 0 mod (Bp / gcd(Bp,105))
        g = math.gcd(Bp, 105)
        Bp_red = Bp // g
        # s must be multiple of Bp_red, |s|<m=12a2-1
        # Bp = 24a2-1 > 12a2-1 = m for a2≥1? 24a2-1 vs 12a2-1: Bp > m always!
        # So |s|<m < Bp, hence Bp|s impossible unless s=0.
        # Thus need g>1 so Bp_red = Bp/g ≤ m-1 possibly.
        # Bp_red ≤ m-1 = 12a2-2: (24a2-1)/g ≤ 12a2-2
        # Need g ≥ ceil((24a2-1)/(12a2-2)) ≈ 2
        if Bp_red > m - 1:
            continue  # only s=0
        # Possible s = ±Bp_red, ±2 Bp_red, ... within |s|<m
        for k in range(1, (m - 1) // Bp_red + 1):
            for sgn in (1, -1):
                s = sgn * k * Bp_red
                if abs(s) >= m:
                    continue
                if (s * M) % Bp == 0:
                    hits.append((a2, Bp, s, g, Bp_red, M % Bp))
    return hits


hits = scan_Bp_div_sM(300)
print(f"\nBp|sM hits for n=6: {len(hits)}")
print("sample:", hits[:30])
# Group by g
from collections import Counter

print("g counts:", Counter(h[3] for h in hits))
print("Bp_red vs a2 sample:", [(h[0], h[1], h[3], h[4], h[2]) for h in hits[:20]])

# For each hit, check if eps window + bad cong can hold
# eps = 12 a2^2 z1 - (317 a2 - 5)s, |eps|<a2/2
# z1 ≡ s (mod 3), z1 near s(317a2-5)/(12 a2^2)

print("\n=== Check eps≠0 survival on Bp|sM n=6 ===")
alive = []
for a2, Bp, s, g, Bp_red, _ in hits:
    # center z1
    num = (317 * a2 - 5) * s
    den = 12 * a2 * a2
    # Find z1 ≡ s (mod 3) closest to num/den
    zc = num / den
    # candidates: ..., s-3, s, s+3, ... near zc
    # best: round((zc - s)/3)*3 + s
    k0 = round((zc - s) / 3)
    for dk in range(-2, 3):
        z1 = s + 3 * (k0 + dk)
        eps = 12 * a2 * a2 * z1 - (317 * a2 - 5) * s
        if abs(eps) < a2 / 2:
            # Also need Num = eps*Bp divisible by Bp — automatic
            # Need 3|t: automatic for z1≡s
            # Check actual t integer and 3|t via H4
            alive.append((a2, s, z1, eps, Bp))

print("alive count:", len(alive))
print("alive sample:", alive[:20])

# Also check: for n=6, is B digit-feasible?
# B = a*6 - 3 = 12*a2*6 - 3 = 72 a2 - 3
# UniqueVal c = n-1 = 5, need 0≤5≤m-3=12a2-4. OK for a2≥1.
# Factorial: B ≤ (m-1)! / something? B is a digit value U_{m-3} ≤ a*(m-3)+(m-2)
# Max U = a(m-3)+m-2. B = 6a-3 < that. OK.

# KEY: when Bp|sM via Bp|105s and g|35, |Bp_red| = Bp/g.
# Bp≈24a2, m≈12a2, so Bp/g ≤ m needs g≥2+.
# Specifically Bp_red ≤ m-1: (24a2-1)/g ≤ 12a2-2 => g ≥ (24a2-1)/(12a2-2)
# For large a2, ratio→2. So g≥3 needed? (24a2-1)/(12a2-2)=2*(12a2-0.5)/(12a2-2)>2
# Always >2, so g≥3. g|35 so g∈{5,7,35}.


def ratio_bound(a2):
    return (24 * a2 - 1) / (12 * a2 - 2)


print("ratio at a2=1:", ratio_bound(1), "a2=2:", ratio_bound(2), "a2=10:", ratio_bound(10))
print("So g≥3 and g|35 => g∈{5,7,35}")

# For g=5: Bp≡0 (mod 5), 24a2≡1 (mod 5), 4a2≡1 (mod 5), a2≡4 (mod 5)
# Bp_red = Bp/5 = (24a2-1)/5. Need ≤12a2-2: (24a2-1)/5 ≤12a2-2 => 24a2-1 ≤60a2-10 => -1+10≤60a2-24a2 => 9≤36a2 always.
# For g=7: 24a2≡1 (mod 7), 3a2≡1 (mod 7) since 24≡3, a2≡5 (mod 7) [3*5=15≡1]
# For g=35: both.

# Now |s| ≥ Bp_red = Bp/g ≈ 24a2/g
# Center z1 ≈ s(317a2-5)/(12 a2^2) ≈ s * 317/(12 a2) ≈ (24a2/g)*317/(12 a2) = 24*317/(12 g)= 2*317/g = 634/g
# For bad cong need z1≡s (mod 3). s ≡ 0 (mod Bp_red)? s = k Bp_red.
# |eps| = |12 a2^2 (z1 - zc)| < a2/2 requires z1 extremely close to zc.

# Fractional part of zc vs nearest bad lattice:
# zc - s = s[(317a2-5)/(12a2^2) - 1] = s(317a2-5-12a2^2)/(12a2^2)
# = -s (12 a2^2 - 317 a2 + 5)/(12 a2^2)
# For z1=s+3zeta near zc: 3zeta ≈ zc-s = -s(12a2^2-317a2+5)/(12a2^2)
# zeta ≈ -s(12a2^2-317a2+5)/(36 a2^2)
# |3zeta - (zc-s)| < 1/(24 a2) for |eps|<a2/2
# I.e. distance of (zc-s)/3 to Z < 1/(72 a2)

# Let frac = fractional part of zeta0 = -s(12a2^2-317a2+5)/(36 a2^2)

"""Analytic kill of n=6 bad-congruence in eps window; then general rho≠0."""
import math
import sympy as sp

a2, s = sp.symbols("a2 s", integer=True, positive=True)

# zeta0 = -s (12 a2^2 - 317 a2 + 5)/(36 a2^2)
# Need ||zeta0|| < 1/(72 a2) for some integer (distance to Z)

# Write zeta0 = -s/3 + s(317 a2 - 5)/(36 a2^2)
# = -s/3 + 317 s /(36 a2) - 5 s /(36 a2^2)

# For Bp|sM: s = k * Bp_red = k * Bp / g with g|35, g∈{5,7,35}
# Bp = 24 a2 - 1, so s = k (24 a2 - 1)/g

# Case g=5: a2 ≡ 4 (mod 5), s = k(24 a2 - 1)/5
# zeta0 = -s/3 + 317 s/(36 a2) - 5s/(36 a2^2)
# For ||zeta0|| tiny, need s/3 nearly integer, i.e. 3|s, OR fractional part cancel.

# Exact condition: |12 a2^2 s - 317 a2 s + 5 s| must be < a2/2 after reducing mod 36 a2^2
# I.e. |s(12 a2^2 - 317 a2 + 5)| mod 36 a2^2  (centered) < a2/2

# eps_min = min over zeta of |s(12a2^2-317a2+5) + 36 a2^2 zeta|
# = distance of -s(12a2^2-317a2+5) to nearest multiple of 36 a2^2
# = 36 a2^2 * || s(12a2^2-317a2+5)/(36 a2^2) ||

P = 12 * a2**2 - 317 * a2 + 5
# Need || s P / (36 a2^2) || < 1/(72 a2)

# Reduce P mod 36 a2^2: P itself is already degree 2, |P|~12 a2^2, so P/(36 a2^2) ~ 1/3.
# s P /(36 a2^2) = s/3 * P/(12 a2^2) = s/3 * (1 - 317/(12 a2) + 5/(12 a2^2))
# = s/3 - 317 s /(36 a2) + 5 s /(36 a2^2)

# Let s = 3 s1 + r, r=0,1,2. Then s/3 = s1 + r/3.
# {s P /(36 a2^2)} ≈ {r/3 - 317 s/(36 a2)} since 5s/(36 a2^2) tiny.

print("=== Analytic distance for n=6 Bp|sM ===")


def min_eps(a2v, sv):
    """Minimal |eps| over integer zeta (any z1, not just bad cong)."""
    # eps = 12 a2^2 z1 - (317 a2 - 5)s
    # For z1 = s + 3 zeta (bad): eps = 12 a2^2 (s+3zeta) - (317a2-5)s
    # = s(12 a2^2 - 317 a2 + 5) + 36 a2^2 zeta
    Pv = 12 * a2v**2 - 317 * a2v + 5
    # Find zeta minimizing |s*P + 36 a2^2 zeta|
    # zeta ≈ -s P /(36 a2^2)
    target = -sv * Pv / (36 * a2v * a2v)
    z0 = round(target)
    best = abs(sv * Pv + 36 * a2v * a2v * z0)
    for dz in (-1, 1):
        cand = abs(sv * Pv + 36 * a2v * a2v * (z0 + dz))
        if cand < best:
            best = cand
    return best


# Prove: for s = k(24a2-1)/g, min_eps ≥ a2/2
# I.e. || s P /(36 a2^2) || ≥ 1/(72 a2)


def check_all(a2_max=500):
    fails = []
    for a2v in range(1, a2_max + 1):
        if a2v % 3 == 0:
            continue
        Bp = 24 * a2v - 1
        m = 12 * a2v - 1
        for g in (5, 7, 35):
            if Bp % g != 0:
                continue
            Bp_red = Bp // g
            if Bp_red > m - 1:
                continue
            for k in range(1, (m - 1) // Bp_red + 1):
                for sgn in (1, -1):
                    sv = sgn * k * Bp_red
                    me = min_eps(a2v, sv)
                    if me < a2v / 2:
                        fails.append((a2v, sv, g, me, a2v / 2))
    return fails


fails = check_all(400)
print("fails (should be 0):", len(fails), fails[:10])

# Analytic: compute s P mod 36 a2^2 with s=(24a2-1)/g * k
# P = 12 a2^2 - 317 a2 + 5
# s P = k(24a2-1)/g * P
# Need this ≢ 0 near 0 mod 36 a2^2 within a2/2.

# Multiply: g * (s P) = k (24a2-1) P
# Work in Z: want |k(24a2-1)P / g + 36 a2^2 zeta| minimized
# = |k(24a2-1)P + 36 a2^2 g zeta| / g
# So min_eps = min |k(24a2-1)P + 36 g a2^2 zeta| / g

# (24a2-1)P = (24a2-1)(12a2^2 - 317a2 + 5)
BP_P = sp.expand((24 * a2 - 1) * (12 * a2**2 - 317 * a2 + 5))
print("\n(24a2-1)P =", BP_P)

# Divide by 36 a2^2:
# (24a2-1)P / (36 a2^2) = ?
expr = sp.simplify(BP_P / (36 * a2**2))
print("(24a2-1)P/(36 a2^2) =", expr)
# Write as integer part + remainder
quo, rem = sp.div(sp.Poly(BP_P, a2), sp.Poly(36 * a2**2, a2), domain=sp.QQ)
print("quo=", quo.as_expr(), "rem=", rem.as_expr())

# rem of (24a2-1)P mod 36 a2^2:
# Expand: 24a2*12a2^2=288 a2^3; etc. Better:
# (24a2-1)(12a2^2-317a2+5) = 24a2*12a2^2 + ... 
# Mod 36 a2^2: terms with a2^3 and a2^2 need reduction? Degree 3.
# 288 a2^3 = 8 a2 * 36 a2^2, so 288 a2^3 ≡ 0? 288/36=8, yes 288 a2^3 = 8 a2 * 36 a2^2 ≡ 0 mod 36 a2^2 in the sense of polynomial division over Z? 
# Actually 36 a2^2 divides 288 a2^3 in Q[a2]: yes 8 a2.
# For integer values: (24a2-1)P = 36 a2^2 * Q(a2) + R(a2) with deg R < 2.

R = rem.as_expr()
print("R=", R)
# R should be linear or constant. Check:
# From output we'll see.

# Then k(24a2-1)P ≡ k R (mod 36 a2^2) as integers if Q integer-valued.
# min |k R + 36 a2^2 g zeta| / g  (for the g-scaled version)
# Actually min_eps = dist(k(24a2-1)P/g , 36 a2^2 Z) = dist(k R /g, 36 a2^2 Z) if 36a2^2|((24a2-1)P - R)

# Verify Q is integer-valued for integer a2

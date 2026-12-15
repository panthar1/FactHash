"""Clean Z-modular form for n=6; prove min_eps >= a2/2; then rho≠0 general."""
import math
import sympy as sp

a2 = sp.symbols("a2", integer=True, positive=True)
P = 12 * a2**2 - 317 * a2 + 5
BP_P = sp.expand((24 * a2 - 1) * P)
print("BP_P=", BP_P)

# Want BP_P mod 36 a2^2 in Z[a2] sense for evaluation:
# BP_P = 288 a2^3 - 7620 a2^2 + 437 a2 - 5
# 288 a2^3 = 8 a2 * 36 a2^2  exactly
# 7620 a2^2 = 211 * 36 a2^2 + 24 a2^2   since 36*211=7596, rem 24
# So BP_P = 36 a2^2 * (8 a2 - 211) - 24 a2^2 + 437 a2 - 5
# = 36 a2^2 (8 a2 - 211) + (-24 a2^2 + 437 a2 - 5)

R = -24 * a2**2 + 437 * a2 - 5
print("R=", R)
print("check:", sp.expand(BP_P - 36 * a2**2 * (8 * a2 - 211) - R))

# So (24a2-1)P ≡ R = -24 a2^2 + 437 a2 - 5  (mod 36 a2^2) as integers.

# For s = k (24a2-1)/g:
# s P = k (24a2-1) P / g ≡ k R / g  (mod 36 a2^2 / ? )
# More carefully: s P = k/g * BP_P = k/g * (36 a2^2 (8a2-211) + R)
# For this to be integer (it is, since s,P integer), and
# s P ≡ (k R)/g  (mod 36 a2^2)  IF g | k*(36 a2^2 (8a2-211)+R) and we need
# Actually since g|Bp=24a2-1, and s=k Bp/g integer.
# s P - (k/g) R = (k/g) * 36 a2^2 (8a2-211)
# For sP ≡ something mod 36 a2^2, need (k/g)*36 a2^2 (8a2-211) to be integer multiple of 36 a2^2,
# i.e. (k/g)(8a2-211) integer. Since g|35 and g|Bp, and k integer:
# If g|k then fine. Else need g|(8a2-211) or partial.

# Better approach: work with 36 g a2^2 modulus.
# min |s P + 36 a2^2 zeta| = min |k Bp P / g + 36 a2^2 zeta|
# = min |k BP_P + 36 g a2^2 zeta| / g
# = min |k R + 36 g a2^2 zeta'| / g   where we absorb the exact multiple
# since BP_P = 36 a2^2 (8a2-211) + R,
# k BP_P + 36 g a2^2 zeta = k R + 36 a2^2 (k(8a2-211) + g zeta)
# So yes min_eps = min_zeta |k R + 36 a2^2 * integer| / g
# Wait: the integer is k(8a2-211)+g zeta, which as zeta runs Z, runs over the ideal gZ + k(8a2-211)?
# Actually as zeta varies, k(8a2-211)+g zeta runs through all integers ≡ k(8a2-211) (mod g).
# So min |k R + 36 a2^2 * m| over m ≡ k(8a2-211) (mod g), then /g.

# Simpler computational proof structure:
# R = -24 a2^2 + 437 a2 - 5
# min_eps = dist(k R / g,  36 a2^2 * (1/g) * (gZ + offset) ) 
# Hmm.

# Direct: min_eps = min |k R + 36 a2^2 m| / g over m≡m0 (mod g)
# where m0 = k(8a2-211) mod g.

# Equivalently: find dist of -k R to nearest element of 36 a2^2 * (m0 + g Z), divide by g.

# For |min_eps| < a2/2 need |k R + 36 a2^2 m| < g a2 / 2 for some such m.

# |R| = |−24 a2^2 + 437 a2 − 5| ≈ 24 a2^2
# k R ≈ k * 24 a2^2
# 36 a2^2 m nearest: m ≈ −k R/(36 a2^2) ≈ −k (−24)/36 = k * 24/36 = k * 2/3

# Fractional: -R/(36 a2^2) = (24 a2^2 - 437 a2 + 5)/(36 a2^2) = 24/36 - 437/(36 a2) + 5/(36 a2^2)
# = 2/3 - 437/(36 a2) + 5/(36 a2^2)

# So -k R/(36 a2^2) = 2k/3 - 437 k/(36 a2) + 5k/(36 a2^2)

# Distance to allowed lattice m0 + gZ:
# Need || 2k/3 - 437k/(36 a2) + ... - nearest allowed || * 36 a2^2 / g < a2/2
# I.e. lattice distance < g/(72 a2)

print("\n=== Case analysis on g and k mod 3 ===")

# Key: 2k/3 is the dominant fractional part.
# If 3∤k, then 2k/3 has fractional part 1/3 or 2/3, distance to Z is 1/3.
# Allowed lattice is every g steps from m0. If g=5 or 7 (not multiple of 3?), 
# the lattice is denser... m runs over arithmetic progression with step g.
# Distance from real number x to (m0+gZ) is at most g/2, at least something.

# For 3∤k: {2k/3} ∈ {1/3,2/3}, dist to Z = 1/3.
# Correction term 437k/(36 a2) < 437 k /(36 a2). 
# Max k: k ≤ (m-1)/Bp_red ≈ (12a2)/(24a2/g) = g/2.
# So k ≤ floor(g/2) roughly... for g=5, k≤2; g=7,k≤3; g=35,k≤17.
# 437 k /(36 a2) ≤ 437*(g/2)/(36 a2) which for large a2 is small << 1/3.
# So dist to Z ≈ 1/3, and if m0≡0 (mod 1) wait - we need dist to m0+gZ, not to Z.

# Actually the set is m ≡ m0 (mod g). Dist from x to this set.
# If we only care about dist to Z first when g=1... 

# Let x = -k R/(36 a2^2) ≈ 2k/3.
# Need min |x - m| for m≡m0 (mod g), then min_eps = |x-m|*36 a2^2 / g.

# NOTE the /g: min |k R + 36 a2^2 m| / g = 36 a2^2 |x - m| / g with x=-kR/(36a2^2).

# Threshold a2/2: need 36 a2^2 |x-m| / g ≥ a2/2 for all allowed m
# I.e. |x-m| ≥ g/(72 a2) for all m≡m0 (mod g).

# For large a2, g/(72 a2)→0, so we need x NOT too close to the lattice m0+gZ.
# I.e. ||x - m0||_g  (distance in R/gZ) ≥ g/(72 a2) — almost always true unless extremely close.

# Prove lower bound: show |x - nearest_allowed| ≥ c > 0 or ≥ c/a2 with c > g/72.

# Compute m0 = k(8a2 - 211) mod g
# Since g|Bp=24a2-1, a2 ≡ a2_0 (mod g) fixed by 24 a2≡1 (mod g).


def analyze_mod(g, a2_max=200):
    """For each a2 with g|Bp, check min dist of x to lattice vs threshold."""
    results = []
    for a2v in range(1, a2_max + 1):
        if a2v % 3 == 0:
            continue
        Bp = 24 * a2v - 1
        if Bp % g != 0:
            continue
        m = 12 * a2v - 1
        Bp_red = Bp // g
        Rv = -24 * a2v**2 + 437 * a2v - 5
        for k in range(1, (m - 1) // Bp_red + 1):
            # m runs over integers ≡ k(8a2-211) (mod g)
            m0 = (k * (8 * a2v - 211)) % g
            # x = -k R / (36 a2^2)
            x = -k * Rv / (36 * a2v * a2v)
            # nearest m ≡ m0 (mod g)
            # candidate: round to nearest in AP
            # first find real target, project to AP
            # m_near = m0 + g * round((x-m0)/g)
            nearest = m0 + g * round((x - m0) / g)
            dist = abs(x - nearest)
            # also check neighbor
            for dlt in (-g, g):
                cand = nearest + dlt
                if abs(x - cand) < dist:
                    dist = abs(x - cand)
                    nearest = cand
            min_eps = 36 * a2v * a2v * dist / g
            thresh = a2v / 2
            results.append((a2v, k, g, dist, min_eps, thresh, min_eps >= thresh - 1e-9))
    return results


for g in (5, 7, 35):
    res = analyze_mod(g, 300)
    bad = [r for r in res if not r[6]]
    print(f"g={g}: checked {len(res)}, bad {len(bad)}")
    if bad:
        print("  bad sample", bad[:5])
    # Show min of min_eps/thresh
    if res:
        ratios = [r[4] / r[5] for r in res]
        print(f"  min ratio min_eps/thresh={min(ratios):.4f}, at", res[ratios.index(min(ratios))][:4])

# Analytic lower bound for dist:
# x = k (2/3 - 437/(36 a2) + 5/(36 a2^2))   [since -R/(36a2^2)=2/3 - ...]
# Exact: -R/(36 a2^2) = (24 a2^2 - 437 a2 + 5)/(36 a2^2) = 2/3 - 437/(36 a2) + 5/(36 a2^2)

print("\n=== Exact fractional analysis ===")
# x = k * (2/3 - 437/(36 a2) + 5/(36 a2^2))
# m0 ≡ k(8a2-211) (mod g)

# For g=5: 24a2≡1 (mod 5), 4a2≡1 (mod 5) [24≡4], a2≡4 (mod 5) [4*4=16≡1]
# 8a2-211 ≡ 8*4 - 211 ≡ 32 - 211 ≡ 2 - 1 ≡ 1 (mod 5)? 211/5=42*5=210, so 211≡1, 32≡2, 2-1=1.
# m0 ≡ k*1 ≡ k (mod 5)
# x ≈ 2k/3
# Dist of 2k/3 to residue class k (mod 5).

# For k=1: x≈2/3, lattice ... -4,1,6,... dist from 2/3 to 1 = 1/3
# For k=2: x≈4/3, lattice ... -3,2,7,... dist from 4/3≈1.333 to 2 = 2/3
# Correction O(1/a2) doesn't close 1/3 gap for a2≥1.

# min_eps ≈ 36 a2^2 * (1/3) / 5 = 12 a2^2 / 5 = 2.4 a2^2 >> a2/2

# For g=7: 24a2≡1 (mod 7), 3a2≡1 (mod 7) [24≡3], a2≡5 (mod 7) [3*5=15≡1]
# 8a2-211 ≡ 8*5 - 211 ≡ 40 - 211 = -171. 171/7=24*7=168, 171≡3, so -171≡-3≡4 (mod 7)
# m0 ≡ 4k (mod 7)
# k=1: x≈2/3, lattice m0=4, dist |2/3-4|=10/3? nearest: 4-7=-3, |2/3-(-3)|=11/3; |2/3-4|=10/3. 
# Wait step 7 is large! Dist to {...,-3,4,11} from 0.666: to -3 is 3.666, to 4 is 3.333. 
# THAT CAN'T BE RIGHT for min_eps formula — we'd get huge eps.
# But we know min_eps can be computed differently: zeta free means m = k(8a2-211)+g zeta runs ALL of m0+gZ, yes.
# For g=7, lattice spacing 7, x≈2/3, nearest is ... hmm 0 is NOT in lattice if m0=4.
# Dist ≈ min(|2/3-4|, |2/3-(-3)|) ≈ 3.33, then min_eps = 36 a2^2 * 3.33 / 7 ≈ 17 a2^2 >> thresh.

# But wait - is there an issue? For the BAD congruence we restrict z1=s+3zeta, 
# which gave eps = s P + 36 a2^2 zeta, and zeta free in Z.
# The m = k(8a2-211)+g zeta — when zeta runs Z, m runs m0+gZ. Yes.
# So for g=7, we cannot hit every residue mod 36a2^2 with step 1; the achievable eps values are spaced further.

# Actually simpler kill: since 3∤Bp always for n=6, and we need z1≡s (mod 3) specifically.
# Direct: ||zeta0|| ≥ δ > 1/(72 a2).

# zeta0 = -s P / (36 a2^2) = -k (24a2-1) P / (g * 36 a2^2) = -k BP_P / (36 g a2^2)
# = -k (36 a2^2 (8a2-211) + R) / (36 g a2^2) = -k(8a2-211)/g - k R/(36 g a2^2)
# For zeta0 to be near an integer, -k(8a2-211)/g + tiny needs to be near Z.
# I.e. k(8a2-211)/g near Z, i.e. g | k(8a2-211) roughly.

# zeta0 + k(8a2-211)/g = -k R/(36 g a2^2)
# |RHS| = |k R|/(36 g a2^2) ≈ k*24 a2^2 /(36 g a2^2) = 24k/(36 g) = 2k/(3g) ≤ 2*(g/2)/(3g) = 1/3.

# If g ∤ k(8a2-211), then k(8a2-211)/g is not integer, distance to Z ≥ 1/g.
# Then dist(zeta0, Z) ≥ 1/g - 2k/(3g) — need care about signs.

# Let me compute dist(k(8a2-211)/g , Z) = || k(8a2-211)/g ||
# Since 8a2-211 mod g is fixed nonzero often.


def frac_dist_analysis(a2_max=200):
    print("\n||zeta0|| vs 1/(72 a2) for Bp|sM n=6:")
    worst = []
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
            Pv = 12 * a2v**2 - 317 * a2v + 5
            for k in range(1, (m - 1) // Bp_red + 1):
                sv = k * Bp_red  # positive; neg similar
                zeta0 = -sv * Pv / (36 * a2v * a2v)
                dist = abs(zeta0 - round(zeta0))
                bound = 1 / (72 * a2v)
                worst.append((dist / bound, a2v, k, g, dist, bound))
    worst.sort()
    print("smallest dist/bound:", worst[:5])
    print("all >= 1?", worst[0][0] >= 1)


frac_dist_analysis(400)

# Closed form: ||zeta0|| = || -k(8a2-211)/g - k R/(36 g a2^2) ||
# R = -24 a2^2 + 437 a2 - 5
# k R/(36 g a2^2) = k(-24)/(36 g) + k*437/(36 g a2) - 5k/(36 g a2^2)
# = -2k/(3g) + 437k/(36 g a2) - 5k/(36 g a2^2)

# zeta0 = -k(8a2-211)/g + 2k/(3g) - 437k/(36 g a2) + 5k/(36 g a2^2)
# Wait sign: zeta0 = -k(8a2-211)/g - k R/(36 g a2^2)
# = -k(8a2-211)/g - (-2k/(3g) + 437k/(36ga2) - ...)
# = -k(8a2-211)/g + 2k/(3g) - 437k/(36ga2) + ...

# Combine rational parts: k/g * ( -(8a2-211) + 2/3 ) + O(1/a2)
# = k/g * ( -8a2 + 211 + 2/3 ) + O(1/a2)
# = k/g * ( -8a2 + (633+2)/3 ) + O(1/a2)
# = k/g * ( -8a2 + 635/3 ) + O(1/a2)

# Better keep as fractions with denom 3g.

"""Characterize the |eps|<a2/2 bad-cong window analytically; then Bp|Num."""
import math
import sympy as sp
from collections import Counter

# eps = s Pn + 36 a2^2 zeta, Pn = 12 a2^2 (1-n) - 317 a2 + 5
# |eps|<a2/2 iff || s Pn / (36 a2^2) || < 1/(72 a2)
#
# s Pn / (36 a2^2) = s(1-n)/3 - 317 s/(36 a2) + 5 s/(36 a2^2)
#                   = -s(n-1)/3 + 317 s/(36 a2) - 5 s/(36 a2^2)  [sign: 1-n = -(n-1)]
#
# Wait: Pn/(36 a2^2) = 12 a2^2(1-n)/(36 a2^2) - 317 a2/(36 a2^2) + 5/(36 a2^2)
# = (1-n)/3 - 317/(36 a2) + 5/(36 a2^2)

# For ||s * that|| < 1/(72 a2) very small.
# Write s(n-1) = 3 mu + r, r=0,1,2 and mu ∈ Z.
# Then s(1-n)/3 = -s(n-1)/3 = -mu - r/3
# s Pn/(36 a2^2) = -mu - r/3 - 317 s/(36 a2) + 5 s/(36 a2^2)
# Distance to Z: || -r/3 - 317 s/(36 a2) + 5 s/(36 a2^2) || < 1/(72 a2)
# (absorbing -mu into integer)

# Let frac(x) = dist to Z.
# Need || r/3 + 317 s/(36 a2) - 5 s/(36 a2^2) || < 1/(72 a2)

# Multiply by 36 a2: 
# || 12 a2 r + 317 s - 5 s/a2 || < 36 a2 /(72 a2) = 1/2
# For this to make sense, 5s/a2 needs to be handled: multiply by 36 a2^2 instead:
# || 12 a2^2 s(1-n) - 317 a2 s + 5 s || < 36 a2^2 /(72 a2) = a2/2
# which is |s Pn| minimized over the integer part — circular.

# Clear condition with r:
# || r/3 + 317 s/(36 a2) - 5s/(36 a2^2) || < 1/(72 a2)
#
# Let theta = 317 s/(36 a2) - 5s/(36 a2^2)
# |theta| ≤ 317 (m-1)/(36 a2) + 5(m-1)/(36 a2^2) < 317*12/36 + O(1/a2) = 317/3 ≈ 105.67
#
# So theta can be large; r/3 + theta needs to be VERY close to an integer.

# Equivalently: 12 a2^2 * (r/3 + theta) = 4 a2^2 r + 317 a2 s - 5 s
# needs to be within a2/2 of a multiple of 36 a2^2? 
# 
# Exact integer criterion:
# There exists integer zeta such that |s Pn + 36 a2^2 zeta| < a2/2
# ⇔ exists zeta: |12 a2^2 s(1-n) - 317 a2 s + 5 s + 36 a2^2 zeta| < a2/2

# Factor s: if we also need eps ≡ 5s (mod a2):
# 5s - eps = a2 vf1
# 5s - s Pn - 36 a2^2 zeta = a2 vf1
# s(5 - Pn) - 36 a2^2 zeta = a2 vf1
# We had vf1 = 12 a2 s(n-1) + 317 s - 36 a2 zeta ∈ Z automatically if zeta∈Z!

# So vf1∈Z is AUTOMATIC under bad cong with integer zeta!
# The only extra from vf1 was already built in.
# Wait - is that true? vf1 = 12 a2 s(n-1)+317 s - 36 a2 zeta is always integer for integer vars. YES!
# So the (5s-eps)%a2==0 check is REDUNDANT under bad cong!

# Verify: eps = s Pn + 36 a2^2 zeta
# 5s - eps = 5s - s Pn - 36 a2^2 zeta = s(5-Pn) - 36 a2^2 zeta
# (5s-eps)/a2 = s(5-Pn)/a2 - 36 a2 zeta
# 5-Pn = 5 - 12 a2^2(1-n) + 317 a2 - 5 = 12 a2^2(n-1) + 317 a2
# (5-Pn)/a2 = 12 a2 (n-1) + 317 — integer! Yes redundant.


def window_only(a2_max=30):
    """All bad-cong window hits (vf1 auto). Then test Bp|Num."""
    hits_w = []
    hits_bp = []
    for a2v in range(1, a2_max + 1):
        if a2v % 3 == 0:
            continue
        mv = 12 * a2v - 1
        Mv = (3 * a2v - 1) * (4 * a2v - 1) * (12 * a2v - 5) * (12 * a2v - 1)
        Cv = 24 * a2v - 1
        mod = 36 * a2v * a2v
        for nv in range(1, mv):
            Bp = 4 * a2v * nv - 1
            if Bp <= 0 or Bp % 3 == 0:
                continue
            Pn = 12 * a2v * a2v * (1 - nv) - 317 * a2v + 5
            for sv in range(-mv + 1, mv):
                if sv == 0:
                    continue
                # min |eps|
                # rem = centered(sv*Pn, mod)
                r = (sv * Pn) % mod
                if r > mod - r:
                    r -= mod
                if abs(r) >= a2v / 2:
                    continue
                eps = r
                hits_w.append((a2v, nv, sv, eps))
                Num = sv * Mv + eps * Cv
                if Num % Bp == 0:
                    vf1 = 12 * a2v * sv * (nv - 1) + 317 * sv - 36 * a2v * (
                        # zeta from eps = s Pn + 36 a2^2 zeta
                        # zeta = (eps - s Pn) / (36 a2^2)
                        (eps - sv * Pn) // mod
                    )
                    v = -120 * sv + 24 * a2v * ((5 * sv - eps) // a2v)
                    hits_bp.append((a2v, nv, sv, eps, v, Bp))
    return hits_w, hits_bp


wh, bh = window_only(20)
print("window hits:", len(wh))
print("Bp|Num hits:", len(bh))
print("eps dist:", Counter(h[3] == 0 for h in bh))
print("v dist:", Counter(h[4] == 0 for h in bh))
print("sample bp hits:", bh[:20])

# Among window hits with eps≠0, how close is Num to 0 mod Bp?
print("\n=== Closest Num mod Bp for eps≠0 window ===")
closest = []
for a2v, nv, sv, eps in wh:
    if eps == 0:
        continue
    Bp = 4 * a2v * nv - 1
    Mv = (3 * a2v - 1) * (4 * a2v - 1) * (12 * a2v - 5) * (12 * a2v - 1)
    Cv = 24 * a2v - 1
    Num = sv * Mv + eps * Cv
    r = Num % Bp
    if r > Bp - r:
        r -= Bp
    closest.append((abs(r), abs(r) / Bp, a2v, nv, sv, eps, Bp))

closest.sort()
print("top closest:", closest[:15])
print("min |r|/Bp:", closest[0][1] if closest else None)
print("min |r|:", closest[0][0] if closest else None)
# Is min |r| always >= 1 (never 0) — yes if no eps≠0 in bh
# What's the gap vs 0?

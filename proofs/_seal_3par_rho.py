"""General 3∥a1, 3∤Bp: Bp | (sM + eps(24a2-1)) with |eps|<a2/2, z1≡s(1-n) (mod 3)."""
import math
import sympy as sp
from collections import defaultdict

a2, s, n, eps = sp.symbols("a2 s n eps", integer=True)

# M = (3a2-1)(4a2-1)(12a2-5)(12a2-1)
# Bp = 4 a2 n - 1
# Need |s M + eps(24a2-1)| ≡ 0 (mod Bp), |eps|<a2/2
# z1 = s(1-n) + 3 zeta  (bad congruence when 3∤Bp)
# eps = 12 a2^2 z1 - (317 a2 - 5) s
#     = 12 a2^2 s(1-n) + 36 a2^2 zeta - (317 a2 - 5)s
#     = s(12 a2^2 (1-n) - 317 a2 + 5) + 36 a2^2 zeta

# Define P_n = 12 a2^2 (1-n) - 317 a2 + 5
# eps = s P_n + 36 a2^2 zeta
# Center zeta0 = -s P_n / (36 a2^2)
# |eps|<a2/2 <=> ||zeta0|| < 1/(72 a2)

# Num = s M + eps (24a2-1) = s M + (s P_n + 36 a2^2 zeta)(24a2-1)
# = s [ M + P_n (24a2-1) ] + 36 a2^2 zeta (24a2-1)
# Need Bp | Num.

# At the exact center eps_c = s P_n + 36 a2^2 * round(zeta0) ≈ 0,
# Num ≈ s M. So Bp|sM is the center condition.
# Off center by at most a2/2 in eps: Num differs by at most (a2/2)(24a2-1)≈12 a2^2.

# LEMMA: |s M mod Bp|_centered > 12 a2^2  => impossible.
# (Unless Bp itself ≤ 24 a2^2 roughly, i.e. small n.)

# |Bp| = 4 a2 n - 1. For n ≥ 4 a2, |Bp| ≥ 16 a2^2 - 1 > 2 * 12 a2^2, so centered residue
# can be up to |Bp|/2 > 12 a2^2, and random rho is typically large.

# Exact: Num = K Bp with |Num - s M| < 12 a2^2
# So K = round(s M / Bp) and |s M / Bp - K| < 12 a2^2 / |Bp|

print("=== gcd(24a2-1, Bp) by n ===")
# gcd(24a2-1, 4a2*n-1)
# Use resultants / Euclidean:
# 24a2-1 = (6/n)*(4a2*n) - 1 = (6/n)(Bp+1)-1
for nv in range(1, 13):
    # gcd as poly in a2: gcd(24a2-1, 4*nv*a2-1)
    g = sp.gcd(24 * a2 - 1, 4 * nv * a2 - 1)
    print(f"n={nv}: poly-gcd={g}, eval at a2=1: gcd({24-1},{4*nv-1})={math.gcd(23,4*nv-1)}")

# Euclidean integer: gcd(24a2-1, 4a2*n-1) = gcd(24a2-1, (4a2*n-1)*6 - (24a2-1)*n )
# = gcd(24a2-1, 24 a2 n - 6 - 24 a2 n + n) = gcd(24a2-1, n-6)
# YES! gcd(24a2-1, 4a2 n - 1) = gcd(24a2-1, n-6).

print("\nTHEOREM: gcd(24a2-1, Bp) = gcd(24a2-1, n-6)")
print("n=6: gcd=|Bp|; n=5: gcd(24a2-1,1)=1; n=7: gcd(24a2-1,1)=1; n=3: gcd(24a2-1,3); etc.")

# So for n≢6 (mod 24a2-1), d=gcd(Bp,24a2-1)=gcd(24a2-1,n-6) is a divisor of n-6, hence |d|≤|n-6| or divides.

# Condition: eps(24a2-1) ≡ -s M (mod Bp)
# Let d = gcd(24a2-1, Bp) = gcd(24a2-1, n-6).
# Need d | s M. Then eps ≡ -s M * inv(24a2-1) (mod Bp/d), scaled.

# Scan survivors of |eps| window with bad cong and Bp|Num


def scan_survivors(a2_max=40, n_max=None):
    surv = []
    stats = defaultdict(int)
    for a2v in range(1, a2_max + 1):
        if a2v % 3 == 0:
            continue
        Mv = (3 * a2v - 1) * (4 * a2v - 1) * (12 * a2v - 5) * (12 * a2v - 1)
        mv = 12 * a2v - 1
        n_hi = min(mv - 1, n_max) if n_max else mv - 1
        for nv in range(1, n_hi + 1):
            Bp = 4 * a2v * nv - 1
            if Bp % 3 == 0 or Bp == 0:
                stats["3|Bp"] += 1
                continue
            d = math.gcd(24 * a2v - 1, abs(n - 6) if False else abs(nv - 6))
            # Actually gcd(24a2-1, nv-6)
            d = math.gcd(24 * a2v - 1, abs(nv - 6))
            # Also verify = gcd(24a2-1, Bp)
            assert d == math.gcd(24 * a2v - 1, Bp) or d == math.gcd(24 * a2v - 1, abs(Bp))
            for sv in range(1, mv):
                # Check if bad cong can meet |eps|<a2/2
                Pn = 12 * a2v * a2v * (1 - nv) - 317 * a2v + 5
                # zeta0 = -s Pn / (36 a2^2)
                # Need ||zeta0|| < 1/(72 a2)
                # eps = s Pn + 36 a2^2 zeta
                target = -sv * Pn / (36.0 * a2v * a2v)
                z0 = round(target)
                best_eps = abs(sv * Pn + 36 * a2v * a2v * z0)
                best_z = z0
                for dz in (-1, 1):
                    e2 = abs(sv * Pn + 36 * a2v * a2v * (z0 + dz))
                    if e2 < best_eps:
                        best_eps = e2
                        best_z = z0 + dz
                if best_eps >= a2v / 2:
                    stats["eps_window_fail"] += 1
                    continue
                stats["eps_window_ok"] += 1
                # Check Bp | Num = s M + eps (24a2-1)
                eps_v = sv * Pn + 36 * a2v * a2v * best_z
                # sign of eps
                Num = sv * Mv + eps_v * (24 * a2v - 1)
                if Num % Bp == 0:
                    # Also need a2 | 5s - eps? vf1 = (5s - eps)/a2 must be integer
                    # eps = 5s - a2 vf1, so eps ≡ 5s (mod a2)
                    if (5 * sv - eps_v) % a2v == 0:
                        vf1 = (5 * sv - eps_v) // a2v
                        v = -120 * sv + 2 * (12 * a2v) * vf1
                        surv.append(
                            {
                                "a2": a2v,
                                "n": nv,
                                "s": sv,
                                "eps": eps_v,
                                "Bp": Bp,
                                "v": v,
                                "d": d,
                                "rho": (sv * Mv) % Bp,
                            }
                        )
                        stats["survivor"] += 1
                    else:
                        stats["vf1_not_int"] += 1
                else:
                    stats["Bp_nmid_Num"] += 1
    return surv, stats


print("\n=== Scan small a2 for true survivors ===")
surv, stats = scan_survivors(20, n_max=30)
print("stats:", dict(stats))
print("survivors:", len(surv))
for s in surv[:30]:
    print(s)

# Note: v=0 is Hamming-1 excluded; count nonzero v
nonzero = [x for x in surv if x["v"] != 0]
print("nonzero v:", len(nonzero))
for s in nonzero[:20]:
    print(s)

"""General: Bp|sM => n in {1,3} or Bp|s; eps≠0 impossible by size; seal 3∥a1."""
import math


def check_Bp_divides_M(a2_max=200):
    bad = []
    for a2 in range(1, a2_max + 1):
        if a2 % 3 == 0:
            continue
        M = (3 * a2 - 1) * (4 * a2 - 1) * (12 * a2 - 5) * (12 * a2 - 1)
        m = 12 * a2 - 1
        for n in range(1, m - 1):
            Bp = 4 * a2 * n - 1
            if Bp % 3 == 0:
                continue  # 3|Bp branch separate
            if Bp != 0 and M % Bp == 0:
                bad.append((a2, n, Bp, M // Bp))
            if Bp != 0 and M % (-Bp) == 0:
                bad.append((a2, n, -Bp, M // (-Bp)))
    return bad


bad = check_Bp_divides_M(100)
print("Bp|M hits (3∤Bp, 3∤a2):", len(bad))
print("unique n values:", sorted(set(h[1] for h in bad)))
print("sample:", bad[:20])

# Also Bp|s M with Bp not dividing M: then Bp shares factors with s only
# I.e. every prime of Bp divides s (since not M)
# So |Bp| divides |s| * (M's contribution from partial gcd)
# Let d=gcd(Bp,M), Bp' = Bp/d, M'=M/d. Then Bp'|s M' and gcd(Bp',M')=1 => Bp'|s
# |Bp'| ≤ |s| < m = 12 a2 - 1


def check_partial(a2_max=80):
    """For each a2,n: d=gcd(Bp,M), Bp'=|Bp|/d; if Bp'>1 and Bp' doesn't divide small s range, note."""
    special = []
    for a2 in range(1, a2_max + 1):
        if a2 % 3 == 0:
            continue
        M = abs((3 * a2 - 1) * (4 * a2 - 1) * (12 * a2 - 5) * (12 * a2 - 1))
        m = 12 * a2 - 1
        for n in range(1, min(m - 1, 40)):  # cap n for speed; large n has large Bp'
            Bp = abs(4 * a2 * n - 1)
            if Bp % 3 == 0:
                continue
            d = math.gcd(Bp, M)
            Bp_p = Bp // d
            if Bp_p > m - 1:
                # Bp' > max |s|, impossible for Bp'|s
                continue
            if Bp_p == 1:
                # Bp|d|M, already in Bp|M case
                special.append(("divM", a2, n, Bp, d))
            else:
                special.append(("Bp_p_le_s", a2, n, Bp, d, Bp_p))
    return special


sp = check_partial(50)
divM = [x for x in sp if x[0] == "divM"]
bps = [x for x in sp if x[0] == "Bp_p_le_s"]
print("\ndivM count", len(divM), "sample", divM[:10])
print("Bp_p<=s possible count", len(bps), "sample", bps[:15])
print("Bp_p values sample", sorted(set(x[5] for x in bps))[:20])

# THEOREM: eps=0 => v=0. 
# If Bp|sM (exact, needed for eps compensating only the zero remainder), then either
# (i) Bp|M => n in known list => eps=0 forced by gcd with (24a2-1) size => v=0
# (ii) Bp'|s with Bp'>1 => |eps| compensation: 
#     Num = s M + eps(24a2-1) = K Bp
#     s M = Q Bp + 0 if Bp|sM, then Num = eps(24a2-1), need Bp|eps(24a2-1)
#     Same size: Bp/gcd(Bp,24a2-1)|eps, forces eps=0 for |Bp| large.

print("\n=== When Bp|sM exactly, Num=eps(24a2-1), force eps=0 ===")


def force_eps0_when_Bp_div_sM(a2_max=100):
    forced = []
    not_forced = []
    for a2 in range(1, a2_max + 1):
        if a2 % 3 == 0:
            continue
        M = abs((3 * a2 - 1) * (4 * a2 - 1) * (12 * a2 - 5) * (12 * a2 - 1))
        m = 12 * a2 - 1
        for n in range(1, m - 1):
            Bp = abs(4 * a2 * n - 1)
            if Bp % 3 == 0 or Bp == 0:
                continue
            # Check if some s in 1..m-1 has Bp|sM
            # Equivalent: Bp/gcd(Bp,M) divides s
            d = math.gcd(Bp, M)
            Bp_p = Bp // d
            if Bp_p > m - 1:
                continue  # no s
            # For such s, Num=eps(24a2-1) needs Bp|eps(24a2-1)
            g = math.gcd(Bp, 24 * a2 - 1)
            thresh = Bp // g
            if thresh > a2 / 2:
                forced.append((a2, n, Bp, thresh))
            else:
                not_forced.append((a2, n, Bp, thresh, g))
    return forced, not_forced


forced, not_forced = force_eps0_when_Bp_div_sM(80)
print("forced eps0:", len(forced))
print("NOT forced (edge):", not_forced[:30], "count", len(not_forced))

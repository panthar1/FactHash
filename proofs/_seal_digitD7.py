"""Find all a where min_s < m and check real secondary hits."""
import math


def min_s_info(a):
    G = math.gcd(a, 120)
    ap = a // G
    poly = 2 * a * a - 7 * a + 10
    g2 = G * G
    need = g2 // math.gcd(g2, abs(poly))
    # Also need a'|s' already folded: s = ap^2 * s2 with s2 multiple of need
    # But wait: also Y|qB: r=-2s(a-5)(a-1)/a must be integer
    return ap * ap * need, ap, G, need, poly


candidates = []
for a in range(5, 5000):
    ms, ap, G, need, poly = min_s_info(a)
    m = a - 1
    if ms < m:
        candidates.append((a, ms, m, ap, G, need, poly))

print("candidates with min_s < m:", len(candidates))
for c in candidates[:50]:
    print(c)

# For each candidate, find s = ap^2 * need * t < m with a|120s (auto if construction right)
# and a|(r-5s), Y|qB


def check_a(a):
    G = math.gcd(a, 120)
    ap = a // G
    poly = 2 * a * a - 7 * a + 10
    need = G * G // math.gcd(G * G, abs(poly))
    hits = []
    s2 = need
    while ap * ap * s2 < a:  # s < a (use <= m =a-1)
        s = ap * ap * s2
        if 1 <= s <= a - 2:  # s digit-ish < m
            # verify a|120s
            if (120 * s) % a:
                s2 += need
                continue
            # r = -2s(a-5)(a-1)/a
            num = -2 * s * (a - 5) * (a - 1)
            if num % a:
                s2 += need
                continue
            r = num // a
            if (r - 5 * s) % a == 0:
                hits.append((s, r, (r - 5 * s) // a))
        s2 += need
    return hits


print("\n=== actual a|(r-5s) hits ===")
all_hits = []
for a, ms, m, ap, G, need, poly in candidates:
    h = check_a(a)
    if h:
        all_hits.append((a, h))
        print("a", a, "hits", h)

print("total a with hits", len(all_hits))

# Also verify for a=30,s=9 the full kappa, W0, D|W0, etc and A,L'
print("\n=== detail a=30 s=9 ===")
a, s = 30, 9
m = 29
v = 0
P4 = (a - 2) * (a - 3) * (a - 4) * (a - 5)
d1 = s * P4 + v
print("a|d1", d1 % a == 0)
kappa = 2 * d1 // a
print("kappa", kappa, "kappa-960s", kappa - 960 * s)
W0 = -m * kappa + v
D, B, Y = a - 4, a - 3, a - 2
print("D|W0", W0 % D == 0, "W0", W0, "qD", W0 // D)
qD = W0 // D
print("B|(qD+v)", (qD + v) % B == 0)
qB = (qD + v) // B
print("Y|qB", qB % Y == 0, "qB", qB, "r", qB // Y)
r = qB // Y
print("r-5s", r - 5 * s, "a|(r-5s)", (r - 5 * s) % a == 0)

# For full a|H4 need N_H / (c* YBD) divisible by a
# N_H = W0 + D(B+1)v + YBD*((A+1)v + s L')
# v=0: N_H = W0 + YBD * s L'
# L' = a n_L - 5, digit at m-5: max U = m-4 = a-5, so L' = a-5 only (n_L=1)
L = a - 5
A = a - 1  # U_{m-1} for one of the pair? Actually A differs between N,N'
# For packaging H4 = N_H/(c* Y B D), with A in the formula for s_D
# When v=0, N_H = W0 + s L' Y B D
NH = W0 + s * L * Y * B * D
print("NH", NH)
print("YBD", Y * B * D, "NH/(YBD)", NH / (Y * B * D) if NH % (Y * B * D) == 0 else "not div")

"""
Clean seal for 3∥a1, 3∤Bp branch.

Setup:
  a=12 a2, a1=3 a2, 3∤a2
  Bp=4 a2 n -1, 3∤Bp
  Bad: z1 ≡ s(1-n) (mod 3)
  eps = 12 a2² z1 - (317 a2 - 5)s, |eps|<a2/2
  eps = 5s - a2 vf1  (so vf1=(5s-eps)/a2 ∈ Z)
  Num = s M + eps(24a2-1), M=(3a2-1)(4a2-1)(12a2-5)(12a2-1)
  Need Bp|Num for t = H4/Bp to be integer (with the R form).

THEOREM 0: gcd(24a2-1, Bp)=gcd(24a2-1, n-6).
THEOREM 1: eps=0 ⇒ vf1=5s/a2 ⇒ v=-120s+24 a2*(5s/a2)=0 ⇒ Hamming-1.
"""
import math
from collections import Counter, defaultdict


def gcd(a, b):
    return math.gcd(a, b)


def centered(a, m):
    if m <= 0:
        raise ValueError
    r = a % m
    if r > m - r:
        r -= m
    return r


def check_theorem0(a2_max=100):
    bad = []
    for a2 in range(1, a2_max + 1):
        C = 24 * a2 - 1
        for n in range(1, 12 * a2):
            Bp = 4 * a2 * n - 1
            d1 = gcd(C, Bp)
            d2 = gcd(C, abs(n - 6))
            if d1 != d2:
                bad.append((a2, n, d1, d2))
    return bad


print("Thm0 fails:", check_theorem0(80))


def inv_mod(a, m):
    a %= m
    return pow(a, -1, m)


def scan_all(a2_max=50):
    """For each a2,n,s: if bad-cong eps in window and Bp|Num and vf1 int, record."""
    hits = []
    for a2 in range(1, a2_max + 1):
        if a2 % 3 == 0:
            continue
        M = (3 * a2 - 1) * (4 * a2 - 1) * (12 * a2 - 5) * (12 * a2 - 1)
        m = 12 * a2 - 1
        C = 24 * a2 - 1  # = 24a2-1
        for n in range(1, m):
            Bp = 4 * a2 * n - 1
            if Bp <= 0 or Bp % 3 == 0:
                continue
            d = gcd(C, abs(n - 6))
            Bp1 = Bp // d
            C1 = C // d
            # Pn for bad cong
            Pn = 12 * a2 * a2 * (1 - n) - 317 * a2 + 5
            mod = 36 * a2 * a2  # eps = s Pn + mod*zeta

            for s in range(-m + 1, m):
                if s == 0:
                    continue
                # min |eps| under bad cong
                # eps = s*Pn + mod*zeta
                if mod == 0:
                    continue
                rem0 = centered(s * Pn, mod)
                if abs(rem0) >= a2 / 2:
                    continue
                eps = rem0
                # vf1
                if (5 * s - eps) % a2 != 0:
                    continue
                # d|sM required
                if (s * M) % d != 0:
                    continue
                # eps ≡ -(sM/d) * inv(C1) (mod Bp1)
                target = -((s * M) // d) % Bp1
                # need eps ≡ target * inv(C1) (mod Bp1)
                try:
                    iC = inv_mod(C1, Bp1)
                except ValueError:
                    continue
                need = (target * iC) % Bp1
                need_c = centered(need, Bp1)
                # eps must ≡ need (mod Bp1). Since |eps|<a2/2 and typically Bp1 > a2,
                # either eps == need_c, or Bp1 ≤ a2 (small).
                if Bp1 > a2:
                    if eps != need_c:
                        # also check eps == need_c + Bp1? no, |eps|<a2/2 < Bp1/2
                        continue
                else:
                    if (eps - need) % Bp1 != 0:
                        continue
                vf1 = (5 * s - eps) // a2
                v = -120 * s + 24 * a2 * vf1
                hits.append(
                    dict(a2=a2, n=n, s=s, eps=eps, v=v, Bp=Bp, d=d, Bp1=Bp1, M_mod_Bp=centered(s * M, Bp))
                )
    return hits


hits = scan_all(25)
print(f"hits: {len(hits)}")
print("v=0:", sum(1 for h in hits if h["v"] == 0))
print("v≠0:", sum(1 for h in hits if h["v"] != 0))
nz = [h for h in hits if h["v"] != 0]
print("n dist:", Counter(h["n"] for h in hits))
print("eps=0 count:", sum(1 for h in hits if h["eps"] == 0))
print("eps≠0 count:", sum(1 for h in hits if h["eps"] != 0))
if nz:
    print("NONZERO sample:", nz[:15])
else:
    print("No nonzero v — all hits are Hamming-1 (eps=0 path)")

# Show eps≠0 hits if any
eps_nz = [h for h in hits if h["eps"] != 0]
print("eps≠0 hits:", len(eps_nz))
for h in eps_nz[:20]:
    print(h)

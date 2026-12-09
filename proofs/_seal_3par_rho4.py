"""When does bad-cong even enter |eps|<a2/2? Then check Bp|Num."""
import math
from collections import Counter


def centered(a, m):
    r = a % m
    if r > m - r:
        r -= m
    return r


def window_hits(a2_max=80):
    """All (a2,n,s) with 3∤a2, 3∤Bp, |eps_bad|<a2/2, and vf1 integer."""
    hits = []
    for a2 in range(1, a2_max + 1):
        if a2 % 3 == 0:
            continue
        m = 12 * a2 - 1
        M = (3 * a2 - 1) * (4 * a2 - 1) * (12 * a2 - 5) * (12 * a2 - 1)
        C = 24 * a2 - 1
        mod = 36 * a2 * a2
        for n in range(1, m):
            Bp = 4 * a2 * n - 1
            if Bp <= 0 or Bp % 3 == 0:
                continue
            Pn = 12 * a2 * a2 * (1 - n) - 317 * a2 + 5
            gP = math.gcd(abs(Pn), mod)
            # Possible eps multiples of gP
            if gP >= a2 / 2 and gP != 0:
                # only eps=0: need mod|s Pn i.e. (mod/gP)|s since gcd(Pn/gP,mod/gP)=1
                step = mod // gP
                ss = []
                if step < m:
                    for t in range(1, (m - 1) // step + 1):
                        ss.append(t * step)
                        ss.append(-t * step)
                for s in ss:
                    if abs(s) >= m:
                        continue
                    if (5 * s) % a2 != 0:
                        continue
                    eps = 0
                    hits.append((a2, n, s, eps, Bp, "eps0_forced"))
                continue

            # General: solve for each small eps
            Pn1 = abs(Pn) // gP * (1 if Pn >= 0 else -1)
            # Use Pn // gP 
            Pn1 = Pn // gP
            mod1 = mod // gP
            if math.gcd(abs(Pn1), mod1) != 1:
                # shouldn't happen
                continue
            base = Pn1 % mod1
            if base == 0 or math.gcd(base, mod1) != 1:
                continue
            def egcd_inv(a, m):
                t, newt = 0, 1
                r, newr = m, a % m
                while newr != 0:
                    q = r // newr
                    t, newt = newt, t - q * newt
                    r, newr = newr, r - q * newr
                if r > 1:
                    return None
                return t % m

            inv = egcd_inv(base, mod1)
            if inv is None:
                continue
            maxk = int((a2 / 2 - 1e-12) / gP)
            for ke in range(-maxk, maxk + 1):
                eps = ke * gP
                s0 = ((eps // gP) * inv) % mod1
                # s ≡ s0 (mod mod1)
                cands = set()
                if mod1 >= m:
                    for sc in (s0, s0 - mod1, s0 + mod1, -(((-s0) % mod1)), None):
                        pass
                    for sc in [s0, s0 - mod1, s0 + mod1]:
                        if 0 < abs(sc) < m:
                            if centered(sc * Pn, mod) == eps or abs(centered(sc * Pn, mod)) < a2 / 2:
                                # verify exact eps match
                                if centered(sc * Pn, mod) == eps:
                                    cands.add(sc)
                else:
                    t_max = m // mod1 + 2
                    for t in range(-t_max, t_max + 1):
                        sc = s0 + t * mod1
                        if 0 < abs(sc) < m and centered(sc * Pn, mod) == eps:
                            cands.add(sc)
                for s in cands:
                    if (5 * s - eps) % a2 != 0:
                        continue
                    hits.append((a2, n, s, eps, Bp, "window"))
    return hits


wh = window_hits(40)
print("window+vf1 hits:", len(wh))
print("by tag:", Counter(h[5] for h in wh))
print("eps=0:", sum(1 for h in wh if h[3] == 0), "eps≠0:", sum(1 for h in wh if h[3] != 0))
print("n sample:", Counter(h[1] for h in wh).most_common(20))
print("sample:", wh[:25])

# Among window hits, which have Bp|Num?
M_hits = []
for a2, n, s, eps, Bp, tag in wh:
    M = (3 * a2 - 1) * (4 * a2 - 1) * (12 * a2 - 5) * (12 * a2 - 1)
    C = 24 * a2 - 1
    Num = s * M + eps * C
    if Num % Bp == 0:
        vf1 = (5 * s - eps) // a2
        v = -120 * s + 24 * a2 * vf1
        M_hits.append((a2, n, s, eps, v, Bp, tag))

print("\nBp|Num hits:", len(M_hits))
print("v=0:", sum(1 for h in M_hits if h[4] == 0), "v≠0:", sum(1 for h in M_hits if h[4] != 0))
for h in M_hits[:30]:
    print(h)

"""Seal 3|Bp branch under 3∥a1: show 3∤t always (or empty DB)."""
import math
import sympy as sp

# When 3|Bp and 3∤a2: Bp=4 a2 n -1 ≡ 0 (mod 3)
# 4 a2 n ≡ 1 (mod 3). 4≡1, so a2 n ≡ 1 (mod 3).
# Since 3∤a2, a2≡1 or 2 (mod 3), n ≡ a2^{-1} (mod 3).

# From md: delta ≡ 0 (mod 3) automatically when 3|Bp.
# Then Bp(t+1) = 3 Psi - delta = 3(Psi - delta1), so t+1 = 3(...)/Bp.
# Need v3(Bp) vs v3(3(...)) to determine if 3|t or 3|(t+1).

# H4 = Bp * t. For 3|t: v3(H4) ≥ v3(Bp)+1.
# For 3∤t: v3(H4) = v3(Bp).

a2, n, s, z1 = sp.symbols("a2 n s z1", integer=True)
# Use H4 formula from earlier context
# From summary: H4 expression in a2,n,s,z1

# From injectivity md / prior seals - reconstruct H4
# H|_{u=u(z)} with z=4 z1, a1=3 a2:
# Actually from _seal scripts:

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

Bp = 4 * a2 * n - 1
# On center z1 = s(317 a2 - 5)/(12 a2^2) + eps/(12 a2^2)
eps = sp.symbols("eps", integer=True)
z1c = ((317 * a2 - 5) * s + eps) / (12 * a2**2)
H4e = sp.simplify(H4.subs(z1, z1c))
print("H4=", sp.factor(sp.together(H4e)))

# For 3|Bp: set Bp=3 Bp3, check v3(H4) vs v3(Bp)


def scan_3Bp(a2_max=80, m_cap=None):
    """Find DB-like points with 3|Bp, 3∤a2, and check v3(H4)-v3(Bp)."""
    hits = []
    for a2v in range(1, a2_max + 1):
        if a2v % 3 == 0:
            continue
        mv = 12 * a2v - 1
        if m_cap and mv > m_cap:
            break
        for nv in range(1, mv):
            Bp = 4 * a2v * nv - 1
            if Bp <= 0 or Bp % 3 != 0:
                continue
            # For each s, take eps-minimizing z1 (not necessarily bad cong)
            # and check if Bp divides H4 (DB condition proxy)
            for sv in range(1, mv):
                # center
                num = (317 * a2v - 5) * sv
                den = 12 * a2v * a2v
                # find eps with |eps|<a2/2 and (5s-eps)%a2==0 making H4/Bp int
                # brute eps
                found = False
                for ep in range(-int(a2v / 2), int(a2v / 2) + 1):
                    if (5 * sv - ep) % a2v != 0:
                        continue
                    # z1 = (num + ep)/den must be int
                    if (num + ep) % den != 0:
                        continue
                    z1v = (num + ep) // den
                    H4v = (
                        288 * a2v**2 * nv * z1v
                        + 144 * a2v**2 * sv
                        - 7608 * a2v * nv * sv
                        - 156 * a2v * sv
                        - 48 * a2v * z1v
                        + 110 * nv * sv
                        + 1327 * sv
                        - z1v
                    )
                    if H4v % Bp != 0:
                        continue
                    t = H4v // Bp
                    v3_Bp = 0
                    b = Bp
                    while b % 3 == 0:
                        b //= 3
                        v3_Bp += 1
                    v3_H = 0
                    h = abs(H4v) if H4v else 0
                    if h == 0:
                        v3_t = 99
                    else:
                        while h % 3 == 0:
                            h //= 3
                            v3_H += 1
                        v3_t = v3_H - v3_Bp
                    hits.append((a2v, nv, sv, ep, t, v3_Bp, v3_t, v3_t >= 1))
                    found = True
                    break  # one eps per s enough for census
    return hits


hits = scan_3Bp(30)
print("3|Bp hits with Bp|H4:", len(hits))
print("3|t:", sum(1 for h in hits if h[7]))
print("3∤t:", sum(1 for h in hits if not h[7]))
print("sample 3|t:", [h for h in hits if h[7]][:10])
print("sample 3∤t:", [h for h in hits if not h[7]][:10])

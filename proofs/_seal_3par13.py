"""Numeric + analytic: (1) 3|Bp hit valuations; (2) 3∤Bp via ||sM||_Bp."""
import math
from sympy import factorint


def v3(x):
    x = abs(int(x))
    if x == 0:
        return 999
    v = 0
    while x % 3 == 0:
        x //= 3
        v += 1
    return v


def vf1_of(a2, s):
    """Unique vf1 = round(5s/a2) in window."""
    a = 12 * a2
    center = 5 * s / a2
    radius = (a - 5) / (2.0 * a)  # for |v|=| -120s + 2a vf1 | <= a-5
    # |24 a2 vf1 - 120 s| <= 12 a2 - 5
    # |vf1 - 5s/a2| <= (12 a2 - 5)/(24 a2)
    rad = (12 * a2 - 5) / (24.0 * a2)
    cands = []
    for vf1 in range(int(math.floor(center - rad)) - 1, int(math.ceil(center + rad)) + 2):
        if abs(vf1 - center) <= rad + 1e-15:
            cands.append(vf1)
    return cands


# Known hit
a2, s, n = 17, 181, 161
cands = vf1_of(a2, s)
print("vf1 cands", cands)
vf1 = cands[0]
assert (317 * s - vf1) % (12 * a2) == 0
z1 = (317 * s - vf1) // (12 * a2)
eps = 5 * s - a2 * vf1
print("z1", z1, "eps", eps, "bound", a2 / 2)

Bp = 4 * a2 * n - 1
Bp1 = Bp // 3
print("Bp", Bp, "v3", v3(Bp), "Bp1", Bp1, "v3(Bp1)", v3(Bp1))

U = (
    -216 * Bp1 * a2 * vf1
    + 990 * Bp1 * s
    + 1728 * a2**3 * s
    - 1872 * a2**2 * s
    + 708 * a2 * s
    - 24 * a2 * vf1
    + 13 * s
    + vf1
)
print("U", U, "v3(U)", v3(U))
t = U // (36 * Bp1 * a2)
print("t", t, "t%3", t % 3, "v3(t)", v3(t))

# Now scan ALL 3|Bp DB hits for a2<200, 3∤a2 and record v3(U), t%3
print("\n=== scan 3|Bp ===")
hits_3 = []
hits_n3 = []
for a2v in range(1, 120):
    if a2v % 3 == 0:
        continue
    m = 12 * a2v - 1
    a = 12 * a2v
    for sv in range(1, m):
        cands = vf1_of(a2v, sv)
        if len(cands) != 1:
            continue
        vf1v = cands[0]
        if (317 * sv - vf1v) % (12 * a2v):
            continue
        z1v = (317 * sv - vf1v) // (12 * a2v)
        # kappa filter lightly: v = -120s+2a vf1, need a|d1 roughly via construction z
        P4 = (m - 1) * (m - 2) * (m - 3) * (m - 4)
        v = -120 * sv + 2 * a * vf1v
        d1 = sv * P4 + v
        if d1 % a:
            continue
        kappa = 2 * d1 // a
        if (kappa - 960 * sv) % a:
            continue
        # rem R
        R = (
            576 * a2v**3 * sv
            - 624 * a2v**2 * sv
            + 96 * a2v**2 * z1v
            - 2300 * a2v * sv
            - 4 * a2v * z1v
            + 110 * sv
        )
        if R == 0:
            continue
        # factor R for Bp candidates
        fac = factorint(abs(R), limit=10**7)
        divs = [1]
        for p, e in fac.items():
            divs = [d * (p**k) for d in divs for k in range(e + 1)]
        for Bp_v in divs:
            if (Bp_v + 1) % (4 * a2v):
                continue
            nv = (Bp_v + 1) // (4 * a2v)
            if not (1 <= nv <= m - 2):
                continue
            # compute H4 and t
            H4 = (
                288 * a2v**2 * nv * z1v
                + 144 * a2v**2 * sv
                - 7608 * a2v * nv * sv
                - 156 * a2v * sv
                - 48 * a2v * z1v
                + 110 * nv * sv
                + 1327 * sv
                - z1v
            )
            if H4 % Bp_v:
                continue
            tv = H4 // Bp_v
            if Bp_v % 3 == 0:
                hits_3.append(
                    (
                        m,
                        sv,
                        nv,
                        v3(Bp_v),
                        v3(H4),
                        tv % 3,
                        (z1v - sv * (1 - nv)) % 3,
                    )
                )
            else:
                zcond = (z1v - sv * (1 - nv)) % 3
                hits_n3.append((m, sv, nv, tv % 3, zcond, R, Bp_v))

print("3|Bp hits:", len(hits_3))
for h in hits_3[:20]:
    print(" ", h)
print("t%3 set", set(h[5] for h in hits_3))
print("v3(H4)-v3(Bp) set", set(h[4] - h[3] for h in hits_3))

print("\n3∤Bp hits:", len(hits_n3))
for h in hits_n3[:20]:
    print(" ", h)
print("zcond set", set(h[4] for h in hits_n3))
print("among zcond=0:", [h for h in hits_n3 if h[4] == 0])

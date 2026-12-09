"""Full DB+Y filter on 3∥a1 z≡0 hits with 3|t."""
import math
from sympy import factorint, gcd


def vf1_of(a2, s):
    rad = (12 * a2 - 5) / (24.0 * a2)
    center = 5.0 * s / a2
    cands = []
    for vf1 in range(int(math.floor(center - rad)) - 1, int(math.ceil(center + rad)) + 2):
        if abs(vf1 - center) <= rad + 1e-12:
            cands.append(vf1)
    return cands


def alldivs(n):
    n = abs(int(n))
    fac = factorint(n, limit=10**8)
    divs = [1]
    for p, e in fac.items():
        divs = [d * (p**k) for d in divs for k in range(e + 1)]
    return sorted(divs)


bad_Y = []
surv_3t = []
for a2v in range(1, 100):
    if a2v % 3 == 0:
        continue
    a = 12 * a2v
    m = a - 1
    a1 = 3 * a2v
    d_slot = 2 * (a - 2)  # D=2(a-2)
    for sv in range(1, m):
        cands = vf1_of(a2v, sv)
        if len(cands) != 1:
            continue
        vf1v = cands[0]
        if (317 * sv - vf1v) % (12 * a2v):
            continue
        z1v = (317 * sv - vf1v) // (12 * a2v)
        P4 = (m - 1) * (m - 2) * (m - 3) * (m - 4)
        v = -120 * sv + 2 * a * vf1v
        d1 = sv * P4 + v
        if d1 % a:
            continue
        kappa = 2 * d1 // a
        if (kappa - 960 * sv) % a:
            continue
        # D-filter: D=2(a-2) should divide W0 = -m kappa + v, and digit c_D
        W0 = -m * kappa + v
        if d_slot == 0 or W0 % d_slot:
            continue
        qD = W0 // d_slot
        # B from R
        R = (
            576 * a2v**3 * sv
            - 624 * a2v**2 * sv
            + 96 * a2v**2 * z1v
            - 2300 * a2v * sv
            - 4 * a2v * z1v
            + 110 * sv
        )
        # Also R should equal -(qD + v)? check
        # From writeup qD+v = -R
        if qD + v + R != 0:
            # not on the clearing identity locus? still allow if B|R
            pass
        if R == 0:
            continue
        for Bp_v in alldivs(R):
            if (Bp_v + 1) % (4 * a2v):
                continue
            nv = (Bp_v + 1) // (4 * a2v)
            if not (1 <= nv <= m - 2):
                continue
            B = a * nv - 3
            if B <= 0 or B % 3:
                continue
            if (qD + v) % B:
                continue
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
            t = H4 // Bp_v
            if t % 3:
                continue  # only care about 3|t (dangerous)
            # 4B|H holds. Now check Y|qB
            # qB = (qD + (B+1)*v)/B
            if (qD + (B + 1) * v) % B:
                continue
            qB = (qD + (B + 1) * v) // B
            # Y ≡ -2 (mod a), Y|qB, 0<Y typically factoradic
            # Find Y dividing qB with Y≡-2 (mod a)
            if qB == 0:
                surv_3t.append((m, sv, nv, t, "qB0", B, qB))
                continue
            found = False
            for Y in alldivs(qB):
                if Y % a == (a - 2) % a and Y > 0:
                    # also -Y
                    found = True
                    bad_Y.append((m, sv, nv, t, Y, B, qB))
                if (qB % a == 0) and ((a - 2) % a == 0):
                    pass
            # also check negative divisors conceptually: Y could be a j - 2
            # Scan j such that Y=a*j-2 divides qB and 1<=Y (j>=1)
            for j in range(1, m):
                Y = a * j - 2
                if Y != 0 and qB % Y == 0:
                    bad_Y.append((m, sv, nv, t, Y, j, qB))
                    found = True
            if not found:
                surv_3t.append((m, sv, nv, t, "noY", B, qB))

print("3|t with no Y:", len(surv_3t))
for x in surv_3t[:30]:
    print(" ", x)
print("3|t WITH Y:", len(bad_Y))
for x in bad_Y[:30]:
    print(" ", x)

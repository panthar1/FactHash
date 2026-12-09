"""Seal 3∥a1: (A) 3|Bp => 9|(H4+Bp); (B) 3∤Bp => z1 ≢ s(1-n)."""
import math
import sympy as sp

a2, s, z1, n, vf1, Bp1 = sp.symbols("a2 s z1 n vf1 Bp1", integer=True)

# Exact H4+Bp after z1=(317s-vf1)/(12 a2) and 4 a2 n = 3 Bp1 + 1
# From prior: H4+Bp = N/(2 a2) with
# N = 432 Bp1 a2^2 z1 - 11412 Bp1 a2 s + 6 Bp1 a2 + 165 Bp1 s
#   + 288 a2^3 s - 312 a2^2 s + 48 a2^2 z1 - 1150 a2 s - 2 a2 z1 + 55 s
# But also substitute z1 and get in vf1.

# Direct: H4 with z=4z1, a1=3a2, then H4+Bp
a1 = 3 * a2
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
expr = sp.expand(H4 + Bp)

# Substitute vf1 relation and 3|Bp
expr2 = sp.simplify(
    expr.subs(
        {
            z1: (317 * s - vf1) / (12 * a2),
            n: (3 * Bp1 + 1) / (4 * a2),
        }
    )
)
print("H4+Bp=", sp.factor(sp.together(expr2)))
h = sp.together(expr2)
num, den = sp.fraction(h)
num = sp.expand(num)
den = sp.expand(den)
print("num=", sp.factor(num))
print("den=", den)

# Show num/den divisible by 9 as poly in a2,s,vf1,Bp1 when 3∤a2
# I.e. prove 9*den divides? Or h/9 is in Z[a2,s,vf1,Bp1] after clearing
# Use that Rem0 = Bp * rho = 3 Bp1 * rho, and Rem0 expressed in vf1

# Rem in vf1 form: rem = (1728 a2^3 s - 1872 a2^2 s + 708 a2 s - 24 a2 vf1 + 13 s + vf1)/3
rem = (
    1728 * a2**3 * s
    - 1872 * a2**2 * s
    + 708 * a2 * s
    - 24 * a2 * vf1
    + 13 * s
    + vf1
) / 3
# On DB rem = 3 Bp1 * rho, so rem/3 = Bp1 * rho
# c1 = 110 s - 24 a2 vf1
# t = (c1 + rho)/(4 a2), rho = rem/(3 Bp1)
# t+1 = (c1 + rem/(3 Bp1) + 4 a2)/(4 a2)

c1 = 110 * s - 24 * a2 * vf1
rho = rem / (3 * Bp1)
tp = sp.simplify((c1 + rho + 4 * a2) / (4 * a2))
print("\nt+1=", sp.factor(sp.together(tp)))

# For v3(t+1)>=1 when 3∤a2: need 3| numerator of t+1 after clearing
tp_c = sp.cancel(tp)
print("t+1 cancel=", tp_c)
nt, dt = sp.fraction(sp.together(tp_c))
print("num t+1=", sp.factor(sp.expand(nt)))
print("den t+1=", sp.factor(sp.expand(dt)))


# --- Part B: unique vf1 => z1 mod 3 vs s(1-n) ---
def vf1_window(a2v, sv):
    a = 12 * a2v
    center = 5 * sv / a2v
    radius = (a - 5) / (2.0 * a)
    out = []
    for vf1v in range(int(math.floor(center - radius)) - 1, int(math.ceil(center + radius)) + 2):
        if abs(vf1v - center) <= radius + 1e-15:
            v = -120 * sv + a * (2 * vf1v)
            if v != 0 and abs(v) <= a - 5:
                out.append(vf1v)
    return out


# Exact identity: 12 a2 z1 + vf1 = 317 s
# z1 - s(1-n) ≡ 0 mod 3 iff 12 a2 (z1 - s(1-n)) ≡ 0 mod 36 a2
# iff 317 s - vf1 - 12 a2 s(1-n) ≡ 0 mod 36 a2? Only if we know more.

# Mod 3 on 317s - vf1 = 12 a2 z1 ≡ 0, so vf1 ≡ 2s (mod 3) always.
# For z1 ≡ s(1-n) (mod 3): use mod 9 lift.
# 3 a2 z1 ≡ 2s - vf1 (mod 9)
# If z1 = s(1-n) + 3 ζ, then 3 a2 s(1-n) + 9 a2 ζ ≡ 2s - vf1 (mod 9)
# 3 a2 s(1-n) ≡ 2s - vf1 (mod 9)
# Since 9 a2 ζ ≡ 0 mod 9.

print("\n=== mod9 constraint for z1≡s(1-n) ===")
# 3 a2 s (1-n) ≡ 2s - vf1 (mod 9)
# Also 4 a2 n ≡ 1 (mod 3) or not for Bp cases

# With vf1 near 5s/a2, and vf1 ≡ 2s (mod 3):
# Check 3 a2 s(1-n) - 2s + vf1 ≡ 0 mod 9

# Express vf1 = 5s/a2 + eps exactly via the window inequality as a dyadic?
# From |24 a2 vf1 - 120 s| <= 12 a2 - 5
# Let Delta = 24 a2 vf1 - 120 s, |Delta| <= 12 a2 - 5
# vf1 = (120 s + Delta)/(24 a2) = 5s/a2 + Delta/(24 a2)

# Plug into 3 a2 s(1-n) ≡ 2s - vf1 (mod 9)
# This must hold in Q after clearing for the contradiction assumption.

# Better numerical proof structure for all a2:
# For each a2 with 3∤a2, each s in 1..m-1=12a2-2, if unique vf1 and z0 integral,
# then for each in-range n with Bp|rem and 3∤Bp, verify z1≢s(1-n);
# AND for 3|Bp verify 9|(H4+Bp).
# Then find the ANALYTIC reason from failures.

def rem_val(a2v, sv, z1v):
    return (
        576 * a2v**3 * sv
        - 624 * a2v**2 * sv
        + 96 * a2v**2 * z1v
        - 2300 * a2v * sv
        - 4 * a2v * z1v
        + 110 * sv
    )


def H4_val(a2v, sv, z1v, nv):
    return (
        288 * a2v**2 * nv * z1v
        + 144 * a2v**2 * sv
        - 7608 * a2v * nv * sv
        - 156 * a2v * sv
        - 48 * a2v * z1v
        + 110 * nv * sv
        + 1327 * sv
        - z1v
    )


from sympy import factorint


def alldivs(fac):
    divs = [1]
    for p, e in fac.items():
        divs = [d * (p**k) for d in divs for k in range(e + 1)]
    return divs


bad = []
ok_3bp = []
ok_n3bp = []
for a2v in range(1, 80):
    if a2v % 3 == 0:
        continue
    a = 12 * a2v
    m = a - 1
    a1 = 3 * a2v
    for sv in range(1, m):
        cands = vf1_window(a2v, sv)
        if len(cands) != 1:
            continue
        vf1v = cands[0]
        if (317 * sv - vf1v) % (12 * a2v):
            continue
        z1v = (317 * sv - vf1v) // (12 * a2v)
        if z1v < 0:
            continue
        # also need kappa condition: 2(s P4 + v) / a ≡ 960 s (mod a) already via construction?
        # v = -120s + 2 a vf1; d1 = s P4 + v; need a|d1 and kappa=2d1/a, (kappa-960s)%a=0
        P4 = (m - 1) * (m - 2) * (m - 3) * (m - 4)
        v = -120 * sv + 2 * a * vf1v
        d1 = sv * P4 + v
        if d1 % a:
            continue
        kappa = 2 * d1 // a
        if (kappa - 960 * sv) % a:
            continue
        d = a - 2
        if (2 * d - (m - 3)) % a:
            continue
        if not (0 <= (2 * d - (m - 3)) // a < m - 2):
            continue
        W0 = -m * kappa + v
        if W0 % (2 * d):
            continue
        rv = rem_val(a2v, sv, z1v)
        if rv == 0:
            continue
        try:
            fac = factorint(abs(rv), limit=10**6)
        except Exception:
            continue
        for Bp in alldivs(fac):
            if (Bp + 1) % (4 * a2v):
                continue
            nv = (Bp + 1) // (4 * a2v)
            if not (1 <= nv <= m - 2):
                continue
            H4 = H4_val(a2v, sv, z1v, nv)
            if H4 % Bp:
                continue
            t = H4 // Bp
            if Bp % 3 == 0:
                # need 9|(H4+Bp) or 3∤t
                if (H4 + Bp) % 9 == 0:
                    ok_3bp.append((m, sv, nv, t % 3, (H4 + Bp) % 27))
                elif t % 3 == 0:
                    bad.append(("3bp_t0", m, sv, nv, t))
                else:
                    ok_3bp.append((m, sv, nv, t % 3, "no9"))
            else:
                zcond = (z1v - sv * (1 - nv)) % 3
                if zcond == 0:
                    bad.append(("n3bp_z1eq", m, sv, nv, t))
                else:
                    ok_n3bp.append((m, sv, nv, t % 3, zcond))

print("bad", bad)
print("ok_3bp count", len(ok_3bp), "sample", ok_3bp[:5])
print("ok_n3bp count", len(ok_n3bp), "sample", ok_n3bp[:5])
print("t%3 among ok_3bp", set(x[3] for x in ok_3bp))
print("t%3 among ok_n3bp", set(x[3] for x in ok_n3bp))

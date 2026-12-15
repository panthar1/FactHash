"""Verify knife identity and full a|H4 on purported 3∥a1 Y-hits."""
import math


def vf1_of(a2, s):
    rad = (12 * a2 - 5) / (24.0 * a2)
    center = 5.0 * s / a2
    return [
        vf1
        for vf1 in range(int(math.floor(center - rad)) - 1, int(math.ceil(center + rad)) + 2)
        if abs(vf1 - center) <= rad + 1e-12
    ]


def H_poly(a1, n, s, u):
    return (
        1024 * a1**4 * n * s
        - 3584 * a1**3 * n * s
        - 512 * a1**3 * s
        + 4544 * a1**2 * n * s
        - 32 * a1**2 * n * u
        + 1824 * a1**2 * s
        - 10144 * a1 * n * s
        - 2368 * a1 * s
        + 16 * a1 * u
        + 440 * n * s
        + 5166 * s
        + u
    )


# Check m=11, s=1, n=2
a2, sv, nv = 1, 1, 2
a = 12 * a2
m = a - 1
a1 = 3 * a2
vf1v = vf1_of(a2, sv)[0]
v = -120 * sv + 2 * a * vf1v
P4 = (m - 1) * (m - 2) * (m - 3) * (m - 4)
d1 = sv * P4 + v
kappa = 2 * d1 // a
print("m,s,n", m, sv, nv)
print("vf1", vf1v, "v", v, "d1", d1, "kappa", kappa, "kappa-960s", kappa - 960 * sv)
print("a|d1", d1 % a == 0, "(kappa-960s)%a", (kappa - 960 * sv) % a)

z = (317 * sv - vf1v) // a1  # z = (317s - vf1)/a1 ? writeup: z=(317s-vf1)/a1
# writeup: z:=(317s-v_f1)/a1. And vf1 here is v_f1.
print("z", z, "z%4", z % 4)
z1 = z // 4
u = 32 * a1**2 * sv - 112 * a1 * sv + 142 * sv - z
print("u", u)
H = H_poly(a1, nv, sv, u)
B = a * nv - 3
print("H", H, "4B", 4 * B, "H%(4B)", H % (4 * B) if 4 * B else "inf")
print("H%4", H % 4, "H%8", H % 8, "4(s+z1)%8", 4 * (sv + z1) % 8)

# qB path
d_slot = 2 * (a - 2)
W0 = -m * kappa + v
qD = W0 // d_slot
qB = (qD + (B + 1) * v) // B
print("W0", W0, "qD", qD, "qB", qB, "qB+10s", qB + 10 * sv)
print("-a1*H/B", -a1 * H // B if H % B == 0 else "H not div B", "match", qB + 10 * sv == -a1 * H // B if H % B == 0 else False)

# Why status says no Y-hit: maybe need |v|<=a-5 and factoradic digits for D slot
cD = d_slot  # wait D value is the product digit slot value
# Factoradic digit for slot m-3 or whatever: D ≡ -4 (mod a) on dominant?
print("D", d_slot, "D%a", d_slot % a, "expected -4%a", (-4) % a)

# Full secondary needs X as well. Gap-4: slots Y,B,D and maybe X?
# Packaging: X Y B D | R_small

# Check digit range for n = c_B + 1? B = a n - 3, so B ≡ -3 (mod a), n = c_B+1?
# Digit c_B in 0..B_slot_index. For gap-4, B is one of middle slots.

# Print all purported hits with knife check
print("\n=== knife check all small ===")
for a2v, sv, nv in [(1, 1, 2), (1, 9, 1), (1, 5, 2), (5, 45, 1), (17, 181, 161)]:
    a = 12 * a2v
    m = a - 1
    a1 = 3 * a2v
    cands = vf1_of(a2v, sv)
    if not cands:
        print(a2v, sv, "no vf1")
        continue
    vf1v = cands[0]
    v = -120 * sv + 2 * a * vf1v
    if abs(v) > a - 5:
        print(m, sv, nv, "v out of range", v)
        continue
    P4 = (m - 1) * (m - 2) * (m - 3) * (m - 4)
    d1 = sv * P4 + v
    if d1 % a:
        print(m, sv, "a∤d1")
        continue
    kappa = 2 * d1 // a
    z = (317 * sv - vf1v) // a1
    u = 32 * a1**2 * sv - 112 * a1 * sv + 142 * sv - z
    H = H_poly(a1, nv, sv, u)
    B = a * nv - 3
    ok4 = (H % (4 * B) == 0) if B else False
    W0 = -m * kappa + v
    d_slot = 2 * (a - 2)
    print(
        "m,s,n=",
        m,
        sv,
        nv,
        "z%4",
        z % 4,
        "4B|H",
        ok4,
        "W0%d_slot",
        W0 % d_slot == 0,
        "v",
        v,
        "|v|<=a-5",
        abs(v) <= a - 5,
    )

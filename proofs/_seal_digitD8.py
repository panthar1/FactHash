"""Kill a=10 and a=30 residual hits; verify a|NH/(YBD)."""
import math

def analyze(a, s):
    m = a - 1
    v = 0
    P4 = (a - 2) * (a - 3) * (a - 4) * (a - 5)
    assert (s * P4) % a == 0
    kappa = 2 * (s * P4) // a
    W0 = -m * kappa
    D, B, Y, L = a - 4, a - 3, a - 2, a - 5
    assert W0 % D == 0
    qD = W0 // D
    assert (qD + v) % B == 0
    qB = (qD + v) // B
    assert qB % Y == 0
    r = qB // Y
    NH_over_YBD = r + s * L
    print(f"a={a} s={s}: r={r}, r+sL={NH_over_YBD}, a|that? {NH_over_YBD % a == 0}")
    print(f"  kappa≡960s mod a? {(kappa - 960*s) % a == 0}")
    print(f"  formula -s(a-5)(a-2)/a = {-s*(a-5)*(a-2)//a}")
    # Full H4 needs also A in s_D - for secondary identity
    # N_H = W0 + s*L*Y*B*D (v=0)
    NH = W0 + s * L * Y * B * D
    assert NH // (Y * B * D) == NH_over_YBD
    # For a|H4 with H4 = NH / (c_star YBD), need structure of c_star
    # From (x.a): often c_star related to gcd or A-product. 
    # On κ≡960s and a| (r-5s), the knife says a|H4 for prime; for composite check r≡5s mod a.
    print(f"  r≡5s mod a? {(r - 5*s) % a == 0}")
    # Check 24(r-5s)/a = theta integer and further packaging
    if (24 * (r - 5 * s)) % a == 0:
        theta = 24 * (r - 5 * s) // a
        print(f"  theta={theta}, 24|theta? {theta % 24 == 0}")
    # Digit bounds OK (all max)
    # Remaining: X = U_m? Gap-4 doesn't include X in middle. Top A differs.
    # Collision still needs the two factoradics to produce same C8 — secondary is necessary.
    # If a|H4, secondary packaging admits the offset.
    # Compute H4_poly style
    return NH_over_YBD


for a, ss in [(5, [1, 2, 3]), (10, [5]), (30, [9, 18, 27])]:
    print("====")
    for s in ss:
        if s < a - 1:
            analyze(a, s)

# For a=30, NH/YBD = -s(a-5)(a-2)/a divisible by a?
print("\n=== a^2 | s(a-5)(a-2) check ===")
for a, s in [(30, 9), (30, 18), (30, 27), (10, 5)]:
    val = s * (a - 5) * (a - 2)
    print(a, s, val, val % (a * a) == 0, "NH/YBD", -val // a, "div by a", (-val // a) % a == 0)

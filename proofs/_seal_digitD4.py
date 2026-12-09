"""v=0 residual with D=B=Y max digits: kill a|H4 / secondary."""
import sympy as sp

a1, s = sp.symbols("a1 s", integer=True, positive=True)
a = 4 * a1
# From D4 cascade with v=0, vf=30s/a1, a1|30s:
qB = -s * (2 * a1 - 1) * (4 * a1 - 5) * (4 * a1 - 1) / a1
Y = a - 2  # = 4a1-2 = 2(2a1-1)
r = sp.simplify(qB / Y)
print("r=", sp.factor(r))
# r = -s(4a1-5)(4a1-1)/(2 a1)

# Condition Y|qB already: 2 a1 | s(4a1-5)(4a1-1)
# For a|H4 via knife / r-5s:
# Need a|(r-5s) or 24|theta etc.
diff = sp.together(r - 5 * s)
print("r-5s=", sp.factor(diff))
# r-5s = -s(4a1-5)(4a1-1)/(2a1) - 5s = -s[ (4a1-5)(4a1-1) + 10 a1 ] / (2a1)
# = -s[ 16 a1^2 - 24 a1 + 5 + 10 a1 ] / (2a1) = -s(16 a1^2 - 14 a1 + 5)/(2a1)

# a=4a1 divides r-5s?
# (r-5s)/a = -s(16 a1^2 - 14 a1 + 5)/(2a1 * 4 a1) = -s(16 a1^2 - 14 a1 + 5)/(8 a1^2)
# For this to be integer: 8 a1^2 | s(16 a1^2 - 14 a1 + 5)
# Note gcd(a1, 16a1^2-14a1+5)=gcd(a1,5), gcd(a1,16a1^2-14a1+5)=gcd(a1,5)

poly = 16 * a1**2 - 14 * a1 + 5
print("poly=", poly)
print("poly mod a1=", sp.expand(poly.subs(a1, 0)))  # =5

# So need 8 a1^2 | s * poly. With a1|30s, let s = a1 t / g where g=gcd(a1,30)? 
# Write 30 s = a1 vf with vf integer. Since vf=30s/a1, s/a1 = vf/30, so 30|vf? Not necessarily if a1 shares factors with 30.

# (r-5s)/a = -s poly / (8 a1^2)
# = - (s/a1) poly / (8 a1) = - vf/30 * poly / (8 a1) = -vf poly / (240 a1)

# For a|(r-5s): vf poly / (240 a1) ∈ Z
# i.e. 240 a1 | vf poly

# Also from knife: qB + 10 s = -a1 H / B, etc.

# Size: |r| = |s|(4a1-5)(4a1-1)/(2a1) ≈ |s|*16 a1^2 /(2a1) = 8 |s| a1
# |5s| much smaller. |r-5s|≈8|s|a1. Divided by a=4a1 gives ~2|s|. Possible.

# Use 24|theta obstruction for even a:
# From (x.f): 24(r-5s)=a theta, theta=6(r-5s)/a1
theta = sp.simplify(6 * diff / a1)
print("theta=", sp.factor(theta))
# theta = 6*(r-5s)/a1 = 6*(-s poly/(2a1))/a1 = -3 s poly / a1^2
# = -3 s (16 a1^2 - 14 a1 + 5) / a1^2 = -3s(16 - 14/a1 + 5/a1^2)
# For theta in Z: a1^2 | 3 s (16 a1^2 - 14 a1 + 5) wait already /a1^2:
theta2 = -3 * s * poly / a1**2
print("theta2=", sp.factor(sp.together(theta2)))
# a1^2 | 3 s poly. gcd(a1,poly)|5. So a1/gcd(a1,5) must divide 3s (roughly).

# For 24|theta: if theta = -3s poly/a1^2, need 24|theta.
# v2(theta) >= 3 and ... 

# When v=0: check the both-odd / parity kills from (x.f)
# v=0 is even. s can be anything.
# r = -s(4a1-5)(4a1-1)/(2a1)
# (4a1-5) odd, (4a1-1) odd, so (4a1-5)(4a1-1) odd.
# r = -s * odd / (2a1). For r to be integer, 2a1|s*odd.
# v2(r) = v2(s) + v2(odd) - v2(2a1) = v2(s) - 1 - v2(a1)

# From earlier bullets on r-5s:
# For a≡0 mod 4, need 24|theta for a|(r-5s) with the 24 factor.

# Concrete: require both Y|qB and a|(r-5s) and scan small a1|30s

print("\n=== numeric survivors ===")
import math

def check(a1v, sv):
    if (30 * sv) % a1v:
        return None
    vf = 30 * sv // a1v
    a = 4 * a1v
    m = a - 1
    if m < 5:
        return None
    # Y|qB: 2 a1 | s(4a1-5)(4a1-1)
    oddp = (4 * a1v - 5) * (4 * a1v - 1)
    if (sv * oddp) % (2 * a1v):
        return "Y not div"
    r = -sv * oddp // (2 * a1v)
    # a|(r-5s)?
    if (r - 5 * sv) % a:
        return "a not div r-5s", r, r - 5 * sv
    theta = 6 * (r - 5 * sv) // a1v  # from 24(r-5s)=a theta => theta=6(r-5s)/a1
    if theta != 6 * (r - 5 * sv) // a1v:
        pass
    if (r - 5 * sv) * 24 != a * theta:
        # recompute theta from 24(r-5s)=a theta
        if (24 * (r - 5 * sv)) % a:
            return "24(r-5s) not div a"
        theta = 24 * (r - 5 * sv) // a
    return "HIT", r, theta, vf, (r - 5 * sv) % a

hits = []
for a1v in range(1, 200):
    for sv in range(1, 4 * a1v):  # s < m = 4a1-1
        if (30 * sv) % a1v == 0:
            res = check(a1v, sv)
            if isinstance(res, tuple) and res[0] == "HIT":
                hits.append((4 * a1v - 1, a1v, sv, res))
            elif isinstance(res, tuple) and res[0] == "a not div r-5s":
                pass  # common
print("HIT count", len(hits))
for h in hits[:20]:
    print(h)

# Also check: is a1|30s and Y|qB enough with a|(r-5s) rare?
print("\ncount a1|30s with Y|qB:")
cnt = 0
cnt_a = 0
for a1v in range(2, 100):
    for sv in range(1, 4 * a1v):
        if (30 * sv) % a1v:
            continue
        oddp = (4 * a1v - 5) * (4 * a1v - 1)
        if (sv * oddp) % (2 * a1v) == 0:
            cnt += 1
            r = -sv * oddp // (2 * a1v)
            if (r - 5 * sv) % (4 * a1v) == 0:
                cnt_a += 1
print("Y|qB", cnt, "and a|r-5s", cnt_a)

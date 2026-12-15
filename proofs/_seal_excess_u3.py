"""Find (239,107) structure; prove theta odd on excess a≡0 mod 4."""
import math


def v2(x):
    x = abs(int(x))
    if x == 0:
        return 999
    v = 0
    while x % 2 == 0:
        x //= 2
        v += 1
    return v


# Gap-3: v ≡ 24s (mod a), |v|<=a-4
# kappa = 2*(s*(m-1)*(m-2)*(m-3)+v)/a must be integer and kappa ≡ 72s (mod a)


def scan_a240():
    a, m, s = 240, 239, 107
    hits = []
    for vf in range(-a, a + 1):
        v = 24 * s + a * vf
        if abs(v) > a - 4 or v == 0:
            continue
        d1 = s * (m - 1) * (m - 2) * (m - 3) + v
        if d1 % a:
            continue
        kappa = 2 * d1 // a
        if (kappa - 72 * s) % a:
            continue
        # W0 = -m kappa + v
        W0 = -m * kappa + v
        # B = a*10 - 3 = 2397
        n, j = 10, 1
        B = a * n - 3
        Y = a * j - 2
        if W0 % B:
            # try if B divides W = -m kappa + (B+1)v
            W = -m * kappa + (B + 1) * v
            if W % B:
                continue
        else:
            W = -m * kappa + (B + 1) * v
        if W % B:
            continue
        qv = W // B
        if Y == 0 or qv % Y:
            continue
        r = W // (B * Y)
        theta_num = W - 4 * s * B * Y
        if theta_num % a:
            print("theta not div", v, kappa, W, r)
            continue
        theta = theta_num // a
        hits.append((v, vf, kappa, W, r, v2(r), theta, theta % 2, v2(theta)))
    return hits


print("a240 hits", scan_a240())

# General: on a=4a1, Y=aj-2 with v2(Y)=1 so Y≡2 mod 4
# B=an-3 odd
# W ≡ 24s mod a
# r = W/(BY)
# Excess v2(r)>=2 means v2(W)-v2(Y)=v2(W)-1 >= 2 so v2(W)>=3


def prove_theta_odd_symbolic():
    import sympy as sp

    a1, s, n, j, vf, kappa1 = sp.symbols("a1 s n j vf kappa1", integer=True)
    a = 4 * a1
    m = a - 1
    v = 24 * s + a * vf
    # kappa = 72 s + a kappa1 on the locus
    kappa = 72 * s + a * kappa1
    B = a * n - 3
    Y = a * j - 2
    W = -m * kappa + (B + 1) * v
    W = sp.expand(W)
    print("W=", W)
    # theta = (W - 4 s B Y)/a
    theta = sp.together((W - 4 * s * B * Y) / a)
    print("theta=", sp.factor(sp.expand(theta)))
    # Mod 2:
    # For a=4a1, analyze parity
    th = sp.expand(W - 4 * s * B * Y)
    # th/a = theta; a even, need th even for theta integer - already on locus
    # theta odd iff th/a odd iff v2(th)=v2(a)=v2(4a1)=2+v2(a1) exactly? 
    # For theta odd: v2(theta)=0 ⇒ v2(th)=v2(a)
    print("th=", sp.expand(th))
    # Reduce mod 2 after dividing by 4? 
    # Write theta explicitly
    th_e = sp.expand(th.subs(a, 4 * a1))
    print("th(a=4a1)=", th_e)
    # Factor out 4
    print("th/4=", sp.factor(th_e / 4))
    # theta = th/a = th/(4 a1)
    # For theta odd: th/(4 a1) odd ⇒ th/4 = a1 * odd, so (th/4)/a1 odd
    t4 = sp.expand(th_e / 4)
    # Mod 2 in a1,s,n,j,vf,kappa1
    print("t4 mod 2:", sp.Poly(t4, a1, s, n, j, vf, kappa1, modulus=2).as_expr())
    # theta = t4 / a1; for this to be odd when a1 odd: t4 odd; when a1 even more conditions


prove_theta_odd_symbolic()

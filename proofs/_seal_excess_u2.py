"""Derive theta parity; prove u odd on a≡0 excess; odd-composite R form."""
import math
import sympy as sp


def v2(x):
    x = abs(int(x))
    if x == 0:
        return 999
    v = 0
    while x % 2 == 0:
        x //= 2
        v += 1
    return v


# Closed forms on kappa≡72s
def kappa72_point(a, s, k):
    m = a - 1
    v = s * (10 * a + 24) - a * a * k
    if abs(v) > a - 4 or v == 0:
        return None
    mu = s * (a - 9) - k
    bracket = 2 * s * (a * a - 8 * a + 24) - a * k
    kappa = 2 * (s * (m * (m - 1) * (m - 2)) + v) // a  # d1 = s(m-1)(m-2)(m-3)+v? gap3
    # Actually for gap-3: d1 = s(m-1)(m-2)(m-3)+v, kappa related
    # From text: kappa ≡ 72s, and v = s(10a+24)-a^2 k
    # W0 = -(a-2)*bracket
    W0 = -(a - 2) * bracket
    return dict(m=m, v=v, mu=mu, bracket=bracket, W0=W0, kappa_mod=None)


# Scan a≡0 mod 4 excess hits: v2(r)>=2 with Y|qv
def scan_excess(a_max=800):
    hits = []
    for a in range(12, a_max + 1, 4):  # a≡0 mod 4
        m = a - 1
        for s in range(1, m):
            for k in range(1, 10):
                pt = kappa72_point(a, s, k)
                if pt is None:
                    continue
                W0 = pt["W0"]
                bracket = pt["bracket"]
                v = pt["v"]
                # B-filter: B|W0 with B=an-3
                # Find n such that B=an-3 divides W0
                if W0 == 0:
                    continue
                # divisors of W0 congruent to -3 mod a
                absW = abs(W0)
                # factor limited
                divs = []
                for d in range(1, int(math.isqrt(absW)) + 1):
                    if absW % d == 0:
                        divs.append(d)
                        if d != absW // d:
                            divs.append(absW // d)
                for Bp in divs:
                    for B in (Bp, -Bp):
                        if (B + 3) % a:
                            continue
                        n = (B + 3) // a
                        if n < 1 or n > m - 2:
                            continue
                        # qv = W0/B? W = B*qv = -m kappa + (B+1)v
                        # From text W = B*qv, and qv = v - (a-2)*lambda when delta=1
                        kappa = 2 * (s * (m - 1) * (m - 2) * (m - 3) + v) // a
                        W = -m * kappa + (B + 1) * v
                        if W % B:
                            continue
                        qv = W // B
                        if qv == 0:
                            continue
                        # Y|qv, Y=aj-2
                        absq = abs(qv)
                        ydivs = []
                        for d in range(1, int(math.isqrt(absq)) + 1):
                            if absq % d == 0:
                                ydivs.append(d)
                                if d != absq // d:
                                    ydivs.append(absq // d)
                        for Yp in ydivs:
                            for Y in (Yp, -Yp):
                                if (Y + 2) % a:
                                    continue
                                j = (Y + 2) // a
                                if j < 1 or j > m - 1:
                                    continue
                                if Y == 0 or qv % Y:
                                    continue
                                r = W // (B * Y)
                                # excess: v2(r) >= 2
                                if v2(r) < 2:
                                    continue
                                # Compute theta = (W - 4s BY)/a
                                if (W - 4 * s * B * Y) % a:
                                    continue
                                theta = (W - 4 * s * B * Y) // a
                                # u from closed form u=11s-k
                                u_cf = 11 * s - k
                                hits.append(
                                    dict(
                                        m=m,
                                        s=s,
                                        k=k,
                                        n=n,
                                        j=j,
                                        v=v,
                                        r=r,
                                        v2r=v2(r),
                                        theta=theta,
                                        v2theta=v2(theta),
                                        u_cf=u_cf,
                                        W=W,
                                        B=B,
                                        Y=Y,
                                    )
                                )
    return hits


hits = scan_excess(400)
print("excess hits", len(hits))
for h in hits[:20]:
    print(
        "m,s,n,j=",
        h["m"],
        h["s"],
        h["n"],
        h["j"],
        "v2r",
        h["v2r"],
        "theta",
        h["theta"],
        "v2θ",
        h["v2theta"],
        "u=11s-k",
        h["u_cf"],
        "u%2",
        h["u_cf"] % 2,
        "θ%2",
        h["theta"] % 2,
    )

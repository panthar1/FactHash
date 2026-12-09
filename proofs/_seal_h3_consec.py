"""
H3 secondary survivors are consecutive triples (gaps 1,1).
Specialize: i, i+1, i+2 with factorial packaging; derive L and v2(C*).
"""
import math
import itertools
from collections import Counter
import sympy as sp


def U(a, c, k):
    return a * c + k + 1


def v2(n):
    if n == 0:
        return 10**9
    n = abs(int(n))
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def subfact(n):
    return sum(
        ((-1) ** k) * (math.factorial(n) // math.factorial(k)) for k in range(n + 1)
    )


def N_of(d, m):
    return sum(d[k] * math.factorial(k) for k in range(1, m + 1))


def Q_of(d, m, a):
    acc = 0
    for k in range(m, 0, -1):
        acc = acc * U(a, d[k], k) + 1
    return acc


def Pi_shared(m, a, i, j, k, cm):
    S = {i, j, k}
    P = 1
    for r in range(1, m + 1):
        if r in S:
            continue
        P *= U(a, cm, m) if r == m else (r + 1)
    return P


# 1) Confirm: no non-consecutive secondary through wider census
print("=== Non-consecutive secondary search m≤12 i≤8 cm≤2 ===")


def search(m_max=12, consec_only=None):
    hits = []
    for m in range(5, m_max + 1):
        a = m + 1
        for cm in range(0, min(m, 2) + 1):
            for i in range(1, m - 1):
                for j in range(i + 1, m):
                    for k in range(j + 1, m):
                        is_consec = j == i + 1 and k == i + 2
                        if consec_only is True and not is_consec:
                            continue
                        if consec_only is False and is_consec:
                            continue
                        # digit caps for speed on non-top
                        caps = (
                            range(i + 1),
                            range(min(j, 5) + 1),
                            range(min(k, 5) + 1),
                        )
                        Pi = Pi_shared(m, a, i, j, k, cm)
                        for ci, cip in itertools.product(caps[0], repeat=2):
                            if ci == cip:
                                continue
                            for cj, cjp in itertools.product(caps[1], repeat=2):
                                if cj == cjp:
                                    continue
                                for ck, ckp in itertools.product(caps[2], repeat=2):
                                    if ck == ckp:
                                        continue
                                    dN = (
                                        (ci - cip) * math.factorial(i)
                                        + (cj - cjp) * math.factorial(j)
                                        + (ck - ckp) * math.factorial(k)
                                    )
                                    if dN <= 0:
                                        continue
                                    V = U(a, ci, i) * U(a, cj, j) * U(a, ck, k)
                                    Vp = (
                                        U(a, cip, i)
                                        * U(a, cjp, j)
                                        * U(a, ckp, k)
                                    )
                                    if V >= Vp:
                                        continue
                                    dd = [0] * (m + 1)
                                    ddp = [0] * (m + 1)
                                    dd[m] = ddp[m] = cm
                                    dd[i], ddp[i] = ci, cip
                                    dd[j], ddp[j] = cj, cjp
                                    dd[k], ddp[k] = ck, ckp
                                    R = (Q_of(dd, m, a) - Q_of(ddp, m, a)) - 2 * m * dN
                                    if R % Pi != 0:
                                        continue
                                    L = R // Pi
                                    if (dN * Vp + L) % (V - Vp) != 0:
                                        continue
                                    N, Np = N_of(dd, m), N_of(ddp, m)
                                    Cs = (N * V - Np * Vp + L) // (V - Vp)
                                    hits.append(
                                        (
                                            m,
                                            cm,
                                            i,
                                            j,
                                            k,
                                            is_consec,
                                            (ci, cj, ck),
                                            (cip, cjp, ckp),
                                            Cs,
                                            v2(Cs),
                                            L,
                                        )
                                    )
    return hits


non = search(11, consec_only=False)
con = search(11, consec_only=True)
print(f"non-consec hits: {len(non)}")
print(f"consec hits: {len(con)}")
for h in con:
    print(h)

# 2) Top consecutive closed form: (i,j,k)=(m-3,m-2,m-1)
print("\n=== Top consecutive: Π=(m-3)! * U_m ===")
for m in range(5, 16):
    for cm in [0, 1, 2]:
        if cm > m:
            continue
        a = m + 1
        i, j, k = m - 3, m - 2, m - 1
        Pi = Pi_shared(m, a, i, j, k, cm)
        expect = math.factorial(m - 3) * U(a, cm, m)
        assert Pi == expect, (Pi, expect)
print("Π = (m-3)! U_m confirmed")

# 3) Sympy: expand Q-Q' for top consecutive digit changes
print("\n=== Sympy L for top consecutive ===")
# Zero deep below i; shared cm.
# Horner Q depends on all U_1..U_m.
# For r not in {i,j,k,m}: U_r = r+1 fixed.
# U_m = a*cm + m+1 fixed.
# U_i, U_j, U_k vary.

# Concrete symbolic for general m is hard with variable length Horner.
# Instead: fit L against Δ's and factorials for many digit pairs.


def top_hits(m_max=14, cm_cap=3):
    hits = []
    for m in range(5, m_max + 1):
        a = m + 1
        i, j, k = m - 3, m - 2, m - 1
        for cm in range(0, min(m, cm_cap) + 1):
            Pi = math.factorial(m - 3) * U(a, cm, m)
            for ci, cip in itertools.product(range(i + 1), repeat=2):
                if ci == cip:
                    continue
                for cj, cjp in itertools.product(range(j + 1), repeat=2):
                    if cj == cjp:
                        continue
                    for ck, ckp in itertools.product(range(k + 1), repeat=2):
                        if ck == ckp:
                            continue
                        dN = (
                            (ci - cip) * math.factorial(i)
                            + (cj - cjp) * math.factorial(j)
                            + (ck - ckp) * math.factorial(k)
                        )
                        if dN <= 0:
                            continue
                        V = U(a, ci, i) * U(a, cj, j) * U(a, ck, k)
                        Vp = U(a, cip, i) * U(a, cjp, j) * U(a, ckp, k)
                        if V >= Vp:
                            continue
                        dd = [0] * (m + 1)
                        ddp = [0] * (m + 1)
                        dd[m] = ddp[m] = cm
                        dd[i], ddp[i] = ci, cip
                        dd[j], ddp[j] = cj, cjp
                        dd[k], ddp[k] = ck, ckp
                        R = (Q_of(dd, m, a) - Q_of(ddp, m, a)) - 2 * m * dN
                        if R % Pi != 0:
                            continue
                        L = R // Pi
                        if (dN * Vp + L) % (V - Vp) != 0:
                            continue
                        N, Np = N_of(dd, m), N_of(ddp, m)
                        sig = N * V - Np * Vp + L
                        Cs = sig // (V - Vp)
                        hits.append(
                            dict(
                                m=m,
                                cm=cm,
                                dig=(ci, cj, ck),
                                digp=(cip, cjp, ckp),
                                dN=dN,
                                L=L,
                                Cs=Cs,
                                vCs=v2(Cs),
                                V=V,
                                Vp=Vp,
                                N=N,
                                Np=Np,
                                Di=ci - cip,
                                Dj=cj - cjp,
                                Dk=ck - ckp,
                                Pi=Pi,
                            )
                        )
    return hits


th = top_hits(12)
print(f"top-consec secondary hits m≤12: {len(th)}")
print("vCs:", Counter(h["vCs"] for h in th))
print("signs:", Counter("+" if h["Cs"] > 0 else "-" for h in th))
for h in th:
    print(
        f"m={h['m']} cm={h['cm']} Δ={h['Di'],h['Dj'],h['Dk']} "
        f"dig={h['dig']}→{h['digp']} L={h['L']} Cs={h['Cs']} vCs={h['vCs']}"
    )

# 4) Guess L formula
# ΔN = Di*(m-3)! + Dj*(m-2)! + Dk*(m-1)!
#     = (m-3)! * (Di + Dj*(m-2) + Dk*(m-2)*(m-1))
print("\n=== Guess L in terms of Δ and (m-3)! ===")
for h in th:
    m = h["m"]
    fac = math.factorial(m - 3)
    # Try L = α * something
    # Known: L=-112 for m=6 cm=0 both hits; fac=6
    # L=-64 m=7; fac=24
    # L=-320 m=9; fac=720
    print(
        f"m={h['m']} L={h['L']} L/fac={h['L']/fac} "
        f"dN/fac={h['dN']/fac} "
        f"2m={2*h['m']} "
        f"pack={h['Di'] + h['Dj']*(h['m']-2) + h['Dk']*(h['m']-2)*(h['m']-1)}"
    )

# Symbolic fit: assume L = A*Di + B*Dj + C*Dk with A,B,C in terms of m,cm,a
print("\n=== Linear fit L = A Di + B Dj + C Dk per (m,cm) ===")
by = {}
for h in th:
    by.setdefault((h["m"], h["cm"]), []).append(h)
for key, group in sorted(by.items()):
    # Solve least squares / exact if ≥3
    Mrows = []
    rhs = []
    for h in group:
        Mrows.append([h["Di"], h["Dj"], h["Dk"]])
        rhs.append(h["L"])
    try:
        M = sp.Matrix(Mrows)
        b = sp.Matrix(rhs)
        # Use first 3 independent
        sol = M.solve_least_squares(b)
        print(f"{key}: A,B,C = {sol.T} ; check residuals:")
        for h in group:
            pred = sol[0] * h["Di"] + sol[1] * h["Dj"] + sol[2] * h["Dk"]
            print(f"  Δ={h['Di'],h['Dj'],h['Dk']} L={h['L']} pred={pred}")
    except Exception as e:
        print(f"{key}: fail {e} n={len(group)}")

# 5) Direct sympy Horner for small fixed m to see pattern, then generalize
print("\n=== Expand R = Q-Q'-2m dN for top consec, factor (m-3)! ===")


def symbolic_R_ratio(m, cm=0):
    """Build symbolic Q difference / (m-3)!."""
    a = m + 1
    i, j, k = m - 3, m - 2, m - 1
    Di, Dj, Dk = sp.symbols("Di Dj Dk", integer=True)
    ci, cj, ck = sp.symbols("ci cj ck", integer=True)
    cip, cjp, ckp = ci - Di, cj - Dj, ck - Dk
    # Build U list
    def Ul(c, t):
        return a * c + t + 1

    # Horner with symbols
    def Qsym(c_i, c_j, c_k):
        acc = 0
        for t in range(m, 0, -1):
            if t == i:
                u = Ul(c_i, t)
            elif t == j:
                u = Ul(c_j, t)
            elif t == k:
                u = Ul(c_k, t)
            elif t == m:
                u = Ul(cm, t)
            else:
                u = t + 1
            acc = acc * u + 1
        return acc

    Q = Qsym(ci, cj, ck)
    Qp = Qsym(cip, cjp, ckp)
    dN = (
        Di * math.factorial(i)
        + Dj * math.factorial(j)
        + Dk * math.factorial(k)
    )
    R = sp.expand(Q - Qp - 2 * m * dN)
    Pi = math.factorial(m - 3) * Ul(cm, m)
    # R should be polynomial in Di,Dj,Dk,ci,cj,ck
    # Check divisibility by Pi numerically is separate; algebraically divide
    return R, Pi, dN


for m in [5, 6, 7, 8, 9]:
    R, Pi, dN = symbolic_R_ratio(m, 0)
    # Treat as poly in Di,Dj,Dk
    Di, Dj, Dk = sp.symbols("Di Dj Dk")
    ci, cj, ck = sp.symbols("ci cj ck")
    # Factor out factorials
    print(f"\nm={m}, Pi={Pi}")
    # Show R / gcd-content
    # Substitute specific and also keep symbolic
    Rs = sp.simplify(R)
    # Collect terms
    print("R degree in D:", sp.total_degree(Rs, Di, Dj, Dk))
    # Try R / (m-3)!
    fac = math.factorial(m - 3)
    quo = sp.simplify(Rs / fac)
    print("R/(m-3)! =", quo)
    # For secondary need R/Pi = R/((m-3)! Um) integer
    Um = m + 1  # cm=0
    Lexpr = sp.simplify(Rs / (fac * Um))
    print("Lexpr aspirational R/Π =", Lexpr)

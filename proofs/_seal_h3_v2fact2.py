"""
Full secondary census + closed-form attack on L / σ via factorials.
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


def full_census(m_max=11, i_cap=4, cm_cap=5):
    hits = []
    for m in range(5, m_max + 1):
        a = m + 1
        for cm in range(0, min(m, cm_cap) + 1):
            for i in range(1, min(i_cap, m - 2) + 1):
                for j in range(i + 1, m):
                    for k in range(j + 1, m):
                        Pi = Pi_shared(m, a, i, j, k, cm)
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
                                    Q, Qp = Q_of(dd, m, a), Q_of(ddp, m, a)
                                    R = (Q - Qp) - 2 * m * dN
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
                                            i=i,
                                            j=j,
                                            k=k,
                                            dig=(ci, cj, ck),
                                            digp=(cip, cjp, ckp),
                                            N=N,
                                            Np=Np,
                                            V=V,
                                            Vp=Vp,
                                            L=L,
                                            Pi=Pi,
                                            R=R,
                                            sig=sig,
                                            Cs=Cs,
                                            vCs=v2(Cs),
                                            vSig=v2(sig),
                                            vD=v2(Vp - V),
                                            va=v2(a),
                                            vPi=v2(Pi),
                                            vR=v2(R),
                                            dN=dN,
                                        )
                                    )
    return hits


hits = full_census(11)
print(f"full i≤4 hits m≤11: {len(hits)}")
print("vCs:", Counter(h["vCs"] for h in hits))
print("signs:", Counter("+" if h["Cs"] > 0 else "-" for h in hits))
for h in hits:
    print(
        f"m={h['m']} cm={h['cm']} ijk={h['i'],h['j'],h['k']} "
        f"dig={h['dig']}→{h['digp']} Cs={h['Cs']} vCs={h['vCs']} "
        f"vSig={h['vSig']} vD={h['vD']} va={h['va']} L={h['L']} "
        f"dN={h['dN']} V={h['V']} Vp={h['Vp']}"
    )

# Include i≥5 for comparison (should be covered by odd-part, but check secondary)
print("\n=== also i unrestricted m≤9 (sanity) ===")
hits_all = full_census(9, i_cap=20, cm_cap=3)
print(f"all-i hits m≤9: {len(hits_all)}")
print("vCs:", Counter(h["vCs"] for h in hits_all))
pos = [h for h in hits_all if h["Cs"] > 0]
print("pos:", [(h["m"], h["i"], h["j"], h["k"], h["Cs"], h["vCs"]) for h in pos])

# Closed form for L: use sympy Horner difference / Π
print("\n=== Sympy L for fixed triple pattern (top of m) ===")
# Specialize: slots (m-3,m-2,m-1), cm=0, zero deep
# Π = (m+1)! / ((m-2)(m-1)m) when cm=0? i=m-3,j=m-2,k=m-1
# (i+1)(j+1)(k+1)=(m-2)(m-1)m
# Π=(m+1)!/((m-2)(m-1)m)=(m+1)m! / (m(m-1)(m-2)) = (m+1)(m-3)!

m_sym = sp.symbols("m", integer=True, positive=True)
a_sym = m_sym + 1
# For small concrete m, fit L against factorial basis


def fit_L_forms(hits):
    """Try L / factorials relations."""
    for h in hits:
        m, i, j, k = h["m"], h["i"], h["j"], h["k"]
        L = h["L"]
        # candidates
        cands = {
            "i!": math.factorial(i),
            "j!": math.factorial(j),
            "k!": math.factorial(k),
            "(i+1)!": math.factorial(i + 1),
            "(j+1)!": math.factorial(j + 1),
            "(k+1)!": math.factorial(k + 1),
            "m!": math.factorial(m),
            "(m-1)!": math.factorial(m - 1),
            "(m-3)!": math.factorial(m - 3) if m >= 3 else 0,
            "Pi": h["Pi"],
            "dN": h["dN"],
            "2m": 2 * m,
        }
        divs = [name for name, val in cands.items() if val and L % val == 0]
        print(
            f"m={m} ijk={({i},{j},{k})} L={L} divisible by {divs}; "
            f"L/dN={L / h['dN'] if h['dN'] else 'NA'}; "
            f"sig={h['sig']}; Cs={h['Cs']}"
        )


print("\n=== L divisibility by factorials ===")
fit_L_forms(hits_all)

# Subfactorial probe: !n
def subfact(n):
    return sum((-1) ** k * math.factorial(n) // math.factorial(k) for k in range(n + 1))


print("\nsubfactorials:", [(n, subfact(n)) for n in range(0, 10)])

# For each hit, does L involve !g for gap g?
for h in hits_all:
    m, i, j, k = h["m"], h["i"], h["j"], h["k"]
    gaps = (j - i, k - j, k - i)
    sf = [subfact(g) for g in gaps]
    cg = [g * subfact(g - 1) * math.factorial(g + 1) if g >= 1 else 0 for g in gaps]
    print(
        f"m={m} gaps={gaps} !gaps={sf} c_g={cg} L={h['L']} "
        f"L%cg={[h['L'] % c if c else None for c in cg]}"
    )

# KEY analytic target: bound v2(σ)-v2(δ)
# σ = N V - N' V' + L
# Note C* = σ/(V-V') and V-V' = -δ
# Write N = N0 + c_i i! + c_j j! + c_k k!  (N0 = cm m!)
# V = U_i U_j U_k
# Maybe σ ≡ something mod high power of 2.

print("\n=== 2-adic: σ / gcd(σ,δ) pattern ===")
for h in hits_all:
    g = math.gcd(abs(h["sig"]), abs(h["Vp"] - h["V"]))
    print(
        f"m={h['m']} Cs={h['Cs']} vCs={h['vCs']} "
        f"gcd(sig,δ)={g} v2(gcd)={v2(g)} "
        f"sig/g={h['sig']//g} δ/g={(h['Vp']-h['V'])//g}"
    )

# Prove for m even (a odd): look at parity of σ and δ
print("\n=== Parity when a odd (m even) ===")
for h in hits_all:
    if h["va"] != 0:
        continue
    print(
        f"m={h['m']} dig={h['dig']}→{h['digp']} "
        f"V={h['V']} Vp={h['Vp']} δ={h['Vp']-h['V']} "
        f"sig={h['sig']} Cs={h['Cs']} "
        f"N={h['N']} Np={h['Np']} L={h['L']}"
    )

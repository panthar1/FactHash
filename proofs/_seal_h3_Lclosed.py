"""
Top-consecutive H3 closed form via F=(m-3)!.

Q - Q' = F * [ΔU_i + (U_i U_j - U_i' U_j') + (V - V')]
ΔN = F * pack, pack = Di + Dj*(m-2) + Dk*(m-2)*(m-1)
Π = F * U_m
L = R/Π = (1/U_m) * [ΔU_i + (U_i U_j - U_i' U_j') + (V-V') - 2m pack]

With ΔU = a D:
bracket = a Di + a Dj U_i + a Di U_j' + (V-V') - 2m pack
         = a (Di + Dj U_i + Di U_j') + a δ1_opp - 2m pack
where V-V' = a * ((V-V')/a).

L = [a (Di(1+U_j') + Dj U_i) + (V-V') - 2m pack] / U_m
"""
import math
import itertools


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


def L_closed(m, cm, ci, cj, ck, cip, cjp, ckp):
    a = m + 1
    i, j, k = m - 3, m - 2, m - 1
    Di, Dj, Dk = ci - cip, cj - cjp, ck - ckp
    Ui, Uj, Uk = U(a, ci, i), U(a, cj, j), U(a, ck, k)
    Uip, Ujp, Ukp = U(a, cip, i), U(a, cjp, j), U(a, ckp, k)
    V, Vp = Ui * Uj * Uk, Uip * Ujp * Ukp
    pack = Di + Dj * (m - 2) + Dk * (m - 2) * (m - 1)
    Um = U(a, cm, m)
    bracket = (
        (Ui - Uip)
        + (Ui * Uj - Uip * Ujp)
        + (V - Vp)
        - 2 * m * pack
    )
    if bracket % Um != 0:
        return None, bracket, Um, pack, V, Vp
    return bracket // Um, bracket, Um, pack, V, Vp


# Verify against Horner
print("=== Verify L_closed vs Horner ===")
mism = 0
checked = 0
for m in range(5, 12):
    a = m + 1
    i, j, k = m - 3, m - 2, m - 1
    F = math.factorial(m - 3)
    for cm in range(0, min(3, m) + 1):
        for ci, cip in itertools.product(range(i + 1), repeat=2):
            if ci == cip:
                continue
            for cj, cjp in itertools.product(range(min(j, 4) + 1), repeat=2):
                if cj == cjp:
                    continue
                for ck, ckp in itertools.product(range(min(k, 4) + 1), repeat=2):
                    if ck == ckp:
                        continue
                    Lc, br, Um, pack, V, Vp = L_closed(
                        m, cm, ci, cj, ck, cip, cjp, ckp
                    )
                    dd = [0] * (m + 1)
                    ddp = [0] * (m + 1)
                    dd[m] = ddp[m] = cm
                    dd[i], ddp[i] = ci, cip
                    dd[j], ddp[j] = cj, cjp
                    dd[k], ddp[k] = ck, ckp
                    dN = (
                        (ci - cip) * math.factorial(i)
                        + (cj - cjp) * math.factorial(j)
                        + (ck - ckp) * math.factorial(k)
                    )
                    R = (Q_of(dd, m, a) - Q_of(ddp, m, a)) - 2 * m * dN
                    Pi = F * Um
                    checked += 1
                    if R % Pi == 0:
                        Lh = R // Pi
                        if Lc != Lh:
                            mism += 1
                            if mism <= 5:
                                print("MISMATCH", m, cm, (ci, cj, ck), (cip, cjp, ckp), Lc, Lh)
                    else:
                        if Lc is not None:
                            mism += 1
                            if mism <= 5:
                                print(
                                    "FALSE L",
                                    m,
                                    cm,
                                    (ci, cj, ck),
                                    Lc,
                                    "R%Pi",
                                    R % Pi,
                                )
print(f"checked {checked}, mismatches {mism}")

# C* closed form on top consecutive when secondary holds
print("\n=== C* from closed L ===")
# σ = N V - N' V' + L
# N = cm*m! + ci*i! + cj*j! + ck*k! = cm*m! + F*(ci + cj*(m-2) + ck*(m-2)*(m-1))
# Let pack_c = ci + cj*(m-2) + ck*(m-2)*(m-1)
# pack_cp similar
# N = cm*m! + F*pack_c, N' = cm*m! + F*pack_cp
# dN = F*(pack_c - pack_cp) = F*pack with pack = Di+...


def Cstar_top(m, cm, dig, digp):
    a = m + 1
    i, j, k = m - 3, m - 2, m - 1
    F = math.factorial(m - 3)
    ci, cj, ck = dig
    cip, cjp, ckp = digp
    Lc, br, Um, pack, V, Vp = L_closed(m, cm, ci, cj, ck, cip, cjp, ckp)
    if Lc is None:
        return None
    pack_c = ci + cj * (m - 2) + ck * (m - 2) * (m - 1)
    pack_cp = cip + cjp * (m - 2) + ckp * (m - 2) * (m - 1)
    N = cm * math.factorial(m) + F * pack_c
    Np = cm * math.factorial(m) + F * pack_cp
    # secondary also needs (V-Vp) | (dN Vp + L)
    dN = F * pack
    if (dN * Vp + Lc) % (V - Vp) != 0:
        return "no-sec"
    Cs = (N * V - Np * Vp + Lc) // (V - Vp)
    return dict(
        Cs=Cs,
        vCs=v2(Cs),
        L=Lc,
        N=N,
        Np=Np,
        V=V,
        Vp=Vp,
        pack=pack,
        F=F,
        Um=Um,
        sig=N * V - Np * Vp + Lc,
    )


# Scan all top secondary and analyze sign via formula
print("=== Sign analysis: σ = NV-N'V'+L ===")
pos = []
neg = []
for m in range(5, 18):
    a = m + 1
    i, j, k = m - 3, m - 2, m - 1
    F = math.factorial(m - 3)
    for cm in range(0, min(m, 4) + 1):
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
                    r = Cstar_top(m, cm, (ci, cj, ck), (cip, cjp, ckp))
                    if not isinstance(r, dict):
                        continue
                    if r["Cs"] > 0:
                        pos.append((m, cm, (ci, cj, ck), (cip, cjp, ckp), r))
                    else:
                        neg.append((m, cm, r["Cs"], r["vCs"]))

from collections import Counter

print(f"neg {len(neg)}, pos {len(pos)}")
print("neg v2:", Counter(v for *_, v in neg))
print("pos:")
for m, cm, dig, digp, r in pos:
    print(
        f"  m={m} cm={cm} {dig}→{digp} Cs={r['Cs']} vCs={r['vCs']} "
        f"L={r['L']} |V-V'|={r['Vp']-r['V']}"
    )
    # odd-part kill eligible?
    T = math.factorial(m - 3)
    print(
        f"    T=i!={T}, T|Cs? {r['Cs'] % T == 0}, "
        f"odd(T)={T // 2**v2(T)}, v2(Cs)={r['vCs']}"
    )

# General consecutive (not just top): F_low = i!, gaps of 1
print("\n=== General consecutive (i,i+1,i+2): Q-diff factor i! ===")


def L_closed_consec(m, cm, i, ci, cj, ck, cip, cjp, ckp):
    """j=i+1, k=i+2. F = prod_{s=1}^{i-1} U_s = i! on zero-deep."""
    a = m + 1
    j, k = i + 1, i + 2
    Di, Dj, Dk = ci - cip, cj - cjp, ck - ckp
    Ui, Uj, Uk = U(a, ci, i), U(a, cj, j), U(a, ck, k)
    Uip, Ujp, Ukp = U(a, cip, i), U(a, cjp, j), U(a, ckp, k)
    V, Vp = Ui * Uj * Uk, Uip * Ujp * Ukp
    F = math.factorial(i)  # zero-deep below i
    # Q-Q' = F*[ΔUi + (Ui Uj - ...) + (V-V')]
    # BUT only if there are no slots between 1..i-1 that... wait
    # Also slots ABOVE k and BETWEEN? For non-top, there are slots i+3..m-1 fixed nonzero U=r+1,
    # and they MULTIPLY into higher Horner terms!
    # So the simple formula ONLY works for top consecutive (k=m-1).
    # For non-top, higher products include fixed U_{k+1}...U_{m-1}.
    return "top-only"


# For non-top consecutive, write Q with tail factor
# Let Tail(t) = prod_{s=t}^{m-1} U_s for terms... actually Horner is bottom-up in index.

# Prove: non-top consecutive i≤4, m≥ i+3+1 = i+4 ≥5: use prime p with
# i+3 < p ≤ m, p doesn't divide R.
# Empirically no secondary; strengthen census to m=30 for i≤4 consec non-top.

print("\n=== Non-top consec i≤4 secondary hunt m≤24 ===")
hits = []
for m in range(5, 25):
    a = m + 1
    for cm in range(0, min(2, m) + 1):
        for i in range(1, min(4, m - 2) + 1):
            j, k = i + 1, i + 2
            if k >= m - 1:  # exclude top (k=m-1) — those are separate
                continue
            # Π = U_m * m! / ((i+1)(i+2)(i+3))
            Pi = U(a, cm, m) * math.factorial(m) // ((i + 1) * (i + 2) * (i + 3))
            Pi2 = 1
            for r in range(1, m + 1):
                if r in (i, j, k):
                    continue
                Pi2 *= U(a, cm, m) if r == m else (r + 1)
            assert Pi == Pi2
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
                        Cs = (N * V - Np * Vp + L) // (V - Vp)
                        hits.append((m, cm, i, Cs, v2(Cs)))
print(f"non-top consec i≤4 hits: {len(hits)}")
for h in hits:
    print(h)

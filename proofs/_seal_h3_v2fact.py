"""
H3 zero-deep: kill C8 via factorial 2-adics.

Two knives:
  (A) Secondary emptiness: v2(Π) > v2(Q-Q'-2m ΔN) ⇒ Π ∤ RHS ⇒ no secondary.
      Π = (m+1)! / ((i+1)(j+1)(k+1)) * (U_m/(m+1)) on zero-deep.
  (B) When secondary holds: v2(C*) = v2(σ)-v2(δ) ≤ 7 (δ=V'-V, σ=NV-N'V'+L).

C8 needs v2 ∈ {v2(B)+8B} ⊆ {8,17,...}.
"""
import math
import itertools
from collections import Counter, defaultdict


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


def v2_fact(n):
    v, p = 0, 2
    while p <= n:
        v += n // p
        p *= 2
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


def bound_v2_rhs(m, a, i, j, k, cm, dig, digp):
    """Exact v2(Q-Q'-2m ΔN) on a concrete pair."""
    d = [0] * (m + 1)
    dp = [0] * (m + 1)
    d[m] = dp[m] = cm
    (ci, cj, ck), (cip, cjp, ckp) = dig, digp
    d[i], dp[i] = ci, cip
    d[j], dp[j] = cj, cjp
    d[k], dp[k] = ck, ckp
    dQ = Q_of(d, m, a) - Q_of(dp, m, a)
    dN = N_of(d, m) - N_of(dp, m)
    return v2(dQ - 2 * m * dN), dQ - 2 * m * dN, dN


# --- (A) How large can v2(RHS) be vs v2(Π)? ---
print("=== v2(Π) vs max observed v2(RHS) on reversing H3 zero-deep ===")


def scan_v2_compare(m_max=14, i_cap=4, cm_cap=3):
    """
    For each (m,i,j,k,cm) with i≤i_cap, sample digit changes and record
    max v2(RHS) among reversing pairs, vs v2(Π).
    """
    rows = []
    for m in range(5, m_max + 1):
        a = m + 1
        for cm in range(0, min(m, cm_cap) + 1):
            for i in range(1, min(i_cap, m - 2) + 1):
                for j in range(i + 1, m):
                    for k in range(j + 1, m):
                        Pi = Pi_shared(m, a, i, j, k, cm)
                        vPi = v2(Pi)
                        max_vR = -1
                        sec_count = 0
                        checked = 0
                        # Cap digit ranges for speed at large slots
                        ri = range(i + 1)
                        rj = range(min(j, 4) + 1) if j > 4 else range(j + 1)
                        rk = range(min(k, 4) + 1) if k > 4 else range(k + 1)
                        for ci, cip in itertools.product(ri, repeat=2):
                            if ci == cip:
                                continue
                            for cj, cjp in itertools.product(rj, repeat=2):
                                if cj == cjp:
                                    continue
                                for ck, ckp in itertools.product(rk, repeat=2):
                                    if ck == ckp:
                                        continue
                                    dig = (ci, cj, ck)
                                    digp = (cip, cjp, ckp)
                                    # cheap N,V reverse filter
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
                                    checked += 1
                                    vR, R, _ = bound_v2_rhs(
                                        m, a, i, j, k, cm, dig, digp
                                    )
                                    if vR > max_vR:
                                        max_vR = vR
                                    if R % Pi == 0:
                                        # secondary candidate; check full
                                        L = R // Pi
                                        rhs = dN * Vp + L
                                        dV = V - Vp
                                        if dV != 0 and rhs % dV == 0:
                                            Cs = (N_of(
                                                {**{t: 0 for t in range(m + 1)}, m: cm, i: ci, j: cj, k: ck},
                                                m,
                                            ) if False else None)
                                            # compute properly
                                            dd = [0] * (m + 1)
                                            ddp = [0] * (m + 1)
                                            dd[m] = ddp[m] = cm
                                            dd[i], ddp[i] = ci, cip
                                            dd[j], ddp[j] = cj, cjp
                                            dd[k], ddp[k] = ck, ckp
                                            N, Np = N_of(dd, m), N_of(ddp, m)
                                            Cs = (N * V - Np * Vp + L) // (V - Vp)
                                            sec_count += 1
                                            rows.append(
                                                dict(
                                                    m=m,
                                                    cm=cm,
                                                    i=i,
                                                    j=j,
                                                    k=k,
                                                    vPi=vPi,
                                                    vR=vR,
                                                    Cs=Cs,
                                                    vCs=v2(Cs),
                                                    vD=v2(Vp - V),
                                                    va=v2(a),
                                                )
                                            )
                        # record emptiness witness
                        if checked and max_vR < vPi:
                            rows.append(
                                dict(
                                    m=m,
                                    cm=cm,
                                    i=i,
                                    j=j,
                                    k=k,
                                    vPi=vPi,
                                    max_vR=max_vR,
                                    empty=True,
                                    checked=checked,
                                )
                            )
    return rows


# Cheaper analytic bound: upper-bound v2(RHS) without full scan
print("v2((m+1)!) for m=5..30:", [(m, v2_fact(m + 1)) for m in range(5, 31)])

# On zero-deep cm=0: Π = (m+1)! / ((i+1)(j+1)(k+1))
# so v2(Π) = v2((m+1)!) - v2((i+1)(j+1)(k+1))
# For i≤4, i+1≤5, j+1≤m, k+1≤m: v2((i+1)(j+1)(k+1)) ≤ v2(5)+2*v2(m) roughly
# More tightly ≤ floor(log2(i+1))+floor(log2(j+1))+floor(log2(k+1))

print("\n=== Lower bound v2(Π) for i≤4, cm=0 ===")
for m in range(5, 25):
    vmin = 10**9
    for i in range(1, min(4, m - 2) + 1):
        for j in range(i + 1, m):
            for k in range(j + 1, m):
                vPi = v2_fact(m + 1) - v2((i + 1) * (j + 1) * (k + 1))
                if vPi < vmin:
                    vmin = vPi
    print(f"m={m}: min v2(Π) over i≤4 triples = {vmin}, v2((m+1)!)={v2_fact(m+1)}")


# Bound v2(Q-Q'-2m ΔN).
# ΔN = Δi i! + Δj j! + Δk k!, |Δ|≤ slot.
# Q Horner difference: only slots i,j,k change.
# Claim (to verify): |Q-Q'| is divisible by gcd of changed U-diffs,
# and v2(Q-Q') is controlled by the three factorials below max(i,j,k).

print("\n=== Empirical max v2(RHS) for reversing pairs, i≤4 ===")


def max_vR_by_m(m_max=16, i_cap=4):
    out = {}
    for m in range(5, m_max + 1):
        a = m + 1
        global_max = -1
        n_sec = 0
        n_pos_hi = 0
        for cm in range(0, min(2, m) + 1):
            for i in range(1, min(i_cap, m - 2) + 1):
                for j in range(i + 1, m):
                    for k in range(j + 1, m):
                        Pi = Pi_shared(m, a, i, j, k, cm)
                        vPi = v2(Pi)
                        rj = range(min(j, 3) + 1)
                        rk = range(min(k, 3) + 1)
                        for ci, cip in itertools.product(range(i + 1), repeat=2):
                            if ci == cip:
                                continue
                            for cj, cjp in itertools.product(rj, repeat=2):
                                if cj == cjp:
                                    continue
                                for ck, ckp in itertools.product(rk, repeat=2):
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
                                    vR, R, _ = bound_v2_rhs(
                                        m,
                                        a,
                                        i,
                                        j,
                                        k,
                                        cm,
                                        (ci, cj, ck),
                                        (cip, cjp, ckp),
                                    )
                                    if vR > global_max:
                                        global_max = vR
                                    if R % Pi == 0:
                                        L = R // Pi
                                        if (dN * Vp + L) % (V - Vp) == 0:
                                            n_sec += 1
                                            Cs = None
                                            dd = [0] * (m + 1)
                                            ddp = [0] * (m + 1)
                                            dd[m] = ddp[m] = cm
                                            dd[i], ddp[i] = ci, cip
                                            dd[j], ddp[j] = cj, cjp
                                            dd[k], ddp[k] = ck, ckp
                                            N, Np = N_of(dd, m), N_of(ddp, m)
                                            Cs = (N * V - Np * Vp + L) // (V - Vp)
                                            if Cs > 0 and v2(Cs) >= 8:
                                                n_pos_hi += 1
        out[m] = (global_max, v2_fact(m + 1), n_sec, n_pos_hi)
        print(
            f"m={m}: max_vR={global_max}, v2((m+1)!)={v2_fact(m+1)}, "
            f"sec_hits≈{n_sec}, C8v2_pos={n_pos_hi}"
        )
    return out


out = max_vR_by_m(14)

print("\n=== When is min v2(Π) > max possible v2(RHS)? ===")
# Analytic upper bound attempt on v2(RHS):
# |ΔN| ≤ i·i! + j·j! + k·k! ≤ 3 k·k! = 3 (k+1-1) k! < 3 (k+1)!
# Q = Horner; difference when 3 slots change.
# Crude: Q < (max U)^{m} roughly, but v2 of difference is subtler.

# Sympy expansion of Q-difference for top-ish structure
print("\n=== Structure of δ = V'-V = a·δ1 ===")
import sympy as sp

a, ci, cip, cj, cjp, ck, ckp = sp.symbols("a ci cip cj cjp ck ckp", integer=True)
si, sj, sk = sp.symbols("si sj sk", integer=True, positive=True)
Ui, Uip = a * ci + si, a * cip + si
Uj, Ujp = a * cj + sj, a * cjp + sj
Uk, Ukp = a * ck + sk, a * ckp + sk
delta = sp.expand(Uip * Ujp * Ukp - Ui * Uj * Uk)
print(sp.factor(delta))
delta1 = sp.simplify(delta / a)
print("δ1=", sp.factor(delta1))
# δ1 mod 2 when a odd: reduce a≡1
print("δ1 (a odd → a=1):", sp.factor(delta1.subs(a, 1)))
print("δ1 (a≡1 mod 2) expanded:", sp.expand(delta1.subs(a, 1)))

# For secondary survivors: print v2 breakdown
print("\n=== Secondary survivor v2 breakdown (full i≤4, m≤12) ===")


def survivor_breakdown(m_max=12):
    rows = []
    for m in range(5, m_max + 1):
        a = m + 1
        for cm in range(0, min(3, m) + 1):
            for i in range(1, min(4, m - 2) + 1):
                for j in range(i + 1, m):
                    for k in range(j + 1, m):
                        Pi = Pi_shared(m, a, i, j, k, cm)
                        rj = range(min(j, 4) + 1)
                        rk = range(min(k, 4) + 1)
                        for ci, cip in itertools.product(range(i + 1), repeat=2):
                            if ci == cip:
                                continue
                            for cj, cjp in itertools.product(rj, repeat=2):
                                if cj == cjp:
                                    continue
                                for ck, ckp in itertools.product(rk, repeat=2):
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
                                    vR, R, _ = bound_v2_rhs(
                                        m,
                                        a,
                                        i,
                                        j,
                                        k,
                                        cm,
                                        (ci, cj, ck),
                                        (cip, cjp, ckp),
                                    )
                                    if R % Pi != 0:
                                        continue
                                    L = R // Pi
                                    if (dN * Vp + L) % (V - Vp) != 0:
                                        continue
                                    dd = [0] * (m + 1)
                                    ddp = [0] * (m + 1)
                                    dd[m] = ddp[m] = cm
                                    dd[i], ddp[i] = ci, cip
                                    dd[j], ddp[j] = cj, cjp
                                    dd[k], ddp[k] = ck, ckp
                                    N, Np = N_of(dd, m), N_of(ddp, m)
                                    sig = N * V - Np * Vp + L
                                    dlt = Vp - V
                                    Cs = sig // (V - Vp)  # = -sig/dlt
                                    rows.append(
                                        dict(
                                            m=m,
                                            cm=cm,
                                            ijk=(i, j, k),
                                            Cs=Cs,
                                            vCs=v2(Cs),
                                            vSig=v2(sig),
                                            vD=v2(dlt),
                                            va=v2(a),
                                            vD1=v2(dlt) - v2(a),
                                            vPi=v2(Pi),
                                            vR=vR,
                                            sign="+" if Cs > 0 else "-",
                                        )
                                    )
    return rows


rows = survivor_breakdown(12)
print(f"survivors: {len(rows)}")
print("vCs Counter:", Counter(r["vCs"] for r in rows))
print("sign Counter:", Counter(r["sign"] for r in rows))
print("vCs-vSig+vD should be 0:", all(r["vCs"] == r["vSig"] - r["vD"] for r in rows))
pos = [r for r in rows if r["Cs"] > 0]
print("POS survivors:")
for r in pos:
    print(r)
print("max vCs overall:", max(r["vCs"] for r in rows) if rows else None)
print("any vCs>=8?", any(r["vCs"] >= 8 for r in rows))

# Key relation: v2(C*) = v2(σ) - v2(δ)
# Empirically what's max v2(σ) - v2(δ)?
print("\nmax (vSig - vD):", max(r["vSig"] - r["vD"] for r in rows) if rows else None)
print("vD vs va:", Counter((r["vD"], r["va"]) for r in rows))

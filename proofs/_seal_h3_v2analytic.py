"""
Analytic v2(C*) bound for top-consecutive H3 secondary.

C* = cm*m! + F*pack_c + (F*pack*V' + L)/(V-V')
with F=(m-3)!, a|2pack, Um=a(cm+1), L=(aS-2m pack)/Um.

Goal: v2(C*) <= 7 on the reversing secondary locus.
"""
import math
import itertools
from collections import Counter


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


def v2f(n):
    v, p = 0, 2
    while p <= n:
        v += n // p
        p *= 2
    return v


def realizations(slot_max, D):
    return [(c, c - D) for c in range(slot_max + 1) if 0 <= c - D <= slot_max]


def collect_hits(m_max=40, cm_cap=6):
    hits = []
    for m in range(5, m_max + 1):
        a = m + 1
        i, j, k = m - 3, m - 2, m - 1
        F = math.factorial(m - 3)
        for Di in range(-i, i + 1):
            if Di == 0:
                continue
            for Dj in range(-j, j + 1):
                if Dj == 0:
                    continue
                for Dk in range(-k, k + 1):
                    if Dk == 0:
                        continue
                    pack = Di + Dj * (m - 2) + Dk * (m - 2) * (m - 1)
                    if pack <= 0 or (2 * pack) % a != 0:
                        continue
                    ri = realizations(i, Di)
                    rj = realizations(j, Dj)
                    rk = realizations(k, Dk)
                    dN = F * pack
                    for cm in range(0, min(m, cm_cap) + 1):
                        Um = a * (cm + 1)
                        for (ci, cip), (cj, cjp), (ck, ckp) in itertools.product(
                            ri, rj, rk
                        ):
                            Ui, Uj, Uk = U(a, ci, i), U(a, cj, j), U(a, ck, k)
                            Uip, Ujp, Ukp = U(a, cip, i), U(a, cjp, j), U(a, ckp, k)
                            V, Vp = Ui * Uj * Uk, Uip * Ujp * Ukp
                            if V >= Vp:
                                continue
                            S = Di + Dj * Ui + Di * Ujp + (V - Vp) // a
                            bracket = a * S - 2 * m * pack
                            if bracket % Um:
                                continue
                            L = bracket // Um
                            if (dN * Vp + L) % (V - Vp):
                                continue
                            pack_c = ci + cj * (m - 2) + ck * (m - 2) * (m - 1)
                            pack_cp = cip + cjp * (m - 2) + ckp * (m - 2) * (m - 1)
                            N = cm * math.factorial(m) + F * pack_c
                            Np = cm * math.factorial(m) + F * pack_cp
                            sig = N * V - Np * Vp + L
                            dlt = Vp - V  # positive
                            Cs = sig // (V - Vp)  # = -sig/dlt
                            # quot piece:
                            quot = (dN * Vp + L) // (V - Vp)
                            hits.append(
                                dict(
                                    m=m,
                                    cm=cm,
                                    D=(Di, Dj, Dk),
                                    pack=pack,
                                    pack_c=pack_c,
                                    L=L,
                                    S=S,
                                    Cs=Cs,
                                    vCs=v2(Cs),
                                    N=N,
                                    Np=Np,
                                    V=V,
                                    Vp=Vp,
                                    dlt=dlt,
                                    sig=sig,
                                    quot=quot,
                                    F=F,
                                    a=a,
                                    Um=Um,
                                    va=v2(a),
                                    vF=v2f(m - 3),
                                    vD=v2(dlt),
                                    vSig=v2(sig),
                                    vN=v2(N),
                                    vquot=v2(quot) if quot else 10**9,
                                    mu=(2 * pack) // a,  # integer
                                )
                            )
    return hits


print("Collecting hits...", flush=True)
hits = collect_hits(45)
print(f"hits m<=45: {len(hits)}")
print("vCs:", Counter(h["vCs"] for h in hits))
print("max vCs:", max(h["vCs"] for h in hits))
print("pos:", sum(1 for h in hits if h["Cs"] > 0))
print("any>=8?", any(h["vCs"] >= 8 for h in hits))

# Anatomy: C* = N + quot, so v2(C*) = v2(N+quot)
# Cancellation when v2(N)=v2(quot) and leading bits cancel
print("\n=== v2(N) vs v2(quot) vs v2(C*) ===")
for h in hits:
    cancel = h["vN"] == h["vquot"] and h["vCs"] > min(h["vN"], h["vquot"])
    # actually cancellation DROPS valuation: vCs < min when same and cancel
    drop = h["vCs"] < min(h["vN"], h["vquot"])
    print(
        f"m={h['m']} cm={h['cm']} vCs={h['vCs']} vN={h['vN']} vquot={h['vquot']} "
        f"drop={drop} vF={h['vF']} vD={h['vD']} va={h['va']} mu={h['mu']} "
        f"sign={'+' if h['Cs']>0 else '-'}"
    )

# Key identity rewrite:
# quot = (F pack Vp + L)/(V-Vp) = (F pack Vp + L)/(-dlt)
# L = (a S - 2m pack)/Um = (a S - 2m pack)/(a(cm+1))
# mu = 2 pack / a, so pack = a mu / 2
# L = (a S - m a mu)/(a(cm+1)) = (S - m mu)/(cm+1)
print("\n=== Verify L = (S - m*mu)/(cm+1) ===")
ok = all(
    h["L"] * (h["cm"] + 1) == h["S"] - h["m"] * h["mu"] for h in hits
)
print("L identity OK?", ok)

# Then F pack Vp + L = F*(a mu/2)*Vp + (S - m mu)/(cm+1)
# dlt = Vp - V = a * delta1, delta1 = - (V-Vp)/a
# quot = -(F pack Vp + L)/dlt

# Try: express C* in terms of mu, S, cm
# C* = N + quot
# N = cm*m! + F*pack_c

# Modular approach: C* mod 16, 32, 128, 256
print("\n=== C* mod 256 distribution ===")
print(Counter(h["Cs"] % 256 for h in hits))
print("v2 from mod:", Counter(v2(h["Cs"] % 256) if h["Cs"] % 256 else h["vCs"] for h in hits))

# Prove v2<=7: equivalent to C*not≡0 mod 256 OR higher structure
# Stronger: C* mod 32 distribution
print("Cs mod 32:", Counter(h["Cs"] % 32 for h in hits))

# Algebraic: when a odd (m even), pack = a * (mu/2) with mu even
print("\n=== Case m even (a odd): mu even? ===")
for h in hits:
    if h["m"] % 2 == 0:
        print(
            f"m={h['m']} mu={h['mu']} v2(mu)={v2(h['mu'])} "
            f"pack={h['pack']} vCs={h['vCs']} vD={h['vD']}"
        )

# Closed form for delta1
# V-Vp = Ui Uj Uk - Uip Ujp Ukp
# (V-Vp)/a = Di*Uj*Uk? expansion:
# Actually (Vp-V)/a = known polynomial

print("\n=== Try bound v2(sig)-v2(dlt) via factoring F ===")
# sig = N V - Np Vp + L = cm*m!(V-Vp) + F(pack_c V - pack_cp Vp) + L
# = -cm*m! dlt + F(pack_c V - pack_cp Vp) + L
# C* = sig/(V-Vp) = -sig/dlt = cm*m! - F(pack_c V - pack_cp Vp)/dlt - L/dlt
# pack_c V - pack_cp Vp = pack_c (V-Vp) + Vp (pack_c-pack_cp) = -pack_c dlt + Vp pack
# so F(pack_c V - pack_cp Vp) = -F pack_c dlt + F pack Vp
# sig = -cm m! dlt - F pack_c dlt + F pack Vp + L
# C* = cm m! + F pack_c - (F pack Vp + L)/dlt
# Wait sign: C* = sig/(V-Vp) = sig/(-dlt) = cm m! + F pack_c - (F pack Vp + L)/dlt
# But earlier quot = (dN Vp + L)/(V-Vp) = (F pack Vp + L)/(-dlt) = -(F pack Vp + L)/dlt
# C* = N + quot = cm m! + F pack_c - (F pack Vp + L)/dlt
# YES.

# So C* = cm*m! + F*pack_c - (F*pack*Vp + L)/dlt
# For this to have high v2, both terms need high v2 or cancel.

# Write (F pack Vp + L)/dlt as integer K, C* = N - K? 
# quot = -K if K=(F pack Vp+L)/dlt, and C* = N + quot = N - K
# From hits: check C* == N - (F pack Vp + L)/dlt
print("N-K identity:", all(
    h["Cs"] == h["N"] - (h["F"] * h["pack"] * h["Vp"] + h["L"]) // h["dlt"]
    for h in hits
))

# Since dlt = a * d1 with d1 = (Vp-V)/a > 0
# K = (F pack Vp + L)/(a d1)
# pack = a mu / 2, so F pack Vp = F a mu Vp / 2
# K = (F a mu Vp / 2 + L)/(a d1) = (F mu Vp / 2)/(d1) + L/(a d1)
# Need 2|F mu Vp for first term when working over Z... 
# Actually F pack = F a mu / 2 must be integer (pack int), so if a odd mu even.

print("\n=== Parity of F, mu, Vp ===")
for h in hits:
    print(
        f"m={h['m']} vF={h['vF']} v(mu)={v2(h['mu'])} v(Vp)={v2(h['Vp'])} "
        f"v(F pack)={v2(h['F']*h['pack'])} v(L)={v2(h['L'])} v(dlt)={h['vD']} "
        f"vK={v2((h['F']*h['pack']*h['Vp']+h['L'])//h['dlt'])} vCs={h['vCs']}"
    )

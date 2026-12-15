"""
Prove C* never ≡ 0 (mod 256) on top-consec secondary — or v2<=7 —
via modular UniqueVal arithmetic + a|2pack.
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


# Observation from hits: Cs mod 32 takes few values.
# Try to prove C* odd OR v2 exactly in {0,1,2,3,4}.

# Rewrite K and N mod 16/32.
# For m>=8, F=(m-3)! is divisible by 16 (v2(5!)=3, v2(6!)=4, v2(7!)=4, v2(8!)=7).
# So for m>=10, v2(F)>=4; for m>=11 v2(F)>=7; for m>=13 v2(F)>=8.
#
# N = cm*m! + F*pack_c
# For m>=10, v2(m!)>=8, v2(F)>=4.
# If cm=0: v2(N)=v2(F)+v2(pack_c) >=4 (unless pack_c odd and vF=4 => vN=4)
# K = (F pack Vp + L)/dlt
# C* = N - K; if v2(K) != v2(N), v2(C*)=min; if equal, may cancel.

# CRITICAL for m>=13: v2(F)>=8. If cm=0 and pack_c odd and no cancel with K:
#   v2(N)>=8, and if v2(K)<8 then v2(C*)=v2(K)<8 — good for our bound!
#   if v2(K)>=8 and no exact cancel, v2(C*)>=8 — DANGER (could be C8)
#   if exact cancel, v2 can be anything.
#
# So the danger case is v2(N)=v2(K)>=8 with partial cancellation to v2>=8,
# OR both >=8 without cancellation.
# Empirically this doesn't produce v2>=8. Need to show K and N are
# congruent mod 256 but not higher? Or show they differ by odd*small power.


def analyze_NK_mod(m_max=30):
    """On hits, compare N and K mod 256."""
    rows = []
    for m in range(5, m_max + 1):
        a = m + 1
        i, j, k = m - 3, m - 2, m - 1
        F = math.factorial(m - 3)
        for Di in range(-i, i + 1):
            if not Di:
                continue
            for Dj in range(-j, j + 1):
                if not Dj:
                    continue
                for Dk in range(-k, k + 1):
                    if not Dk:
                        continue
                    pack = Di + Dj * (m - 2) + Dk * (m - 2) * (m - 1)
                    if pack <= 0 or (2 * pack) % a:
                        continue
                    mu = (2 * pack) // a
                    ri = [(c, c - Di) for c in range(i + 1) if 0 <= c - Di <= i]
                    rj = [(c, c - Dj) for c in range(j + 1) if 0 <= c - Dj <= j]
                    rk = [(c, c - Dk) for c in range(k + 1) if 0 <= c - Dk <= k]
                    for cm in range(0, min(m, 5) + 1):
                        Um = a * (cm + 1)
                        for (ci, cip), (cj, cjp), (ck, ckp) in itertools.product(
                            ri, rj, rk
                        ):
                            Ui, Uj, Uk = U(a, ci, i), U(a, cj, j), U(a, ck, k)
                            Uip, Ujp, Ukp = U(a, cip, i), U(a, cjp, j), U(a, ckp, k)
                            V, Vp = Ui * Uj * Uk, Uip * Ujp * Ukp
                            if V >= Vp:
                                continue
                            dlt = Vp - V
                            S = Di + Dj * Ui + Di * Ujp + (V - Vp) // a
                            if (S - m * mu) % (cm + 1):
                                continue
                            L = (S - m * mu) // (cm + 1)
                            dN = F * pack
                            if (dN * Vp + L) % (-dlt):  # V-Vp = -dlt
                                continue
                            # check: (dN*Vp+L) % (V-Vp) == 0
                            if (dN * Vp + L) % (V - Vp):
                                continue
                            pack_c = ci + cj * (m - 2) + ck * (m - 2) * (m - 1)
                            N = cm * math.factorial(m) + F * pack_c
                            K = (F * pack * Vp + L) // dlt
                            Cs = N - K
                            rows.append(
                                dict(
                                    m=m,
                                    cm=cm,
                                    N=N,
                                    K=K,
                                    Cs=Cs,
                                    vN=v2(N),
                                    vK=v2(K),
                                    vCs=v2(Cs),
                                    NdK=N - K,
                                    Nmod=N % 256,
                                    Kmod=K % 256,
                                    diffmod=(N - K) % 256,
                                    pack=pack,
                                    mu=mu,
                                    L=L,
                                    dlt=dlt,
                                    Vp=Vp,
                                )
                            )
    return rows


rows = analyze_NK_mod(28)
print(f"rows {len(rows)}")
print("vCs", Counter(r["vCs"] for r in rows))
print("max", max(r["vCs"] for r in rows))

print("\n=== When vN>=8 or vK>=8, what is vCs? ===")
danger = [r for r in rows if r["vN"] >= 8 or r["vK"] >= 8]
print(f"danger rows: {len(danger)}")
for r in danger:
    print(
        f"m={r['m']} cm={r['cm']} vN={r['vN']} vK={r['vK']} vCs={r['vCs']} "
        f"Nmod256={r['Nmod']} Kmod256={r['Kmod']} Csmod256={r['diffmod']}"
    )

# Hypothesis: whenever vN>=3 and vK>=3, we have N≡K (mod 8) but N≢K (mod 256)
# More: v2(N-K) = v2(N-K) computed from exact cancel amount
print("\n=== v2(N-K) vs min(vN,vK) ===")
for r in rows:
    mn = min(r["vN"], r["vK"])
    print(
        f"m={r['m']} cm={r['cm']} min={mn} vCs={r['vCs']} "
        f"extra_cancel={r['vCs']-mn if r['vN']==r['vK'] else 'n/a'}"
    )

# Can we find a formula for N-K mod 16?
# N - K = cm*m! + F*pack_c - (F*pack*Vp + L)/dlt
print("\n=== Formula for K in terms of mu ===")
# pack = a*mu/2
# K = (F*(a*mu/2)*Vp + L)/dlt = (F*mu*Vp*a/2 + L)/dlt
# dlt = a*d1 => K = (F*mu*Vp/2)/d1 + L/(a*d1)
# L = (S - m*mu)/(cm+1)
# Need unified denominator a*d1*(cm+1)

# Integer form:
# K = [F*pack*Vp + L] / dlt
# Since secondary holds this is int.

# Look at K mod F or related
print("\nK % F for small m:")
for r in rows:
    if r["m"] <= 12:
        print(
            f"m={r['m']} F={math.factorial(r['m']-3)} KmodF={r['K'] % math.factorial(r['m']-3)} "
            f"NmodF={r['N'] % math.factorial(r['m']-3)} CsmodF={r['Cs'] % math.factorial(r['m']-3)}"
        )

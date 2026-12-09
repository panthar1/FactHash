"""
Top-consecutive: prove v2(C*) ≤ 7 using F=(m-3)! and δ = V'-V = a·δ1.

C* = cm·m! + F·pack_c + (F·pack·V' + L)/(V-V')
   = N + (dN·V' + L)/(V-V')

With V-V' = -δ = -a·δ1,
quot = (F·pack·V' + L)/(-a·δ1)

L = [a·Di + (Ui Uj - Uip Ujp) + (V-Vp) - 2m pack] / Um
  = [a·Di + a·Dj·Ui + a·Di·Ujp + a·((V-Vp)/a) - 2m pack] / Um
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


def v2_fact(n):
    v, p = 0, 2
    while p <= n:
        v += n // p
        p *= 2
    return v


def L_and_C(m, cm, dig, digp):
    a = m + 1
    i, j, k = m - 3, m - 2, m - 1
    F = math.factorial(m - 3)
    ci, cj, ck = dig
    cip, cjp, ckp = digp
    Di, Dj, Dk = ci - cip, cj - cjp, ck - ckp
    Ui, Uj, Uk = U(a, ci, i), U(a, cj, j), U(a, ck, k)
    Uip, Ujp, Ukp = U(a, cip, i), U(a, cjp, j), U(a, ckp, k)
    V, Vp = Ui * Uj * Uk, Uip * Ujp * Ukp
    pack = Di + Dj * (m - 2) + Dk * (m - 2) * (m - 1)
    pack_c = ci + cj * (m - 2) + ck * (m - 2) * (m - 1)
    Um = U(a, cm, m)
    bracket = (Ui - Uip) + (Ui * Uj - Uip * Ujp) + (V - Vp) - 2 * m * pack
    if Um == 0 or bracket % Um != 0:
        return None
    L = bracket // Um
    dN = F * pack
    if V == Vp or (dN * Vp + L) % (V - Vp) != 0:
        return None
    N = cm * math.factorial(m) + F * pack_c
    Np = cm * math.factorial(m) + F * (
        cip + cjp * (m - 2) + ckp * (m - 2) * (m - 1)
    )
    # reverse filter
    if not (N > Np and V < Vp):
        return None
    Cs = (N * V - Np * Vp + L) // (V - Vp)
    delta = Vp - V
    sig = N * V - Np * Vp + L
    return dict(
        Cs=Cs,
        vCs=v2(Cs),
        L=L,
        N=N,
        F=F,
        vF=v2_fact(m - 3),
        va=v2(a),
        vUm=v2(Um),
        vD=v2(delta),
        vSig=v2(sig),
        pack=pack,
        Di=Di,
        Dj=Dj,
        Dk=Dk,
        V=V,
        Vp=Vp,
        Um=Um,
        a=a,
    )


print("v2((m-3)!) vs m:")
for m in range(5, 25):
    print(f"  m={m}: v2(F)={v2_fact(m-3)}, v2(m!)={v2_fact(m)}, v2(a)={v2(m+1)}")

# On all secondary hits, compare v2(C*) with v2(F), v2(δ)
print("\n=== v2 anatomy of all top-sec hits m≤20 cm≤3 (digit-capped for large) ===")
hits = []
for m in range(5, 21):
    i = m - 3
    j, k = m - 2, m - 1
    # full digits for m<=12; cap for larger
    cap_j = j if m <= 12 else min(j, 6)
    cap_k = k if m <= 12 else min(k, 6)
    for cm in range(0, min(m, 3) + 1):
        for ci, cip in itertools.product(range(i + 1), repeat=2):
            if ci == cip:
                continue
            for cj, cjp in itertools.product(range(cap_j + 1), repeat=2):
                if cj == cjp:
                    continue
                for ck, ckp in itertools.product(range(cap_k + 1), repeat=2):
                    if ck == ckp:
                        continue
                    r = L_and_C(m, cm, (ci, cj, ck), (cip, cjp, ckp))
                    if r is None:
                        continue
                    hits.append((m, cm, (ci, cj, ck), (cip, cjp, ckp), r))

print(f"hits: {len(hits)}")
print("vCs:", Counter(h[4]["vCs"] for h in hits))
print("signs:", Counter("+" if h[4]["Cs"] > 0 else "-" for h in hits))
print("max vCs:", max(h[4]["vCs"] for h in hits) if hits else None)

for m, cm, dig, digp, r in hits:
    print(
        f"m={m} cm={cm} {dig}→{digp} Cs={r['Cs']} vCs={r['vCs']} "
        f"vF={r['vF']} vD={r['vD']} va={r['va']} vUm={r['vUm']} "
        f"vSig={r['vSig']} pack={r['pack']}"
    )
    # Claim checks
    assert r["vCs"] == r["vSig"] - r["vD"]

# Key inequality attempts:
# v2(C*) = v2(σ) - v2(δ) ≤ ?
# δ = Vp-V divisible by a, so vD ≥ va
# Is σ's 2-adic valuation bounded by 7 + vD?

print("\n=== Try: v2(F·pack·V' + L) structure ===")
# quot_num = F*pack*V' + L; C* = N + quot_num/(V-V')
# For integer quot, v2(quot_num) ≥ v2(V-V') = vD
# v2(C*) could be low if N and quot have different 2-adics (cancellation)

# When cm=0: C* = F*pack_c + quot_num/(V-Vp)
# v2(F)=v2((m-3)!) grows; if no cancellation, v2(C*) ≥ min(vF, v2(quot))
# Cancellation can DROP valuation — that's when vCs < vF (m=9 case).

# OBSERVE: all hits have vCs ≤ 3. Prove ≤ 3 or ≤ 7.
# Look at C* mod 16 or mod 256.

print("Cs mod 256:", [h[4]["Cs"] % 256 for h in hits])
print("all |Cs| odd or v2<=3?", all(h[4]["vCs"] <= 3 for h in hits))

# Analytic: Um | bracket. For cm=0, Um=a.
# bracket = a Di + (Ui Uj - Uip Ujp) + (V - Vp) - 2m pack
# Ui Uj - Uip Ujp = Ui (a Dj) + Ujp (a Di) = a (Dj Ui + Di Ujp)
# V-Vp = a * δ1_signed
# bracket = a (Di + Dj Ui + Di Ujp + δ1_signed) - 2m pack
# L = (Di + Dj Ui + Di Ujp + δ1_signed) - 2m pack / a   if a|2m pack? 
# More carefully L = Di(1+Ujp) + Dj Ui + (V-Vp)/a - 2m pack / a
# Need a | 2m pack  OR incorporate into (V-Vp)/a.

print("\n=== a-divisibility of 2m·pack vs (V-Vp) ===")
for m, cm, dig, digp, r in hits:
    a = r["a"]
    pack = r["pack"]
    print(
        f"m={m} a={a} pack={pack} 2m*pack={2*m*pack} "
        f"(2m pack)%a={(2*m*pack)%a} (Vp-V)/a={(r['Vp']-r['V'])//a if (r['Vp']-r['V'])%a==0 else '?'}"
    )

# Subfactorial link: pack formula resembles derangement expansion?
# pack = Di + Dj (m-2) + Dk (m-2)(m-1)
# Note (m-1)! / (m-3)! = (m-1)(m-2), (m-2)!/(m-3)! = m-2.
print("\n=== Subfactorial / !n against pack thresholds ===")
def subfact(n):
    return sum(((-1)**k) * math.factorial(n)//math.factorial(k) for k in range(n+1))

for n in range(0, 12):
    print(f"  !{n}={subfact(n)}, c_{n}={n*subfact(n-1)*math.factorial(n+1) if n>=1 and n-1>=0 else 'NA'}")

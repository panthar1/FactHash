"""
For m>=13: F=(m-3)! has v2>=8, m! has v2>=8, so N≡0 (mod 256).
C* = N - K ≡ -K (mod 256).  Thus v2(C*)<=7  ⇔  K≢0 (mod 256) ⇔ v2(K)<=7.

K = (F*pack*Vp + L)/dlt
v2(F*pack*Vp) >= 8.  If v2(L) < v2(F*pack*Vp), then
  v2(K) = v2(L) - v2(dlt).

L = (S - m*mu)/(cm+1) is polynomial-size O(m^5).
Prove/check: v2(L) <= 7 + v2(dlt) always, or v2(L) < v2(F pack Vp).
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


def scan(m_lo, m_hi, cm_cap=6):
    rows = []
    for m in range(m_lo, m_hi + 1):
        a = m + 1
        i, j, k = m - 3, m - 2, m - 1
        F = math.factorial(m - 3)
        vF = v2f(m - 3)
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
                    for cm in range(0, min(m, cm_cap) + 1):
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
                            num = F * pack * Vp + L
                            if num % dlt:
                                continue
                            K = num // dlt
                            pack_c = ci + cj * (m - 2) + ck * (m - 2) * (m - 1)
                            N = cm * math.factorial(m) + F * pack_c
                            Cs = N - K
                            vL = v2(L)
                            vnum0 = v2(F * pack * Vp)
                            vnum = v2(num)
                            vK = v2(K)
                            vD = v2(dlt)
                            rows.append(
                                dict(
                                    m=m,
                                    cm=cm,
                                    L=L,
                                    vL=vL,
                                    vnum0=vnum0,
                                    vnum=vnum,
                                    vK=vK,
                                    vD=vD,
                                    vCs=v2(Cs),
                                    vF=vF,
                                    Cs=Cs,
                                    K=K,
                                    N=N,
                                    dlt=dlt,
                                    pack=pack,
                                    mu=mu,
                                    S=S,
                                    dominant_L=vL < vnum0,
                                )
                            )
        print(
            f"m={m} vF={vF} hits_so_far={len(rows)}",
            flush=True,
        )
    return rows


print("=== m=5..12 (finite: vF may be <8) ===", flush=True)
small = scan(5, 12)
print(
    f"small hits {len(small)} maxv={max(r['vCs'] for r in small)} "
    f"any>=8? {any(r['vCs']>=8 for r in small)}"
)

print("\n=== m=13..35 (N≡0 mod 256 regime) ===", flush=True)
big = scan(13, 35)
print(f"big hits {len(big)}")
if big:
    print("vCs", Counter(r["vCs"] for r in big))
    print("max vCs", max(r["vCs"] for r in big))
    print("any>=8?", any(r["vCs"] >= 8 for r in big))
    print("L always dominates num?", all(r["dominant_L"] for r in big))
    print("vL distribution:", Counter(r["vL"] for r in big))
    print("vK = vL - vD?", all(r["vK"] == r["vL"] - r["vD"] for r in big if r["dominant_L"]))
    print("max vL:", max(r["vL"] for r in big))
    print("max vL - vD:", max(r["vL"] - r["vD"] for r in big))
    for r in big:
        print(
            f"  m={r['m']} cm={r['cm']} L={r['L']} vL={r['vL']} vD={r['vD']} "
            f"vK={r['vK']} vCs={r['vCs']} domL={r['dominant_L']} "
            f"sign={'+' if r['Cs']>0 else '-'}"
        )

# Bound |L|: S = Di + Dj Ui + Di Ujp + (V-Vp)/a
# |Di|<=m-3, Ui <= a*(m-3)+(m-2) = (m+1)(m-3)+(m-2)
# Prove |L| < 2^8 * something? Better: show L odd or v2(L)<=4 empirically first.
print("\n=== Bound |S|, |L| theoretically ===")
for m in [13, 20, 30, 40]:
    a = m + 1
    i, j, k = m - 3, m - 2, m - 1
    # crude max |Ui| = a*i + i+1 = (a+1)*i + 1 = (m+2)(m-3)+1
    maxU = lambda t: a * t + t + 1
    maxV = maxU(i) * maxU(j) * maxU(k)
    max_dlt = maxV  # loose
    maxS = (m - 3) + (m - 2) * maxU(i) + (m - 3) * maxU(j) + max_dlt // a
    max_mu = 2 * ((m - 3) + (m - 2) ** 2 + (m - 1) ** 2 * (m - 2)) // 1  # loose /1 not /a
    print(f"m={m} crude max|S|~{maxS} max|m*mu|~{m * max_mu}")

# Tighter: since a|2pack and pack = Di + Dj(m-2)+Dk(m-2)(m-1),
# |pack| <= (m-3)+(m-2)^2+(m-1)^2(m-2)
# |mu| = 2|pack|/a <= 2|pack|/(m+1)
print("\nTighter |mu|, |L| using a|2pack:")
for m in range(13, 41):
    a = m + 1
    max_pack = (m - 3) + (m - 2) ** 2 + (m - 1) ** 2 * (m - 2)
    max_mu = 2 * max_pack // a
    # max |S|: need max | (Vp-V)/a |
    # |Vp-V| <= Vp + V <= 2 maxV
    maxU = lambda t: a * t + t + 1
    maxV = maxU(m - 3) * maxU(m - 2) * maxU(m - 1)
    maxS = (m - 3) + (m - 2) * maxU(m - 3) + (m - 3) * maxU(m - 2) + (2 * maxV) // a
    maxL = maxS + m * max_mu  # /1 at least for cm=0
    print(
        f"m={m} max_mu={max_mu} maxS~{maxS} max|L|~{maxL} "
        f"log2~{maxL.bit_length()} v2f(F)={v2f(m-3)}"
    )

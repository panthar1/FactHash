"""
Fast top-consec secondary census via a|2pack gate, then v2(C*).
Also prove: secondary ⇒ a | 2m pack ⇒ a | 2 pack.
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


def realizations(slot_max, D):
    """Pairs (c, c') in 0..slot_max with c-c'=D."""
    out = []
    for c in range(slot_max + 1):
        cp = c - D
        if 0 <= cp <= slot_max:
            out.append((c, cp))
    return out


def scan(m_max=40, cm_cap=5):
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
                    if pack == 0 or (2 * pack) % a != 0:
                        continue
                    # a|2pack necessary; now try cm and digit reals
                    ri = realizations(i, Di)
                    rj = realizations(j, Dj)
                    rk = realizations(k, Dk)
                    if not (ri and rj and rk):
                        continue
                    dN = F * pack
                    for cm in range(0, min(m, cm_cap) + 1):
                        Um = a * (cm + 1)
                        for (ci, cip), (cj, cjp), (ck, ckp) in itertools.product(
                            ri, rj, rk
                        ):
                            if dN <= 0:
                                # still need N>N'; equivalent pack>0 since F>0
                                continue
                            Ui, Uj, Uk = U(a, ci, i), U(a, cj, j), U(a, ck, k)
                            Uip, Ujp, Ukp = U(a, cip, i), U(a, cjp, j), U(a, ckp, k)
                            V, Vp = Ui * Uj * Uk, Uip * Ujp * Ukp
                            if V >= Vp:
                                continue
                            assert (V - Vp) % a == 0
                            S = Di + Dj * Ui + Di * Ujp + (V - Vp) // a
                            bracket = a * S - 2 * m * pack
                            if bracket % Um != 0:
                                continue
                            L = bracket // Um
                            if (dN * Vp + L) % (V - Vp) != 0:
                                continue
                            pack_c = ci + cj * (m - 2) + ck * (m - 2) * (m - 1)
                            N = cm * math.factorial(m) + F * pack_c
                            Np = cm * math.factorial(m) + F * (
                                cip + cjp * (m - 2) + ckp * (m - 2) * (m - 1)
                            )
                            assert N - Np == dN
                            Cs = (N * V - Np * Vp + L) // (V - Vp)
                            hits.append(
                                dict(
                                    m=m,
                                    cm=cm,
                                    dig=(ci, cj, ck),
                                    digp=(cip, cjp, ckp),
                                    D=(Di, Dj, Dk),
                                    pack=pack,
                                    L=L,
                                    Cs=Cs,
                                    vCs=v2(Cs),
                                    S=S,
                                )
                            )
    return hits


hits = scan(35)
print(f"top-consec secondary hits m≤35 cm≤5: {len(hits)}")
print("vCs:", Counter(h["vCs"] for h in hits))
print("signs:", Counter("+" if h["Cs"] > 0 else "-" for h in hits))
print("max vCs:", max((h["vCs"] for h in hits), default=None))
print("any >=8?", any(h["vCs"] >= 8 for h in hits))
for h in hits:
    print(
        f"m={h['m']} cm={h['cm']} D={h['D']} pack={h['pack']} "
        f"Cs={h['Cs']} vCs={h['vCs']} L={h['L']}"
    )

# Group by m: density of survivors
print("\nby m:", Counter(h["m"] for h in hits))

# For large m, is secondary empty?
print("\n=== largest m with a hit:", max((h["m"] for h in hits), default=None))

# Prove a|2pack from a(S - (cm+1)L) = 2m pack
# v2 bound attempt: when hit exists, pack = (a / gcd(a,2)) * t
# |C*| growth vs v2

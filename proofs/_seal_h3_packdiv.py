"""
Top-consec cm=0: secondary ⇒ a | 2·pack with a=m+1, gcd(a,m)=1
⇒ a|2pack; if a odd then a|pack.

pack = Di + Dj(m-2) + Dk(m-2)(m-1), with Di∈[-(m-3),m-3]\{0-able},
etc., and pack ≠ 0 for ΔN≠0.

Classify all digit triples with a|2pack, then check secondary + v2(C*).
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


def pack_of(m, Di, Dj, Dk):
    return Di + Dj * (m - 2) + Dk * (m - 2) * (m - 1)


def scan_cm0(m_max=30):
    """All top-consec cm=0 with a|2pack, N-reverse, V-reverse, secondary."""
    hits = []
    cand_count = 0
    for m in range(5, m_max + 1):
        a = m + 1
        i, j, k = m - 3, m - 2, m - 1
        F = math.factorial(m - 3)
        Um = a  # cm=0
        for ci, cip in itertools.product(range(i + 1), repeat=2):
            Di = ci - cip
            if Di == 0 and False:
                pass
            for cj, cjp in itertools.product(range(j + 1), repeat=2):
                Dj = cj - cjp
                for ck, ckp in itertools.product(range(k + 1), repeat=2):
                    Dk = ck - ckp
                    if Di == 0 and Dj == 0 and Dk == 0:
                        continue
                    if Di == 0 or Dj == 0 or Dk == 0:
                        # still allow: H3 requires all three slots change
                        if Di == 0 or Dj == 0 or Dk == 0:
                            continue
                    pack = pack_of(m, Di, Dj, Dk)
                    if pack == 0:
                        continue
                    if (2 * pack) % a != 0:
                        continue
                    cand_count += 1
                    # reverse filters
                    dN = F * pack
                    if dN <= 0:
                        continue
                    Ui, Uj, Uk = U(a, ci, i), U(a, cj, j), U(a, ck, k)
                    Uip, Ujp, Ukp = U(a, cip, i), U(a, cjp, j), U(a, ckp, k)
                    V, Vp = Ui * Uj * Uk, Uip * Ujp * Ukp
                    if V >= Vp:
                        continue
                    bracket = (
                        (Ui - Uip)
                        + (Ui * Uj - Uip * Ujp)
                        + (V - Vp)
                        - 2 * m * pack
                    )
                    if bracket % Um != 0:
                        continue
                    L = bracket // Um
                    if (dN * Vp + L) % (V - Vp) != 0:
                        continue
                    pack_c = ci + cj * (m - 2) + ck * (m - 2) * (m - 1)
                    pack_cp = cip + cjp * (m - 2) + ckp * (m - 2) * (m - 1)
                    N = F * pack_c
                    Np = F * pack_cp
                    Cs = (N * V - Np * Vp + L) // (V - Vp)
                    hits.append(
                        dict(
                            m=m,
                            dig=(ci, cj, ck),
                            digp=(cip, cjp, ckp),
                            pack=pack,
                            L=L,
                            Cs=Cs,
                            vCs=v2(Cs),
                            D=(Di, Dj, Dk),
                        )
                    )
    return hits, cand_count


hits, n_cand = scan_cm0(24)
print(f"cm=0 a|2pack reversing secondary hits m≤24: {len(hits)} (cands with a|2pack & 3-change: filtered in scan)")
print(f"raw a|2pack 3-change pairs counted approx via cand_count={n_cand}")
print("vCs:", Counter(h["vCs"] for h in hits))
print("signs:", Counter("+" if h["Cs"] > 0 else "-" for h in hits))
for h in hits:
    print(h)

# For general cm: Um = a cm + m + 1 = a(cm+1)
# bracket = a*S - 2m pack, need Um | bracket
# I.e. a(cm+1) | a*S - 2m pack
print("\n=== General cm: Um=a(cm+1) | bracket ===")


def scan_all_cm(m_max=18, cm_cap=4):
    hits = []
    for m in range(5, m_max + 1):
        a = m + 1
        i, j, k = m - 3, m - 2, m - 1
        F = math.factorial(m - 3)
        # digit caps for large m
        caps = (
            range(i + 1),
            range(j + 1) if m <= 12 else range(min(j, 5) + 1),
            range(k + 1) if m <= 12 else range(min(k, 5) + 1),
        )
        for cm in range(0, min(m, cm_cap) + 1):
            Um = U(a, cm, m)  # = a(cm+1)
            assert Um == a * (cm + 1)
            for ci, cip in itertools.product(caps[0], repeat=2):
                Di = ci - cip
                if Di == 0:
                    continue
                for cj, cjp in itertools.product(caps[1], repeat=2):
                    Dj = cj - cjp
                    if Dj == 0:
                        continue
                    for ck, ckp in itertools.product(caps[2], repeat=2):
                        Dk = ck - ckp
                        if Dk == 0:
                            continue
                        pack = pack_of(m, Di, Dj, Dk)
                        if pack == 0:
                            continue
                        dN = F * pack
                        if dN <= 0:
                            continue
                        Ui, Uj, Uk = U(a, ci, i), U(a, cj, j), U(a, ck, k)
                        Uip, Ujp, Ukp = U(a, cip, i), U(a, cjp, j), U(a, ckp, k)
                        V, Vp = Ui * Uj * Uk, Uip * Ujp * Ukp
                        if V >= Vp:
                            continue
                        # S such that bracket = a*S - 2m pack
                        # S = Di + Dj Ui + Di Ujp + (V-Vp)/a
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
                        Cs = (N * V - Np * Vp + L) // (V - Vp)
                        hits.append(
                            dict(
                                m=m,
                                cm=cm,
                                dig=(ci, cj, ck),
                                digp=(cip, cjp, ckp),
                                pack=pack,
                                S=S,
                                L=L,
                                Cs=Cs,
                                vCs=v2(Cs),
                                Um=Um,
                                # congruence: a(cm+1)|(a S - 2m pack)
                                # ⇔ (cm+1)|(S - 2m pack / a) if a|2m pack?
                            )
                        )
    return hits


hits2 = scan_all_cm(16)
print(f"all-cm hits m≤16: {len(hits2)}")
print("vCs:", Counter(h["vCs"] for h in hits2))
print("max vCs:", max(h["vCs"] for h in hits2) if hits2 else None)
print("any vCs>=8?", any(h["vCs"] >= 8 for h in hits2))
for h in hits2:
    print(
        f"m={h['m']} cm={h['cm']} pack={h['pack']} S={h['S']} L={h['L']} "
        f"Cs={h['Cs']} vCs={h['vCs']}"
    )

# Necessary congruence:
# Um = a(cm+1) | a S - 2m pack
# Let g = gcd(a, 2m pack)... 
# Equivalently: a S ≡ 2m pack (mod a(cm+1))
# Since a S ≡ 0 mod a, need 2m pack ≡ 0 mod a? No: mod a(cm+1).
# a S - 2m pack = a(cm+1) L
# a S - a(cm+1) L = 2m pack
# a (S - (cm+1) L) = 2m pack
# So a | 2m pack ALWAYS on secondary! (for any cm)
print("\n=== Theorem: secondary ⇒ a|2m·pack (any cm) ===")
print("verified on hits:", all((2 * m * h["pack"]) % (h["m"] + 1) == 0 for h in hits2 for m in [h["m"]]))
# Since gcd(a,m)=1: a|2 pack
print("a|2pack:", all((2 * h["pack"]) % (h["m"] + 1) == 0 for h in hits2))

# Bound: |pack| ≤ (m-3)+(m-2)^2+(m-1)^2(m-2) = O(m^3)
# Multiples of a/gcd(a,2) that pack can hit are sparse.
# For large m, list all pack with a|2pack and |Dk|etc in range — still many,
# but secondary is stricter.

# v2 proof idea when a|2pack:
# L = (a S - 2m pack) / (a (cm+1)) = S/(cm+1) - 2m pack / (a (cm+1))
# Since a|2pack, pack = (a/gcd(a,2)) * t or similar.

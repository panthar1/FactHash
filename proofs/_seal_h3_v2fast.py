"""
Fast top-consec v2 analysis: NEVER materialize (m-3)! or m!.

Only poly-size UniqueVal quantities:
  pack, mu, S, L, V, Vp, dlt
Plus:
  v2(F) = v2((m-3)!) via de Polignac (closed form)
  F mod dlt via running product (for secondary test only)

For m>=13: v2(F)>=8, v2(m!)>=8 => N≡0 (mod 256)
  C* = N - K ≡ -K (mod 256)
  If v2(L) < v2(F)+v2(pack)+v2(Vp), then v2(K)=v2(L)-v2(dlt)
  => v2(C*)=v2(K)<=7 once v2(L)-v2(dlt)<=7.
"""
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
    """de Polignac: v2(n!) = floor(n/2)+floor(n/4)+..."""
    v, p = 0, 2
    while p <= n:
        v += n // p
        p *= 2
    return v


def fact_mod(n, mod):
    """n! mod mod, O(n) — never builds full n!."""
    if mod == 1:
        return 0
    r = 1
    for t in range(1, n + 1):
        r = (r * t) % mod
        if r == 0:
            return 0
    return r


def scan(m_lo, m_hi, cm_cap=8):
    rows = []
    for m in range(m_lo, m_hi + 1):
        a = m + 1
        i, j, k = m - 3, m - 2, m - 1
        vF = v2_fact(m - 3)
        n_hit = 0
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
                            # secondary: (F*pack*Vp + L) ≡ 0 (mod dlt)
                            # use F mod dlt only
                            Fm = fact_mod(m - 3, dlt)
                            if (Fm * pack % dlt * Vp + L) % dlt:
                                continue
                            # v2 anatomy without building K or C*
                            vL = v2(L)
                            vD = v2(dlt)
                            vnum0 = vF + v2(pack) + v2(Vp)
                            if vL < vnum0:
                                vK = vL - vD
                                dominant = True
                            elif vL > vnum0:
                                # num ~ F pack Vp
                                vK = vnum0 - vD
                                dominant = False
                            else:
                                # possible cancellation in num — need F pack Vp + L
                                # reconstruct num mod high power of 2? use full num
                                # F pack Vp is huge; compute v2 via lifting:
                                # num = F*pack*Vp + L; since same v2, check mod 2^{vL+1}
                                # F mod 2^{vL+1} via fact_mod
                                mod = 1 << (vL + 3)  # enough headroom
                                Fm2 = fact_mod(m - 3, mod)
                                num_mod = (Fm2 * pack * Vp + L) % mod
                                # also need exact division by dlt for vK;
                                # fall back: v2(num)-vD with num_mod if nonzero
                                if num_mod == 0:
                                    # divisible by mod — valuation ambiguous; mark
                                    vK = -1  # unknown
                                else:
                                    vK = v2(num_mod) - vD
                                dominant = None
                            rows.append(
                                dict(
                                    m=m,
                                    cm=cm,
                                    L=L,
                                    vL=vL,
                                    vD=vD,
                                    vK=vK,
                                    vF=vF,
                                    vnum0=vnum0,
                                    dominant=dominant,
                                    pack=pack,
                                    mu=mu,
                                    dlt=dlt,
                                    D=(Di, Dj, Dk),
                                )
                            )
                            n_hit += 1
        print(f"m={m} vF={vF} new={n_hit} total={len(rows)}", flush=True)
    return rows


print("=== finite m=5..12 ===", flush=True)
small = scan(5, 12)
print(f"small {len(small)} vK:{Counter(r['vK'] for r in small)}")

print("\n=== m=13..80 (no big factorials!) ===", flush=True)
big = scan(13, 80)
print(f"\nbig hits: {len(big)}")
print("vK Counter:", Counter(r["vK"] for r in big))
print("max vK:", max((r["vK"] for r in big), default=None))
print("any vK>=8?", any(r["vK"] >= 8 for r in big))
print("any unknown vK?", any(r["vK"] < 0 for r in big))
print("L-dominant fraction:", sum(1 for r in big if r["dominant"] is True), "/", len(big))
print("max |L|:", max((abs(r["L"]) for r in big), default=None))
print("max vL:", max((r["vL"] for r in big), default=None))
print("max vL-vD:", max((r["vL"] - r["vD"] for r in big), default=None))

# Show all hits with vK
for r in big:
    if r["vK"] >= 5 or r["vK"] < 0 or abs(r["L"]) > 10**6:
        print(
            f"  NOTE m={r['m']} cm={r['cm']} L={r['L']} vL={r['vL']} "
            f"vD={r['vD']} vK={r['vK']} dom={r['dominant']}"
        )

print("\nAll big hit brief:")
for r in big:
    print(
        f"  m={r['m']} cm={r['cm']} L={r['L']} vL={r['vL']} vD={r['vD']} "
        f"vK={r['vK']} dom={r['dominant']} mu={r['mu']}"
    )

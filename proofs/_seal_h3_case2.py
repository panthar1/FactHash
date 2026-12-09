"""
Case II / H3 analytic seals — pack-gated UniqueVal only (no O(m^6) sweeps).

Goal: support proofs that
  (1) Case II + secondary + m>=13 => v2(er-ed) <= 7
  (2) non-top / non-consec secondary empty via Pi witness
  (3) finite m<=12 is native_decide-shaped
"""
from __future__ import print_function
import math
from collections import Counter


def U(a, c, k):
    return a * c + k + 1


def v2(n):
    if n == 0:
        return 999
    n = abs(int(n))
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def sod(x):
    if x == 0:
        return 0, 999
    s = 1 if x > 0 else -1
    ax = abs(x)
    e = v2(ax)
    return s * (ax >> e), e


def fact_v2(n):
    v = 0
    p = 2
    while p <= n:
        v += n // p
        p *= 2
    return v


def pack_ok(a, Di, Dj, Dk, m):
    pack = Di + Dj * (m - 2) + Dk * (m - 2) * (m - 1)
    if pack <= 0:
        return None
    if (2 * pack) % a != 0:
        return None
    return pack, 2 * pack // a


def hit_from_digits(m, cm, ci, cj, ck, cip, cjp, ckp):
    a = m + 1
    i, j, k = m - 3, m - 2, m - 1
    Di, Dj, Dk = ci - cip, cj - cjp, ck - ckp
    po = pack_ok(a, Di, Dj, Dk, m)
    if po is None:
        return None
    pack, mu = po
    Ui, Uj, Uk = U(a, ci, i), U(a, cj, j), U(a, ck, k)
    Uip, Ujp, Ukp = U(a, cip, i), U(a, cjp, j), U(a, ckp, k)
    V, Vp = Ui * Uj * Uk, Uip * Ujp * Ukp
    if V >= Vp:
        return None
    if (Vp - V) % a != 0:
        return None
    R1 = Di + Dj * Ui + Di * Ujp - m * mu
    delta1 = (Vp - V) // a
    if (R1 - delta1) % (cm + 1) != 0:
        return None
    L = (R1 - delta1) // (cm + 1)
    # Secondary without building huge intermediates wrongly:
    # (Vp-V) | (F*pack*Vp + L). Use modular check:
    # F*pack*Vp + L \equiv 0 (mod a*delta1)
    F = math.factorial(m - 3)
    mod = abs(a * delta1)
    if mod == 0:
        return None
    if (F * pack * Vp + L) % mod != 0:
        return None
    t = (F * pack * Vp + L) // (Vp - V)
    eR, eD = v2(R1), v2(delta1)
    Um = U(a, cm, m)
    out = dict(
        m=m,
        cm=cm,
        dig=(ci, cj, ck),
        digp=(cip, cjp, ckp),
        L=L,
        t=t,
        vt=v2(t),
        R1=R1,
        delta1=delta1,
        pack=pack,
        mu=mu,
        V=V,
        Vp=Vp,
        Um=Um,
        a=a,
        Di=Di,
        Dj=Dj,
        Dk=Dk,
        Ui=Ui,
        Ujp=Ujp,
        Uip=Uip,
        Ukp=Ukp,
        Uk=Uk,
        Uj=Uj,
    )
    if eR != eD:
        out["case"] = "I"
    else:
        er, e = sod(R1)
        ed, e2 = sod(delta1)
        assert e == e2
        out["case"] = "II"
        out["er"] = er
        out["ed"] = ed
        out["e"] = e
        out["verr"] = v2(er - ed)
        out["pred"] = out["verr"] - v2(Um)
    return out


def enum_top(m_lo, m_hi, cm_max=5):
    hits = []
    for m in range(m_lo, m_hi + 1):
        i, j, k = m - 3, m - 2, m - 1
        a = m + 1
        # Enumerate deltas with a|2pack first (much smaller)
        for Di in range(-i, i + 1):
            if Di == 0:
                continue
            for Dj in range(-j, j + 1):
                if Dj == 0:
                    continue
                for Dk in range(-k, k + 1):
                    if Dk == 0:
                        continue
                    po = pack_ok(a, Di, Dj, Dk, m)
                    if po is None:
                        continue
                    # digit pairs realizing deltas
                    for cip in range(i + 1):
                        ci = cip + Di
                        if ci < 0 or ci > i:
                            continue
                        for cjp in range(j + 1):
                            cj = cjp + Dj
                            if cj < 0 or cj > j:
                                continue
                            for ckp in range(k + 1):
                                ck = ckp + Dk
                                if ck < 0 or ck > k:
                                    continue
                                for cm in range(0, min(m, cm_max) + 1):
                                    r = hit_from_digits(
                                        m, cm, ci, cj, ck, cip, cjp, ckp
                                    )
                                    if r is not None:
                                        hits.append(r)
    return hits


def primes_upto(n):
    s = [True] * (n + 1)
    pr = []
    for p in range(2, n + 1):
        if s[p]:
            pr.append(p)
            for q in range(p * p, n + 1, p):
                s[q] = False
    return pr


def Q_of(d, m, a):
    acc = 0
    for kk in range(m, 0, -1):
        acc = acc * U(a, d[kk], kk) + 1
    return acc


def Pi_zero_deep(m, cm, i, j, k):
    """Pi = Um * m! / ((i+1)(j+1)(k+1))."""
    a = m + 1
    Um = U(a, cm, m)
    return Um * math.factorial(m) // ((i + 1) * (j + 1) * (k + 1))


def witness_prime_non_top(m, k):
    """Primes p with k < p-1 < m i.e. k+1 < p <= m, giving Us=p at s=p-1 > k."""
    return [p for p in primes_upto(m) if k + 1 < p <= m]


def analyze_nontop_witness():
    """
    For zero-deep, k <= m-2, Pi divisible by U_{m-1}=m.
    More generally any prime p in (k+1, m] gives U_{p-1}=p | Pi.
    Check: R = Q-Q'-2m dN never 0 mod p for random/all small configs —
    then prove structurally Q-Q' not ≡ 0 mod p while p nmid 2m dN.
    """
    print("=== non-top witness primes ===")
    for m in range(6, 40):
        for k in range(2, m - 1):  # k <= m-2
            w = witness_prime_non_top(m, k)
            if not w:
                print("NO witness m=%d k=%d" % (m, k))


def prove_case_ii_mod_identity():
    """
    Derive: secondary + Case II + v2(F)>=8 =>
    er ≡ ed (mod 2^{8-e'}) contradiction unless verr<=7.

    From F*pack*Vp + L = t * a * delta1
    L = 2^e (er - ed)/(cm+1)
    delta1 = 2^e * ed

    => F*pack*Vp = 2^e ( t*a*ed - (er-ed)/(cm+1) )

    Multiply by (cm+1):
    (cm+1) F pack Vp = 2^e ( t a ed (cm+1) - (er-ed) )

    Let Diff = er - ed = 2^{verr} * sigma (sigma odd).
    (cm+1) F pack Vp = 2^e ( t a ed (cm+1) - 2^{verr} sigma )

    v2(LHS) >= v2(cm+1) + v2(F) + v2(pack) + v2(Vp) >= v2(cm+1) + 8
    for m>=13 (v2(F)>=8; pack,Vp integers).

    RHS: 2^e * Z with Z = t a ed (cm+1) - 2^{verr} sigma
    v2(RHS) = e + v2(Z)

    So e + v2(Z) >= v2(cm+1) + 8
    v2(Z) >= v2(cm+1) + 8 - e

    Now Z = t a ed (cm+1) - 2^{verr} sigma
    v2(t a ed (cm+1)) = v2(t)+v2(a)+v2(cm+1)  (ed odd)
                      = (verr - v2(Um)) + v2(a) + v2(cm+1)
                      = verr - v2(a) - v2(cm+1) + v2(a) + v2(cm+1)
                      = verr
    (using Case II formula v2(t)=verr-v2(Um), Um=a(cm+1)).

    And v2(2^{verr} sigma)=verr.
    So both terms in Z have valuation exactly verr (unless cancellation).
    For v2(Z) > verr we need the odd parts to cancel:
      oddpart(t a ed (cm+1)) ≡ sigma (mod 2) at least, and higher.

    But we need v2(Z) >= v2(cm+1)+8-e.
    Compare to verr: if verr <= 7 and we already want verr<=7, OK.
    If verr >= 8, then for no-cancellation v2(Z)=verr, need
      verr >= v2(cm+1)+8-e
    which is true if verr large. So NO contradiction without cancellation analysis —
    wait, equality of valuations is necessary but the equation always holds
    when secondary holds. The constraint is that Z's cancellation depth is
    exactly determined.

    Actually the identity is exact when secondary holds — we need a
    DIFFERENT obstruction for verr>=8.

    Try: reduce (cm+1) F pack Vp = 2^e (t a ed (cm+1) - Diff) modulo 2^{e+8}:
    LHS ≡ 0 mod 2^{v2(cm+1)+8}
    Diff = 2^{verr} sigma with verr>=8 => Diff ≡ 0 mod 256
    RHS = 2^e (t a ed (cm+1) - Diff) ≡ 2^e t a ed (cm+1)  (mod 2^{e+8})
        = t a ed Um / a * a wait Um=a(cm+1):
        2^e t a ed (cm+1) = 2^e t ed Um

    For this ≡ 0 mod 2^{v2(cm+1)+8}, need
    v2(t ed Um) + e >= v2(cm+1)+8
    v2(t)+v2(Um)+e >= v2(cm+1)+8
    But v2(t)=verr-v2(Um), so verr - v2(Um) + v2(Um) + e = verr + e >= v2(cm+1)+8
    If verr>=8: verr+e >= 8+e >= v2(cm+1)+8 iff e >= v2(cm+1), always? 
    8+e >= v2(cm+1)+8 iff e >= v2(cm+1).
    Not always — if e < v2(cm+1), then we need verr > 8 or cancellation on LHS side.

    Hmm if e < v2(cm+1) and verr=8: verr+e = 8+e < 8+v2(cm+1), contradiction
    unless Diff not 0 mod 256 — i.e. verr < 8, OR higher cancellation in Diff term
    already used, OR LHS has higher val than v2(cm+1)+8.

    When Diff ≡ 0 mod 256, RHS ≡ 2^e t ed Um mod 2^{e+8}.
    If verr>=8 and e < v2(cm+1):
      v2(RHS without using Diff cancel) = e+verr = e+verr
      We need >= v2(cm+1)+8 for matching LHS min.
      Require verr >= v2(cm+1)+8-e > 8, so verr>=9 at least.

    Still soft.

    BETTER: use pack = a mu / 2 and factor a out.
    (cm+1) F (a mu / 2) Vp = 2^e (t a ed (cm+1) - Diff)
    (cm+1) F mu Vp a / 2 = 2^e (t a ed (cm+1) - Diff)
    Multiply by 2:
    a (cm+1) F mu Vp = 2^{e+1} (t a ed (cm+1) - Diff)
    Um F mu Vp = 2^{e+1} (t Um ed - Diff)   since Um=a(cm+1), and t a ed (cm+1)=t Um ed

    Um F mu Vp = 2^{e+1} (t Um ed - Diff)

    Move:
    Um ( F mu Vp - 2^{e+1} t ed ) = - 2^{e+1} Diff
    Um ( F mu Vp - 2^{e+1} t ed ) = - 2^{e+1 + verr} sigma   (if Diff=2^verr sigma)

    Left divisible by Um. Right divisible by 2^{e+1+verr}.
    So Um's odd part must divide sigma (odd), hence oddpart(Um) | sigma.

    Also compare 2-adic:
    v2(LHS) = v2(Um) + v2(F mu Vp - 2^{e+1} t ed)
    v2(RHS) = e+1+verr

    Now F mu Vp has v2(F)+v2(mu)+v2(Vp) >= 8 + v2(mu)+v2(Vp)
    2^{e+1} t ed has v2 = e+1+v2(t) = e+1+verr-v2(Um)

    If these two valuations differ, v2(F mu Vp - ...) = min of them.
    If equal, higher.

    Consider the regime verr >= 8, m>=13, v2(F)>=8:
    Claim: v2(F mu Vp) != e+1+v2(t) OR analyze.

    From secondary exactness we already know it holds — circular.

    NEW approach using R1 form mod 256 directly without secondary first,
    then intersect secondary.

    UniqueVal digit bounds: |Di|<=m-3, etc.
    er, ed odd with |er| = |R1|/2^e <= |R1|, |R1| = O(m^4).
    If verr >= 8 then er ≡ ed (mod 256), so er - ed = 256 w.
    |256 w| <= |er|+|ed| => |w| small.

    Also R1 ≡ delta1 (mod 2^e) but R1 ≡/= delta1 mod 2^{e+1}? Case II same val means
    er ≡/= ed mod 2? Actually same valuation means er and ed both odd, so
    er - ed even, verr>=1 always. er ≡ ed mod 2 is automatic for both odd? 
    odd-odd=even. er ≡ ed mod 4 means verr>=2, etc.

    For verr>=8: R1/2^e ≡ delta1/2^e mod 256, i.e. R1 ≡ delta1 mod 2^{e+8}.

    Write delta1 expansion and R1 and force congruence mod 2^{e+8}, show
    incompatible with a|2pack digit constraints unless e large then secondary fails.
    """
    print("=== Case II identity Um F mu Vp = 2^{e+1}(t Um ed - Diff) ===")
    hits = enum_top(5, 12, cm_max=4)
    print("hits m=5..12:", len(hits), Counter(h["case"] for h in hits))
    II = [h for h in hits if h["case"] == "II"]
    for h in II:
        e = h["e"]
        Diff = h["er"] - h["ed"]
        F = math.factorial(h["m"] - 3)
        LHS = h["Um"] * F * h["mu"] * h["Vp"]
        RHS = (1 << (e + 1)) * (h["t"] * h["Um"] * h["ed"] - Diff)
        # careful with signs: Diff = er-ed, earlier formula
        ok = LHS == (1 << (e + 1)) * (h["t"] * h["Um"] * h["ed"] - Diff)
        # try sign variants
        ok2 = LHS == (1 << (e + 1)) * (h["t"] * h["Um"] * h["ed"] - (h["er"] - h["ed"]))
        ok3 = LHS == -(1 << (e + 1)) * Diff + (1 << (e + 1)) * h["t"] * h["Um"] * h["ed"]
        if not ok2:
            # recompute from F pack form
            # a (cm+1) F mu Vp = 2^{e+1} (t a ed (cm+1) - Diff) ?
            a = h["a"]
            LHS2 = a * (h["cm"] + 1) * F * h["mu"] * h["Vp"]
            Diff = h["er"] - h["ed"]
            RHS2 = (1 << (e + 1)) * (h["t"] * a * h["ed"] * (h["cm"] + 1) - Diff)
            RHS3 = (1 << (e + 1)) * (h["t"] * a * h["ed"] * (h["cm"] + 1) + Diff)
            RHS4 = (1 << (e + 1)) * (h["t"] * a * h["ed"] * (h["cm"] + 1) - 2 * Diff)
            print(
                "m",
                h["m"],
                "LHS2",
                LHS2,
                "RHS2",
                RHS2,
                "match",
                LHS2 == RHS2,
                "RHS3",
                LHS2 == RHS3,
                "verr",
                h["verr"],
            )


def case_ii_high_verr_search():
    """
    Pack-gated search for Case II with verr>=8 and secondary, m=13..20.
    Digits only along a|2pack. Uses F mod (a*delta1) — factorial OK up to 17!.
    """
    print("=== high verr secondary search m=13..18 ===")
    found = []
    corners = 0
    for m in range(13, 19):
        i, j, k = m - 3, m - 2, m - 1
        a = m + 1
        F = math.factorial(m - 3)
        assert fact_v2(m - 3) >= 8
        n_pack = 0
        for Di in range(-i, i + 1):
            if Di == 0:
                continue
            for Dj in range(-j, j + 1):
                if Dj == 0:
                    continue
                for Dk in range(-k, k + 1):
                    if Dk == 0:
                        continue
                    po = pack_ok(a, Di, Dj, Dk, m)
                    if po is None:
                        continue
                    n_pack += 1
                    pack, mu = po
                    for cip in range(0, i + 1, max(1, i // 2)):  # corners first
                        ci = cip + Di
                        if ci < 0 or ci > i:
                            continue
                        for cjp in range(0, j + 1, max(1, j // 2)):
                            cj = cjp + Dj
                            if cj < 0 or cj > j:
                                continue
                            for ckp in range(0, k + 1, max(1, k // 2)):
                                ck = ckp + Dk
                                if ck < 0 or ck > k:
                                    continue
                                for cm in range(0, 3):
                                    Ui = U(a, ci, i)
                                    Uip = U(a, cip, i)
                                    Uj = U(a, cj, j)
                                    Ujp = U(a, cjp, j)
                                    Uk = U(a, ck, k)
                                    Ukp = U(a, ckp, k)
                                    V = Ui * Uj * Uk
                                    Vp = Uip * Ujp * Ukp
                                    if V >= Vp or (Vp - V) % a != 0:
                                        continue
                                    R1 = Di + Dj * Ui + Di * Ujp - m * mu
                                    delta1 = (Vp - V) // a
                                    eR, eD = v2(R1), v2(delta1)
                                    if eR != eD or eR >= 900:
                                        continue
                                    er, _ = sod(R1)
                                    ed, _ = sod(delta1)
                                    verr = v2(er - ed)
                                    if verr < 8:
                                        continue
                                    corners += 1
                                    if (R1 - delta1) % (cm + 1) != 0:
                                        continue
                                    L = (R1 - delta1) // (cm + 1)
                                    mod = abs(a * delta1)
                                    if mod and (F * pack * Vp + L) % mod == 0:
                                        found.append((m, cm, verr, Di, Dj, Dk))
        print("m", m, "pack-gated deltas", n_pack, "running high-verr corners", corners)
    print("secondary high-verr found", found)
    print("high-verr corner configs seen", corners)


def nontop_structural():
    """
    Prove sketch check: for zero-deep k<=m-2, U_{m-1}=m | Pi.
    R = Q-Q'-2m dN. Mod p|m for prime p|m:
    If p > k then p nmid dN (factorials), R≡Q-Q' (mod p) if p nmid 2? 
    Actually 2m dN ≡ 0 mod p if p|m.
    So R ≡ Q-Q' mod p.
    With U_{m-1}≡0 mod p when p|m (since U_{m-1}=m≡0 mod p),
    Q ≡ Horner(digits <= m-2) mod p.
    Changes at i,j,k all <=k <=m-2, so Q and Q' can differ.
    For FULL kill need Q not≡ Q' mod p for all digit changes — false in general
    (could accidentally agree). Secondary needs Pi|R, so ALL prime powers in Pi.
    Using a prime p with k < p <= m, p does NOT divide m necessarily —
    then 2m dN ≢ 0 mod p (if p nmid 2m and p nmid dN), need Q-Q'≡2m dN mod p.

    Structural identity for Horner with a zero UniqueVal slot.
    """
    print("=== structural Q mod p with U_s=0 ===")
    # When U_s ≡ 0, Q = 1 + U_{s-1} + U_{s-1}U_{s-2} + ... (Horner from acc=1)
    # independent of digits > s.
    m = 15
    a = m + 1
    # k=10, witness p=13, s=12
    k = 10
    p = 13
    s = p - 1
    assert s > k
    # random digits change below s
    d = [0] * (m + 1)
    dp = [0] * (m + 1)
    d[3] = 1
    dp[3] = 0
    d[7] = 2
    dp[7] = 1
    d[10] = 3
    dp[10] = 0
    Q = Q_of(d, m, a)
    Qp = Q_of(dp, m, a)
    # lower-only Horner from s-1
    def Q_lower(dig):
        acc = 1  # after U_s=0
        for kk in range(s - 1, 0, -1):
            acc = acc * U(a, dig[kk], kk) + 1
        return acc

    print("Q%p", Q % p, "Qp%p", Qp % p, "Ql", Q_lower(d) % p, "Qlp", Q_lower(dp) % p)
    print("match", Q % p == Q_lower(d) % p)


def finite_m12_shape():
    """Enumerate all top-consec secondary m<=12; report max v2(C*). Native_decide shape."""
    print("=== finite m<=12 full pack-gated ===")
    hits = enum_top(5, 12, cm_max=12)
    print("total secondary", len(hits))
    # C* = N - t with N = cm*m! + F*pack_c
    maxv = -1
    pos = 0
    for h in hits:
        m = h["m"]
        F = math.factorial(m - 3)
        ci, cj, ck = h["dig"]
        pack_c = ci + cj * (m - 2) + ck * (m - 2) * (m - 1)
        N = h["cm"] * math.factorial(m) + F * pack_c
        Cs = N - h["t"]
        # verify vs formula
        num = N * h["V"] - (h["cm"] * math.factorial(m) + F * (pack_c - h["pack"])) * h["Vp"] + h["L"]
        # N' = N - F*pack
        Np = N - F * h["pack"]
        Cs2 = (N * h["V"] - Np * h["Vp"] + h["L"]) // (h["V"] - h["Vp"])
        assert Cs == Cs2
        if Cs > 0:
            pos += 1
            maxv = max(maxv, v2(Cs))
    print("positive C*", pos, "max v2", maxv)


def main():
    print("v2((m-3)!) for m=13..20:", {m: fact_v2(m - 3) for m in range(13, 21)})
    analyze_nontop_witness()
    nontop_structural()
    prove_case_ii_mod_identity()
    finite_m12_shape()
    case_ii_high_verr_search()


if __name__ == "__main__":
    main()

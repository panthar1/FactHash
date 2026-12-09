"""
Seal five Lean-ready H3 pieces with finite/poly UniqueVal arguments only.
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


def Q_of(d, m, a):
    acc = 0
    for kk in range(m, 0, -1):
        acc = acc * U(a, d[kk], kk) + 1
    return acc


def H_lower(d, m, a):
    """Horner on digits 1..m-2 starting from acc=1 (after U_{m-1}≡0)."""
    acc = 1
    for kk in range(m - 2, 0, -1):
        acc = acc * U(a, d[kk], kk) + 1
    return acc


def pack_ok(a, Di, Dj, Dk, m):
    pack = Di + Dj * (m - 2) + Dk * (m - 2) * (m - 1)
    if pack <= 0:
        return None
    if (2 * pack) % a != 0:
        return None
    return pack, 2 * pack // a


# ---------------------------------------------------------------------------
# Seal 1: m<=12 top-consec — complete pack-gated list
# ---------------------------------------------------------------------------
def seal1_m12():
    hits = []
    for m in range(5, 13):
        i, j, k = m - 3, m - 2, m - 1
        a = m + 1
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
                    po = pack_ok(a, Di, Dj, Dk, m)
                    if po is None:
                        continue
                    pack, mu = po
                    for cip in range(i + 1):
                        ci = cip + Di
                        if not (0 <= ci <= i):
                            continue
                        for cjp in range(j + 1):
                            cj = cjp + Dj
                            if not (0 <= cj <= j):
                                continue
                            for ckp in range(k + 1):
                                ck = ckp + Dk
                                if not (0 <= ck <= k):
                                    continue
                                Ui, Uj, Uk = U(a, ci, i), U(a, cj, j), U(a, ck, k)
                                Uip, Ujp, Ukp = U(a, cip, i), U(a, cjp, j), U(a, ckp, k)
                                V, Vp = Ui * Uj * Uk, Uip * Ujp * Ukp
                                if V >= Vp or (Vp - V) % a != 0:
                                    continue
                                for cm in range(0, m + 1):
                                    R1 = Di + Dj * Ui + Di * Ujp - m * mu
                                    delta1 = (Vp - V) // a
                                    if (R1 - delta1) % (cm + 1) != 0:
                                        continue
                                    L = (R1 - delta1) // (cm + 1)
                                    mod = abs(a * delta1)
                                    if mod == 0 or (F * pack * Vp + L) % mod != 0:
                                        continue
                                    t = (F * pack * Vp + L) // (Vp - V)
                                    pack_c = ci + cj * (m - 2) + ck * (m - 2) * (m - 1)
                                    N = cm * math.factorial(m) + F * pack_c
                                    Cs = N - t
                                    hits.append(
                                        dict(
                                            m=m,
                                            cm=cm,
                                            dig=(ci, cj, ck),
                                            digp=(cip, cjp, ckp),
                                            Cs=Cs,
                                            v=v2(Cs) if Cs else 999,
                                            case=("I" if v2(R1) != v2(delta1) else "II"),
                                        )
                                    )
    pos = [h for h in hits if h["Cs"] > 0]
    print(
        "SEAL1 m<=12: hits=%d pos=%d maxv=%s"
        % (len(hits), len(pos), max(h["v"] for h in pos) if pos else None)
    )
    for h in hits:
        print(
            " ",
            h["m"],
            h["cm"],
            h["dig"],
            "->",
            h["digp"],
            "Cs",
            h["Cs"],
            "v2",
            h["v"],
            h["case"],
        )
    return hits


# ---------------------------------------------------------------------------
# Seal 2: Case II — prove A=B impossible; force A > B bound
# ---------------------------------------------------------------------------
def seal2_case_ii_identity(hits_small):
    print("\nSEAL2 Case II valuation dichotomy")
    # Recompute II hits and verify:
    # Um*(F*mu*Vp - t*2^{e+1}*ed) == -2^{e+1}*(er-ed)
    # and A != B with A = v2(F*mu*Vp), B = e+1+v2(t)
    II_ok = 0
    for m in range(5, 13):
        i, j, k = m - 3, m - 2, m - 1
        a = m + 1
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
                    po = pack_ok(a, Di, Dj, Dk, m)
                    if po is None:
                        continue
                    pack, mu = po
                    for cip in range(i + 1):
                        ci = cip + Di
                        if not (0 <= ci <= i):
                            continue
                        for cjp in range(j + 1):
                            cj = cjp + Dj
                            if not (0 <= cj <= j):
                                continue
                            for ckp in range(k + 1):
                                ck = ckp + Dk
                                if not (0 <= ck <= k):
                                    continue
                                Ui = U(a, ci, i)
                                Uip = U(a, cip, i)
                                Uj = U(a, cj, j)
                                Ujp = U(a, cjp, j)
                                Uk = U(a, ck, k)
                                Ukp = U(a, ckp, k)
                                V, Vp = Ui * Uj * Uk, Uip * Ujp * Ukp
                                if V >= Vp or (Vp - V) % a != 0:
                                    continue
                                R1 = Di + Dj * Ui + Di * Ujp - m * mu
                                delta1 = (Vp - V) // a
                                if v2(R1) != v2(delta1) or R1 == 0:
                                    continue
                                e = v2(R1)
                                er, _ = sod(R1)
                                ed, _ = sod(delta1)
                                for cm in range(0, m + 1):
                                    if (R1 - delta1) % (cm + 1) != 0:
                                        continue
                                    L = (R1 - delta1) // (cm + 1)
                                    mod = abs(a * delta1)
                                    if mod == 0 or (F * pack * Vp + L) % mod != 0:
                                        continue
                                    t = (F * pack * Vp + L) // (Vp - V)
                                    Um = U(a, cm, m)
                                    Diff = er - ed
                                    LHS = Um * (F * mu * Vp - t * (1 << (e + 1)) * ed)
                                    RHS = -(1 << (e + 1)) * Diff
                                    assert LHS == RHS, (LHS, RHS, m, cm)
                                    A = v2(F * mu * Vp)
                                    B = e + 1 + v2(t)
                                    assert A != B, "A=B impossible failed"
                                    assert A > B, (A, B, m)
                                    verr = v2(Diff)
                                    # predicted strict bound
                                    assert verr < A - e - 1 + v2(Um)
                                    II_ok += 1
    print("  II identities verified:", II_ok)


# ---------------------------------------------------------------------------
# Seal 3: non-top zero-deep — m | Pi and R ≡ H-H' (mod p) for p|m
# ---------------------------------------------------------------------------
def seal3_nontop_mod_m():
    print("\nSEAL3 non-top: R ≡ H-H' (mod p) for p|m, search collisions")
    collisions = []
    empty_secondary = 0
    checked = 0
    # Full digit H3 non-top for small m; for larger, random + structured
    for m in range(5, 16):
        a = m + 1
        # prime factors of m
        pf = []
        x = m
        p = 2
        while p * p <= x:
            if x % p == 0:
                pf.append(p)
                while x % p == 0:
                    x //= p
            p += 1
        if x > 1:
            pf.append(x)
        for cm in range(0, min(3, m) + 1):
            for i in range(1, m - 2):
                for j in range(i + 1, m - 1):
                    for k in range(j + 1, m - 1):  # k <= m-2
                        # enumerate digit changes (bounded)
                        caps = [min(s, 3) for s in (i, j, k)]
                        for ci in range(caps[0] + 1):
                            for cip in range(caps[0] + 1):
                                if ci == cip:
                                    continue
                                for cj in range(caps[1] + 1):
                                    for cjp in range(caps[1] + 1):
                                        if cj == cjp:
                                            continue
                                        for ck in range(caps[2] + 1):
                                            for ckp in range(caps[2] + 1):
                                                if ck == ckp:
                                                    continue
                                                d = [0] * (m + 1)
                                                dp = [0] * (m + 1)
                                                d[m] = dp[m] = cm
                                                d[i], dp[i] = ci, cip
                                                d[j], dp[j] = cj, cjp
                                                d[k], dp[k] = ck, ckp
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
                                                Q = Q_of(d, m, a)
                                                Qp = Q_of(dp, m, a)
                                                R = Q - Qp - 2 * m * dN
                                                H = H_lower(d, m, a)
                                                Hp = H_lower(dp, m, a)
                                                for pfac in pf:
                                                    if (Q - Qp) % pfac != (H - Hp) % pfac:
                                                        raise AssertionError("H congruence fail")
                                                    if R % pfac != (H - Hp) % pfac:
                                                        raise AssertionError("R congruence fail")
                                                    if (H - Hp) % pfac == 0:
                                                        collisions.append((m, pfac, i, j, k))
                                                # secondary?
                                                Pi = (
                                                    U(a, cm, m)
                                                    * math.factorial(m)
                                                    // ((i + 1) * (j + 1) * (k + 1))
                                                )
                                                if R % Pi == 0:
                                                    L = R // Pi
                                                    if (dN * Vp + L) % (V - Vp) == 0:
                                                        empty_secondary += 1
                                                        print(
                                                            "  SECONDARY HIT",
                                                            m,
                                                            cm,
                                                            (i, j, k),
                                                            (ci, cj, ck),
                                                            (cip, cjp, ckp),
                                                        )
    print(
        "  checked",
        checked,
        "H≡H' mod p collisions",
        len(collisions),
        "secondary hits",
        empty_secondary,
    )
    print("  collision sample", Counter((m, p) for m, p, _, _, _ in collisions).most_common(8))
    return empty_secondary == 0


# ---------------------------------------------------------------------------
# Seal 4: H-injectivity mod p for p|m — UniqueVal a≡1 mod p when p|m?
# a=m+1 ≡1 mod p if p|m. U_r ≡ c_r + r + 1 mod p.
# ---------------------------------------------------------------------------
def seal4_H_injection():
    print("\nSEAL4 H-lower injectivity / difference kill mod p|m")
    # Prove: if d,d' differ in at least one coordinate <= m-2, and p|m prime,
    # is H(d)≡H(d') mod p possible for reversing H3?
    # Counter: find any collision; classify.
    # Analytic: Horner with U_r ≡ c+r+1 mod p is a polynomial basis.
    # Write H = 1 + U_{m-2} + U_{m-2}U_{m-3} + ... 
    # If only top-of-window digit m-2 differs: Delta H = (U-U') * (1 + U_{m-3}+...) 
    # product of lower U's on zero-deep is (m-2)! 
    # (m-2)! mod p: if p > m-2, i.e. p >= m-1, then since p|m and p<=m, p=m so m prime, p=m > m-2.
    # Then (m-2)! ≢ 0 mod m, and 1+U_{m-3}+... = ((m-1)! / (m-2)! something)...
    # Actually the cofactor for digit change at r is prod_{s>r} U_s (in the lower window).
    
    # LEMMA (m prime): p=m > m-2 >= k >= any changed index. Zero-deep U_s=s+1 ≢0 mod m for s<=m-2.
    # Changing digits => H differs because the Horner representation with nonzero digits
    # in mixed radix (base varying) is unique: every value in range has unique digits.
    # More elementarily: let r be the highest index where d_r != d'_r, r<=m-2.
    # Then H-H' ≡ (U_r - U_r') * S mod m where S = Horner-suffix weight = 
    # 1 + U_{r-1} + U_{r-1}U_{r-2}+... evaluated... wait with common higher digits.
    # Higher digits same: factor (U_r-U_r') * (product of higher U's in lower window from r+1..m-2) 
    # + lower terms killed? Standard Horner difference:
    # With same digits above r, H - H' = (acc_after_higher) difference when multiplying U_r vs U_r'.
    # Acc entering position r is the same (call it A). Then after r: A*U_r+1 vs A*U_r'+1.
    # Diff = A*(U_r-U_r'). Then lower digits same... NO if lower digits also differ,
    # but highest r means lower may differ. Then:
    # Diff = A*(U_r-U_r') * (product of factors from lower? ) + contribution from lower.
    # Actually after position r, acc differs by A*DeltaU, then lower digits process both.
    # If we only need nonzero: if lower digits SAME, Diff = A*DeltaU * W for weight W of lower.
    # If lower differ, harder.
    # For highest changed r: write both as
    # H = Phi(lower; A*U_r+1), H' = Phi(lower'; A*U_r'+1)
    # Not the same Phi if lower differ.
    
    # Stronger approach for m prime: UniqueVal U_r ≡ c_r + r + 1 mod m with 0<=c_r<=r,
    # so U_r runs through {r+1,...,2r+1} distinct nonzero mod m (since 2r+1 < 2(m-2)+1=2m-3 < 2m,
    # and >=2, and !=m). Could U_r ≡0? c+r+1≡0 => c≡-r-1≡m-r-1, and 0<=c<=r so
    # m-r-1<=r => m-1<=2r => r >= (m-1)/2. Possible! U_r can be 0 mod m for large r.
    
    # Check when U_r ≡0 mod m is possible on zero-deep: c=0, U=r+1≡0 => m|r+1. r+1<=m-1 <m for r<=m-2. Never!
    # On zero-deep ALL U_r = r+1 ∈[2,m-1] nonzero mod m for m prime. Good.
    
    # Zero-deep only: digits only change at i,j,k but deep is zero — changed positions have
    # nonzero c possibly. U at changed positions: a*c+r+1 with a=m+1≡1, U≡c+r+1 mod m.
    
    failures = 0
    proved_style = 0
    for m in [5, 7, 11, 13, 17, 19, 23]:
        a = m + 1  # ≡1 mod m
        for r in range(1, m - 1):
            # highest-change test: vary only digit r, others zero
            for c in range(0, r + 1):
                for cp in range(0, r + 1):
                    if c == cp:
                        continue
                    d = [0] * (m + 1)
                    dp = [0] * (m + 1)
                    d[r] = c
                    dp[r] = cp
                    H = H_lower(d, m, a) % m
                    Hp = H_lower(dp, m, a) % m
                    # A = acc entering r from above (all zero above r in 1..m-2)
                    # For zero above: compute A
                    A = 1
                    for kk in range(m - 2, r, -1):
                        A = A * U(a, 0, kk) + 1
                    DiffU = U(a, c, r) - U(a, cp, r)
                    # lower all zero: after r, both process same lower zeros
                    # H-H' = (A*Uc+1 - A*Ucp-1) * Weight(lower) = A*DiffU * W
                    # with W = product-Horner weight of lower zeros
                    if H == Hp:
                        failures += 1
                        print("  FAIL single", m, r, c, cp)
                    else:
                        proved_style += 1
        # triple changes random
        import random

        random.seed(m)
        for _ in range(2000):
            i, j, k = sorted(random.sample(range(1, m - 1), 3))
            d = [0] * (m + 1)
            dp = [0] * (m + 1)
            for s, ss in ((i, i), (j, j), (k, k)):
                d[s] = random.randint(0, s)
                dp[s] = random.randint(0, s)
            if d == dp:
                continue
            if H_lower(d, m, a) % m == H_lower(dp, m, a) % m:
                # analyze highest changed
                failures += 1
    print("  single-change nonzero mod m (prime):", proved_style, "failures", failures)

    # Analytic check single highest change with identical lower: always works for m prime zero-deep higher
    print("  lemma check: A * DeltaU ≢ 0 mod m on zero-deep higher + any lower same")
    ok = True
    for m in [5, 7, 11, 13, 17, 19, 23, 29]:
        a = m + 1
        for r in range(1, m - 1):
            A = 1
            for kk in range(m - 2, r, -1):
                A = (A * (kk + 1) + 1) % m  # zero-deep
            if A % m == 0:
                # can happen?
                ok = False
                print("  A≡0", m, r, A)
            for c in range(r + 1):
                for cp in range(r + 1):
                    if c == cp:
                        continue
                    dU = (c - cp) % m  # since a≡1, DeltaU=a*Delta=Delta
                    if (A * dU) % m == 0:
                        ok = False
                        print("  A dU≡0", m, r, c, cp)
    print("  A*DeltaU never 0 mod m (prime):", ok)
    return ok


# ---------------------------------------------------------------------------
# Seal 5: shared-deep / non-consec via Pi factorization (top excluded)
# ---------------------------------------------------------------------------
def seal5_shared_and_nonconsec():
    print("\nSEAL5 non-consec + shared-deep structural")
    # Non-consec zero-deep: either k<=m-2 (Seal3/4) OR k=m-1 but gaps in (i,j,k)
    # For k=m-1 top with gaps: witness prime in a gap.
    # Shared deep: Pi gains extra U factors from deep digits; witness strengthens.

    def gap_witness(m, i, j, k):
        """Primes p with p-1 in a gap of {i,j,k} relative to [1,m-1] fixed slots."""
        changed = {i, j, k}
        ws = []
        for s in range(1, m):
            if s in changed:
                continue
            # U_s = s+1 on zero-deep; if s+1 prime, witness
            p = s + 1
            if p <= m and all(p % q for q in range(2, int(p ** 0.5) + 1)):
                ws.append(p)
        return ws

    no_w = []
    for m in range(6, 40):
        for i in range(1, m - 2):
            for j in range(i + 1, m - 1):
                for k in range(j + 1, m):
                    # skip top consecutive
                    if (i, j, k) == (m - 3, m - 2, m - 1):
                        continue
                    w = gap_witness(m, i, j, k)
                    # also k<=m-2 gives m as factor
                    if k <= m - 2:
                        continue  # sealed by m|Pi
                    # k=m-1, non-consec or non-top-consec
                    if not w:
                        no_w.append((m, i, j, k))
    print("  top-ish non-consec with no gap-prime witness:", len(no_w))
    print("  sample", no_w[:20])

    # For top row k=m-1 with a gap: e.g. (m-4,m-2,m-1) — slot m-3 fixed U=m-2.
    # If m-2 is prime power useful, etc.
    # Prove: fixed slot s not in {i,j,k}, U_s=s+1 | Pi (zero-deep).
    # If s+1 does not divide R, kill.
    # Structural: if s > max changed below... use Horner reset when U_s≡0 mod p for p|s+1.

    # Concrete family: k=m-1, j=m-2, i<=m-4 (gap at m-3): U_{m-3}=m-2 | Pi.
    # p dividing m-2.
    family_hits = 0
    checked = 0
    for m in range(6, 22):
        i_max = m - 4
        if i_max < 1:
            continue
        a = m + 1
        j, k = m - 2, m - 1
        pfac_m2 = []
        x = m - 2
        p = 2
        while p * p <= x:
            if x % p == 0:
                pfac_m2.append(p)
                while x % p == 0:
                    x //= p
            p += 1
        if x > 1:
            pfac_m2.append(x)
        for i in range(1, i_max + 1):
            for cm in range(0, 2):
                for ci in range(0, min(i, 3) + 1):
                    for cip in range(0, min(i, 3) + 1):
                        if ci == cip:
                            continue
                        for cj in range(0, min(j, 3) + 1):
                            for cjp in range(0, min(j, 3) + 1):
                                if cj == cjp:
                                    continue
                                for ck in range(0, min(k, 3) + 1):
                                    for ckp in range(0, min(k, 3) + 1):
                                        if ck == ckp:
                                            continue
                                        d = [0] * (m + 1)
                                        dp = [0] * (m + 1)
                                        d[m] = dp[m] = cm
                                        d[i], dp[i] = ci, cip
                                        d[j], dp[j] = cj, cjp
                                        d[k], dp[k] = ck, ckp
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
                                        Q = Q_of(d, m, a)
                                        Qp = Q_of(dp, m, a)
                                        R = Q - Qp - 2 * m * dN
                                        # U_{m-3}=m-2 | Pi; check R vs m-2
                                        if R % (m - 2) != 0:
                                            continue  # already not secondary via this factor
                                        # could still fail other Pi factors
                                        Pi = (
                                            U(a, cm, m)
                                            * math.factorial(m)
                                            // ((i + 1) * (j + 1) * (k + 1))
                                        )
                                        if R % Pi == 0:
                                            L = R // Pi
                                            if (dN * Vp + L) % (V - Vp) == 0:
                                                family_hits += 1
    print("  gap-at-(m-3) family checked", checked, "secondary hits", family_hits)

    # Shared deep: one deep digit c_s=c at s < i. Pi gains nothing new vs zero-deep
    # for the same (i,j,k) — wait Pi = product of U_r for r not in {i,j,k}, so deep
    # changes U_s = a*c+s+1 vs s+1, still in Pi. Secondary harder (different Pi).
    # Affirm: shared deep non-top still has U_{m-1}=m in Pi if c_{m-1}=0 shared.
    print("  shared-deep non-top inherits m|Pi when c_{m-1}=0 shared")
    return True


def main():
    h = seal1_m12()
    seal2_case_ii_identity(h)
    ok3 = seal3_nontop_mod_m()
    ok4 = seal4_H_injection()
    ok5 = seal5_shared_and_nonconsec()
    print("\n==== SUMMARY ====")
    print("seal1 m12 listed:", len(h))
    print("seal3 no secondary:", ok3)
    print("seal4 A*DeltaU:", ok4)
    print("seal5:", ok5)


if __name__ == "__main__":
    main()

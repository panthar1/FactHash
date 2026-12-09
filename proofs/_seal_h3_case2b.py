"""Full pack-gated Case II for m=13..16 + non-top prime-m proof checks."""
from __future__ import print_function
import math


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


def pack_ok(a, Di, Dj, Dk, m):
    pack = Di + Dj * (m - 2) + Dk * (m - 2) * (m - 1)
    if pack <= 0 or (2 * pack) % a != 0:
        return None
    return pack, 2 * pack // a


def Q_of(d, m, a):
    acc = 0
    for kk in range(m, 0, -1):
        acc = acc * U(a, d[kk], kk) + 1
    return acc


def H_lower(d, m, a):
    acc = 1
    for kk in range(m - 2, 0, -1):
        acc = acc * U(a, d[kk], kk) + 1
    return acc


def full_case_ii(m_lo=13, m_hi=16):
    print("=== full pack-gated Case II m=%d..%d ===" % (m_lo, m_hi))
    high = []
    sec_ii = []
    for m in range(m_lo, m_hi + 1):
        i, j, k = m - 3, m - 2, m - 1
        a = m + 1
        F = math.factorial(m - 3)
        n_high = 0
        n_sec = 0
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
                                Uip, Ujp, Ukp = (
                                    U(a, cip, i),
                                    U(a, cjp, j),
                                    U(a, ckp, k),
                                )
                                V, Vp = Ui * Uj * Uk, Uip * Ujp * Ukp
                                if V >= Vp or (Vp - V) % a != 0:
                                    continue
                                R1 = Di + Dj * Ui + Di * Ujp - m * mu
                                delta1 = (Vp - V) // a
                                if v2(R1) != v2(delta1) or R1 == 0:
                                    continue
                                er, e = sod(R1)
                                ed, _ = sod(delta1)
                                verr = v2(er - ed)
                                if verr < 8:
                                    continue
                                n_high += 1
                                for cm in range(0, min(m, 6) + 1):
                                    if (R1 - delta1) % (cm + 1) != 0:
                                        continue
                                    L = (R1 - delta1) // (cm + 1)
                                    mod = abs(a * delta1)
                                    if mod and (F * pack * Vp + L) % mod == 0:
                                        n_sec += 1
                                        high.append(
                                            (m, cm, verr, e, (ci, cj, ck), (cip, cjp, ckp))
                                        )
        print("m", m, "CaseII verr>=8 configs", n_high, "secondary", n_sec)
        sec_ii.extend(high)
    print("ALL secondary high-verr", high)
    return high


def prove_nontop_prime_m():
    """
    For prime m, zero-deep, k<=m-2:
      R ≡ H(d)-H(d') (mod m).
      Highest changed index r: with a≡1 mod m, show H≢H' mod m.
    Full proof for identical-lower highest change; extend to all by induction
    on number of changed digits.
    """
    print("\n=== non-top prime m: H difference ===")
    # Lemma: zero-deep above r (in 1..m-2), A = Horner enter at r satisfies A≢0 mod m
    for m in [5, 7, 11, 13, 17, 19, 23, 29, 31]:
        for r in range(1, m - 1):
            A = 1
            for kk in range(m - 2, r, -1):
                A = (A * (kk + 1) + 1) % m
            assert A % m != 0, (m, r)
    print("A≢0 for all prime m tested / all r")

    # Full H3 non-top exhaustive for prime m<=13: no secondary
    hits = 0
    checked = 0
    for m in [5, 7, 11]:
        a = m + 1
        for cm in range(0, m + 1):
            for i in range(1, m - 2):
                for j in range(i + 1, m - 1):
                    for k in range(j + 1, m - 1):
                        for ci in range(i + 1):
                            for cip in range(i + 1):
                                if ci == cip:
                                    continue
                                for cj in range(j + 1):
                                    for cjp in range(j + 1):
                                        if cj == cjp:
                                            continue
                                        for ck in range(k + 1):
                                            for ckp in range(k + 1):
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
                                                V = (
                                                    U(a, ci, i)
                                                    * U(a, cj, j)
                                                    * U(a, ck, k)
                                                )
                                                Vp = (
                                                    U(a, cip, i)
                                                    * U(a, cjp, j)
                                                    * U(a, ckp, k)
                                                )
                                                if V >= Vp:
                                                    continue
                                                checked += 1
                                                H = H_lower(d, m, a)
                                                Hp = H_lower(dp, m, a)
                                                assert (H - Hp) % m != 0, (
                                                    m,
                                                    i,
                                                    j,
                                                    k,
                                                    d,
                                                    dp,
                                                    H,
                                                    Hp,
                                                )
                                                Q = Q_of(d, m, a)
                                                Qp = Q_of(dp, m, a)
                                                R = Q - Qp - 2 * m * dN
                                                assert R % m == (H - Hp) % m
                                                assert R % m != 0
                                                Pi = (
                                                    U(a, cm, m)
                                                    * math.factorial(m)
                                                    // ((i + 1) * (j + 1) * (k + 1))
                                                )
                                                assert Pi % m == 0
                                                assert R % Pi != 0
    print("prime m<=11 non-top: checked", checked, "all R not div by m; secondary empty")

    # m=13: highest-change analytic path only (A*DeltaU), plus random H3
    import random

    m = 13
    a = m + 1
    random.seed(13)
    bad = 0
    for trial in range(50000):
        i, j, k = sorted(random.sample(range(1, m - 1), 3))
        d = [0] * (m + 1)
        dp = [0] * (m + 1)
        d[m] = dp[m] = random.randint(0, 3)
        for s in (i, j, k):
            d[s] = random.randint(0, s)
            dp[s] = random.randint(0, s)
        if (d[i], d[j], d[k]) == (dp[i], dp[j], dp[k]):
            continue
        if H_lower(d, m, a) % m == H_lower(dp, m, a) % m:
            bad += 1
    print("m=13 random H3 H-collisions mod m:", bad)


def prove_H_diff_analytic():
    """
    Analytic: m prime, zero-deep digits, d!=d' supported in 1..m-2.
    Let r = max {s: d_s != d'_s}. Acc A entering r from above depends only on
    digits > r (same), A≢0. Write
      H = Phi_lower(d; A*U_r+1), H' = Phi_lower(d'; A*U'_r+1).
    If lower digits equal: H-H' = A*(U_r-U'_r)*W with W = weight of lower
    zero-deep Horner chain ≢0 (product structure), U-U'=a*(c-c')≡c-c'≢0.
    If lower digits differ: induct on Hamming weight / position.
    
    Key lemma used below: the map 
      (c_1,...,c_{m-2}) |-> H_lower  (mod m)
    is INJECTIVE for prime m on the zero-deep-allowed alphabet 0..s for each s,
    because it is the standard factoradic-Horner encoding with U_s ≡ c_s+s+1 ≢ 0,
    and the representation is unique (mixed radix with digit c_s < U_s? 
    Digit c_s <= s and U_s = c_s+s+1 > s >= c_s, so 0<=c_s < U_s — YES digit
    admissible for radix U_s).
    
    Uniqueness of positional mixed-radix representation: every integer has unique
    expansion with 0 <= digit_s < radix_s when radices are fixed. Here radices
    DEPEND on digits (U_s = c_s + s + 1), so standard uniqueness does NOT apply
    directly!
    
    Alternative: a≡1 mod m, U_s = c_s + s + 1. Consider generating function.
    Induction from low: the lowest digit c_1: H = ... ends with *U_1+1.
    Actually process from high to low.
    
    Prove by induction downward that if two digit strings differ, H differs mod m.
    Base: only position 1 can change, higher fixed.
    """
    print("\n=== injectivity scan all zero-deep strings mod m (prime, small) ===")
    for m in [5, 7, 11]:
        a = m + 1
        seen = {}
        # enumerate all digit strings on 1..m-2
        # m=11: product (s+1) for s=1..9 = 10! = 3.6e6 OK
        # m=13: 12! too big — skip full for m>11
        dims = list(range(1, m - 1))

        def rec(idx, d):
            if idx == len(dims):
                h = H_lower(d, m, a) % m
                key = h
                t = tuple(d[1 : m - 1])
                if key in seen and seen[key] != t:
                    return (seen[key], t, key)
                seen[key] = t
                return None
            s = dims[idx]
            for c in range(s + 1):
                d[s] = c
                r = rec(idx + 1, d)
                if r is not None:
                    return r
            return None

        d0 = [0] * (m + 1)
        coll = rec(0, d0)
        print(
            "m",
            m,
            "strings",
            len(seen),
            "collision",
            coll,
            "range cover",
            len(seen) == m,
        )


def case_ii_congruence_attempt():
    """
    For secondary hits, compute er-ed mod 256 and find invariant forcing verr<=7.
    """
    print("\n=== Case II verr on ALL secondary m=5..14 ===")
    rows = []
    for m in range(5, 15):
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
                                Ujp = U(a, cjp, j)
                                V = Ui * U(a, cj, j) * U(a, ck, k)
                                Vp = U(a, cip, i) * U(a, cjp, j) * U(a, ckp, k)
                                if V >= Vp or (Vp - V) % a != 0:
                                    continue
                                R1 = Di + Dj * Ui + Di * Ujp - m * mu
                                delta1 = (Vp - V) // a
                                if v2(R1) != v2(delta1):
                                    continue
                                er, e = sod(R1)
                                ed, _ = sod(delta1)
                                verr = v2(er - ed)
                                for cm in range(0, m + 1):
                                    if (R1 - delta1) % (cm + 1) != 0:
                                        continue
                                    L = (R1 - delta1) // (cm + 1)
                                    mod = abs(a * delta1)
                                    if not mod or (F * pack * Vp + L) % mod != 0:
                                        continue
                                    t = (F * pack * Vp + L) // (Vp - V)
                                    rows.append(
                                        (
                                            m,
                                            cm,
                                            verr,
                                            v2(t),
                                            e,
                                            er % 256,
                                            ed % 256,
                                            (er - ed) % 256,
                                        )
                                    )
    print("secondary Case II count", len(rows))
    print("max verr", max(r[2] for r in rows) if rows else None)
    print("max vt", max(r[3] for r in rows) if rows else None)
    for r in sorted(rows, key=lambda x: -x[2])[:15]:
        print(r)


def nontop_composite_spf():
    """For composite m, use smallest prime factor p of m; check H≢H' mod p for non-top."""
    print("\n=== composite m non-top via spf(m) ===")
    hits = 0
    h_collisions = 0
    for m in range(6, 20):
        if all(m % p for p in range(2, int(m ** 0.5) + 1)) and m > 1:
            continue  # prime skip
        # spf
        p = 2
        while m % p:
            p += 1
        a = m + 1
        for cm in [0, 1]:
            for i in range(1, min(4, m - 2)):
                for j in range(i + 1, min(i + 4, m - 1)):
                    for k in range(j + 1, m - 1):
                        for ci in range(min(i, 2) + 1):
                            for cip in range(min(i, 2) + 1):
                                if ci == cip:
                                    continue
                                for cj in range(min(j, 2) + 1):
                                    for cjp in range(min(j, 2) + 1):
                                        if cj == cjp:
                                            continue
                                        for ck in range(min(k, 2) + 1):
                                            for ckp in range(min(k, 2) + 1):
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
                                                V = (
                                                    U(a, ci, i)
                                                    * U(a, cj, j)
                                                    * U(a, ck, k)
                                                )
                                                Vp = (
                                                    U(a, cip, i)
                                                    * U(a, cjp, j)
                                                    * U(a, ckp, k)
                                                )
                                                if V >= Vp:
                                                    continue
                                                H = H_lower(d, m, a)
                                                Hp = H_lower(dp, m, a)
                                                if (H - Hp) % p == 0:
                                                    h_collisions += 1
                                                Q = Q_of(d, m, a)
                                                Qp = Q_of(dp, m, a)
                                                R = Q - Qp - 2 * m * dN
                                                Pi = (
                                                    U(a, cm, m)
                                                    * math.factorial(m)
                                                    // ((i + 1) * (j + 1) * (k + 1))
                                                )
                                                if R % Pi == 0:
                                                    L = R // Pi
                                                    if (dN * Vp + L) % (V - Vp) == 0:
                                                        hits += 1
                                                        print(
                                                            "HIT",
                                                            m,
                                                            p,
                                                            i,
                                                            j,
                                                            k,
                                                            cm,
                                                        )
    print("composite secondary hits", hits, "H collisions mod spf", h_collisions)


if __name__ == "__main__":
    full_case_ii(13, 15)
    prove_nontop_prime_m()
    prove_H_diff_analytic()
    case_ii_congruence_attempt()
    nontop_composite_spf()

"""Why verr>=8 kills secondary: odd-part / 256 divisibility."""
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


def oddpart(n):
    n = abs(int(n))
    while n % 2 == 0 and n:
        n //= 2
    return n


def pack_ok(a, Di, Dj, Dk, m):
    pack = Di + Dj * (m - 2) + Dk * (m - 2) * (m - 1)
    if pack <= 0 or (2 * pack) % a != 0:
        return None
    return pack, 2 * pack // a


def analyze(m_lo=13, m_hi=17):
    print("=== verr>=8 secondary obstruction ===")
    for m in range(m_lo, m_hi + 1):
        i, j, k = m - 3, m - 2, m - 1
        a = m + 1
        F = math.factorial(m - 3)
        n_high = 0
        n_fail_odd = 0
        n_sec = 0
        reasons = []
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
                                Uj = U(a, cj, j)
                                Uk = U(a, ck, k)
                                Uip = U(a, cip, i)
                                Ujp = U(a, cjp, j)
                                Ukp = U(a, ckp, k)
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
                                Diff = er - ed  # = 2^verr * sigma
                                for cm in range(0, min(m, 5) + 1):
                                    if (R1 - delta1) % (cm + 1) != 0:
                                        continue
                                    L = (R1 - delta1) // (cm + 1)
                                    # secondary: a*delta1 | F*pack*Vp + L
                                    mod = abs(a * delta1)
                                    ok = mod and (F * pack * Vp + L) % mod == 0
                                    if ok:
                                        n_sec += 1
                                        continue
                                    # Diagnose via divided form:
                                    # Need a*ed | (F*pack*Vp)/2^e + Diff/(cm+1)
                                    # when the 2^e cancels (both sides have 2^e from delta1 and from L structure)
                                    # More carefully: F pack Vp + L = F pack Vp + 2^e Diff/(cm+1)
                                    # Divis by a*2^e*ed.
                                    num = F * pack * Vp + L
                                    # valuation of num vs e
                                    vn = v2(num) if num else 999
                                    need = v2(a) + e  # ed odd
                                    if vn < need:
                                        n_fail_odd += 1
                                        reasons.append(("v2_num_low", m, e, vn, need, verr))
                                        continue
                                    # after removing 2^e: check odd part a*ed divides
                                    reduced = num >> e
                                    target = oddpart(a) * abs(ed) * (1 << max(0, v2(a)))
                                    # Actually need a*ed divides (num / 2^e) exactly as integers
                                    # num/2^e must be integer divisible by a*ed
                                    if num % (1 << e) != 0:
                                        reasons.append(("num_not_div_2e", m, e, verr))
                                        n_fail_odd += 1
                                        continue
                                    q = num >> e
                                    if q % (a * ed) != 0:
                                        n_fail_odd += 1
                                        # odd obstruction?
                                        oa = oddpart(a)
                                        oq = oddpart(q)
                                        if oq % (oa * abs(ed)) != 0:
                                            reasons.append(
                                                (
                                                    "odd_fail",
                                                    m,
                                                    cm,
                                                    verr,
                                                    e,
                                                    oa,
                                                    abs(ed),
                                                    oq % (oa * abs(ed)),
                                                )
                                            )
                                        else:
                                            reasons.append(
                                                (
                                                    "even_fail",
                                                    m,
                                                    cm,
                                                    verr,
                                                    e,
                                                    v2(q),
                                                    v2(a),
                                                )
                                            )
        print(
            "m",
            m,
            "high",
            n_high,
            "sec",
            n_sec,
            "fail_diagnosed",
            n_fail_odd,
        )
        from collections import Counter

        print("  reasons", Counter(r[0] for r in reasons if r[1] == m))


def closed_form_obstruction():
    """
    Prove: if verr>=8 and m>=13 (v2(F)>=8), then
    F pack Vp + L is divisible by 2^{e+8} but a*2^e*ed requires odd part a*ed,
    and (F pack Vp + L)/2^{e+8} is an integer NOT divisible by oddpart(a)*|ed|
    under UniqueVal size — or find exact congruence.

    From L = 2^e Diff/(cm+1) and Diff ≡ 0 mod 256:
    F pack Vp + L ≡ 0 mod 2^{min(v2(F)+v2(pack Vp), e+8)} 

    Exact identity without secondary:
    Consider (F pack Vp + L)/(2^e) = F/2^e * pack Vp + Diff/(cm+1)
    For this to be divisible by a*ed:
    F/2^e * pack Vp + Diff/(cm+1) ≡ 0 mod (a ed)

    Diff = er-ed ≡ 0 mod 256.
    Mod oddpart(a):
    Since pack = a mu / 2, F/2^e * (a mu / 2) Vp + Diff/(cm+1) ≡ Diff/(cm+1) mod a
    if we clear carefully...

    F pack Vp / 2^e + Diff/(cm+1) = F (a mu / 2) Vp / 2^e + Diff/(cm+1)
    = a * (F mu Vp)/(2^{e+1}) + Diff/(cm+1)

    For a*ed to divide this, since first term is a * (...), need
    a*ed | a*Stuff + Diff/(cm+1)
    iff ed | Stuff + something involving Diff/(cm+1)/gcd(a,...)

    More precisely: want a*ed | a*S + Diff/(cm+1) where S = F mu Vp / 2^{e+1}
    (need 2^{e+1}|F mu Vp for S integer).

    v2(F)>=8, so if e+1 <= 8 + v2(mu)+v2(Vp), S integer typically.

    a*ed | a S + Diff/(cm+1)
    iff there exists integer x: a S + Diff/(cm+1) = x a ed
    iff Diff/(cm+1) = a (x ed - S)
    iff a | Diff/(cm+1)
    iff a (cm+1) | Diff
    iff Um | Diff
    iff Um | (er - ed)

    Since |er-ed| = 2^verr |sigma| and Um = a(cm+1), and er,ed odd with
    verr>=8: Um | 2^verr sigma. If Um odd (a odd, cm+1 odd): Um|sigma, so |sigma|>=Um
    |er-ed| >= 2^verr Um >= 256 Um.

    But |er-ed| <= (|R1|+|delta1|)/2^e.
    Is 256 Um <= (|R1|+|delta1|)/2^e always false for large Um?

    KEY CLAIM (when S integer and working over Z):
    Secondary + Case II => Um | (er - ed).

    Then if verr >= 8 and Um odd: |er-ed| >= 256 |Um_odd_part| wait full Um.
    Combined with size bound on R1, delta1 => contradiction for m>=13.

    When Um even: Um/2^{v2(Um)} | sigma, still |er-ed| >= 2^verr * oddpart(Um).
    """
    print("\n=== test claim: secondary => Um | (er-ed) for Case II ===")
    for m in range(5, 14):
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
                                if v2(R1) != v2(delta1) or R1 == 0:
                                    continue
                                er, e = sod(R1)
                                ed, _ = sod(delta1)
                                Diff = er - ed
                                for cm in range(0, m + 1):
                                    if (R1 - delta1) % (cm + 1) != 0:
                                        continue
                                    L = (R1 - delta1) // (cm + 1)
                                    mod = abs(a * delta1)
                                    if not mod or (F * pack * Vp + L) % mod != 0:
                                        continue
                                    Um = U(a, cm, m)
                                    # Is S = F mu Vp / 2^{e+1} integer?
                                    num2 = F * mu * Vp
                                    S_ok = num2 % (1 << (e + 1)) == 0
                                    divides = Diff % Um == 0
                                    print(
                                        "m",
                                        m,
                                        "cm",
                                        cm,
                                        "e",
                                        e,
                                        "verr",
                                        v2(Diff),
                                        "S_ok",
                                        S_ok,
                                        "Um|Diff",
                                        divides,
                                        "Um",
                                        Um,
                                        "Diff",
                                        Diff,
                                    )


if __name__ == "__main__":
    closed_form_obstruction()
    analyze(13, 16)

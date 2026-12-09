"""Analytic ratio bound for m>=64: prove |R1| < 255|delta1| on Case II verr>=8."""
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


def R1_bound(m):
    """Explicit upper bound on |R1|."""
    a = m + 1
    i, j, k = m - 3, m - 2, m - 1
    Uimax = a * i + i + 1
    Ujmax = a * j + j + 1
    pack_max = i + j * (m - 2) + k * (m - 2) * (m - 1)
    mu_max = (2 * pack_max) // a
    # |R1| <= i + j*Uimax + i*Ujmax + m*mu_max
    return i + j * Uimax + i * Ujmax + m * mu_max


def delta_min_one_change(m):
    """Min |delta1| if exactly one of Di,Dj,Dk is ±1 and others 0 — but pack gate may fail."""
    a = m + 1
    # change only Dk=1, Di=Dj=0: pack = (m-2)(m-1), need a|2pack
    return None


def analyze_cancellation(m):
    """Show |aQ+a2 cub| <= |Lambda|/2 when all |U'| >= m-2 and m>=64, under pack gate,
    OR classify when cancellation happens."""
    a = m + 1
    i, j, k = m - 3, m - 2, m - 1
    # Symbolic: |Q| <= 3 * m * m * Umax = 3 m^2 Umax
    # |aQ| <= a * 3 m^2 Umax
    # |a2 cub| <= a^2 m^3
    # |Lambda| >= ? min when all three Delta nonzero could be small
    Umin = m - 2  # smallest zero-deep-ish U' on top slots: Uip >= i+1 = m-2
    # If at least one |Delta|>=1 and the corresponding product of two U' :
    # |Lambda| >= Umin^2 - 2 * m * Umax^2  (worst cancellation among 3 terms)
    # That's negative — useless.

    # Better theorem: |R1/delta1| = |er/ed| and er ≡ ed (mod 256).
    # |er - ed| >= 256.
    # Suppose |er| >= 255|ed|. Then |ed| <= |er|/255.
    # |Diff| >= 256 and |Diff| <= |er|+|ed| <= |er|(1+1/255)
    # Also |Diff| >= |er|-|ed| >= |er|(254/255)
    # So |er| <= |Diff| * 255/254 <= (|er|+|ed|)*255/254 tautology.

    # Use: delta1 and R1 have explicit relation R1 - delta1 = (cm+1)L
    # Without secondary L free. On Case II, |R1-delta1| = 2^e |Diff| >= 2^e * 256
    # |R1| + |delta1| >= 2^e * 256
    # |er| + |ed| >= 256
    # Want |er| < 255|ed|: equivalent to |er| - 255|ed| < 0
    # If ed and er same sign and er > 0, ed > 0: er < 255 ed
    # From Diff = er - ed = 256 w (w != 0), er = ed + 256 w
    # ed + 256 w < 255 ed => 256 w < 254 ed => ed > (256/254) w
    # If w > 0: need ed large enough — always true if we show ed > (256/254)w?
    # Actually we need to PROVE er < 255 ed, i.e. ed > (256/254)w for w>0.
    # w = Diff/256 = (er-ed)/256. Circular.

    # er = ed + 256w. Ratio |er/ed| = |1 + 256w/ed|.
    # |1 + 256w/ed| < 255 iff for w>0, ed>0: 1+256w/ed < 255 => ed > 256w/254
    # But Diff=256w so |w|=|Diff|/256 >= 1. Need ed > 256/254 * |w| = |Diff|/254
    # Since |ed| = |delta1|/2^e and |Diff|=|er-ed|,
    # ed > |er-ed|/254
    # 254 ed > |er - ed|
    # Cases: er >= ed: 254 ed > er - ed => er < 255 ed (goal!)
    # er < ed: 254 ed > ed - er => er > ed - 254 ed = -253 ed always if er > -253 ed

    # WAIT: the inequality ed > |Diff|/254 is EQUIVALENT to the goal when er>=ed.
    # So that doesn't help.

    # Must bound |w|/|ed| = |Diff|/(256|ed|) = |er/ed - 1|/256 < (255-1)/256 = 254/256 from goal.
    # Need UniqueVal bound on |Diff|/|ed|.

    # |Diff| = |R1 - delta1|/2^e = |(cm+1)L|/2^e
    # Without L bound from secondary...

    # On Case II verr>=8 WITHOUT assuming secondary, ratio can be large (corners had verr high without secondary).
    # Ratio lemma is only needed ON secondary locus!
    # Secondary: Um|Diff and ed|(S+q) with S = F mu Vp / 2^{e+1} huge.

    # Under SECONDARY for m>=64: |S| >= F / 2^{e+1} * 1 * Vp_min
    # F = (m-3)! enormous. S+q = t ed => |t ed| ≈ |S| => |ed| >= 1, |t| huge.
    # Also q = Diff/Um, |q| = |Diff|/Um <= (|er|+|ed|)/1
    # From S ≡ -q mod ed, |S + q| divisible by |ed|.
    # |S| >> |ed|, so t = (S+q)/ed ≈ S/ed.

    # For F-smooth kill we need ratio < 255 under secondary.
    # Under secondary with Um|Diff: Diff = q Um, |er - ed| = |q| Um
    # er = ed + q Um (sign).
    # |er/ed| = |1 + q Um/ed|
    # For F-smooth, q = ell ed, so |er/ed| = |1+ell Um| >= 255.
    # To kill F-smooth we show secondary+F-smooth impossible for m>=64 by SIZE:
    # |1+ell Um| >= 255 => |R1| = 2^e |er| >= 255 * 2^e |ed| = 255 |delta1|
    # |delta1| = |V'-V|/a <= 2 Umax^3 / a
    # |R1| <= Rbound
    # So need Rbound < 255 * min|delta1| on secondary F-smooth locus,
    # OR: |er| = |ed|*|1+ell Um| >= 255 |ed| => |V'-V| = a|delta1| = a 2^e |ed|
    # |R1| >= 255 a 2^e |ed| / something wait.

    # SIZE KILL for F-smooth + secondary + m>=64:
    # er = ed(1+ell Um) with |1+ell Um| >= 255
    # |R1| >= 255 |delta1|
    # But |delta1| >= 1, |R1| <= Rbound(m). For large m Rbound > 255. Not enough.
    #
    # |delta1| = |V'-V|/a. From er/ed = R1/delta1 = 1+ell Um,
    # R1 = (1+ell Um) delta1
    # |1+ell Um| >= 255, |delta1| = |V'-V|/a
    # |R1| = |1+ell Um| |V'-V|/a >= 255 |V'-V|/a
    # Compare to Rbound: need 255 |V'-V|/a <= Rbound for possibility.
    # |V'-V| <= Rbound * a / 255
    # For m>=64, Rbound ~ 5m^3, a=m+1, |V'-V| <= 5m^3 (m+1)/255 ≈ m^4/50
    # But V and V' are products of 3 U's each ~ m^6, difference when digits far is ~m^6.
    # When |V'-V| is forced large by UniqueVal distance vs when close.

    # From R1 = (1+ell Um) delta1 exactly under F-smooth secondary:
    # Di + Dj Ui + Di Ujp - m mu = (1+ell Um)/a * (V' - V)  ... delta1=(V'-V)/a
    # a R1 = (1+ell Um) (V'-V)
    # |V'-V| = a |R1| / |1+ell Um| <= a Rbound / 255
    #
    # Lower bound |V'-V| on reversing with pack>0:
    # Use that pack >= 1 and related to digit diffs.

    print("R1_bound", m, R1_bound(m))
    print("255*1", 255)
    print("a*Rbound/255", a_of(m) * R1_bound(m) / 255.0)


def a_of(m):
    return m + 1


def sample_m64():
    print("=== sample Case II verr>=8 ratios m=64..72 (corners) ===")
    for m in range(64, 73):
        i, j, k = m - 3, m - 2, m - 1
        a = m + 1
        max_r = 0.0
        n = 0
        n_ge255 = 0
        # corners of digits only
        for Di in [-i, -1, 1, i]:
            for Dj in [-j, -1, 1, j]:
                for Dk in [-k, -1, 1, k]:
                    po = pack_ok(a, Di, Dj, Dk, m)
                    if po is None:
                        continue
                    pack, mu = po
                    for cip in [0, i // 2, i]:
                        ci = cip + Di
                        if not (0 <= ci <= i):
                            continue
                        for cjp in [0, j // 2, j]:
                            cj = cjp + Dj
                            if not (0 <= cj <= j):
                                continue
                            for ckp in [0, k // 2, k]:
                                ck = ckp + Dk
                                if not (0 <= ck <= k):
                                    continue
                                Ui = U(a, ci, i)
                                Ujp = U(a, cjp, j)
                                V = Ui * U(a, cj, j) * U(a, ck, k)
                                Vp = U(a, cip, i) * U(a, cjp, j) * U(a, ckp, k)
                                if V >= Vp or (Vp - V) % a:
                                    continue
                                R1 = Di + Dj * Ui + Di * Ujp - m * mu
                                delta1 = (Vp - V) // a
                                if v2(R1) != v2(delta1) or R1 == 0:
                                    continue
                                er, e = sod(R1)
                                ed, _ = sod(delta1)
                                if v2(er - ed) < 8:
                                    continue
                                n += 1
                                r = abs(R1) / float(abs(delta1))
                                max_r = max(max_r, r)
                                if r >= 255:
                                    n_ge255 += 1
        print(
            "m",
            m,
            "n",
            n,
            "max_r",
            max_r,
            "ge255",
            n_ge255,
            "Rbound",
            R1_bound(m),
        )


def prove_secondary_ratio_m64():
    """
    Under SECONDARY + Case II + verr>=8 + m>=64:
    S = F mu Vp / 2^{e+1}, |F| = (m-3)! 
    ed | (S+q), so |S+q| >= |ed| if S+q != 0.
    |q| = |Diff|/Um <= (|er|+|ed|)/1 = (|R1|+|delta1|)/2^e
    
    Key: |S| >= (m-3)! / 2^{e+1} * |mu| * |Vp| 
    Actually mu could be small.
    
    From t = (S+q)/ed and t = (F pack Vp + L)/(a delta1)
    
    Direct: |R1| < 255|delta1| under secondary for m>=64 by:
    Assume not: |R1| >= 255|delta1|.
    Then |er| >= 255|ed|.
    Diff = er - ed, |Diff| >= |er|-|ed| >= 254|ed|.
    Um|Diff so |Diff| >= |Um| (min), actually |Diff| >= 256 * oddpart stuff.
    
    Since Um|Diff and |Diff|>=254|ed|, OK.
    
    Secondary: S+q = t ed.
    |S| = |t ed - q| >= |t| |ed| - |q|.
    
    Use F divisible by all primes <= m-3, and ed has either:
    (F-smooth) killed by ratio>=255 contradiction IF we prove ratio<255 another way
    (non-smooth) killed separately
    
    ALTERNATIVE F-smooth kill without ratio for m>=64:
    er = ed(1+ell Um), |1+ell Um|>=255
    a R1 = (1+ell Um)(V'-V)
    V'-V = a R1 / (1+ell Um)
    |V'-V| <= a Rbound / 255
    
    Now V' - V as polynomial: for pack-gated reversing with m>=64,
    show |V'-V| > a Rbound / 255.
    
    |V'-V| >= ? 
    Expanding |Lin|*a roughly |Lambda|*a... |V'-V| = |a delta1| = a|delta1|.
    
    Minimum |V'-V| over reversing pack-gated pairs for m>=64.
    """
    for m in [64, 80, 100]:
        a = m + 1
        Rb = R1_bound(m)
        thresh = a * Rb / 255.0
        print(
            "m",
            m,
            "Rbound",
            Rb,
            "max |V'-V| for F-smooth secondary",
            thresh,
            "Umin^3",
            (m - 2) ** 3,
            "a*(m-2)*(m-1)",
            a * (m - 2) * (m - 1),
        )
        # If min |V'-V| on locus > thresh, F-smooth secondary impossible
        # min single Dk change with Di=Dj=0: need pack gate
        # pack = Dk(m-2)(m-1); a|2 Dk (m-2)(m-1)
        # |V'-V| = Ui Uj a |Dk| >= (i+1)(j+1)a when Dk=±1, ci=cip=0 etc
        min_one = (m - 2) * (m - 1) * a  # Ui>=m-2? i+1=m-2, j+1=m-1, |dUk|=a
        print("  min one-digit Dk change |V'-V|", min_one, ">", thresh, min_one > thresh)


if __name__ == "__main__":
    sample_m64()
    print()
    prove_secondary_ratio_m64()

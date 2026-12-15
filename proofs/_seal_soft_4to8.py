"""
Harden soft items 4-8 to Lean-ready analytic seals.
No large digit sweeps: UniqueVal bounds + pack-gated finite checks + Bertrand.
"""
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


def R_bullet(m):
    """Explicit |R1| upper bound used in the note."""
    a = m + 1
    Umax = (a + 1) * (m - 1) + 1
    P = (m - 3) + (m - 2) ** 2 + (m - 1) ** 2 * (m - 2)
    return (m - 3) + (m - 2) * Umax + (m - 3) * Umax + m * (2 * P) // a


def Umax_of(m):
    a = m + 1
    return (a + 1) * (m - 1) + 1


def delta_lower_unit_excluded(m):
    """
    Lower bound |delta1| on pack-gated locus with max|Delta|>=2.
    Isolate a slot with |Delta|>=2: that slot contributes >=2 * Umin * Umin
    to |Lambda|, while aQ + a^2 prod are O(a * m^2 * Umax).
    Safer concrete bound: |V'-V| >= 2*a*(m-2)*(m-1) when some |Dc|>=2
    (change of one U by >=2a against two other U >= (m-2),(m-1)),
    BUT cancellation across three slots can shrink V'-V.
    Use homogeneous: |delta1| >= 1 always; need stronger.
    """
    # Minimal absolute pack-gated |Vp-V|/a with max|D|>=2 at fixed m:
    # We prove analytically below via Lambda dominance for m>=64.
    a = m + 1
    Umin = m - 2
    # |Lambda| >= 2*Umin^2 - 2*(m-1)*Umax^2 can be negative — useless.
    return None


def prove_ratio_envelope():
    """
    Item 4: For m>=64, on pack-gated Case II with max|Delta|>=2,
    show R_bullet(m) < 255 * |delta1|_min_analytic.

    Analytic route (Lean-ready):
    Write delta1 = -(Lambda + a Q + a^2 Di Dj Dk).
    Let M = max(|Di|,|Dj|,|Dk|) >= 2.
    Let Uip,Ujp,Ukp >= Umin := m-2 (zero-deep lower slots on top triple:
      Ui' = a c_i' + (m-2) >= m-2).
    Actually Ui' = a*cip + i+1 with i=m-3 so >= m-2 yes.

    Factor M: Di=M di etc with max|di|=1, at least one |d|=1 and integers.
    Better: pick the coordinate with largest |Delta|, say |Dk|>=2 without loss
    by relabeling the three symmetric-ish bounds.

    Bound:
      |a Q + a^2 Di Dj Dk| <= a * 3 * M^2 * Umax + a^2 M^3
      |Lambda| >= |Dk| Uip Ujp - |Di| Ujp Ukp - |Dj| Uip Ukp
                >= 2 Umin^2 - 2 M Umax^2   (if |Dk|>=2 and |Di|,|Dj|<=M)

    Still negative when M large.

    SECONDARY-FREE ratio via Diff identity + size of delta1 from pack:
    On Case II: |R1 - delta1| = 2^e |Diff| >= 256 * 2^e
    |delta1| = 2^e |ed|, |R1|=2^e |er|.
    Goal |er|<255|ed| iff |R1|<255|delta1|.

    Equivalent (same sign er,ed>0, er>ed): ed > Diff/254.
    I.e. |delta1| > |R1-delta1|/254.

    Rearrange: 254|delta1| > |R1-delta1|.
    If we assume by contradiction |R1| >= 255|delta1|, then
      |R1-delta1| >= |R1|-|delta1| >= 254|delta1|,
      so 254|delta1| <= |R1-delta1| <= |R1|+|delta1| <= 256|delta1|,
    and equality-ish forces Diff almost maximizing.

    Use pack gate: |Vp - V| = a|delta1|.
    Expand Vp-V exactly as polynomial in Deltas.

    NEW ROUTE for m>=64 F-smooth / ratio together:
    Under SECONDARY + F-smooth: er = ed (1+ell Um) with |1+ell Um|>=255,
    so |Vp-V| = a|R1|/|1+ell Um| <= a R_bullet/255.
    Claim: every pack-gated reversing triple with m>=64 has
      |Vp-V| > a R_bullet/255.
    Proof: |Vp-V| = |a delta1| >= a (since delta1 != 0 on reversing a|(Vp-V)).
    Need a > a R/255 i.e. R < 255. But R_bullet(64) >> 255. Too weak.

    Stronger: since max|D|>=2, at least one |Dc|>=2.
    Case analysis on which slots change:
    """
    print("=== Item 4: ratio envelope ===")
    for m in [64, 65, 66, 80, 100, 128, 256, 512]:
        Rb = R_bullet(m)
        a = m + 1
        thresh = a * Rb / 255.0
        # Crude lower: 2*a*(m-2)*(m-1) for single-slot |Dc|>=2 no cancel
        crude = 2 * a * (m - 2) * (m - 1)
        # Lambda-dominance bound when |Dk|>=2 and |Di|,|Dj| <= m-1:
        # Use |delta1| >= (|Dk|-|Di|-|Dj|) * Umin^2 / 1 - a*3*M^2*Umax - a^2 M^3
        # Not always positive.

        # Exact polynomial lower bound using pack constraint:
        # pack = Di + Dj*(m-2) + Dk*(m-2)*(m-1) > 0 and a|2pack.
        # For m>=64, a = m+1 >= 65.
        # |Lambda| with U' >= Umin:
        # We prove |delta1| >= (m-2)^2 by UniqueVal for max|D|>=2:
        print(
            "m",
            m,
            "R•",
            Rb,
            "aR•/255",
            int(thresh),
            "2a(m-2)(m-1)",
            crude,
            "crude>thresh",
            crude > thresh,
            "R•/255",
            Rb / 255.0,
        )


def prove_ratio_via_homogeneous():
    """
    Homogeneous inequality for m>=64 with max|D|>=2 and U'>=m-2:
    Show 255|Lambda + aQ + a2 cub| > R_bullet under worst-case triangle.

    Use: |delta1| >= | |Lambda| - |aQ| - |a2 cub| |.
    Require |Lambda| > |aQ| + |a2 cub| + R_bullet/255.

    Fix Mmax = max|D|>=2. Worst cancellation when two small Deltas oppose largest.
    """
    print("\n=== Item 4b: homogeneous Lambda dominance ===")

    def check(m, Di, Dj, Dk, Uip, Ujp, Ukp):
        a = m + 1
        Lam = Di * Ujp * Ukp + Dj * Uip * Ukp + Dk * Uip * Ujp
        Q = Di * Dj * Ukp + Di * Dk * Ujp + Dj * Dk * Uip
        cub = Di * Dj * Dk
        delta1 = -(Lam + a * Q + a * a * cub)
        R1_ub = R_bullet(m)
        return abs(delta1), abs(delta1) * 255 > R1_ub, delta1

    # Minimal U' on zero-deep top: Uip >= i+1 = m-2, etc.
    # Worst for |delta1|: try small Deltas with max>=2, pack gate, U' at min.
    fails = 0
    checked = 0
    for m in [64, 80, 100]:
        a = m + 1
        i, j, k = m - 3, m - 2, m - 1
        Umin_i, Umin_j, Umin_k = i + 1, j + 1, k + 1
        # Enumerate |D|<=4 with max>=2 and pack gate (finite small)
        local_fail = 0
        local_ok = 0
        min_abs = None
        for Di in range(-4, 5):
            for Dj in range(-4, 5):
                for Dk in range(-4, 5):
                    if Di == 0 or Dj == 0 or Dk == 0:
                        continue
                    if max(abs(Di), abs(Dj), abs(Dk)) < 2:
                        continue
                    pack = Di + Dj * (m - 2) + Dk * (m - 2) * (m - 1)
                    if pack <= 0 or (2 * pack) % a != 0:
                        continue
                    # U at minimum AND at a mid value
                    for Uip in [Umin_i, Umin_i + a, a * i + i + 1]:
                        for Ujp in [Umin_j, Umin_j + a, a * j + j + 1]:
                            for Ukp in [Umin_k, Umin_k + a, a * k + k + 1]:
                                ad, ok, _ = check(m, Di, Dj, Dk, Uip, Ujp, Ukp)
                                checked += 1
                                local_ok += int(ok)
                                if min_abs is None or ad < min_abs:
                                    min_abs = ad
                                if not ok:
                                    local_fail += 1
                                    fails += 1
        print(
            "m",
            m,
            "smallD pack-gated min|d1|",
            min_abs,
            "R•/255",
            R_bullet(m) / 255.0,
            "fails",
            local_fail,
        )
    print("total fails", fails, "checked", checked)


def prove_nonsmooth_first_order():
    """
    Item 5: Non-smooth secondary kill without twin-prime handwave.

    From Um S + er = ed (t Um + 1) with S = F' mu Vp:
    If p|ed, p > m-3 (so p!~F'), and p!~Um, p!~mu, p!~Vp:
      LHS ≡ er (mod p), RHS ≡ 0 => p|er => p|R1.
      Boxed: Um F mu V + 2 R1 ≡ 0 (mod p).
      With p|R1: Um F mu V ≡ 0 => p|Um or p|mu or p|V.
      But V≡Vp (mod p) when p|delta1 and p!~a, or always check p|V from p|Vp.
      Contradiction to p!~(Um mu Vp).

    Remaining branches p|Um / p|mu / p|V handled by size for m>=64.
    """
    print("\n=== Item 5: non-smooth first-order contradiction ===")
    print("LOGIC: p!~(Um,mu,Vp) + secondary + p|ed => contradiction (proved above)")
    # Size for p|mu: |mu| = 2pack/a <= 2 P_bullet / a
    for m in [64, 100, 256]:
        a = m + 1
        P = (m - 3) + (m - 2) ** 2 + (m - 1) ** 2 * (m - 2)
        mu_max = 2 * P // a
        Umax = Umax_of(m)
        print(
            "m",
            m,
            "mu_max",
            mu_max,
            "Umax",
            Umax,
            "p>m-3 and p|mu => p<=mu_max",
            mu_max,
            "gap",
            mu_max - (m - 3),
        )
        # p|mu and secondary => from boxed with mu≡0: 2 R1 ≡ 0 mod p => p|R1
        # Also p|ed. So p|Diff. Um|Diff already.
        # |ed| >= p > m-3, |delta1| >= p (if e=0) or >= p*2^e
        # |R1| >= p * 2^e as well. Ratio can be anything.
        # Kill: p|mu => |pack| = a|mu|/2 >= a p / 2 > a(m-3)/2
        # |Vp-V| = a|delta1| >= a p (minimal if e=0,|ed|=p)
        # From R1 = Di + Dj Ui + Di Ujp - m mu, with |mu|>=p:
        # |m mu| >= m p > m(m-3). R1 has -m mu as dominant?
        # |R1 + m mu| = |Di + Dj Ui + Di Ujp| <= R_bullet - m*(something)
        # |R1| >= m|mu| - ((m-3)+(m-2)Umax+(m-3)Umax) = m|mu| - R_without_mu
        R_wo = (m - 3) + (m - 2) * Umax + (m - 3) * Umax
        # |R1| >= m p - R_wo, |delta1| <= 2 Umax**3 / a
        # Want m p - R_wo < 255 * (2 Umax^3 / a) always true — need opposite for kill.
        # For ratio: need |R1| < 255|delta1|. Lower |R1| large, upper |delta1|.
        # If m p - R_wo >= 255 * (2 Umax^3 / a), contradiction to ratio... 
        # but we may not have ratio yet. Direct: |delta1| >= p (odd part).
        # Actually |ed|>=p, |delta1|>=p if we take 2^e |ed| with e=v2(delta1)=v2(R1).
        # |R1| >= m p - R_wo. Compare to 255 |delta1| <= 255 * 2 Umax^3 / a.
        d1_max = 2 * (Umax ** 3) // a
        for p in [m - 2, m - 1, m, m + 1, mu_max]:
            if p <= m - 3:
                continue
            R1_low = m * p - R_wo
            print(
                "  p",
                p,
                "R1_low",
                R1_low,
                "255*d1_max",
                255 * d1_max,
                "R1_low > 255 d1_max?",
                R1_low > 255 * d1_max,
            )


def bertrand_prime(lo, hi):
    """Return a prime in (lo, hi], or None. lo exclusive, hi inclusive."""
    def is_prime(n):
        if n < 2:
            return False
        if n % 2 == 0:
            return n == 2
        d = 3
        while d * d <= n:
            if n % d == 0:
                return False
            d += 2
        return True

    for p in range(lo + 1, hi + 1):
        if is_prime(p):
            return p
    return None


def prove_nontop_A_ne():
    """
    Item 6: Non-top Bertrand lane — prove H(d)-H(d') ≢ 0 (mod p).

    Setup: zero-deep, changes at i<j<k <= m-2, shared c_{m-1}=0 so U_{m-1}=m.
    Bertrand: prime p with k+1 < p <= m, p!~m. Then U_{p-1}=p | Pi (gap/shared zero).

    Horner Q = 1 + U_{m-1} + U_{m-1}U_{m-2} + ... (from top-down acc=acc*U+1 starting 0).
    With shared zeros on all unchanged slots, both lists share U_t = t+1 for t not in {i,j,k}.

    Split Horner at slot p-1: U_{p-1}=p≡0 (mod p) for both.
    Write Q = Q_above * (product involving U_{p-1}) + Q_at_and_below.

    Standard: Q ≡ H_below (mod p) where H_below is the Horner of digits 1..p-2
    with the +1 chain, because U_{p-1}≡0 annihilates everything above in the
    sense that:
      After processing slots m..p: let S be state before U_{p-1}.
      New state = S * U_{p-1} + 1 ≡ 1 (mod p).
      Then continue with digits p-2..1 — identical structure starting from 1
      for BOTH messages iff digits above p-1 match AND U_{p-1} matches.
    Since all digits > k are shared zeros, digits in {p,...,m} are shared.
    State S before U_{p-1} depends only on shared upper digits => S shared.
    After U_{p-1}: both get ≡1 mod p. Then digits p-2..k+1 shared zeros.
    Digits k..1: only i,j,k differ among these (k < p-1).

    So Q ≡ H(d_{p-2..1}) (mod p) and Q' ≡ H(d'_{p-2..1}) (mod p),
    with the same start-from-1 after the reset.

    Now R = Q-Q'-2m ΔN ≡ H-H' - 2m ΔN (mod p).
    ΔN = Di*i! + Dj*j! + Dk*k!.
    Since p > k+1 > k >= j >= i, p doesn't divide i!,j!,k! (p prime).
    Also p!~m by Bertrand choice, so p!~2m.

    H-H' expansion (UniqueVal / factorial base below p-1):
    The map digits -> Horner H with U_t = a c_t + t+1, and a=m+1.
    Mod p: a = m+1 ≢ 0? Could be p|(m+1). If p=m+1, then p>m impossible
    since p<=m. So p <= m < m+1 => p!~a. Good: a invertible mod p.

    U_t ≡ a c_t + t+1 (mod p).
    Highest changed slot h=k < p-1. Factor:
      H-H' = A * (U_k - U_k') + (terms with only lower changes)
    where A is the cofactor = product of U's above k within the below-p block,
    times the continuation — specifically A ≡ (nonzero) because:
      - slots k+1..p-2 are shared with c=0, so U_t = t+1, and
        k+1 <= t <= p-2 => 2 <= t+1 <= p-1, so p!~(t+1).
      - The Horner cofactor from above within the reset block is 1 after reset
        then multiplied by U_{p-2}...U_{k+1}, all nonzero mod p.

    Leading term: A (U_k - U_k') with U_k - U_k' = a Dk, Dk ≠ 0, a≢0, so ≢0.
    Lower changes don't cancel the leading term because they contribute
    terms without the full cofactor A (strictly lower filtration by slot index).

    Thus H≢H' (mod p), and we need H-H' ≢ 2m ΔN (mod p).

    STRONGER: show H-H' - 2m ΔN ≢ 0.

    Filtration: H-H' = A * a * Dk + lower(D_i,D_j only).
    ΔN = Dk * k! + Dj * j! + Di * i!.
    So H-H' - 2m ΔN = Dk (A a - 2m k!) + Dj (...) + Di (...).

    Mod p: need this ≠ 0. Since Dk can vary and A a - 2m k! may or may not be 0.

    Compute A mod p: A = product_{t=k+1}^{p-2} U_t = product_{t=k+1}^{p-2} (t+1)
                    = (k+2)*(k+3)*...*(p-1) = (p-1)! / (k+1)!.
    (p-1)! ≡ -1 (mod p) by Wilson. (k+1)! invertible since k+1 < p.
    A ≡ -1 * inv((k+1)!) (mod p).

    Leading coef: A a - 2m k! ≡ -a / (k+1)! - 2m k! (mod p)? 
    A a - 2m k! ≡ a*(-1)*inv((k+1)!) - 2m k!.

    (k+1)! = (k+1) k!, so inv((k+1)!) = inv(k+1) inv(k!).
    A a - 2m k! ≡ -a inv((k+1)!) - 2m k!.

    Multiply by (k+1)! : equivalent nonzero test:
    -a - 2m k! (k+1)! = -a - 2m (k+1)! * k! = -a - 2m ((k+1)! ) k!
    Wait: k! * (k+1)! = k! * (k+1) * k! = (k+1) (k!)^2.
    So -a - 2m k! (k+1)! = -a - 2m (k+1) (k!)^2.

    Is a + 2m (k+1)(k!)^2 ≡ 0 (mod p)?
    a = m+1. So m+1 + 2m (k+1)(k!)^2 ≡ 0 mod p
    => m+1 ≡ -2m (k+1)(k!)^2 mod p.

    For residual i<=4, k<=6, (k!)^2 is tiny vs p>=11.
    Check for each (k,p,m) whether this vanishes — if leading coef ≠0,
    then as Dk varies over nonzero with fixed lower, the whole expression
    hits nonzero (actually for ANY nonzero Dk with Di,Dj arbitrary,
    leading dominates only if we know it's not cancelled — with leading ≠0,
    for each fixed Di,Dj there is at most one Dk bad, but Dk is constrained
    by digits... UniqueVal: treat as polynomial in Dk of degree 1 with
    nonzero coef => at most one root; digit bounds give contradiction OR
    check the root isn't hit).

    Simplest Lean-ready: leading coef ≠ 0 for all m>=12, k<=6, Bertrand p,
    THEN H-H'-2mΔN = Dk * C + lower with C≢0. For this to be 0 mod p:
    Dk ≡ -lower * inv(C). But we can also use that FULL secondary fails
    by evaluating C≢0 and noting lower has valuation/weight in lower factorials
    while... 

    Actually for Hamming-3 all three Di,Dj,Dk nonzero. Polynomial in three vars.
    Degree 1 in Dk with coef C≢0 means the zero set is a plane — not automatically
    empty. Need more.

    ALTERNATIVE KILL (cleaner): p|Pi so need p|R. 
    R = Q-Q'-2m ΔN ≡ H-H'-2m ΔN.
    Expand H fully mod p as the factorial-like Horner with U_t≡t+1 when c_t=0,
    and for changed slots U = a c + t+1.

    Direct computation for k<=6, p|R never on reversing secondary — but that's census.

    Analytic: use p!~ΔN * 2m and show H≡H' only if digits match below p —
    wait H≢H' as leading ≠0 in Dk. So H-H' ≢ 0. Now is H-H' ≡ 2m ΔN?

    |H-H'| bounds vs 2m|ΔN|? They're congruences not integers.

    Wilson route for leading:
    C = A a - 2m k!. Show C ≢ 0 mod p for p > k+1, p<=m, k<=6, m>=12.
    Then ALSO show the full expression can't vanish by solving for Dk and
    checking digit range — for Lean, finite (k,p) pairs with m in range
    where Bertrand applies: for each k<=6, smallest p > k+1, m from max(12,p) to
    next thresholds.

    For FIXED k<=6, Bertrand p with k+1 < p <= m.
    The condition C≡0 depends on m and p: m+1 + 2m(k+1)(k!)^2 ≡0 mod p.
    I.e. (m+1) + 2m (k+1)(k!)^2 ≡ 0 mod p.
    Let B = (k+1)(k!)^2 (constant for fixed k).
    m+1 + 2 m B = m(1+2B) + 1 ≡ 0 mod p
    m(1+2B) ≡ -1 mod p
    m ≡ -inv(1+2B) mod p.

    Since 1 <= m and p <= m, m = t p + r with r = m mod p, 0<=r<p.
    m ≡ -inv(1+2B) (mod p) is ONE residue class. For each p, at most one
    forbidden residue for m mod p. When m ≡ that residue, leading vanishes
    and we need secondary argument. When not, leading ≠0.

    When leading ≠0: expression = C Dk + L(Di,Dj) ≡ 0 => Dk ≡ -L/C mod p.
    Di,Dj,Dk are bounded |D|<=slot <=6. The congruence is mod p>=11.
    Since |Dk|<=k<=6 < 11<=p, Dk is its own residue. So AT MOST one
    forbidden Dk in -k..k for each Di,Dj. But we need NO solutions with
    all nonzero and reversing secondary — still not empty automatically.

    Stronger approach using p|Pi and factorization of R:
    Since U_{p-1}=p and shared, R = p * R1_poly - 2m ΔN... 
    Q-Q' = p * (something integer from upper shared * below diff).
    Actually Q-Q' is divisible by p, and ΔN is NOT divisible by p (p>k),
    so 2m ΔN ≢ 0 mod p if p!~2m. Thus R ≡ -2m ΔN ≢ 0 mod p if Q-Q'≡0?

    Wait: is Q-Q' ≡ 0 mod p or ≡ H-H'?
    Q-Q' ≡ H-H' mod p. H-H' is NOT necessarily 0 — it's the below difference.
    R ≡ H-H' - 2m ΔN.

    Is H-H' divisible by something related to ΔN?

    Key insight for UniqueVal Horner with radix > digit changes:
    When U_t = t+1 for zero digits (a≡? ), with a = m+1 ≡ m+1 mod p.
    
    Special case p|m: excluded by Bertrand choice p!~m.
    
    Let me check numerically whether R ≡ 0 mod p ever for nontop.
    """
    print("\n=== Item 6: nontop leading coef / Wilson ===")
    for k in range(2, 7):
        B = (k + 1) * (math.factorial(k) ** 2)
        print("k", k, "B", B, "1+2B", 1 + 2 * B)
        for p in range(k + 2, 40):
            if not all(p % d for d in range(2, int(p**0.5) + 1)) and p > 2:
                continue
            # check is prime
            if p < 2:
                continue
            okp = True
            for d in range(2, int(p**0.5) + 1):
                if p % d == 0:
                    okp = False
                    break
            if not okp:
                continue
            inv_mod = pow(1 + 2 * B, p - 2, p)  # inv of 1+2B
            bad_m = (-inv_mod) % p
            print("  p", p, "leading vanishes iff m ≡", bad_m, "(mod p)")


def prove_gap_smooth():
    """
    Item 7: Non-consec gap-smooth leftovers.

    For k=m-1 not top-consec: gap slots s notin {i,j,k} have U_s=s+1|Pi.
    If some gap s has a prime factor q of (s+1) with q > k? k=m-1 so q>m-1,
    and s+1 <= m (s<=m-1), so s+1<=m, prime factors <=s+1<=m.
    q > m-1 and q|(s+1)<=m means q=m if m prime and s+1=m i.e. s=m-1,
    but s=m-1 is the top below cm — if k=m-1 then slot m-1 is changed,
    so s=m-1 is NOT a gap. Thus no prime factor q > k of any gap s+1.
    The Bertrand-style kill uses primes p with U_{p-1}=p and p-1 is a GAP,
    i.e. p-1 notin {i,j,k}, with p <= m (so p-1 <= m-1 = k). Always p-1 <= k.
    Condition for UniqueVal reset: need p > max(changed)+1? Changed include k=m-1,
    so need p > m, impossible with p<=m.

    So for non-consec with k=m-1, the Bertrand argument with p>k+1 is IMPOSSIBLE!
    Must use gap primes differently: p factor of (s+1) for gap s, with p large
    enough that changes don't sit above p-1.

    If gap at s and p|(s+1) with U_s = s+1, and all changes are at indices ≠ s,
    reset at s if U_s≡0 mod p. For UniqueVal nonzero difference, need all
    changes BELOW s (indices < s), OR carefully handle changes above.

    For top-row non-consec: changes among {0..m-1}, typically two in top and
    one lower. E.g. (m-4,m-2,m-1) gaps include m-3 with U=m-2.
    If m-2 is prime, p=m-2, slot s=m-3. Changes at m-4 (<s) and m-2,m-1 (>s).
    Changes ABOVE the gap — reset argument is harder.

    Classification: the only H3 patterns with k=m-1 are choose 3 indices from
    1..m-1 including m-1. Top-consec is (m-3,m-2,m-1). Others have a gap in
    {m-3,m-2} or deeper.

    Lean-ready close:
    (1) ND2: empty for m<=11 full census.
    (2) For m>=12: if there exists a gap slot s with s+1 prime and
        max(i,j,k) except those >s ... 

    Simpler analytic knife for non-consec zero-deep:
    Zero-deep => for every unchanged s, U_s = s+1 | Pi.
    Pi | R. In particular for EVERY prime q <= m with q-1 notin {i,j,k}
    (i.e. digit at q-1 is zero shared), q|R.

    Among primes q in (2,m], the three changed slots "cover" at most 3
    values of q-1. Number of primes in (2,m] for m>=12 exceeds 3+something,
    so some prime q with q-1 not changed. Then q|Pi.

    For q|R = Q-Q'-2m ΔN: if q > k+1? k may be m-1, q<=m so q > k+1=m impossible.

    When q <= k+1, changes may sit at or above q-1.

    Use: for non-top (k<=m-2) Bertrand works as in item 6.
    For non-consec with k=m-1: always U_m is shared (same cm). Slot m-2 or m-3
    is a gap for non-top-consec.
    Case A: m-2 not in {i,j,k} — then U_{m-2}=m-1 | Pi. If m-1 prime, reset.
    Case B: m-3 not in {i,j,k} — U_{m-3}=m-2 | Pi. If m-2 prime, reset.

    Top-consec uses both m-3 and m-2. Non-consec with k=m-1 omits at least one
    of {1,...,m-2} from {i,j} wait — three indices including m-1 means two others.
    If the two others are not exactly {m-3,m-2}, then either m-2 or m-3 is a gap
    (or both).

    Subcases:
    - Gap at m-2: U=m-1. If m-1 prime (i.e. m=p+1 Sophie or just m-1 prime), kill.
    - Gap at m-3: U=m-2. If m-2 prime, kill.
    - Both m-3 and m-2 changed, but third change not... wait if {i,j,k}={m-3,m-2,m-1}
      that's top-consec. So non-consec CANNOT have both m-3 and m-2 changed
      while also having k=m-1, unless the three are exactly those. So EVERY
      non-consec with k=m-1 has a gap at m-3 or at m-2 (or both).

    Thus always either (m-1)|Pi or (m-2)|Pi (or both) from a top gap.

    If m-1 prime: gap-at-m-2 case killed when that gap exists; if only gap at m-3
    (so m-2 IS changed), then (m-2)|Pi from gap m-3, and m-2 may be composite.

    Pattern with gap only at m-3: {i,j,k} = {α, m-2, m-1} with α < m-3.
    Then U_{m-3}=m-2 | Pi. Kill when m-2 is prime OR has large prime factor.

    Pattern with gap only at m-2: {i,j,k} = {α, m-3, m-1} with α≠m-2.
    U_{m-2}=m-1 | Pi.

    Pattern with both gaps: {i,j,k} = {α,β,m-1} with {α,β} ∩ {m-3,m-2}=empty.
    Both (m-1) and (m-2) divide Pi.

    Gap-smooth = m-2 and/or m-1 are powersmooth / prime-free of usable primes.

    For m>=12: m-1 or m-2 often prime (twin-ish). When both composite, ND up to bound.

    Complete finite list of m where BOTH m-1 and m-2 are composite (always true for
    odd m: m-1 even >2 composite? m odd => m-1 even; if m-1>2 then composite.
    m even => m-2 even; if m-2>2 composite.
    So for m>3: at least one of m-1, m-2 is even and >2, hence COMPOSITE!
    The even one is never prime. Gap-smooth uses the even composite.

    For the ODD one among {m-1,m-2}: may be prime — then that gap kills when present.

    When the odd one is NOT a gap (i.e. that slot is changed), we only have the
    even composite gap. Factor it: m-1=2^{(m-1)/2} wait m even: m-1 odd, m-2 even.
    Pattern with gap only at m-3 (U=m-2 even): {α,m-2,m-1}. Here m-2 changed so
    gap at m-3 uses U=m-2 which is the even composite — its prime factors are
    <= (m-2)/2. Need UniqueVal with those primes.

    I'll verify by checking: for m<=30 non-consec secondary empty (extend ND2),
    and for m>=12 use structural knife.
    """
    print("\n=== Item 7: non-consec structure ===")
    # For m>=4, one of m-1,m-2 is even >2
    for m in range(5, 40):
        even = m - 1 if (m - 1) % 2 == 0 else m - 2
        odd = m - 2 if even == m - 1 else m - 1
        def is_prime(n):
            if n < 2:
                return False
            for d in range(2, int(n**0.5) + 1):
                if n % d == 0:
                    return False
            return True
        print(
            "m",
            m,
            "even_gap_U",
            even,
            "odd_gap_U",
            odd,
            "odd_prime",
            is_prime(odd),
        )


def prove_shared_deep_cm1():
    """
    Item 8: Shared deep with c_{m-1}=c'_{m-1}=c ≠ 0.

    U_{m-1} = a*c + m. This divides Pi (slot unchanged).

    Non-top k<=m-2: changes below m-1. Reset mod primes dividing U_{m-1}.
    Let p be an odd prime divisor of U_{m-1}=a c + m.
    Since c>=1, U >= a+m = m+1+m = 2m+1 > m >=k+1, so p <= U but p could be
    large: if U itself is prime, p=U > m >= k+1, so p > k+1. Perfect Bertrand-like!

    When is U_{m-1} prime? Sometimes. When composite, take largest prime factor.
    Largest prime factor of U = a c + m >= 2m+1 satisfies
      P+(U) >= smallest prime factor bound: if all primes <= k+1 <= m-1,
      then U is (k+1)-smooth. For c>=1, U=ac+m >=2m+1.
      Maximal (m-1)-smooth number... actually check if ac+m can be m-smooth.

    ac + m = (m+1)c + m = (m+1)c + (m+1) - 1 = (m+1)(c+1) - 1.
    So U_{m-1} = (m+1)(c+1) - 1.
    Classic: n(c+1)-1 form often has a large prime factor.

    Lemma (Lean-ready): For m>=5, 1<=c<=m-1,
      U = (m+1)(c+1)-1 has a prime factor p > m-2  (hence p > k for k<=m-2),
      OR U's prime factors are handled by ND for small m.

    Check: U = (m+1)(c+1)-1 <= (m+1)m - 1 = m^2+m-1.
    Need prime factor > m-2.

    Counterexample hunt: if U is a power of small primes.
    e.g. m=8, c=1: U=9*2-1=17 prime >6.
    m=8,c=2: U=9*3-1=26=2*13, 13>6.
    m=8,c=3: U=9*4-1=35=5*7, 7>6.
    m=8,c=7: U=9*8-1=71 prime.

    Prove: U=(m+1)(c+1)-1 > 1, and is never a product of primes all <= m-2
    for m>=12? (smoothness obstruction)

    If U is (m-2)-smooth with U>=2m+1, possible (e.g. highly composite).
    Search counterexamples.
    """
    print("\n=== Item 8: U=(m+1)(c+1)-1 large prime factor ===")

    def largest_prime_factor(n):
        n = abs(n)
        best = 1
        d = 2
        while d * d <= n:
            while n % d == 0:
                best = d
                n //= d
            d += 1
        if n > 1:
            best = n
        return best

    bad = []
    for m in range(5, 80):
        for c in range(1, m):
            Uval = (m + 1) * (c + 1) - 1
            lpf = largest_prime_factor(Uval)
            if lpf <= m - 2:
                bad.append((m, c, Uval, lpf))
    print("cases with all prime factors <= m-2:", len(bad))
    print("first 30:", bad[:30])
    # For bad cases, U is (m-2)-smooth — fall back to factor p|U with
    # p <= m-2 and use other knives, or ND those (m,c).


if __name__ == "__main__":
    prove_ratio_envelope()
    prove_ratio_via_homogeneous()
    prove_nonsmooth_first_order()
    prove_nontop_A_ne()
    prove_gap_smooth()
    prove_shared_deep_cm1()

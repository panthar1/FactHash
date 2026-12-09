"""
Prove C*<0 for H3 zero-deep product-reversing secondary.

Need: NP - N'P' + Q - Q' > 2m(N-N') when N>N', P<P'.

Factorial structure:
  N = c_i*i! + c_j*j! + c_k*k! + c_m*m!   (zero elsewhere)
  P = U_m * (prod_{r not in {i,j,k,m}} (r+1)) * U_i U_j U_k
    = [(m+1)! / ((i+1)(j+1)(k+1))] * U_i U_j U_k   when c_m=0
      more carefully: prod_{r=1}^m (r+1) = (m+1)!
      P = (m+1)! * (U_i/(i+1)) * (U_j/(j+1)) * (U_k/(k+1)) * (U_m/(m+1))
      With c_m=0: U_m=m+1, so P = (m+1)! * prod_{s in S} (U_s/(s+1))
      where S={i,j,k}.

  U_s = a c_s + s + 1, a=m+1
  U_s/(s+1) = 1 + a c_s/(s+1)

Q Horner: Q = sum_{t=0}^{m-1} prod_{r=m-t}^{m} U_r   (with empty prod = 1 for the +1 terms)
  More precisely acc builds: Q = 1 + U_m + U_m U_{m-1} + ... + U_m...U_2
  (doesn't include full P; the last multiply by U_1 gives something related to P+...)

Actually: start acc=0; for k=m..1: acc = acc*U_k + 1
So Q = 1 + U_m + U_m U_{m-1} + U_m U_{m-1} U_{m-2} + ... + U_m...U_2
     = sum_{t=1}^{m} prod_{r=t}^{m} U_r   / U wait

Expand:
After k=m: acc = 1
After k=m-1: acc = U_m + 1
After k=m-2: acc = U_m U_{m-1} + U_{m-1} + 1
...
Q = sum_{j=1}^{m} (prod_{r=j}^{m} U_r) / U_j * something?

Standard: Q = sum_{j=1}^{m} prod_{r=j+1}^{m} U_r
with prod empty = 1 when j=m.
Yes: Q = 1 + U_m + U_m U_{m-1} + ... = sum_{j=0}^{m-1} π_{m-j}
where π_s = prod_{r=s}^{m} U_r for s≤m, π_{m+1}=1.

So Q = sum_{s=2}^{m+1} π_s  with π_{m+1}=1, π_s = U_s...U_m.
And P = π_1 = U_1...U_m.
Hence Q = (P / U_1) + (P /(U_1 U_2)) + ... + 1 < P/(U_1 - 1) roughly,
and since U_1 = a c_1 + 2 ≥ 2, Q ≤ P/2 + P/4 + ... < P.

LEMMA: Q < P always (for m≥2, all U≥2).
Proof: Q = P/U_1 + P/(U_1 U_2) + ... + 1 ≤ P/2 + P/4 + ... + P/2^m + 1
For U_r ≥ 2 all r: Q ≤ P(1/2 + 1/4 + ... + 1/2^m) + 1 = P(1 - 2^{-m}) + 1 < P for P ≥ 2.
P = prod U ≥ 2^m ≥ 2, and P(1-2^{-m})+1 ≤ P - 1 + 1 = P, equality only if...
P(1-2^{-m})+1 < P iff 1 < P/2^m = prod (U_r/2). Since some U_r = r+1 > 2 for r≥2, strict.
Yes Q < P always when m≥2.
"""
import math
import itertools


def U(a, c, k):
    return a * c + k + 1


def N_of(d, m):
    return sum(d[k] * math.factorial(k) for k in range(1, m + 1))


def P_of(d, m, a):
    P = 1
    for k in range(1, m + 1):
        P *= U(a, d[k], k)
    return P


def Q_of(d, m, a):
    acc = 0
    for k in range(m, 0, -1):
        acc = acc * U(a, d[k], k) + 1
    return acc


# Verify Q < P always on random and boundary
def check_Q_lt_P(trials=10000):
    bad = 0
    for m in range(2, 16):
        a = m + 1
        # all zero
        d = [0] * (m + 1)
        assert Q_of(d, m, a) < P_of(d, m, a)
        # all max
        d = [0] + [k for k in range(1, m + 1)]
        assert Q_of(d, m, a) < P_of(d, m, a)
    import random

    for _ in range(trials):
        m = random.randint(2, 12)
        a = m + 1
        d = [0] + [random.randint(0, k) for k in range(1, m + 1)]
        if not (Q_of(d, m, a) < P_of(d, m, a)):
            bad += 1
    return bad


print("Q<P bad count:", check_Q_lt_P())

# Sufficient condition: NP - N'P' > 2m(N-N') + (Q' - Q)
# Since Q' - Q > -Q > -P and Q' - Q < Q' < P',
# Worst case for our inequality (need left large): maximize Q'-Q, so Q'-Q < P'
# Need NP - N'P' > 2m(N-N') + P'   (sufficient if Q'-Q < P')
# Or: NP - N'P' - P' > 2m(N-N')
# NP - P'(N'+1) > 2m(N-N')

# With P < P': the dangerous case is N' close to N and P close to P'.

# Write ρ = P'/P > 1, ν = N'/N < 1 (since N>N'≥0; if N'=0 separate)
# NP - N'P' = NP(1 - νρ)
# Need 1 > νρ for left positive — i.e. N/N' > P'/P

print("\n=== Must have N/N' > P'/P for NP>N'P' ===")


def ratio_scan(m_max=12, trials=20000):
    """Among reversing pairs, check N/N' vs P'/P and the target inequality."""
    import random

    fail_ratio = []  # reversing but N/N' <= P'/P
    fail_ineq = []  # reversing secondary-ish with ineq fail
    ok = 0
    for _ in range(trials):
        m = random.randint(5, m_max)
        a = m + 1
        slots = sorted(random.sample(range(1, m), 3))
        i, j, k = slots
        d = [0] * (m + 1)
        dp = [0] * (m + 1)
        if random.random() < 0.4:
            cm = random.randint(0, m)
            d[m] = dp[m] = cm
        for s in slots:
            d[s] = random.randint(0, s)
            dp[s] = random.randint(0, s)
            while dp[s] == d[s]:
                dp[s] = random.randint(0, s)
        N, Np = N_of(d, m), N_of(dp, m)
        if N <= Np:
            d, dp = dp, d
            N, Np = Np, N
        P, Pp = P_of(d, m, a), P_of(dp, m, a)
        if P >= Pp:
            continue  # not reversing
        if Np == 0:
            # N/N' = inf > P'/P always; check ineq
            Q, Qp = Q_of(d, m, a), Q_of(dp, m, a)
            lhs = N * P + Q - (Np * Pp + Qp)
            rhs = 2 * m * (N - Np)
            if lhs <= rhs:
                fail_ineq.append((m, N, Np, P, Pp, lhs, rhs))
            else:
                ok += 1
            continue
        if N / Np <= Pp / P:
            fail_ratio.append((m, N / Np, Pp / P, N, Np, P, Pp))
            continue
        Q, Qp = Q_of(d, m, a), Q_of(dp, m, a)
        lhs = N * P + Q - Np * Pp - Qp
        rhs = 2 * m * (N - Np)
        if lhs <= rhs:
            fail_ineq.append((m, N, Np, P, Pp, lhs, rhs))
        else:
            ok += 1
    return ok, fail_ratio, fail_ineq


ok, fr, fi = ratio_scan()
print("ok reversing with ineq:", ok)
print("reversing but N/N'<=P'/P:", len(fr))
print("ratio fail sample:", fr[:5])
print("ineq fail:", len(fi), fi[:5])

# KEY CLAIM: under H3 zero-deep (only 3 slots differ), product reversal
# with N>N' ALWAYS implies N/N' > P'/P, hence NP > N'P', and then the
# factorial gap is large enough for the inequality.


def claim_ratio(m_max=10):
    """Exhaustive: reversing H3 zero-deep ⇒ N/N' > P'/P (when Np>0)."""
    bad = []
    for m in range(5, m_max + 1):
        a = m + 1
        for i in range(1, m - 1):
            for j in range(i + 1, m):
                for k in range(j + 1, m):
                    for ci, cip in itertools.product(range(i + 1), repeat=2):
                        if ci == cip:
                            continue
                        for cj, cjp in itertools.product(range(j + 1), repeat=2):
                            if cj == cjp:
                                continue
                            for ck, ckp in itertools.product(range(k + 1), repeat=2):
                                if ck == ckp:
                                    continue
                                d = [0] * (m + 1)
                                dp = [0] * (m + 1)
                                d[i], dp[i] = ci, cip
                                d[j], dp[j] = cj, cjp
                                d[k], dp[k] = ck, ckp
                                N, Np = N_of(d, m), N_of(dp, m)
                                if N <= Np:
                                    continue
                                P, Pp = P_of(d, m, a), P_of(dp, m, a)
                                if P >= Pp:
                                    continue
                                if Np == 0:
                                    continue
                                if N / Np <= Pp / P + 1e-15:
                                    bad.append((m, i, j, k, N, Np, P, Pp, N / Np, Pp / P))
    return bad


bad = claim_ratio(8)
print("\nExhaustive ratio violations m<=8:", len(bad))
print("sample:", bad[:5])

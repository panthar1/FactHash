"""
C*<0 under reversal ⇔ φ(N,d) > φ(N',d')
where φ(n,d) = Q + n(P - 2m).

Prove this for H3 zero-deep secondary using factorial structure of N and Horner Q.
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


def phi(n, P, Q, m):
    return Q + n * (P - 2 * m)


def scan_secondary_phi(m_max=9, i_max=4):
    """All reversing secondary H3; check phi(N)>phi(N')."""
    hits = []
    for m in range(5, m_max + 1):
        a = m + 1
        for cm in range(0, min(m, 3) + 1):  # small cm
            for i in range(1, min(i_max, m - 2) + 1):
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
                                    d[m] = dp[m] = cm
                                    d[i], dp[i] = ci, cip
                                    d[j], dp[j] = cj, cjp
                                    d[k], dp[k] = ck, ckp
                                    N, Np = N_of(d, m), N_of(dp, m)
                                    if N <= Np:
                                        continue
                                    P, Pp = P_of(d, m, a), P_of(dp, m, a)
                                    if P >= Pp:
                                        continue
                                    Q, Qp = Q_of(d, m, a), Q_of(dp, m, a)
                                    den = P - Pp
                                    num = (N - Np) * (Pp - 2 * m) + (Q - Qp)
                                    if num % den != 0:
                                        continue
                                    Cs = N + num // den
                                    pN = phi(N, P, Q, m)
                                    pNp = phi(Np, Pp, Qp, m)
                                    hits.append(
                                        dict(
                                            m=m,
                                            cm=cm,
                                            i=i,
                                            j=j,
                                            k=k,
                                            Cs=Cs,
                                            phiN=pN,
                                            phiNp=pNp,
                                            ok=pN > pNp,
                                            gap=pN - pNp,
                                        )
                                    )
    return hits


h = scan_secondary_phi(9, 4)
print("secondary reversing hits:", len(h))
print("all phi(N)>phi(N')?", all(x["ok"] for x in h))
for x in h:
    print(x)

# Analytic approach: express φ = Q + N(P-2m) in closed form for zero-deep H3
# P = Π_shared * U_i U_j U_k
# N = c_i i! + c_j j! + c_k k! + c_m m!

# Horner Q with sparse digits — recursive structure:
# For slots with c=0, U_r = r+1, can telescope against factorials.

print("\n=== Relate φ to factoradic / (m+1)! ===")
# Observation: for ALL-ZERO digits, N=0, P=(m+1)!, Q = sum of partials
# φ(0) = Q > 0


# Try identity: φ(N,d) =? something involving FactHash of N
# Or: NP + Q = (N+1) something?

# NOTE from Horner construction of FactHash:
# The value coeMult after processing all digits is related to kappa.
# Starting from 0: for k=m downto 1: acc = acc*U_k + 1 gives Q
# If we started from N: acc0 = N; for k=m..1: acc = acc*U_k + 1
# That would give N*P + Q!

def horner_from(seed, d, m, a):
    acc = seed
    for k in range(m, 0, -1):
        acc = acc * U(a, d[k], k) + 1
    return acc


# So horner_from(N, d) = N*P + Q
# And φ(N,d) = N*P + Q - 2m N = horner_from(N,d) - 2m N

print("Verify horner_from(N)=NP+Q on a hit:")
m = 6
a = 7
d = [0, 0, 0, 0, 3, 2, 0]  # indices 1..6; wait d[3]=0,d[4]=3,d[5]=2
d = [0] * 7
d[3], d[4], d[5] = 0, 3, 2
N = N_of(d, m)
P, Q = P_of(d, m, a), Q_of(d, m, a)
print(N * P + Q, horner_from(N, d, m, a), "match", N * P + Q == horner_from(N, d, m, a))

# BEAUTIFUL: NP+Q = Horner starting from seed N with UniqueVals of digits d
# This is almost FactHash's core loop!
# FactHash does: start 1 or 0, multiply UniqueVal, add 1 — similar.

# So the inequality horner(N,d) - horner(N',d') > 2m(N-N')
# I.e. horner(N,d) - 2m N > horner(N',d') - 2m N'
# = φ(N) > φ(N')

# When is Horner(N, digits_of_N) special?
# HERE'S THE KEY: if d is THE factoradic digits of N, then there's a relationship
# between N and its digits — N = sum c_k k!.
# But Horner with U_k = a c_k + k+1 is NOT the standard factoradic Horner
# (which would use U_k = k+1 fixed).

# Standard factoradic: N = (...((c_m)*(m+1) + c_{m-1})*m + ... )
# Different from UniqueVal Horner.

# For zero-deep H3, digits of N ARE exactly d (by construction).
# So N = c_i i! + c_j j! + c_k k! + c_m m!

# Let H(d) = horner_from(0, d) = Q(d)
# horner_from(N,d) = N P(d) + Q(d)

# Compare two different digit vectors' Horners at their own factoradic values.

# Idea: use induction / telescoping on changed slots.
# When going from d' to d, changing three U's, express Δhorner.

# Single-slot change first (Hamming-1): if only slot s changes,
# can we show φ increases when N increases with reversal? H1 doesn't reverse typically.

print("\n=== Subfactorial / !m connection? ===")
# !m = subfactorial = m! sum (-1)^k/k!
# Q for all-zero: U_r = r+1, 
# Q = 1 + (m+1) + (m+1)m + (m+1)m(m-1) + ... 
# = sum_{t=0}^{m-1} (m+1)! / (m-t)!
# = (m+1)! sum_{j=2}^{m+1} 1/j!   where j = m-t+? 
# π_s = prod_{r=s}^m (r+1) = (m+1)! / s!
# Q = sum_{s=2}^{m+1} π_s = sum_{s=2}^{m+1} (m+1)! / s! = (m+1)! sum_{s=2}^{m+1} 1/s!
# Related to e*(m+1)! - (m+1)! - (m+1)! = (m+1)! (e - 2) roughly truncated.
# Subfactorial !n = n! sum_{k=0}^n (-1)^k/k! = nearest integer to n!/e
# So Q_zero = (m+1)! * sum_{s=2}^{m+1} 1/s! = (m+1)! (sum_{s=0}^{m+1} 1/s! - 1 - 1) 
# = (m+1)! (sum_0^{m+1} 1/s! - 2)

# Not exactly subfactorial but same family!


# For the SIGN proof, use:
# φ(N,d) - φ(N',d') = horner(N,d) - horner(N',d') - 2m(N-N')
#
# Claim: for factoradic N with digits d (sparse H3), 
# horner(N,d) ≥ (N+1) * Π_min or something.

# Direct computation of φ for sparse digits:
# P = Π_sh * U_i U_j U_k
# N = α i! + β j! + γ k! + δ m!   (α=c_i etc)
# Q = Horner — expand by cases whether the running product has hit changed slots

def Q_sparse_formula_test():
    """Build Q from first principles for sparse support."""
    m, a = 6, 7
    # digits at 3,4,5
    for ci, cj, ck in [(0, 3, 2), (1, 4, 0)]:
        d = [0] * 7
        d[3], d[4], d[5] = ci, cj, ck
        Q = Q_of(d, m, a)
        # Manual Horner
        Us = [U(a, d[k], k) for k in range(1, m + 1)]
        # Q = sum_{s=1}^m prod_{r=s+1}^m U_r   (prod empty = 1)
        Q2 = 0
        prod = 1
        for s in range(m, 0, -1):
            Q2 += prod  # add trailing product BEFORE multiplying U_s? 
            # After processing k=s: we've done acc = acc*U_s+1 for s from m down
            # Final Q = 1 + U_m + U_m U_{m-1} + ... + U_m...U_2
            # = sum_{t=1}^m prod_{r=t+1}^m U_r  with prod_{r=m+1}^m = 1
            pass
        Q2 = sum(math.prod(Us[r - 1] for r in range(t + 1, m + 1)) for t in range(1, m + 1))
        # Us[0]=U_1, Us[m-1]=U_m; prod from t+1 to m: indices t+1..m → Us[t..m-1]
        Q2 = 0
        for t in range(1, m + 1):
            pr = 1
            for r in range(t + 1, m + 1):
                pr *= Us[r - 1]
            Q2 += pr
        print("Q", Q, "Q2", Q2, "match", Q == Q2)


Q_sparse_formula_test()

# PROOF STRATEGY for φ(N)>φ(N') when secondary + reversing:
# Since secondary hits are extremely rare, characterize them completely.
# Secondary: (P-P') | (N-N')(P'-2m)+(Q-Q')
# = Π_sh * dU | num
#
# Write num / Π_sh and require dU divides that.
#
# From H2 lemma 25: the deep product divides 2m T0 δ.
# Analog: show Π_sh | 2m * F where F is a polynomial in factorials of degree ≤ k.
# Then for m large, Π_sh ~ m! / O(m^3) has primes in (k, m], which can't divide 2m*F
# unless the quotient structure cancels — forcing digit constraints that kill reversal
# or force C*<0.


def secondary_divisibility_structure(m, i, j, k, cm=0):
    """
    Symbolically / structurally: what must Π_sh divide?
    """
    a = m + 1
    Pi = 1
    S = {i, j, k}
    for r in range(1, m + 1):
        if r in S:
            continue
        Pi *= U(a, cm if r == m else 0, r) if r == m else (r + 1)
    # For cm=0: Pi = (m+1)! / ((i+1)(j+1)(k+1))
    Pi_cm0 = math.factorial(m + 1) // ((i + 1) * (j + 1) * (k + 1))
    return Pi if cm else Pi_cm0, Pi_cm0


# For secondary with cm=0: check whether Π_sh always divides N-N' on hits
# (as in m=6 where gcd was full Pi)
print("\n=== On all secondary hits, does Pi | (N-N')? ===")
for x in h:
    m, i, j, k, cm = x["m"], x["i"], x["j"], x["k"], x["cm"]
    # recompute N-N' from... we don't have digits in x. Re-scan.
    
# Re-check during scan
def check_Pi_div_dN(m_max=9):
    results = []
    for m in range(5, m_max + 1):
        a = m + 1
        for cm in range(0, min(m, 2) + 1):
            for i in range(1, min(4, m - 2) + 1):
                for j in range(i + 1, m):
                    for k in range(j + 1, m):
                        Pi = Pi_shared_fn(m, a, i, j, k, cm)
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
                                    d[m] = dp[m] = cm
                                    d[i], dp[i] = ci, cip
                                    d[j], dp[j] = cj, cjp
                                    d[k], dp[k] = ck, ckp
                                    N, Np = N_of(d, m), N_of(dp, m)
                                    if N <= Np:
                                        continue
                                    P, Pp = P_of(d, m, a), P_of(dp, m, a)
                                    if P >= Pp:
                                        continue
                                    Q, Qp = Q_of(d, m, a), Q_of(dp, m, a)
                                    den = P - Pp
                                    num = (N - Np) * (Pp - 2 * m) + (Q - Qp)
                                    if num % den != 0:
                                        continue
                                    dN = N - Np
                                    results.append(
                                        (
                                            m,
                                            cm,
                                            i,
                                            j,
                                            k,
                                            Pi,
                                            dN,
                                            dN % Pi == 0,
                                            abs(num) % abs(Pi) == 0,
                                        )
                                    )
    return results


def Pi_shared_fn(m, a, i, j, k, cm):
    S = {i, j, k}
    P = 1
    for r in range(1, m + 1):
        if r in S:
            continue
        if r == m:
            P *= a * cm + m + 1
        else:
            P *= r + 1
    return P


res = check_Pi_div_dN(9)
print("hits", len(res))
for r in res:
    print(r)
print("all Pi|dN?", all(r[7] for r in res))
print("all Pi|num?", all(r[8] for r in res))

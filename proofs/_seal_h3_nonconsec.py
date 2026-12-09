"""
Prove/probe: non-consecutive H3 zero-deep ⇒ no secondary (factorial Π knife).
Consecutive i≤4 ⇒ C*<0 on reversing locus.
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


def v2_fact(n):
    v, p = 0, 2
    while p <= n:
        v += n // p
        p *= 2
    return v


def N_of(d, m):
    return sum(d[k] * math.factorial(k) for k in range(1, m + 1))


def Q_of(d, m, a):
    acc = 0
    for k in range(m, 0, -1):
        acc = acc * U(a, d[k], k) + 1
    return acc


def Pi_shared(m, a, i, j, k, cm):
    S = {i, j, k}
    P = 1
    for r in range(1, m + 1):
        if r in S:
            continue
        P *= U(a, cm, m) if r == m else (r + 1)
    return P


# Analytic observation:
# On zero-deep cm=0, Π = (m+1)! / ((i+1)(j+1)(k+1)).
# ΔN = Di i! + Dj j! + Dk k!.
# The 2m ΔN term: v2(2m ΔN) = 1 + v2(m) + v2(ΔN).
# v2(ΔN) ≥ min(v2(i!)+v2(Di), ...) ≥ min(v2(i!), v2(j!), v2(k!)) = v2(i!)
# since i<j<k.
#
# Q-Q' is more delicate. Write the Horner expansion:
# Q = sum_{t=0}^{m-1} prod_{s=1}^{t} U_s   (with careful indexing)
#
# Empirically verify: for non-consec, check whether odd part of Π
# larger than something, or Π has a prime factor p with i < p-1 ≤ m
# that doesn't divide R.


def odd_part(n):
    n = abs(int(n))
    while n % 2 == 0:
        n //= 2
    return n


def prime_factors_odd(n):
    n = odd_part(n)
    fac = {}
    d = 3
    while d * d <= n:
        while n % d == 0:
            fac[d] = fac.get(d, 0) + 1
            n //= d
        d += 2
    if n > 1:
        fac[n] = fac.get(n, 0) + 1
    return fac


print("=== Non-consec: which prime of Π fails to divide R? ===")


def diagnose_nonconsec(m_max=10):
    """For sample non-consec reversing pairs, find a prime p|Π with p∤R."""
    fails = Counter()
    samples = 0
    no_witness = 0
    for m in range(6, m_max + 1):
        a = m + 1
        cm = 0
        for i in range(1, m - 2):
            for j in range(i + 1, m - 1):
                for k in range(j + 1, m):
                    if j == i + 1 and k == i + 2:
                        continue  # skip consec
                    Pi = Pi_shared(m, a, i, j, k, cm)
                    # sample a few digit changes
                    count = 0
                    for ci, cip in itertools.product(range(min(i, 2) + 1), repeat=2):
                        if ci == cip:
                            continue
                        for cj, cjp in itertools.product(range(min(j, 2) + 1), repeat=2):
                            if cj == cjp:
                                continue
                            for ck, ckp in itertools.product(
                                range(min(k, 2) + 1), repeat=2
                            ):
                                if ck == ckp:
                                    continue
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
                                dd = [0] * (m + 1)
                                ddp = [0] * (m + 1)
                                dd[i], ddp[i] = ci, cip
                                dd[j], ddp[j] = cj, cjp
                                dd[k], ddp[k] = ck, ckp
                                R = (Q_of(dd, m, a) - Q_of(ddp, m, a)) - 2 * m * dN
                                samples += 1
                                count += 1
                                if R % Pi == 0:
                                    fails["DIVIDES!"] += 1
                                    print(
                                        "UNEXPECTED DIVIDE",
                                        m,
                                        i,
                                        j,
                                        k,
                                        (ci, cj, ck),
                                        (cip, cjp, ckp),
                                        R,
                                        Pi,
                                    )
                                    continue
                                # find witness prime
                                wit = None
                                for p, e in prime_factors_odd(Pi).items():
                                    if R % p != 0:
                                        wit = p
                                        break
                                if wit is None:
                                    # maybe pure power of 2 obstruction
                                    if v2(Pi) > v2(R):
                                        wit = 2
                                    else:
                                        no_witness += 1
                                        wit = "none"
                                fails[wit] += 1
                                if count >= 3:
                                    break
                            if count >= 3:
                                break
                        if count >= 3:
                            break
    return fails, samples, no_witness


fails, samples, no_witness = diagnose_nonconsec(12)
print("samples", samples, "no_witness", no_witness)
print("witness primes (top):", fails.most_common(20))

# Hypothesis: if there is a prime p with i+1 < p ≤ m+1, p ≠ j+1, p ≠ k+1,
# then p | Π (from (m+1)!), but p does not divide R because R's factorial
# content only involves factorials / UniqueVals through the changed slots
# and products that avoid a full set of residues mod p.
print("\n=== Bertrand-style witness: prime in (k+1, m+1] or in gaps ===")


def gap_primes(i, j, k, m):
    """Primes p ≤ m+1 that divide (m+1)! but not (i+1)(j+1)(k+1),
    and ideally p > k (so p doesn't divide any r! for r≤k)."""
    from sympy import primerange

    bad = {i + 1, j + 1, k + 1}
    out = []
    for p in primerange(2, m + 2):
        if p in bad:
            continue
        # p | Π when cm=0
        out.append(p)
    return out


def strong_witness(i, j, k, m):
    """Primes p with k < p ≤ m+1 (hence p ∤ k! and p ∤ Q-diff support?)."""
    from sympy import primerange

    return [p for p in primerange(k + 1, m + 2)]


empty_strong = 0
total_nc = 0
for m in range(5, 30):
    for i in range(1, m - 2):
        for j in range(i + 1, m - 1):
            for k in range(j + 1, m):
                if j == i + 1 and k == i + 2:
                    continue
                total_nc += 1
                sw = strong_witness(i, j, k, m)
                if not sw:
                    empty_strong += 1
                    if m <= 15:
                        print(f"no strong witness: m={m} ijk=({i},{j},{k})")

print(f"non-consec triples m≤29: {total_nc}, without strong prime: {empty_strong}")

# When k = m-1 (top slot changes), strong witness needs p with m-1 < p ≤ m+1,
# so p = m or p = m+1. If those are prime and not equal to i+1 or j+1...
# p=m: need m prime and m ≠ i+1, j+1, k+1=m — k+1=m so m is excluded from Π!
# Actually Π = (m+1)! / ((i+1)(j+1)(k+1)); if k=m-1 then k+1=m, so m is CANCELLED from Π.
# Strong primes in (k, m+1] = (m-1, m+1] = {m, m+1}.
# m cancelled if k=m-1. Left: m+1 = a. If a is prime, a|Π unless a ∈ {i+1,j+1,k+1}.
# a = m+1 = k+2 when k=m-1, so a ≠ k+1. a = i+1 ⇒ i=m, impossible. a=j+1⇒j=m impossible.
# So when k=m-1 and m+1 prime, p=a is a witness candidate in Π.

print("\n=== Check: for non-consec with strong p, does p|R ever? ===")


def check_strong_divides(m_max=14):
    from sympy import isprime

    bad_cases = []
    checked = 0
    for m in range(5, m_max + 1):
        a = m + 1
        for i in range(1, min(5, m - 2) + 1):
            for j in range(i + 1, m):
                for k in range(j + 1, m):
                    if j == i + 1 and k == i + 2:
                        continue
                    sw = [p for p in strong_witness(i, j, k, m) if p != 2]
                    # also allow p | Π from cancelled-safe list
                    Pi = Pi_shared(m, a, i, j, k, 0)
                    candidates = [p for p in sw if Pi % p == 0]
                    if not candidates:
                        # try any odd prime factor of Π greater than k
                        for p, _e in prime_factors_odd(Pi).items():
                            if p > k:
                                candidates.append(p)
                    if not candidates:
                        continue
                    p = candidates[0]
                    for ci, cip in itertools.product(range(i + 1), repeat=2):
                        if ci == cip:
                            continue
                        for cj, cjp in itertools.product(range(min(j, 3) + 1), repeat=2):
                            if cj == cjp:
                                continue
                            for ck, ckp in itertools.product(
                                range(min(k, 3) + 1), repeat=2
                            ):
                                if ck == ckp:
                                    continue
                                dN = (
                                    (ci - cip) * math.factorial(i)
                                    + (cj - cjp) * math.factorial(j)
                                    + (ck - ckp) * math.factorial(k)
                                )
                                if dN == 0:
                                    continue
                                dd = [0] * (m + 1)
                                ddp = [0] * (m + 1)
                                dd[i], ddp[i] = ci, cip
                                dd[j], ddp[j] = cj, cjp
                                dd[k], ddp[k] = ck, ckp
                                R = (Q_of(dd, m, a) - Q_of(ddp, m, a)) - 2 * m * dN
                                checked += 1
                                if R % p == 0:
                                    bad_cases.append(
                                        (m, i, j, k, p, R % Pi == 0, (ci, cj, ck), (cip, cjp, ckp))
                                    )
                                    if len(bad_cases) > 15:
                                        return bad_cases, checked
    return bad_cases, checked


bad, checked = check_strong_divides(12)
print(f"checked {checked}, p|R cases: {len(bad)}")
for b in bad[:15]:
    print(" p|R:", b)

# Consecutive i≤4 full sign census (all cm, full digits)
print("\n=== Consecutive i≤4: all reversing secondary signs ===")


def consec_i4(m_max=20):
    hits = []
    for m in range(5, m_max + 1):
        a = m + 1
        for cm in range(0, min(m, 4) + 1):
            for i in range(1, min(4, m - 2) + 1):
                j, k = i + 1, i + 2
                if k >= m:
                    continue
                Pi = Pi_shared(m, a, i, j, k, cm)
                for ci, cip in itertools.product(range(i + 1), repeat=2):
                    if ci == cip:
                        continue
                    for cj, cjp in itertools.product(range(j + 1), repeat=2):
                        if cj == cjp:
                            continue
                        for ck, ckp in itertools.product(range(k + 1), repeat=2):
                            if ck == ckp:
                                continue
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
                            dd = [0] * (m + 1)
                            ddp = [0] * (m + 1)
                            dd[m] = ddp[m] = cm
                            dd[i], ddp[i] = ci, cip
                            dd[j], ddp[j] = cj, cjp
                            dd[k], ddp[k] = ck, ckp
                            R = (Q_of(dd, m, a) - Q_of(ddp, m, a)) - 2 * m * dN
                            if R % Pi != 0:
                                continue
                            L = R // Pi
                            if (dN * Vp + L) % (V - Vp) != 0:
                                continue
                            N, Np = N_of(dd, m), N_of(ddp, m)
                            Cs = (N * V - Np * Vp + L) // (V - Vp)
                            hits.append(
                                (m, cm, i, (ci, cj, ck), (cip, cjp, ckp), Cs, v2(Cs))
                            )
    return hits


ch = consec_i4(16)
print(f"consec i≤4 hits m≤16: {len(ch)}")
for h in ch:
    print(h)
print("all negative?", all(h[5] < 0 for h in ch))

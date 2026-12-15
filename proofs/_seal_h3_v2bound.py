"""
Prove: H3 zero-deep reversing secondary ⇒ v2(C*) ≤ 7, hence not C8.
(C8 requires v2 ∈ {v2(B)+8B} ⊆ {8,17,24,...})

C* = N + ((N-N')V' + L)/(V-V')
with L = (Q-Q'-2m(N-N'))/Π, V = U_i U_j U_k.
"""
import math
import itertools
from collections import Counter


def U(a, c, k):
    return a * c + k + 1


def N_of(d, m):
    return sum(d[k] * math.factorial(k) for k in range(1, m + 1))


def Q_of(d, m, a):
    acc = 0
    for k in range(m, 0, -1):
        acc = acc * U(a, d[k], k) + 1
    return acc


def v2(n):
    if n == 0:
        return 999
    n = abs(int(n))
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def scan(m_max=12):
    hits = []
    for m in range(5, m_max + 1):
        a = m + 1
        for cm in range(0, min(m, 5) + 1):
            for i in range(1, m - 1):
                for j in range(i + 1, m):
                    for k in range(j + 1, m):
                        Pi = 1
                        S = {i, j, k}
                        for r in range(1, m + 1):
                            if r in S:
                                continue
                            Pi *= U(a, cm, m) if r == m else (r + 1)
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
                                                N, Np = N_of(d, m), N_of(dp, m)
                                                if N <= Np:
                                                    continue
                                                V = U(a, ci, i) * U(a, cj, j) * U(a, ck, k)
                                                Vp = U(a, cip, i) * U(a, cjp, j) * U(a, ckp, k)
                                                if V >= Vp:
                                                    continue
                                                Q, Qp = Q_of(d, m, a), Q_of(dp, m, a)
                                                R = (Q - Qp) - 2 * m * (N - Np)
                                                if R % Pi != 0:
                                                    continue
                                                L = R // Pi
                                                dV = V - Vp
                                                rhs = (N - Np) * Vp + L
                                                if rhs % dV != 0:
                                                    continue
                                                Cs = N + rhs // dV
                                                hits.append((m, cm, i, j, k, Cs, v2(Cs)))
    return hits


# Faster: only cm=0,1 first for larger m; use reduced loops
hits = scan(11)
print(f"hits through m=11: {len(hits)}")
print("v2 distribution:", Counter(h[6] for h in hits))
print("max v2:", max(h[6] for h in hits) if hits else None)
print("any v2>=8?", any(h[6] >= 8 for h in hits))
pos = [h for h in hits if h[5] > 0]
print(f"pos {len(pos)}, their v2:", [h[6] for h in pos])

# Structural v2 analysis:
# U_s = a c_s + s + 1 = (m+1)c_s + s + 1
# V = U_i U_j U_k — parity depends on the three U's
# Each U_s is odd iff (m+1)c_s + s + 1 is odd
# m+1 even when m odd: then U_s ≡ s+1 (mod 2), independent of c
# m+1 odd when m even: U_s ≡ c_s + s + 1 (mod 2)

print("\n=== Parity of V for even/odd m ===")
# If V and V' are both odd, dV even? odd-odd=even, so v2(dV)≥1
# C* = N + rhs/dV; if dV has high v2 and rhs matches, C* could have low or high v2

# Empirically v2(C*)≤3. Try to prove v2(C*)≤3 or ≤7.


def analyze_v2_structure(hits):
    """For each hit, v2 of components."""
    rows = []
    for m, cm, i, j, k, Cs, vv in hits[:20]:
        # reconstruct is expensive; just note pattern
        rows.append((m, i, j, k, Cs, vv, Cs % 2, Cs % 8, Cs % 16))
    return rows


print("sample mod 16:", analyze_v2_structure(hits)[:15])

"""
H≥3 packaging via factorials (Thm 21).

For same-c_m Hamming-3 at slots k > j > i (all < m), with shared deep
T = prod_{r < i} U_r (= (i)! when zero-deep below i):

π = U_{m-1} ... U_i ... (with three variable slots)
π' - π expands as a sum of 7 terms (inclusion of three changes), leading
term proportional to Δ_k Δ_j Δ_i * (product of shared U's).

C* = N + [(N-N')(P'-2m) + (Q-Q')] / (P-P')

When T | (P-P') and T | (Q-Q'), often T | C* or T | numerator.

Odd-part kill: if T | C* with T = r! large, same as Lemma 24(v).
"""
import math
from collections import Counter


def v2(n):
    if n == 0:
        return 999
    n = abs(n)
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def odd_part(n):
    n = abs(n)
    while n % 2 == 0:
        n //= 2
    return n


def fact(n):
    return math.factorial(n) if n >= 0 else 0


# C8 valuation set check
def is_c8_valuation(v, Bmax=40):
    for B in range(1, Bmax + 1):
        if v == v2(B) + 8 * B:
            return B
    return None


# Odd-part obstruction threshold: for T = r!, need odd(T) > (v2(T)+log2(bound_theta))/8
def odd_part_kill_range(r_min=5, r_max=40):
    """For T=r!, show odd(T) > (v2(T) + log2(3*(r+3)^10))/8 for large r."""
    results = []
    for r in range(r_min, r_max + 1):
        T = fact(r)
        ov = odd_part(T)
        vt = v2(T)
        # generous theta bound: 3 (r+3)^10 as H3 analogue of 3m^7
        m = r + 3  # rough
        log_theta = math.log2(3 * m**10)
        B_max = (vt + log_theta) / 8
        kill = ov > B_max
        results.append((r, ov, B_max, kill, vt))
    return results


print("=== Odd-part kill for T=r! (H3-style bound) ===")
for row in odd_part_kill_range():
    r, ov, Bmax, kill, vt = row
    if r <= 12 or not kill or r % 5 == 0:
        print(f"r={r}: odd(T)={ov}, Bmax≈{Bmax:.2f}, kill={kill}, v2(T)={vt}")

first_kill = next(r for r, ov, Bmax, kill, vt in odd_part_kill_range() if kill)
print(f"First r with kill: {first_kill}")

# For H3, the deep factorial is (i)! or (i-1)! depending on packaging.
# If lowest changed slot is i, zero-deep below ⇒ T = i! ? 
# U_1 = a c_1 + 2, ..., actually prod_{k=1}^{i-1} U_k with c=0 is prod (k+1) = i!
# Yes T = i! for zero deep below i.

print("\n=== H3 zero-deep: T=i! with i≤m-3 ===")
print("For m≥8, lowest slot i≥1, if i≥6 then T=i! already kills by odd-part")
print("Residual: i≤5 (lowest change in bottom 5 slots), finite slot patterns")

# Enumerate pattern types for H3:
# (k,j,i) with m-1 ≥ k > j > i ≥ 1
# Gap signature (k-j, j-i)


def pattern_census(m_max=15):
    counts = Counter()
    for m in range(5, m_max + 1):
        for k in range(1, m):
            for j in range(1, k):
                for i in range(1, j):
                    # classify by whether i >= 6 (odd-part auto) 
                    tag = "i>=6" if i >= 6 else f"i={i}"
                    gaps = (k - j, j - i)
                    counts[(tag, gaps)] += 1
    return counts


print("\nPattern counts (tag, gaps):")
pc = pattern_census(12)
for k, v in sorted(pc.items(), key=lambda x: -x[1])[:30]:
    print(k, v)

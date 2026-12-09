"""
Analytic attack: v2(C*) = v2(σ) - v2(δ) with σ = NV - N'V' + L, δ = V' - V.

Goal: show this is ≤ 7 whenever C* > 0 (equivalently σ < 0 and δ > 0).
"""
import math
import sympy as sp


def v2(n):
    if n == 0:
        return 999
    n = abs(int(n))
    v = 0
    while n % 2 == 0:
        n //= 2
        v += 1
    return v


def v2_fact(n):
    """v2(n!) = floor(n/2)+floor(n/4)+..."""
    v = 0
    p = 2
    while p <= n:
        v += n // p
        p *= 2
    return v


print("v2(k!) for k=1..20:", [v2_fact(k) for k in range(1, 21)])
print("v2(k!)>=8 first at k=", next(k for k in range(1, 30) if v2_fact(k) >= 8))

# U_s = (m+1)c + s + 1
# Case m odd: a even, U_s ≡ s+1 (mod 2): odd iff s even
# Case m even: a odd, U_s ≡ c + s + 1 (mod 2)

# δ = V' - V = U'i U'j U'k - Ui Uj Uk
# Factor: δ = U'i U'j (U'k - Uk) + U'i Uk (U'j - Uj) + ... (standard)
# Or: δ / a has content since U' - U = a(c'-c) for same slot.

# For a SINGLE slot change of digit by Δc at slot s:
# ΔU = a Δc, so v2(ΔU) = v2(a) + v2(Δc)

# For THREE slot changes:
# V' - V = prod U' - prod U
# = sum of terms with at least one ΔU
# Leading: each single change contributes (prod others) * a Δc_s

a, ci, cip, cj, cjp, ck, ckp = sp.symbols("a ci cip cj cjp ck ckp", integer=True)
Ui, Uj, Uk = a * ci + sp.symbols("si") + 1, a * cj + sp.symbols("sj") + 1, a * ck + sp.symbols("sk") + 1
# Better use explicit:
si, sj, sk = sp.symbols("si sj sk", integer=True)
Ui = a * ci + si
Uj = a * cj + sj
Uk = a * ck + sk
Uip = a * cip + si
Ujp = a * cjp + sj
Ukp = a * ckp + sk
# Here si means s+1

V = Ui * Uj * Uk
Vp = Uip * Ujp * Ukp
delta = sp.expand(Vp - V)
print("delta=", delta)
# Factor a out:
print("delta/a=", sp.factor(delta / a))

# delta = a * (explicit polynomial in digits and si,sj,sk)
# So v2(δ) ≥ v2(a) = v2(m+1)

print("\n=== v2(δ) ≥ v2(m+1) always ===")
# Therefore v2(C*) = v2(σ) - v2(δ) ≤ v2(σ) - v2(m+1)

# If we can show v2(σ) ≤ 7 + v2(m+1), done.
# Or: σ = NV - N'V' + L is divisible by a? 

# L = (Q-Q'-2m(N-N'))/Π
# Q involves products of U's; Q-Q' likely divisible by a as well when digits change.

# Check empirically: v2(δ) vs v2(m+1) and v2(σ)


def check_v2_delta(m_max=10):
    import itertools

    def U(a, c, k):
        return a * c + k + 1

    rows = []
    for m in range(5, m_max + 1):
        a = m + 1
        for i, j, k in [(1, 2, 3), (2, 3, 4), (m - 3, m - 2, m - 1)]:
            if i < 1 or k >= m or not (i < j < k):
                continue
            for ci, cip in itertools.product(range(min(i, 2) + 1), repeat=2):
                if ci == cip:
                    continue
                for cj, cjp in itertools.product(range(min(j, 2) + 1), repeat=2):
                    if cj == cjp:
                        continue
                    for ck, ckp in itertools.product(range(min(k, 2) + 1), repeat=2):
                        if ck == ckp:
                            continue
                        V = U(a, ci, i) * U(a, cj, j) * U(a, ck, k)
                        Vp = U(a, cip, i) * U(a, cjp, j) * U(a, ckp, k)
                        d = Vp - V
                        if d == 0:
                            continue
                        rows.append((m, v2(a), v2(d), v2(d) >= v2(a)))
    return rows


rows = check_v2_delta()
print("v2(δ)>=v2(a) always?", all(r[3] for r in rows), "checked", len(rows))
print("min v2(δ)-v2(a):", min(r[2] - r[1] for r in rows))

# STRONGER: since δ = a * δ1, C* = σ/(V-V') = σ/(-δ) = -σ/(a δ1)
# For C* to be integer, a δ1 | σ.
# v2(C*) = v2(σ) - v2(a) - v2(δ1)

# Now σ = NV - N'V' + L
# N = sum c_r r! is integer; if we factor a from L and from NV-N'V'?

# NV - N'V' = N a(...)+ ... not obviously divisible by a.

print("\n=== On actual secondary hits, factor a from δ and σ ===")
# From earlier hit data:
# m=6 a=7 odd: v2(a)=0, so no forced 2 from a
# m=9 a=10: v2(a)=1, v2(D)=3, so v2(δ1)=2
# m=7 a=8: v2(a)=3, v2(D)=3, v2(δ1)=0

# When a is odd (m even), v2(a)=0, need other sources for v2(δ).
# When a ≡ 0 mod 256, v2(a)≥8, then v2(δ)≥8, and if v2(σ) is not much larger,
# v2(C*) = v2(σ)-v2(δ) could be small (even negative meaning C* not integer — contradiction)
# So for m = 256t - 1, a=256t, v2(a)≥8, forcing v2(δ)≥8.
# Then C* integer ⇒ v2(σ)≥8, and v2(C*)=v2(σ)-v2(δ)≤ v2(σ)-8.
# Need upper bound on v2(σ).

# KEY for m even (a odd): need different 2-adic input.
# U_s = a c + s + 1 with a odd: v2(U_s) = v2(c + s + 1) if that's the only even part... 
# U_s even iff c+s+1 even iff c ≡ s (mod 2)? c + s + 1 even iff c+s odd iff c ≢ s (mod 2).

print("Done scaffolding")

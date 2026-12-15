"""Exact: s(M + C Pn) + 36 a2^2 C zeta = K Bp; factor M+C Pn."""
import sympy as sp

a2, n, s, zeta, K = sp.symbols("a2 n s zeta K", integer=True)
C = 24 * a2 - 1
Bp = 4 * a2 * n - 1
M = (3 * a2 - 1) * (4 * a2 - 1) * (12 * a2 - 5) * (12 * a2 - 1)
Pn = 12 * a2**2 * (1 - n) - 317 * a2 + 5

comb = sp.expand(M + C * Pn)
print("M+C*Pn=", comb)
print("factored=", sp.factor(comb))

# Linear in n: collect
print("collect n:", sp.collect(comb, n))

# Write comb = A + B n, then s(A+B n) + 36 a2^2 C zeta = K (4 a2 n - 1)
# s A + s B n + 36 a2^2 C zeta = 4 a2 K n - K
# Collect n: n (s B - 4 a2 K) + (s A + 36 a2^2 C zeta + K) = 0
# Since this must hold for the specific n, not as poly identity.
# Use: n from Bp: 

# From Num = K Bp:
# s M + eps C = K Bp
# eps = s Pn + 36 a2^2 zeta
# Solve for K and zeta relationship with n eliminated via rem.

# ALREADY KNOW: Bp|Num ⇔ rem=0 where rem = s M + eps C... circular.

# NEW APPROACH: use that vf1 form ties n into vf1:
# vf1 = 12 a2 s (n-1) + 317 s - 36 a2 zeta
# And v = -120 s + 24 a2 vf1
# On secondary locus we need v ≠ 0, i.e. vf1 ≠ 5 s / a2
# But eps = 5s - a2 vf1 ≠ 0 iff vf1 ≠ 5s/a2. Same.

# For factoradic Y to exist we need a|H4 i.e. 3|t i.e. Bp|H4 and 3|t.
# Maybe skip R and go to H4/t directly with factorial.

# SIZE KILL with N ≥ (m-1)!:
# From kappa ≡ 960 s (mod a), |v| ≤ a-5, packaging.
# If Bp | (s M + eps C) with 0<|eps|<a2/2, then
# |K| = |s M + eps C| / Bp ≈ |s| M / Bp

# B = 3 Bp = 3(4 a2 n - 1) = 12 a2 n - 3 = a n - 3
# UniqueVal: B = U_{m-3} ≤ a(m-3) + (m-2)
# Factoradic value contribution involving B is about B * (m-3)! 
# N ≥ (m-1)! 

# From q_B = -H/(4B) * a1 or similar knife identities...

# Let me look at what r0 obstruction means numerically for large m
# r = R/something, Bp|r, |r| ~ |s| M /(3 a2) ~ |s| * 576 a2^3
# Bp = 4 a2 n - 1 ≤ 4 a2 (m-2) ≈ 48 a2^2
# So Bp can divide r0 if r0/Bp is integer, |r0/Bp| ~ |s|*576 a2^3 / (4 a2 n) = |s|*144 a2^2 / n

# For off-census: r = r0 + O(a2) from eps, still Bp must divide this.
# Packaging: if Bp doesn't divide r0, the error O(a2) must make up the difference rho = r0 mod Bp, so |rho| ≤ O(a2) * coeff = O(a2)*C/a2 wait = O(12 a2^2) as before.

# LEMMA (factorial): M = (3a2-1)(4a2-1)(m-4)m with m=12a2-1.
# Note (m)! = m(m-1)(m-2)(m-3)(m-4)! 
# And a = m+1 = 12 a2, m-1 = 12 a2 - 2, etc.
# c4 = 960 = 4 * !3 * 5! 

# Try: show that for d=gcd(Bp,M), Bp' = Bp/d, the condition Bp'|s forces |Bp'|≤|s|<m,
# AND the remaining divisibility for eps requires eps ≡ something with |something|≥a2/2
# unless eps=0.

def lemma_structure(a2_max=100):
    """Classify all window+vf1+Bp|Num by d=gcd(Bp,M) and Bp'."""
    import math
    from collections import Counter

    def centered(a, m):
        r = a % m
        if r > m - r:
            r -= m
        return r

    results = Counter()
    examples = []
    for a2v in range(1, a2_max + 1):
        if a2v % 3 == 0:
            continue
        Mv = (3 * a2v - 1) * (4 * a2v - 1) * (12 * a2v - 5) * (12 * a2v - 1)
        mv = 12 * a2v - 1
        Cv = 24 * a2v - 1
        mod = 36 * a2v * a2v
        for nv in range(1, mv):
            Bp = 4 * a2v * nv - 1
            if Bp <= 0 or Bp % 3 == 0:
                continue
            dM = math.gcd(Bp, abs(Mv))
            Bp_p = Bp // dM
            Pn = 12 * a2v * a2v * (1 - nv) - 317 * a2v + 5
            # brute s for window — only if ||s Pn||_mod < a2/2
            # Use step approach for eps=0 first; for eps≠0 use inv if possible
            gP = math.gcd(abs(Pn), mod)
            # Check all s where centered(s*Pn,mod) small — expensive
            # Optimize: for a2 large, mod=36 a2^2 >> m=12a2, at most few s per eps
            if gP > a2v / 2:
                step = mod // gP
                s_list = []
                if step < mv:
                    for t in range(1, (mv - 1) // step + 1):
                        s_list += [t * step, -t * step]
                eps_for_s = {sv: 0 for sv in s_list}
            else:
                eps_for_s = {}
                Pn1 = Pn // gP
                mod1 = mod // gP
                base = Pn1 % mod1
                if math.gcd(base, mod1) != 1:
                    continue

                def egcd_inv(a, m):
                    t, newt = 0, 1
                    r, newr = m, a % m
                    while newr:
                        q = r // newr
                        t, newt = newt, t - q * newt
                        r, newr = newr, r - q * newr
                    return None if r > 1 else t % m

                inv = egcd_inv(base, mod1)
                if inv is None:
                    continue
                maxk = int((a2v / 2 - 1e-12) / gP)
                for ke in range(-maxk, maxk + 1):
                    eps = ke * gP
                    s0 = ((ke) * inv) % mod1
                    t_max = max(1, mv // mod1 + 2)
                    for t in range(-t_max, t_max + 1):
                        sc = s0 + t * mod1
                        if 0 < abs(sc) < mv and centered(sc * Pn, mod) == eps:
                            eps_for_s[sc] = eps

            for sv, eps in eps_for_s.items():
                if (5 * sv - eps) % a2v != 0:
                    continue
                Num = sv * Mv + eps * Cv
                if Num % Bp != 0:
                    continue
                vf1 = (5 * sv - eps) // a2v
                v = -120 * sv + 24 * a2v * vf1
                key = (
                    "v0" if v == 0 else "vnz",
                    "e0" if eps == 0 else "enz",
                    "Bp_p=1" if Bp_p == 1 else ("Bp_p<=m" if Bp_p < mv else "Bp_p>m"),
                )
                results[key] += 1
                if v != 0 or eps != 0:
                    examples.append((a2v, nv, sv, eps, v, Bp, dM, Bp_p))
    return results, examples


r, ex = lemma_structure(60)
print("results:", r)
print("examples enz or vnz:", len(ex))
for e in ex[:20]:
    print(e)

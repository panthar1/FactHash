"""
KEY LEMMA: Rem := 12 a2 C zeta + s coeff_s is independent of n.
Bp|Inner ⇔ Bp|Rem.  Hence either Rem=0 or |Bp|≤|Rem|.

Under |eps|<a2/2 (bad cong), evaluate Rem and seal.
"""
import math
import sympy as sp

a2, s, zeta, eps = sp.symbols("a2 s zeta eps", integer=True)
C = 24 * a2 - 1
coeff_s = 576 * a2**3 - 528 * a2**2 - 2328 * a2 + 111
# Wait, Rem from rho6 was for 2*Inner. Use paren form which is cleaner:
# paren = 4 a2 C zeta + s * coeff_p
coeff_p = 192 * a2**3 - 176 * a2**2 - 776 * a2 + 37
# Note Rem_inner = 3 * (something related): from rho6 Rem = 3*(192 a2^3 s - ... + 96 a2^2 zeta ...)
# Actually 12 a2 C = 12 a2 (24 a2 - 1) = 288 a2^2 - 12 a2
# And paren uses 4 a2 C = 96 a2^2 - 4 a2
# Relation: Rem_2Inner = 3 * paren? Check:
# 3 * paren = 12 a2 C zeta + 3 s coeff_p
# 3 coeff_p = 576 a2^3 - 528 a2^2 - 2328 a2 + 111 = coeff_s. YES!
# Rem = 3 * paren. So Bp|paren ⇔ Bp|Rem.

paren = 4 * a2 * C * zeta + s * coeff_p

# With eps = s Pn + 36 a2^2 zeta, but Pn depends on n!
# For Rem/paren independent of n — zeta is free integer here.
# The n-dependence of the LOCUS is only through which zeta is forced by |eps|<a2/2 with Pn(n).

# CASE Rem=0: paren=0: zeta = -s coeff_p / (4 a2 C)
# Need 4 a2 C | s coeff_p

print("=== Case paren=0 ===")
# zeta = -s coeff_p / (4 a2 C)
# eps = s Pn + 36 a2^2 zeta = s Pn - 36 a2^2 s coeff_p / (4 a2 C)
# = s Pn - 9 a2 s coeff_p / C
# For this to be integer with |eps|<a2/2:

# Multiply: C eps = s C Pn - 9 a2 s coeff_p
# When paren=0 and Bp|paren automatic!

# So EVERY n with 3∤Bp would satisfy Bp|paren when paren=0!
# Then the only remaining constraints are |eps|<a2/2 and bad cong and vf1.

# Compute eps when paren=0:
# zeta = -s coeff_p/(4 a2 C)
# Need this integer: 4 a2 C | s coeff_p

coeff_mod_C = sp.rem(sp.Poly(coeff_p, a2), sp.Poly(C, a2))
print("coeff_p mod C =", coeff_mod_C)  # as poly rem

# Eval coeff_p at a2=1/24:
print("coeff_p(1/24)=", sp.simplify(coeff_p.subs(a2, sp.Rational(1, 24))))

# 4 a2 C | s coeff_p
# gcd(4 a2 C, coeff_p) determines forced divisors of s

g = sp.gcd(coeff_p, 4 * a2 * C)
print("gcd(coeff_p, 4 a2 C)=", g)

# Direct integer scan: when is paren=0 achievable in window?
def scan_paren0(a2_max=100):
    hits = []
    for a2v in range(1, a2_max + 1):
        if a2v % 3 == 0:
            continue
        Cv = 24 * a2v - 1
        cp = 192 * a2v**3 - 176 * a2v**2 - 776 * a2v + 37
        den = 4 * a2v * Cv
        mv = 12 * a2v - 1
        # zeta = -s cp / den ∈ Z ⇒ s cp ≡ 0 (mod den)
        g0 = math.gcd(cp, den)
        # s * (cp/g0) ≡ 0 (mod den/g0); gcd(cp/g0, den/g0)=1 ⇒ (den/g0)|s
        step = den // g0
        if step >= mv:
            continue  # no nonzero s in range with paren=0
        for t in range(1, (mv - 1) // step + 1):
            for sv in (t * step, -t * step):
                if abs(sv) >= mv:
                    continue
                if (sv * cp) % den != 0:
                    continue
                zetav = -((sv * cp) // den)
                # For each n, check |eps|<a2/2 with this zeta (eps depends on n via Pn!)
                for nv in range(1, mv):
                    Bp = 4 * a2v * nv - 1
                    if Bp <= 0 or Bp % 3 == 0:
                        continue
                    Pn = 12 * a2v * a2v * (1 - nv) - 317 * a2v + 5
                    epsv = sv * Pn + 36 * a2v * a2v * zetav
                    if abs(epsv) >= a2v / 2:
                        continue
                    if (5 * sv - epsv) % a2v != 0:
                        continue
                    vf1 = (5 * sv - epsv) // a2v
                    v = -120 * sv + 24 * a2v * vf1
                    hits.append((a2v, nv, sv, epsv, v, zetav))
    return hits


h0 = scan_paren0(80)
print("paren=0 window hits:", len(h0))
print("v=0:", sum(1 for h in h0 if h[4] == 0), "v≠0:", sum(1 for h in h0 if h[4] != 0))
print("eps=0:", sum(1 for h in h0 if h[3] == 0), "eps≠0:", sum(1 for h in h0 if h[3] != 0))
for h in h0[:15]:
    print(h)

print("\n=== Case paren≠0: |Bp|≤|paren| ===")
# Under window, |paren| = |4 a2 C zeta + s coeff_p|
# zeta ≈ zeta0 = s(n-1)/3 + s(317a2-5)/(36 a2^2)
# paren ≈ 4 a2 C * zeta0 + s coeff_p = paren0 from uv
# paren0 = s M / (9 a2)   [from uv: 9 a2 paren0 ≡ s M mod Bp, and rem=sM]

# Exact at zeta0 (rational):
n_sym = sp.symbols("n", integer=True)
zeta0 = s * (n_sym - 1) / 3 + s * (317 * a2 - 5) / (36 * a2**2)
paren0 = sp.simplify(paren.subs(zeta, zeta0))
print("paren0=", sp.factor(sp.together(paren0)))
# Should be s M / (9 a2) independently of n!
print("paren0 * 9 a2 / (s M)=", sp.simplify(paren0 * 9 * a2 / (s * (3*a2-1)*(4*a2-1)*(12*a2-5)*(12*a2-1))))

# So at exact center, paren0 = s M / (9 a2)
# |paren0| ≈ |s| * 1728 a2^4 / (9 a2) = |s| * 192 a2^3
# |Bp| ≤ |paren| ≈ |paren0| since delta correction is 4 a2 C * delta with |delta|<1/(72 a2)
# Correction: |4 a2 C delta| < 4 a2 * 24 a2 * 1/(72 a2) = 96 a2^2 / (72 a2) = 4 a2 / 3
# So |paren| ≥ |paren0| - 4a2/3 (if same sign) or could cancel!

# CANCELLATION DANGER: if paren0 is small, correction could zero it.
# But |paren0| = |s M|/(9 a2) ≥ M/(9 a2) ≈ 192 a2^3 >> 4a2/3 for a2≥1.
# UNLESS s M is such... |s|≥1, |M| = |(3a2-1)(4a2-1)(12a2-5)(12a2-1)|
# For a2=1: M=2*3*7*11=462, |paren0|=462/9=51.333, correction<4/3, OK
# Always |paren0| ≥ M/(9a2) ≥ (for a2≥1) 462/9 > 4a2/3.

def min_M_over_9a2(a2v):
    M = abs((3*a2v-1)*(4*a2v-1)*(12*a2v-5)*(12*a2v-1))
    return M / (9 * a2v)

for a2v in range(1, 6):
    print(f"a2={a2v}: |paren0|_min={min_M_over_9a2(a2v):.2f}, corr_max={4*a2v/3:.2f}")

# Therefore |paren| ≥ |paren0| - 4a2/3 ≥ M/(9a2) - 4a2/3 > 0
# and paren ≠ 0 in the window!
# Wait: zeta is INTEGER near zeta0, so paren at integer zeta, not at zeta0.
# |zeta - zeta0| < 1/(72 a2) for window — if this holds, zeta = round(zeta0) and
# |paren - paren0| = |4 a2 C| |zeta-zeta0| < 4a2/3.
# Yes |paren| ≥ |paren0|-4a2/3 > 0. So paren≠0 always in window when |s|≥1!

# THEN: Bp|paren with paren≠0 ⇒ |Bp| ≤ |paren| ≤ |paren0| + 4a2/3 ≤ |s|M/(9a2) + 4a2/3
# ≤ (m-1) M/(9a2) + 4a2/3

# But this always holds for small n! E.g. n=1, Bp=4a2-1 << 192 a2^3.
# So NO contradiction from size alone when paren≠0 — Bp can easily divide a large paren.

# UNLESS: we use that paren is FIXED (independent of n) and Bp=4a2 n-1 varies with n,
# so n = (Bp+1)/(4a2) with Bp|paren means Bp is a divisor of the fixed paren!
# YES: for fixed (a2,s,zeta), paren is a fixed integer P.
# Bp|P means 4a2 n - 1 is a divisor of P.
# So n = (d+1)/(4a2) for some divisor d of P.
# Combined with UniqueVal digit feasibility and bad cong window — finite check per (a2,s,zeta).

# FACTORIAL: |P| = |paren| ≤ |s|M/(9a2) + 4a2/3 ≈ O(a2^4) since |s|<12a2, M=O(a2^4), wait
# |s|M/(9a2) = O(a2 * a2^4 / a2) = O(a2^4)
# Number of divisors is small; n = (d+1)/(4a2) must be integer in 1..m-2.

print("\n=== Divisor packaging ===")
# Algorithm: for each a2, s, zeta with |eps| window for SOME n satisfying bad cong:
# Actually n enters eps via Pn. So order is: pick a2, n, s with window; compute zeta, paren; check Bp|paren.

# Analytic: paren = 4 a2 C zeta + s coeff_p
# Bp|paren, Bp=4a2 n-1
# Also zeta = (eps - s Pn)/(36 a2^2) with |eps|<a2/2
# Pn = 12 a2^2 (1-n) - 317 a2 + 5
# zeta = (eps - s(12 a2^2 (1-n)-317 a2+5))/(36 a2^2)
# = eps/(36 a2^2) - s(1-n)/3 + s(317 a2-5)/(36 a2^2)

# Plug into paren and use Bp|paren:
# This recovers Num condition.

# STRONGER FACTORIAL LINK:
# m = 12 a2 - 1 divides M, and (m-1)! is huge.
# B = a n - 3 = 12 a2 n - 3 = 3(4 a2 n - 1) = 3 Bp
# The factoradic digit at position m-3 is c = n-1, and the contribution is U * (m-3)!
# with U = B.

# From knife q_B + 10 s = -a1 H / B
# |q_B| related to Y r etc.

# Let me try proving paren=0 is the ONLY possibility compatible with window,
# by showing |Bp| > |paren| for... no that's false for small n.

# ALTERNATE: express required eps from Bp|Num:
# eps ≡ -s M * C^{-1} (mod Bp/d) 
# and show this eps cannot lie on the bad-cong lattice except when ≡0.

print("\n=== Direct: required eps vs bad lattice ===")
# For d=gcd(C,Bp)=1: eps_need = centered(-s M * inv(C) , Bp)
# Bad lattice for fixed s,n: eps ∈ {s Pn + 36 a2^2 zeta : zeta∈Z} ∩ (-a2/2, a2/2)
# At most ONE such eps (since spacing 36 a2^2 >> a2).
# That unique candidate is eps_bad = centered(s Pn, 36 a2^2)
# Need eps_bad ≡ eps_need (mod Bp) with both in (-a2/2,a2/2), so eps_bad = eps_need
# (because |eps_bad|,|eps_need|<a2/2 and Bp ≥ 4a2-1 ≥ a2 for a2≥1, 
#  wait Bp ≥ a2, so two numbers in (-a2/2,a2/2) congruent mod Bp must be EQUAL).

# THEOREM: If Bp ≥ a2, then eps_bad = eps_need is the only possibility,
# i.e. s Pn_centered = -s M C^{-1}_centered, both small.
# I.e. s M + eps_bad C ≡ 0 (mod Bp) with eps_bad = centered(s Pn, 36 a2^2).

# When does centered(s Pn, 36 a2^2) equal the needed value?

# Since spacing of bad lattice is 36 a2^2, and |eps|<a2/2,
# eps_bad is UNIQUE if it exists.
# Condition for existence: ||s Pn / (36 a2^2)|| < 1/(72 a2).

# Now: s M + centered(s Pn, 36 a2^2) * C ≡ 0 (mod Bp)

# Write s Pn = Q * 36 a2^2 + eps, |eps|<a2/2
# Actually for the minimizing: eps = s Pn - 36 a2^2 round(s Pn/(36 a2^2))

# Use: M + Pn * C / something...

# From earlier comb = M + C Pn = 6 a2 * (288 a2^3 - 48 a2^2 n - 264 a2^2 + 2 a2 n - 1152 a2 + 55)
# Num = s M + eps C = s M + (s Pn - 36 a2^2 zeta_round_related) C
# = s(M + C Pn) - 36 a2^2 C * round_zeta
# = s * 6 a2 * Inner0(n) - 36 a2^2 C zeta
# where Inner0 is the paren-related form without zeta.

comb = M + C * Pn
print("comb=", sp.factor(sp.expand(comb)))

# Num = s*comb - 36 a2^2 C zeta
# Bp|Num 
# comb = 6 a2 * F(n) with F linear in n
F = sp.factor(sp.expand(comb / (6 * a2)))
print("F=", F)
# F = 288 a2^3 - 48 a2^2 n - 264 a2^2 + 2 a2 n - 1152 a2 + 55
# = (2 a2 - 48 a2^2) n + (288 a2^3 - 264 a2^2 - 1152 a2 + 55)
# = 2 a2 (1 - 24 a2) n + G

# Num = 6 a2 s F - 36 a2^2 C zeta
# = 6 a2 [ s F - 6 a2 C zeta ]
# Bp|Num ⇔ Bp|(s F - 6 a2 C zeta) since gcd(6a2,Bp)=1

# s F - 6 a2 C zeta = s * 2 a2 (1-24 a2) n + s G - 6 a2 C zeta
# = s (1-24 a2)/2 * (4 a2 n) + s G - 6 a2 C zeta   [if we multiply carefully]
# ≡ s (1-24 a2)/2 + s G - 6 a2 C zeta  (mod Bp)  [using 4a2 n≡1]
# Multiply by 2: need Bp|(2s F - 12 a2 C zeta) etc.

# Set 4 a2 n = 1 in F:
F_red = sp.simplify(F.subs(n, 1/(4*a2)))
print("F_red=", F_red)
# s F_red - 6 a2 C zeta ≡ 0 (mod Bp)? Not quite due to the half.

# Exact integer division:
# s F - 6 a2 C zeta = s*2a2(1-24a2)*n + sG - 6a2 C zeta
# = [s(1-24a2)/2] * (4 a2 n - 1) + s(1-24a2)/2 + sG - 6a2 C zeta
# = [s(1-24a2)/2] Bp + [s(1-24a2)/2 + sG - 6a2 C zeta]

# For this to be integer and the quotient to work: s(1-24a2) must be even — 
# 1-24a2 is odd, so s even? That can't be always.
# 2a2(1-24a2)n is always integer; don't split as /2.

# Write: 2a2(1-24a2)n = (1-24a2)/2 * (4a2 n) only when... 
# (1-24a2) is odd, 4a2 n = Bp+1, so 2a2(1-24a2)n = (1-24a2)(Bp+1)/2
# Need Bp+1 even: Bp=4a2 n-1 odd, Bp+1 even. Yes!
# (Bp+1)/2 = 2 a2 n integer.
# 2a2(1-24a2)n = (1-24a2) * 2 a2 n = (1-24a2)(Bp+1)/2

# s F - 6a2 C zeta = s(1-24a2)(Bp+1)/2 + s G - 6a2 C zeta
# = s(1-24a2)/2 * Bp + s(1-24a2)/2 + s G - 6a2 C zeta

# For s odd, s(1-24a2)/2 is half-integer (odd*odd/2).
# But left side is integer, so the half-integers must cancel.
# s(1-24a2)/2 + s G = s [ (1-24a2)/2 + G ]
# G = 288 a2^3 - 264 a2^2 - 1152 a2 + 55
# (1-24a2)/2 + G = 288 a2^3 - 264 a2^2 - 1152 a2 + 55 + 1/2 - 12 a2
# = 288 a2^3 - 264 a2^2 - 1164 a2 + 111/2
# Still half-integer. Times s: if s odd, half-integer; if s even, integer.
# Plus -6a2 C zeta integer. And s(1-24a2)/2 * Bp: Bp odd, same parity issue.
# Sum: both terms have s(1-24a2)/2 * (Bp+1) structure — total is integer always.

# Integer form:
# s F - 6a2 C zeta = s(1-24a2)*2 a2 n + s G - 6a2 C zeta
# = s(1-24a2)(Bp+1)/2 + s G - 6a2 C zeta
# = Bp * s(1-24a2)/2 + s[(1-24a2)/2 + G] - 6a2 C zeta

# Multiply by 2 to clear:
# 2(s F - 6a2 C zeta) = Bp * s(1-24a2) + s(1-24a2 + 2G) - 12 a2 C zeta
# Bp divides left (iff Bp|sF-6a2 C zeta, Bp odd so Bp doesn't divide 2 issue: 
# Bp|X iff Bp|2X) since gcd(Bp,2)=1.
# So Bp | [s(1-24a2 + 2G) - 12 a2 C zeta]

fixed = sp.expand(1 - 24 * a2 + 2 * (288 * a2**3 - 264 * a2**2 - 1152 * a2 + 55))
print("1-24a2+2G=", fixed)
print("factored=", sp.factor(fixed))
# Bp | (s * fixed - 12 a2 C zeta)

# fixed should relate to coeff
# Condition: 12 a2 C zeta ≡ s * fixed (mod Bp)
# But this must hold with the SAME Bp that appears in n, while left side's 
# 12 a2 C zeta + ... wait.

# Since left s*fixed - 12 a2 C zeta is INDEPENDENT of n (fixed doesn't have n!),
# we again get: Bp divides a fixed integer P* = s*fixed - 12 a2 C zeta.

Pstar_form = s * fixed - 12 * a2 * C * zeta
print("P*=", sp.factor(Pstar_form))

# Compare to paren: paren = 4 a2 C zeta + s coeff_p
# P* = -3 * paren? 
# -3 paren = -12 a2 C zeta - 3 s coeff_p
# Need fixed = -3 coeff_p? 
print("fixed + 3 coeff_p=", sp.expand(fixed + 3 * coeff_p))
# Should be 0 if P* = -3 paren

"""General gap-g: a|d1 forces v; N_H mod a for arbitrary middles; F|W0 kill."""
import sympy as sp
import math

# For prime a, a|H_g iff N_H ≡ 0 (mod a), with N_H = -m kappa + s_M v + s L' M_g
# M_g = product of middle U's
# s_M = Horner of middles
# v ≡ (-1)^{g+1} (g+1)! s (mod a) from a|d1
# L' ≡ anything in range for the lower digit

# Key insight: W0 := -m kappa + v, and expanding N_H = W0 + (terms with middles).
# Cascade: lowest middle F divides W0 for N_H to be divisible by M_g.

# For ANY factoradic F = U_{m-g} in [1, a-g]:
# F|W0 is required.
# kappa = 2 d1/a with d1 = s*P + v, P=(a-2)...(a-1-g)
# W0 = -m*(2(sP+v)/a) + v = (-2 m (sP+v) + a v)/a

a, s, vf = sp.symbols("a s vf", integer=True)

for gval in [3, 4, 5]:
    sign = (-1) ** (gval + 1)
    fact = math.factorial(gval + 1)
    # P = (a-2)(a-3)...(a-1-g) = (a-2)...(a-(g+1))
    P = 1
    for j in range(2, gval + 2):
        P *= a - j
    P = sp.expand(P)
    v = sign * fact * s + a * vf
    m = a - 1
    d1 = s * P + v
    W0 = sp.together(-(m) * (2 * d1 / a) + v)
    print(f"\n=== g={gval} ===")
    print("W0=", sp.factor(sp.together(W0)))
    # W0 = -(a-2)*Stuff / 1 typically
    # Stuff = 2*s*(...) + vf-like
    # For F|W0 with 1<=F<=a-g: 
    # Note W0 = -(a-2) * (2 s Q + vf) for some Q from the pattern
    # gcd(F, a-2): F<=a-g <a-2 for g>=3? a-g vs a-2: a-g < a-2 for g>2. Yes F <= a-g <= a-3 for g>=3.
    # So gcd(F,a-2)|gcd(a-g,a-2)=gcd(g-2,a-2).

# Critical: with ALL-MAX we got F=a-g | W0 => v=0.
# With NON-MAX F < a-g, F|W0 may still force constraints on vf.

# Uniform approach using factorial: |W0| = |(a-2)(2s Q + vf)|
# From closed form W0 = -(a-2)*(2s Q + vf) where Q is the polynomial from P
# |vf| = |v - sign*fact*s|/a <= (a-5)/a + fact*|s|/a < 1 + fact
# Actually |v|<=a-5 so |a vf| = |v - sign fact s| <= a-5 + fact (a-1)
# |vf| <= fact + O(1)

# For F|W0 with F>1: 
# W0 = -(a-2)(2s Q + vf). Let inner = 2s Q + vf.
# |inner| ≈ 2s Q, Q ~ a^{g-1} from degree of P/(a-2) or similar.

# DIGIT-FEASIBILITY PLUS: any middle digit U_k satisfies 1<=U_k<=k+1.
# The cascade divides by each middle in turn. 
# Lowest F=U_{m-g}<=a-g.
# W0 must be 0 mod F.

# From gap-g formula W0=-(a-2)*inner(vf,s,a)
# Prove: inner ≡ vf - gamma_g s (mod a-g), same as before!
# Then F|W0 and F|(a-g)? Not necessarily.

# ALTERNATIVE KILL for non-max: use that kappa from packaging for secondary
# must also satisfy the C8 / factorial N bounds - jump to H>=3.

print("\n=== H>=3 factorial approach sketch ===")
# Hamming-H with H>=3: differ in H slots
# N-N' divisible by min factorial of differing slots
# Secondary P-P' | (N-N')(P'-2m)+(Q-Q')
# |P-P'| >= a * (product of shared U's) * (product of diffs)
# For zero-deep Hamming-3 at top slots, use c_g style with 2 gaps

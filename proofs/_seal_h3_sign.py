"""
C*<0 for H3 zero-deep with product reversal.

C* = N + ((N-Np)(Pp-2m)+(Q-Qp))/(P-Pp)
Reversal + N>Np ⇒ P<Pp ⇒ den = P-Pp < 0.

C* < 0  ⇔  N(P-Pp) + (N-Np)(Pp-2m) + (Q-Qp)  has the same sign as (P-Pp) (<0)
⇔  N(P-Pp) + (N-Np)(Pp-2m) + (Q-Qp) < 0   [multiply by den<0 reverses? wait]

C* = [N(P-Pp) + (N-Np)(Pp-2m) + (Q-Qp)] / (P-Pp)
= Numerator / den.

C* < 0 iff Numerator and den have opposite signs.
den < 0, so need Numerator > 0 for C*<0.

Expand Numerator:
N(P-Pp) + (N-Np)(Pp-2m) + (Q-Qp)
= NP - N Pp + N Pp - Np Pp - 2m(N-Np) + Q - Qp
= NP - Np Pp - 2m(N-Np) + Q - Qp
= (NP + Q) - (Np Pp + Qp) - 2m(N-Np)

So need (NP+Q) - (Np Pp + Qp) > 2m(N-Np)

Define κ0(digits) related: in the seed-n=0 case, κ = Q + n(P-2m), so at n=0, κ=Q.
Not quite NP+Q.

Note FactHash coeMult structure: the full product form might give
S := nP + Q as a Horner state.

At the factoradic N itself as seed? Different.

NP + Q = N * prod U + Q_horner.

Try: prove NP + Q > Np Pp + Qp + 2m(N-Np) under H3 zero-deep reversal.
"""
import math
import itertools
import sympy as sp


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


def numerator(N, Np, P, Pp, Q, Qp, m):
    return N * (P - Pp) + (N - Np) * (Pp - 2 * m) + (Q - Qp)


# Verify on known hits that Numerator > 0 and den < 0
m = 6
a = 7
for (ci, cj, ck), (cip, cjp, ckp) in [((0, 3, 2), (1, 4, 0)), ((1, 0, 2), (2, 1, 0))]:
    d = [0] * (m + 1)
    dp = [0] * (m + 1)
    d[3], d[4], d[5] = ci, cj, ck
    dp[3], dp[4], dp[5] = cip, cjp, ckp
    N, Np = N_of(d, m), N_of(dp, m)
    P, Pp = P_of(d, m, a), P_of(dp, m, a)
    Q, Qp = Q_of(d, m, a), Q_of(dp, m, a)
    den = P - Pp
    num = numerator(N, Np, P, Pp, Q, Qp, m)
    print("den", den, "num", num, "C*", N + ((N - Np) * (Pp - 2 * m) + (Q - Qp)) // den)
    print("  NP+Q", N * P + Q, "NpPp+Qp", Np * Pp + Qp, "2m(N-Np)", 2 * m * (N - Np))
    print("  gap", (N * P + Q) - (Np * Pp + Qp) - 2 * m * (N - Np))

# Structural: Q = 1 + U_m + U_m U_{m-1} + ... (sum of trailing products)
# For zero cm and zero below i: Q and P factor.

print("\n=== Factor P and Q for zero-deep ===")
# P = U_m * U_{m-1} * ... * U_1 with U_r = r+1 for unchanged zero digits
# For unchanged slot r: U_r = r+1
# P = (prod_{r in changed} U_r) * (prod_{r not changed, r>=1} (r+1))
# = (prod changed U) * m! / (prod_{changed} (slot+1)? wait)
# prod_{r=1}^{m} (r+1) = 2*3*...* (m+1) = (m+1)! / 1 = (m+1)!
# No: prod_{k=1}^m U_k with c=0: prod (k+1) = 2*3*...*(m+1) = (m+1)!/1 = (m+1)!

# Actually 2*3*...*(m+1) = (m+1)! / 1 = (m+1)!
# Yes (m+1)! = 1*2*...* (m+1), so 2*...* (m+1) = (m+1)!/1 = (m+1)!.
# Wait /1 still (m+1)!. 2*...*(m+1) = (m+1)!/1 = (m+1)!. No: (m+1)!/1! = (m+1)!, 
# (m+1)! / 1 = (m+1)!. The product 2*3*...*(m+1) = (m+1)! / 1 = (m+1)!.
# Correct: 1*2*3*...*(m+1)=(m+1)!, so 2*3*...*(m+1)=(m+1)!/1=(m+1)!.
# Still wrong: /1 doesn't remove the 1. (m+1)!/1 = (m+1)!. 
# 2*3*...*(m+1) = (m+1)! / 1 = (m+1)!. 
# OH: (m+1)! = 1*2*3*...*(m+1), divide by 1 gives same. So 2*3*...*(m+1) = (m+1)!/1 = (m+1)!.
# That's incorrect arithmetic: 1*2*3=6, 2*3=6, so /1 works for removing leading 1 only if we divide by the leading 1:
# 2*3*...*(m+1) = (m+1)! / 1 = (m+1)!. Yes when the only missing factor is 1.
# YES: (m+1)! / 1 = (m+1)!, and 1*[2*3*...*(m+1)] = (m+1)!, so 2*3*...*(m+1)=(m+1)!.
# Correct!

# When we change slot s from 0 to c: U goes from (s+1) to a*c+(s+1)
# P / P_zero = prod_{changed} U_new / (slot+1)

P_zero = math.factorial(m + 1)  # for c_m=0? U_m = a*0+m+1 = m+1, product 2*3*...*(m+1)=(m+1)!
print("(m+1)! for m=6:", math.factorial(7), "P all-zero", P_of([0] * 7, 6, 7))

"""Uniform digit-feasibility for gap g>=3: all-max middles, F=a-g | W0 => v=0."""
import math
import sympy as sp

a, s, vf = sp.symbols("a s vf", integer=True)


def P_poly(a_sym, gval):
    p = 1
    for j in range(2, gval + 2):
        p *= a_sym - j
    return sp.expand(p)


for gval in [3, 4, 5, 6, 7]:
    P = P_poly(a, gval)
    sign = (-1) ** (gval + 1)
    fact_n = math.factorial(gval + 1)
    v = sign * fact_n * s + a * vf
    d1 = s * P + v
    kappa = sp.simplify(2 * d1 / a)
    W0 = sp.together(-(a - 1) * kappa + v)
    num, den = sp.fraction(W0)
    num = sp.expand(num)
    print(f"\n=== g={gval}, (g+1)!={fact_n}, v_sign={sign} ===")
    print("den=", den)
    print("W0=", sp.factor(W0))
    quo, rpoly = sp.div(sp.Poly(num, a), sp.Poly(a - gval, a), domain=sp.QQ[s, vf])
    rem = sp.factor(rpoly.as_expr())
    print("num mod (a-g)=", rem)
    # For gap 4 we had rem related to vf-30s. Extract coefficient of vf and s.
    rem_e = sp.expand(rpoly.as_expr())
    print("rem expand=", rem_e)

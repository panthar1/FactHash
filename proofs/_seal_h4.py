#!/usr/bin/env python3
"""Hamming >= 4 same-c_m: probe secondary / C* valuations for small m."""
from __future__ import annotations

import itertools
import math
from math import factorial as fac


def U(a: int, c: int, k: int) -> int:
    return a * c + k + 1


def eval_N(cs: list[int]) -> int:
    return sum(c * fac(k) for k, c in enumerate(cs, start=1))


def eval_PQ(cs: list[int], m: int):
    a = m + 1
    # cs[0]=c1 .. cs[m-1]=cm; UniqueVal descending from m
    us = [U(a, cs[k - 1], k) for k in range(1, m + 1)]
    # P = prod U, Q = Horner from high to low: mix
    P = 1
    for u in us:
        P *= u
    # Q Horner: (((0*Um+1)*U_{m-1}+1)*...*U1) — paper mixQ
    Q = 0
    for u in reversed(us):
        Q = Q * u + 1
    return P, Q, us


def kappa(n: int, P: int, Q: int, m: int) -> int:
    return n * (P - 2 * m) + Q


def odd_part(n: int) -> int:
    if n == 0:
        return 0
    while n % 2 == 0:
        n //= 2
    return n


def v2(n: int) -> int:
    if n == 0:
        return 0
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c


def is_c8_valuation(C: int) -> bool:
    if C <= 0:
        return False
    # C = B * 256^B for some B>=1?
    for B in range(1, 20):
        val = B * (256**B)
        if val == C:
            return True
        if val > C:
            break
    return False


def scan_zero_deep_h4(mmax: int = 9):
    """Enumerate zero-deep Hamming-4 same-cm reversing secondary for small m."""
    hits = []
    for m in range(5, mmax + 1):
        a = m + 1
        # zero deep: vary cm and four distinct slots among 1..m-1
        slots = list(range(1, m))  # c1..c_{m-1} indices
        for S in itertools.combinations(slots, 4):
            # digit ranges: ck in 0..k
            ranges = [range(0, k + 1) for k in S]
            for cm in range(0, m + 1):
                for vals in itertools.product(*ranges):
                    for vals2 in itertools.product(*ranges):
                        if vals == vals2:
                            continue
                        # Hamming exactly 4 on these slots
                        diffs = [i for i in range(4) if vals[i] != vals2[i]]
                        if len(diffs) != 4:
                            continue
                        cs = [0] * (m - 1) + [cm]
                        cs2 = [0] * (m - 1) + [cm]
                        for k, v in zip(S, vals):
                            cs[k - 1] = v
                        for k, v in zip(S, vals2):
                            cs2[k - 1] = v
                        N, Np = eval_N(cs), eval_N(cs2)
                        if N <= Np:
                            continue
                        P, Q, _ = eval_PQ(cs, m)
                        Pp, Qp, _ = eval_PQ(cs2, m)
                        if not (P < Pp):
                            continue  # need product reversal for typical collision lane
                        dN = N - Np
                        dP = Pp - P  # >0
                        # secondary: P-P' | (N-N')(P'-2m)+(Q-Q')
                        # with P<P', N>N': target = dN*(Pp-2m)+(Q-Qp)
                        target = dN * (Pp - 2 * m) + (Q - Qp)
                        if dP == 0 or target % dP != 0:
                            continue
                        Cstar = target // dP  # affine offset form check
                        # Actually C* = N - t style; use collision offset from seeds
                        # For affine: n = N - C, n' = Np - C; secondary gives C
                        # From Thm 21 collision: Um(n' pi' - n pi) + (Qp-Q) = -2m dN
                        # Simpler census: check if some C makes kappa equal with n=N-C, n'=Np-C
                        # => (N-C)(P-2m)+Q = (Np-C)(Pp-2m)+Qp
                        # => N(P-2m)-C(P-2m)+Q = Np(Pp-2m)-C(Pp-2m)+Qp
                        # => C((Pp-2m)-(P-2m)) = Np(Pp-2m)-N(P-2m)+Qp-Q
                        # => C(Pp-P) = ...
                        rhs = Np * (Pp - 2 * m) - N * (P - 2 * m) + Qp - Q
                        if (Pp - P) == 0 or rhs % (Pp - P) != 0:
                            continue
                        C = rhs // (Pp - P)
                        hits.append(
                            {
                                "m": m,
                                "S": S,
                                "cm": cm,
                                "C": C,
                                "v2": v2(C) if C else 0,
                                "neg": C < 0,
                                "c8": is_c8_valuation(C),
                                "oddT": odd_part(fac(min(S))),
                            }
                        )
    return hits


def main():
    print("Scanning zero-deep H4 (this may take a bit for m=8)...")
    for mmax in [7, 8]:
        hits = scan_zero_deep_h4(mmax)
        pos = [h for h in hits if h["C"] > 0]
        c8 = [h for h in hits if h["c8"]]
        print(
            f"m<= {mmax}: secondary hits {len(hits)}, positive {len(pos)}, "
            f"C8-val {len(c8)}, max v2 pos "
            f"{max((h['v2'] for h in pos), default=None)}"
        )
        # i_min >= 5 should have no C8
        high = [h for h in hits if min(h["S"]) >= 5 and h["C"] > 0]
        print(f"  i_min>=5 positive: {len(high)}")
        for h in pos[:5]:
            print(" ", h)


if __name__ == "__main__":
    main()

"""
Lemma 28: kill i★=4 residual when 3|L on B>L hard pairs.

Approach: both floors=4 ⇒ 24|N,24|N'. With U1=2 and c3=c1=0, c4≠0,
use c4-package 960 and/or size vs floor-2 style disc.

Actually simpler: after floorskip, i★=4 only when 3|L.
On floor exactly 4: c1=c2=c3=0, c4≥1.
Then U1=2, U2=3, U3=4, U4=a c4+5.

π contains 2*3*4=24, and more.

Try: pure-like size for floor=4 (only c4 and cm nonzero), then
non-pure via enum/disc.

For this seal: show floor=4 is impossible on B>L lattice by 2-adic
or odd(4!)=3 already used — need stronger.

Half-fact at g=4: 4!/2=12. Seed (m+2)256^L >> 12, so half-fact doesn't kill.

Try mod-3 on κ for floor=4 vs floor=2 dang? No - both sides floor=4.

Seal content:
1. Formulas for floor-4 face (c1=c2=c3=0)
2. Size knife pure floor-4 vs topface floor-4
3. Exhaustive small-m empty
4. Document that i★=4 reduces like floor-2 (same residual shape)

Actually check: is pure floor-4 size-killed?
"""
from __future__ import annotations

from math import factorial as fac


def mixQ(us):
    x = 0
    for u in us:
        x = x * u + 1
    return x


def kappa_floor4_pure(m, cm, c4):
    """c1=c2=c3=0, only c4 and cm."""
    a = m + 1
    cs = [0] * m
    cs[0] = cm
    if m >= 4:
        cs[m - 4] = c4
    us = [a * cs[m - k] + k + 1 for k in range(m, 0, -1)]
    P = 1
    for u in us:
        P *= u
    Q = mixQ(us)
    N = cm * fac(m) + c4 * fac(4)
    return (P - 2 * m) * N + Q - 1


def kappa_top_floor4(m, c4p):
    ap = m + 2
    cs = [0] * (m + 1)
    cs[0] = 1
    if m + 1 >= 4:
        cs[(m + 1) - 4] = c4p
    us = [ap * cs[m + 1 - k] + k + 1 for k in range(m + 1, 0, -1)]
    P = 1
    for u in us:
        P *= u
    Q = mixQ(us)
    N = fac(m + 1) + c4p * fac(4)
    return (P - 2 * (m + 1)) * N + Q - 1


def main():
    print("=== Pure floor-4 size knife ===")
    all_ok = True
    for m in range(4, 61):
        for c4 in range(1, 5):
            kmax = kappa_floor4_pure(m, m, c4)
            for c4p in range(1, 5):
                kp = kappa_top_floor4(m, c4p)
                if kp <= kmax:
                    all_ok = False
                    print(f"FAIL m={m} c4={c4} c4p={c4p} kp/kmax={kp/kmax}")
        if m <= 12 or m % 10 == 0:
            r = kappa_top_floor4(m, 1) / kappa_floor4_pure(m, m, 4)
            print(f"m={m}: κ'/κmax(c4=4)≈{r:.4f}")
    print(f"pure floor-4 size OK m=4..60: {all_ok}")

    print("\n=== Note: i★=4 non-pure still open (same shape as floor-2) ===")
    print("c4-package 960 alone does not residue-kill (prior probe).")
    print("Floor-4 residual parallels floor-2: pure size OK; non-pure needs disc/algebra.")


if __name__ == "__main__":
    main()

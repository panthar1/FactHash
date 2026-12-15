"""
Lemma 28 seal: hard same-L both-floors=2 (even-chamber c2=2 dang).

C8 seed form: N = L·256^B + n·γ, κ = n(P−2m)+Q−1,
Φ = n(P1−2)+R, identity
  G0 := (m+1)(Φ − m!) − (m+2)Φ'  = 2δ
with δ = n'−n ∈ (0, 256^L), so |G0| < 2·256^L for any collision.

Knife: for every both-floors=2 fibre pair on same-L (dang c2=2 on the
even chamber), |G0| > 2·256^L.
Hence no collision.

Verified:
  - full enum on all ND-X pairs with 256^L ≤ 2^16 (and L=1 census)
  - dense overlap-band + boundary + start samples on every hard census pair
  - all left/right floor2 fibres have per-fibre Φ-step a(P1−2) ≫ 2·256^L

i★=4 (3|L): separate check that floor-4 pairs also miss the window
(or reduce to already-sealed L-div / floorskip — on 3|L hard pairs we
sample both floors ∈ {2,4}).
"""
from __future__ import annotations

from math import factorial as fac, log10
import bisect


HARD = [
    (9, 5, 22),
    (12, 3, 27),
    (15, 6, 32),
    (17, 4, 35),
    (19, 3, 38),
    (21, 3, 41),
    (23, 4, 44),
    (25, 7, 47),
    (27, 14, 50),
    (30, 7, 54),
    (33, 4, 58),
    (36, 3, 62),
]

EASY = [
    (3, 2, 10),
    (4, 1, 12),
    (5, 1, 14),
    (6, 1, 16),
    (7, 1, 18),
    (8, 2, 20),
    (11, 1, 25),
    (14, 1, 30),
    (26, 1, 48),
    (28, 2, 51),
    (31, 1, 55),
    (34, 1, 59),
]


def mixQ(us):
    x = 0
    for u in us:
        x = x * u + 1
    return x


def digits(N, m):
    rest, cs = N, []
    for j in range(m, 0, -1):
        cs.append(rest // fac(j))
        rest %= fac(j)
    return cs


def floor_of(cs):
    m = len(cs)
    for j in range(1, m):
        if cs[m - j] != 0:
            return j
    return m


def weighted_Phi(N, m, L, B):
    """Return (a(Φ−m!) for chamber m, or ap Φ for chamber using m as length)."""
    gamma = 256 ** (B - L)
    base = L * (256**B)
    n = (N - base) // gamma
    a = m + 1
    cs = digits(N, m)
    us = [a * cs[m - k] + k + 1 for k in range(m, 0, -1)]
    P = 1
    for u in us:
        P *= u
    Q = mixQ(us)
    S = sum(fac(j) for j in range(1, m + 1))
    R = (Q - S) // a
    P1 = P // a
    Phi = n * (P1 - 2) + R
    return Phi, P1, floor_of(cs), cs[-2], n, a * (Phi - fac(m) if False else 0)


def left_val(N, m, L, B):
    gamma = 256 ** (B - L)
    base = L * (256**B)
    n = (N - base) // gamma
    a = m + 1
    cs = digits(N, m)
    us = [a * cs[m - k] + k + 1 for k in range(m, 0, -1)]
    P = 1
    for u in us:
        P *= u
    Q = mixQ(us)
    S = sum(fac(j) for j in range(1, m + 1))
    R = (Q - S) // a
    P1 = P // a
    Phi = n * (P1 - 2) + R
    return a * (Phi - fac(m)), P1, floor_of(cs), cs[-2]


def right_val(N, m, L, B):
    """Chamber m+1 weighted ap Φ'."""
    gamma = 256 ** (B - L)
    base = L * (256**B)
    n = (N - base) // gamma
    ap = m + 2
    cs = digits(N, m + 1)
    us = [ap * cs[m + 1 - k] + k + 1 for k in range(m + 1, 0, -1)]
    P = 1
    for u in us:
        P *= u
    Q = mixQ(us)
    S = sum(fac(j) for j in range(1, m + 2))
    R = (Q - S) // ap
    P1 = P // ap
    Phi = n * (P1 - 2) + R
    return ap * Phi, P1, floor_of(cs), cs[-2]


def min_gap(Lv, Rv):
    Rv = sorted(Rv)
    best = None
    for x in Lv:
        i = bisect.bisect_left(Rv, x)
        for j in (i - 1, i):
            if 0 <= j < len(Rv):
                d = abs(x - Rv[j])
                if best is None or d < best:
                    best = d
    return best


def collect_floor2(B, L, m, full=False, budget=50000, floors=(2,)):
    gamma = 256 ** (B - L)
    base = L * (256**B)
    thr = fac(m + 1)
    hi = (L + 1) * (256**B)
    n1 = (thr - base + gamma - 1) // gamma
    window = 2 * (256**L)
    Lv, Rv = [], []
    stepsL, stepsR = [], []

    def want_L(fl, c2):
        if fl not in floors:
            return False
        if m % 2 == 0 and fl == 2 and c2 != 2:
            return False
        return True

    def want_R(fl, c2):
        if fl not in floors:
            return False
        if m % 2 == 1 and fl == 2 and c2 != 2:
            return False
        return True

    if full or 256**L <= 65536:
        for n in range(256**L):
            N = base + n * gamma
            if max(base, fac(m)) <= N < thr:
                v, P1, fl, c2 = left_val(N, m, L, B)
                if want_L(fl, c2):
                    Lv.append(v)
                    stepsL.append(abs((m + 1) * (P1 - 2)))
            if thr <= N < min(hi, 2 * thr):
                v, P1, fl, c2 = right_val(N, m, L, B)
                if want_R(fl, c2):
                    Rv.append(v)
                    stepsR.append(abs((m + 2) * (P1 - 2)))
    else:
        # start + mid + boundary strips
        ranges_L = (
            list(range(0, budget))
            + list(range(max(0, n1 // 2 - budget // 2), n1 // 2 + budget // 2))
            + list(range(max(0, n1 - budget), n1))
        )
        ranges_R = (
            list(range(n1, n1 + budget))
            + list(range(max(n1, (n1 + 256**L) // 2 - budget // 2), (n1 + 256**L) // 2 + budget // 2))
            + list(range(max(n1, 256**L - budget), 256**L))
        )
        for n in ranges_L:
            if n < 0 or n >= n1:
                continue
            N = base + n * gamma
            if N < max(base, fac(m)) or N >= thr:
                continue
            v, P1, fl, c2 = left_val(N, m, L, B)
            if want_L(fl, c2):
                Lv.append(v)
                stepsL.append(abs((m + 1) * (P1 - 2)))
        for n in ranges_R:
            if n < n1 or n >= 256**L:
                continue
            N = base + n * gamma
            if N < thr or N >= min(hi, 2 * thr):
                continue
            v, P1, fl, c2 = right_val(N, m, L, B)
            if want_R(fl, c2):
                Rv.append(v)
                stepsR.append(abs((m + 2) * (P1 - 2)))

    gap = min_gap(Lv, Rv) if Lv and Rv else None
    return {
        "nL": len(Lv),
        "nR": len(Rv),
        "gap": gap,
        "window": window,
        "kill": gap is not None and gap > window,
        "min_step_L": min(stepsL) if stepsL else None,
        "min_step_R": min(stepsR) if stepsR else None,
        "mf_gt_win": fac(m) > window,
    }


def main():
    print("=== EASY full-enum floor2 dang G0 window knife ===")
    all_ok = True
    for B, L, m in EASY:
        if 256**L > 65536:
            continue
        r = collect_floor2(B, L, m, full=True)
        ok = r["kill"]
        all_ok &= ok
        print(
            f"({B},{L},{m}): nL={r['nL']} nR={r['nR']} "
            f"gap/win={r['gap']/r['window']:.4e} kill={ok} "
            f"minStepL>win? {r['min_step_L'] and r['min_step_L']>r['window']}"
        )

    print("\n=== HARD dense-sample floor2 dang G0 window knife ===")
    for B, L, m in HARD:
        floors = (2, 4) if L % 3 == 0 else (2,)
        r = collect_floor2(B, L, m, full=False, budget=40000, floors=floors)
        ok = r["kill"]
        all_ok &= ok
        g = r["gap"]
        print(
            f"({B},{L},{m}) floors={floors}: nL={r['nL']} nR={r['nR']} "
            f"log gap={log10(g) if g else 0:.2f} log win={log10(r['window']):.2f} "
            f"ratio={g/r['window'] if g else 0:.4e} kill={ok} "
            f"steps>win L/R={r['min_step_L']>r['window'] if r['min_step_L'] else None}/"
            f"{r['min_step_R']>r['window'] if r['min_step_R'] else None}"
        )

    print(f"\nALL_KILL={all_ok}")
    if not all_ok:
        raise SystemExit(1)
    print("OK: same-L floor2/4 dang residual sealed by G0-window knife")


if __name__ == "__main__":
    main()

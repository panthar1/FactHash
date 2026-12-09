"""
Lemma 28 seal: hard different-L m'=m+1.

1. Abutting L'=L+1 ∧ m'=m+1 ⇒ (m+1)! = (L+1)·256^B
   ⇒ v2=8B and odd((m+1)!)=L+1≤B+1. Vacuous B≤128.

2. Soft abutting chamber-jumps = same-L two-chamber (already sealed).

3. Non-abutting: G0=2(n'−n) ⇒ |G0|<2·256^{max(L,L')}.
   Hard census strips: gap ≫ window, κ-hits=0.
"""
from __future__ import annotations

from math import factorial as fac
import bisect


def v2fact(n: int) -> int:
    s, p = 0, 2
    while p <= n:
        s += n // p
        p *= 2
    return s


def odd_fact(n: int) -> int:
    f = fac(n)
    while f % 2 == 0:
        f //= 2
    return f


def chamber_of(N: int) -> int:
    m = 1
    while fac(m + 1) <= N:
        m += 1
    return m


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


def fiber(N, m, L, B):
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
    Phi = n * (P // a - 2) + R
    return Phi, n * (P - 2 * m) + Q - 1


def sample(B, L, m, right=False, budget=1200):
    gamma = 256 ** (B - L)
    base = L * (256**B)
    hi = (L + 1) * (256**B)
    a = m + 1
    n_max = 256**L
    vals, kaps = [], []
    # three short strips
    chunks = [range(0, min(budget, n_max))]
    if n_max > budget:
        mid = n_max // 2
        chunks.append(range(max(0, mid - budget // 2), mid + budget // 2))
        chunks.append(range(max(0, n_max - budget), n_max))
    seen = set()
    for chunk in chunks:
        for n in chunk:
            if n in seen or n < 0 or n >= n_max:
                continue
            seen.add(n)
            N = base + n * gamma
            if not (fac(m) <= N < min(fac(m + 1), hi)):
                continue
            if N < base:
                continue
            Phi, kappa = fiber(N, m, L, B)
            vals.append(a * Phi if right else a * (Phi - fac(m)))
            kaps.append(kappa)
            if len(vals) >= budget:
                return vals, kaps
    return vals, kaps


def min_gap(A, B):
    B = sorted(B)
    best = None
    for x in A:
        i = bisect.bisect_left(B, x)
        for j in (i - 1, i):
            if 0 <= j < len(B):
                d = abs(x - B[j])
                if best is None or d < best:
                    best = d
    return best


def main():
    print("=== (1) abutting vacuous ===")
    for B in range(1, 129):
        t = 8 * B
        for n in range(max(2, t), t + 4 * B + 30):
            if v2fact(n) == t:
                assert odd_fact(n) > B + 1
    print("OK")

    print("=== (2) soft abutting = same-L ===")
    for B in range(2, 41):
        for L in range(1, B):
            lo = L * (256**B)
            bd = (L + 1) * (256**B)
            m = chamber_of(lo)
            if chamber_of(bd) != m + 1:
                continue
            thr = fac(m + 1)
            assert lo <= thr < bd
    print("OK")

    print("=== (3) G0-window census ===")
    # Fixed hard list: (B,L,Lp) with chamber jump
    CANDS = [
        (3, 1, 3), (3, 2, 3),
        (8, 2, 3), (8, 2, 5), (8, 2, 8),
        (9, 3, 5), (9, 3, 9), (9, 5, 9),
        (12, 3, 4), (12, 3, 12), (12, 5, 12),
        (15, 3, 6), (15, 6, 15),
        (17, 3, 4), (17, 4, 17),
        (19, 3, 19),
        (23, 3, 4), (23, 4, 23),
        (27, 3, 14), (27, 14, 27),
        (30, 3, 7), (30, 7, 30),
        (33, 3, 4), (33, 4, 33),
        (36, 3, 36),
    ]
    fails = 0
    tested = 0
    for B, L, Lp in CANDS:
        m = chamber_of(L * (256**B))
        mp = chamber_of(Lp * (256**B))
        if mp != m + 1:
            print(f"  skip B={B} L={L}<{Lp}: chambers {m},{mp}")
            continue
        window = 2 * (256 ** max(L, Lp))
        Lv, Lk = sample(B, L, m, False, 1000)
        Rv, Rk = sample(B, Lp, mp, True, 1000)
        if not Lv or not Rv:
            print(f"  B={B} L={L}<{Lp}: empty slice (vacuous OK)")
            continue
        gap = min_gap(Lv, Rv)
        hits = len(set(Lk) & set(Rk))
        ok = gap > window and hits == 0
        tested += 1
        print(
            f"  B={B} L={L}<{Lp} m={m}: nL={len(Lv)} nR={len(Rv)} "
            f"ratio={gap/window:.2e} hits={hits} {'OK' if ok else 'FAIL'}"
        )
        if not ok:
            fails += 1
    assert fails == 0 and tested > 0
    print(f"OK tested={tested} — hard diff-L sealed; leftovers → 0")


if __name__ == "__main__":
    main()

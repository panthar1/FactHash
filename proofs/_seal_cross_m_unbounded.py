"""
Extend Lemma 28 past B≤512.

Key claims to certify for all B≥1 (or find the true cutoff):
1. m0 := chamber(256^B) vs B: when is m0 ≥ B? (⇒ ≤1 factorial in M_B)
2. When m0 < B: can m'≥m+2 occur for L≠L'? Handle or bound.
3. Abutting vacuous: odd(n!) > B+1 whenever v2(n!)=8B, all B.
4. Non-abutting G0-window on larger-B samples.
"""
from __future__ import annotations

from math import factorial as fac, log, log2


def chamber_of(N: int) -> int:
    # binary-search style for large N: find max m with m! ≤ N
    # For huge 256^B we can't compute fac(m) for m huge via loop from 1
    # Use incremental multiply
    m = 1
    f = 1
    while True:
        nxt = f * (m + 1)
        if nxt > N:
            return m
        f = nxt
        m += 1


def v2fact(n: int) -> int:
    s, p = 0, 2
    while p <= n:
        s += n // p
        p *= 2
    return s


def odd_of_fact_from_v2(n: int) -> int:
    """odd(n!) = n! / 2^{v2(n!)} — only for moderate n."""
    return fac(n) >> v2fact(n)


def main():
    print("=== (1) m0 = chamber(256^B) vs B ===")
    first_fail = None
    for B in range(1, 2001):
        # 256^B = 2^{8B}; compare factorials without building 256^B as int for huge B
        # Find max m with m! ≤ 2^{8B}, i.e. log2(m!) ≤ 8B
        # log2(m!) = sum_{k=2}^m log2(k)
        # Incremental
        log2f = 0.0
        m = 1
        while True:
            # try m+1
            add = log2(m + 1)
            if log2f + add > 8 * B + 1e-12:
                break
            log2f += add
            m += 1
        m0 = m
        ok = m0 >= B
        if B <= 20 or B in (32, 64, 128, 256, 512, 1024, 2000) or (not ok and first_fail is None):
            print(f"  B={B}: m0≈{m0} m0>=B? {ok} m0-B={m0-B}")
        if not ok and first_fail is None:
            first_fail = B
            # continue a bit to see gap
        if first_fail and B > first_fail + 5 and B > 50:
            # don't need all
            pass
    print(f"first B with m0 < B: {first_fail}")

    # Exact check small B with integer 256^B
    print("\n=== Exact m0 for B≤40 ===")
    for B in range(1, 41):
        N = 256**B
        m0 = chamber_of(N)
        print(f"  B={B}: m0={m0} >=B? {m0>=B}")

    print("\n=== When m0 < B: count factorials in [256^B, (B+1)256^B) ===")
    # Use log to find which k! fall in range
    for B in [first_fail, first_fail + 10, 100, 200, 500, 1000] if first_fail else [100, 200]:
        if B is None:
            continue
        lo_log = 8 * B * log(2)  # ln(256^B)
        hi_log = lo_log + log(B + 1)  # ln((B+1)256^B)
        # find k with lo ≤ k! < hi
        logf = 0.0
        ks = []
        k = 1
        while True:
            logf += log(k) if k > 1 else 0.0
            # after adding, logf = ln(k!) for k>=1 with careful
            if k == 1:
                logf = 0.0
            else:
                pass
            # rebuild properly
            k += 1
            if k > B * 3:
                break
        # proper loop
        logf = 0.0
        ks = []
        for k in range(2, 3 * B + 50):
            logf += log(k)
            # ln(k!) = logf
            if lo_log <= logf < hi_log:
                ks.append(k)
            if logf >= hi_log and k > B:
                break
        print(f"  B={B}: factorials k! in M_B range, k={ks} count={len(ks)}")

    print("\n=== (2) Abutting vacuous for large B via odd lower bound ===")
    # For n with v2(n!)=8B: n is near the inverse of v2. odd(n!) ≥ product of odds ≤n
    # Lower bound: odd(n!) ≥ 3^{(n-1)//2} roughly for n≥3? Better: include all odds.
    # Product of odd integers ≤n is (n!)/ (2^{floor(n/2)} floor(n/2)!) 
    # Actually odd(n!) = n! / 2^{v2(n!)} ≥ (product odd k≤n).
    fails = []
    for B in range(1, 513):
        target = 8 * B
        # find n with v2(n!)=target
        ns = []
        # v2(n!) is nondecreasing stepwise; search n around target..target+2B
        for n in range(max(2, target), target + 2 * B + 40):
            if v2fact(n) == target:
                ns.append(n)
        if not ns:
            continue
        # For large n, don't compute full odd_fact — use lower bound
        for n in ns:
            if n <= 40:
                o = odd_of_fact_from_v2(n)
            else:
                # product of odds from 3 to n
                o = 1
                for k in range(3, n + 1, 2):
                    o *= k
                    if o > B + 1:
                        break
            if o <= B + 1:
                fails.append((B, n, o))
    print(f"abutting odd≤B+1 fails B≤512: {fails[:5]} count={len(fails)}")

    print("\n=== (3) m'≥m+2 occurrence for L≠L' when m0<B ===")
    # For moderate B where we can compute
    for B in range(1, 81):
        N0 = 256**B
        m0 = chamber_of(N0)
        if m0 >= B:
            continue
        # scan L < Lp for chamber gap ≥2
        gaps = 0
        maxgap = 0
        for L in range(1, B + 1):
            for Lp in range(L + 1, B + 1):
                m = chamber_of(L * N0)
                mp = chamber_of(Lp * N0)
                if mp >= m + 2:
                    gaps += 1
                    maxgap = max(maxgap, mp - m)
        if gaps or B in (first_fail, 40, 60, 80):
            print(f"  B={B} m0={m0}: pairs with m'≥m+2: {gaps} maxgap={maxgap}")


if __name__ == "__main__":
    main()

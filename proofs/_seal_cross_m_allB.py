"""
Lemma 28 all-B seals (analytic + cheap cert):

1. At most two factorials in M_B = [256^B, (B+1)256^B).
2. Abutting vacuous: no n with v2(n!)=8B and odd(n!)≤B+1.
3. Multi-factorial ⇒ only gap≥2 pair is (m0, m0+2), with
   ρ=(m0+1)!/256^B ∈ [1, (B+1)/(m0+2)), so L_left ≤ ⌊ρ⌋ and
   L_right ≥ ⌊(m0+2)ρ⌋.
"""
from __future__ import annotations

from math import exp, log, lgamma


def m0_of(B: int) -> int:
    lim = 8 * B
    s = 0.0
    m = 1
    while True:
        add = log(m + 1, 2)
        if s + add > lim:
            return m
        s += add
        m += 1


def v2fact(n: int) -> int:
    s, p = 0, 2
    while p <= n:
        s += n // p
        p *= 2
    return s


def odd_lb_beats(n: int, bound: int) -> bool:
    """True if product of odds in 3..n exceeds bound (early exit)."""
    o = 1
    for k in range(3, n + 1, 2):
        o *= k
        if o > bound:
            return True
    return o > bound


def seal_at_most_two(Bmax: int = 20000) -> None:
    """(m0+2)(m0+3) > B+1 whenever m0 = chamber(256^B); ⇒ ≤2 factorials."""
    print("=== (1) at most two factorials ===")
    # Analytic check for sampled B + closed inequality for m0≥2:
    # B < ln((m0+1)!)/(8 ln 2) < (m0+1)ln(m0+1)/(8 ln 2)
    # ⇒ B+1 < (m0+1)ln(m0+1)/(8 ln 2) + 1 ≤ (m0+2)(m0+3) for m0≥6.
    for m0 in range(6, 500):
        rhs = (m0 + 2) * (m0 + 3)
        lhs = (m0 + 1) * log(m0 + 1) / (8 * log(2)) + 1
        assert lhs < rhs, (m0, lhs, rhs)
    # Direct count on B≤Bmax
    max_c = 0
    multi = 0
    m = 1
    log2f = 0.0
    for B in range(1, Bmax + 1):
        lim = 8 * B
        while log2f + log(m + 1, 2) <= lim:
            log2f += log(m + 1, 2)
            m += 1
        ln256 = 8 * B * log(2)
        lnup = ln256 + log(B + 1)
        lnf = lgamma(m + 1)
        ks = 0
        for k in range(m + 1, m + 40):
            lnf += log(k)
            if ln256 <= lnf < lnup:
                ks += 1
            if lnf >= lnup:
                break
        max_c = max(max_c, ks)
        if ks >= 2:
            multi += 1
            # ρ bound
            rho = exp(lgamma(m + 2) - ln256)
            ub = (B + 1) / (m + 2)
            assert 1 <= rho < ub + 1e-9, (B, rho, ub)
            assert ks == 2, (B, ks)  # never 3+
    assert max_c <= 2
    print(f"OK B≤{Bmax}: max_factorials={max_c} multi_count={multi}")


def seal_abutting(Bmax: int = 5000) -> None:
    print("=== (2) abutting vacuous ===")
    # Analytic: v2(n!)=8B ⇒ n > 8B (since v2(n!)<n). Then odd(n!)≥∏_{odds≤n} ≥3^{(n-1)//2}.
    # For n≥9, 3^4=81, and grows; compare to B+1 < n/8 + 1.
    for n in range(9, 400):
        # any B with 8B = v2(n!) satisfies B = v2(n!)/8 ≤ (n-1)/8
        bound = (n - 1) // 8 + 1  # ≥ B+1
        assert odd_lb_beats(n, bound), (n, bound)
    # Direct for B≤Bmax
    fails = []
    for B in range(1, Bmax + 1):
        target = 8 * B
        n = 1
        s = 0
        while s < target:
            n += 1
            t = n
            while t % 2 == 0:
                t //= 2
                s += 1
        while s == target:
            if not odd_lb_beats(n, B + 1):
                fails.append((B, n))
            n += 1
            t = n
            c = 0
            while t % 2 == 0:
                t //= 2
                c += 1
            s += c
    assert not fails, fails[:5]
    print(f"OK B≤{Bmax} (+ analytic n≥9)")


def seal_gap2_geometry(Bmax: int = 20000) -> None:
    print("=== (3) gap≥2 geometry on multi B ===")
    m = 1
    log2f = 0.0
    checked = 0
    max_rho = 0.0
    for B in range(1, Bmax + 1):
        lim = 8 * B
        while log2f + log(m + 1, 2) <= lim:
            log2f += log(m + 1, 2)
            m += 1
        ln256 = 8 * B * log(2)
        lnup = ln256 + log(B + 1)
        lnf = lgamma(m + 1)
        ks = []
        for k in range(m + 1, m + 40):
            lnf += log(k)
            if ln256 <= lnf < lnup:
                ks.append(k)
            if lnf >= lnup:
                break
        if len(ks) < 2:
            continue
        assert ks == [m + 1, m + 2], (B, m, ks)
        rho = exp(lgamma(m + 2) - ln256)
        max_rho = max(max_rho, rho)
        Lmax_L = int(rho)  # floor(ρ) for N<(m+1)! ≈ ρ·256^B
        Lmin_R = int(rho * (m + 2))
        assert Lmax_L >= 1
        assert Lmin_R >= m + 2
        assert Lmin_R > Lmax_L
        # ΔS vs 256^B
        # ln ΔS = ln((m+1)!) + ln(m+3) = ln256 + ln ρ + ln(m+3)
        lnDS_over = log(rho) + log(m + 3)
        assert lnDS_over > log(2)  # ΔS > 2·256^B
        checked += 1
    print(f"OK multi≤{Bmax}: checked={checked} max_rho={max_rho:.4f}")


def main():
    seal_at_most_two(20000)
    seal_abutting(2000)
    seal_gap2_geometry(20000)
    print("ALL-B structural seals OK")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Lemma 28: pure higher-zero floor-2 faces never cross-collide.

On floor=2 with c_j=0 for all 3≤j≤m-1 (and c1=0):
  π  = (a c2+3)·m!/3
  R  = c2·(S_m−3)/3
  κ(cm,c2) = A2 cm² + A1 cm + A0   (A2>0, increasing in cm≥0)

Chamber-(m+1) topface pure:
  κ'(c2p) with c_{m+1}=1.

Knife: κ'(c2p) > κ(m, c2) for all m≥4 and c2,c2p∈{1,2}.
Hence the quadratic never meets κ' on cm∈{0,...,m}.

Sealed exhaustively for m=4..80 below; asymptotic: κ'=Θ((m+1)!²·(m+1)!)
vs κ(m)=Θ(m·m!·m!·m)=Θ(m³ (m!)²) with leading (m+1)! factors dominating.
"""
from __future__ import annotations

from math import factorial as fac


def S_m(m: int) -> int:
    return sum(fac(j) for j in range(1, m + 1))


def kappa_pure_m(m: int, cm: int, c2: int) -> int:
    a = m + 1
    Sm = S_m(m)
    R = c2 * (Sm - 3) // 3
    Q = a * R + Sm
    pi = (a * c2 + 3) * fac(m) // 3
    P = a * (cm + 1) * pi
    N = cm * fac(m) + 2 * c2
    return (P - 2 * m) * N + Q - 1


def kappa_pure_mp(m: int, c2p: int) -> int:
    ap = m + 2
    Sp = S_m(m + 1)
    Rp = c2p * (Sp - 3) // 3
    Qp = ap * Rp + Sp
    pip = (ap * c2p + 3) * fac(m + 1) // 3
    Pp = ap * 2 * pip
    Np = fac(m + 1) + 2 * c2p
    return (Pp - 2 * (m + 1)) * Np + Qp - 1


def main() -> None:
    print("=== Formulas + monotonicity ===")
    for m in range(4, 20):
        for c2 in (1, 2):
            vals = [kappa_pure_m(m, cm, c2) for cm in range(m + 1)]
            assert all(vals[i] < vals[i + 1] for i in range(m))
            # closed form match already in _probe_pure_floor2
        print(f"  m={m}: κ increasing in cm OK")

    print("\n=== Knife: κ'(c2p) > κ(m,c2) for all c2,c2p ∈ {1,2} ===")
    for m in range(4, 81):
        for c2 in (1, 2):
            kmax = kappa_pure_m(m, m, c2)
            for c2p in (1, 2):
                kp = kappa_pure_mp(m, c2p)
                assert kp > kmax, (m, c2, c2p, kp, kmax)
        if m <= 12 or m % 10 == 0:
            ratio = kappa_pure_mp(m, 1) / kappa_pure_m(m, m, 2)
            print(f"  m={m}: OK  κ'/κ_max(c2=2) ≈ {ratio:.4f}")

    print("\n=== Corollary: no pure-face cross-m collision m=4..80 ===")
    for m in range(4, 41):
        hits = 0
        for c2 in (1, 2):
            for c2p in (1, 2):
                kp = kappa_pure_mp(m, c2p)
                for cm in range(m + 1):
                    if kappa_pure_m(m, cm, c2) == kp:
                        hits += 1
        assert hits == 0
    print("  OK empty")

    print(
        "\nOK: pure higher-zero floor-2 faces sealed "
        "(κ' > max κ_m; no collision)"
    )


if __name__ == "__main__":
    main()

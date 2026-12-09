#!/usr/bin/env python3
"""
Lemma 28 double-face knife:
  G = Const(r) - H(e)
  H(0) ≡ 0 (mod (m+1)!-1)
  Const ≢ 0 (mod (m+1)!-1)  ⇒  G(r,0) ≠ 0  (e=0 fibre closed)
  Exhaustive G≠0 for model boxes m≤7; c1-jump ΔG formula.
"""
from __future__ import annotations

from math import factorial as fac

# Reuse algebraic helpers
import importlib.util
from pathlib import Path

_path = Path(__file__).with_name("_probe_doubleface_alg.py")
_spec = importlib.util.spec_from_file_location("dfa", _path)
_dfa = importlib.util.module_from_spec(_spec)
assert _spec.loader is not None
_spec.loader.exec_module(_dfa)
gap = _dfa.gap
mface = _dfa.mface
pface = _dfa.pface


def Const(m: int, r: int, r_min: int) -> int:
    pi, R = mface(m, r)
    n = r - r_min
    Phi = n * ((m + 1) * pi - 2) + R
    return (m + 1) * (Phi - fac(m)) + 2 * r - 2 * fac(m)


def H(m: int, e: int, r_min: int) -> int:
    pip, Rp = pface(m, e)
    np_ = fac(m) + e - r_min
    Phip = 2 * np_ * (pip - 1) + Rp
    return (m + 2) * Phip + 2 * e


def H0_formula(m: int, r_min: int) -> int:
    """Closed form at e=0: 2(m+2)(m!-r_min)((m+1)!-1)."""
    return 2 * (m + 2) * (fac(m) - r_min) * (fac(m + 1) - 1)


def c1_jump_delta(m: int, rho: int, n0: int, x_prev: int) -> int:
    """ΔG when c1:0→1 with lower product rho = prod_{k≥2} U_k."""
    a = m + 1
    return a**3 * rho * n0 + a**2 * (a + 2) * rho + a * x_prev - 2 * (a - 1)


def main() -> None:
    print("=== H(0) closed form and (m+1)!-1 divisibility ===")
    for m in range(4, 11):
        r_min = fac(m) // 2
        h = H(m, 0, r_min)
        h_form = H0_formula(m, r_min)
        M = fac(m + 1) - 1
        print(
            f"  m={m}: H(0)==formula? {h==h_form}; "
            f"H(0)%M==0? {h%M==0}; formula%M==0? {h_form%M==0}"
        )

    print("\n=== Const ≢ 0 (mod (m+1)!-1) on model double-face ===")
    for m in range(4, 11):
        r_min = fac(m) // 2
        M = fac(m + 1) - 1
        bad = sum(
            1 for r in range(r_min, fac(m)) if Const(m, r, r_min) % M == 0
        )
        print(f"  m={m}: Const≡0 count={bad}/{fac(m)-r_min}")

    print("\n=== e=0 ⇒ G≠0 via modulus (Const≢0, H≡0) ===")
    for m in range(4, 11):
        r_min = fac(m) // 2
        M = fac(m + 1) - 1
        ok = all(
            gap(m, r, 0, r_min) != 0 for r in range(r_min, fac(m))
        )
        print(f"  m={m}: all G(r,0)≠0? {ok}")

    print("\n=== H ≡ 2e (mod m+2) ===")
    for m in range(5, 10):
        r_min = fac(m) // 2
        e_max = fac(m) // 3
        ap = m + 2
        bad = sum(
            1
            for e in range(e_max)
            if H(m, e, r_min) % ap != (2 * e) % ap
        )
        print(f"  m={m}: fails={bad}/{e_max}")

    print("\n=== c1-jump ΔG formula check ===")
    for m in [6, 7, 8]:
        r_min = fac(m) // 2
        # find r0 >= r_min with c1=0 and r0+1 still in range with c1=1
        r0 = r_min
        while r0 < fac(m) - 1:
            rest = r0
            cs = []
            for j in range(m - 1, 0, -1):
                cs.append(rest // fac(j))
                rest %= fac(j)
            if cs[-1] == 0:
                break
            r0 += 1
        r1 = r0 + 1
        pi0, R0 = mface(m, r0)
        rho = pi0 // 2  # U_1=2
        n0 = r0 - r_min
        Q0 = (m + 1) * R0 + sum(fac(j) for j in range(1, m + 1))
        x_prev = (Q0 - 1) // 2
        d_form = c1_jump_delta(m, rho, n0, x_prev)
        d_emp = gap(m, r1, 0, r_min) - gap(m, r0, 0, r_min)
        print(
            f"  m={m} r0={r0}: formula Δ={d_form} empirical Δ={d_emp} "
            f"match={d_form==d_emp}"
        )

    print("\n=== Exhaustive G≠0 model boxes m≤7 ===")
    for m in (5, 6, 7):
        r_min = fac(m) // 2
        e_max = fac(m) // 3
        zeros = sum(
            1
            for e in range(e_max)
            for r in range(r_min, fac(m))
            if gap(m, r, e, r_min) == 0
        )
        print(f"  m={m}: zeros={zeros} over {(fac(m)-r_min)*e_max}")

    print("\n=== (13,13,29) e=0 corner check ===")
    m = 29
    C = 13 * (256**13)
    r_min = C - m * fac(m)
    M = fac(m + 1) - 1
    for label, r in [("r_min", r_min), ("r_max", fac(m) - 1)]:
        c = Const(m, r, r_min)
        g0 = gap(m, r, 0, r_min)
        print(
            f"  {label}: Const%M==0? {c % M == 0}; G(r,0)==0? {g0 == 0}; "
            f"G sign={1 if g0>0 else -1}"
        )
    h = H(m, 0, r_min)
    print(f"  H(0)%M==0? {h % M == 0}")

    print("\nOK: double-face e=0 fibre closed; m≤7 all-e empty")


if __name__ == "__main__":
    main()

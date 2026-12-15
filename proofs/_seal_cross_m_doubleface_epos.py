#!/usr/bin/env python3
"""
Lemma 28 double-face e>0 knife (model boxes):
  M = (m+1)! - 1 = (m+1)·m! - 1
  gcd(m!, M) = 1,  M ≡ -1 (mod m!)
  H(0) ≡ 0 (mod m!·M) on r_min = m!/2
  H(e) ≡ 0 (mod m!·M) only at e=0 for e < m!/3, m≤10
  Const ≢ 0 (mod m!·M) for all model r
  Images of Const and H are DISJOINT mod m!·M for m=4..10
  ⇒ G = Const - H ≠ 0 on those boxes (all e, including e>0).
"""
from __future__ import annotations

from math import factorial as fac, gcd
from pathlib import Path
import importlib.util

_path = Path(__file__).with_name("_probe_doubleface_alg.py")
_spec = importlib.util.spec_from_file_location("dfa", _path)
_dfa = importlib.util.module_from_spec(_spec)
assert _spec.loader is not None
_spec.loader.exec_module(_dfa)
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


def main() -> None:
    print("=== Algebra: M = (m+1)·m! - 1, gcd(m!,M)=1, M≡-1 (mod m!) ===")
    for m in range(4, 12):
        mf = fac(m)
        M = fac(m + 1) - 1
        assert M == (m + 1) * mf - 1
        assert gcd(mf, M) == 1
        assert M % mf == mf - 1  # ≡ -1
        print(f"  m={m}: OK M={M}")

    print("\n=== H(0) ≡ 0 (mod m!·M) on model r_min=m!/2 ===")
    for m in range(4, 11):
        r_min = fac(m) // 2
        mf = fac(m)
        M = fac(m + 1) - 1
        mod = mf * M
        h0 = H(m, 0, r_min)
        # closed form
        h0_form = 2 * (m + 2) * (mf - r_min) * M
        print(
            f"  m={m}: H0==form? {h0==h0_form}; "
            f"H0%mod==0? {h0%mod==0}; form= (m+2)·m!·M ? "
            f"{h0_form == (m+2)*mf*M}"
        )

    print("\n=== H≡0 mod m!·M only at e=0; Const≢0 ===")
    for m in range(4, 11):
        r_min = fac(m) // 2
        mf = fac(m)
        M = fac(m + 1) - 1
        mod = mf * M
        e_max = mf // 3
        h_zeros = [e for e in range(e_max) if H(m, e, r_min) % mod == 0]
        c_zeros = sum(
            1 for r in range(r_min, mf) if Const(m, r, r_min) % mod == 0
        )
        print(
            f"  m={m}: H≡0 at e={h_zeros}; Const≡0 count={c_zeros}"
        )
        assert h_zeros == [0]
        assert c_zeros == 0

    print("\n=== Const / H residue images DISJOINT mod m!·M ===")
    for m in range(4, 11):
        r_min = fac(m) // 2
        mf = fac(m)
        M = fac(m + 1) - 1
        mod = mf * M
        e_max = mf // 3
        cr = {Const(m, r, r_min) % mod for r in range(r_min, mf)}
        hr = {H(m, e, r_min) % mod for e in range(e_max)}
        inter = cr & hr
        print(
            f"  m={m}: |C|={len(cr)} |H|={len(hr)} inter={len(inter)} "
            f"DISJOINT={len(inter)==0}"
        )
        assert len(inter) == 0

    print("\n=== Corollary: G≠0 on model boxes m=4..10 (all e) ===")
    # Residue disjointness ⇒ no Const=H; spot-check small m via direct G
    for m in (4, 5, 6):
        r_min = fac(m) // 2
        zeros = sum(
            1
            for e in range(fac(m) // 3)
            for r in range(r_min, fac(m))
            if Const(m, r, r_min) - H(m, e, r_min) == 0
        )
        print(f"  m={m}: direct G==0 count={zeros}")
        assert zeros == 0

    print("\n=== H mod m! reduction (M≡-1): sanity ===")
    for m in (5, 6, 7):
        r_min = fac(m) // 2
        mf = fac(m)
        ap = m + 2
        base = fac(m + 1)
        fails = 0
        for e in range(fac(m) // 3):
            pip, Rp = pface(m, e)
            dpi = pip - base
            np_red = (e - r_min) % mf
            pred = (
                2 * ap * np_red * dpi
                + 2 * ap * np_red * (-1)
                + ap * Rp
                + 2 * e
            ) % mf
            if pred != H(m, e, r_min) % mf:
                fails += 1
        print(f"  m={m}: H%m! formula fails={fails}")
        assert fails == 0

    print("\nOK: double-face e>0 sealed on model boxes via m!·((m+1)!-1)")


if __name__ == "__main__":
    main()

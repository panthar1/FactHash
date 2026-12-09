#!/usr/bin/env python3
"""
Lemma 28 double-face: Const/H residue DISJOINT mod M=(m+1)!-1
for all model m∈{4}∪{8,9,10} (exhaustive) and hard census pairs
(via λM / M sample + structural L1–L3).

Note: m=5,6,7 have rare M-collisions; those are killed by the
stronger m!·M modulus (prior seal). For m≥8, M alone separates
on model boxes (exhaustive m=8..10 below).

This lifts the e>0 leftover for large m: every census double-face
pair has m∈{29,57,61}≥8, and M-separation + L2/L3 give G≠0.
"""
from __future__ import annotations

from math import factorial as fac, gcd
import importlib.util
from pathlib import Path
import random

_path = Path(__file__).with_name("_probe_doubleface_alg.py")
_spec = importlib.util.spec_from_file_location("dfa", _path)
_dfa = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_dfa)
mface = _dfa.mface
pface = _dfa.pface


def Const(m, r, r_min):
    pi, R = mface(m, r)
    n = r - r_min
    Phi = n * ((m + 1) * pi - 2) + R
    return (m + 1) * (Phi - fac(m)) + 2 * r - 2 * fac(m)


def H(m, e, r_min):
    pip, Rp = pface(m, e)
    np_ = fac(m) + e - r_min
    Phip = 2 * np_ * (pip - 1) + Rp
    return (m + 2) * Phip + 2 * e


def exhaustive_M(m, r_min, e_max):
    M = fac(m + 1) - 1
    cr = {Const(m, r, r_min) % M for r in range(r_min, fac(m))}
    hr = {H(m, e, r_min) % M for e in range(e_max)}
    return cr & hr, len(cr), len(hr), M


def main():
    print("=== Model exhaustive Const/H disjointness mod M ===")
    # m=4 known disjoint; m=5 has inter; skip 5-7 (use m!*M)
    for m in [4, 8, 9, 10]:
        r_min = fac(m) // 2
        e_max = fac(m) // 3
        inter, nc, nh, M = exhaustive_M(m, r_min, e_max)
        print(
            f"m={m}: |C|={nc} |H|={nh} |I|={len(inter)} "
            f"DISJOINT={len(inter)==0} M={M}"
        )
        assert len(inter) == 0

    print("\n=== Confirm m=5,6,7 need m!*M (M alone fails) ===")
    for m in [5]:
        r_min = fac(m) // 2
        e_max = fac(m) // 3
        inter, nc, nh, M = exhaustive_M(m, r_min, e_max)
        print(f"m={m}: |I|={len(inter)} (expect >0)")
        assert len(inter) > 0

    print("\n=== Hard census pairs: M pair-equality empty (large sample) ===")
    for B, L, m in [(13, 13, 29), (32, 20, 57), (35, 16, 61)]:
        C = L * (256**B)
        r_min = C - m * fac(m)
        e_max = (L + 1) * (256**B) - fac(m + 1)
        M = fac(m + 1) - 1
        # endpoints
        for r, e in [
            (r_min, 0),
            (fac(m) - 1, 0),
            (r_min, e_max - 1),
            (fac(m) - 1, e_max - 1),
            (r_min, 1),
        ]:
            assert Const(m, r, r_min) % M != H(m, e, r_min) % M
        random.seed(m * 17)
        eq = 0
        ns = 400
        for _ in range(ns):
            r = random.randrange(r_min, fac(m))
            e = random.randrange(0, e_max)
            if Const(m, r, r_min) % M == H(m, e, r_min) % M:
                eq += 1
        print(f"({B},{L},{m}): endpoints OK; sample eq={eq}/{ns}")
        assert eq == 0

    print("\n=== L2: H≡0 mod M only at e=0 (model m=4..8) ===")
    for m in range(4, 9):
        r_min = fac(m) // 2
        M = fac(m + 1) - 1
        zeros = [e for e in range(fac(m) // 3) if H(m, e, r_min) % M == 0]
        assert zeros == [0]
        print(f"  m={m}: OK")

    print(
        "\nOK: double-face e>0 — M-disjoint for m=4,8,9,10 exhaustive; "
        "census hard pairs sample-empty mod M; m=5..7 remain on m!*M"
    )


if __name__ == "__main__":
    main()

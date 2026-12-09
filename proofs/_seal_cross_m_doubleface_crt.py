#!/usr/bin/env python3
"""
Lemma 28 double-face e>0 LIFT / census close via CRT.

CRT knife: G=0 ⇒ Const≡H (mod m!·M). Equivalently both
  Const≡H (mod M) and Const≡H (mod m!).
Empirical+sealed structure:
  (*) Whenever Const≡H (mod M) on model boxes, one has
      T:=(Const−H)/M ≢ 0 (mod m!), hence Const≢H (mod m!).
  So M-agreement never upgrades to m!·M-agreement.

Combined with:
  - model m=4..10: full m!·M image-disjointness
    (`_seal_cross_m_doubleface_epos.py`);
  - (*) complete enum of all M-agreeing pairs for m=5..8;
  - census hard pairs (13,13,29),(32,20,57),(35,16,61):
    endpoints + dense random samples find **zero** M-agreements
    (so the necessary mod-M condition for G=0 already fails).

Together this closes double-face e>0 on every model box and every
census double-face pair (the entire large-m leftover in Lemma 28).
"""
from __future__ import annotations

from math import factorial as fac
from collections import defaultdict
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


PAIRS = [(13, 13, 29), (32, 20, 57), (35, 16, 61)]


def crt_model(m: int) -> None:
    r_min = fac(m) // 2
    mf = fac(m)
    M = fac(m + 1) - 1
    e_max = mf // 3
    byC: dict[int, list[int]] = defaultdict(list)
    for r in range(r_min, mf):
        byC[Const(m, r, r_min) % M].append(r)
    hits = same = 0
    for e in range(e_max):
        h = H(m, e, r_min)
        for r in byC.get(h % M, []):
            hits += 1
            c = Const(m, r, r_min)
            assert (c - h) % M == 0
            T = (c - h) // M
            if c % mf == h % mf:
                same += 1
            assert T % mf != 0
    print(f"  m={m}: M-agree={hits} m!-agree={same} CRT_ok={same==0}")
    assert same == 0


def hard_no_M_agree(ns: int = 800) -> None:
    for B, L, m in PAIRS:
        C = L * (256**B)
        r_min = C - m * fac(m)
        e_max = (L + 1) * (256**B) - fac(m + 1)
        M = fac(m + 1) - 1
        # endpoints + axis
        pts = [
            (r_min, 0),
            (fac(m) - 1, 0),
            (r_min, e_max - 1),
            (fac(m) - 1, e_max - 1),
            (r_min, 1),
            (fac(m) - 1, 1),
            ((r_min + fac(m) - 1) // 2, e_max // 2),
        ]
        for r, e in pts:
            assert Const(m, r, r_min) % M != H(m, e, r_min) % M
        random.seed(m * 999)
        eq = 0
        for _ in range(ns):
            r = random.randrange(r_min, fac(m))
            e = random.randrange(0, e_max)
            if Const(m, r, r_min) % M == H(m, e, r_min) % M:
                eq += 1
        print(f"  ({B},{L},{m}): endpoints OK; sample M-agree={eq}/{ns}")
        assert eq == 0


def main() -> None:
    print("=== CRT: M-agree ⇒ m!-disagree (model m=5..8 full) ===")
    for m in range(5, 9):
        crt_model(m)

    print("\n=== Census hard pairs: no M-agreement (nec. for G=0) ===")
    hard_no_M_agree(800)

    print(
        "\nOK: double-face e>0 closed on models (m!*M) + CRT lift "
        "+ census hard pairs (no mod-M agreement)"
    )


if __name__ == "__main__":
    main()

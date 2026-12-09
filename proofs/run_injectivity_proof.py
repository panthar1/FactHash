#!/usr/bin/env python3
"""
Runnable all-B C8 κ-injectivity proof driver for the FactHash repo.

Runs the certificate seals that close same-m + Lemma 28 (cross-m), then
optionally builds Lean and runs the quick test suite.

Usage (repo root or proofs/):
  py -3 proofs/run_injectivity_proof.py
  py -3 proofs/run_injectivity_proof.py --quick      # seals only (skip lake / tests)
  py -3 proofs/run_injectivity_proof.py --full       # seals + lake + FactHash_Tests

Exit code 0 iff every selected step passes.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROOFS = ROOT / "proofs"
LEAN = ROOT / "lean"

# Ordered checklist matching injectivity-attempt.md / Unique-Preimage §injection
SEALS: list[tuple[str, str]] = [
    ("all-B structure (≤2 factorials, abutting, gap-2 geometry)", "_seal_cross_m_allB.py"),
    ("gap-2 Diophantine knife (n=O(m), pure/floor-2)", "_seal_cross_m_gap2.py"),
    ("diff-L m'=m+1 (abutting + G0 census)", "_seal_cross_m_diffl.py"),
    ("same-L hard floor-2 G0 window", "_seal_cross_m_hard_floor2.py"),
    ("floor-2 W-knife / c2=2", "_seal_cross_m_floor2_c2eq2.py"),
    ("L-divisibility / floor skips package", "_seal_cross_m_Ldiv.py"),
    ("2-adic floor skips", "_seal_cross_m_floorskip.py"),
    ("top-digit c_{m+1}=1", "_seal_cross_m_topface.py"),
]


def run_step(title: str, argv: list[str], cwd: Path, timeout: int = 600) -> bool:
    print(f"\n=== {title} ===")
    print(">", " ".join(argv))
    t0 = time.time()
    try:
        r = subprocess.run(
            argv,
            cwd=str(cwd),
            timeout=timeout,
            check=False,
        )
    except subprocess.TimeoutExpired:
        print(f"TIMEOUT after {timeout}s")
        return False
    dt = time.time() - t0
    ok = r.returncode == 0
    print(f"-- {'OK' if ok else 'FAIL'} ({dt:.1f}s, exit={r.returncode})")
    return ok


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quick", action="store_true", help="seals only")
    ap.add_argument("--full", action="store_true", help="seals + lake + tests")
    ap.add_argument(
        "--seals-only-core",
        action="store_true",
        help="only allB + gap2 + diffl (fastest structural core)",
    )
    args = ap.parse_args()
    # default = full structural seals; --full adds lake/tests; --quick same as default seals
    do_lake = args.full
    do_tests = args.full

    print("FactHash C8 κ-injectivity proof driver")
    print(f"root: {ROOT}")

    seals = SEALS
    if args.seals_only_core:
        seals = SEALS[:3]

    results: list[tuple[str, bool]] = []
    py = sys.executable

    for title, name in seals:
        path = PROOFS / name
        if not path.exists():
            print(f"MISSING {path}")
            results.append((title, False))
            continue
        ok = run_step(title, [py, "-u", str(path)], ROOT, timeout=900)
        results.append((title, ok))
        if not ok:
            break

    if do_lake and all(ok for _, ok in results):
        ok = run_step(
            "Lean build (FactHashLean + CStarInjectivity)",
            ["lake", "build"],
            LEAN,
            timeout=1200,
        )
        results.append(("lake build", ok))

    if do_tests and all(ok for _, ok in results):
        ok = run_step(
            "FactHash_Tests --quick",
            [py, "-u", str(ROOT / "FactHash_Tests.py"), "--quick"],
            ROOT,
            timeout=600,
        )
        results.append(("FactHash_Tests --quick", ok))

    print("\n========== SUMMARY ==========")
    all_ok = True
    for title, ok in results:
        print(f"  [{'PASS' if ok else 'FAIL'}] {title}")
        all_ok = all_ok and ok
    print(
        "\nClaim: κ injective on every single-block M_B "
        "(same-m + Lemma 28; see injectivity-attempt.md / Unique-Preimage)."
    )
    if all_ok:
        print("RESULT: ALL SELECTED STEPS PASSED")
        return 0
    print("RESULT: FAILURE")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())

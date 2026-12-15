/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.

Deprecated stub index. Real H2/H3 C★ formalization lives in:
  CStarBasic, CStarND, CStarH2, CStarH3Top, CStarH3Deep, CStarPort
(all wired into FactHashLean.lean). This file stays off the axiom audit.
See proofs/LEAN_PACKAGE.md.
-/
import FactHashLean.CStarPort

namespace FactHashLean.CStarRoadmap

/-- Pointer: unit-Δ / slotU / pack live in `FactHashLean` (CStarBasic). -/
theorem basic_unit_delta_ne_zero :
    FactHashLean.unitPackModForm 1 1 1 ≠ 0 :=
  FactHashLean.h3_unit_delta_excluded_sign_pattern

/-- Pointer: ND12 full band in CStarH3Top. -/
theorem nd12_band_done :
    FactHashLean.nd12BandCheck 40 64 = true :=
  FactHashLean.nd12_band_64

/-- Pointer: ND1 max v₂ in CStarH3Top. -/
theorem nd1_v2_done :
    Nat.max (FactHashLean.v2Nat 4354)
      (Nat.max (FactHashLean.v2Nat 1142)
        (Nat.max (FactHashLean.v2Nat 25000)
          (Nat.max (FactHashLean.v2Nat 1283864)
            (Nat.max (FactHashLean.v2Nat 38732395)
              (FactHashLean.v2Nat 24217199))))) = 3 :=
  FactHashLean.nd1_max_v2_eq_3

/-- Pointer: Face neg≠C8 packaging in CStarPort. -/
theorem face_neg_ne_c8_done :
    ∀ C : Int, ∀ B : Nat, C < 0 → 0 < B →
      C ≠ (FactHashLean.c8ValuationLower B : Int) :=
  FactHashLean.neg_cStar_ne_c8Lower

end FactHashLean.CStarRoadmap

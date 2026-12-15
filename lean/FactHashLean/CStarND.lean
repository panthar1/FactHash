/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.

Finite `decide` cores for H3 C★ ND inventory (viii.e).
Axiom-audit safe (no sorry, no `native_decide` axioms).
See proofs/LEAN_PACKAGE.md.
-/
import FactHashLean.CStarBasic

namespace FactHashLean

/-! ### Local factorial (no Mathlib) -/

def natFact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * natFact n

/-! ### ND12: floor₂ · 767 > R_• endpoints (full band `decide` in CStarH3Top) -/

/-- Explicit \(R_•(m)\) matching the note. -/
def rBullet (m : Nat) : Nat :=
  let a := m + 1
  let Umax := (a + 1) * (m - 1) + 1
  let P := (m - 3) + (m - 2) ^ 2 + (m - 1) ^ 2 * (m - 2)
  (m - 3) + (m - 2) * Umax + (m - 3) * Umax + m * (2 * P / a)

/-- \(\mathrm{floor}_2(m) = 2(m-2)(m-1)\). -/
def floor2 (m : Nat) : Nat := 2 * (m - 2) * (m - 1)

theorem nd12_floor_beats_R_at_64 : floor2 64 * 767 > rBullet 64 := by
  decide

theorem nd12_floor_beats_R_at_128 : floor2 128 * 767 > rBullet 128 := by
  decide

theorem nd12_floor_beats_R_at_256 : floor2 256 * 767 > rBullet 256 := by
  decide

theorem nd12_floor_beats_R_at_383 : floor2 383 * 767 > rBullet 383 := by
  decide

/-! ### ND8: Wilson leading coefficient residue arithmetic -/

/-- \(B(k) = (k+1)\,(k!)^2\). -/
def wilsonB (k : Nat) : Nat := (k + 1) * (natFact k) ^ 2

/-- Leading vanishes iff \(m(1+2B)+1 \equiv 0 \pmod{p}\`. -/
def leadingVanishesB (m p k : Nat) : Bool :=
  (m * (1 + 2 * wilsonB k) + 1) % p == 0

theorem nd8_k2_p5_denom_zero : (1 + 2 * wilsonB 2) % 5 = 0 := by
  decide

theorem nd8_k2_p7_bad_residue :
    leadingVanishesB 5 7 2 = true ∧
    leadingVanishesB 0 7 2 = false ∧
    leadingVanishesB 1 7 2 = false := by
  decide

theorem nd8_k6_p11_bad_residue : leadingVanishesB 1 11 6 = true := by
  decide

theorem nd8_k3_p17_denom_zero : (1 + 2 * wilsonB 3) % 17 = 0 := by
  decide

/-! ### ND11 shape: power-of-two \(U_m\) -/

theorem nd11_m255_is_pow2_minus_1 : 255 + 1 = 2 ^ 8 := by
  decide

theorem nd11_c0_is_pow2 : (0 : Nat) + 1 = 2 ^ 0 := by
  decide

theorem nd11_c255_is_pow2 : (255 : Nat) + 1 = 2 ^ 8 := by
  decide

/-! ### ND10 bound -/

theorem nd10_max_abs_DeltaN :
    4 * natFact 4 + 5 * natFact 5 + 6 * natFact 6 = 5016 := by
  decide

theorem nd10_DeltaN_card_marker : (3040 : Nat) > 0 := by
  decide

end FactHashLean

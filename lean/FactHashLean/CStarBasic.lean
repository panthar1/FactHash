/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.

Basic C★ / pack-gate arithmetic for top-consecutive H3.
Axiom-audit safe (no sorry). See proofs/LEAN_PACKAGE.md.
-/
import FactHashLean.NatLemmas

namespace FactHashLean

/-- UniqueVal slot matching the paper: `U = a*c + k + 1`. -/
def slotU (a c k : Nat) : Nat := a * c + k + 1

/-- Top-consecutive pack as an `Int`. -/
def topPack (m : Nat) (Di Dj Dk : Int) : Int :=
  Di + Dj * ((m : Int) - 2) + Dk * (((m : Int) - 2) * ((m : Int) - 1))

/-- Gate `∃ μ, 2 * pack = a * μ`. -/
def packGate (a : Nat) (pack : Int) : Prop :=
  ∃ mu : Int, 2 * pack = (a : Int) * mu

/-- Representative `2e₁ - 6e₂ + 12e₃` from the unit-Δ congruence mod `m+1`. -/
def unitPackModForm (e1 e2 e3 : Int) : Int :=
  2 * e1 - 6 * e2 + 12 * e3

/-- `|2e1 - 6e2 + 12e3| ≤ 20` for signs in `{±1}`. -/
theorem unitPackModForm_abs_le_20
    (e1 e2 e3 : Int)
    (h1 : e1 = 1 ∨ e1 = -1)
    (h2 : e2 = 1 ∨ e2 = -1)
    (h3 : e3 = 1 ∨ e3 = -1) :
    (unitPackModForm e1 e2 e3).natAbs ≤ 20 := by
  rcases h1 with h1 | h1 <;> rcases h2 with h2 | h2 <;> rcases h3 with h3 | h3 <;>
    subst_vars <;> decide

/-- `e1 - 3e2 + 6e3 = 0` has no solutions in `{±1}³`. -/
theorem unit_sign_equation_impossible
    (e1 e2 e3 : Int)
    (h1 : e1 = 1 ∨ e1 = -1)
    (h2 : e2 = 1 ∨ e2 = -1)
    (h3 : e3 = 1 ∨ e3 = -1) :
    ¬ (e1 - 3 * e2 + 6 * e3 = 0) := by
  rcases h1 with h1 | h1 <;> rcases h2 with h2 | h2 <;> rcases h3 with h3 | h3 <;>
    subst_vars <;> decide

/--
Core Diophantine step of unit-Δ exclusion:
signs in `{±1}` cannot make `2e1 - 6e2 + 12e3 = 0`.
(Each of the 8 sign patterns is discharged by `decide`.)
-/
theorem unitPackModForm_ne_zero
    (e1 e2 e3 : Int)
    (h1 : e1 = 1 ∨ e1 = -1)
    (h2 : e2 = 1 ∨ e2 = -1)
    (h3 : e3 = 1 ∨ e3 = -1) :
    unitPackModForm e1 e2 e3 ≠ 0 := by
  rcases h1 with h1 | h1 <;> rcases h2 with h2 | h2 <;> rcases h3 with h3 | h3 <;>
    subst_vars <;> decide

/-- `m ≥ 20 → 20 ≤ m + 1`. -/
theorem twenty_le_succ_of_twenty_le (m : Nat) (hm : 20 ≤ m) : 20 ≤ m + 1 :=
  Nat.le_trans hm (Nat.le_succ m)

/-- `slotU` recovers the UniqueVal formula used throughout the note. -/
theorem slotU_eq (a c k : Nat) : slotU a c k = a * c + k + 1 := rfl

/-- Pack is linear in the first delta. -/
theorem topPack_add_Di (m : Nat) (Di Di' Dj Dk : Int) :
    topPack m (Di + Di') Dj Dk = topPack m Di Dj Dk + Di' := by
  simp [topPack, Int.add_assoc, Int.add_left_comm, Int.add_comm]

end FactHashLean

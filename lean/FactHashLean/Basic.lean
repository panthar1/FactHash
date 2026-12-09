/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.
Local Nat helpers (axiom-free: no propext / Quot.sound / choice).
-/
import FactHashLean.NatLemmas

namespace FactHashLean

/-- Factorial. -/
def fac : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fac n

theorem fac_zero : fac 0 = 1 := rfl
theorem fac_succ (n : Nat) : fac (n + 1) = (n + 1) * fac n := rfl

theorem fac_pos (n : Nat) : 0 < fac n := by
  induction n with
  | zero => exact Nat.zero_lt_one
  | succ n ih => exact Nat.mul_pos (Nat.succ_pos _) ih

theorem one_le_fac (n : Nat) : 1 ≤ fac n := Nat.succ_le_of_lt (fac_pos n)

/-- `n! + n·n! = (n+1)!`. -/
theorem mul_fac_add_fac (n : Nat) :
    fac n + n * fac n = (n + 1) * fac n := by
  have h₁ : fac n + n * fac n = 1 * fac n + n * fac n := by
    rw [Nat.one_mul]
  have h₂ : 1 * fac n + n * fac n = (1 + n) * fac n :=
    (AF.add_mul 1 n (fac n)).symm
  have h₃ : (1 + n) * fac n = (n + 1) * fac n := by
    rw [Nat.add_comm 1 n]
  exact (h₁.trans h₂).trans h₃

/-- `( (n+1)! − 1 ) + (n+1)·(n+1)! = (n+2)! − 1`. -/
theorem fac_succ_pred_add (n : Nat) :
    (fac (n + 1) - 1) + (n + 1) * fac (n + 1) = fac (n + 2) - 1 := by
  have hpos : 1 ≤ fac (n + 1) := one_le_fac (n + 1)
  have hsum : fac (n + 1) + (n + 1) * fac (n + 1) = (n + 2) * fac (n + 1) :=
    mul_fac_add_fac (n + 1)
  have hcomm :
      (fac (n + 1) - 1) + (n + 1) * fac (n + 1) =
        fac (n + 1) + (n + 1) * fac (n + 1) - 1 :=
    AF.sub_add_eq (n := fac (n + 1)) (k := 1) (m := (n + 1) * fac (n + 1)) hpos
  have hmid :
      fac (n + 1) + (n + 1) * fac (n + 1) - 1 =
        (n + 2) * fac (n + 1) - 1 := by
    rw [hsum]
  have hfac : (n + 2) * fac (n + 1) = fac (n + 2) := (fac_succ (n + 1)).symm
  calc
    (fac (n + 1) - 1) + (n + 1) * fac (n + 1)
        = fac (n + 1) + (n + 1) * fac (n + 1) - 1 := hcomm
    _ = (n + 2) * fac (n + 1) - 1 := hmid
    _ = fac (n + 2) - 1 := by rw [hfac]

end FactHashLean

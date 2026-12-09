/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.
Axiom-free Nat lemmas (avoid Init proofs that transitively use `propext`).
-/
namespace FactHashLean.AF

theorem add_right_cancel {n m k : Nat} (h : n + k = m + k) : n = m := by
  induction k generalizing n m with
  | zero => exact h
  | succ k ih =>
      exact ih (Nat.succ.inj h)

theorem add_left_cancel {n m k : Nat} (h : k + n = k + m) : n = m := by
  induction k generalizing n m with
  | zero =>
      rw [Nat.zero_add, Nat.zero_add] at h
      exact h
  | succ k ih =>
      have h' : (k + n).succ = (k + m).succ := by
        rw [← Nat.succ_add, ← Nat.succ_add]
        exact h
      exact ih (Nat.succ.inj h')

theorem add_mul (a b c : Nat) : (a + b) * c = a * c + b * c := by
  induction a with
  | zero =>
      rw [Nat.zero_add, Nat.zero_mul, Nat.zero_add]
  | succ a ih =>
      -- (succ a + b)*c = succ(a+b)*c = (a+b)*c + c = a*c + b*c + c
      -- succ a * c + b * c = a*c + c + b*c
      rw [Nat.succ_add, Nat.succ_mul, ih, Nat.succ_mul]
      -- ⊢ a*c + b*c + c = a*c + c + b*c
      exact Nat.add_right_comm (a * c) (b * c) c

theorem mul_assoc (a b c : Nat) : (a * b) * c = a * (b * c) := by
  induction a with
  | zero =>
      rw [Nat.zero_mul, Nat.zero_mul, Nat.zero_mul]
  | succ a ih =>
      rw [Nat.succ_mul, add_mul, ih, Nat.succ_mul]

theorem add_sub_cancel (n m : Nat) : n + m - m = n := by
  induction m generalizing n with
  | zero =>
      rw [Nat.add_zero, Nat.sub_zero]
  | succ m ih =>
      rw [Nat.add_succ, Nat.succ_sub_succ]
      exact ih n

theorem sub_add_cancel {n m : Nat} (h : m ≤ n) : n - m + m = n := by
  induction m generalizing n with
  | zero =>
      rw [Nat.sub_zero, Nat.add_zero]
  | succ m ih =>
      cases n with
      | zero =>
          cases h
      | succ n =>
          have hm : m ≤ n := Nat.le_of_succ_le_succ h
          rw [Nat.succ_sub_succ, Nat.add_succ, ih hm]

/-- `n - k + m = n + m - k` when `k ≤ n`. -/
theorem sub_add_eq {n k m : Nat} (h : k ≤ n) :
    n - k + m = n + m - k := by
  induction k generalizing n with
  | zero =>
      rw [Nat.sub_zero, Nat.sub_zero]
  | succ k ih =>
      cases n with
      | zero => cases h
      | succ n =>
          have hk : k ≤ n := Nat.le_of_succ_le_succ h
          -- LHS: succ n - succ k + m = n - k + m
          -- RHS: succ n + m - succ k = succ (n + m) - succ k = n + m - k
          rw [Nat.succ_sub_succ, Nat.succ_add, Nat.succ_sub_succ, ih hk]

theorem sub_pos_of_lt {a b : Nat} (h : b < a) : 0 < a - b := by
  induction b generalizing a with
  | zero =>
      rw [Nat.sub_zero]
      exact h
  | succ b ih =>
      cases a with
      | zero => exact absurd h (Nat.not_lt_zero _)
      | succ a =>
          have : b < a := Nat.lt_of_succ_lt_succ h
          rw [Nat.succ_sub_succ]
          exact ih this

end FactHashLean.AF

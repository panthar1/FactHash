/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.
UniqueVal injectivity (axiom-free: no div/mod Init lemmas).
-/
import FactHashLean.NatLemmas

namespace FactHashLean

def uniqueVal (x y a : Nat) : Nat := (a + 1) * x + y + 1

/-- On `y ≤ a`, `uniqueVal` recovers `(x,y)` uniquely. -/
theorem uniqueVal_injective
    {a x₁ y₁ x₂ y₂ : Nat}
    (hy₁ : y₁ ≤ a) (hy₂ : y₂ ≤ a)
    (h : uniqueVal x₁ y₁ a = uniqueVal x₂ y₂ a) :
    x₁ = x₂ ∧ y₁ = y₂ := by
  change (a + 1) * x₁ + y₁ + 1 = (a + 1) * x₂ + y₂ + 1 at h
  have heq : (a + 1) * x₁ + y₁ = (a + 1) * x₂ + y₂ :=
    AF.add_right_cancel h
  match decEq x₁ x₂ with
  | isTrue hx =>
      have hy : y₁ = y₂ := by
        have : (a + 1) * x₁ + y₁ = (a + 1) * x₁ + y₂ :=
          calc
            (a + 1) * x₁ + y₁ = (a + 1) * x₂ + y₂ := heq
            _ = (a + 1) * x₁ + y₂ := by rw [hx]
        exact AF.add_left_cancel this
      exact ⟨hx, hy⟩
  | isFalse hne =>
      cases Nat.lt_or_gt_of_ne hne with
      | inl hlt =>
          -- x₁ < x₂ ⇒ values cannot match
          have hx2 : x₁ + 1 ≤ x₂ := Nat.succ_le_of_lt hlt
          have hge :
              (a + 1) * (x₁ + 1) ≤ (a + 1) * x₂ :=
            Nat.mul_le_mul_left (a + 1) hx2
          have hrew : (a + 1) * (x₁ + 1) = (a + 1) * x₁ + (a + 1) := by
            rw [Nat.mul_succ]
          have hlow : (a + 1) * x₁ + y₁ ≤ (a + 1) * x₁ + a :=
            Nat.add_le_add_left hy₁ _
          have hstrict : (a + 1) * x₁ + a < (a + 1) * x₁ + (a + 1) :=
            Nat.add_lt_add_left (Nat.lt_succ_self a) _
          have hLHS : (a + 1) * x₁ + y₁ < (a + 1) * x₁ + (a + 1) :=
            Nat.lt_of_le_of_lt hlow hstrict
          have hRHS : (a + 1) * x₁ + (a + 1) ≤ (a + 1) * x₂ + y₂ := by
            have : (a + 1) * x₁ + (a + 1) ≤ (a + 1) * x₂ := by
              rw [← hrew]; exact hge
            exact Nat.le_trans this (Nat.le_add_right _ y₂)
          have : (a + 1) * x₁ + y₁ < (a + 1) * x₂ + y₂ :=
            Nat.lt_of_lt_of_le hLHS hRHS
          exact absurd heq (Nat.ne_of_lt this)
      | inr hlt =>
          have hx2 : x₂ + 1 ≤ x₁ := Nat.succ_le_of_lt hlt
          have hge :
              (a + 1) * (x₂ + 1) ≤ (a + 1) * x₁ :=
            Nat.mul_le_mul_left (a + 1) hx2
          have hrew : (a + 1) * (x₂ + 1) = (a + 1) * x₂ + (a + 1) := by
            rw [Nat.mul_succ]
          have hlow : (a + 1) * x₂ + y₂ ≤ (a + 1) * x₂ + a :=
            Nat.add_le_add_left hy₂ _
          have hstrict : (a + 1) * x₂ + a < (a + 1) * x₂ + (a + 1) :=
            Nat.add_lt_add_left (Nat.lt_succ_self a) _
          have hLHS : (a + 1) * x₂ + y₂ < (a + 1) * x₂ + (a + 1) :=
            Nat.lt_of_le_of_lt hlow hstrict
          have hRHS : (a + 1) * x₂ + (a + 1) ≤ (a + 1) * x₁ + y₁ := by
            have : (a + 1) * x₂ + (a + 1) ≤ (a + 1) * x₁ := by
              rw [← hrew]; exact hge
            exact Nat.le_trans this (Nat.le_add_right _ y₁)
          have : (a + 1) * x₂ + y₂ < (a + 1) * x₁ + y₁ :=
            Nat.lt_of_lt_of_le hLHS hRHS
          exact absurd heq (Ne.symm (Nat.ne_of_lt this))

end FactHashLean

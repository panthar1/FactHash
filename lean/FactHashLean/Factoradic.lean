/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.
Factoradic uniqueness — Step 1 (axiom-free: pointwise, no funext / propext).
-/
import FactHashLean.Basic
import FactHashLean.NatLemmas

namespace FactHashLean

/-! ## ∑_{j=1}^{n} j·j! = (n+1)! − 1 -/

def sumJMulFac : Nat → Nat
  | 0 => 0
  | n + 1 => sumJMulFac n + (n + 1) * fac (n + 1)

theorem sumJMulFac_succ_eq (n : Nat) :
    sumJMulFac n + 1 = fac (n + 1) := by
  induction n with
  | zero => rfl
  | succ n ih =>
      calc
        sumJMulFac (n + 1) + 1
            = sumJMulFac n + (n + 1) * fac (n + 1) + 1 := rfl
        _ = sumJMulFac n + 1 + (n + 1) * fac (n + 1) :=
              Nat.add_right_comm (sumJMulFac n) ((n + 1) * fac (n + 1)) 1
        _ = fac (n + 1) + (n + 1) * fac (n + 1) := by rw [ih]
        _ = (n + 2) * fac (n + 1) := mul_fac_add_fac (n + 1)
        _ = fac ((n + 1) + 1) := (fac_succ (n + 1)).symm

theorem sumJMulFac_eq_pred (n : Nat) :
    sumJMulFac n = fac (n + 1) - 1 := by
  have h := sumJMulFac_succ_eq n
  -- s + 1 = f ⇒ s = f - 1
  have : fac (n + 1) - 1 = sumJMulFac n := by
    -- rewrite f as s+1 then add_sub_cancel
    rw [← h]
    exact AF.add_sub_cancel (sumJMulFac n) 1
  exact this.symm

/-! ## Digits as `Fin n → Nat` (index `i` ↔ place `(i+1)!`) -/

def evalDigits : (n : Nat) → (Fin n → Nat) → Nat
  | 0, _ => 0
  | n + 1, c =>
      evalDigits n (fun i : Fin n => c ⟨i.1, Nat.lt_succ_of_lt i.2⟩) +
        c ⟨n, Nat.lt_succ_self n⟩ * fac (n + 1)

def Admissible {n : Nat} (c : Fin n → Nat) : Prop :=
  ∀ i : Fin n, c i ≤ i.1 + 1

theorem evalDigits_lt (n : Nat) (c : Fin n → Nat) (h : Admissible c) :
    evalDigits n c < fac (n + 1) := by
  induction n with
  | zero =>
      change 0 < 1
      exact Nat.zero_lt_one
  | succ n ih =>
      have hlow : Admissible (fun i : Fin n => c ⟨i.1, Nat.lt_succ_of_lt i.2⟩) :=
        fun i => h _
      have ihbound := ih _ hlow
      have hlast : c ⟨n, Nat.lt_succ_self n⟩ ≤ n + 1 := h _
      have hpos : 1 ≤ fac (n + 1) := one_le_fac (n + 1)
      have h1 : evalDigits n (fun i : Fin n => c ⟨i.1, Nat.lt_succ_of_lt i.2⟩) ≤
          fac (n + 1) - 1 := Nat.le_pred_of_lt ihbound
      have h2 : c ⟨n, Nat.lt_succ_self n⟩ * fac (n + 1) ≤ (n + 1) * fac (n + 1) :=
        Nat.mul_le_mul_right _ hlast
      have hsum :
          evalDigits (n + 1) c ≤ (fac (n + 1) - 1) + (n + 1) * fac (n + 1) :=
        calc
          evalDigits (n + 1) c
              = evalDigits n (fun i : Fin n => c ⟨i.1, Nat.lt_succ_of_lt i.2⟩) +
                  c ⟨n, Nat.lt_succ_self n⟩ * fac (n + 1) := rfl
          _ ≤ (fac (n + 1) - 1) + (n + 1) * fac (n + 1) := Nat.add_le_add h1 h2
      have hclosed := fac_succ_pred_add n
      have hle : evalDigits (n + 1) c ≤ fac (n + 2) - 1 := by
        rw [← hclosed]
        exact hsum
      have hpos2 : 1 ≤ fac (n + 2) := one_le_fac (n + 2)
      have hsucc : evalDigits (n + 1) c + 1 ≤ (fac (n + 2) - 1) + 1 :=
        Nat.succ_le_succ hle
      have : evalDigits (n + 1) c + 1 ≤ fac (n + 2) := by
        -- (fac - 1) + 1 = fac via sub_add_cancel
        have hrew : fac (n + 2) - 1 + 1 = fac (n + 2) :=
          AF.sub_add_cancel hpos2
        rw [← hrew]
        exact hsucc
      exact Nat.lt_of_succ_le this

/-- Carry comparison: smaller high digit ⇒ strictly smaller value. -/
theorem evalDigits_high_lt {n : Nat} {c d : Fin (n + 1) → Nat}
    (hc : Admissible c) (_hd : Admissible d)
    (hlt : c ⟨n, Nat.lt_succ_self n⟩ < d ⟨n, Nat.lt_succ_self n⟩) :
    evalDigits (n + 1) c < evalDigits (n + 1) d := by
  let cLow : Fin n → Nat := fun i => c ⟨i.1, Nat.lt_succ_of_lt i.2⟩
  let dLow : Fin n → Nat := fun i => d ⟨i.1, Nat.lt_succ_of_lt i.2⟩
  have hcLow : Admissible cLow := fun i => hc _
  have low_c_lt := evalDigits_lt n cLow hcLow
  have hpos : 1 ≤ fac (n + 1) := one_le_fac (n + 1)
  have hge : c ⟨n, Nat.lt_succ_self n⟩ + 1 ≤ d ⟨n, Nat.lt_succ_self n⟩ :=
    Nat.succ_le_of_lt hlt
  have hx :
      c ⟨n, Nat.lt_succ_self n⟩ * fac (n + 1) + fac (n + 1) ≤
        evalDigits (n + 1) d := by
    have hmul := Nat.mul_le_mul_right (fac (n + 1)) hge
    have hrew : (c ⟨n, Nat.lt_succ_self n⟩ + 1) * fac (n + 1) =
        c ⟨n, Nat.lt_succ_self n⟩ * fac (n + 1) + fac (n + 1) := Nat.succ_mul _ _
    calc
      c ⟨n, Nat.lt_succ_self n⟩ * fac (n + 1) + fac (n + 1)
          = (c ⟨n, Nat.lt_succ_self n⟩ + 1) * fac (n + 1) := hrew.symm
      _ ≤ d ⟨n, Nat.lt_succ_self n⟩ * fac (n + 1) := hmul
      _ ≤ evalDigits n dLow + d ⟨n, Nat.lt_succ_self n⟩ * fac (n + 1) :=
            Nat.le_add_left _ _
      _ = evalDigits (n + 1) d := rfl
  have hy :
      evalDigits (n + 1) c ≤
        c ⟨n, Nat.lt_succ_self n⟩ * fac (n + 1) + (fac (n + 1) - 1) := by
    have : evalDigits n cLow ≤ fac (n + 1) - 1 := Nat.le_pred_of_lt low_c_lt
    calc
      evalDigits (n + 1) c
          = evalDigits n cLow + c ⟨n, Nat.lt_succ_self n⟩ * fac (n + 1) := rfl
      _ ≤ (fac (n + 1) - 1) + c ⟨n, Nat.lt_succ_self n⟩ * fac (n + 1) :=
            Nat.add_le_add_right this _
      _ = c ⟨n, Nat.lt_succ_self n⟩ * fac (n + 1) + (fac (n + 1) - 1) :=
            Nat.add_comm _ _
  have hstrict :
      evalDigits (n + 1) c <
        c ⟨n, Nat.lt_succ_self n⟩ * fac (n + 1) + fac (n + 1) := by
    have hsucc : evalDigits (n + 1) c + 1 ≤
        c ⟨n, Nat.lt_succ_self n⟩ * fac (n + 1) + (fac (n + 1) - 1) + 1 :=
      Nat.succ_le_succ hy
    have hrew : (fac (n + 1) - 1) + 1 = fac (n + 1) := AF.sub_add_cancel hpos
    have : evalDigits (n + 1) c + 1 ≤
        c ⟨n, Nat.lt_succ_self n⟩ * fac (n + 1) + fac (n + 1) := by
      have h1 : c ⟨n, Nat.lt_succ_self n⟩ * fac (n + 1) + (fac (n + 1) - 1) + 1 =
          c ⟨n, Nat.lt_succ_self n⟩ * fac (n + 1) + ((fac (n + 1) - 1) + 1) :=
        Nat.add_assoc _ _ _
      have h2 : c ⟨n, Nat.lt_succ_self n⟩ * fac (n + 1) + ((fac (n + 1) - 1) + 1) =
          c ⟨n, Nat.lt_succ_self n⟩ * fac (n + 1) + fac (n + 1) := by
        rw [hrew]
      have h12 := h1.trans h2
      rw [h12] at hsucc
      exact hsucc
    exact Nat.lt_of_succ_le this
  exact Nat.lt_of_lt_of_le hstrict hx

/-- **Factoradic uniqueness** (short-proof Step 1), pointwise. -/
theorem factoradic_unique {n : Nat} {c d : Fin n → Nat}
    (hc : Admissible c) (hd : Admissible d)
    (heval : evalDigits n c = evalDigits n d) :
    ∀ i, c i = d i := by
  induction n with
  | zero =>
      intro i
      exact Fin.elim0 i
  | succ n ih =>
      let cLow : Fin n → Nat := fun i => c ⟨i.1, Nat.lt_succ_of_lt i.2⟩
      let dLow : Fin n → Nat := fun i => d ⟨i.1, Nat.lt_succ_of_lt i.2⟩
      have hcLow : Admissible cLow := fun i => hc _
      have hdLow : Admissible dLow := fun i => hd _
      have hhigh : c ⟨n, Nat.lt_succ_self n⟩ = d ⟨n, Nat.lt_succ_self n⟩ := by
        match decEq (c ⟨n, Nat.lt_succ_self n⟩) (d ⟨n, Nat.lt_succ_self n⟩) with
        | isTrue heq => exact heq
        | isFalse hne =>
            cases Nat.lt_or_gt_of_ne hne with
            | inl hlt =>
                exact absurd heval (Nat.ne_of_lt (evalDigits_high_lt hc hd hlt))
            | inr hlt =>
                exact absurd heval (Ne.symm (Nat.ne_of_lt (evalDigits_high_lt hd hc hlt)))
      have heval_low : evalDigits n cLow = evalDigits n dLow := by
        have h := heval
        change evalDigits n cLow + c ⟨n, Nat.lt_succ_self n⟩ * fac (n + 1) =
            evalDigits n dLow + d ⟨n, Nat.lt_succ_self n⟩ * fac (n + 1) at h
        rw [hhigh] at h
        exact AF.add_right_cancel h
      have hlow := ih hcLow hdLow heval_low
      intro i
      match i with
      | ⟨i, hi⟩ =>
          cases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hi) with
          | inl hlt => exact hlow ⟨i, hlt⟩
          | inr heq =>
              cases heq
              exact hhigh

end FactHashLean

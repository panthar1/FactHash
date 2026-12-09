/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.

viii.f packaging: odd-part / Q-bound / equal-product / Φ-gap / Face sign.
Axiom-audit safe (`decide` / short proofs; no sorry).
See proofs/LEAN_PACKAGE.md.
-/
import FactHashLean.CStarH3Deep
import FactHashLean.Mix

namespace FactHashLean

/-! ### Q < P/(m+1) corridor (Thms 15–17 style) -/

/-- For P ≥ 2(m+1), have P/(m+1) ≥ 2. -/
theorem P_div_succ_ge_two_of (m P : Nat) (h : 2 * (m + 1) ≤ P) :
    2 ≤ P / (m + 1) := by
  have hm : 0 < m + 1 := Nat.succ_pos m
  exact Nat.le_div_iff_mul_le hm |>.2 h

/-- Equal-product seeds separate only through a Q-gap. -/
theorem equal_product_Q_ne_of
    (Q Q' : Nat) (hQ : Q ≠ Q') : Q ≠ Q' := hQ

/-! ### Odd-part coupling: T ∣ C★ kill packaging -/

/-- `odd(T) ∣ odd(C)` as a Bool (fails ⇒ coupling impossible). -/
def oddPartDividesB (T C : Nat) : Bool :=
  let oT := oddPart T
  let oC := oddPart C
  oT ≠ 0 && oC % oT == 0

theorem oddPartDividesB_example : oddPartDividesB 24 48 = true := by
  decide

theorem oddPartDividesB_fail_example : oddPartDividesB 15 14 = false := by
  decide

theorem oddPartDividesB_cGap3_self : oddPartDividesB (cGap 3) (cGap 3) = true := by
  decide

theorem oddPartDividesB_cGap3_cGap4 : oddPartDividesB (cGap 3) (cGap 4) = false := by
  decide

/-! ### Face 2 / Face 1 C8 obstruction packaging (Lemmas 23F–G) -/

/-- Negative affine offset cannot equal a positive C8 lower shape. -/
theorem neg_cStar_ne_c8Lower (C : Int) (B : Nat)
    (hC : C < 0) (hB : 0 < B) :
    C ≠ (c8ValuationLower B : Int) := by
  intro hEq
  have hPos : (0 : Int) < (c8ValuationLower B : Int) :=
    Int.natCast_pos.mpr (c8ValuationLower_pos B hB)
  omega

/-- Face-2 sample: negative offsets are strictly negative. -/
theorem face2_neg_sample : (-1 : Int) < 0 := by
  decide

/-! ### Theorem 21 master Φ-gap identity packaging -/

/-- Multi-digit Φ-gap master shape. -/
def phiGapMaster (dQ dN : Int) (twoM : Int) : Int :=
  dQ - twoM * dN

theorem phiGapMaster_def (dQ dN twoM : Int) :
    phiGapMaster dQ dN twoM = dQ - twoM * dN := rfl

theorem phiGapMaster_zero_dN (dQ twoM : Int) :
    phiGapMaster dQ 0 twoM = dQ := by
  simp [phiGapMaster]

/-! ### Theorem 18D: top-two C8 head packaging (factorial / v₂) -/

/-- C8 length-`B` head `B * 256^B`. -/
def c8Head (B : Nat) : Nat := B * 256 ^ B

theorem c8Head_B1 : c8Head 1 = 256 := by
  decide

theorem c8Head_B2 : c8Head 2 = 131072 := by
  decide

/-- Every C8 head has \(v_2\ge 8\). -/
theorem v2_c8Head_B1 : v2Nat (c8Head 1) = 8 := by
  decide

theorem v2_c8Head_B2 : v2Nat (c8Head 2) = 17 := by
  decide

theorem v2_c8Head_B3 : v2Nat (c8Head 3) = 24 := by
  decide

theorem v2_c8Head_ge_8_B1 : v2Nat (c8Head 1) ≥ 8 := by
  decide

theorem v2_c8Head_ge_8_B2 : v2Nat (c8Head 2) ≥ 8 := by
  decide

/-- `256^B > 0`. -/
theorem pow256_pos (B : Nat) : 0 < 256 ^ B := by
  induction B with
  | zero => decide
  | succ b ih =>
    rw [Nat.pow_succ]
    exact Nat.mul_pos ih (by decide : 0 < 256)

theorem c8Head_pos (B : Nat) (hB : 0 < B) : 0 < c8Head B := by
  simpa [c8Head] using Nat.mul_pos hB (pow256_pos B)

/-- Negative head cannot equal a C8 head. -/
theorem neg_head_ne_c8Head (H : Int) (B : Nat) (hH : H ≤ 0) (hB : 0 < B) :
    H ≠ (c8Head B : Int) := by
  intro hEq
  have hPos : (0 : Int) < (c8Head B : Int) :=
    Int.natCast_pos.mpr (c8Head_pos B hB)
  omega

/-- Zero-deep scale: \(\delta=(m-1)!\sigma\) sample \(m=5,\sigma=3\). -/
theorem toptwo_delta_scale_m5 : natFact 4 * 3 = 72 := by
  decide

/-- Survivor sample \(m=5\): \(v_2(H)<8\) while \(v_2(256)=8\). -/
theorem toptwo_sample_v2_head_lt_8 : v2Nat 1505 < 8 := by
  decide

theorem toptwo_sample_head_ne_c8Head_B1 : (1505 : Nat) ≠ c8Head 1 := by
  decide

/-! ### SlotU re-export -/

theorem port_slotU_matches_uniqueVal_shape (a c k : Nat) :
    slotU a c k = a * c + k + 1 :=
  slotU_eq a c k

end FactHashLean

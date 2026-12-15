/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.

Theorem 18D (top-two reconstructed seed ≠ C8): factorial head identity,
C8-head v₂ ≥ 8, negative-head kill, sample decide cores (ND-T).
Axiom-audit safe (`decide` / short proofs only).
See proofs/injectivity-attempt.md Theorem 18 / 18D.
-/
import FactHashLean.CStarPort

namespace FactHashLean

/-! ### C8 head `B * 256^B` and \(v_2\ge 8\) -/

theorem v2_c8Head_ge_8_B3 : v2Nat (c8Head 3) ≥ 8 := by
  decide

theorem v2_c8Head_B4 : v2Nat (c8Head 4) = 34 := by
  decide

theorem v2_c8Head_ge_8_B4 : v2Nat (c8Head 4) ≥ 8 := by
  decide

/-- Specimens: \(v_2(B\cdot 256^B)=v_2(B)+8B\). -/
theorem v2_c8Head_formula_B1 : v2Nat (c8Head 1) = v2Nat 1 + 8 * 1 := by
  decide

theorem v2_c8Head_formula_B2 : v2Nat (c8Head 2) = v2Nat 2 + 8 * 2 := by
  decide

/-! ### Zero-deep factorial head identity (Thm 18D(i)) -/

/-- Top-two product-reversal gap `D = a t α' - s β`. -/
def topTwoD (a s t alpha' beta : Nat) : Int :=
  (a : Int) * t * alpha' - s * beta

/-- `ρ = D (c'_m m + c'_{m-1}) - σ α β` (Int form). -/
def topTwoRho (D : Int) (m cmp cm1p sigma alpha beta : Nat) : Int :=
  D * ((cmp * m + cm1p : Nat) : Int) - (sigma : Int) * alpha * beta

/-- Zero-deep `e = 2 m σ / a` (requires `a ∣ 2 m σ` in the Nat quotient). -/
def topTwoE (m a sigma : Nat) : Nat := 2 * m * sigma / a

/-- Direct expansion used by 18D: if `D * npr = δαβ - t - e` then
`D*(Np-npr) = D*Np - δαβ + t + e`. -/
theorem topTwo_head_expand
    (D Np npr delta alpha beta t e : Int)
    (h : D * npr = delta * alpha * beta - t - e) :
    D * (Np - npr) = D * Np - delta * alpha * beta + t + e := by
  have h1 : D * (Np - npr) = D * Np - D * npr := by
    simp [Int.mul_sub]
  rw [h1, h]
  omega

/-- Factoradic zero-deep `Np = (m-1)! (cmp*m + cm1p)`. -/
theorem topTwo_Np_zero_deep (fac cmp m cm1p : Nat) :
    fac * (cmp * m + cm1p) = fac * cmp * m + fac * cm1p := by
  rw [Nat.mul_add, Nat.mul_assoc]

/-- Sample params at first zero-deep survivor `m=5`. -/
theorem topTwo_sample_m5_sigma : (1 : Nat) * 5 - 2 = 3 := by
  decide

theorem topTwo_sample_m5_D : (6 : Nat) * 2 * 1 - 1 * 11 = 1 := by
  decide

theorem topTwo_sample_m5_e : 2 * 5 * 3 / 6 = 5 := by
  decide

theorem topTwo_sample_m5_div : (6 * natFact 4) ∣ (2 * 5 * (natFact 4 * 3)) := by
  decide

/-- Head sample from the note probe: `H = -1505` (negative ⇒ not C8). -/
theorem topTwo_sample_m5_head_neg : (-1505 : Int) < 0 := by
  decide

theorem topTwo_sample_m5_neg_ne_c8 :
    (-1505 : Int) ≠ (c8Head 1 : Int) :=
  neg_head_ne_c8Head (-1505) 1 (by decide) (by decide)

/-- Positive-head survivor sample `m=7`: `H=5690`, `v₂=1 < 8`. -/
theorem topTwo_sample_m7_v2 : v2Nat 5690 = 1 := by
  decide

theorem topTwo_sample_m7_v2_lt_8 : v2Nat 5690 < 8 := by
  decide

theorem topTwo_sample_m7_ne_c8Heads :
    (5690 : Nat) ≠ c8Head 1 ∧
    (5690 : Nat) ≠ c8Head 2 ∧
    (5690 : Nat) ≠ c8Head 3 := by
  decide

/-- Positive-head sample `H=26330`, `v₂=1`. -/
theorem topTwo_sample_m7b_v2_lt_8 : v2Nat 26330 < 8 := by
  decide

/-! ### Finite `(m,B)` envelope markers (ND-T) -/

/-- Crude `D ≤ (m+1)^3` envelope used in 18D(iii). -/
theorem topTwo_D_bound_m5 : (5 : Nat) * (5 ^ 2 - 1) ≤ (5 + 1) ^ 3 := by
  decide

theorem topTwo_D_bound_m12 : (12 : Nat) * (12 ^ 2 - 1) ≤ (12 + 1) ^ 3 := by
  decide

/-- `B=1` forces `(m-1)! ≤ 256 (m+1)^3` — fails for large `m` (sample). -/
theorem topTwo_B1_fact_beats_m12 : natFact 11 > 256 * (12 + 1) ^ 3 := by
  decide

theorem topTwo_B1_fact_ok_m8 : natFact 7 ≤ 256 * (8 + 1) ^ 3 := by
  decide

/-- Zero-deep `π = (m-1)!` for all-zero deep digits (definitional product). -/
theorem topTwo_pi_zero_deep_m5 :
    (2 : Nat) * 3 * 4 = natFact 4 := by
  decide

theorem topTwo_pi_zero_deep_m7 :
    (2 : Nat) * 3 * 4 * 5 * 6 = natFact 6 := by
  decide

/-- `e = 2 m σ / a` with `a | 2σ` sample (`m=7,a=8,σ=4`). -/
theorem topTwo_e_formula_m7 : 2 * 7 * 4 / 8 = 7 := by
  decide

/-- Subfactorial link used elsewhere for \(c_g\); scale check. -/
theorem topTwo_cg_scale_matches_fact : cGap 3 = 3 * subfact 2 * natFact 4 := by
  decide

end FactHashLean

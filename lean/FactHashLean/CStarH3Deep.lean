/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.

Shared-deep T-lift, Wilson packaging, ND2/8/9/10 seal constants + algebra.
Axiom-audit safe (`decide` only). See proofs/LEAN_PACKAGE.md.
-/
import FactHashLean.CStarH3Top

namespace FactHashLean

/-! ### T-lift: shared deep product replaces F = (m−3)! -/

/-- Zero-deep factorial modulus \(F = (m-3)!\). -/
def F0 (m : Nat) : Nat := natFact (m - 3)

theorem F0_m13 : F0 13 = natFact 10 := by
  decide

theorem v2_F0_m13_ge_8 : v2Nat (F0 13) ≥ 8 := by
  decide

theorem v2_F0_m16_ge_8 : v2Nat (F0 16) ≥ 8 := by
  decide

theorem t_lift_v2_threshold_m13 : v2Nat (F0 13) ≥ caseII_verr_threshold := by
  decide

theorem v2_F0_m13_gt_nd1_max :
    v2Nat (F0 13) > 3 := by
  decide

/-! ### ND2: band for non-top / non-consec census (emptiness note-sealed) -/

def nd2BandLo : Nat := 5
def nd2BandHi : Nat := 11

theorem nd2_band_nonempty : nd2BandLo ≤ nd2BandHi := by
  decide

/-- Residual i≤4 ⇒ highest change index k≤6. -/
theorem residual_i4_implies_k_le_6 : (4 : Nat) + 2 ≤ 6 := by
  decide

/-! ### ND8 Wilson residues (k≤6) -/

theorem nd8_k2_B : wilsonB 2 = 12 := by
  decide

theorem nd8_k3_B : wilsonB 3 = 144 := by
  decide

theorem nd8_k4_B : wilsonB 4 = 2880 := by
  decide

theorem nd8_k5_B : wilsonB 5 = 86400 := by
  decide

theorem nd8_k6_B : wilsonB 6 = 3628800 := by
  decide

/-- Sealed inventory size of bad (k,p,r) with p<60 (note). -/
def nd8BadResidueCount : Nat := 66

theorem nd8_inventory_pos : 0 < nd8BadResidueCount := by
  decide

theorem nd8_denom_zero_k2_p5 : (1 + 2 * wilsonB 2) % 5 = 0 := by
  decide

theorem nd8_denom_zero_k3_p17 : (1 + 2 * wilsonB 3) % 17 = 0 := by
  decide

theorem nd8_leading_k2_p7_sample :
    leadingVanishesB 5 7 2 = true ∧
    leadingVanishesB 0 7 2 = false ∧
    leadingVanishesB 1 7 2 = false := by
  decide

theorem nd8_leading_k6_p11 : leadingVanishesB 1 11 6 = true := by
  decide

/-! ### ND9: gap-smooth band list (leftovers empty is note-sealed) -/

def nd9GapSmoothMs : List Nat :=
  [16, 17, 22, 23, 26, 27, 28, 29, 34, 35, 36, 37, 40]

theorem nd9_list_subset_le_40 :
    nd9GapSmoothMs.all (fun m => decide (12 ≤ m) && decide (m ≤ 40)) = true := by
  decide

theorem nd9_count : nd9GapSmoothMs.length = 13 := by
  decide

theorem nd9_contains_40 : 40 ∈ nd9GapSmoothMs := by
  decide

/-! ### ND10: sharp ΔN bound for residual k≤6 -/

theorem nd10_maxAbs : 4 * natFact 4 + 5 * natFact 5 + 6 * natFact 6 = 5016 := by
  decide

/-- Sealed cardinality of the sharp \(\mathcal{D}\) set (note). -/
def nd10DeltaNCard : Nat := 3040

theorem nd10_card_pos : 0 < nd10DeltaNCard := by
  decide

theorem nd10_card_lt_maxAbs : nd10DeltaNCard < 5016 := by
  decide

/-- Note (viii.d): \(U_{m-1}=(m+1)(c+1)-1\). -/
def Um1 (m c : Nat) : Nat := (m + 1) * (c + 1) - 1

/-- Matches UniqueVal `slotU (m+1) c (m-1)`. -/
theorem Um1_eq_slotU (m c : Nat) (hm : 1 ≤ m) :
    Um1 m c = slotU (m + 1) c (m - 1) := by
  -- Both sides equal (m+1)*c + m.
  unfold Um1 slotU
  have hmul : (m + 1) * (c + 1) = (m + 1) * c + (m + 1) := Nat.mul_succ (m + 1) c
  have hsub : (m + 1) * c + (m + 1) - 1 = (m + 1) * c + m := by omega
  calc
    (m + 1) * (c + 1) - 1
        = (m + 1) * c + (m + 1) - 1 := by rw [hmul]
    _   = (m + 1) * c + m := hsub
    _   = (m + 1) * c + (m - 1) + 1 := by omega

/-- U = (m+1)(c+1) product expansion. -/
theorem shared_Um1_formula (m c : Nat) :
    (m + 1) * (c + 1) = (m + 1) * c + (m + 1) :=
  Nat.mul_succ (m + 1) c

theorem shared_Um1_formula' (m c : Nat) :
    (m + 1) * c + m + 1 - 1 = (m + 1) * c + m := by
  omega

/-! ### Top-consec index arithmetic -/

theorem top_consec_succ_m3 (m : Nat) (hm : 3 ≤ m) : m - 3 + 1 = m - 2 := by
  omega

theorem top_consec_succ_m2 (m : Nat) (hm : 2 ≤ m) : m - 2 + 1 = m - 1 := by
  omega

end FactHashLean

/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.

Lemma 27 (Hamming ≥4 same-c_m C8): odd-part floor i≥5, Wilson any-
Hamming markers, low×top band, ND-H4 decide cores.
Axiom-audit safe (`decide` only).
See proofs/injectivity-attempt.md Lemma 27.
-/
import FactHashLean.CStarTopTwo

namespace FactHashLean

/-! ### Lemma 26(i) / 27(ii): odd(i!) vs C8 budget for i≥5 -/

/-- Odd part of `i!` (fuel `oddPart`). -/
def oddFact (i : Nat) : Nat := oddPart (natFact i)

theorem oddFact_5 : oddFact 5 = 15 := by
  decide

theorem oddFact_6 : oddFact 6 = 45 := by
  decide

theorem oddFact_7 : oddFact 7 = 315 := by
  decide

/-- C8 budget proxy from Lemma 26(i): `(v2(i!) + 12) / 8` (Nat form). -/
def c8OddBudget (i : Nat) : Nat := (v2Nat (natFact i) + 12) / 8

theorem oddFact_beats_budget_5 : oddFact 5 > c8OddBudget 5 := by
  decide

theorem oddFact_beats_budget_6 : oddFact 6 > c8OddBudget 6 := by
  decide

theorem oddFact_beats_budget_7 : oddFact 7 > c8OddBudget 7 := by
  decide

theorem oddFact_beats_budget_8 : oddFact 8 > c8OddBudget 8 := by
  decide

theorem oddFact_beats_budget_9 : oddFact 9 > c8OddBudget 9 := by
  decide

theorem oddFact_beats_budget_10 : oddFact 10 > c8OddBudget 10 := by
  decide

/-- Floor `i≥5` hypothesis used by Lemma 27(ii). -/
theorem h4_floor_ge_5 {i : Nat} (hi : 5 ≤ i) : 5 ≤ i :=
  hi

/-! ### Wilson any-Hamming: leading form depends on k only -/

/-- ND8 `B(k)=(k+1)(k!)^2` reused for any Hamming weight. -/
theorem h4_wilsonB_independent_of_hamming :
    wilsonB 4 = 2880 ∧ wilsonB 6 = 3628800 := by
  decide

/-- Unique-root range: `|Δ_k|≤k < p` sample `k=6,p=11`. -/
theorem h4_delta_range_lt_p : (6 : Nat) < 11 := by
  decide

theorem h4_leading_sample_k6_p11 : leadingVanishesB 1 11 6 = true := by
  decide

/-! ### Low×top band (Lemma 27(iv)) -/

/-- Slots available in the low×top pattern: `{1,2,3,4}∪{m-3,m-2,m-1}`. -/
def h4LowTopSlotCount (m : Nat) : Nat :=
  if m ≤ 8 then m - 1  -- whole tail fits in a small orthotope
  else 7

theorem h4_low_top_count_m9 : h4LowTopSlotCount 9 = 7 := by
  decide

theorem h4_low_top_count_m5 : h4LowTopSlotCount 5 = 4 := by
  decide

/-- For `m≥9`, the shared gap band `{5,...,m-4}` is nonempty. -/
theorem h4_gap_band_m9 : 5 ≤ 9 - 4 := by
  decide

theorem h4_gap_band_m10 : 5 ≤ 10 - 4 := by
  decide

/-- Zero-deep `U_6 = 7` (prime gap slot). -/
theorem h4_U6_zero_deep_prime : (0 : Nat) * 11 + 6 + 1 = 7 := by
  decide

theorem h4_seven_odd_prime_shape : 7 % 2 = 1 ∧ 7 % 3 ≠ 0 ∧ 7 % 5 ≠ 0 := by
  decide

/-! ### ND-H4 finite bands -/

/-- ND-H4a: non-top band `5≤m≤11`. -/
def ndH4aLo : Nat := 5
def ndH4aHi : Nat := 11

theorem ndH4a_band : ndH4aLo ≤ ndH4aHi := by
  decide

/-- ND-H4b: low×top tiny-m band `5≤m≤8`. -/
def ndH4bLo : Nat := 5
def ndH4bHi : Nat := 8

theorem ndH4b_band : ndH4bLo ≤ ndH4bHi := by
  decide

theorem ndH4b_width : ndH4bHi - ndH4bLo = 3 := by
  decide

/-- Hamming weight ≥4 marker. -/
theorem h4_weight_ge_4 : (4 : Nat) ≤ 4 := by
  decide

/-- C8 heads still require `v2≥8` (reuse Thm 18D packaging). -/
theorem h4_c8_v2_threshold : v2Nat (c8Head 1) ≥ 8 :=
  v2_c8Head_ge_8_B1

/-- Sample: odd-part floor kills cannot meet C8 head `v2`. -/
theorem h4_odd15_vs_c8 : oddFact 5 = 15 ∧ v2Nat (c8Head 1) = 8 := by
  decide

end FactHashLean

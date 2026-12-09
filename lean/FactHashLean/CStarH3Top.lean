/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.

Top-consecutive H3: C★ = N − t packaging, Case I/II constants, ND1/11/13
shapes, ND12 full band. Axiom-audit safe (`decide` only).
See proofs/LEAN_PACKAGE.md for decide-vs-seal split.
-/
import FactHashLean.CStarH2

namespace FactHashLean

/-! ### C★ = N − t on top-consec secondary -/

/-- Affine collision offset when secondary holds: `C★ = N - t`. -/
def cStarOf (N t : Int) : Int := N - t

theorem cStarOf_eq (N t : Int) : cStarOf N t = N - t := rfl

/-- Case I: unequal 2-valuations force \(v_2(t)\le 0\) bound used in the note. -/
def caseI_v2_t_bound : Nat := 0

theorem caseI_v2_t_bound_le_7 : caseI_v2_t_bound ≤ 7 := by
  decide

/-- Case II Diff 2-valuation threshold. -/
def caseII_verr_threshold : Nat := 8

theorem caseII_verr_threshold_eq : caseII_verr_threshold = 8 := by
  decide

/-- Ratio lemma constant (\(\lvert R_1\rvert < 255\lvert\delta_1\rvert\)). -/
def ratioBound : Nat := 255

theorem ratioBound_gt_50 : ratioBound > 50 := by
  decide

theorem ratioBound_gt_observed_nd3 : (51 : Nat) < ratioBound := by
  decide

/-! ### Unit-Δ recall -/

theorem h3_unit_delta_excluded_sign_pattern :
    unitPackModForm 1 1 1 ≠ 0 := by
  decide

/-! ### ND1: six top-consec secondary hits (note viii.b) -/

/-- Absolute values of the six C★ hits (signs ignored for v₂). -/
def nd1_CStarAbs : List Nat :=
  [4354, 1142, 25000, 1283864, 38732395, 24217199]

theorem nd1_six_hits : nd1_CStarAbs.length = 6 := by
  decide

theorem nd1_v2_4354 : v2Nat 4354 = 1 := by
  decide

theorem nd1_v2_1142 : v2Nat 1142 = 1 := by
  decide

theorem nd1_v2_25000 : v2Nat 25000 = 3 := by
  decide

theorem nd1_v2_1283864 : v2Nat 1283864 = 3 := by
  decide

theorem nd1_v2_38732395 : v2Nat 38732395 = 0 := by
  decide

theorem nd1_v2_24217199 : v2Nat 24217199 = 0 := by
  decide

theorem nd1_max_v2_eq_3 :
    Nat.max (v2Nat 4354)
      (Nat.max (v2Nat 1142)
        (Nat.max (v2Nat 25000)
          (Nat.max (v2Nat 1283864)
            (Nat.max (v2Nat 38732395) (v2Nat 24217199))))) = 3 := by
  decide

/-- All six absolute hits have \(v_2\le 3\) (Case II threshold is 8). -/
theorem nd1_all_v2_lt_caseII :
    nd1_CStarAbs.all (fun c => decide (v2Nat c < caseII_verr_threshold)) = true := by
  decide

/-- Hit (m, c_m) pairs from the note (duplicates kept as listed). -/
def nd1_hits : List (Nat × Nat) :=
  [(6, 0), (6, 0), (7, 1), (9, 3), (10, 0), (10, 4)]

theorem nd1_hits_length : nd1_hits.length = 6 := by
  decide

theorem nd1_hit0 : nd1_hits[0]? = some (6, 0) := by
  decide

theorem nd1_hit5 : nd1_hits[5]? = some (10, 4) := by
  decide

theorem nd1_hits_m_le_12 :
    nd1_hits.all (fun p => decide (p.1 ≤ 12)) = true := by
  decide

/-! ### ND3 / ND4 band endpoints (emptiness is note-sealed) -/

def nd3BandLo : Nat := 13
def nd3BandHi : Nat := 63

theorem nd3_band_nonempty : nd3BandLo ≤ nd3BandHi := by
  decide

theorem nd4_shares_nd3_band : nd3BandLo = 13 ∧ nd3BandHi = 63 := by
  decide

/-! ### ND11 / ND13 sparse locus shapes -/

/-- ND11: power of two test (fuel-free). -/
def isPow2 (n : Nat) : Bool :=
  n ≠ 0 && n &&& (n - 1) == 0

theorem nd11_m255_pow2 : isPow2 (255 + 1) = true := by
  decide

theorem nd11_cm0_pow2 : isPow2 (0 + 1) = true := by
  decide

theorem nd11_cm255_pow2 : isPow2 (255 + 1) = true := by
  decide

theorem nd11_not_pow2_example : isPow2 12 = false := by
  decide

/-- ND13 shape: m = 2^α·u − 1 with small odd u (examples). -/
theorem nd13_m767 : 767 + 1 = 256 * 3 := by
  decide

theorem nd13_m1279 : 1279 + 1 = 256 * 5 := by
  decide

theorem nd13_m1791 : 1791 + 1 = 256 * 7 := by
  decide

theorem nd13_cofactors_odd :
    (3 % 2 = 1) ∧ (5 % 2 = 1) ∧ (7 % 2 = 1) := by
  decide

/-! ### ND12 full band via recursive Bool (64..383), chunked for `decide` -/

/-- Check `floor2 m * 767 > rBullet m` for `count` successive m starting at `m`. -/
def nd12BandCheck : Nat → Nat → Bool
  | 0, _ => true
  | count + 1, m =>
    (floor2 m * 767 > rBullet m) && nd12BandCheck count (m + 1)

theorem nd12_band_64 : nd12BandCheck 40 64 = true := by
  decide

theorem nd12_band_104 : nd12BandCheck 40 104 = true := by
  decide

theorem nd12_band_144 : nd12BandCheck 40 144 = true := by
  decide

theorem nd12_band_184 : nd12BandCheck 40 184 = true := by
  decide

theorem nd12_band_224 : nd12BandCheck 40 224 = true := by
  decide

theorem nd12_band_264 : nd12BandCheck 40 264 = true := by
  decide

theorem nd12_band_304 : nd12BandCheck 40 304 = true := by
  decide

theorem nd12_band_344 : nd12BandCheck 40 344 = true := by
  decide

/-- Full ND12 band 64..383 (= 320 values) via eight length-40 chunks. -/
theorem nd12_full_band :
    nd12BandCheck 40 64 = true ∧
    nd12BandCheck 40 104 = true ∧
    nd12BandCheck 40 144 = true ∧
    nd12BandCheck 40 184 = true ∧
    nd12BandCheck 40 224 = true ∧
    nd12BandCheck 40 264 = true ∧
    nd12BandCheck 40 304 = true ∧
    nd12BandCheck 40 344 = true :=
  ⟨nd12_band_64, nd12_band_104, nd12_band_144, nd12_band_184,
    nd12_band_224, nd12_band_264, nd12_band_304, nd12_band_344⟩

end FactHashLean

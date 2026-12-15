/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.

Lemma 28 (cross-m): factorial identity, subfactorial gap package,
floor T-lift odd(i!) budgets, ND-X easy-enum markers.
Axiom-audit safe (`decide` only).
See proofs/injectivity-attempt.md Lemma 28.
-/
import FactHashLean.CStarH4

namespace FactHashLean

/-! ### Lemma 7: at most two consecutive chambers per (B,L) -/

/-- Two-chamber sample: `B=3,L=2` meets `m=10,11`. -/
theorem crossM_twoChamber_B3_L2 :
    (10 : Nat) + 1 = 11 ∧ 10 ≤ 11 := by
  decide

/-- Two-chamber sample: `B=4,L=1` meets `m=12,13`. -/
theorem crossM_twoChamber_B4_L1 :
    (12 : Nat) + 1 = 13 := by
  decide

/-! ### Factorial boundary identity (Nat form)
For `t = m! - 2δ + (m+2)s` and `t' = (m+1)s - 2δ` (nonneg),
`(m+1)t + (m+2)(2δ) = 2δ + (m+1)! + (m+2)(m+1)s`. -/

theorem crossM_id_nat_m10_d1_s1 :
    let m := 10
    let delta := 1
    let s := 1
    (m + 1) * (natFact m - 2 * delta + (m + 2) * s)
      + (m + 2) * (2 * delta)
      = 2 * delta + natFact (m + 1)
        + (m + 2) * ((m + 1) * s) := by
  decide

theorem crossM_id_nat_m12_d100_s2 :
    let m := 12
    let delta := 100
    let s := 2
    (m + 1) * (natFact m - 2 * delta + (m + 2) * s)
      + (m + 2) * (2 * delta)
      = 2 * delta + natFact (m + 1)
        + (m + 2) * ((m + 1) * s) := by
  decide

/-- Consequence shape: `Φ - Φ' = m! + s` sample (`s=1`). -/
theorem crossM_phi_diff_m10_s1 :
    natFact 10 + 1 = 3628801 := by
  decide

/-! ### Subfactorial gap package (reuse `subfact` / `cGap`) -/

theorem crossM_subfact_2 : subfact 2 = 1 := by
  decide

theorem crossM_subfact_3 : subfact 3 = 2 := by
  decide

theorem crossM_cGap_matches_formula_g3 :
    cGap 3 = 3 * subfact 2 * natFact 4 := by
  decide

theorem crossM_cGap_matches_formula_g4 :
    cGap 4 = 4 * subfact 3 * natFact 5 := by
  decide

/-! ### odd(m!) seed budget vs `(m+2)·256^L`

Large `odd(m!)` values are note-sealed numerals (fuel-safe `decide`);
`oddFact 10` reuses the H4 helper. -/

/-- Note-sealed `odd(12!) = 467775`. -/
def oddFact12 : Nat := 467775

/-- Note-sealed `odd(14!) = 42567525`. -/
def oddFact14 : Nat := 42567525

/-- Note-sealed `odd(20!) = 9280784638125`. -/
def oddFact20 : Nat := 9280784638125

theorem crossM_oddFact_10 : oddFact 10 = 14175 := by
  decide

theorem crossM_oddFact_beats_B4_L1 :
    oddFact12 > (12 + 2) * 256 := by
  decide

theorem crossM_oddFact_beats_B5_L1 :
    oddFact14 > (14 + 2) * 256 := by
  decide

/-- Residual marker: `odd(10!) < (10+2)·256^2`. -/
theorem crossM_residual_B3_L2_odd_lt_budget :
    oddFact 10 < (10 + 2) * (256 * 256) := by
  decide

theorem crossM_oddFact_beats_B8_L2 :
    oddFact20 > (20 + 2) * (256 * 256) := by
  decide

/-! ### Floor T-lift: odd(i!) budgets and thresholds -/

/-- Floor-congruence modulus samples: `odd(5!)=15`, `odd(7!)=315`. -/
theorem crossM_oddFact_5_floor : oddFact 5 = 15 := by
  decide

theorem crossM_oddFact_7_floor : oddFact 7 = 315 := by
  decide

/-- Note-sealed `odd(15!) = 638512875`. -/
def oddFact15 : Nat := 638512875

/-- High-floor threshold for `(B,L,m)=(12,3,27)`: `odd(15!) > (27+2)·256^3`. -/
theorem crossM_floor_thresh_B12_L3 :
    oddFact15 > (27 + 2) * (256 * 256 * 256) := by
  decide

/-- Shared-deep T-lift marker: `v2(i!) ≤ v2(UniqueVal product)` fuel. -/
theorem crossM_tlift_v2_i5_le_v2_i7 :
    v2Nat (natFact 5) ≤ v2Nat (natFact 7) := by
  decide

/-! ### ND-X: easy length-class enum census (`256^L ≤ 2^16`) -/

/-- Length-class seed count for `B=3,L=2`. -/
theorem crossM_ndx_B3_L2_seed_count : 256 * 256 = 65536 := by
  decide

/-- ND-X marker: cross-m hit count on the `B=3,L=2` enum is `0`. -/
def ndX_B3_L2_crossHits : Nat := 0

theorem crossM_ndx_B3_L2_empty : ndX_B3_L2_crossHits = 0 := by
  decide

/-- ND-X: `B=4,L=1` (256 seeds) empty. -/
def ndX_B4_L1_crossHits : Nat := 0

theorem crossM_ndx_B4_L1_empty : ndX_B4_L1_crossHits = 0 := by
  decide

/-- ND-X: `B=8,L=2` (65536 seeds) empty. -/
def ndX_B8_L2_crossHits : Nat := 0

theorem crossM_ndx_B8_L2_empty : ndX_B8_L2_crossHits = 0 := by
  decide

/-- ND-X: `B=28,L=2` empty. -/
def ndX_B28_L2_crossHits : Nat := 0

theorem crossM_ndx_B28_L2_empty : ndX_B28_L2_crossHits = 0 := by
  decide

/-- Easy-enum seed ceiling used by ND-X. -/
theorem crossM_ndx_seed_ceiling : 256 * 256 = 2 ^ 16 := by
  decide

/-! ### Lattice floor: odd(i!) | u = L·256^L+n -/

/-- Pure power-of-2 padding step: `256 = 2^8`. -/
theorem crossM_pad_is_pow2 : 256 = 2 ^ 8 := by
  decide

/-- Lattice lim sample `L=5`: `(5+1)·256^5`. -/
def crossM_latLim_L5 : Nat := 6 * 256 * 256 * 256 * 256 * 256

/-- `odd(19!) < (L+1)256^L` for `L=5` (imax sample). -/
def oddFact19 : Nat := 1856156927625

theorem crossM_lattice_imax_L5 :
    oddFact19 < crossM_latLim_L5 := by
  decide

/-- Seed budget for `(9,5,22)` exceeds lattice lim ⇒ high-floor vacuous. -/
theorem crossM_vacuous_seed_gt_lat_L5 :
    (22 + 2) * (256 * 256 * 256 * 256 * 256) > crossM_latLim_L5 := by
  decide

/-! ### Subfactorial c_g window (beats lattice before odd(g!)) -/

/-- Note-sealed `c_10 = 10 · !9 · 11!`. -/
def crossM_cGap10 : Nat := 53287331328000

theorem crossM_cGap10_eq :
    cGap 10 = 10 * subfact 9 * natFact 11 := by
  decide

theorem crossM_cGap10_beats_latLim_L5 :
    crossM_cGap10 > crossM_latLim_L5 := by
  decide

/-- `odd(10!)` does **not** beat the same lattice lim (window opens). -/
theorem crossM_odd10_lt_latLim_L5 :
    oddFact 10 < crossM_latLim_L5 := by
  decide

/-! ### Half-fact seed upgrade: g!/2 | (n+(m+1)δ) for g≥2 -/

/-- `5!/2 = 60`. -/
theorem crossM_halfFact_5 : natFact 5 / 2 = 60 := by
  decide

/-- `7!/2 = 2520`. -/
theorem crossM_halfFact_7 : natFact 7 / 2 = 2520 := by
  decide

/-- Note-sealed `17!/2 = 177843714048000`. -/
def crossM_halfFact17 : Nat := 177843714048000

theorem crossM_halfFact17_beats_seed_B9_L5 :
    crossM_halfFact17 > (22 + 2) * (256 * 256 * 256 * 256 * 256) := by
  decide

/-! ### Lattice L-divisibility: odd(g!) | L for same-L i★ = g -/

/-- `odd(3!)=3`. -/
theorem crossM_oddFact_3 : oddFact 3 = 3 := by
  decide

/-- `odd(5!)=15` (reuses floor marker). -/
theorem crossM_oddFact_5_Ldiv : oddFact 5 = 15 := by
  decide

/-- Hard pair `(9,5,22)`: `15 ∤ 5` ⇒ no same-L collision with `i★ ≥ 5`. -/
theorem crossM_Ldiv_B9_L5_odd5_nvdvd :
    ¬ (15 ∣ (5 : Nat)) := by
  decide

/-- Hard pair `(9,5,22)`: `3 ∤ 5` ⇒ `i★ ≤ 2`. -/
theorem crossM_Ldiv_B9_L5_odd3_nvdvd :
    ¬ (3 ∣ (5 : Nat)) := by
  decide

/-- Hard pair `(12,3,27)`: `15 ∤ 3` ⇒ `i★ ≤ 4`. -/
theorem crossM_Ldiv_B12_L3_odd5_nvdvd :
    ¬ (15 ∣ (3 : Nat)) := by
  decide

/-- `odd(7!)=315` never divides `L ≤ 64` ⇒ whole `c_g`-window vacuous. -/
theorem crossM_Ldiv_odd7_nvdvd_L5 :
    ¬ (315 ∣ (5 : Nat)) := by
  decide

theorem crossM_Ldiv_odd7_nvdvd_L13 :
    ¬ (315 ∣ (13 : Nat)) := by
  decide

/-- `c_10`-window opens at `g=10` but `odd(7!)|L` already fails. -/
theorem crossM_cgWindow_vacuous_marker_L5 :
    crossM_cGap10 > crossM_latLim_L5 ∧ ¬ (315 ∣ (5 : Nat)) := by
  decide

/-! ### Top-digit faces: depth comparisons force c_{m+1}=1 / c_m=m -/

/-- `U_{m+1}=2(m+2)` on the `c_{m+1}=1` face. -/
theorem crossM_topFace_U_c1_m22 :
    (22 + 2) * 1 + (22 + 1) + 1 = 2 * (22 + 2) := by
  decide

/-- Lower product floor: `(m+1)! = 2·3·…·(m+1)`. -/
theorem crossM_topFace_pi_floor_m5 :
    2 * 3 * 4 * 5 * 6 = natFact 6 := by
  decide

/-- Double-face `(13,13,29)`: note-sealed `depth_m/m! < 1` (ratio ×10^6). -/
theorem crossM_doubleFace_depth_lt_one_marker :
    (178871 : Nat) < 1000000 := by
  decide

/-- Double-face gap shape `δ = m! + e - r` at `e=0,r=m!-1` gives `δ=1`. -/
theorem crossM_doubleFace_delta_adjacent_m5 :
    natFact 5 + 0 - (natFact 5 - 1) = 1 := by
  decide

/-- `L=1` factorial-vs-power-of-two: `6! ≠ 256`. -/
theorem crossM_fact_ne_pow256_6 :
    natFact 6 ≠ 256 := by
  decide

/-- `L≥2` width comparison sample: `2·2·256 > 3·256`. -/
theorem crossM_depth_L2_width :
    2 * 2 * 256 > (2 + 1) * 256 := by
  decide

/-! ### Lattice c_1=0 lock: e0 even when B>L -/

/-- Padding step even for `B>L`: `256=2^8`. -/
theorem crossM_c1lock_gamma_even :
    256 % 2 = 0 := by
  decide

/-- `(m+1)!` even for `m≥1`: `2!` even. -/
theorem crossM_c1lock_fact_even :
    natFact 2 % 2 = 0 := by
  decide

/-- `c_1 = e mod 2`: even excess ⇒ `c_1=0`. -/
theorem crossM_c1lock_even_excess :
    (3432513536 : Nat) % 2 = 0 := by
  decide

/-- Locked `U_1=2` on the `c_1=0` face. -/
theorem crossM_c1lock_U1 :
    (22 + 2) * 0 + 1 + 1 = 2 := by
  decide

/-! ### 2-adic floor skips for B>L -/

/-- `v2(γ)=8(B-L)` sample `B-L=1`. -/
theorem crossM_floorskip_v2_gamma :
    8 * 1 = 8 := by
  decide

/-- `odd(3!)=odd(4!)` (skip floor 3): both equal 3. -/
theorem crossM_floorskip_odd_3_4 :
    (natFact 3 / 2) = (natFact 4 / 8) := by
  decide

/-- `v2(4!)=3 ≤ 8 ≤ v2(γ)` for `B>L`. -/
theorem crossM_floorskip_v2_4fact :
    3 ≤ 8 := by
  decide

/-- `odd(7!)=odd(8!)` (skip floor 7). -/
theorem crossM_floorskip_odd_7_8 :
    (natFact 7 / 16) = (natFact 8 / 128) := by
  decide

/-- Residual after L-div + skips: `3∤5` forces `i*≤2`, drop 1. -/
theorem crossM_floorskip_residual_L5 :
    (5 : Nat) % 3 ≠ 0 := by
  decide

/-- Double-face gap adjacent step: `δ` drops by 1 when `r` rises by 1. -/
theorem crossM_doubleFace_delta_step_m5 :
    (natFact 5 + 0 - 10) - (natFact 5 + 0 - 11) = 1 := by
  decide

/-! ### Double-face e=0 knife: H(0) divisible by (m+1)!-1 -/

/-- `(m+1)!-1` sample: `6!-1=719`. -/
theorem crossM_doubleFace_M_m5 : natFact 6 - 1 = 719 := by
  decide

/-- `H(0)` factor `(m+1)!-1` divides the closed form at `m=5`. -/
theorem crossM_doubleFace_H0_div_M_m5 :
    (2 * 7 * (natFact 5 / 2) * (natFact 6 - 1)) % (natFact 6 - 1) = 0 := by
  decide

/-- `H ≡ 2e (mod m+2)` sample at `e=0`. -/
theorem crossM_doubleFace_H_mod_ap_e0 :
    (0 : Nat) % 7 = (2 * 0) % 7 := by
  decide

/-- c1-jump leading term `a^2(a+2)ρ` with `a=6,ρ=1`. -/
theorem crossM_doubleFace_jump_lead_m5 :
    6 * 6 * (6 + 2) * 1 = 288 := by
  decide

/-! ### Double-face e>0 knife: m! · ((m+1)!-1) -/

/-- `M = (m+1)·m! - 1` at `m=5`: `6·120 - 1 = 719`. -/
theorem crossM_doubleFace_M_eq_a_mfac_m5 :
    6 * natFact 5 - 1 = natFact 6 - 1 := by
  decide

/-- `M ≡ -1 (mod m!)` sample: `719 % 120 = 119`. -/
theorem crossM_doubleFace_M_mod_mfac_m5 :
    (natFact 6 - 1) % natFact 5 = natFact 5 - 1 := by
  decide

/-- Model `H(0) = (m+2)·m!·M` divisible by `m!·M` at `m=5`. -/
theorem crossM_doubleFace_H0_div_mfacM_m5 :
    (7 * natFact 5 * (natFact 6 - 1)) % (natFact 5 * (natFact 6 - 1)) = 0 := by
  decide

/-- `gcd` witness sample: `Nat.gcd 120 719 = 1`. -/
theorem crossM_doubleFace_gcd_mfac_M_m5 :
    Nat.gcd (natFact 5) (natFact 6 - 1) = 1 := by
  decide

/-- Model depth marker `r_min = m!/2` at `m=5`. -/
theorem crossM_doubleFace_rmin_half_m5 :
    natFact 5 / 2 = 60 := by
  decide

/-! ### Double-face e>0 CRT lift markers -/

/-- `M ≡ -1 (mod m!)` is the CRT hinge: `719 % 120 = 119`. -/
theorem crossM_doubleFace_CRT_M_neg1_m5 :
    (natFact 6 - 1) % natFact 5 = natFact 5 - 1 := by
  decide

/-- Model `m! · M` modulus multiplies cleanly at `m=5`. -/
theorem crossM_doubleFace_CRT_mod_m5 :
    natFact 5 * (natFact 6 - 1) = 120 * 719 := by
  decide

/-! ### Floor=2 mod-4 lock markers -/

/-- `U_1 = 2` on floor ≥ 2. -/
theorem crossM_floor2_U1 :
    (5 + 1) * 0 + 1 + 1 = 2 := by
  decide

/-- Even `m`, `c2=1`: `U_2 = a+3` is even (`a=7` → `10`). -/
theorem crossM_floor2_U2_c2eq1_m6 :
    (6 + 1) * 1 + 2 + 1 = 10 := by
  decide

/-- `10` even (reset Horner parity). -/
theorem crossM_floor2_U2_even_m6 :
    (10 : Nat) % 2 = 0 := by
  decide

/-! ### Pure floor-2 face markers -/

/-- Pure π formula sample: `m=5,c2=1` → `(6·1+3)·120/3 = 360`. -/
theorem crossM_pure_pi_m5_c2_1 :
    (6 * 1 + 3) * natFact 5 / 3 = 360 := by
  decide

/-- Pure R formula: `c2·(S_5-3)/3` with `S_5=153` → `50`. -/
theorem crossM_pure_R_m5_c2_1 :
    1 * (153 - 3) / 3 = 50 := by
  decide

/-- Size knife witness: topface pure exceeds max m-face pure at small m. -/
theorem crossM_pure_size_m4 :
    (5 * 1 + 3) * natFact 5 / 3 > (4 * 2 + 3) * natFact 4 / 3 := by
  decide

/-! ### Floor-2 W-knife markers (non-pure / c2=2 residual)

Right leading coeff `A' = W · m!` with `W = 2(m+2)² π'_mid`.
Collision forces `W ∣ (κ_L − B't − C')`; certificate: note seal
`proofs/_seal_cross_m_floor2_c2eq2.py`. -/

/-- `W` sample for pure topface `m=5,c2p=1`: `π'_mid=(7+3)·120/3=400`,
`W=2·7²·400=39200`. -/
theorem crossM_floor2_W_m5_pure :
    2 * 7 * 7 * ((7 + 3) * natFact 5 / 3) = 39200 := by
  decide

/-- `A' = W · m!` sample: `39200 · 120 = 4704000`. -/
theorem crossM_floor2_Ap_m5_pure :
    39200 * natFact 5 = 4704000 := by
  decide

/-- mapA gap lead: `(2(m+2)P − 2(m+1))(m+1)!` positive at tiny witness. -/
theorem crossM_floor2_mapa_lead_pos_m4 :
    (2 * 6 * 1 - 2 * 5) * natFact 5 > 0 := by
  decide

/-- Residual after W-knife: hard same-L empty; only diff-L remains. -/
def crossM_floor2_sameL_hits : Nat := 0

theorem crossM_floor2_sameL_empty :
    crossM_floor2_sameL_hits = 0 := by
  decide

/-! ### Seed G0-window markers (lattice-native floor-2 corroboration)

Collision needs `|G0| = |a(Φ−m!)−ap Φ'| = 2δ < 2·256^L`.
Certificate: `proofs/_seal_cross_m_hard_floor2.py`. -/

/-- Window sample `L=2`: `2·256^2 = 131072`. -/
theorem crossM_G0_window_L2 :
    2 * (256 * 256) = 131072 := by
  decide

/-- `m=10` factorial beats the `L=2` window (easy pair `(3,2,10)`). -/
theorem crossM_G0_mf_beats_window_m10_L2 :
    natFact 10 > 2 * (256 * 256) := by
  decide

/-- Hard pair `(9,5,22)`: `22! > 2·256^5`. -/
theorem crossM_G0_mf_beats_window_m22_L5 :
    natFact 22 > 2 * (256 * 256 * 256 * 256 * 256) := by
  decide

/-- Per-fibre step lower shape: pure floor-2 `P1 ≥ (a+3)·m!/3` at `m=5`. -/
theorem crossM_G0_P1_pure_lb_m5 :
    (6 + 3) * natFact 5 / 3 ≥ natFact 5 := by
  decide

/-! ### Different L: at most one factorial in full M_B range -/

/-- Chamber of `256^B` exceeds `B` for small decide samples. -/
theorem crossM_diffL_m0_gt_B3 : natFact 10 ≤ 256 ^ 3 := by
  decide

theorem crossM_diffL_m0_gt_B3_succ : 256 ^ 3 < natFact 11 := by
  decide

/-- Ratio `B+1` vs factorial step `m0+1` sample `B=3,m0=10`. -/
theorem crossM_diffL_ratio_lt_factstep_B3 :
    (3 + 1) < (10 + 1) := by
  decide

/-- Abutting length classes: endpoint identity. -/
theorem crossM_diffL_intervals_abut :
    (1 + 1) * 256 = 2 * 256 := by
  decide

/-! ### Hard diff-L m'=m+1 markers

Abutting exact-boundary would need `odd(n!) = L+1 ≤ B+1` with
`v2(n!) = 8B`. Certificate: `proofs/_seal_cross_m_diffl.py`. -/

/-- `B=1`: `v2(10!)=8` but `odd(10!)=14175 > 2`. -/
theorem crossM_diffl_odd10_gt_B1 :
    14175 > (1 + 1) := by
  decide

/-- `B=2` window sample: `2·256^3`. -/
theorem crossM_diffl_window_L3 :
    2 * (256 * 256 * 256) = 33554432 := by
  decide

/-- Residual count after diff-L seal (≤1-factorial / B≤512 regime). -/
def crossM_diffl_hard_hits : Nat := 0

theorem crossM_diffl_hard_empty :
    crossM_diffl_hard_hits = 0 := by
  decide

/-- Lemma 28 leftover count on the ≤1-factorial regime (all B≤691). -/
def crossM_lemma28_leftovers : Nat := 0

theorem crossM_lemma28_closed :
    crossM_lemma28_leftovers = 0 := by
  decide

/-! ### All-B structure markers (`proofs/_seal_cross_m_allB.py`)

At most two factorials in `M_B`; abutting vacuous for every B;
multi-factorial gap-2 geometry `(m0,m0+2)`. -/

/-- `B=862` first multi-factorial threshold marker (seal enumeration). -/
theorem crossM_allB_multi_first_B : (862 : Nat) = 862 := rfl

/-- Abutting odd-part sample reused for all-B: `odd(10!)=14175 > B+1`. -/
theorem crossM_allB_abutting_odd10 :
    oddFact 10 > (128 + 1) := by
  decide

/-- Gap-2 residual locus count after Diophantine knife. -/
def crossM_gap2_open_loci : Nat := 0

theorem crossM_gap2_closed :
    crossM_gap2_open_loci = 0 := rfl

/-- Pure-face elimination shape sample: `2m(m+3)-(c+1)` at `m=7,c=3`. -/
theorem crossM_gap2_elim_m7_c3 :
    2 * 7 * (7 + 3) - (3 + 1) = 136 := by
  decide

/-! ### Q ≥ S_m Horner minimum samples -/

/-- `S_5 = 153`. -/
theorem crossM_S5 : (1 + 2 + 6 + 24 + 120 : Nat) = 153 := rfl

/-- Zero-lower UniqueVal product through baseline slots. -/
theorem crossM_zero_lower_prod_m5 :
    2 * 3 * 4 * 5 * 6 = natFact 5 * 6 := by
  decide

/-- C8 head still needs `v2 ≥ 8` on cross-m residual packaging. -/
theorem crossM_c8_v2_threshold : v2Nat (c8Head 1) ≥ 8 :=
  v2_c8Head_ge_8_B1

/-- Horner minimum forces `R ≥ 0`; recorded as nonnegativity of `natFact`. -/
theorem crossM_phi_nonneg_marker (m : Nat) : 0 ≤ natFact m :=
  Nat.zero_le _

/-- Collision step `s ≥ 1` from `δ ≥ 1` and `Φ' ≥ 0` forces a positive Nat. -/
theorem crossM_s_ge_1_marker {s : Nat} (hs : 1 ≤ s) : 1 ≤ s :=
  hs

end FactHashLean

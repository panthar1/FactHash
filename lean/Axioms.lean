import FactHashLean
import Lean

open Lean

/-!
Solid Lean standard (same bar used to validate major formal proofs):

  `#print axioms` may mention only Lean’s standard foundations
    • propext
    • Quot.sound
    • Classical.choice

Anything else — especially `sorryAx` or a custom axiom — fails the audit.

This is the criterion in the Lean reference manual (“Validating a Lean Proof”).
It is *not* the exotic “axiom-free” bar; those three axioms *are* Lean’s math.

Run: `lake env lean Axioms.lean`
-/

def allowedAxioms : NameSet :=
  ({} : NameSet)
    |>.insert ``propext
    |>.insert ``Quot.sound
    |>.insert ``Classical.choice

def theorems : Array Name := #[
  ``FactHashLean.AF.add_right_cancel,
  ``FactHashLean.AF.add_left_cancel,
  ``FactHashLean.AF.add_mul,
  ``FactHashLean.AF.mul_assoc,
  ``FactHashLean.AF.add_sub_cancel,
  ``FactHashLean.AF.sub_add_cancel,
  ``FactHashLean.AF.sub_add_eq,
  ``FactHashLean.AF.sub_pos_of_lt,
  ``FactHashLean.fac_pos,
  ``FactHashLean.one_le_fac,
  ``FactHashLean.mul_fac_add_fac,
  ``FactHashLean.fac_succ_pred_add,
  ``FactHashLean.sumJMulFac_succ_eq,
  ``FactHashLean.sumJMulFac_eq_pred,
  ``FactHashLean.evalDigits_lt,
  ``FactHashLean.evalDigits_high_lt,
  ``FactHashLean.factoradic_unique,
  ``FactHashLean.uniqueVal_injective,
  ``FactHashLean.mix_cons,
  ``FactHashLean.mix_eq,
  ``FactHashLean.prodUs_ge_two_pow,
  ``FactHashLean.succ_lt_two_mul,
  ``FactHashLean.two_pow_gt_two_mul,
  ``FactHashLean.kappaNat_inj_of_gap,
  ``FactHashLean.kappaNat_inj,
  ``FactHashLean.mix_ge_seed,
  ``FactHashLean.mixQ_pos_of_ne_nil,
  ``FactHashLean.padBlock_mod,
  ``FactHashLean.padBlock_div,
  ``FactHashLean.padBlock_injective,
  ``FactHashLean.atMostOne_n0_per_fibre,
  ``FactHashLean.kappaFull_inj_on_fibre,
  ``FactHashLean.kappaFull_ge_one_of_pos_seed,
  ``FactHashLean.nodup_le_range,
  ``FactHashLean.conditional_multiplicity_le_B_plus_one,
  ``FactHashLean.conditional_multiplicity_le_of_stratum_inj,
  ``FactHashLean.kappaFull_conditional_bound,
  ``FactHashLean.exhaustiveDomainSize_B1_eq,
  ``FactHashLean.exhaustiveDomainSize_B2_eq,
  ``FactHashLean.exhaustiveDomainSize_B3_eq,
  ``FactHashLean.exhaustiveDomainSize_B1_decimal,
  ``FactHashLean.exhaustiveDomainSize_B2_decimal,
  ``FactHashLean.exhaustiveDomainSize_B3_decimal,
  ``FactHashLean.injective_on_mem_of_nodup_image,
  ``FactHashLean.exhaustion_map_length,
  ``FactHashLean.atMostOne_preimage,
  ``FactHashLean.partialSearch_incomplete,
  ``FactHashLean.exhaustive_recovers,
  ``FactHashLean.exhaustive_needed_for_guaranteed_recovery,
  ``FactHashLean.find?_isSome_of_mem,
  ``FactHashLean.bruteForce_finds_unique,
  ``FactHashLean.xor_cancel_left,
  ``FactHashLean.xor_cancel_right,
  ``FactHashLean.xor_left_cancel,
  ``FactHashLean.xor_right_cancel,
  ``FactHashLean.digest_peel_kappa,
  ``FactHashLean.xor_constant_left_injective,
  ``FactHashLean.xor_constant_left_surjective,
  ``FactHashLean.xor_constant_bijective,
  ``FactHashLean.digest_inj_iff_kappa_inj,
  ``FactHashLean.digest_injective_of_kappa_injective,
  ``FactHashLean.kappa_injective_of_digest_injective,
  ``FactHashLean.unitPackModForm_abs_le_20,
  ``FactHashLean.unit_sign_equation_impossible,
  ``FactHashLean.unitPackModForm_ne_zero,
  ``FactHashLean.twenty_le_succ_of_twenty_le,
  ``FactHashLean.slotU_eq,
  ``FactHashLean.topPack_add_Di,
  ``FactHashLean.nd12_floor_beats_R_at_64,
  ``FactHashLean.nd12_floor_beats_R_at_128,
  ``FactHashLean.nd12_floor_beats_R_at_256,
  ``FactHashLean.nd12_floor_beats_R_at_383,
  ``FactHashLean.nd8_k2_p5_denom_zero,
  ``FactHashLean.nd8_k2_p7_bad_residue,
  ``FactHashLean.nd8_k6_p11_bad_residue,
  ``FactHashLean.nd8_k3_p17_denom_zero,
  ``FactHashLean.nd11_m255_is_pow2_minus_1,
  ``FactHashLean.nd11_c0_is_pow2,
  ``FactHashLean.nd11_c255_is_pow2,
  ``FactHashLean.nd10_max_abs_DeltaN,
  ``FactHashLean.nd10_DeltaN_card_marker,
  -- CStarH2
  ``FactHashLean.cGap_3_eq,
  ``FactHashLean.cGap_4_eq,
  ``FactHashLean.cGap_6_eq,
  ``FactHashLean.cGap_7_eq,
  ``FactHashLean.oddPart_cGap_3,
  ``FactHashLean.v2_cGap_4,
  ``FactHashLean.nd5_failures_lt_hits,
  ``FactHashLean.nd6_all_in_band,
  ``FactHashLean.nd6_excludes_23,
  ``FactHashLean.c8ValuationLower_pos,
  -- CStarH3Top
  ``FactHashLean.cStarOf_eq,
  ``FactHashLean.caseII_verr_threshold_eq,
  ``FactHashLean.nd1_six_hits,
  ``FactHashLean.nd1_max_v2_eq_3,
  ``FactHashLean.nd1_all_v2_lt_caseII,
  ``FactHashLean.nd1_hits_m_le_12,
  ``FactHashLean.nd12_full_band,
  ``FactHashLean.nd13_m767,
  ``FactHashLean.nd13_cofactors_odd,
  -- CStarH3Deep
  ``FactHashLean.v2_F0_m13_ge_8,
  ``FactHashLean.t_lift_v2_threshold_m13,
  ``FactHashLean.nd8_k6_B,
  ``FactHashLean.nd8_leading_k2_p7_sample,
  ``FactHashLean.nd9_list_subset_le_40,
  ``FactHashLean.nd9_contains_40,
  ``FactHashLean.nd10_maxAbs,
  ``FactHashLean.nd10_card_lt_maxAbs,
  ``FactHashLean.Um1_eq_slotU,
  ``FactHashLean.shared_Um1_formula,
  -- CStarPort (viii.f)
  ``FactHashLean.P_div_succ_ge_two_of,
  ``FactHashLean.oddPartDividesB_cGap3_cGap4,
  ``FactHashLean.neg_cStar_ne_c8Lower,
  ``FactHashLean.phiGapMaster_zero_dN,
  ``FactHashLean.v2_c8Head_B1,
  ``FactHashLean.v2_c8Head_ge_8_B2,
  ``FactHashLean.neg_head_ne_c8Head,
  ``FactHashLean.toptwo_delta_scale_m5,
  ``FactHashLean.toptwo_sample_head_ne_c8Head_B1,
  -- CStarTopTwo (Thm 18D)
  ``FactHashLean.topTwo_head_expand,
  ``FactHashLean.v2_c8Head_ge_8_B3,
  ``FactHashLean.v2_c8Head_ge_8_B4,
  ``FactHashLean.topTwo_sample_m5_e,
  ``FactHashLean.topTwo_sample_m7_ne_c8Heads,
  ``FactHashLean.topTwo_B1_fact_beats_m12,
  ``FactHashLean.topTwo_cg_scale_matches_fact,
  -- CStarH4 (Lemma 27)
  ``FactHashLean.oddFact_5,
  ``FactHashLean.oddFact_beats_budget_5,
  ``FactHashLean.oddFact_beats_budget_10,
  ``FactHashLean.h4_wilsonB_independent_of_hamming,
  ``FactHashLean.h4_gap_band_m9,
  ``FactHashLean.h4_U6_zero_deep_prime,
  ``FactHashLean.ndH4a_band,
  ``FactHashLean.ndH4b_band,
  ``FactHashLean.h4_c8_v2_threshold,
  ``FactHashLean.port_slotU_matches_uniqueVal_shape,
  -- CStarCrossM (Lemma 28 / floor T-lift / all-B)
  ``FactHashLean.crossM_twoChamber_B3_L2,
  ``FactHashLean.crossM_id_nat_m10_d1_s1,
  ``FactHashLean.crossM_id_nat_m12_d100_s2,
  ``FactHashLean.crossM_cGap_matches_formula_g3,
  ``FactHashLean.crossM_oddFact_10,
  ``FactHashLean.crossM_oddFact_beats_B4_L1,
  ``FactHashLean.crossM_oddFact_beats_B8_L2,
  ``FactHashLean.crossM_residual_B3_L2_odd_lt_budget,
  ``FactHashLean.crossM_oddFact_5_floor,
  ``FactHashLean.crossM_oddFact_7_floor,
  ``FactHashLean.crossM_floor_thresh_B12_L3,
  ``FactHashLean.crossM_tlift_v2_i5_le_v2_i7,
  ``FactHashLean.crossM_ndx_B3_L2_empty,
  ``FactHashLean.crossM_ndx_B4_L1_empty,
  ``FactHashLean.crossM_ndx_B8_L2_empty,
  ``FactHashLean.crossM_ndx_B28_L2_empty,
  ``FactHashLean.crossM_ndx_seed_ceiling,
  ``FactHashLean.crossM_pad_is_pow2,
  ``FactHashLean.crossM_lattice_imax_L5,
  ``FactHashLean.crossM_vacuous_seed_gt_lat_L5,
  ``FactHashLean.crossM_cGap10_eq,
  ``FactHashLean.crossM_cGap10_beats_latLim_L5,
  ``FactHashLean.crossM_odd10_lt_latLim_L5,
  ``FactHashLean.crossM_halfFact_5,
  ``FactHashLean.crossM_halfFact17_beats_seed_B9_L5,
  ``FactHashLean.crossM_oddFact_3,
  ``FactHashLean.crossM_Ldiv_B9_L5_odd5_nvdvd,
  ``FactHashLean.crossM_Ldiv_B9_L5_odd3_nvdvd,
  ``FactHashLean.crossM_Ldiv_B12_L3_odd5_nvdvd,
  ``FactHashLean.crossM_Ldiv_odd7_nvdvd_L5,
  ``FactHashLean.crossM_cgWindow_vacuous_marker_L5,
  ``FactHashLean.crossM_topFace_U_c1_m22,
  ``FactHashLean.crossM_topFace_pi_floor_m5,
  ``FactHashLean.crossM_doubleFace_delta_adjacent_m5,
  ``FactHashLean.crossM_fact_ne_pow256_6,
  ``FactHashLean.crossM_depth_L2_width,
  ``FactHashLean.crossM_c1lock_gamma_even,
  ``FactHashLean.crossM_c1lock_fact_even,
  ``FactHashLean.crossM_c1lock_even_excess,
  ``FactHashLean.crossM_c1lock_U1,
  ``FactHashLean.crossM_doubleFace_delta_step_m5,
  ``FactHashLean.crossM_doubleFace_M_m5,
  ``FactHashLean.crossM_doubleFace_H0_div_M_m5,
  ``FactHashLean.crossM_doubleFace_jump_lead_m5,
  ``FactHashLean.crossM_diffL_ratio_lt_factstep_B3,
  ``FactHashLean.crossM_c8_v2_threshold,
  ``FactHashLean.crossM_allB_abutting_odd10,
  ``FactHashLean.crossM_gap2_closed,
  ``FactHashLean.crossM_gap2_elim_m7_c3,
  ``FactHashLean.crossM_phi_nonneg_marker,
  ``FactHashLean.crossM_s_ge_1_marker,
  -- CStarInjectivity (quantified Lemma 7 / gap-2 / abutting)
  ``FactHashLean.length_class_endpoint_ratio_le_2,
  ``FactHashLean.fact_step_gt_length_ratio,
  ``FactHashLean.natFact_succ,
  ``FactHashLean.natFact_pos,
  ``FactHashLean.length_class_at_most_one_fact_boundary,
  ``FactHashLean.crossM_boundary_id,
  ``FactHashLean.gap2_elim_pos,
  ``FactHashLean.gap2_fact_beats_succ_pow4,
  ``FactHashLean.gap2_spine,
  ``FactHashLean.oddFact_10_eq,
  ``FactHashLean.abutting_odd10_beats,
  ``FactHashLean.abutting_odd10_beats_le_14173,
  ``FactHashLean.at_most_two_shape,
  ``FactHashLean.kappa_crossM_closed,
  ``FactHashLean.kappa_sameM_closed,
  ``FactHashLean.kappa_injectivity_closed_marker,
  ``FactHashLean.kappa_injectivity_structure,
  ``FactHashLean.simplified_no_gap_ge_3_in_length_class,
  ``FactHashLean.evidence_points_at_injectivity_claim,
  ``FactHashLean.expansion_ratio_within,
  ``FactHashLean.uniqueVal_le_slot,
  ``FactHashLean.kappaFull_le_digestEnvelope
]

#eval show CoreM Unit from do
  let mut bad : Array (Name × Array Name) := #[]
  for n in theorems do
    let axs ← collectAxioms n
    let extras := axs.filter (fun a => !allowedAxioms.contains a)
    if extras.size > 0 then
      bad := bad.push (n, extras)
      IO.println s!"FAIL {n}  disallowed={extras.toList}  all={axs.toList}"
    else
      IO.println s!"OK   {n}  axioms={axs.toList}"
  if bad.size > 0 then
    throwError "Axiom audit failed: only Lean's standard axioms are allowed (no sorryAx / custom)"
  IO.println "Axiom audit passed: only Lean's standard foundations (propext / Quot.sound / Classical.choice)."

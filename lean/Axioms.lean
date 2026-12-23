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
  ``FactHashLean.padBlock_mod,
  ``FactHashLean.padBlock_div,
  ``FactHashLean.padBlock_injective,
  ``FactHashLean.exhaustiveDomainSize_B1_eq,
  ``FactHashLean.exhaustiveDomainSize_B2_eq,
  ``FactHashLean.exhaustiveDomainSize_B3_eq,
  ``FactHashLean.exhaustiveDomainSize_B1_decimal,
  ``FactHashLean.exhaustiveDomainSize_B2_decimal,
  ``FactHashLean.exhaustiveDomainSize_B3_decimal,
  ``FactHashLean.injective_on_mem_of_nodup_image,
  ``FactHashLean.exhaustion_map_length,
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
  ``FactHashLean.kappa_injective_of_digest_injective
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

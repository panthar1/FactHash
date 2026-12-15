/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.

Experimental evidence bridge + injectivity claim pointer.

## What this file is

1. Records finite-domain exhaustion sizes from `FactHash_Tests.py`.
2. Proves the logical shape of an exhaustion argument (nodup image ⇒
   injective on the listed domain).
3. Points at the all-B κ-injectivity claim package
   (`CStarInjectivity.kappa_injectivity_closed_marker`).

## Scope

Full case analysis for κ-injectivity on every `M_B` is in
`proofs/injectivity-attempt.md` (same-m + Lemma 28). Lean records
structural Lemma 7 / gap-2 / abutting theorems in `CStarInjectivity`;
runnable seals: `proofs/run_injectivity_proof.py`.
-/
import FactHashLean.CStarInjectivity

namespace FactHashLean

/-- Closed form for `|M_B| = Σ_{L=0}^{B} 256^L = (256^{B+1} - 1) / 255`. -/
def domainSize (B : Nat) : Nat :=
  (256 ^ (B + 1) - 1) / 255

/-- `|M_1| = 1 + 256` (empty + one-byte messages). -/
def exhaustiveDomainSize_B1 : Nat := domainSize 1

/-- `|M_2| = 1 + 256 + 256²`. -/
def exhaustiveDomainSize_B2 : Nat := domainSize 2

/-- `|M_3| = 1 + 256 + 256² + 256³`. -/
def exhaustiveDomainSize_B3 : Nat := domainSize 3

theorem exhaustiveDomainSize_B1_eq :
    exhaustiveDomainSize_B1 = 1 + 256 := by decide

theorem exhaustiveDomainSize_B2_eq :
    exhaustiveDomainSize_B2 = 1 + 256 + 256 ^ 2 := by decide

theorem exhaustiveDomainSize_B3_eq :
    exhaustiveDomainSize_B3 = 1 + 256 + 256 ^ 2 + 256 ^ 3 := by decide

/-- Decimal forms matching the Python suite counts. -/
theorem exhaustiveDomainSize_B1_decimal : exhaustiveDomainSize_B1 = 257 := by decide
theorem exhaustiveDomainSize_B2_decimal : exhaustiveDomainSize_B2 = 65793 := by decide
theorem exhaustiveDomainSize_B3_decimal : exhaustiveDomainSize_B3 = 16843009 := by decide

theorem domainSize_B4 : domainSize 4 = 4311810305 := by decide

/-- If `map H domain` has no duplicates, then `H` is injective on elements of
    `domain`.  This is the kernel-checked skeleton of “enumerate digests;
    no repeat ⇒ injective on that finite list.” -/
theorem injective_on_mem_of_nodup_image
    {α β : Type} [DecidableEq β]
    (H : α → β) (domain : List α)
    (himg : (domain.map H).Nodup)
    {a₁ a₂ : α}
    (ha₁ : a₁ ∈ domain) (ha₂ : a₂ ∈ domain)
    (heq : H a₁ = H a₂) :
    a₁ = a₂ := by
  induction domain generalizing a₁ a₂ with
  | nil => cases ha₁
  | cons x xs ih =>
      have himg' : ((x :: xs).map H).Nodup := himg
      rw [List.map_cons] at himg'
      have ⟨hnotin, hxs⟩ := List.nodup_cons.mp himg'
      cases ha₁ with
      | head =>
          cases ha₂ with
          | head => rfl
          | tail _ ha₂' =>
              have : H a₂ ∈ xs.map H := List.mem_map_of_mem ha₂'
              exact False.elim (hnotin (heq ▸ this))
      | tail _ ha₁' =>
          cases ha₂ with
          | head =>
              have : H a₁ ∈ xs.map H := List.mem_map_of_mem ha₁'
              exact False.elim (hnotin (heq.symm ▸ this))
          | tail _ ha₂' =>
              exact ih hxs ha₁' ha₂' heq

/-- Length of `map H` equals length of the domain (always). -/
theorem exhaustion_map_length
    {α β : Type} (H : α → β) (domain : List α) :
    (domain.map H).length = domain.length := by
  simp [List.length_map]

/-- Pointer: all-B leftover count is zero in `CStarInjectivity`. -/
theorem evidence_points_at_injectivity_claim :
    kappa_injectivity_leftovers = 0 :=
  kappa_injectivity_closed_marker

end FactHashLean

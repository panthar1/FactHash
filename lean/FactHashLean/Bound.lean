/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.

Conditional multiplicity bound: if a map is injective on each length
stratum S_0, …, S_B, then any value has at most B+1 preimages on
M_B = ⊔_{L=0..B} S_L.

Together with Mix.atMostOne_n0_per_fibre (≤1 n₀ per fibre): per-stratum
injectivity ⇒ |κ⁻¹(h)| ≤ B+1.
-/
import FactHashLean.Mix

namespace FactHashLean

theorem nodup_cons_iff {α : Type} {x : α} {xs : List α} :
    (x :: xs).Nodup ↔ x ∉ xs ∧ xs.Nodup :=
  List.nodup_cons

theorem length_erase_mem {α : Type} [BEq α] [LawfulBEq α]
    {a : α} {xs : List α} (h : a ∈ xs) :
    xs.length = (xs.erase a).length + 1 := by
  have hpos : 0 < xs.length := List.length_pos_of_mem h
  have h1 : 1 ≤ xs.length := Nat.succ_le_of_lt hpos
  rw [List.length_erase_of_mem h, Nat.sub_add_cancel h1]

/-- After erasing `a` from a nodup list, `a` no longer occurs. -/
theorem not_mem_erase_self {α : Type} [BEq α] [LawfulBEq α]
    (a : α) : ∀ {xs : List α}, xs.Nodup → a ∉ xs.erase a
  | [], _ => (List.not_mem_nil : a ∉ [])
  | x :: xs, h => by
      have ⟨hnotin, hxs⟩ := nodup_cons_iff.mp h
      by_cases hx : x = a
      · subst hx
        simpa [List.erase_cons_head] using hnotin
      · have hbeq : ¬(x == a) = true := fun hb => hx (eq_of_beq hb)
        have : (x :: xs).erase a = x :: xs.erase a := List.erase_cons_tail hbeq
        rw [this]
        intro hmem
        cases hmem with
        | head => exact hx rfl
        | tail _ htail => exact not_mem_erase_self a hxs htail

/-- Any duplicate-free list of naturals each `≤ B` has length at most `B+1`. -/
theorem nodup_le_range (B : Nat) :
    ∀ (xs : List Nat), xs.Nodup → (∀ x ∈ xs, x ≤ B) → xs.length ≤ B + 1 := by
  induction B with
  | zero =>
      intro xs hnodup hbound
      match xs with
      | [] => exact Nat.zero_le 1
      | [x] => exact Nat.le_refl 1
      | x :: y :: ys =>
          have hx : x = 0 := Nat.eq_zero_of_le_zero (hbound x List.mem_cons_self)
          have hy : y = 0 :=
            Nat.eq_zero_of_le_zero
              (hbound y (List.mem_cons_of_mem x List.mem_cons_self))
          have ⟨hnotin, _⟩ := nodup_cons_iff.mp hnodup
          have : x ∈ y :: ys := by
            rw [hx, hy]; exact List.mem_cons_self
          exact absurd this hnotin
  | succ B ih =>
      intro xs hnodup hbound
      let v : Nat := B + 1
      by_cases hmem : v ∈ xs
      · have hlen := length_erase_mem hmem
        have hnodup' : (xs.erase v).Nodup := List.Nodup.erase v hnodup
        have hbound' : ∀ x ∈ xs.erase v, x ≤ B := by
          intro x hx
          have hxin : x ∈ xs := List.mem_of_mem_erase hx
          have hxle : x ≤ B + 1 := hbound x hxin
          have hxne : x ≠ v := fun heq => not_mem_erase_self v hnodup (heq ▸ hx)
          exact Nat.le_of_lt_succ (Nat.lt_of_le_of_ne hxle hxne)
        have ih' : (xs.erase v).length ≤ B + 1 := ih (xs.erase v) hnodup' hbound'
        calc
          xs.length = (xs.erase v).length + 1 := hlen
          _ ≤ (B + 1) + 1 := Nat.add_le_add_right ih' 1
          _ = B + 2 := rfl
      · have hbound' : ∀ x ∈ xs, x ≤ B := by
          intro x hx
          have hxle : x ≤ B + 1 := hbound x hx
          have hxne : x ≠ v := fun heq => hmem (heq ▸ hx)
          exact Nat.le_of_lt_succ (Nat.lt_of_le_of_ne hxle hxne)
        exact Nat.le_trans (ih xs hnodup hbound') (Nat.le_succ (B + 1))

/-- Labels of a nodup list are nodup when equal labels force equal elements. -/
theorem labels_nodup_of_stratum_unique
    {α : Type} (label : α → Nat) (xs : List α)
    (hnodup : xs.Nodup)
    (hunique : ∀ a₁ ∈ xs, ∀ a₂ ∈ xs, label a₁ = label a₂ → a₁ = a₂) :
    (xs.map label).Nodup := by
  induction xs with
  | nil => exact List.nodup_nil
  | cons a xs ih =>
      have ⟨hanot, hxs⟩ := nodup_cons_iff.mp hnodup
      have hunique' : ∀ a₁ ∈ xs, ∀ a₂ ∈ xs, label a₁ = label a₂ → a₁ = a₂ :=
        fun a₁ ha₁ a₂ ha₂ hlab =>
          hunique a₁ (List.mem_cons_of_mem a ha₁) a₂ (List.mem_cons_of_mem a ha₂) hlab
      have ih' := ih hxs hunique'
      refine nodup_cons_iff.mpr ⟨?_, ih'⟩
      intro hmem
      obtain ⟨b, hb, hlab⟩ := List.mem_map.mp hmem
      have : a = b :=
        hunique a List.mem_cons_self b (List.mem_cons_of_mem a hb) hlab.symm
      exact hanot (this ▸ hb)

/-- **Conditional multiplicity bound.**

    If every preimage carries a stratum label in `{0,…,B}`, and equal labels
    among preimages force equal messages (injectivity on each stratum), then
    any duplicate-free preimage list has length ≤ `B+1`.

    For FactHash: `label = byte length`, `B = block size`, `H ∈ {κ, H_B}`. -/
theorem conditional_multiplicity_le_B_plus_one
    {α β : Type} (H : α → β) (B : Nat) (target : β)
    (label : α → Nat)
    (preimages : List α)
    (hnodup : preimages.Nodup)
    (_hall : ∀ a ∈ preimages, H a = target)
    (hlabel_le : ∀ a ∈ preimages, label a ≤ B)
    (hstratum : ∀ a₁ ∈ preimages, ∀ a₂ ∈ preimages,
      label a₁ = label a₂ → a₁ = a₂) :
    preimages.length ≤ B + 1 := by
  have hmap_nodup : (preimages.map label).Nodup :=
    labels_nodup_of_stratum_unique label preimages hnodup hstratum
  have hmap_bound : ∀ x ∈ preimages.map label, x ≤ B := by
    intro x hx
    obtain ⟨a, ha, rfl⟩ := List.mem_map.mp hx
    exact hlabel_le a ha
  have hlen : (preimages.map label).length ≤ B + 1 :=
    nodup_le_range B (preimages.map label) hmap_nodup hmap_bound
  simpa [List.length_map] using hlen

/-- Direct reading: same stratum + both hit `target` ⇒ equal. -/
theorem conditional_multiplicity_le_of_stratum_inj
    {α β : Type} (H : α → β) (B : Nat) (target : β)
    (label : α → Nat)
    (preimages : List α)
    (hnodup : preimages.Nodup)
    (hall : ∀ a ∈ preimages, H a = target)
    (hlabel_le : ∀ a ∈ preimages, label a ≤ B)
    (hinj : ∀ a₁ ∈ preimages, ∀ a₂ ∈ preimages,
      label a₁ = label a₂ → H a₁ = target → H a₂ = target → a₁ = a₂) :
    preimages.length ≤ B + 1 :=
  conditional_multiplicity_le_B_plus_one H B target label preimages hnodup hall
    hlabel_le fun a₁ ha₁ a₂ ha₂ hlab =>
      hinj a₁ ha₁ a₂ ha₂ hlab (hall a₁ ha₁) (hall a₂ ha₂)

/-- Specialization to `kappaFull` (fibre form of κ). -/
theorem kappaFull_conditional_bound
    (B : Nat) (usOf : Nat → List Nat) (label : Nat → Nat)
    (target : Nat) (seeds : List Nat)
    (hnodup : seeds.Nodup)
    (hall : ∀ n ∈ seeds, kappaFull n (usOf n) = target)
    (hlabel_le : ∀ n ∈ seeds, label n ≤ B)
    (hinj : ∀ n₁ ∈ seeds, ∀ n₂ ∈ seeds,
      label n₁ = label n₂ →
      kappaFull n₁ (usOf n₁) = target →
      kappaFull n₂ (usOf n₂) = target → n₁ = n₂) :
    seeds.length ≤ B + 1 :=
  conditional_multiplicity_le_of_stratum_inj
    (fun n => kappaFull n (usOf n)) B target label seeds hnodup hall hlabel_le hinj

end FactHashLean

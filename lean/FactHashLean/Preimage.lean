/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.
Unique preimages ⇒ exhaustive search (axiom-free).
-/
namespace FactHashLean

/-- Injective ⇒ unique preimages (short-proof Definition). -/
def UniquePreimages {α : Type} {β : Type} (H : α → β) : Prop :=
  Function.Injective H

theorem atMostOne_preimage
    {α β : Type} (H : α → β) (hInj : UniquePreimages H)
    {a₁ a₂ : α} {h : β}
    (h₁ : H a₁ = h) (h₂ : H a₂ = h) :
    a₁ = a₂ :=
  hInj (h₁.trans h₂.symm)

/-- Short-proof Step 3(4): searching a proper subset misses some secret. -/
theorem partialSearch_incomplete
    {α β : Type} (H : α → β) (hInj : UniquePreimages H)
    (S : List α) (secret : α)
    (hnotin : secret ∉ S) :
    ¬ ∃ a ∈ S, H a = H secret := by
  intro ⟨a, haS, heq⟩
  have heq' : a = secret := hInj heq
  exact hnotin (heq' ▸ haS)

/-- Short-proof Step 4 (upper bound): try every candidate. -/
theorem exhaustive_recovers
    {α β : Type}
    (H : α → β) (M : List α) (secret : α)
    (hmem : secret ∈ M) :
    ∃ a ∈ M, H a = H secret :=
  ⟨secret, hmem, rfl⟩

/-- Short-proof Step 4 (lower bound idea): a proper candidate list cannot
guarantee recovery of every secret. -/
theorem exhaustive_needed_for_guaranteed_recovery
    {α β : Type} (H : α → β) (hInj : UniquePreimages H)
    {S : List α}
    (hproper : ∃ secret : α, secret ∉ S) :
    ¬ (∀ secret : α, ∃ a ∈ S, H a = H secret) := by
  obtain ⟨secret, hs⟩ := hproper
  intro hall
  obtain ⟨a, haS, heq⟩ := hall secret
  exact partialSearch_incomplete H hInj S secret hs ⟨a, haS, heq⟩

/-- Local (axiom-free) `find?` success lemma. -/
theorem find?_isSome_of_mem
    {α : Type} {p : α → Bool} {xs : List α} {a : α}
    (ha : a ∈ xs) (hp : p a = true) :
    (xs.find? p).isSome = true := by
  induction xs with
  | nil => cases ha
  | cons x xs ih =>
      match hx : p x with
      | true =>
          have : (x :: xs).find? p = some x := by
            rw [List.find?_cons, hx]
          rw [this]
          rfl
      | false =>
          cases ha with
          | head =>
              -- now a ≡ x, so hp : p x = true, contradicts hx
              exact False.elim (Bool.noConfusion (hp.symm.trans hx))
          | tail _ hmem =>
              have : (x :: xs).find? p = xs.find? p := by
                rw [List.find?_cons, hx]
              rw [this]
              exact ih hmem

/-- Brute-force `find?` succeeds when the unique preimage is a candidate. -/
theorem bruteForce_finds_unique
    {α β : Type} [DecidableEq β]
    (H : α → β) (_hInj : UniquePreimages H)
    (candidates : List α) (target : β)
    (a : α) (ha : a ∈ candidates) (hHa : H a = target) :
    (candidates.find? (fun x => decide (H x = target))).isSome = true :=
  find?_isSome_of_mem ha (decide_eq_true hHa)

end FactHashLean

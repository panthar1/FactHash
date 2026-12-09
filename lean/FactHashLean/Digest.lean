/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.

Current FactHash.py: digest H = κ (no final XOR).

This file still records the Nat lemmas for constant XOR (historically used
when H = κ ⊕ B).  They show that a public XOR would neither help nor hurt
injectivity — which is why it was removed.  Black-box preimage cost under
injectivity is |M| (optimal; not harder than brute force); see Preimage.lean.

## What this file does NOT prove

  • Injectivity of the concrete FactHash keystream `κ` on `M_B` / `M_256`.
  • Cryptographic one-wayness / that inverting κ is harder than brute force.
-/
namespace FactHashLean

/-! ## XOR cancellation -/

theorem xor_cancel_left (a b : Nat) : a ^^^ (a ^^^ b) = b := by
  rw [← Nat.xor_assoc, Nat.xor_self, Nat.zero_xor]

theorem xor_cancel_right (a b : Nat) : (a ^^^ b) ^^^ b = a := by
  rw [Nat.xor_assoc, Nat.xor_self, Nat.xor_zero]

theorem xor_left_cancel {a b c : Nat} (h : a ^^^ b = a ^^^ c) : b = c := by
  have h' := congrArg (fun x => a ^^^ x) h
  simpa [xor_cancel_left] using h'

theorem xor_right_cancel {a b c : Nat} (h : a ^^^ c = b ^^^ c) : a = b := by
  have h' := congrArg (fun x => x ^^^ c) h
  simpa [xor_cancel_right] using h'

/-! ## C7: constant XOR preserves / reflects injectivity -/

/-- FactHash digest after C7: keystream XOR public block size. -/
def digest (kappa : α → Nat) (B : Nat) (m : α) : Nat :=
  kappa m ^^^ B

/-- Peeling the public constant recovers the keystream. -/
theorem digest_peel_kappa (kappa : α → Nat) (B : Nat) (m : α) :
    digest kappa B m ^^^ B = kappa m :=
  xor_cancel_right (kappa m) B

/-- \(x \mapsto x \oplus B\) is injective on `Nat`. -/
theorem xor_constant_left_injective (B : Nat) :
    Function.Injective (fun x : Nat => x ^^^ B) := by
  intro x y h
  exact xor_right_cancel h

/-- \(x \mapsto x \oplus B\) is surjective on `Nat`. -/
theorem xor_constant_left_surjective (B : Nat) :
    Function.Surjective (fun x : Nat => x ^^^ B) := by
  intro y
  refine ⟨y ^^^ B, ?_⟩
  simp [xor_cancel_right]

theorem xor_constant_bijective (B : Nat) :
    Function.Injective (fun x : Nat => x ^^^ B) ∧
      Function.Surjective (fun x : Nat => x ^^^ B) :=
  ⟨xor_constant_left_injective B, xor_constant_left_surjective B⟩

/-- **Main C7 theorem:** `digest kappa B` is injective iff `kappa` is. -/
theorem digest_inj_iff_kappa_inj {α : Type} (kappa : α → Nat) (B : Nat) :
    Function.Injective (digest kappa B) ↔ Function.Injective kappa := by
  constructor
  · intro hInj m₁ m₂ hk
    have : digest kappa B m₁ = digest kappa B m₂ := by
      simp [digest, hk]
    exact hInj this
  · intro hInj m₁ m₂ hd
    have hk : kappa m₁ = kappa m₂ := by
      have := congrArg (fun x => x ^^^ B) hd
      simpa [digest, xor_cancel_right] using this
    exact hInj hk

theorem digest_injective_of_kappa_injective
    {α : Type} (kappa : α → Nat) (B : Nat)
    (h : Function.Injective kappa) :
    Function.Injective (digest kappa B) :=
  (digest_inj_iff_kappa_inj kappa B).mpr h

theorem kappa_injective_of_digest_injective
    {α : Type} (kappa : α → Nat) (B : Nat)
    (h : Function.Injective (digest kappa B)) :
    Function.Injective kappa :=
  (digest_inj_iff_kappa_inj kappa B).mp h

end FactHashLean

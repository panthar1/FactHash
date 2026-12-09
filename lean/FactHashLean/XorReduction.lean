/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.

XorReduction — general (all-B) facts about a message-dependent XOR digest
  H(m) = κ(m) ⊕ T(m).

Proved here for arbitrary κ and mask T:

* `xdigest_eq_iff`        H a = H b  ↔  κ a ⊕ κ b = T a ⊕ T b
* `xdigest_inj_of_invariant`
                          a function S of the digest that ignores every mask
                          value (S (x ⊕ T m) = S x) and separates κ proves H
                          injective — a condition on κ alone
* `xdigest_inj_of_view`   any view Φ of the digest that separates messages
                          proves H injective
* `xdigest_inj_of_decoder` a decoder D with D (H m) = m proves H injective
* `xdigest_const_iff`     constant mask: H injective ↔ κ injective
                          (generalizes `digest_inj_iff_kappa_inj`)

What this file does NOT prove: injectivity of the concrete FactHash XOR
digest on every M_B.  For FactHash.py the natural invariant is the
repetition-code syndrome of κ (each 2B-hex-digit chunk XOR the first);
it is not injective on M_2 (2 repeats), so the syndrome alone cannot close
the proof.
-/
import FactHashLean.Digest

namespace FactHashLean.XorReduction

open FactHashLean

variable {α β : Type}

/-- Digest with a message-dependent mask. -/
def xdigest (kappa T : α → Nat) (m : α) : Nat := kappa m ^^^ T m

/-- `p ⊕ q = r ⊕ s ↔ p ⊕ r = q ⊕ s`, bit by bit. -/
theorem xor_swap_iff (p q r s : Nat) :
    p ^^^ q = r ^^^ s ↔ p ^^^ r = q ^^^ s := by
  constructor <;> intro h <;> apply Nat.eq_of_testBit_eq <;> intro i <;>
    have hi := congrArg (fun x => x.testBit i) h <;>
    simp only [Nat.testBit_xor] at hi ⊢ <;>
    revert hi <;> cases p.testBit i <;> cases q.testBit i <;>
    cases r.testBit i <;> cases s.testBit i <;> decide

theorem xdigest_eq_iff (kappa T : α → Nat) (a b : α) :
    xdigest kappa T a = xdigest kappa T b ↔
      kappa a ^^^ kappa b = T a ^^^ T b :=
  xor_swap_iff (kappa a) (T a) (kappa b) (T b)

/-- A digest view that separates messages proves injectivity. -/
theorem xdigest_inj_of_view (kappa T : α → Nat) (Φ : Nat → β)
    (h : Function.Injective (fun m => Φ (xdigest kappa T m))) :
    Function.Injective (xdigest kappa T) := by
  intro a b hab
  exact h (by simp only [hab])

/-- A decoder proves injectivity (the all-B form of `XorFinite.certificate_inj`). -/
theorem xdigest_inj_of_decoder (kappa T : α → Nat) (D : Nat → α)
    (hD : ∀ m, D (xdigest kappa T m) = m) :
    Function.Injective (xdigest kappa T) := by
  intro a b hab
  rw [← hD a, ← hD b, hab]

/-- **Mask-free reduction.** If `S` ignores every mask value and `S ∘ κ` is
    injective, the XOR digest is injective.  The hypothesis mentions only κ. -/
theorem xdigest_inj_of_invariant (kappa T : α → Nat) (S : Nat → β)
    (hS : ∀ x m, S (x ^^^ T m) = S x)
    (hk : Function.Injective (fun m => S (kappa m))) :
    Function.Injective (xdigest kappa T) := by
  apply xdigest_inj_of_view kappa T S
  intro a b hab
  apply hk
  simpa [xdigest, hS] using hab

/-- Constant mask: injectivity is exactly injectivity of κ. -/
theorem xdigest_const_iff (kappa : α → Nat) (c : Nat) :
    Function.Injective (xdigest kappa (fun _ => c)) ↔ Function.Injective kappa := by
  have : xdigest kappa (fun _ => c) = FactHashLean.digest kappa c := rfl
  rw [this]
  exact digest_inj_iff_kappa_inj kappa c

end FactHashLean.XorReduction

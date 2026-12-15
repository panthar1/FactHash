/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.

Injective block padding (FactHash.py C8), abstract form:

  N = L * 256^B + body    with  body < 256^B

Length-prefix encoding in the Merkle–Damgård tradition (Merkle; Damgård).
Injectivity is elementary.  Collision-preserving MD padding characterized by
Mridul Nandi, IACR ePrint 2009/325 / ACISP 2009.
-/
namespace FactHashLean

def padBlock (B L body : Nat) : Nat :=
  L * (256 ^ B) + body

private theorem two56_pow_pos (B : Nat) : 0 < 256 ^ B :=
  Nat.pow_pos (by decide : 0 < 256)

theorem padBlock_mod
    (B L body : Nat) (hb : body < 256 ^ B) :
    padBlock B L body % (256 ^ B) = body := by
  have rew : padBlock B L body = 256 ^ B * L + body := by
    rw [padBlock, Nat.mul_comm]
  rw [rew, Nat.mul_add_mod, Nat.mod_eq_of_lt hb]

theorem padBlock_div
    (B L body : Nat) (hb : body < 256 ^ B) :
    padBlock B L body / (256 ^ B) = L := by
  have hw : 256 ^ B > 0 := two56_pow_pos B
  have rew : padBlock B L body = 256 ^ B * L + body := by
    rw [padBlock, Nat.mul_comm]
  rw [rew, Nat.mul_add_div hw, Nat.div_eq_of_lt hb, Nat.add_zero]

theorem padBlock_injective
    (B : Nat) {L₁ L₂ body₁ body₂ : Nat}
    (h1 : body₁ < 256 ^ B) (h2 : body₂ < 256 ^ B)
    (heq : padBlock B L₁ body₁ = padBlock B L₂ body₂) :
    L₁ = L₂ ∧ body₁ = body₂ := by
  have hbody : body₁ = body₂ := by
    have := congrArg (fun n => n % (256 ^ B)) heq
    rwa [padBlock_mod B L₁ body₁ h1, padBlock_mod B L₂ body₂ h2] at this
  have hL : L₁ = L₂ := by
    have := congrArg (fun n => n / (256 ^ B)) heq
    rwa [padBlock_div B L₁ body₁ h1, padBlock_div B L₂ body₂ h2] at this
  exact ⟨hL, hbody⟩

end FactHashLean

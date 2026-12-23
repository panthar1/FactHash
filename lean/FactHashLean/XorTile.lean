/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.

XorTile — the FactHash.py tiled mask is XOR-linear, for every block size.

  tiledMask L (a ⊕ b) w = tiledMask L a w ⊕ tiledMask L b w

Consequence (`digest_collision_iff`, all B): two messages of the same length L
whose κ values have the same hex width w collide exactly when

  κ(a) ⊕ κ(b) = tile_w(a ⊕ b),

i.e. the bit difference of the κ values must be the message difference
repeated across the whole width.  This is the precise statement a general
injectivity proof has to rule out; it is not ruled out here.
-/
import FactHashLean.XorFinite
import FactHashLean.XorReduction

namespace FactHashLean.XorTile

open FactHashLean.XorFinite

theorem sixteen_pow (k : Nat) : 16 ^ k = 2 ^ (4 * k) := by
  rw [Nat.pow_mul]

/-- One hex digit of `a ⊕ b` is the XOR of the hex digits. -/
theorem hexDigit_xor (a b k : Nat) :
    (a ^^^ b) / 16 ^ k % 16 = (a / 16 ^ k % 16) ^^^ (b / 16 ^ k % 16) := by
  rw [sixteen_pow, show (16 : Nat) = 2 ^ 4 from rfl,
    Nat.xor_div_two_pow, Nat.xor_mod_two_pow]

/-- Appending hex digits commutes with XOR. -/
theorem append_xor (A A' d d' : Nat) (hd : d < 16) (hd' : d' < 16) :
    (A * 16 + d) ^^^ (A' * 16 + d') = (A ^^^ A') * 16 + (d ^^^ d') := by
  have h16 : (16 : Nat) = 2 ^ 4 := rfl
  have hx : d ^^^ d' < 2 ^ 4 := Nat.xor_lt_two_pow (by omega) (by omega)
  rw [Nat.mul_comm A, Nat.mul_comm A', Nat.mul_comm (A ^^^ A'), h16]
  apply Nat.eq_of_testBit_eq
  intro j
  rw [Nat.testBit_xor, Nat.testBit_two_pow_mul_add _ (by omega),
    Nat.testBit_two_pow_mul_add _ (by omega), Nat.testBit_two_pow_mul_add _ hx]
  by_cases hj : j < 4
  · simp [hj, Nat.testBit_xor]
  · simp [hj, Nat.testBit_xor]

/-- Tiling step used by `tiledMask`. -/
def step (L n acc i : Nat) : Nat :=
  acc * 16 + (n / 16 ^ (2 * L - 1 - i % (2 * L))) % 16

theorem tiledMask_eq_foldl (L n w : Nat) :
    tiledMask L n w = (List.range w).foldl (step L n) 0 := rfl

theorem foldl_step_xor (L a b : Nat) (l : List Nat) (x y : Nat) :
    l.foldl (step L a) x ^^^ l.foldl (step L b) y
      = l.foldl (step L (a ^^^ b)) (x ^^^ y) := by
  induction l generalizing x y with
  | nil => rfl
  | cons i l ih =>
    simp only [List.foldl_cons]
    rw [ih]
    congr 1
    unfold step
    rw [append_xor _ _ _ _ (Nat.mod_lt _ (by decide)) (Nat.mod_lt _ (by decide)),
      hexDigit_xor]

/-- **The tiled mask is XOR-linear** (every L, every width w). -/
theorem tiledMask_xor (L a b w : Nat) :
    tiledMask L a w ^^^ tiledMask L b w = tiledMask L (a ^^^ b) w := by
  rw [tiledMask_eq_foldl, tiledMask_eq_foldl, tiledMask_eq_foldl,
    foldl_step_xor, Nat.xor_self]

/-- **Exact collision condition** for two messages of the same length `L ≥ 1`
    whose κ values have the same hex width. -/
theorem digest_collision_iff (B L a b : Nat) (hL : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat) :
    XorFinite.digest B (L, a) = XorFinite.digest B (L, b) ↔
      (kappa B L a).toNat ^^^ (kappa B L b).toNat
        = tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) := by
  have key : ∀ n, XorFinite.digest B (L, n)
      = tiledMask L n (hexLen (kappa B L n).toNat) ^^^ (kappa B L n).toNat := by
    intro n
    simp [XorFinite.digest, hL]
  rw [key a, key b, hw, Nat.xor_comm (tiledMask L a _), Nat.xor_comm (tiledMask L b _),
    FactHashLean.XorReduction.xor_swap_iff, tiledMask_xor]

/-- Width-`k` form: if both κ values have exactly `k` hex digits, the two
    messages collide iff `κ(a) ⊕ κ(b) = tile_k(a ⊕ b)`. -/
theorem digest_collision_iff_width (B L a b k : Nat) (hL : L ≠ 0)
    (ha : hexLen (kappa B L a).toNat = k) (hb : hexLen (kappa B L b).toNat = k) :
    XorFinite.digest B (L, a) = XorFinite.digest B (L, b) ↔
      (kappa B L a).toNat ^^^ (kappa B L b).toNat = tiledMask L (a ^^^ b) k := by
  rw [digest_collision_iff B L a b hL (ha.trans hb.symm), ha]

end FactHashLean.XorTile

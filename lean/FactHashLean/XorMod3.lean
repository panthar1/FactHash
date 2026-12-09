/-
XorMod3 — tiled-mask congruences modulo 3 (L = 2 closed form).
-/
import FactHashLean.XorFinite
import FactHashLean.XorTile

namespace FactHashLean.XorMod3

open FactHashLean.XorFinite

/-- `16^k ≡ 1 (mod 3)`. -/
theorem sixteen_pow_mod_three : ∀ k, 16 ^ k % 3 = 1
  | 0 => rfl
  | k + 1 => by
    rw [Nat.pow_succ, Nat.mul_mod, sixteen_pow_mod_three k]

/-- Expose one additional digit of the tiled mask. -/
theorem tiledMask_succ (L n k : Nat) :
    tiledMask L n (k + 1)
      = tiledMask L n k * 16 + (n / 16 ^ (2 * L - 1 - k % (2 * L))) % 16 := by
  rw [XorTile.tiledMask_eq_foldl, XorTile.tiledMask_eq_foldl,
    List.range_succ, List.foldl_append]
  rfl

/-- Appending one complete four-hex-digit `L = 2` tile appends `n`. -/
theorem tiledMask_two_append_four (n q : Nat) (hn : n < 65536) :
    tiledMask 2 n ((q + 1) * 4) = tiledMask 2 n (q * 4) * 16 ^ 4 + n := by
  rw [show (q + 1) * 4 = (((q * 4 + 1) + 1) + 1) + 1 by omega,
    tiledMask_succ, tiledMask_succ, tiledMask_succ, tiledMask_succ]
  simp [Nat.add_mod]
  omega

/-- At a width divisible by four, the `L = 2` tiled mask is `q*n` modulo 3. -/
theorem tiledMask_two_mul_four_mod_three (n q : Nat) (hn : n < 65536) :
    tiledMask 2 n (4 * q) % 3 = (q * n) % 3 := by
  induction q with
  | zero =>
      simp [tiledMask]
  | succ q ih =>
      rw [Nat.mul_succ, show 4 * q + 4 = (q + 1) * 4 by omega,
        tiledMask_two_append_four n q hn,
        Nat.add_mod, Nat.mul_mod, sixteen_pow_mod_three, Nat.mul_one,
        Nat.mod_mod, Nat.mul_comm q 4, ih, ← Nat.add_mod]
      rw [Nat.succ_mul, Nat.add_comm]

/-- Append the first `r < 4` digits of the next `L = 2` tile. -/
theorem tiledMask_two_add_remainder (n q r : Nat) (hn : n < 65536) (hr : r < 4) :
    tiledMask 2 n (4 * q + r) =
      tiledMask 2 n (4 * q) * 16 ^ r +
        (if r = 0 then 0 else n / 16 ^ (4 - r)) := by
  have cases : r = 0 ∨ r = 1 ∨ r = 2 ∨ r = 3 := by omega
  rcases cases with rfl | rfl | rfl | rfl
  · simp
  · rw [tiledMask_succ]
    simp
    omega
  · rw [show 4 * q + 2 = (4 * q + 1) + 1 by omega,
      tiledMask_succ, tiledMask_succ]
    simp [Nat.add_mod, Nat.pow_succ]
    omega
  · rw [show 4 * q + 3 = ((4 * q + 1) + 1) + 1 by omega,
      tiledMask_succ, tiledMask_succ, tiledMask_succ]
    simp [Nat.add_mod, Nat.pow_succ]
    omega

/-- The `L = 2` tiled mask modulo 3 after `q` full tiles and `r < 4` digits. -/
theorem tiledMask_two_mod_three (n q r : Nat) (hn : n < 65536) (hr : r < 4) :
    tiledMask 2 n (4 * q + r) % 3 =
      ((q * n) + (if r = 0 then 0 else n / 16 ^ (4 - r))) % 3 := by
  rw [tiledMask_two_add_remainder n q r hn hr, Nat.add_mod, Nat.mul_mod,
    sixteen_pow_mod_three, Nat.mul_one, Nat.mod_mod,
    tiledMask_two_mul_four_mod_three n q hn, ← Nat.add_mod]

/-- Quotient/remainder form of `tiledMask_two_mod_three` for an arbitrary width. -/
theorem tiledMask_two_mod_three_width (n w : Nat) (hn : n < 65536) :
    tiledMask 2 n w % 3 =
      (((w / 4) * n) +
        (if w % 4 = 0 then 0 else n / 16 ^ (4 - w % 4))) % 3 := by
  calc
    tiledMask 2 n w % 3 =
        tiledMask 2 n (4 * (w / 4) + w % 4) % 3 := by
      rw [Nat.div_add_mod]
    _ = (((w / 4) * n) +
          (if w % 4 = 0 then 0 else n / 16 ^ (4 - w % 4))) % 3 :=
      tiledMask_two_mod_three n (w / 4) (w % 4) hn (Nat.mod_lt w (by decide))

end FactHashLean.XorMod3

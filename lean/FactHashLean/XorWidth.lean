/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.

XorWidth — what a collision of the XOR digest must look like (every block size).
The XOR digest is X = κ ⊕ T, the value FactHash.py passes to its final mix.

1. Width loss (`collision_width_gap`).  The digest is κ ⊕ T with T the message
   tiled to κ's hex width w.  It has fewer than w − j hex digits only if the top
   j hex digits of κ equal the first j hex digits of the message, tiled.  So two
   messages whose κ widths differ by j can collide only if the wider κ begins
   with the first j hex digits of its own message.

2. Same width (`collision_forces_tile_prefix`, `collision_forces_two_block_prefix`,
   `collision_forces_three_block_prefix`, `no_collision_of_period_mod_ne`).  A
   collision forces the leading 2L, 4L, 6L hex digits of κ(a) ⊕ κ(b) to be
   n, n‖n, n‖n‖n (n = a ⊕ b), and agreement modulo 16^(2L) − 1.

These use only the XOR / tile structure, not the formula for κ.  They narrow
what a collision must look like; they do not rule one out.
-/
import FactHashLean.XorFinite
import FactHashLean.XorTile

namespace FactHashLean.XorWidth

open FactHashLean.XorFinite FactHashLean.XorTile

/-- If `T ⊕ k` has fewer than `s` hex digits, `T` and `k` agree above digit `s`. -/
theorem top_digits_cancel (T k s : Nat) (h : T ^^^ k < 16 ^ s) : T / 16 ^ s = k / 16 ^ s := by
  have h0 : (T ^^^ k) / 16 ^ s = 0 := Nat.div_eq_of_lt h
  rw [sixteen_pow, Nat.xor_div_two_pow] at h0
  rw [sixteen_pow]
  apply Nat.eq_of_testBit_eq
  intro i
  have := congrArg (fun x => x.testBit i) h0
  simp only [Nat.testBit_xor, Nat.zero_testBit] at this
  revert this
  cases (T / 2 ^ (4 * s)).testBit i <;> cases (k / 2 ^ (4 * s)).testBit i <;> decide

theorem lt_hexLen_go : ∀ n acc, n < 16 ^ (hexLen.go n acc - acc) ∧ acc < hexLen.go n acc := by
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro acc
    rw [hexLen.go]
    split
    · simp only [Nat.add_sub_cancel_left, Nat.pow_one]
      omega
    · rename_i hn
      obtain ⟨h1, h2⟩ := ih (n / 16) (by omega) (acc + 1)
      generalize hexLen.go (n / 16) (acc + 1) = g at h1 h2 ⊢
      refine ⟨?_, by omega⟩
      have hg : g - acc = (g - (acc + 1)) + 1 := by omega
      rw [hg, Nat.pow_succ]
      generalize 16 ^ (g - (acc + 1)) = P at h1 ⊢
      omega

/-- A number is below 16 to the power of its hex length. -/
theorem lt_hexLen (n : Nat) : n < 16 ^ hexLen n := by
  have := (lt_hexLen_go n 0).1
  simpa [hexLen] using this

theorem foldl_step_lt (L n : Nat) :
    ∀ (l : List Nat) (x : Nat), x < 16 ^ a → l.foldl (step L n) x < 16 ^ (a + l.length)
  | [], x, h => by simpa using h
  | i :: l, x, h => by
    simp only [List.foldl_cons, List.length_cons]
    rw [show a + (l.length + 1) = (a + 1) + l.length by omega]
    apply foldl_step_lt L n l
    unfold step
    have hd := Nat.mod_lt (n / 16 ^ (2 * L - 1 - i % (2 * L))) (show 16 > 0 by decide)
    rw [Nat.pow_succ]
    generalize 16 ^ a = P at h ⊢
    generalize (n / 16 ^ (2 * L - 1 - i % (2 * L))) % 16 = d at hd ⊢
    have : x * 16 + 16 ≤ P * 16 := by omega
    omega

/-- The tiled mask has at most `w` hex digits. -/
theorem tiledMask_lt (L n w : Nat) : tiledMask L n w < 16 ^ w := by
  rw [tiledMask_eq_foldl]
  have := foldl_step_lt (a := 0) L n (List.range w) 0 (by decide)
  simpa using this

/-- The digest never has more hex digits than κ. -/
theorem digest_lt (B L n0 : Nat) :
    XorFinite.digest B (L, n0) < 16 ^ hexLen (kappa B L n0).toNat := by
  have hk := lt_hexLen (kappa B L n0).toNat
  simp only [XorFinite.digest]
  split
  · exact hk
  · have ht := tiledMask_lt L n0 (hexLen (kappa B L n0).toNat)
    rw [sixteen_pow] at hk ht ⊢
    exact Nat.xor_lt_two_pow ht hk

theorem foldl_step_shift (L n : Nat) :
    ∀ (l : List Nat) (x : Nat), l.foldl (step L n) x = x * 16 ^ l.length + l.foldl (step L n) 0
  | [], x => by simp
  | i :: l, x => by
    simp only [List.foldl_cons, List.length_cons]
    rw [foldl_step_shift L n l (step L n x i), foldl_step_shift L n l (step L n 0 i)]
    unfold step
    rw [Nat.pow_succ, Nat.zero_mul, Nat.zero_add, Nat.add_mul, Nat.mul_assoc,
      Nat.mul_comm 16 (16 ^ l.length), Nat.add_assoc]

/-- The top `j` hex digits of the width-`w` tile are the width-`j` tile. -/
theorem tiledMask_top (L n w j : Nat) (hj : j ≤ w) :
    tiledMask L n w / 16 ^ (w - j) = tiledMask L n j := by
  obtain ⟨r, rfl⟩ : ∃ r, w = j + r := ⟨w - j, by omega⟩
  rw [Nat.add_sub_cancel_left, tiledMask_eq_foldl, List.range_add, List.foldl_append,
    foldl_step_shift, List.length_map, List.length_range, ← tiledMask_eq_foldl]
  have hlt := foldl_step_lt (a := 0) L n (List.map (fun x => j + x) (List.range r)) 0 (by decide)
  simp only [List.length_map, List.length_range, Nat.zero_add] at hlt
  have hP : 0 < 16 ^ r := Nat.pow_pos (by decide)
  rw [Nat.mul_comm, Nat.mul_add_div hP, Nat.div_eq_of_lt hlt, Nat.add_zero]

/-- **Width-gap condition** for any collision.  If message 1's κ is at least as
    wide as message 2's, a shared digest forces the top `w₁ − w₂` hex digits of
    κ₁ to be the first `w₁ − w₂` hex digits of message 1, tiled. -/
theorem collision_width_gap (B L₁ n₁ L₂ n₂ : Nat) (h0 : L₁ ≠ 0)
    (hw : hexLen (kappa B L₂ n₂).toNat ≤ hexLen (kappa B L₁ n₁).toNat)
    (h : XorFinite.digest B (L₁, n₁) = XorFinite.digest B (L₂, n₂)) :
    (kappa B L₁ n₁).toNat / 16 ^ hexLen (kappa B L₂ n₂).toNat
      = tiledMask L₁ n₁ (hexLen (kappa B L₁ n₁).toNat - hexLen (kappa B L₂ n₂).toNat) := by
  have hlt := digest_lt B L₂ n₂
  rw [← h] at hlt
  generalize hw₁ : hexLen (kappa B L₁ n₁).toNat = w₁ at hw hlt ⊢
  generalize hw₂ : hexLen (kappa B L₂ n₂).toNat = w₂ at hw hlt ⊢
  simp only [XorFinite.digest, h0, ↓reduceIte, hw₁] at hlt
  rw [← top_digits_cancel _ _ _ hlt, ← tiledMask_top L₁ n₁ w₁ (w₁ - w₂) (by omega),
    show w₁ - (w₁ - w₂) = w₂ by omega]

/-! ## Same-width collisions: leading periods and the period modulus

For messages of the same length whose κ values have the same hex width, a
collision is exactly κ(a) ⊕ κ(b) = tile_w(a ⊕ b) (`XorTile.digest_collision_iff`).
The tile repeats a ⊕ b every 2L hex digits, so a collision forces the leading
periods of κ(a) ⊕ κ(b) to repeat a ⊕ b, and forces agreement modulo the
period modulus 16^(2L) − 1.
-/

/-- Limb XOR at a power-of-two place: `(A·M+a) ⊕ (B·M+b) = (A⊕B)·M + (a⊕b)`. -/
theorem xor_mul_two_pow_add (A B a b k : Nat)
    (ha : a < 2 ^ k) (hb : b < 2 ^ k) :
    (A * 2 ^ k + a) ^^^ (B * 2 ^ k + b) = (A ^^^ B) * 2 ^ k + (a ^^^ b) := by
  have hx : a ^^^ b < 2 ^ k := Nat.xor_lt_two_pow ha hb
  simp only [Nat.mul_comm A, Nat.mul_comm B, Nat.mul_comm (A ^^^ B)]
  apply Nat.eq_of_testBit_eq
  intro j
  rw [Nat.testBit_xor, Nat.testBit_two_pow_mul_add _ ha, Nat.testBit_two_pow_mul_add _ hb,
    Nat.testBit_two_pow_mul_add _ hx]
  by_cases hj : j < k
  · simp [hj, Nat.testBit_xor]
  · simp [hj, Nat.testBit_xor]

/-- Same with hex place `16^{2L}`. -/
theorem xor_mul_sixteen_pow_add (A B a b L : Nat)
    (ha : a < 16 ^ (2 * L)) (hb : b < 16 ^ (2 * L)) :
    (A * 16 ^ (2 * L) + a) ^^^ (B * 16 ^ (2 * L) + b) =
      (A ^^^ B) * 16 ^ (2 * L) + (a ^^^ b) := by
  simpa [XorTile.sixteen_pow] using
    xor_mul_two_pow_add A B a b (4 * (2 * L))
      (by rwa [← XorTile.sixteen_pow]) (by rwa [← XorTile.sixteen_pow])

/-- `A1⊕B1 = A2⊕B2` ↔ `A1⊕A2 = B1⊕B2` (XOR parallelogram). -/
theorem xor_eq_iff_deltas (A1 A2 B1 B2 : Nat) :
    A1 ^^^ B1 = A2 ^^^ B2 ↔ A1 ^^^ A2 = B1 ^^^ B2 := by
  constructor
  · intro h
    apply Nat.eq_of_testBit_eq; intro i
    have hi := congrArg (Nat.testBit · i) h
    simp only [Nat.testBit_xor] at hi ⊢
    revert hi
    cases Nat.testBit A1 i <;> cases Nat.testBit B1 i <;>
      cases Nat.testBit A2 i <;> cases Nat.testBit B2 i <;> decide
  · intro h
    apply Nat.eq_of_testBit_eq; intro i
    have hi := congrArg (Nat.testBit · i) h
    simp only [Nat.testBit_xor] at hi ⊢
    revert hi
    cases Nat.testBit A1 i <;> cases Nat.testBit B1 i <;>
      cases Nat.testBit A2 i <;> cases Nat.testBit B2 i <;> decide

theorem tiledMask_succ (L n k : Nat) :
    tiledMask L n (k + 1)
      = tiledMask L n k * 16 + (n / 16 ^ (2 * L - 1 - k % (2 * L))) % 16 := by
  rw [tiledMask_eq_foldl, tiledMask_eq_foldl, List.range_succ, List.foldl_append]
  rfl

/-- The first `k ≤ 2L` hex digits of the tile are the top `k` hex digits of the
    2L-digit message. -/
theorem tiledMask_prefix (L n : Nat) : ∀ k, k ≤ 2 * L →
    tiledMask L n k = n / 16 ^ (2 * L - k) % 16 ^ k
  | 0, _ => by simp [tiledMask, Nat.mod_one]
  | k + 1, hk => by
    rw [tiledMask_succ, tiledMask_prefix L n k (by omega),
      Nat.mod_eq_of_lt (show k < 2 * L by omega)]
    have hx : n / 16 ^ (2 * L - k) = n / 16 ^ (2 * L - 1 - k) / 16 := by
      rw [Nat.div_div_eq_div_mul, ← Nat.pow_succ]
      congr 2
      omega
    rw [hx, show 2 * L - (k + 1) = 2 * L - 1 - k by omega]
    generalize n / 16 ^ (2 * L - 1 - k) = x
    rw [show 16 ^ (k + 1) = 16 * 16 ^ k by rw [Nat.pow_succ, Nat.mul_comm], Nat.mod_mul]
    generalize x / 16 % 16 ^ k = y
    omega

/-- Shifting every index by a multiple of the period leaves the tiling steps unchanged. -/
theorem foldl_step_period (L n j : Nat) (hj : 2 * L ∣ j) :
    ∀ (l : List Nat) (x : Nat),
      (l.map (fun i => j + i)).foldl (step L n) x = l.foldl (step L n) x
  | [], _ => rfl
  | i :: l, x => by
    simp only [List.map_cons, List.foldl_cons]
    rw [foldl_step_period L n j hj l]
    have hs : step L n x (j + i) = step L n x i := by
      unfold step
      rw [Nat.add_mod, Nat.mod_eq_zero_of_dvd hj, Nat.zero_add, Nat.mod_mod]
    rw [hs]

/-- One period of tile recovers `n` (when `n` fits in `2L` hex digits). -/
theorem tiledMask_period_eq (L n : Nat) (hn : n < 16 ^ (2 * L)) :
    tiledMask L n (2 * L) = n := by
  have h := tiledMask_prefix L n (2 * L) (Nat.le_refl _)
  rwa [Nat.sub_self, Nat.pow_zero, Nat.div_one, Nat.mod_eq_of_lt hn] at h

/-- Appending one period: `T_{(q+1)} = T_q · 16^{2L} + n`. -/
theorem tiledMask_append_period (L n q : Nat) (hn : n < 16 ^ (2 * L)) :
    tiledMask L n ((q + 1) * (2 * L))
      = tiledMask L n (q * (2 * L)) * 16 ^ (2 * L) + n := by
  have hw : (q + 1) * (2 * L) = q * (2 * L) + 2 * L := by
    rw [Nat.succ_mul]
  rw [hw, tiledMask_eq_foldl, List.range_add, List.foldl_append, foldl_step_shift,
    List.length_map, List.length_range]
  have hj : 2 * L ∣ q * (2 * L) := ⟨q, by rw [Nat.mul_comm]⟩
  rw [foldl_step_period L n (q * (2 * L)) hj, ← tiledMask_eq_foldl, ← tiledMask_eq_foldl,
    tiledMask_period_eq L n hn]

/-- Width-`4L` tile is exactly `n‖n`. -/
theorem tiledMask_two_period_eq (L n : Nat) (hn : n < 16 ^ (2 * L)) :
    tiledMask L n (4 * L) = n * 16 ^ (2 * L) + n := by
  have h := tiledMask_append_period L n 1 hn
  simpa [show (1 + 1) * (2 * L) = 4 * L by omega, Nat.one_mul,
    tiledMask_period_eq L n hn] using h

/-- Full-period prefix: `tiledMask L n w / 16^{w−2L} = n` for `w ≥ 2L`. -/
theorem tiledMask_full_prefix (L n w : Nat) (hn : n < 16 ^ (2 * L))
    (hw : 2 * L ≤ w) :
    tiledMask L n w / 16 ^ (w - 2 * L) = n := by
  have htop := tiledMask_top L n w (2 * L) hw
  have hpref := tiledMask_prefix L n (2 * L) (Nat.le_refl _)
  rw [htop, hpref, Nat.sub_self, Nat.pow_zero, Nat.div_one, Nat.mod_eq_of_lt hn]

/-- Leading `4L` hex digits of a width-`w ≥ 4L` tile are `n‖n`. -/
theorem tiledMask_two_block_prefix (L n w : Nat) (hn : n < 16 ^ (2 * L))
    (hw : 4 * L ≤ w) :
    tiledMask L n w / 16 ^ (w - 4 * L) = n * 16 ^ (2 * L) + n := by
  rw [tiledMask_top L n w (4 * L) hw, tiledMask_two_period_eq L n hn]

/-- Width-`6L` tile is exactly `n‖n‖n`. -/
theorem tiledMask_three_period_eq (L n : Nat) (hn : n < 16 ^ (2 * L)) :
    tiledMask L n (6 * L) =
      n * 16 ^ (4 * L) + n * 16 ^ (2 * L) + n := by
  have h := tiledMask_append_period L n 2 hn
  have hw : (2 + 1) * (2 * L) = 6 * L := by omega
  have hw2 : 2 * (2 * L) = 4 * L := by omega
  have h2 : tiledMask L n (2 * (2 * L)) = n * 16 ^ (2 * L) + n := by
    rw [hw2]; exact tiledMask_two_period_eq L n hn
  have hcalc : (n * 16 ^ (2 * L) + n) * 16 ^ (2 * L) + n =
      n * 16 ^ (4 * L) + n * 16 ^ (2 * L) + n := by
    rw [Nat.add_mul, Nat.mul_assoc, ← Nat.pow_add,
      show 2 * L + 2 * L = 4 * L by omega]
  rw [← hw, h, h2, hcalc]

/-- Leading `6L` hex of a width-`w ≥ 6L` tile are `n‖n‖n`. -/
theorem tiledMask_three_block_prefix (L n w : Nat) (hn : n < 16 ^ (2 * L))
    (hw : 6 * L ≤ w) :
    tiledMask L n w / 16 ^ (w - 6 * L) =
      n * 16 ^ (4 * L) + n * 16 ^ (2 * L) + n := by
  rw [tiledMask_top L n w (6 * L) hw, tiledMask_three_period_eq L n hn]

/-- Same-L collision ⇒ leading `2L` hex of `κxor` equal `a⊕b`. -/
theorem collision_forces_tile_prefix (B L a b : Nat) (hL : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hcoll : XorFinite.digest B (L, a) = XorFinite.digest B (L, b)) :
    ((kappa B L a).toNat ^^^ (kappa B L b).toNat)
        / 16 ^ (hexLen (kappa B L a).toNat - 2 * L)
      = a ^^^ b := by
  have hiff := (XorTile.digest_collision_iff B L a b hL hw).mp hcoll
  have h256 : (256 : Nat) ^ L = 2 ^ (4 * (2 * L)) := by
    rw [show (256 : Nat) = 2 ^ 8 from rfl, ← Nat.pow_mul]
    congr 1; omega
  have hx : a ^^^ b < 16 ^ (2 * L) := by
    rw [sixteen_pow]
    exact Nat.xor_lt_two_pow (h256 ▸ ha) (h256 ▸ hb)
  have hpref :=
    tiledMask_full_prefix L (a ^^^ b) (hexLen (kappa B L a).toNat) hx hw2
  rw [hiff, hpref]

/-- Same-L collision with `w ≥ 4L` ⇒ leading `4L` hex of `κxor` are `(a⊕b)‖(a⊕b)`. -/
theorem collision_forces_two_block_prefix (B L a b : Nat) (hL : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw4 : 4 * L ≤ hexLen (kappa B L a).toNat)
    (hcoll : XorFinite.digest B (L, a) = XorFinite.digest B (L, b)) :
    ((kappa B L a).toNat ^^^ (kappa B L b).toNat)
        / 16 ^ (hexLen (kappa B L a).toNat - 4 * L)
      = (a ^^^ b) * 16 ^ (2 * L) + (a ^^^ b) := by
  have hiff := (XorTile.digest_collision_iff B L a b hL hw).mp hcoll
  have h256 : (256 : Nat) ^ L = 2 ^ (4 * (2 * L)) := by
    rw [show (256 : Nat) = 2 ^ 8 from rfl, ← Nat.pow_mul]
    congr 1; omega
  have hx : a ^^^ b < 16 ^ (2 * L) := by
    rw [sixteen_pow]
    exact Nat.xor_lt_two_pow (h256 ▸ ha) (h256 ▸ hb)
  have hpref :=
    tiledMask_two_block_prefix L (a ^^^ b) (hexLen (kappa B L a).toNat) hx hw4
  rw [hiff, hpref]

/-- Same-L collision with `w ≥ 6L` ⇒ leading `6L` hex are `(a⊕b)‖(a⊕b)‖(a⊕b)`. -/
theorem collision_forces_three_block_prefix (B L a b : Nat) (hL : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw6 : 6 * L ≤ hexLen (kappa B L a).toNat)
    (hcoll : XorFinite.digest B (L, a) = XorFinite.digest B (L, b)) :
    ((kappa B L a).toNat ^^^ (kappa B L b).toNat) /
        16 ^ (hexLen (kappa B L a).toNat - 6 * L) =
      (a ^^^ b) * 16 ^ (4 * L) + (a ^^^ b) * 16 ^ (2 * L) + (a ^^^ b) := by
  have hiff := (XorTile.digest_collision_iff B L a b hL hw).mp hcoll
  have h256 : (256 : Nat) ^ L = 2 ^ (4 * (2 * L)) := by
    rw [show (256 : Nat) = 2 ^ 8 from rfl, ← Nat.pow_mul]
    congr 1; omega
  have hn : a ^^^ b < 16 ^ (2 * L) := by
    rw [XorTile.sixteen_pow]
    exact Nat.xor_lt_two_pow (h256 ▸ ha) (h256 ▸ hb)
  have hpref := tiledMask_three_block_prefix L (a ^^^ b)
    (hexLen (kappa B L a).toNat) hn hw6
  rw [hiff, hpref]

/-- Two-block `n‖n` ⇔ both limbs XOR to `n`. -/
theorem two_block_iff_limb_xors (A1 A2 B1 B2 n L : Nat)
    (hA2 : A2 < 16 ^ (2 * L)) (hB2 : B2 < 16 ^ (2 * L))
    (hn : n < 16 ^ (2 * L)) :
    ((A1 * 16 ^ (2 * L) + A2) ^^^ (B1 * 16 ^ (2 * L) + B2) =
        n * 16 ^ (2 * L) + n) ↔
      (A1 ^^^ B1 = n ∧ A2 ^^^ B2 = n) := by
  have hpos : 0 < 16 ^ (2 * L) := Nat.pow_pos (by decide)
  have hxor_lt : A2 ^^^ B2 < 16 ^ (2 * L) := by
    rw [XorTile.sixteen_pow]
    exact Nat.xor_lt_two_pow (by rwa [← XorTile.sixteen_pow]) (by rwa [← XorTile.sixteen_pow])
  constructor
  · intro h
    rw [xor_mul_sixteen_pow_add A1 B1 A2 B2 L hA2 hB2] at h
    have hdiv := congrArg (· / 16 ^ (2 * L)) h
    have hmod := congrArg (· % 16 ^ (2 * L)) h
    rw [Nat.mul_comm (A1 ^^^ B1), Nat.mul_comm n] at hdiv hmod
    rw [Nat.mul_add_div hpos, Nat.div_eq_of_lt hxor_lt, Nat.add_zero,
      Nat.mul_add_div hpos, Nat.div_eq_of_lt hn, Nat.add_zero] at hdiv
    rw [Nat.mul_add_mod, Nat.mod_eq_of_lt hxor_lt, Nat.mul_add_mod, Nat.mod_eq_of_lt hn] at hmod
    exact ⟨hdiv, hmod⟩
  · intro ⟨h1, h2⟩
    rw [xor_mul_sixteen_pow_add A1 B1 A2 B2 L hA2 hB2, h1, h2]

/-- Signature form of two-block: `x⊕y = n‖n` ↔ `x⊕(a‖a) = y⊕(b‖b)`
    with `n = a⊕b`. -/
theorem two_block_iff_signature_eq (x y a b L : Nat)
    (ha : a < 16 ^ (2 * L)) (hb : b < 16 ^ (2 * L)) :
    x ^^^ y = (a ^^^ b) * 16 ^ (2 * L) + (a ^^^ b) ↔
      x ^^^ (a * 16 ^ (2 * L) + a) = y ^^^ (b * 16 ^ (2 * L) + b) := by
  have hab := xor_mul_sixteen_pow_add a b a b L ha hb
  rw [← hab]
  exact (xor_eq_iff_deltas x (a * 16 ^ (2 * L) + a) y
    (b * 16 ^ (2 * L) + b))

/-- Power-of-sixteen form: after two-block,
    Top3xor = `n·16^{4L}+n·16^{2L}+(A₃⊕B₃)`. -/
theorem top3_xor_of_two_block_sixteen (A1 A2 A3 B1 B2 B3 n L : Nat)
    (hA2 : A2 < 16 ^ (2 * L)) (hB2 : B2 < 16 ^ (2 * L))
    (hA3 : A3 < 16 ^ (2 * L)) (hB3 : B3 < 16 ^ (2 * L))
    (h1 : A1 ^^^ B1 = n) (h2 : A2 ^^^ B2 = n) :
    (A1 * 16 ^ (4 * L) + A2 * 16 ^ (2 * L) + A3) ^^^
        (B1 * 16 ^ (4 * L) + B2 * 16 ^ (2 * L) + B3) =
      n * 16 ^ (4 * L) + n * 16 ^ (2 * L) + (A3 ^^^ B3) := by
  have hpow : 16 ^ (4 * L) = 16 ^ (2 * L) * 16 ^ (2 * L) := by
    have h : 4 * L = 2 * L + 2 * L := by omega
    rw [h, Nat.pow_add]
  have hx2 := xor_mul_sixteen_pow_add A1 B1 A2 B2 L hA2 hB2
  rw [h1, h2] at hx2
  have hA : A1 * 16 ^ (4 * L) + A2 * 16 ^ (2 * L) + A3 =
      (A1 * 16 ^ (2 * L) + A2) * 16 ^ (2 * L) + A3 := by
    calc
      A1 * 16 ^ (4 * L) + A2 * 16 ^ (2 * L) + A3
          = A1 * (16 ^ (2 * L) * 16 ^ (2 * L)) + A2 * 16 ^ (2 * L) + A3 := by
              rw [hpow]
      _ = (A1 * 16 ^ (2 * L)) * 16 ^ (2 * L) + A2 * 16 ^ (2 * L) + A3 := by
              rw [← Nat.mul_assoc]
      _ = (A1 * 16 ^ (2 * L) + A2) * 16 ^ (2 * L) + A3 := by
              rw [← Nat.add_mul]
  have hB : B1 * 16 ^ (4 * L) + B2 * 16 ^ (2 * L) + B3 =
      (B1 * 16 ^ (2 * L) + B2) * 16 ^ (2 * L) + B3 := by
    calc
      B1 * 16 ^ (4 * L) + B2 * 16 ^ (2 * L) + B3
          = B1 * (16 ^ (2 * L) * 16 ^ (2 * L)) + B2 * 16 ^ (2 * L) + B3 := by
              rw [hpow]
      _ = (B1 * 16 ^ (2 * L)) * 16 ^ (2 * L) + B2 * 16 ^ (2 * L) + B3 := by
              rw [← Nat.mul_assoc]
      _ = (B1 * 16 ^ (2 * L) + B2) * 16 ^ (2 * L) + B3 := by
              rw [← Nat.add_mul]
  rw [hA, hB]
  have hx := xor_mul_sixteen_pow_add
    (A1 * 16 ^ (2 * L) + A2) (B1 * 16 ^ (2 * L) + B2) A3 B3 L hA3 hB3
  rw [hx, hx2]
  calc
    (n * 16 ^ (2 * L) + n) * 16 ^ (2 * L) + (A3 ^^^ B3)
        = n * 16 ^ (2 * L) * 16 ^ (2 * L) + n * 16 ^ (2 * L) + (A3 ^^^ B3) := by
            rw [Nat.add_mul]
    _ = n * (16 ^ (2 * L) * 16 ^ (2 * L)) + n * 16 ^ (2 * L) + (A3 ^^^ B3) := by
            rw [Nat.mul_assoc]
    _ = n * 16 ^ (4 * L) + n * 16 ^ (2 * L) + (A3 ^^^ B3) := by
            rw [← hpow]

/-- Two-block ⇒ third-block iff third limbs XOR to `n`. -/
theorem three_block_iff_of_two_block (A1 A2 A3 B1 B2 B3 n L : Nat)
    (hA2 : A2 < 16 ^ (2 * L)) (hB2 : B2 < 16 ^ (2 * L))
    (hA3 : A3 < 16 ^ (2 * L)) (hB3 : B3 < 16 ^ (2 * L))
    (h1 : A1 ^^^ B1 = n) (h2 : A2 ^^^ B2 = n) :
    (A1 * 16 ^ (4 * L) + A2 * 16 ^ (2 * L) + A3) ^^^
        (B1 * 16 ^ (4 * L) + B2 * 16 ^ (2 * L) + B3) =
      n * 16 ^ (4 * L) + n * 16 ^ (2 * L) + n ↔
      A3 ^^^ B3 = n := by
  rw [top3_xor_of_two_block_sixteen A1 A2 A3 B1 B2 B3 n L hA2 hB2 hA3 hB3 h1 h2]
  exact ⟨fun h => Nat.add_left_cancel h, fun h3 => by rw [h3]⟩

/-- Period modulus for the `2L`-hex tiling: `16^{2L} - 1`. -/
def periodMod (L : Nat) : Nat := 16 ^ (2 * L) - 1

/-- Collision forces equality of κ-xor and tile modulo `periodMod L`. -/
theorem collision_forces_period_mod (B L a b : Nat) (hL : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hcoll : XorFinite.digest B (L, a) = XorFinite.digest B (L, b)) :
    ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % periodMod L
      = tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % periodMod L := by
  have h := (XorTile.digest_collision_iff B L a b hL hw).mp hcoll
  rw [h]

/-- **Reusable period kill:** disagreeing residues mod `periodMod L` ⇒ no collision. -/
theorem no_collision_of_period_mod_ne (B L a b : Nat) (hL : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hne :
      ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % periodMod L ≠
        tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % periodMod L) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  intro hcoll
  exact hne (collision_forces_period_mod B L a b hL hw hcoll)

/-- If `m ≤ x < 2m` then `x % m = x - m`. -/
theorem mod_eq_sub_of_lt_two (x m : Nat) (hle : m ≤ x) (hlt : x < 2 * m) :
    x % m = x - m := by
  have hx : x = (x - m) + m := by omega
  have hmod : ((x - m) + m) % m = x - m := by
    rw [Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)]
  rwa [← hx] at hmod

/-- Shared high summand cancels in a modulus comparison. -/
theorem add_left_mod_eq_iff (A Y U m : Nat) :
    (A + Y) % m = (A + U) % m ↔ Y % m = U % m := by
  constructor
  · intro h
    by_cases hm : m = 0
    · subst hm; simpa using h
    have hmpos : 0 < m := Nat.pos_of_ne_zero hm
    have h' : ((A % m) + (Y % m)) % m = ((A % m) + (U % m)) % m := by
      simpa [Nat.add_mod] using h
    have hy : Y % m < m := Nat.mod_lt _ hmpos
    have hu : U % m < m := Nat.mod_lt _ hmpos
    have ha : A % m < m := Nat.mod_lt _ hmpos
    by_cases hy1 : A % m + Y % m < m
    · by_cases hu1 : A % m + U % m < m
      · rw [Nat.mod_eq_of_lt hy1, Nat.mod_eq_of_lt hu1] at h'
        exact Nat.add_left_cancel h'
      · have hu2 := mod_eq_sub_of_lt_two (A % m + U % m) m
          (Nat.le_of_not_gt hu1) (by omega)
        rw [Nat.mod_eq_of_lt hy1, hu2] at h'
        omega
    · by_cases hu1 : A % m + U % m < m
      · have hy2 := mod_eq_sub_of_lt_two (A % m + Y % m) m
          (Nat.le_of_not_gt hy1) (by omega)
        rw [hy2, Nat.mod_eq_of_lt hu1] at h'
        omega
      · have hy2 := mod_eq_sub_of_lt_two (A % m + Y % m) m
          (Nat.le_of_not_gt hy1) (by omega)
        have hu2 := mod_eq_sub_of_lt_two (A % m + U % m) m
          (Nat.le_of_not_gt hu1) (by omega)
        rw [hy2, hu2] at h'
        omega
  · intro h
    rw [Nat.add_mod A Y, Nat.add_mod A U, h]

/-- After matching high blocks `A·p`, period congruence reduces to the tails. -/
theorem period_mod_iff_tail (A p Y U m : Nat) :
    (A * p + Y) % m = (A * p + U) % m ↔ Y % m = U % m :=
  add_left_mod_eq_iff (A * p) Y U m

end FactHashLean.XorWidth

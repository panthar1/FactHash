/-
XorBirthday — structural Top2 / birthday sieves via κ (parity, mod-5 refutation, period certificates).

The forced “1-bit” law (already in XorStructure as
`no_collision_L1_odd_xor_even_w`): for L < B, κ is even, so κa⊕κb is even.
On even hex width the tile’s low bit equals (a⊕b)%2.  Odd a⊕b ⇒ tile odd ⇒
bit 0 of κxor forever disagrees with the tile ⇒ no collision.

That removes the odd half of the birthday surface.  Even a⊕b still admits
Top2 (truncated-digest birthday); finishing a collision needs residual
periodMod / 257 agreement.  Those are not yet forced from the mix form of κ.
-/
import FactHashLean.XorFinite
import FactHashLean.XorTile
import FactHashLean.XorTwoBlock

namespace FactHashLean.XorBirthday

open FactHashLean.XorFinite FactHashLean.XorTile FactHashLean.XorTwoBlock

/-- Odd-XOR Top2 at B=4 (even width): bit-0 mismatch (κ even, tile odd). -/
theorem top2_L1_B4_parity_bits :
    ((50 : Nat) ^^^ 203) % 2 = 1 ∧
      (kappa 4 1 50).toNat % 2 = 0 ∧
        (kappa 4 1 203).toNat % 2 = 0 ∧
          tiledMask 1 (50 ^^^ 203) (hexLen (kappa 4 1 50).toNat) % 2 = 1 ∧
            hexLen (kappa 4 1 50).toNat = hexLen (kappa 4 1 203).toNat ∧
              hexLen (kappa 4 1 50).toNat % 2 = 0 := by
  native_decide

theorem no_collision_top2_L1_B4_via_parity :
    XorFinite.digest 4 (1, 50) ≠ XorFinite.digest 4 (1, 203) :=
  no_collision_of_odd_tile_of_even 4 1 50 203 (by decide)
    top2_L1_B4_parity_bits.2.2.2.2.1
    top2_L1_B4_parity_bits.2.1
    top2_L1_B4_parity_bits.2.2.1
    top2_L1_B4_parity_bits.2.2.2.1

/-- Even-XOR Top2 B=16: residual misses mod 255 and mod 257 (certificate). -/
theorem top2_L1_B16_even_255_257_miss :
    let n := (178 : Nat) ^^^ 220
    let ka := (kappa 16 1 178).toNat
    let kb := (kappa 16 1 220).toNat
    n % 2 = 0 ∧
      (ka ^^^ kb) % 255 ≠ tiledMask 1 n (hexLen ka) % 255 ∧
        (ka ^^^ kb) % 257 ≠ tiledMask 1 n (hexLen ka) % 257 := by
  native_decide

/-- Even-XOR Top2 B=72: residual misses mod 255 and mod 257 (certificate). -/
theorem top2_L1_B72_even_255_257_miss :
    let n := (67 : Nat) ^^^ 127
    let ka := (kappa 72 1 67).toNat
    let kb := (kappa 72 1 127).toNat
    n % 2 = 0 ∧
      (ka ^^^ kb) % 255 ≠ tiledMask 1 n (hexLen ka) % 255 ∧
        (ka ^^^ kb) % 257 ≠ tiledMask 1 n (hexLen ka) % 257 := by
  native_decide

/-! ## Mod-5 birthday-kill hypothesis (L = 1) — refuted

Hypothesis: every L=1 equal-width Top2 pair (leading 4 hex of `κa⊕κb` are
`n‖n`, `n = a⊕b`) has `(κa⊕κb) % 5 ≠ tile % 5`.  Since `5 ∣ 255 = periodMod 1`
that would kill every Top2 survivor.

Algebra (any width `w = 2q + r`, `r < 2`, `q ≥ 2`): Top2 gives
`κa⊕κb = n·257·16^{w−4} + Y`, and `16 ≡ 1`, `257 ≡ 2 (mod 5)`, so a mod-5 hit is
exactly `Y ≡ (q−2)·n + r·⌊n/16⌋ (mod 5)` (`top2_L1_mod_five_need`).  Nothing in
the mix form of κ constrains `Y % 5`: `Y` is the XOR of the low `w−4` hex digits
of the two κ values, and `x % 5` is their hex digit sum mod 5.  Empirically
`(x − tile) % 5` is uniform (≈0.20 per residue on ~130k equal-width pairs and
~5k Top1 pairs, both width parities).

Counterexamples (certified below):
* B=476 `(25,247)`, w=1889: Top2 and mod-5 hit, inside FactHash.py's range
  (`topFact ≤ 999`).  Still no collision: misses mod 255.
* B=2145 `(219,252)`, w=8574 (even width): Top2 and mod-5 hit.
* B=1839 `(15,36)`, w=7355: Top2 and a full `periodMod 1 = 255` hit, under
  Lean's uncapped `topFact = 1598`.  FactHash.py caps at 999! and computes a
  different κ there (unequal widths 4264/4244, so the hit never shows up in
  Python).  Not a collision: misses mod 257.
-/

/-- A residue mismatch modulo any `p` between `κa⊕κb` and the tile rules out
    a same-length, same-width collision. -/
theorem no_collision_of_mod_ne (B L a b p : Nat) (hL : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hne : ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % p ≠
      tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % p) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  intro h
  exact hne (by rw [(digest_collision_iff B L a b hL hw).mp h])

/-- `5 ∣ 255`: a mod-5 miss is a `periodMod 1` miss. -/
theorem mod_255_ne_of_mod_five_ne (x T : Nat) (h : x % 5 ≠ T % 5) :
    x % 255 ≠ T % 255 := by
  omega

theorem sixteen_pow_mod_five : ∀ k, 16 ^ k % 5 = 1
  | 0 => rfl
  | k + 1 => by
    rw [Nat.pow_succ, Nat.mul_mod, sixteen_pow_mod_five k]

/-- Appending one full L=1 tile: `T_{2q+2} = T_{2q}·256 + n`. -/
theorem tiledMask_one_append_two (n q : Nat) (hn : n < 256) :
    tiledMask 1 n (2 * q + 2) = tiledMask 1 n (2 * q) * 256 + n := by
  rw [show 2 * q + 2 = (2 * q + 1) + 1 by omega,
    FactHashLean.XorMod3.tiledMask_succ, FactHashLean.XorMod3.tiledMask_succ]
  have h0 : 2 * q % 2 = 0 := by omega
  have h1 : (2 * q + 1) % 2 = 1 := by omega
  simp only [h0, h1, show 2 * 1 = 2 from rfl]
  simp
  omega

/-- Even width: `T_{2q} ≡ q·n (mod 5)`. -/
theorem tiledMask_one_even_mod_five (n q : Nat) (hn : n < 256) :
    tiledMask 1 n (2 * q) % 5 = (q * n) % 5 := by
  induction q with
  | zero => simp [tiledMask]
  | succ q ih =>
    rw [show 2 * (q + 1) = 2 * q + 2 by omega, tiledMask_one_append_two n q hn,
      show (q + 1) * n = q * n + n from Nat.succ_mul q n]
    omega

/-- Odd width: `T_{2q+1} ≡ q·n + ⌊n/16⌋ (mod 5)`. -/
theorem tiledMask_one_odd_mod_five (n q : Nat) (hn : n < 256) :
    tiledMask 1 n (2 * q + 1) % 5 = (q * n + n / 16) % 5 := by
  have he := tiledMask_one_even_mod_five n q hn
  rw [FactHashLean.XorMod3.tiledMask_succ]
  have h0 : 2 * q % 2 = 0 := by omega
  simp only [h0, show 2 * 1 = 2 from rfl]
  simp
  omega

/-- Top2 high part is `2n (mod 5)`. -/
theorem top2_xor_mod_five (n t Y : Nat) :
    (n * 257 * 16 ^ t + Y) % 5 = (2 * n + Y) % 5 := by
  rw [Nat.add_mod, Nat.mul_mod, sixteen_pow_mod_five]
  omega

/-- Mod-5 period need after Top2 at width `2q + r`. -/
theorem top2_mod_five_need (n q r Y : Nat) (hn : n < 256) (hq : 2 ≤ q) (hr : r < 2) :
    (n * 257 * 16 ^ (2 * q + r - 4) + Y) % 5 = tiledMask 1 n (2 * q + r) % 5 ↔
      Y % 5 = ((q - 2) * n + r * (n / 16)) % 5 := by
  rw [top2_xor_mod_five]
  have hqn : q * n = 2 * n + (q - 2) * n := by
    rw [← Nat.add_mul]; congr 1; omega
  rcases (by omega : r = 0 ∨ r = 1) with rfl | rfl
  · rw [Nat.add_zero, tiledMask_one_even_mod_five n q hn, hqn]
    omega
  · rw [tiledMask_one_odd_mod_five n q hn, hqn]
    omega

/-- **L=1 Top2 collision ⇒ mod-5 tail need.**  With `Y` the XOR of the low
    `w−4` hex digits, a collision forces `Y ≡ (q−2)n + r⌊n/16⌋ (mod 5)`. -/
theorem top2_L1_mod_five_need (B a b q r : Nat) (ha : a < 256) (hb : b < 256)
    (hq : 2 ≤ q) (hr : r < 2)
    (hwa : hexLen (kappa B 1 a).toNat = 2 * q + r)
    (hwb : hexLen (kappa B 1 b).toNat = 2 * q + r)
    (hTop : ((kappa B 1 a).toNat ^^^ (kappa B 1 b).toNat) / 16 ^ (2 * q + r - 4) =
      (a ^^^ b) * 257)
    (hcoll : XorFinite.digest B (1, a) = XorFinite.digest B (1, b)) :
    ((kappa B 1 a).toNat ^^^ (kappa B 1 b).toNat) % 16 ^ (2 * q + r - 4) % 5 =
      ((q - 2) * (a ^^^ b) + r * ((a ^^^ b) / 16)) % 5 := by
  have hn : a ^^^ b < 256 :=
    Nat.xor_lt_two_pow (n := 8) (by simpa using ha) (by simpa using hb)
  have hx := (digest_collision_iff_width B 1 a b (2 * q + r) (by decide) hwa hwb).mp hcoll
  have hsplit := Nat.div_add_mod ((kappa B 1 a).toNat ^^^ (kappa B 1 b).toNat)
    (16 ^ (2 * q + r - 4))
  rw [hTop, Nat.mul_comm (16 ^ (2 * q + r - 4))] at hsplit
  have h5 : ((kappa B 1 a).toNat ^^^ (kappa B 1 b).toNat) % 5 =
      tiledMask 1 (a ^^^ b) (2 * q + r) % 5 := by rw [hx]
  rw [← hsplit] at h5
  exact (top2_mod_five_need (a ^^^ b) q r _ hn hq hr).mp h5

/-- B=476 `(25,247)`: equal width 1889, Top2, mod-5 **hit**, mod-255 miss,
    and both `topFact ≤ 999` (FactHash.py agrees with Lean here). -/
theorem top2_L1_B476_mod5_hit :
    hexLen (kappa 476 1 25).toNat = 1889 ∧
      hexLen (kappa 476 1 247).toNat = 1889 ∧
      ((kappa 476 1 25).toNat ^^^ (kappa 476 1 247).toNat) / 16 ^ (1889 - 4) =
        (25 ^^^ 247) * 257 ∧
      ((kappa 476 1 25).toNat ^^^ (kappa 476 1 247).toNat) % 5 =
        tiledMask 1 (25 ^^^ 247) 1889 % 5 ∧
      ((kappa 476 1 25).toNat ^^^ (kappa 476 1 247).toNat) % 255 ≠
        tiledMask 1 (25 ^^^ 247) 1889 % 255 ∧
      topFact (blockInt 476 1 25) ≤ 999 ∧ topFact (blockInt 476 1 247) ≤ 999 := by
  native_decide

/-- **The mod-5 birthday kill is false** (already at B=476, L=1). -/
theorem not_top2_L1_mod_five_kill :
    ¬ ∀ a b : Nat, a < 256 → b < 256 →
      hexLen (kappa 476 1 a).toNat = hexLen (kappa 476 1 b).toNat →
      ((kappa 476 1 a).toNat ^^^ (kappa 476 1 b).toNat) /
          16 ^ (hexLen (kappa 476 1 a).toNat - 4) = (a ^^^ b) * 257 →
      ((kappa 476 1 a).toNat ^^^ (kappa 476 1 b).toNat) % 5 ≠
        tiledMask 1 (a ^^^ b) (hexLen (kappa 476 1 a).toNat) % 5 := by
  intro h
  obtain ⟨hwa, hwb, htop, hhit, -⟩ := top2_L1_B476_mod5_hit
  exact h 25 247 (by decide) (by decide) (hwa.trans hwb.symm)
    (by rw [hwa]; exact htop) (by rw [hwa]; exact hhit)

theorem no_collision_top2_L1_B476 :
    XorFinite.digest 476 (1, 25) ≠ XorFinite.digest 476 (1, 247) := by
  obtain ⟨hwa, hwb, -, -, h255, -⟩ := top2_L1_B476_mod5_hit
  exact no_collision_of_mod_ne 476 1 25 247 255 (by decide) (hwa.trans hwb.symm)
    (by rw [hwa]; exact h255)

/-- B=2145 `(219,252)`: even width 8574, Top2, mod-5 hit (Lean semantics;
    `topFact = 1826 > 999`).  `n = 39` is odd, so the parity kill applies. -/
theorem top2_L1_B2145_even_mod5_hit :
    hexLen (kappa 2145 1 219).toNat = 8574 ∧
      hexLen (kappa 2145 1 252).toNat = 8574 ∧
      ((kappa 2145 1 219).toNat ^^^ (kappa 2145 1 252).toNat) / 16 ^ (8574 - 4) =
        (219 ^^^ 252) * 257 ∧
      ((kappa 2145 1 219).toNat ^^^ (kappa 2145 1 252).toNat) % 5 =
        tiledMask 1 (219 ^^^ 252) 8574 % 5 := by
  native_decide

/-- B=1839 `(15,36)`: Lean's uncapped `topFact = 1598`, equal width 7355,
    Top2, and a full `periodMod 1 = 255` **hit**; misses mod 257. -/
theorem top2_L1_B1839_period_hit :
    topFact (blockInt 1839 1 15) = 1598 ∧ topFact (blockInt 1839 1 36) = 1598 ∧
      hexLen (kappa 1839 1 15).toNat = 7355 ∧
      hexLen (kappa 1839 1 36).toNat = 7355 ∧
      ((kappa 1839 1 15).toNat ^^^ (kappa 1839 1 36).toNat) / 16 ^ (7355 - 4) =
        (15 ^^^ 36) * 257 ∧
      ((kappa 1839 1 15).toNat ^^^ (kappa 1839 1 36).toNat) % 255 =
        tiledMask 1 (15 ^^^ 36) 7355 % 255 ∧
      ((kappa 1839 1 15).toNat ^^^ (kappa 1839 1 36).toNat) % 257 ≠
        tiledMask 1 (15 ^^^ 36) 7355 % 257 := by
  native_decide

theorem no_collision_top2_L1_B1839 :
    XorFinite.digest 1839 (1, 15) ≠ XorFinite.digest 1839 (1, 36) := by
  obtain ⟨-, -, hwa, hwb, -, -, h257⟩ := top2_L1_B1839_period_hit
  exact no_collision_of_mod_ne 1839 1 15 36 257 (by decide) (hwa.trans hwb.symm)
    (by rw [hwa]; exact h257)

end FactHashLean.XorBirthday

/-
XorTwoBlock — algebraic collision kills after two-block / parity / mod-3.
-/
import FactHashLean.XorFinite
import FactHashLean.XorTile
import FactHashLean.XorMod3

namespace FactHashLean.XorTwoBlock

open FactHashLean.XorFinite FactHashLean.XorTile FactHashLean.XorMod3

/-- Even ⊕ even is even. -/
theorem xor_even_of_even (a b : Nat) (ha : a % 2 = 0) (hb : b % 2 = 0) :
    (a ^^^ b) % 2 = 0 := by
  have ha' : a % 2 = 0 := ha
  have hb' : b % 2 = 0 := hb
  have h := @Nat.xor_mod_two_pow a b 1
  simpa [ha', hb'] using h

/-- If κa, κb are even and the tile is odd, residues mod 2 disagree. -/
theorem kappa_xor_ne_tile_mod_two_of_tile_odd
    (ka kb T : Nat) (ha : ka % 2 = 0) (hb : kb % 2 = 0)
    (hT : T % 2 = 1) :
    (ka ^^^ kb) % 2 ≠ T % 2 := by
  have hx : (ka ^^^ kb) % 2 = 0 := xor_even_of_even ka kb ha hb
  omega

/-- Reusable: disagreeing mod 2 ⇒ no collision (same-L, equal width). -/
theorem no_collision_of_mod_two_ne (B L a b : Nat) (hL : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hne :
      ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % 2 ≠
        tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % 2) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  intro hcoll
  have h := (XorTile.digest_collision_iff B L a b hL hw).mp hcoll
  exact hne (congrArg (· % 2) h)

/-- With evenness hypotheses (from `kappa_even` when L < B). -/
theorem no_collision_of_odd_tile_of_even (B L a b : Nat)
    (hL0 : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (ha : (kappa B L a).toNat % 2 = 0)
    (hb : (kappa B L b).toNat % 2 = 0)
    (hOdd :
      tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % 2 = 1) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) :=
  no_collision_of_mod_two_ne B L a b hL0 hw
    (kappa_xor_ne_tile_mod_two_of_tile_odd
      (kappa B L a).toNat (kappa B L b).toNat
      (tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat))
      ha hb hOdd)

/-- L=2 tile mod 3 from XorMod3; disagreeing mod 3 ⇒ no collision. -/
theorem no_collision_of_mod_three_ne (B L a b : Nat) (hL : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hne :
      ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % 3 ≠
        tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % 3) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  intro hcoll
  have h := (XorTile.digest_collision_iff B L a b hL hw).mp hcoll
  exact hne (congrArg (· % 3) h)

/-- Certified L=2 B=7 survivor: κxor ≡ 0, tile ≡ 2 (mod 3). -/
theorem two_block_B7_mod_three_ne :
    let ka := (kappa 7 2 37159).toNat
    let kb := (kappa 7 2 36838).toNat
    let n := (37159 : Nat) ^^^ 36838
    (ka ^^^ kb) % 3 ≠ tiledMask 2 n (hexLen ka) % 3 := by
  native_decide

theorem no_collision_two_block_B7_mod_three :
    XorFinite.digest 7 (2, 37159) ≠ XorFinite.digest 7 (2, 36838) :=
  no_collision_of_mod_three_ne 7 2 37159 36838 (by decide)
    (by native_decide) two_block_B7_mod_three_ne

theorem two_block_B16_mod_three_ne :
    let ka := (kappa 16 2 47468).toNat
    let kb := (kappa 16 2 48786).toNat
    let n := (47468 : Nat) ^^^ 48786
    (ka ^^^ kb) % 3 ≠ tiledMask 2 n (hexLen ka) % 3 := by
  native_decide

theorem no_collision_two_block_B16_mod_three :
    XorFinite.digest 16 (2, 47468) ≠ XorFinite.digest 16 (2, 48786) :=
  no_collision_of_mod_three_ne 16 2 47468 48786 (by decide)
    (by native_decide) two_block_B16_mod_three_ne

theorem two_block_B31_mod_three_ne :
    let ka := (kappa 31 2 42025).toNat
    let kb := (kappa 31 2 42726).toNat
    let n := (42025 : Nat) ^^^ 42726
    (ka ^^^ kb) % 3 ≠ tiledMask 2 n (hexLen ka) % 3 := by
  native_decide

theorem no_collision_two_block_B31_mod_three :
    XorFinite.digest 31 (2, 42025) ≠ XorFinite.digest 31 (2, 42726) :=
  no_collision_of_mod_three_ne 31 2 42025 42726 (by decide)
    (by native_decide) two_block_B31_mod_three_ne

/-- L=1 B=4: odd-n tile ⇒ parity kill. -/
theorem two_block_L1_B4_tile_odd :
    tiledMask 1 ((50 : Nat) ^^^ 203)
      (hexLen (kappa 4 1 50).toNat) % 2 = 1 := by
  native_decide

theorem two_block_L1_B4_kappa_even :
    (kappa 4 1 50).toNat % 2 = 0 ∧ (kappa 4 1 203).toNat % 2 = 0 := by
  native_decide

theorem no_collision_two_block_L1_B4_parity :
    XorFinite.digest 4 (1, 50) ≠ XorFinite.digest 4 (1, 203) :=
  no_collision_of_odd_tile_of_even 4 1 50 203 (by decide)
    (by native_decide) two_block_L1_B4_kappa_even.1
    two_block_L1_B4_kappa_even.2 two_block_L1_B4_tile_odd

end FactHashLean.XorTwoBlock

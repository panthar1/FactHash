/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.

XorSyndrome — no mask-invariant argument can prove the XOR digest injective.

`xdigest_inj_of_invariant` (XorReduction) proves injectivity from a function f
of the digest that the tiled mask cannot change and that still separates κ.
At B = 2 the messages a = 0x016a and b = 0x8cf8 (both L = 2, κ width 10) have
κ(a) XOR κ(b) equal to the tile of x = 0x324f.  Every such f therefore gives
f(H(a)) = f(H(b)), although H(a) ≠ H(b): they differ only because
x ≠ a XOR b.  So a proof of injectivity must use how the mask depends on the
message, not just that it is a tile.  Concrete facts are checked by `decide`.
-/
import FactHashLean.XorFinite

namespace FactHashLean.XorSyndrome

open FactHashLean.XorFinite

def a : Nat := 0x016a
def b : Nat := 0x8cf8
def x : Nat := 0x324f

theorem kappa_a : kappa 2 2 a = 0x8b50286212 := by decide
theorem kappa_b : kappa 2 2 b = 0xb91f1a2d20 := by decide

theorem width_a : hexLen 0x8b50286212 = 10 := by simp [hexLen, hexLen.go]
theorem width_b : hexLen 0xb91f1a2d20 = 10 := by simp [hexLen, hexLen.go]

/-- κ(a) XOR κ(b) is exactly the width-10 tile of x. -/
theorem kappa_xor_is_tile :
    (kappa 2 2 a).toNat ^^^ (kappa 2 2 b).toNat = tiledMask 2 x 10 := by decide

/-- …but x is not a XOR b. -/
theorem tile_ne : x ≠ a ^^^ b := by decide

theorem toNat_a : (kappa 2 2 a).toNat = 0x8b50286212 := by rw [kappa_a]; rfl
theorem toNat_b : (kappa 2 2 b).toNat = 0xb91f1a2d20 := by rw [kappa_b]; rfl

theorem digest_b : digest 2 (2, b) = tiledMask 2 b 10 ^^^ (kappa 2 2 b).toNat := by
  simp [digest, toNat_b, width_b]

theorem digest_a :
    digest 2 (2, a) = tiledMask 2 a 10 ^^^ (tiledMask 2 x 10 ^^^ (kappa 2 2 b).toNat) := by
  have h : digest 2 (2, a) = tiledMask 2 a 10 ^^^ (kappa 2 2 a).toNat := by
    simp [digest, toNat_a, width_a]
  rw [h, ← kappa_xor_is_tile, Nat.xor_assoc, Nat.xor_self, Nat.xor_zero]

theorem digests_ne : digest 2 (2, a) ≠ digest 2 (2, b) := by
  rw [digest_a, digest_b, toNat_b]; decide

/-- Any function of the digest that ignores width-10 tiles of 2-byte values
gives H(a) and H(b) the same value, so it cannot separate them. -/
theorem invariant_fails {α : Type} (f : Nat → α)
    (hf : ∀ y k, y < 256 ^ 2 → f (tiledMask 2 y 10 ^^^ k) = f k) :
    f (digest 2 (2, a)) = f (digest 2 (2, b)) := by
  rw [digest_a, digest_b, hf a _ (by decide), hf x _ (by decide), hf b _ (by decide)]

end FactHashLean.XorSyndrome

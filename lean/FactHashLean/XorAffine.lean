/-
XorAffine — what κ ≡ 2n + S (mod m+1) can say about κa ⊕ κb.

* XOR is compatible with reduction mod 2^j only.  So `kappa_mod_succ_m` transfers to
  the XOR of two κ only through the 2-adic part 2^j ∥ (m+1).
* For an odd modulus q the residue of x ⊕ y is NOT determined by x mod q, y mod q.
-/
namespace FactHashLean.XorAffine

/-- XOR respects congruence mod 2^j. -/
theorem xor_mod_two_pow_congr (x x' y y' j : Nat)
    (hx : x % 2 ^ j = x' % 2 ^ j) (hy : y % 2 ^ j = y' % 2 ^ j) :
    (x ^^^ y) % 2 ^ j = (x' ^^^ y') % 2 ^ j := by
  rw [Nat.xor_mod_two_pow, Nat.xor_mod_two_pow, hx, hy]

/-- Residue mod `m+1` pins down the residue mod `2^j` whenever `2^j ∣ m+1`. -/
theorem mod_two_pow_of_mod_succ (k r m j : Nat) (hj : 2 ^ j ∣ m + 1)
    (hk : k % (m + 1) = r % (m + 1)) : k % 2 ^ j = r % 2 ^ j := by
  have h1 : k % (m + 1) % 2 ^ j = k % 2 ^ j := Nat.mod_mod_of_dvd k hj
  have h2 : r % (m + 1) % 2 ^ j = r % 2 ^ j := Nat.mod_mod_of_dvd r hj
  rw [← h1, ← h2, hk]

/-- If κ_x ≡ 2x+c and κ_y ≡ 2y+c (mod m+1) and 2^j ∣ m+1, then the low j bits of
    κ_x ⊕ κ_y are those of (2x+c) ⊕ (2y+c).  A tile whose low j bits differ is
    never matched: this is the ENTIRE forced content of the mod-(m+1) law
    for XOR, and it is j = v₂(m+1) ≤ log₂(m+1) bits. -/
theorem xor_low_bits_of_kappa_mod (kx ky x y c m j : Nat) (hj : 2 ^ j ∣ m + 1)
    (hx : kx % (m + 1) = (2 * x + c) % (m + 1))
    (hy : ky % (m + 1) = (2 * y + c) % (m + 1)) :
    (kx ^^^ ky) % 2 ^ j = ((2 * x + c) ^^^ (2 * y + c)) % 2 ^ j :=
  xor_mod_two_pow_congr _ _ _ _ j (mod_two_pow_of_mod_succ _ _ m j hj hx)
    (mod_two_pow_of_mod_succ _ _ m j hj hy)

theorem no_match_of_low_bits_ne (kx ky T x y c m j : Nat) (hj : 2 ^ j ∣ m + 1)
    (hx : kx % (m + 1) = (2 * x + c) % (m + 1))
    (hy : ky % (m + 1) = (2 * y + c) % (m + 1))
    (hne : ((2 * x + c) ^^^ (2 * y + c)) % 2 ^ j ≠ T % 2 ^ j) :
    kx ^^^ ky ≠ T := by
  intro h
  apply hne
  rw [← xor_low_bits_of_kappa_mod kx ky x y c m j hj hx hy, h]

/-- Odd modulus: XOR is NOT determined by residues (so the odd part of m+1 is useless). -/
theorem xor_not_congr_mod_three :
    (1 : Nat) % 3 = 4 % 3 ∧ (1 ^^^ 1 : Nat) % 3 ≠ (4 ^^^ 1 : Nat) % 3 := by
  decide

end FactHashLean.XorAffine

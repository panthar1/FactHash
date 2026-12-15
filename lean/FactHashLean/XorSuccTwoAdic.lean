/-
XorSuccTwoAdic — 2-adic part of m+1 forces low-bit agreement of colliding seeds.

* `loop_dvd_succ`, `kappa_dvd_succ`: for `XorFinite.kappa` itself (every B, L, n₀),
  κ ≡ S_m − 1 + 2n₀ (mod m+1), S_m = 1! + ⋯ + m!, with no condition on the digits.
* `affine_xor_rigid`: if x ≡ C + 2a and y ≡ C + 2b (mod 2^j) and x ⊕ y ≡ a ⊕ b
  (mod 2^j), then a ≡ b (mod 2^j).
* `collision_low_bits_of_succ`: same m, 2^j ∣ m+1, and a tile whose low j bits are
  a ⊕ b (phase 0, j ≤ 8L): a collision forces a ≡ b (mod 2^j).
-/
import FactHashLean.XorFinite
import FactHashLean.XorTile

namespace FactHashLean.XorSuccTwoAdic

open FactHashLean.XorFinite

/-- `fsum m = 1! + 2! + ⋯ + m!`. -/
def fsum : Nat → Nat
  | 0 => 0
  | k + 1 => fsum k + fact (k + 1)

theorem fact_pos' : ∀ n, 0 < fact n
  | 0 => by decide
  | n + 1 => Nat.mul_pos (Nat.succ_pos n) (fact_pos' n)

/-- The κ loop modulo `m+1`: every UniqueVal is `≡ k+2`, so the digits drop out. -/
theorem loop_dvd_succ (m : Nat) : ∀ k rem (acc : Int),
    ((m : Int) + 1) ∣ kappa.loop m k rem acc - (acc * (fact (k + 1) : Int) + (fsum k : Int))
  | 0, rem, acc => ⟨0, by simp [kappa.loop, fact, fsum]⟩
  | k + 1, rem, acc => by
    simp only [kappa.loop]
    obtain ⟨q, hq⟩ := loop_dvd_succ m k (rem - rem / fact (k + 1) * fact (k + 1))
      (acc * (((m : Int) + 1) * ((rem / fact (k + 1) : Nat) : Int) + ((k : Int) + 1) + 1) + 1)
    generalize kappa.loop m k _ _ = X at hq ⊢
    have hf : (fact (k + 1 + 1) : Int) = ((k : Int) + 2) * (fact (k + 1) : Int) := by
      rw [show fact (k + 1 + 1) = (k + 2) * fact (k + 1) from rfl]; push_cast; rfl
    have hs : (fsum (k + 1) : Int) = (fsum k : Int) + (fact (k + 1) : Int) := by
      simp only [fsum]; push_cast; rfl
    rw [hf, hs]
    generalize ((rem / fact (k + 1) : Nat) : Int) = c at hq ⊢
    generalize (fact (k + 1) : Int) = F at hq ⊢
    generalize (fsum k : Int) = S at hq ⊢
    exact ⟨q + acc * c * F, by grind⟩

/-- **κ mod (m+1) is affine in the seed** (every B, L, n₀; no digit condition). -/
theorem kappa_dvd_succ (B L n0 : Nat) :
    ((topFact (blockInt B L n0) : Int) + 1) ∣
      kappa B L n0 - ((fsum (topFact (blockInt B L n0)) : Int) - 1 + 2 * (n0 : Int)) := by
  unfold kappa
  simp only
  generalize topFact (blockInt B L n0) = m
  obtain ⟨q, hq⟩ := loop_dvd_succ m m (blockInt B L n0) (n0 : Int)
  generalize kappa.loop m m _ _ = X at hq ⊢
  have hf : (fact (m + 1) : Int) = ((m : Int) + 1) * (fact m : Int) := by
    simp only [fact]; push_cast; rfl
  rw [hf] at hq
  generalize (fact m : Int) = F at hq ⊢
  generalize (fsum m : Int) = S at hq ⊢
  exact ⟨q + (n0 : Int) * F - 2 * (n0 : Int), by grind⟩

/-- Integer congruence mod `2^j` → Nat residue equality. -/
theorem nat_mod_of_int_dvd (x y j : Nat) (h : ((2 : Int) ^ j) ∣ (x : Int) - (y : Int)) :
    x % 2 ^ j = y % 2 ^ j := by
  obtain ⟨q, hq⟩ := h
  have hx : (x : Int) = (y : Int) + 2 ^ j * q := by omega
  have : ((x % 2 ^ j : Nat) : Int) = ((y % 2 ^ j : Nat) : Int) := by
    push_cast
    rw [hx, Int.add_mul_emod_self_left]
  exact_mod_cast this

/-- **Affine XOR rigidity.**  If x ≡ C + 2a, y ≡ C + 2b and x ⊕ y ≡ a ⊕ b (mod 2^j),
    then a ≡ b (mod 2^j): agreement mod 2^i makes x, y agree mod 2^(i+1), which
    forces a ⊕ b ≡ 0 mod 2^(i+1). -/
theorem affine_xor_rigid (C a b x y j : Nat)
    (hx : x % 2 ^ j = (C + 2 * a) % 2 ^ j) (hy : y % 2 ^ j = (C + 2 * b) % 2 ^ j)
    (hT : (x ^^^ y) % 2 ^ j = (a ^^^ b) % 2 ^ j) : a % 2 ^ j = b % 2 ^ j := by
  suffices key : ∀ i, i ≤ j → a % 2 ^ i = b % 2 ^ i from key j (Nat.le_refl j)
  intro i
  induction i with
  | zero => intro _; simp [Nat.mod_one]
  | succ i ih =>
    intro hi
    have h1 := ih (by omega)
    have hd : 2 ^ (i + 1) ∣ 2 ^ j := Nat.pow_dvd_pow 2 hi
    have h2a : (2 * a) % 2 ^ (i + 1) = (2 * b) % 2 ^ (i + 1) := by
      rw [Nat.pow_succ, Nat.mul_comm (2 ^ i) 2, Nat.mul_mod_mul_left, Nat.mul_mod_mul_left, h1]
    have h2 : (C + 2 * a) % 2 ^ (i + 1) = (C + 2 * b) % 2 ^ (i + 1) := by
      rw [Nat.add_mod, h2a, ← Nat.add_mod]
    have hxy : x % 2 ^ (i + 1) = y % 2 ^ (i + 1) := by
      rw [← Nat.mod_mod_of_dvd x hd, hx, Nat.mod_mod_of_dvd _ hd, h2,
        ← Nat.mod_mod_of_dvd (C + 2 * b) hd, ← hy, Nat.mod_mod_of_dvd y hd]
    have hab : (a % 2 ^ (i + 1)) ^^^ (b % 2 ^ (i + 1)) = 0 := by
      rw [← Nat.xor_mod_two_pow, ← Nat.mod_mod_of_dvd (a ^^^ b) hd, ← hT,
        Nat.mod_mod_of_dvd _ hd, Nat.xor_mod_two_pow, hxy, Nat.xor_self]
    have hc : (a % 2 ^ (i + 1)) ^^^ ((a % 2 ^ (i + 1)) ^^^ (b % 2 ^ (i + 1)))
        = b % 2 ^ (i + 1) := by
      rw [← Nat.xor_assoc, Nat.xor_self, Nat.zero_xor]
    rw [hab, Nat.xor_zero] at hc
    exact hc

/-- κ.toNat mod 2^j is `S_m − 1 + 2n₀` whenever `2^j ∣ m+1` (and κ ≥ 0). -/
theorem kappa_toNat_mod_two_pow (B L n0 j : Nat) (h0 : 0 ≤ kappa B L n0)
    (hj : 2 ^ j ∣ topFact (blockInt B L n0) + 1) (hm : 1 ≤ topFact (blockInt B L n0)) :
    (kappa B L n0).toNat % 2 ^ j
      = (fsum (topFact (blockInt B L n0)) - 1 + 2 * n0) % 2 ^ j := by
  apply nat_mod_of_int_dvd
  have hS : 1 ≤ fsum (topFact (blockInt B L n0)) := by
    obtain ⟨k, hk⟩ : ∃ k, topFact (blockInt B L n0) = k + 1 := ⟨_, (Nat.sub_add_cancel hm).symm⟩
    rw [hk, fsum]; have := fact_pos' (k + 1); omega
  have hdvd := kappa_dvd_succ B L n0
  have hj' : ((2 : Int) ^ j) ∣ ((topFact (blockInt B L n0) : Int) + 1) := by
    exact_mod_cast hj
  have := Int.dvd_trans hj' hdvd
  rw [Int.toNat_of_nonneg h0]
  push_cast [Nat.sub_add_cancel hS, hS]
  exact this

/-- **Collision ⇒ low-bit agreement of seeds** (every B, L).  Two messages of the
    same length with the same m and the same κ width, whose tile's low j bits are
    a ⊕ b (phase 0, j ≤ 8L), collide only if a ≡ b (mod 2^j), for any 2^j ∣ m+1. -/
theorem collision_low_bits_of_succ (B L a b j : Nat) (hL : L ≠ 0)
    (hm : topFact (blockInt B L b) = topFact (blockInt B L a))
    (hm1 : 1 ≤ topFact (blockInt B L a))
    (hj : 2 ^ j ∣ topFact (blockInt B L a) + 1)
    (ha0 : 0 ≤ kappa B L a) (hb0 : 0 ≤ kappa B L b)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hT : tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % 2 ^ j = (a ^^^ b) % 2 ^ j)
    (hcol : XorFinite.digest B (L, a) = XorFinite.digest B (L, b)) :
    a % 2 ^ j = b % 2 ^ j := by
  have hx := (XorTile.digest_collision_iff B L a b hL hw).mp hcol
  have hxa := kappa_toNat_mod_two_pow B L a j ha0 hj hm1
  have hxb := kappa_toNat_mod_two_pow B L b j hb0 (hm ▸ hj) (hm ▸ hm1)
  rw [hm] at hxb
  refine affine_xor_rigid _ a b _ _ j hxa hxb ?_
  rw [hx, hT]

/-! ### Local copies of `XorStructure` facts (κ ≥ 0, m ≥ 1, phase-0 tile), so this
module does not depend on rebuilding `XorStructure`. -/

theorem topFact_go_ge (N : Nat) : ∀ fuel m, m ≤ topFact.go N m fuel
  | 0, m => by simp [topFact.go]
  | fuel + 1, m => by
    simp only [topFact.go]
    split
    · exact Nat.le_of_succ_le (topFact_go_ge N fuel (m + 1))
    · exact Nat.le_refl m

theorem topFact_pos (N : Nat) : 1 ≤ topFact N := topFact_go_ge N N 1

def loopMul (m : Nat) : Nat → Nat → Int
  | 0, _ => 1
  | k + 1, rem =>
    let c := rem / fact (k + 1)
    let u : Int := (m + 1) * c + (k + 1) + 1
    u * loopMul m k (rem - c * fact (k + 1))

def loopAdd (m : Nat) : Nat → Nat → Int
  | 0, _ => 0
  | k + 1, rem =>
    let c := rem / fact (k + 1)
    loopMul m k (rem - c * fact (k + 1)) + loopAdd m k (rem - c * fact (k + 1))

theorem loop_eq (m : Nat) : ∀ n rem (acc : Int),
    kappa.loop m n rem acc = acc * loopMul m n rem + loopAdd m n rem
  | 0, _, acc => by simp [kappa.loop, loopMul, loopAdd]
  | k + 1, rem, acc => by
    simp only [kappa.loop, loopMul, loopAdd]
    rw [loop_eq m k, Int.add_mul, Int.one_mul, Int.mul_assoc, Int.add_assoc]

theorem loopMul_ge (m : Nat) : ∀ n rem, (2 : Int) ^ n ≤ loopMul m n rem
  | 0, _ => by simp [loopMul]
  | k + 1, rem => by
    simp only [loopMul]
    have ih := loopMul_ge m k (rem - rem / fact (k + 1) * fact (k + 1))
    have hc : (0 : Int) ≤ ((m : Int) + 1) * ((rem / fact (k + 1) : Nat) : Int) :=
      Int.mul_nonneg (by omega) (by exact_mod_cast Nat.zero_le _)
    have hp : (0 : Int) ≤ 2 ^ k := Int.pow_nonneg (by decide)
    rw [Int.pow_succ, Int.mul_comm ((2 : Int) ^ k)]
    exact Int.mul_le_mul (by omega) ih hp (by omega)

theorem loopAdd_nonneg (m : Nat) : ∀ n rem, 0 ≤ loopAdd m n rem
  | 0, _ => by simp [loopAdd]
  | k + 1, rem => by
    simp only [loopAdd]
    have h1 := loopMul_ge m k (rem - rem / fact (k + 1) * fact (k + 1))
    have h2 := loopAdd_nonneg m k (rem - rem / fact (k + 1) * fact (k + 1))
    have hp : (0 : Int) ≤ 2 ^ k := Int.pow_nonneg (by decide)
    omega

theorem loopAdd_pos (m : Nat) : ∀ n rem, 0 < n → 1 ≤ loopAdd m n rem
  | 0, _, h => absurd h (by omega)
  | k + 1, rem, _ => by
    simp only [loopAdd]
    have h1 := loopMul_ge m k (rem - rem / fact (k + 1) * fact (k + 1))
    have h2 := loopAdd_nonneg m k (rem - rem / fact (k + 1) * fact (k + 1))
    have hp : (1 : Int) ≤ 2 ^ k := by exact_mod_cast (Nat.one_le_two_pow (n := k))
    omega

theorem two_mul_le_two_pow : ∀ m, 1 ≤ m → 2 * m ≤ 2 ^ m
  | 0, h => absurd h (by omega)
  | 1, _ => by decide
  | k + 2, _ => by
    have := two_mul_le_two_pow (k + 1) (by omega)
    rw [Nat.pow_succ]
    omega

theorem kappa_nonneg (B L n0 : Nat) : 0 ≤ kappa B L n0 := by
  unfold kappa
  simp only
  rw [loop_eq]
  have hm := topFact_pos (blockInt B L n0)
  generalize topFact (blockInt B L n0) = m at hm ⊢
  have hP := loopMul_ge m m (blockInt B L n0)
  have hA := loopAdd_pos m m (blockInt B L n0) (by omega)
  have h2 : (2 * (m : Int)) ≤ (2 : Int) ^ m := by exact_mod_cast two_mul_le_two_pow m hm
  have hnP : (n0 : Int) * (2 * m) ≤ (n0 : Int) * loopMul m m (blockInt B L n0) :=
    Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
  rw [show 2 * (n0 : Int) * m = (n0 : Int) * (2 * m) by rw [Int.mul_comm 2, Int.mul_assoc]]
  omega

open FactHashLean.XorTile in
theorem foldl_step_lt (L n : Nat) {a : Nat} :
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

open FactHashLean.XorTile in
theorem tiledMask_lt (L n w : Nat) : tiledMask L n w < 16 ^ w := by
  rw [tiledMask_eq_foldl]
  have := foldl_step_lt L n (a := 0) (List.range w) 0 (by decide)
  simpa using this

open FactHashLean.XorTile in
theorem foldl_step_shift (L n : Nat) :
    ∀ (l : List Nat) (x : Nat), l.foldl (step L n) x = x * 16 ^ l.length + l.foldl (step L n) 0
  | [], x => by simp
  | i :: l, x => by
    simp only [List.foldl_cons, List.length_cons]
    rw [foldl_step_shift L n l (step L n x i), foldl_step_shift L n l (step L n 0 i)]
    unfold step
    rw [Nat.pow_succ, Nat.zero_mul, Nat.zero_add, Nat.add_mul, Nat.mul_assoc,
      Nat.mul_comm 16 (16 ^ l.length), Nat.add_assoc]

open FactHashLean.XorTile in
theorem tiledMask_succ (L n k : Nat) :
    tiledMask L n (k + 1)
      = tiledMask L n k * 16 + (n / 16 ^ (2 * L - 1 - k % (2 * L))) % 16 := by
  rw [tiledMask_eq_foldl, tiledMask_eq_foldl, List.range_succ, List.foldl_append]
  rfl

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

open FactHashLean.XorTile in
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

open FactHashLean.XorTile in
theorem tiledMask_low (L n w : Nat) (hn : n < 16 ^ (2 * L)) (hw : 2 * L ∣ w)
    (hw2 : 2 * L ≤ w) : tiledMask L n w % 16 ^ (2 * L) = n := by
  obtain ⟨j, rfl⟩ : ∃ j, w = j + 2 * L := ⟨w - 2 * L, by omega⟩
  have hj : 2 * L ∣ j := by
    obtain ⟨c, hc⟩ := hw
    exact ⟨c - 1, by rw [Nat.mul_sub_one]; omega⟩
  rw [tiledMask_eq_foldl, List.range_add, List.foldl_append, foldl_step_shift, List.length_map,
    List.length_range, foldl_step_period L n j hj, ← tiledMask_eq_foldl, ← tiledMask_eq_foldl,
    Nat.mul_add_mod_of_lt (tiledMask_lt _ _ _), tiledMask_prefix L n (2 * L) (Nat.le_refl _),
    Nat.sub_self, Nat.pow_zero, Nat.div_one, Nat.mod_eq_of_lt hn]

/-! ### Phase zero -/

theorem two_fifty_six_pow (L : Nat) : 256 ^ L = 2 ^ (8 * L) := by
  rw [Nat.pow_mul]

/-- **Phase-0 low-bit law** (every B, L ≥ 1).  Same length, same m, same κ width
    w with 2L ∣ w: a collision forces a ≡ b (mod 2^j) for every 2^j ∣ m+1, j ≤ 8L. -/
theorem phase0_collision_low_bits (B L a b j : Nat) (hL : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hm : topFact (blockInt B L b) = topFact (blockInt B L a))
    (hj : 2 ^ j ∣ topFact (blockInt B L a) + 1) (hj8 : j ≤ 8 * L)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hp : 2 * L ∣ hexLen (kappa B L a).toNat) (hp2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hcol : XorFinite.digest B (L, a) = XorFinite.digest B (L, b)) :
    a % 2 ^ j = b % 2 ^ j := by
  have h16 : 16 ^ (2 * L) = 2 ^ (8 * L) := by
    rw [XorTile.sixteen_pow, show 4 * (2 * L) = 8 * L by omega]
  have hn : a ^^^ b < 16 ^ (2 * L) := by
    rw [h16]; rw [two_fifty_six_pow] at ha hb; exact Nat.xor_lt_two_pow ha hb
  have hd : 2 ^ j ∣ 16 ^ (2 * L) := h16 ▸ Nat.pow_dvd_pow 2 hj8
  have hT : tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % 2 ^ j = (a ^^^ b) % 2 ^ j := by
    rw [← Nat.mod_mod_of_dvd _ hd, tiledMask_low L _ _ hn hp hp2]
  exact collision_low_bits_of_succ B L a b j hL hm (topFact_pos _) hj
    (kappa_nonneg B L a) (kappa_nonneg B L b) hw hT hcol

/-- **Complete phase-0 kill when 256^L ∣ m+1** (every B, L ≥ 1): two distinct
    messages of length L with that m and a common κ width that is a multiple of 2L
    never collide. -/
theorem phase0_no_collision_of_succ (B L a b : Nat) (hL : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L) (hab : a ≠ b)
    (hm : topFact (blockInt B L b) = topFact (blockInt B L a))
    (hj : 256 ^ L ∣ topFact (blockInt B L a) + 1)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hp : 2 * L ∣ hexLen (kappa B L a).toNat) (hp2 : 2 * L ≤ hexLen (kappa B L a).toNat) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  intro hcol
  rw [two_fifty_six_pow] at ha hb hj
  have := phase0_collision_low_bits B L a b (8 * L) hL
    (by rw [two_fifty_six_pow]; exact ha) (by rw [two_fifty_six_pow]; exact hb)
    hm hj (Nat.le_refl _) hw hp hp2 hcol
  rw [Nat.mod_eq_of_lt ha, Nat.mod_eq_of_lt hb] at this
  exact hab this

end FactHashLean.XorSuccTwoAdic

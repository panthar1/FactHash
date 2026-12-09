/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.
The coefficient-independent residue of the coupled FactHash output.
-/
import FactHashLean.Basic
import FactHashLean.UniqueVal
import FactHashLean.Mix

namespace FactHashLean

/-- `factSum m = 1! + 2! + ... + m!`. -/
def factSum : Nat → Nat
  | 0 => 0
  | k + 1 => factSum k + fac (k + 1)

/--
`ValidUsAux m k us` says that `us` is the descending UniqueVal suffix
`[U_k, ..., U_1]` for an ambient coefficient-list length `m`.
-/
inductive ValidUsAux (m : Nat) : (k : Nat) → List Nat → Prop
  | nil : ValidUsAux m 0 []
  | cons (k c : Nat) (us : List Nat)
      (hc : c ≤ k + 1) (htail : ValidUsAux m k us) :
      ValidUsAux m (k + 1) (uniqueVal c (k + 1) m :: us)

/--
A canonical nonempty UniqueVal list of length `m`: the top coefficient is
positive, every coefficient `c_k` satisfies `c_k ≤ k`, and the values occur
in descending order `U_m, ..., U_1`.
-/
inductive ValidUs : (m : Nat) → List Nat → Prop
  | top (k c : Nat) (tail : List Nat)
      (hcpos : 1 ≤ c) (hcbound : c ≤ k + 1)
      (htail : ValidUsAux (k + 1) k tail) :
      ValidUs (k + 1) (uniqueVal c (k + 1) (k + 1) :: tail)

theorem validUsAux_length {m k : Nat} {us : List Nat}
    (h : ValidUsAux m k us) : us.length = k := by
  induction h with
  | nil => rfl
  | cons k c us hc htail ih =>
      change us.length + 1 = k + 1
      rw [ih]

theorem validUs_length {m : Nat} {us : List Nat}
    (h : ValidUs m us) : us.length = m := by
  cases h with
  | top k c tail hcpos hcbound htail =>
      change tail.length + 1 = k + 1
      rw [validUsAux_length htail]

theorem validUs_ne_nil {m : Nat} {us : List Nat}
    (h : ValidUs m us) : us ≠ [] := by
  cases h
  simp

theorem uniqueVal_mod_succ_length (c k m : Nat) :
    uniqueVal c k m % (m + 1) = (k + 1) % (m + 1) := by
  have hrew : uniqueVal c k m = (m + 1) * c + (k + 1) := by
    rw [uniqueVal, Nat.add_assoc]
  rw [hrew, Nat.mul_add_mod]

theorem prodUs_pos_of_validUsAux {m k : Nat} {us : List Nat}
    (h : ValidUsAux m k us) : 1 ≤ prodUs us := by
  induction h with
  | nil => exact Nat.le_refl 1
  | cons k c us hc htail ih =>
      have hu : 0 < uniqueVal c (k + 1) m := by
        unfold uniqueVal
        exact Nat.zero_lt_succ _
      exact Nat.succ_le_of_lt (Nat.mul_pos hu (Nat.lt_of_succ_le ih))

/-- The first UniqueVal factor is a multiple of `m+1`. -/
theorem prodUs_mod_succ_m_eq_zero {m : Nat} {us : List Nat}
    (hvalid : ValidUs m us) :
    prodUs us % (m + 1) = 0 := by
  cases hvalid with
  | top k c tail hcpos hcbound htail =>
      have hu :
          uniqueVal c (k + 1) (k + 1) = (k + 2) * (c + 1) := by
        change (k + 2) * c + (k + 2) = (k + 2) * (c + 1)
        exact (Nat.mul_succ (k + 2) c).symm
      change (uniqueVal c (k + 1) (k + 1) * prodUs tail) % (k + 2) = 0
      rw [hu, Nat.mul_assoc, Nat.mul_mod_right]

/-- Modular form of Horner evaluation on a valid descending suffix. -/
theorem mix_mod_of_validUsAux {m k : Nat} {us : List Nat}
    (h : ValidUsAux m k us) (n : Nat) :
    mix n us % (m + 1) =
      (n * fac (k + 1) + factSum k) % (m + 1) := by
  induction h generalizing n with
  | nil =>
      change n % (m + 1) = (n * 1 + 0) % (m + 1)
      simp
  | cons k c us hc htail ih =>
      have hu :
          uniqueVal c (k + 1) m % (m + 1) =
            (k + 2) % (m + 1) :=
        uniqueVal_mod_succ_length c (k + 1) m
      have hn :
          (n * uniqueVal c (k + 1) m) % (m + 1) =
            (n * (k + 2)) % (m + 1) := by
        rw [Nat.mul_mod, hu, ← Nat.mul_mod]
      have hn1 :
          (n * uniqueVal c (k + 1) m + 1) % (m + 1) =
            (n * (k + 2) + 1) % (m + 1) :=
        Nat.add_mod_eq_add_mod_right 1 hn
      have hmul :
          ((n * uniqueVal c (k + 1) m + 1) * fac (k + 1)) % (m + 1) =
            ((n * (k + 2) + 1) * fac (k + 1)) % (m + 1) := by
        calc
          ((n * uniqueVal c (k + 1) m + 1) * fac (k + 1)) % (m + 1)
              = (((n * uniqueVal c (k + 1) m + 1) % (m + 1)) *
                  (fac (k + 1) % (m + 1))) % (m + 1) :=
                    Nat.mul_mod _ _ _
          _ = (((n * (k + 2) + 1) % (m + 1)) *
                  (fac (k + 1) % (m + 1))) % (m + 1) := by rw [hn1]
          _ = ((n * (k + 2) + 1) * fac (k + 1)) % (m + 1) :=
                    (Nat.mul_mod _ _ _).symm
      have hadd :
          ((n * uniqueVal c (k + 1) m + 1) * fac (k + 1) + factSum k) %
              (m + 1) =
            ((n * (k + 2) + 1) * fac (k + 1) + factSum k) %
              (m + 1) :=
        Nat.add_mod_eq_add_mod_right (factSum k) hmul
      have halg :
          (n * (k + 2) + 1) * fac (k + 1) + factSum k =
            n * ((k + 2) * fac (k + 1)) +
              (factSum k + fac (k + 1)) := by
        rw [Nat.add_mul, Nat.one_mul, Nat.mul_assoc]
        ac_rfl
      calc
        mix n (uniqueVal c (k + 1) m :: us) % (m + 1)
            = ((n * uniqueVal c (k + 1) m + 1) * fac (k + 1) +
                factSum k) % (m + 1) := by
                  rw [mix_cons, ih]
        _ = ((n * (k + 2) + 1) * fac (k + 1) + factSum k) %
              (m + 1) := hadd
        _ = (n * fac (k + 2) + factSum (k + 1)) % (m + 1) := by
              change
                ((n * (k + 2) + 1) * fac (k + 1) + factSum k) % (m + 1) =
                  (n * ((k + 2) * fac (k + 1)) +
                    (factSum k + fac (k + 1))) % (m + 1)
              exact congrArg (fun x => x % (m + 1)) halg

/-- The Horner constant has residue `1! + ... + m!`, independent of digits. -/
theorem mixQ_mod_succ_m {m : Nat} {us : List Nat}
    (hvalid : ValidUs m us) :
    mixQ us % (m + 1) = factSum m % (m + 1) := by
  cases hvalid with
  | top k c tail hcpos hcbound htail =>
      change mix 0 (uniqueVal c (k + 1) (k + 1) :: tail) % (k + 2) =
        factSum (k + 1) % (k + 2)
      rw [mix_cons, zero_mul_add_one, mix_mod_of_validUsAux htail 1]
      change (1 * fac (k + 1) + factSum k) % (k + 2) =
        (factSum k + fac (k + 1)) % (k + 2)
      rw [Nat.one_mul, Nat.add_comm]

private theorem prodUs_sub_two_mul_mod {m : Nat} {us : List Nat}
    (hvalid : ValidUs m us) :
    (prodUs us - 2 * m) % (m + 1) = 2 % (m + 1) := by
  cases hvalid with
  | top k c tail hcpos hcbound htail =>
      let r := (c + 1) * prodUs tail
      have htailpos : 1 ≤ prodUs tail := prodUs_pos_of_validUsAux htail
      have hc2 : 2 ≤ c + 1 := Nat.succ_le_succ hcpos
      have hr : 2 ≤ r := by
        change 2 ≤ (c + 1) * prodUs tail
        have := Nat.mul_le_mul hc2 htailpos
        simpa using this
      have hrdecomp : r = (r - 2) + 2 :=
        (AF.sub_add_cancel hr).symm
      have hprod :
          prodUs (uniqueVal c (k + 1) (k + 1) :: tail) =
            (k + 2) * r := by
        change uniqueVal c (k + 1) (k + 1) * prodUs tail =
          (k + 2) * ((c + 1) * prodUs tail)
        have hu :
            uniqueVal c (k + 1) (k + 1) = (k + 2) * (c + 1) := by
          change (k + 2) * c + (k + 2) = (k + 2) * (c + 1)
          exact (Nat.mul_succ (k + 2) c).symm
        rw [hu, Nat.mul_assoc]
      have hsub :
          (k + 2) * r - 2 * (k + 1) =
            (k + 2) * (r - 2) + 2 := by
        calc
          (k + 2) * r - 2 * (k + 1)
              = (k + 2) * ((r - 2) + 2) - 2 * (k + 1) := by
                  rw [← hrdecomp]
          _ = ((k + 2) * (r - 2) + (k + 2) * 2) -
                2 * (k + 1) := by rw [Nat.mul_add]
          _ = (k + 2) * (r - 2) + 2 := by omega
      change
        (prodUs (uniqueVal c (k + 1) (k + 1) :: tail) -
          2 * (k + 1)) % (k + 2) = 2 % (k + 2)
      rw [hprod, hsub]
      exact Nat.mul_add_mod (k + 2) (r - 2) 2

private theorem sub_one_mod_eq_of_mod_eq {x y a : Nat}
    (hx : 1 ≤ x) (hy : 1 ≤ y) (hmod : x % a = y % a) :
    (x - 1) % a = (y - 1) % a := by
  have hmodInt :
      (Int.ofNat x) % (Int.ofNat a) =
        (Int.ofNat y) % (Int.ofNat a) := by
    have hcast := congrArg Int.ofNat hmod
    calc
      Int.ofNat x % Int.ofNat a = Int.ofNat (x % a) :=
        (Int.natCast_emod x a).symm
      _ = Int.ofNat (y % a) := hcast
      _ = Int.ofNat y % Int.ofNat a := Int.natCast_emod y a
  have hsubInt :
      (Int.ofNat x - 1) % (Int.ofNat a) =
        (Int.ofNat y - 1) % (Int.ofNat a) :=
    (Int.emod_sub_cancel_right 1).2 hmodInt
  apply Int.ofNat.inj
  calc
    Int.ofNat ((x - 1) % a)
        = Int.ofNat (x - 1) % Int.ofNat a := Int.natCast_emod (x - 1) a
    _ = (Int.ofNat x - 1) % Int.ofNat a :=
      congrArg (fun z : Int => z % Int.ofNat a) (Int.ofNat_sub hx)
    _ = (Int.ofNat y - 1) % Int.ofNat a := hsubInt
    _ = Int.ofNat (y - 1) % Int.ofNat a :=
      congrArg (fun z : Int => z % Int.ofNat a) (Int.ofNat_sub hy).symm
    _ = Int.ofNat ((y - 1) % a) := (Int.natCast_emod (y - 1) a).symm

theorem factSum_pos (k : Nat) : 1 ≤ factSum (k + 1) := by
  change 1 ≤ factSum k + fac (k + 1)
  exact Nat.le_trans (one_le_fac (k + 1))
    (Nat.le_add_left (fac (k + 1)) (factSum k))

/--
**Theorem 1 (residue of the coupled output).**

For every canonical UniqueVal list of length `m`,
`κ ≡ 2n + S_m - 1 (mod m+1)`.
-/
theorem kappa_mod_succ_m {m n : Nat} {us : List Nat}
    (hvalid : ValidUs m us) :
    kappaFull n us % (m + 1) =
      (2 * n + factSum m - 1) % (m + 1) := by
  have hA := prodUs_sub_two_mul_mod hvalid
  have hQ := mixQ_mod_succ_m hvalid
  have hnA :
      (n * (prodUs us - 2 * m)) % (m + 1) =
        (n * 2) % (m + 1) := by
    rw [Nat.mul_mod, hA, ← Nat.mul_mod]
  have hbefore :
      (kappaNat n us + mixQ us) % (m + 1) =
        (2 * n + factSum m) % (m + 1) := by
    have hlen : us.length = m := validUs_length hvalid
    calc
      (kappaNat n us + mixQ us) % (m + 1)
          = ((n * (prodUs us - 2 * m)) % (m + 1) +
              mixQ us % (m + 1)) % (m + 1) := by
                rw [kappaNat, hlen, Nat.add_mod]
      _ = ((n * 2) % (m + 1) + factSum m % (m + 1)) %
            (m + 1) := by rw [hnA, hQ]
      _ = (n * 2 + factSum m) % (m + 1) :=
            (Nat.add_mod _ _ _).symm
      _ = (2 * n + factSum m) % (m + 1) := by rw [Nat.mul_comm n 2]
  have hqpos : 1 ≤ mixQ us := by
    exact mixQ_pos_of_ne_nil (validUs_ne_nil hvalid)
  have hx : 1 ≤ kappaNat n us + mixQ us :=
    Nat.le_trans hqpos (Nat.le_add_left (mixQ us) (kappaNat n us))
  have hy : 1 ≤ 2 * n + factSum m := by
    cases hvalid with
    | top k c tail hcpos hcbound htail =>
        exact Nat.le_trans (factSum_pos k)
          (Nat.le_add_left (factSum (k + 1)) (2 * n))
  have hsub := sub_one_mod_eq_of_mod_eq hx hy hbefore
  change (kappaNat n us + mixQ us - 1) % (m + 1) =
    (2 * n + factSum m - 1) % (m + 1)
  exact hsub

/--
**Theorem 11 (digit-blindness).**  Immediate from `kappa_mod_succ_m`:
for fixed seed `n`, the residue `κ mod (m+1)` is independent of the
factoradic digits.
-/
theorem kappa_mod_succ_m_independent_of_digits
    {m n : Nat} {us₁ us₂ : List Nat}
    (h₁ : ValidUs m us₁) (h₂ : ValidUs m us₂) :
    kappaFull n us₁ % (m + 1) = kappaFull n us₂ % (m + 1) := by
  rw [kappa_mod_succ_m h₁, kappa_mod_succ_m h₂]

private theorem reduced_modulus_dvd_of_dvd_two_mul
    {a : Nat} {z : Int} (ha : 0 < a)
    (h : (Int.ofNat a) ∣ 2 * z) :
    Int.ofNat (a / Nat.gcd 2 a) ∣ z := by
  have habs : a ∣ 2 * z.natAbs := by
    have := Int.ofNat_dvd_left.mp h
    simpa [Int.natAbs_mul] using this
  have hgpos : 0 < Nat.gcd 2 a := Nat.gcd_pos_of_pos_right 2 ha
  have hgle : Nat.gcd 2 a ≤ 2 :=
    Nat.le_of_dvd (by decide : 0 < 2) (Nat.gcd_dvd_left 2 a)
  have hgcases : Nat.gcd 2 a = 1 ∨ Nat.gcd 2 a = 2 := by
    omega
  cases hgcases with
  | inl hg =>
      have hcop : Nat.Coprime a 2 := by
        rw [Nat.coprime_iff_gcd_eq_one, Nat.gcd_comm, hg]
      have hadvd : a ∣ z.natAbs := by
        apply hcop.dvd_of_dvd_mul_right
        rwa [Nat.mul_comm]
      simpa [hg] using Int.ofNat_dvd_left.mpr hadvd
  | inr hg =>
      have htwo : 2 ∣ a := by
        rw [← hg]
        exact Nat.gcd_dvd_right 2 a
      have hfactor : 2 * (a / 2) = a := Nat.mul_div_cancel' htwo
      have hscaled : 2 * (a / 2) ∣ 2 * z.natAbs := by
        rwa [hfactor]
      have hadvd : a / 2 ∣ z.natAbs :=
        Nat.dvd_of_mul_dvd_mul_left (by decide : 0 < 2) hscaled
      simpa [hg] using Int.ofNat_dvd_left.mpr hadvd

/--
If two valid length-`m` fibres collide, their seeds differ by a multiple of
`(m+1)/gcd(2,m+1)`.
-/
theorem same_m_collision_seed_spacing
    {m n₁ n₂ : Nat} {us₁ us₂ : List Nat}
    (hvalid₁ : ValidUs m us₁) (hvalid₂ : ValidUs m us₂)
    (hκ : kappaFull n₁ us₁ = kappaFull n₂ us₂) :
    Int.ofNat ((m + 1) / Nat.gcd 2 (m + 1)) ∣
      Int.ofNat n₁ - Int.ofNat n₂ := by
  have hres :
      (2 * n₁ + factSum m - 1) % (m + 1) =
        (2 * n₂ + factSum m - 1) % (m + 1) := by
    calc
      (2 * n₁ + factSum m - 1) % (m + 1)
          = kappaFull n₁ us₁ % (m + 1) :=
              (kappa_mod_succ_m hvalid₁).symm
      _ = kappaFull n₂ us₂ % (m + 1) := by rw [hκ]
      _ = (2 * n₂ + factSum m - 1) % (m + 1) :=
              kappa_mod_succ_m hvalid₂
  have hsum₁ : 1 ≤ 2 * n₁ + factSum m := by
    cases hvalid₁ with
    | top k c tail hcpos hcbound htail =>
        exact Nat.le_trans (factSum_pos k)
          (Nat.le_add_left (factSum (k + 1)) (2 * n₁))
  have hsum₂ : 1 ≤ 2 * n₂ + factSum m := by
    cases hvalid₂ with
    | top k c tail hcpos hcbound htail =>
        exact Nat.le_trans (factSum_pos k)
          (Nat.le_add_left (factSum (k + 1)) (2 * n₂))
  have hsubInt :
      (Int.ofNat (2 * n₁ + factSum m) - 1) % Int.ofNat (m + 1) =
        (Int.ofNat (2 * n₂ + factSum m) - 1) % Int.ofNat (m + 1) := by
    have hcast := congrArg Int.ofNat hres
    calc
      (Int.ofNat (2 * n₁ + factSum m) - 1) % Int.ofNat (m + 1)
          = Int.ofNat (2 * n₁ + factSum m - 1) %
              Int.ofNat (m + 1) :=
            congrArg (fun z : Int => z % Int.ofNat (m + 1))
              (Int.ofNat_sub hsum₁).symm
      _ = Int.ofNat ((2 * n₁ + factSum m - 1) % (m + 1)) :=
            (Int.natCast_emod _ _).symm
      _ = Int.ofNat ((2 * n₂ + factSum m - 1) % (m + 1)) := hcast
      _ = Int.ofNat (2 * n₂ + factSum m - 1) %
              Int.ofNat (m + 1) := Int.natCast_emod _ _
      _ = (Int.ofNat (2 * n₂ + factSum m) - 1) %
              Int.ofNat (m + 1) :=
            congrArg (fun z : Int => z % Int.ofNat (m + 1))
              (Int.ofNat_sub hsum₂)
  have hsumInt :
      Int.ofNat (2 * n₁ + factSum m) % Int.ofNat (m + 1) =
        Int.ofNat (2 * n₂ + factSum m) % Int.ofNat (m + 1) :=
    (Int.emod_sub_cancel_right 1).1 hsubInt
  have htwice :
      (2 * Int.ofNat n₁) % Int.ofNat (m + 1) =
        (2 * Int.ofNat n₂) % Int.ofNat (m + 1) := by
    have hcast₁ :
        Int.ofNat (2 * n₁ + factSum m) =
          2 * Int.ofNat n₁ + Int.ofNat (factSum m) := by
      rfl
    have hcast₂ :
        Int.ofNat (2 * n₂ + factSum m) =
          2 * Int.ofNat n₂ + Int.ofNat (factSum m) := by
      rfl
    have hsumInt' :
        (2 * Int.ofNat n₁ + Int.ofNat (factSum m)) %
              Int.ofNat (m + 1) =
          (2 * Int.ofNat n₂ + Int.ofNat (factSum m)) %
              Int.ofNat (m + 1) := by
      rw [← hcast₁, ← hcast₂]
      exact hsumInt
    exact (Int.emod_add_cancel_right (Int.ofNat (factSum m))).1 hsumInt'
  have hdvd :
      Int.ofNat (m + 1) ∣
        2 * (Int.ofNat n₁ - Int.ofNat n₂) := by
    have hz :
        (2 * Int.ofNat n₁ - 2 * Int.ofNat n₂) %
            Int.ofNat (m + 1) = 0 :=
      Int.emod_eq_emod_iff_emod_sub_eq_zero.mp htwice
    have hraw := Int.dvd_of_emod_eq_zero hz
    have heq :
        2 * Int.ofNat n₁ - 2 * Int.ofNat n₂ =
          2 * (Int.ofNat n₁ - Int.ofNat n₂) := by
      omega
    rw [← heq]
    exact hraw
  exact reduced_modulus_dvd_of_dvd_two_mul
    (a := m + 1) (z := Int.ofNat n₁ - Int.ofNat n₂)
    (Nat.succ_pos m) hdvd

end FactHashLean

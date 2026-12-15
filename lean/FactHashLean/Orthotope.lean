/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.
Local chamber geometry: leading-digit edge nondegeneracy (special case of
Theorem 12 / face geometry of Theorem 13 from proofs/injectivity-attempt.md).

Limitation: the full orthotope-edge statement (increase an arbitrary
coefficient `c_j` by 1) is awkward against the inductive `ValidUs` /
`ValidUsAux` spine, which exposes the leading factor first.  This module
formalizes the clean leading-digit case `j = m`, where `Q` is unchanged and
`Δκ = n · (m+1) · P_< > 0` for `n ≥ 1`.  That already gives strict increase
along every top-digit face edge; it does **not** claim full injectivity.
-/
import FactHashLean.KappaCongruence

namespace FactHashLean

/-- Horner `Q` ignores the leading UniqueVal factor (`0 · U_m + 1 = 1`). -/
theorem mixQ_cons_eq_mix_one (u : Nat) (us : List Nat) :
    mixQ (u :: us) = mix 1 us := by
  change mix (0 * u + 1) us = mix 1 us
  rw [zero_mul_add_one]

theorem mixQ_cons_independent_of_head (u u' : Nat) (us : List Nat) :
    mixQ (u :: us) = mixQ (u' :: us) := by
  rw [mixQ_cons_eq_mix_one, mixQ_cons_eq_mix_one]

/-- Raising a coefficient by one raises UniqueVal by `a + 1`. -/
theorem uniqueVal_succ_coeff (c k a : Nat) :
    uniqueVal (c + 1) k a = uniqueVal c k a + (a + 1) := by
  change (a + 1) * (c + 1) + k + 1 = (a + 1) * c + k + 1 + (a + 1)
  rw [Nat.mul_succ]
  ac_rfl

/-- Canonical lists always satisfy the fibre gap `P > 2m`. -/
theorem prodUs_gt_two_mul_length_of_validUs {m : Nat} {us : List Nat}
    (hvalid : ValidUs m us) :
    2 * m < prodUs us := by
  cases hvalid with
  | top k c tail hcpos hcbound htail =>
      have hu :
          uniqueVal c (k + 1) (k + 1) = (k + 2) * (c + 1) := by
        change (k + 2) * c + (k + 2) = (k + 2) * (c + 1)
        exact (Nat.mul_succ (k + 2) c).symm
      have htailpos : 1 ≤ prodUs tail := prodUs_pos_of_validUsAux htail
      have hc2 : 2 ≤ c + 1 := Nat.succ_le_succ hcpos
      change 2 * (k + 1) <
        uniqueVal c (k + 1) (k + 1) * prodUs tail
      rw [hu]
      have hmul : (k + 2) * 2 ≤ (k + 2) * ((c + 1) * prodUs tail) :=
        Nat.mul_le_mul_left (k + 2)
          (Nat.mul_le_mul hc2 htailpos)
      have hleft : 2 * (k + 1) < (k + 2) * 2 := by omega
      have hrew : (k + 2) * ((c + 1) * prodUs tail) =
          (k + 2) * (c + 1) * prodUs tail := by
        rw [← Nat.mul_assoc]
      calc
        2 * (k + 1) < (k + 2) * 2 := hleft
        _ ≤ (k + 2) * ((c + 1) * prodUs tail) := hmul
        _ = (k + 2) * (c + 1) * prodUs tail := hrew

private theorem kappaFull_add_one
    (n : Nat) (us : List Nat) (hq : 1 ≤ mixQ us) :
    kappaFull n us + 1 = kappaNat n us + mixQ us :=
  AF.sub_add_cancel
    (Nat.le_trans hq (Nat.le_add_left (mixQ us) (kappaNat n us)))

/--
**Theorem 12 (leading-digit edge / Theorem 13 face edge).**

If two valid UniqueVal lists of length `m = k+1` differ only by increasing
the leading coefficient `c_m` by one, and the seed satisfies `n ≥ 1`, then
`kappaFull` strictly increases.  Equivalently
`Δκ = n · (m+1) · P_< > 0` with `Q` unchanged.
-/
theorem kappaFull_strict_mono_leading_digit
    {k n c : Nat} {tail : List Nat}
    (hcpos : 1 ≤ c)
    (hcbound' : c + 1 ≤ k + 1)
    (htail : ValidUsAux (k + 1) k tail)
    (hn : 1 ≤ n) :
    kappaFull n (uniqueVal c (k + 1) (k + 1) :: tail) <
      kappaFull n (uniqueVal (c + 1) (k + 1) (k + 1) :: tail) := by
  let us := uniqueVal c (k + 1) (k + 1) :: tail
  let us' := uniqueVal (c + 1) (k + 1) (k + 1) :: tail
  have hcbound : c ≤ k + 1 := Nat.le_of_succ_le hcbound'
  have hvalid : ValidUs (k + 1) us :=
    ValidUs.top k c tail hcpos hcbound htail
  have hvalid' : ValidUs (k + 1) us' :=
    ValidUs.top k (c + 1) tail (Nat.le_trans hcpos (Nat.le_succ c))
      hcbound' htail
  have hQ : mixQ us = mixQ us' :=
    mixQ_cons_independent_of_head _ _ _
  have hU :
      uniqueVal (c + 1) (k + 1) (k + 1) =
        uniqueVal c (k + 1) (k + 1) + (k + 2) := by
    have := uniqueVal_succ_coeff c (k + 1) (k + 1)
    -- `a + 1 = k + 2`
    simpa using this
  have hP :
      prodUs us' = prodUs us + (k + 2) * prodUs tail := by
    change
      uniqueVal (c + 1) (k + 1) (k + 1) * prodUs tail =
        uniqueVal c (k + 1) (k + 1) * prodUs tail +
          (k + 2) * prodUs tail
    rw [hU, Nat.add_mul]
  have hlen : us.length = k + 1 := validUs_length hvalid
  have hlen' : us'.length = k + 1 := validUs_length hvalid'
  have hgap : 2 * (k + 1) < prodUs us :=
    prodUs_gt_two_mul_length_of_validUs hvalid
  have hq : 1 ≤ mixQ us :=
    mixQ_pos_of_ne_nil (validUs_ne_nil hvalid)
  have hq' : 1 ≤ mixQ us' := by rw [← hQ]; exact hq
  have hsum := kappaFull_add_one n us hq
  have hsum' := kappaFull_add_one n us' hq'
  have hκ :
      kappaNat n us = n * (prodUs us - 2 * (k + 1)) := by
    change n * (prodUs us - 2 * us.length) =
      n * (prodUs us - 2 * (k + 1))
    rw [hlen]
  have hκ' :
      kappaNat n us' = n * (prodUs us' - 2 * (k + 1)) := by
    change n * (prodUs us' - 2 * us'.length) =
      n * (prodUs us' - 2 * (k + 1))
    rw [hlen']
  have hge : 2 * (k + 1) ≤ prodUs us := Nat.le_of_lt hgap
  have hPsub :
      prodUs us' - 2 * (k + 1) =
        prodUs us - 2 * (k + 1) + (k + 2) * prodUs tail := by
    have hswap :
        prodUs us + (k + 2) * prodUs tail - 2 * (k + 1) =
          prodUs us - 2 * (k + 1) + (k + 2) * prodUs tail :=
      (AF.sub_add_eq (n := prodUs us) (k := 2 * (k + 1))
        (m := (k + 2) * prodUs tail) hge).symm
    calc
      prodUs us' - 2 * (k + 1)
          = prodUs us + (k + 2) * prodUs tail - 2 * (k + 1) := by
              rw [hP]
      _ = prodUs us - 2 * (k + 1) + (k + 2) * prodUs tail := hswap
  have hΔ :
      kappaFull n us' + 1 =
        kappaFull n us + 1 + n * ((k + 2) * prodUs tail) := by
    calc
      kappaFull n us' + 1
          = kappaNat n us' + mixQ us' := hsum'
      _ = n * (prodUs us' - 2 * (k + 1)) + mixQ us' := by rw [hκ']
      _ = n * (prodUs us - 2 * (k + 1) + (k + 2) * prodUs tail) +
            mixQ us := by rw [hPsub, hQ]
      _ = n * (prodUs us - 2 * (k + 1)) +
            n * ((k + 2) * prodUs tail) + mixQ us := by
              rw [Nat.mul_add]
      _ = n * (prodUs us - 2 * (k + 1)) + mixQ us +
            n * ((k + 2) * prodUs tail) := by ac_rfl
      _ = kappaNat n us + mixQ us +
            n * ((k + 2) * prodUs tail) := by rw [← hκ]
      _ = kappaFull n us + 1 + n * ((k + 2) * prodUs tail) := by
            rw [← hsum]
  have htailpos : 1 ≤ prodUs tail := prodUs_pos_of_validUsAux htail
  have hstep : 1 ≤ n * ((k + 2) * prodUs tail) := by
    have hm1 : 1 ≤ k + 2 := Nat.succ_le_succ (Nat.zero_le (k + 1))
    exact Nat.mul_le_mul hn (Nat.mul_le_mul hm1 htailpos)
  have hlt : kappaFull n us + 1 < kappaFull n us' + 1 := by
    rw [hΔ]
    exact Nat.lt_add_of_pos_right (Nat.lt_of_succ_le hstep)
  exact Nat.lt_of_add_lt_add_right hlt

/-- Same conclusion packaged from a `ValidUs` hypothesis on the smaller
leading coefficient (still the leading-digit special case only). -/
theorem kappaFull_strict_mono_of_leading_succ
    {k n c : Nat} {tail : List Nat}
    (hcpos : 1 ≤ c)
    (hcbound' : c + 1 ≤ k + 1)
    (htail : ValidUsAux (k + 1) k tail)
    (hn : 1 ≤ n)
    (_hvalid : ValidUs (k + 1) (uniqueVal c (k + 1) (k + 1) :: tail)) :
    kappaFull n (uniqueVal c (k + 1) (k + 1) :: tail) <
      kappaFull n (uniqueVal (c + 1) (k + 1) (k + 1) :: tail) :=
  kappaFull_strict_mono_leading_digit hcpos hcbound' htail hn

/-!
### Same-`Q` product/seed monotonicity (same-tail / equal-below-first-diff)

If two fibres share `Q` and the larger seed has the strictly larger product,
then `kappaFull` cannot collide.  On C8 at fixed length, identical lower
factoradic digits force exactly this: the first top-down differing coefficient
belongs to the larger `N` (hence larger seed), and if nothing below that
index differs then every UniqueVal factor agrees except one strictly larger
`U_j`, so `P` is larger on the larger seed and `Q` is unchanged when `j = m`
(and more generally when the Horner tail below the first difference agrees).

This rules out the whole same-tail family — including every lift of a
top-digit face pair — without needing the narrow-strip form of Corollary 5.
-/

/--
If `Q` agrees and the larger seed has product at least as large, then
`kappaFull` is strictly larger.  Same-tail C8 pairs (fixed `L`) fall under
this: larger `N` forces larger seed and larger leading `U_m`, hence larger
`P`, with `Q` unchanged.
-/
theorem kappaFull_lt_of_same_mixQ_prod_le_seed_lt
    {m n n' : Nat} {us us' : List Nat}
    (hm : 1 ≤ m)
    (hlen : us.length = m)
    (hlen' : us'.length = m)
    (hQ : mixQ us = mixQ us')
    (hP : prodUs us' ≤ prodUs us)
    (hn : n' < n)
    (hgap' : 2 * m < prodUs us') :
    kappaFull n' us' < kappaFull n us := by
  have hne' : us' ≠ [] := by
    intro hnil
    have : us'.length = 0 := by simp [hnil]
    omega
  have hq : 1 ≤ mixQ us' := mixQ_pos_of_ne_nil hne'
  have hqU : 1 ≤ mixQ us := by
    rw [hQ]
    exact hq
  have hge' : 2 * m ≤ prodUs us' := Nat.le_of_lt hgap'
  have hge : 2 * m ≤ prodUs us := Nat.le_trans hge' hP
  have hsum := kappaFull_add_one n us hqU
  have hsum' := kappaFull_add_one n' us' hq
  let A := prodUs us - 2 * m
  let A' := prodUs us' - 2 * m
  have hA'pos : 0 < A' := Nat.sub_pos_of_lt hgap'
  have hAle : A' ≤ A := Nat.sub_le_sub_right hP (2 * m)
  have hn1 : n' ≤ n - 1 := Nat.le_pred_of_lt hn
  have hnpos : 1 ≤ n := Nat.succ_le_of_lt (Nat.lt_of_le_of_lt (Nat.zero_le n') hn)
  have haff : n' * A' < n * A := by
    have h1 : n' * A' ≤ (n - 1) * A' := Nat.mul_le_mul_right A' hn1
    have h2 : (n - 1) * A' < n * A' := by
      have hadd : (n - 1) * A' + A' = n * A' := by
        calc
          (n - 1) * A' + A'
              = (n - 1) * A' + 1 * A' := by rw [Nat.one_mul]
          _ = (n - 1 + 1) * A' := by rw [← Nat.add_mul]
          _ = n * A' := by rw [Nat.sub_add_cancel hnpos]
      exact Nat.lt_of_lt_of_eq (Nat.lt_add_of_pos_right hA'pos) hadd
    have h3 : n * A' ≤ n * A := Nat.mul_le_mul_left n hAle
    exact Nat.lt_of_le_of_lt h1 (Nat.lt_of_lt_of_le h2 h3)
  have hκ : kappaNat n us = n * A := by
    change n * (prodUs us - 2 * us.length) = n * A
    rw [hlen]
  have hκ' : kappaNat n' us' = n' * A' := by
    change n' * (prodUs us' - 2 * us'.length) = n' * A'
    rw [hlen']
  have hlt_sum : kappaFull n' us' + 1 < kappaFull n us + 1 := by
    rw [hsum', hsum, hκ', hκ, hQ]
    exact Nat.add_lt_add_right haff (mixQ us')
  exact Nat.lt_of_add_lt_add_right hlt_sum

theorem kappaFull_same_Q_no_collision_of_seed_lt
    {m n n' : Nat} {us us' : List Nat}
    (hm : 1 ≤ m)
    (hlen : us.length = m)
    (hlen' : us'.length = m)
    (hQ : mixQ us = mixQ us')
    (hP : prodUs us' ≤ prodUs us)
    (hn : n' < n)
    (hgap' : 2 * m < prodUs us') :
    kappaFull n' us' ≠ kappaFull n us :=
  Nat.ne_of_lt
    (kappaFull_lt_of_same_mixQ_prod_le_seed_lt
      hm hlen hlen' hQ hP hn hgap')

end FactHashLean

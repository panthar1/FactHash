/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.
Horner mix, fibre injectivity, per-fibre preimage bound.

Proved: on a fixed fibre with P > 2m and Q ≥ 1, at most one n₀ maps to a
given κ.  Consequence: |κ⁻¹(h)| ≤ (# fibres).
Not proved: cross-fibre injectivity.
-/
import FactHashLean.NatLemmas

namespace FactHashLean

def mix (n0 : Nat) (us : List Nat) : Nat :=
  us.foldl (fun m u => m * u + 1) n0

def prodUs : List Nat → Nat
  | [] => 1
  | u :: us => u * prodUs us

def mixQ (us : List Nat) : Nat := mix 0 us

theorem mix_cons (n0 u : Nat) (us : List Nat) :
    mix n0 (u :: us) = mix (n0 * u + 1) us := rfl

theorem zero_mul_add_one (u : Nat) : 0 * u + 1 = 1 := by
  rw [Nat.zero_mul, Nat.zero_add]

theorem mix_eq (n0 : Nat) (us : List Nat) :
    mix n0 us = n0 * prodUs us + mixQ us := by
  induction us generalizing n0 with
  | nil =>
      change n0 = n0 * 1 + 0
      rw [Nat.mul_one, Nat.add_zero]
  | cons u us ih =>
      rw [mix_cons, ih]
      have hq : mixQ (u :: us) = prodUs us + mixQ us := by
        change mix (0 * u + 1) us = prodUs us + mix 0 us
        rw [zero_mul_add_one, ih 1, Nat.one_mul]
        rfl
      have hdistrib : (n0 * u + 1) * prodUs us =
          n0 * u * prodUs us + prodUs us := by
        rw [AF.add_mul, Nat.one_mul]
      have hassoc : n0 * u * prodUs us = n0 * (u * prodUs us) :=
        AF.mul_assoc n0 u (prodUs us)
      have hprod : prodUs (u :: us) = u * prodUs us := rfl
      rw [hdistrib, hassoc, hq, hprod]
      exact Nat.add_assoc _ _ _

/-- Affine part `n · (P − 2m)`. -/
def kappaNat (n0 : Nat) (us : List Nat) : Nat :=
  n0 * (prodUs us - 2 * us.length)

/-- Full FactHash keystream on a fibre: κ = n₀(P−2m)+(Q−1). -/
def kappaFull (n0 : Nat) (us : List Nat) : Nat :=
  kappaNat n0 us + mixQ us - 1

theorem prodUs_ge_two_pow (us : List Nat) (h : ∀ u ∈ us, 2 ≤ u) :
    2 ^ us.length ≤ prodUs us := by
  induction us with
  | nil => exact Nat.le_refl 1
  | cons u us ih =>
      have hu : 2 ≤ u := h u List.mem_cons_self
      have hus : ∀ v ∈ us, 2 ≤ v := fun v hv =>
        h v (List.mem_cons_of_mem u hv)
      have ih' := ih hus
      calc
        2 ^ (u :: us).length = 2 ^ (us.length + 1) := rfl
        _ = 2 ^ us.length * 2 := Nat.pow_succ 2 us.length
        _ = 2 * 2 ^ us.length := Nat.mul_comm _ _
        _ ≤ u * prodUs us := Nat.mul_le_mul hu ih'
        _ = prodUs (u :: us) := rfl

theorem succ_lt_two_mul (n : Nat) (hn : 2 ≤ n) : n + 1 < 2 * n := by
  have hlt : 1 < n := Nat.lt_of_succ_le hn
  have : n + 1 < n + n := Nat.add_lt_add_left hlt n
  rw [← Nat.two_mul] at this
  exact this

theorem two_pow_gt_two_mul (m : Nat) (hm : 3 ≤ m) : 2 * m < 2 ^ m := by
  match m with
  | 0 => exact absurd hm (by decide : ¬3 ≤ 0)
  | 1 => exact absurd hm (by decide : ¬3 ≤ 1)
  | 2 => exact absurd hm (by decide : ¬3 ≤ 2)
  | 3 => exact (by decide : 2 * 3 < 2 ^ 3)
  | 4 => exact (by decide : 2 * 4 < 2 ^ 4)
  | m + 5 =>
      have ih : 2 * (m + 4) < 2 ^ (m + 4) :=
        two_pow_gt_two_mul (m + 4) (Nat.le_add_left 3 (m + 1))
      have hlen : 2 ≤ m + 4 := Nat.le_add_left 2 (m + 2)
      have step1 : 2 * (m + 5) < 2 * (2 * (m + 4)) :=
        Nat.mul_lt_mul_of_pos_left (succ_lt_two_mul (m + 4) hlen)
          (Nat.zero_lt_succ 1)
      have step2 : 2 * (2 * (m + 4)) ≤ 2 * 2 ^ (m + 4) :=
        Nat.mul_le_mul_left 2 (Nat.le_of_lt ih)
      have hlt : 2 * (m + 5) < 2 * 2 ^ (m + 4) :=
        Nat.lt_of_lt_of_le step1 step2
      have rew : 2 * 2 ^ (m + 4) = 2 ^ (m + 5) := by
        rw [Nat.mul_comm, ← Nat.pow_succ]
      exact Eq.subst rew hlt

theorem kappaNat_inj_of_gap
    (us : List Nat)
    (hgap : 2 * us.length < prodUs us)
    {n1 n2 : Nat}
    (h : kappaNat n1 us = kappaNat n2 us) :
    n1 = n2 := by
  have hpos : 0 < prodUs us - 2 * us.length := AF.sub_pos_of_lt hgap
  exact Nat.eq_of_mul_eq_mul_right hpos h

theorem kappaNat_inj
    (us : List Nat)
    (hlen : 3 ≤ us.length)
    (hu : ∀ u ∈ us, 2 ≤ u)
    {n1 n2 : Nat}
    (h : kappaNat n1 us = kappaNat n2 us) :
    n1 = n2 := by
  have hP : 2 ^ us.length ≤ prodUs us := prodUs_ge_two_pow us hu
  have hgt : 2 * us.length < 2 ^ us.length := two_pow_gt_two_mul us.length hlen
  exact kappaNat_inj_of_gap us (Nat.lt_of_lt_of_le hgt hP) h

/-- Horner from a positive seed stays positive. -/
theorem mix_ge_seed (n0 : Nat) (us : List Nat) (hn : 1 ≤ n0) :
    1 ≤ mix n0 us := by
  induction us generalizing n0 with
  | nil => exact hn
  | cons u us ih =>
      have : 1 ≤ n0 * u + 1 := Nat.le_add_left 1 (n0 * u)
      exact ih (n0 * u + 1) this

/-- Nonempty UniqueVal list ⇒ Q = mixQ ≥ 1 (Horner starts at 0·u+1 = 1). -/
theorem mixQ_pos_of_ne_nil {us : List Nat} (hne : us ≠ []) : 1 ≤ mixQ us := by
  match us with
  | [] => exact (hne rfl).elim
  | u :: us =>
      change 1 ≤ mix (0 * u + 1) us
      rw [zero_mul_add_one]
      exact mix_ge_seed 1 us (Nat.le_refl 1)

/-- **At most one `n₀` per fibre for a given keystream value.**

    On a fixed UniqueVal list `us` with `P > 2m` and `Q ≥ 1`, if
    `κ(n₁,us) = κ(n₂,us) = target`, then `n₁ = n₂`.

    Consequence: each fibre contributes at most one preimage, so
    `|κ⁻¹(h)| ≤ (# of distinct fibres)`. Full cross-fibre injectivity:
    see `CStarInjectivity` / `proofs/injectivity-attempt.md`. -/
theorem atMostOne_n0_per_fibre
    (us : List Nat)
    (hgap : 2 * us.length < prodUs us)
    (hq : 1 ≤ mixQ us)
    (target : Nat)
    {n1 n2 : Nat}
    (h1 : kappaFull n1 us = target)
    (h2 : kappaFull n2 us = target) :
    n1 = n2 := by
  have heq : kappaFull n1 us = kappaFull n2 us := h1.trans h2.symm
  have hsum1 : 1 ≤ kappaNat n1 us + mixQ us :=
    Nat.le_trans hq (Nat.le_add_left (mixQ us) (kappaNat n1 us))
  have hsum2 : 1 ≤ kappaNat n2 us + mixQ us :=
    Nat.le_trans hq (Nat.le_add_left (mixQ us) (kappaNat n2 us))
  have e1 : kappaFull n1 us + 1 = kappaNat n1 us + mixQ us :=
    AF.sub_add_cancel hsum1
  have e2 : kappaFull n2 us + 1 = kappaNat n2 us + mixQ us :=
    AF.sub_add_cancel hsum2
  have sumEq : kappaNat n1 us + mixQ us = kappaNat n2 us + mixQ us := by
    rw [← e1, ← e2, heq]
  have hκ : kappaNat n1 us = kappaNat n2 us := AF.add_right_cancel sumEq
  exact kappaNat_inj_of_gap us hgap hκ

/-- Same fibre + equal `kappaFull` ⇒ equal seeds. -/
theorem kappaFull_inj_on_fibre
    (us : List Nat)
    (hgap : 2 * us.length < prodUs us)
    (hq : 1 ≤ mixQ us)
    {n1 n2 : Nat}
    (h : kappaFull n1 us = kappaFull n2 us) :
    n1 = n2 :=
  atMostOne_n0_per_fibre us hgap hq (kappaFull n1 us) rfl h.symm

/-- On a fibre with gap and \(Q\ge 1\), seed \(n_0\ge 1\) gives \(\kappa\ge 1\).
    (Code uses signed negative seeds only for the \(m=0\) branch, outside this
    model.) -/
theorem kappaFull_ge_one_of_pos_seed
    (us : List Nat)
    (hgap : 2 * us.length < prodUs us)
    (hq : 1 ≤ mixQ us)
    {n0 : Nat} (hn : 1 ≤ n0) :
    1 ≤ kappaFull n0 us := by
  have hP : 0 < prodUs us - 2 * us.length := AF.sub_pos_of_lt hgap
  have hκ : 0 < kappaNat n0 us := Nat.mul_pos (Nat.lt_of_succ_le hn) hP
  have hsum : 1 ≤ kappaNat n0 us + mixQ us :=
    Nat.le_trans hq (Nat.le_add_left (mixQ us) (kappaNat n0 us))
  -- kappaFull + 1 = kappaNat + mixQ ≥ 1 + something positive in practice;
  -- from hsum: kappaFull = sum - 1 ≥ 0, strengthen using hκ
  have : kappaFull n0 us + 1 = kappaNat n0 us + mixQ us := AF.sub_add_cancel hsum
  have hge : 1 + 1 ≤ kappaNat n0 us + mixQ us :=
    Nat.add_le_add (Nat.succ_le_of_lt hκ) hq
  have : 1 ≤ kappaFull n0 us := by
    have h2 : 2 ≤ kappaFull n0 us + 1 := by
      rw [this]; exact hge
    exact Nat.le_of_succ_le_succ h2
  exact this

end FactHashLean

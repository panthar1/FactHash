/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.
Asymptotic digest length: three copies of an 8B-bit block.

A full-length seed is shorter than 2^(8B). For a chamber
m! ≤ (B+1)·2^(8B), the bound m^m ≤ 4^m·m! turns m·log₂ m into
another 8B plus a lower-order term, and (m+3)^m contributes the third.
Past an explicit block size the envelope is at most 24B + 8B/t bits.
-/
import FactHashLean.Mix
import FactHashLean.UniqueVal

namespace FactHashLean

theorem log2_zero : Nat.log2 0 = 0 := by
  rw [Nat.log2_def, ite_eq_right (by decide : ¬ 2 ≤ 0)]

theorem log2_one : Nat.log2 1 = 0 := by
  rw [Nat.log2_def, ite_eq_right (by decide : ¬ 2 ≤ 1)]

theorem two_pow_pos (n : Nat) : 0 < 2 ^ n :=
  Nat.lt_of_lt_of_le (by decide : 0 < 1) Nat.one_le_two_pow

theorem log2_two_pow (k : Nat) : Nat.log2 (2 ^ k) = k := by
  induction k with
  | zero =>
      rw [Nat.pow_zero, log2_one]
  | succ k ih =>
      have hle : 2 ≤ 2 ^ (k + 1) := by
        calc
          2 = 2 * 1 := by omega
          _ ≤ 2 * 2 ^ k := Nat.mul_le_mul_left 2 Nat.one_le_two_pow
          _ = 2 ^ (k + 1) := by rw [← Nat.pow_succ']
      rw [Nat.log2_def, ite_eq_left hle]
      have hdiv : 2 ^ (k + 1) / 2 = 2 ^ k := by
        rw [Nat.pow_succ, Nat.mul_div_left (2 ^ k) (by decide : 0 < 2)]
      rw [hdiv, ih]

/-- `n < 2^(log₂ n + 1)`. -/
theorem lt_two_pow_log2_succ (n : Nat) : n < 2 ^ (Nat.log2 n + 1) := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases h2 : 2 ≤ n
    · rw [Nat.log2_def, ite_eq_left h2]
      have hlt : n / 2 < n := Nat.log2_terminates n h2
      have ih' := ih (n / 2) hlt
      have hmod : n % 2 < 2 := Nat.mod_lt n (by decide)
      have hn : n = n / 2 * 2 + n % 2 := (Nat.div_add_mod' n 2).symm
      have hle : n ≤ 2 * (n / 2) + 1 := by
        rw [hn, Nat.mul_comm]
        omega
      have hstrict : 2 * (n / 2) + 1 < 2 * (n / 2 + 1) := by omega
      have hsum : n / 2 + 1 ≤ 2 ^ (Nat.log2 (n / 2) + 1) := Nat.succ_le_of_lt ih'
      have hmul : 2 * (n / 2 + 1) ≤ 2 * 2 ^ (Nat.log2 (n / 2) + 1) :=
        Nat.mul_le_mul_left 2 hsum
      have : n < 2 * 2 ^ (Nat.log2 (n / 2) + 1) := by omega
      rw [← Nat.pow_succ'] at this
      have hexp : Nat.log2 (n / 2) + 1 + 1 = Nat.log2 (n / 2) + 1 + 1 := rfl
      simpa [Nat.add_assoc] using this
    · have hn : n < 2 := by omega
      cases n with
      | zero =>
          rw [log2_zero]
          decide
      | succ n =>
          cases n with
          | zero =>
              rw [log2_one]
              decide
          | succ n =>
              omega

theorem two_pow_log2_le (n : Nat) (hn : 0 < n) : 2 ^ Nat.log2 n ≤ n := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases h2 : 2 ≤ n
    · rw [Nat.log2_def, ite_eq_left h2]
      have hlt : n / 2 < n := Nat.log2_terminates n h2
      have hpos : 0 < n / 2 := by omega
      have ih' := ih (n / 2) hlt hpos
      rw [Nat.pow_succ, Nat.mul_comm]
      have h1 : 2 * 2 ^ Nat.log2 (n / 2) ≤ 2 * (n / 2) := Nat.mul_le_mul_left 2 ih'
      have h2le : 2 * (n / 2) ≤ n := by
        rw [Nat.mul_comm]
        exact Nat.div_mul_le_self n 2
      exact Nat.le_trans h1 h2le
    · have hn1 : n = 1 := by omega
      rw [hn1, log2_one, Nat.pow_zero]
      exact Nat.le_refl _

theorem le_log2_of_pow_le {k n : Nat} (h : 2 ^ k ≤ n) : k ≤ Nat.log2 n := by
  by_cases hk : k ≤ Nat.log2 n
  · exact hk
  · have hlt : Nat.log2 n + 1 ≤ k := by omega
    have hpow : 2 ^ (Nat.log2 n + 1) ≤ 2 ^ k := Nat.pow_le_pow_right (by decide) hlt
    have : n < 2 ^ k := Nat.lt_of_lt_of_le (lt_two_pow_log2_succ n) hpow
    omega

theorem log2_le_log2 {a b : Nat} (h : a ≤ b) : Nat.log2 a ≤ Nat.log2 b := by
  by_cases ha : a = 0
  · rw [ha, log2_zero]
    exact Nat.zero_le _
  · exact le_log2_of_pow_le (Nat.le_trans (two_pow_log2_le a (Nat.pos_of_ne_zero ha)) h)

/-- Sharp floor: `n < 2^(k+1)` implies `log₂ n ≤ k`. -/
theorem log2_le_of_lt_two_pow_succ (n k : Nat) (h : n < 2 ^ (k + 1)) :
    Nat.log2 n ≤ k := by
  by_cases hk : Nat.log2 n ≤ k
  · exact hk
  · have hge : k + 1 ≤ Nat.log2 n := by omega
    have hpow : 2 ^ (k + 1) ≤ 2 ^ Nat.log2 n := Nat.pow_le_pow_right (by decide) hge
    by_cases hn : n = 0
    · rw [hn, log2_zero] at hge
      omega
    · have : 2 ^ (k + 1) ≤ n := Nat.le_trans hpow (two_pow_log2_le n (Nat.pos_of_ne_zero hn))
      omega

theorem log2_le_of_lt_pow (n k : Nat) (h : n < 2 ^ k) : Nat.log2 n ≤ k := by
  cases k with
  | zero =>
      have : n = 0 := by omega
      rw [this, log2_zero]
      exact Nat.le_refl _
  | succ k =>
      exact Nat.le_succ_of_le (log2_le_of_lt_two_pow_succ n k h)

theorem log2_mul_le (a b : Nat) :
    Nat.log2 (a * b) ≤ Nat.log2 a + Nat.log2 b + 1 := by
  have hab : a * b < 2 ^ (Nat.log2 a + 1) * 2 ^ (Nat.log2 b + 1) :=
    Nat.mul_lt_mul_of_lt_of_lt (lt_two_pow_log2_succ a) (lt_two_pow_log2_succ b)
  have hexp : 2 ^ (Nat.log2 a + 1) * 2 ^ (Nat.log2 b + 1) =
      2 ^ (Nat.log2 a + Nat.log2 b + 2) := by
    rw [← Nat.pow_add]
    congr 1
    omega
  rw [hexp] at hab
  exact log2_le_of_lt_two_pow_succ (a * b) (Nat.log2 a + Nat.log2 b + 1) hab

theorem log2_pow_le (a k : Nat) :
    Nat.log2 (a ^ k) ≤ k * (Nat.log2 a + 1) := by
  cases k with
  | zero =>
      rw [Nat.pow_zero, log2_one]
      omega
  | succ k =>
      have hlt : a ^ (k + 1) < (2 ^ (Nat.log2 a + 1)) ^ (k + 1) :=
        Nat.pow_lt_pow_left (lt_two_pow_log2_succ a) (by omega)
      rw [← Nat.pow_mul] at hlt
      have hexp : (Nat.log2 a + 1) * (k + 1) = (k + 1) * (Nat.log2 a + 1) := Nat.mul_comm _ _
      rw [hexp] at hlt
      exact log2_le_of_lt_pow _ _ hlt

theorem log2_pow_ge (a k : Nat) (ha : 0 < a) :
    k * Nat.log2 a ≤ Nat.log2 (a ^ k) := by
  have hbase := two_pow_log2_le a ha
  have hpow : (2 ^ Nat.log2 a) ^ k ≤ a ^ k := Nat.pow_le_pow_left hbase k
  rw [← Nat.pow_mul, Nat.mul_comm] at hpow
  exact le_log2_of_pow_le hpow


def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

theorem fact_succ (n : Nat) : fact (n + 1) = (n + 1) * fact n := rfl

def binom : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n + 1, k + 1 => binom n k + binom n (k + 1)

def sumTo : Nat → (Nat → Nat) → Nat
  | 0, f => f 0
  | n + 1, f => sumTo n f + f (n + 1)

theorem sumTo_mul (n c : Nat) (f : Nat → Nat) :
    c * sumTo n f = sumTo n (fun k => c * f k) := by
  induction n with
  | zero => simp [sumTo]
  | succ n ih => simp only [sumTo, Nat.mul_add, ih]

theorem sumTo_add (n : Nat) (f g : Nat → Nat) :
    sumTo n (fun k => f k + g k) = sumTo n f + sumTo n g := by
  induction n with
  | zero => simp [sumTo]
  | succ n ih =>
      simp only [sumTo, ih]
      ac_rfl

theorem sumTo_shift (n : Nat) (f : Nat → Nat) :
    sumTo (n + 1) (fun k => if k = 0 then 0 else f (k - 1)) = sumTo n f := by
  induction n with
  | zero => simp [sumTo]
  | succ n ih =>
      rw [sumTo, ih, sumTo]
      simp

theorem binom_gt (n k : Nat) (h : n < k) : binom n k = 0 := by
  induction n generalizing k with
  | zero =>
      cases k with
      | zero => omega
      | succ k => rfl
  | succ n ih =>
      cases k with
      | zero => omega
      | succ k =>
          simp only [binom]
          rw [ih k (by omega), ih (k + 1) (by omega)]

theorem binom_self (n : Nat) : binom n n = 1 := by
  induction n with
  | zero => rfl
  | succ n ih =>
      rw [show binom (n + 1) (n + 1) = binom n n + binom n (n + 1) from rfl]
      rw [ih, binom_gt n (n + 1) (by omega)]

theorem sumTo_tail (n : Nat) (f : Nat → Nat) :
    sumTo (n + 1) f = f 0 + sumTo n (fun k => f (k + 1)) := by
  induction n with
  | zero => simp [sumTo]
  | succ n ih =>
      rw [sumTo, ih, sumTo]
      ac_rfl

theorem sumTo_congr {n : Nat} {f g : Nat → Nat} (h : ∀ k, k ≤ n → f k = g k) :
    sumTo n f = sumTo n g := by
  induction n with
  | zero => simp [sumTo, h 0 (Nat.le_refl _)]
  | succ n ih =>
      rw [sumTo, sumTo, ih (fun k hk => h k (Nat.le_trans hk (Nat.le_succ n))),
        h (n + 1) (Nat.le_refl _)]

def term (n x y k : Nat) : Nat := binom n k * x ^ (n - k) * y ^ k

theorem binom_theorem (x y n : Nat) :
    sumTo n (term n x y) = (x + y) ^ n := by
  induction n with
  | zero => simp [sumTo, term, binom]
  | succ n ih =>
      have hsplit : ∀ k, 1 ≤ k → k ≤ n →
          term (n + 1) x y k = y * term n x y (k - 1) + x * term n x y k := by
        intro k hk hn
        have hexp : n + 1 - k = n - (k - 1) := by omega
        have hexp2 : n + 1 - k = (n - k) + 1 := by omega
        have hk1 : k = (k - 1) + 1 := by omega
        have hpascal : binom (n + 1) k = binom n (k - 1) + binom n k := by
          rw [hk1]; rfl
        unfold term
        rw [hpascal, Nat.add_mul, Nat.add_mul]
        have hy : y ^ k = y * y ^ (k - 1) := by
          calc
            y ^ k = y ^ ((k - 1) + 1) := by rw [← hk1]
            _ = y ^ (k - 1) * y := by rw [Nat.pow_succ]
            _ = y * y ^ (k - 1) := by rw [Nat.mul_comm]
        have hx : x ^ (n + 1 - k) = x * x ^ (n - k) := by
          rw [hexp2, Nat.pow_succ, Nat.mul_comm]
        have h1 : binom n (k - 1) * x ^ (n + 1 - k) * y ^ k =
            y * (binom n (k - 1) * x ^ (n - (k - 1)) * y ^ (k - 1)) := by
          rw [hexp, hy]
          ac_rfl
        have h2 : binom n k * x ^ (n + 1 - k) * y ^ k =
            x * (binom n k * x ^ (n - k) * y ^ k) := by
          rw [hx]
          ac_rfl
        rw [h1, h2]
      rw [sumTo]
      have hlast : term (n + 1) x y (n + 1) = y ^ (n + 1) := by
        unfold term
        rw [binom_self, Nat.sub_self, Nat.pow_zero]
        simp
      have hhead : term (n + 1) x y 0 = x ^ (n + 1) := by
        unfold term
        simp only [binom, Nat.pow_zero, Nat.one_mul, Nat.mul_one]
        have : n + 1 - 0 = n + 1 := by omega
        rw [this]
      by_cases hn0 : n = 0
      · subst hn0
        simp [sumTo, hhead, hlast, Nat.pow_one]
      · have hpos : 1 ≤ n := Nat.pos_of_ne_zero hn0
        have hn1 : (n - 1) + 1 = n := by omega
        have hrec := sumTo_tail (n - 1) (term (n + 1) x y)
        rw [hn1] at hrec
        have hfun : sumTo (n - 1) (fun k => term (n + 1) x y (k + 1)) =
            sumTo (n - 1) (fun k => y * term n x y k + x * term n x y (k + 1)) := by
          refine sumTo_congr ?_
          intro k hk
          have hle : k + 1 ≤ n := by omega
          have hge : 1 ≤ k + 1 := by omega
          have hs := hsplit (k + 1) hge hle
          have hsub : (k + 1) - 1 = k := by omega
          rw [hsub] at hs
          exact hs
        rw [hrec, hhead, hfun, sumTo_add, ← sumTo_mul, ← sumTo_mul]
        have hSn : sumTo n (term n x y) = sumTo (n - 1) (term n x y) + term n x y n := by
          have h := sumTo.eq_def ((n - 1) + 1) (term n x y)
          -- definitional via hn1
          rw [← hn1]
          rfl
        have hS0 : sumTo n (term n x y) =
            term n x y 0 + sumTo (n - 1) (fun k => term n x y (k + 1)) := by
          have h := sumTo_tail (n - 1) (term n x y)
          rw [hn1] at h
          exact h
        have hf0 : term n x y 0 = x ^ n := by
          unfold term
          simp only [binom, Nat.pow_zero, Nat.one_mul, Nat.mul_one]
          have : n - 0 = n := by omega
          rw [this]
        have hfn : term n x y n = y ^ n := by
          unfold term
          rw [binom_self, Nat.sub_self, Nat.pow_zero]
          simp
        rw [hlast]
        -- goal is a sum of four pieces equal to (x+y)^(n+1)
        have hyS : y * sumTo (n - 1) (term n x y) + y ^ (n + 1) = y * (x + y) ^ n := by
          have hyy : y * y ^ n = y ^ (n + 1) := by rw [Nat.pow_succ, Nat.mul_comm]
          calc
            y * sumTo (n - 1) (term n x y) + y ^ (n + 1)
                = y * sumTo (n - 1) (term n x y) + y * y ^ n := by rw [← hyy]
            _ = y * (sumTo (n - 1) (term n x y) + y ^ n) := by rw [← Nat.mul_add]
            _ = y * (sumTo (n - 1) (term n x y) + term n x y n) := by rw [← hfn]
            _ = y * sumTo n (term n x y) := by rw [← hSn]
            _ = y * (x + y) ^ n := by rw [ih]
        have hxT : x * sumTo (n - 1) (fun k => term n x y (k + 1)) + x ^ (n + 1) =
            x * (x + y) ^ n := by
          have hxx : x * x ^ n = x ^ (n + 1) := by rw [← Nat.pow_succ']
          calc
            x * sumTo (n - 1) (fun k => term n x y (k + 1)) + x ^ (n + 1)
                = x * sumTo (n - 1) (fun k => term n x y (k + 1)) + x * x ^ n := by rw [← hxx]
            _ = x * (sumTo (n - 1) (fun k => term n x y (k + 1)) + x ^ n) := by
                  rw [← Nat.mul_add]
            _ = x * (sumTo (n - 1) (fun k => term n x y (k + 1)) + term n x y 0) := by
                  rw [← hf0]
            _ = x * (term n x y 0 + sumTo (n - 1) (fun k => term n x y (k + 1))) := by
                  rw [Nat.add_comm]
            _ = x * sumTo n (term n x y) := by rw [← hS0]
            _ = x * (x + y) ^ n := by rw [ih]
        have hpack :
            x ^ (n + 1) +
                (y * sumTo (n - 1) (term n x y) +
                  x * sumTo (n - 1) (fun k => term n x y (k + 1))) +
              y ^ (n + 1) =
            (y * sumTo (n - 1) (term n x y) + y ^ (n + 1)) +
              (x * sumTo (n - 1) (fun k => term n x y (k + 1)) + x ^ (n + 1)) := by
          ac_rfl
        rw [hpack, hyS, hxT, ← Nat.add_mul, Nat.add_comm y x, ← Nat.pow_succ']

theorem binom_mul_succ (n k : Nat) :
    (k + 1) * binom (n + 1) (k + 1) = (n + 1) * binom n k := by
  induction n generalizing k with
  | zero =>
      cases k <;> grind [binom]
  | succ n ih =>
      cases k <;> grind [binom]

theorem fact_ge_pow (k : Nat) : 2 ^ k ≤ fact (k + 1) := by
  induction k with
  | zero => decide
  | succ k ih =>
      calc
        2 ^ (k + 1) = 2 * 2 ^ k := by rw [Nat.pow_succ']
        _ ≤ (k + 2) * fact (k + 1) := Nat.mul_le_mul (by omega) ih
        _ = fact (k + 2) := rfl

theorem binom_fact_le (n k : Nat) : binom n k * fact k ≤ n ^ k := by
  induction k generalizing n with
  | zero => simp [binom, fact, Nat.pow_zero]
  | succ k ih =>
      cases n with
      | zero => simp [binom, fact]
      | succ n =>
          have hstep := binom_mul_succ n k
          calc
            binom (n + 1) (k + 1) * fact (k + 1)
                = binom (n + 1) (k + 1) * ((k + 1) * fact k) := rfl
            _ = (k + 1) * binom (n + 1) (k + 1) * fact k := by ac_rfl
            _ = (n + 1) * binom n k * fact k := by rw [hstep]
            _ = (n + 1) * (binom n k * fact k) := by ac_rfl
            _ ≤ (n + 1) * n ^ k := Nat.mul_le_mul_left _ (ih n)
            _ ≤ (n + 1) * (n + 1) ^ k :=
                  Nat.mul_le_mul_left _ (Nat.pow_le_pow_left (Nat.le_succ n) k)
            _ = (n + 1) ^ (k + 1) := by rw [← Nat.pow_succ']

theorem two_mul_div_pow (a n : Nat) : 2 * (a / 2 ^ (n + 1)) ≤ a / 2 ^ n := by
  have hpos : 0 < 2 ^ n := Nat.two_pow_pos n
  apply (Nat.le_div_iff_mul_le hpos).2
  calc
    2 * (a / 2 ^ (n + 1)) * 2 ^ n = a / 2 ^ (n + 1) * (2 * 2 ^ n) := by ac_rfl
    _ = a / 2 ^ (n + 1) * 2 ^ (n + 1) := by rw [← Nat.pow_succ']
    _ ≤ a := Nat.div_mul_le_self _ _

def geosum (a n : Nat) : Nat :=
  match n with
  | 0 => 0
  | n + 1 => geosum a n + a / 2 ^ n

theorem geosum_step (a n : Nat) : geosum a (n + 1) + a / 2 ^ n ≤ 2 * a := by
  induction n with
  | zero =>
      simp [geosum, Nat.pow_zero]
      omega
  | succ n ih =>
      have htwo := two_mul_div_pow a n
      calc
        geosum a (n + 2) + a / 2 ^ (n + 1)
            = geosum a (n + 1) + a / 2 ^ (n + 1) + a / 2 ^ (n + 1) := by
              rw [geosum, Nat.add_assoc]
        _ = geosum a (n + 1) + 2 * (a / 2 ^ (n + 1)) := by rw [Nat.two_mul, Nat.add_assoc]
        _ ≤ geosum a (n + 1) + a / 2 ^ n := Nat.add_le_add_left htwo _
        _ ≤ 2 * a := ih

theorem geosum_le (a n : Nat) : geosum a n ≤ 2 * a := by
  cases n with
  | zero => simp [geosum]
  | succ n =>
      exact Nat.le_trans (Nat.le_add_right _ _) (geosum_step a n)

theorem geosum_sumTo (a n : Nat) :
    geosum a (n + 1) = sumTo n (fun k => a / 2 ^ k) := by
  induction n with
  | zero => simp [geosum, sumTo, Nat.pow_zero]
  | succ n ih =>
      rw [geosum, sumTo, ih]

theorem sumTo_le {n : Nat} {f g : Nat → Nat} (h : ∀ k, k ≤ n → f k ≤ g k) :
    sumTo n f ≤ sumTo n g := by
  induction n with
  | zero => simp [sumTo, h 0 (Nat.le_refl _)]
  | succ n ih =>
      rw [sumTo, sumTo]
      exact Nat.add_le_add (ih fun k hk => h k (Nat.le_trans hk (Nat.le_succ n)))
        (h (n + 1) (Nat.le_refl _))

theorem succ_pow_le_four (m : Nat) : (m + 1) ^ m ≤ 4 * m ^ m := by
  by_cases hm0 : m = 0
  · subst hm0
    decide
  · have hm : 1 ≤ m := Nat.pos_of_ne_zero hm0
    have hpow := binom_theorem m 1 m
    have hone : ∀ k, (1 : Nat) ^ k = 1 := fun k => Nat.one_pow k
    have hsum : sumTo m (fun k => binom m k * m ^ (m - k)) = (m + 1) ^ m := by
      have hcong : sumTo m (term m m 1) = sumTo m (fun k => binom m k * m ^ (m - k)) := by
        refine sumTo_congr ?_
        intro k hk
        unfold term
        rw [hone k, Nat.mul_one]
      rw [← hcong, hpow]
    let T : Nat → Nat := fun k => binom m k * m ^ (m - k)
    have hT0 : T 0 = m ^ m := by
      simp [T, binom]
    have hTk : ∀ k, 1 ≤ k → k ≤ m → T k * 2 ^ (k - 1) ≤ m ^ m := by
      intro k hk1 hkm
      have hfact : 2 ^ (k - 1) ≤ fact k := by
        have h := fact_ge_pow (k - 1)
        simpa [show k - 1 + 1 = k by omega] using h
      have hbin := binom_fact_le m k
      have hmul : T k * fact k ≤ m ^ k * m ^ (m - k) := by
        simp only [T]
        calc
          binom m k * m ^ (m - k) * fact k = binom m k * fact k * m ^ (m - k) := by ac_rfl
          _ ≤ m ^ k * m ^ (m - k) := Nat.mul_le_mul_right _ hbin
      have hpowm : m ^ k * m ^ (m - k) = m ^ m := by
        rw [← Nat.pow_add]
        have : k + (m - k) = m := by omega
        rw [this]
      have : T k * 2 ^ (k - 1) ≤ T k * fact k := Nat.mul_le_mul_left _ hfact
      exact Nat.le_trans this (Nat.le_trans hmul (Nat.le_of_eq hpowm))
    have hn1 : (m - 1) + 1 = m := by omega
    have htail := sumTo_tail (m - 1) T
    rw [hn1] at htail
    have hdiv : ∀ k, k ≤ m - 1 → T (k + 1) ≤ m ^ m / 2 ^ k := by
      intro k hk
      have h1 : 1 ≤ k + 1 := by omega
      have h2 : k + 1 ≤ m := by omega
      have hmul := hTk (k + 1) h1 h2
      have hexp : (k + 1) - 1 = k := by omega
      rw [hexp] at hmul
      exact (Nat.le_div_iff_mul_le (Nat.two_pow_pos k)).2 hmul
    have htailLe : sumTo (m - 1) (fun k => T (k + 1)) ≤ 2 * m ^ m := by
      have hle := sumTo_le (n := m - 1) (f := fun k => T (k + 1))
        (g := fun k => m ^ m / 2 ^ k) hdiv
      have hgeo := geosum_sumTo (m ^ m) (m - 1)
      rw [hn1] at hgeo
      rw [← hgeo] at hle
      exact Nat.le_trans hle (geosum_le (m ^ m) m)
    rw [← hsum, htail]
    calc
      T 0 + sumTo (m - 1) (fun k => T (k + 1))
          ≤ m ^ m + 2 * m ^ m := by rw [hT0]; exact Nat.add_le_add_left htailLe _
      _ = 3 * m ^ m := by rw [show (3 : Nat) = 1 + 2 by decide, Nat.add_mul, Nat.one_mul]
      _ ≤ 4 * m ^ m := Nat.mul_le_mul_right _ (by decide)

theorem four_pow_two (m : Nat) : 4 ^ m = 2 ^ (2 * m) := by
  induction m with
  | zero => rfl
  | succ m ih =>
      rw [Nat.pow_succ, ih, show (4 : Nat) = 2 ^ 2 from rfl, ← Nat.pow_add]
      have : 2 * m + 2 = 2 * (m + 1) := by omega
      rw [this]

theorem pow_le_four_fact (m : Nat) : m ^ m ≤ 4 ^ m * fact m := by
  induction m with
  | zero => decide
  | succ m ih =>
      calc
        (m + 1) ^ (m + 1) = (m + 1) ^ m * (m + 1) := by rw [Nat.pow_succ]
        _ ≤ (4 * m ^ m) * (m + 1) := Nat.mul_le_mul_right _ (succ_pow_le_four m)
        _ ≤ (4 * (4 ^ m * fact m)) * (m + 1) :=
              Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ ih)
        _ = 4 ^ (m + 1) * fact (m + 1) := by
              rw [show fact (m + 1) = (m + 1) * fact m from rfl, Nat.pow_succ]
              ac_rfl

/-- Upper envelope `2^(8B) · (m+3)^m · m!` of a full-length digest. -/
def digestEnvelope (B m : Nat) : Nat :=
  2 ^ (8 * B) * (m + 3) ^ m * fact m

/-- Block size past which a `1/t` tolerance holds. -/
def expansionB0 (t : Nat) : Nat :=
  9 * t * 2 ^ (36 * t + 2) + 24 * t + t * 2 ^ (t + 4)


theorem two_t_add_six_le_pow (t : Nat) (ht : 1 ≤ t) : 2 * t + 6 ≤ 2 ^ (t + 4) := by
  induction t with
  | zero => omega
  | succ t ih =>
      cases t with
      | zero => decide
      | succ t =>
          have ih' := ih (by omega)
          have hpow : (2 : Nat) ≤ 2 ^ (t + 5) :=
            Nat.le_trans (by decide : 2 ≤ 2 ^ 1)
              (Nat.pow_le_pow_right (by decide) (by omega))
          calc
            2 * (t + 2) + 6 = 2 * (t + 1) + 6 + 2 := by omega
            _ ≤ 2 ^ ((t + 1) + 4) + 2 := Nat.add_le_add_right ih' _
            _ ≤ 2 ^ (t + 5) + 2 ^ (t + 5) := by
                  rw [show (t + 1) + 4 = t + 5 by omega]
                  exact Nat.add_le_add_left hpow _
            _ = 2 * 2 ^ (t + 5) := by rw [Nat.two_mul]
            _ = 2 ^ ((t + 2) + 4) := by rw [← Nat.pow_succ']

/-- `t · log₂(B+1) ≤ B` once `B` passes `t · 2^(t+4)`. -/
theorem log2_t_le (t : Nat) (ht : 1 ≤ t) :
    ∀ B, t * 2 ^ (t + 4) ≤ B → t * Nat.log2 (B + 1) ≤ B := by
  intro B
  induction B using Nat.strongRecOn with
  | ind B ih =>
    intro hB
    have hpos : 0 < B := by
      have htmul : t ≤ t * 2 ^ (t + 4) := Nat.le_mul_of_pos_right t (two_pow_pos _)
      have : 1 ≤ B := Nat.le_trans (Nat.le_trans ht htmul) hB
      omega
    by_cases hstep : 2 * (t * 2 ^ (t + 4)) ≤ B
    · have hdiv : t * 2 ^ (t + 4) ≤ B / 2 :=
        (Nat.le_div_iff_mul_le (by decide : 0 < 2)).2 (by rw [Nat.mul_comm]; exact hstep)
      have hlt : B / 2 < B := Nat.div_lt_self hpos (by decide)
      have ih' := ih (B / 2) hlt hdiv
      have hpack : B + 1 ≤ 2 * (B / 2 + 1) := by
        have hmod : B % 2 ≤ 1 := by
          have := Nat.mod_lt B (by decide : 0 < 2)
          omega
        have hn := (Nat.div_add_mod' B 2).symm
        omega
      have hlg2 : Nat.log2 (2 * (B / 2 + 1)) ≤ Nat.log2 (B / 2 + 1) + 1 := by
        have hbase := lt_two_pow_log2_succ (B / 2 + 1)
        have hmul : 2 * (B / 2 + 1) < 2 * 2 ^ (Nat.log2 (B / 2 + 1) + 1) :=
          Nat.mul_lt_mul_of_pos_left hbase (by decide)
        rw [← Nat.pow_succ'] at hmul
        exact log2_le_of_lt_two_pow_succ _ (Nat.log2 (B / 2 + 1) + 1) hmul
      have hlg : Nat.log2 (B + 1) ≤ Nat.log2 (B / 2 + 1) + 1 :=
        Nat.le_trans (log2_le_log2 hpack) hlg2
      have hhalf : t ≤ B / 2 := by
        have h2 : (2 : Nat) ≤ 2 ^ (t + 4) :=
          Nat.le_trans (by decide : 2 ≤ 2 ^ 1) (Nat.pow_le_pow_right (by decide) (by omega))
        have : 2 * t ≤ t * 2 ^ (t + 4) := by
          rw [Nat.mul_comm 2 t]
          exact Nat.mul_le_mul_left t h2
        have : 2 * t ≤ B := Nat.le_trans this hB
        exact (Nat.le_div_iff_mul_le (by decide : 0 < 2)).2 (by rw [Nat.mul_comm]; exact this)
      have : t * Nat.log2 (B + 1) ≤ t * (Nat.log2 (B / 2 + 1) + 1) :=
        Nat.mul_le_mul_left t hlg
      have : t * Nat.log2 (B + 1) ≤ B / 2 + t := by
        have hdist : t * (Nat.log2 (B / 2 + 1) + 1) =
            t * Nat.log2 (B / 2 + 1) + t := by rw [Nat.mul_add, Nat.mul_one]
        omega
      omega
    · have hN : B + 1 ≤ t * 2 ^ (t + 5) := by
        have : B + 1 ≤ 2 * (t * 2 ^ (t + 4)) := by omega
        have hre : 2 * (t * 2 ^ (t + 4)) = t * 2 ^ (t + 5) := by
          calc
            2 * (t * 2 ^ (t + 4)) = t * (2 * 2 ^ (t + 4)) := by rw [Nat.mul_left_comm]
            _ = t * 2 ^ (t + 5) := by rw [← Nat.pow_succ']
        omega
      have hlgN : Nat.log2 (t * 2 ^ (t + 5)) ≤ Nat.log2 t + (t + 5) + 1 := by
        have h := log2_mul_le t (2 ^ (t + 5))
        rw [log2_two_pow] at h
        omega
      have hlg : Nat.log2 (B + 1) ≤ Nat.log2 t + t + 6 := by
        have h1 := log2_le_log2 hN
        omega
      have hself : Nat.log2 t ≤ t := Nat.log2_le_self t
      have hlin : Nat.log2 t + t + 6 ≤ 2 * t + 6 := by omega
      have hmul : t * (Nat.log2 t + t + 6) ≤ t * (2 * t + 6) := Nat.mul_le_mul_left t hlin
      have hpow := two_t_add_six_le_pow t ht
      have htmul : t * (2 * t + 6) ≤ t * 2 ^ (t + 4) := Nat.mul_le_mul_left t hpow
      have : t * Nat.log2 (B + 1) ≤ t * (Nat.log2 t + t + 6) := Nat.mul_le_mul_left t hlg
      omega

theorem m_log_le (B m : Nat) (hm : 1 ≤ m)
    (hFact : fact m ≤ (B + 1) * 2 ^ (8 * B)) :
    m * Nat.log2 m ≤ 8 * B + 2 * m + Nat.log2 (B + 1) + 4 := by
  have hpow := pow_le_four_fact m
  have hlgPow : Nat.log2 (m ^ m) ≤ Nat.log2 (4 ^ m * fact m) := log2_le_log2 hpow
  have hfour : Nat.log2 (4 ^ m) = 2 * m := by
    rw [four_pow_two, log2_two_pow]
  have hmul := log2_mul_le (4 ^ m) (fact m)
  have hfact : Nat.log2 (fact m) ≤ Nat.log2 ((B + 1) * 2 ^ (8 * B)) := log2_le_log2 hFact
  have hfact' : Nat.log2 ((B + 1) * 2 ^ (8 * B)) ≤ Nat.log2 (B + 1) + 8 * B + 1 := by
    have h := log2_mul_le (B + 1) (2 ^ (8 * B))
    rw [log2_two_pow] at h
    omega
  have hMm : Nat.log2 (m ^ m) ≤ m * Nat.log2 m + m := log2_pow_le m m
  have hrev : m * Nat.log2 m ≤ Nat.log2 (m ^ m) := log2_pow_ge m m (by omega)
  -- `m log m ≤ log(4^m · m!) ≤ 2m + log(m!) + 1 ≤ 8B + 2m + log(B+1) + 2`,
  -- and the stated bound keeps two extra bits of slack.
  have : m * Nat.log2 m ≤ 2 * m + Nat.log2 (fact m) + 1 := by
    have h1 : Nat.log2 (m ^ m) ≤ Nat.log2 (4 ^ m) + Nat.log2 (fact m) + 1 := by
      have := log2_mul_le (4 ^ m) (fact m)
      exact Nat.le_trans hlgPow this
    rw [hfour] at h1
    exact Nat.le_trans hrev h1
  omega

theorem envelope_log_le (B m : Nat) (hm : 1 ≤ m)
    (hFact : fact m ≤ (B + 1) * 2 ^ (8 * B)) :
    Nat.log2 (digestEnvelope B m) ≤
      24 * B + 6 * m + 2 * Nat.log2 (B + 1) + 8 := by
  have hseed : Nat.log2 (2 ^ (8 * B)) = 8 * B := log2_two_pow _
  have hP : Nat.log2 ((m + 3) ^ m) ≤ m * (Nat.log2 (m + 3) + 1) := log2_pow_le (m + 3) m
  have hcmp : m + 3 < 2 ^ (Nat.log2 m + 3) := by
    have hm4 : m + 3 ≤ 4 * m := by omega
    have hmul : 4 * m < 4 * 2 ^ (Nat.log2 m + 1) :=
      Nat.mul_lt_mul_of_pos_left (lt_two_pow_log2_succ m) (by decide)
    have h4 : (4 : Nat) * 2 ^ (Nat.log2 m + 1) = 2 ^ (Nat.log2 m + 3) := by
      rw [show (4 : Nat) = 2 ^ 2 by rfl, ← Nat.pow_add]
      have : 2 + (Nat.log2 m + 1) = Nat.log2 m + 3 := by omega
      rw [this]
    exact Nat.lt_of_le_of_lt hm4 (Nat.lt_of_lt_of_eq hmul h4)
  have hlg3 : Nat.log2 (m + 3) ≤ Nat.log2 m + 3 := log2_le_of_lt_pow _ _ hcmp
  have hprod : m * (Nat.log2 (m + 3) + 1) ≤ m * Nat.log2 m + 4 * m := by
    have h1 : Nat.log2 (m + 3) + 1 ≤ Nat.log2 m + 4 := by omega
    calc
      m * (Nat.log2 (m + 3) + 1) ≤ m * (Nat.log2 m + 4) := Nat.mul_le_mul_left m h1
      _ = m * Nat.log2 m + m * 4 := by rw [Nat.mul_add]
      _ = m * Nat.log2 m + 4 * m := by rw [Nat.mul_comm m 4]
  have hfact : Nat.log2 (fact m) ≤ Nat.log2 (B + 1) + 8 * B + 1 := by
    have h := log2_mul_le (B + 1) (2 ^ (8 * B))
    rw [log2_two_pow] at h
    exact Nat.le_trans (log2_le_log2 hFact) h
  have hmlog := m_log_le B m hm hFact
  have hmid : m * (Nat.log2 (m + 3) + 1) ≤ 8 * B + 6 * m + Nat.log2 (B + 1) + 4 := by
    omega
  have hpair : Nat.log2 (2 ^ (8 * B) * (m + 3) ^ m) ≤
      8 * B + m * (Nat.log2 (m + 3) + 1) + 1 := by
    have h := log2_mul_le (2 ^ (8 * B)) ((m + 3) ^ m)
    omega
  have hall := log2_mul_le (2 ^ (8 * B) * (m + 3) ^ m) (fact m)
  calc
    Nat.log2 (digestEnvelope B m)
        = Nat.log2 (2 ^ (8 * B) * (m + 3) ^ m * fact m) := by
          unfold digestEnvelope
          rfl
    _ ≤ Nat.log2 (2 ^ (8 * B) * (m + 3) ^ m) + Nat.log2 (fact m) + 1 := hall
    _ ≤ (8 * B + m * (Nat.log2 (m + 3) + 1) + 1) + Nat.log2 (fact m) + 1 := by
          exact Nat.add_le_add_right (Nat.add_le_add_right hpair _) _
    _ ≤ (8 * B + (8 * B + 6 * m + Nat.log2 (B + 1) + 4) + 1) +
          (Nat.log2 (B + 1) + 8 * B + 1) + 1 := by
          exact Nat.add_le_add_right
            (Nat.add_le_add (Nat.add_le_add_right (Nat.add_le_add_left hmid (8 * B)) 1) hfact) 1
    _ = 24 * B + 6 * m + 2 * Nat.log2 (B + 1) + 7 := by omega
    _ ≤ 24 * B + 6 * m + 2 * Nat.log2 (B + 1) + 8 := by omega


/-- Past `expansionB0 t`, a digest envelope is at most `24B + 8B/t` bits.
Dividing by the input length `8B` puts that within `1/t` of three times
the input. The second bound includes the `2^m` Horner slack from
`kappaFull_le_digestEnvelope`. -/
theorem expansion_ratio_within (t : Nat) (ht : 1 ≤ t) :
    ∀ B, expansionB0 t ≤ B → ∀ m,
      fact m ≤ (B + 1) * 2 ^ (8 * B) →
      Nat.log2 (digestEnvelope B m) * t ≤ (24 * B) * t + 8 * B ∧
      Nat.log2 (digestEnvelope B m * 2 ^ m) * t ≤ (24 * B) * t + 8 * B := by
  intro B hB m hFact
  have hthresh : t * 2 ^ (t + 4) ≤ expansionB0 t := by
    unfold expansionB0
    exact Nat.le_add_left _ _
  have h24 : 24 * t ≤ expansionB0 t := by
    unfold expansionB0
    exact Nat.le_trans (Nat.le_add_left (24 * t) _) (Nat.le_add_right _ _)
  have hlogB : t * Nat.log2 (B + 1) ≤ B :=
    log2_t_le t ht B (Nat.le_trans hthresh hB)
  have hlg : Nat.log2 (B + 1) ≤ B := by
    have h0 : 0 < t := by omega
    exact Nat.le_trans (Nat.le_mul_of_pos_right _ h0) (by rw [Nat.mul_comm]; exact hlogB)
  have h2log : 2 * (t * Nat.log2 (B + 1)) ≤ 2 * B := Nat.mul_le_mul_left 2 hlogB
  have herr : (9 * m + 2 * Nat.log2 (B + 1) + 20) * t ≤ 8 * B := by
    by_cases hbig : 36 * t + 2 ≤ Nat.log2 m
    · have hmpos : 1 ≤ m := by
        have h2 : 2 ≤ Nat.log2 m := by omega
        have hmne : m ≠ 0 := by
          intro hz
          rw [hz, log2_zero] at h2
          omega
        have : 4 ≤ m := by
          have hpow : 2 ^ 2 ≤ m :=
            Nat.le_trans (Nat.pow_le_pow_right (by decide) h2)
              (two_pow_log2_le m (Nat.pos_of_ne_zero hmne))
          simpa using hpow
        omega
      have hsub : m * (Nat.log2 m - 2) ≤ 8 * B + Nat.log2 (B + 1) + 4 := by
        have hge : 2 ≤ Nat.log2 m := by omega
        have hident : m * (Nat.log2 m - 2) = m * Nat.log2 m - 2 * m := by
          rw [Nat.mul_sub]
          omega
        have : m * Nat.log2 m - 2 * m ≤ 8 * B + Nat.log2 (B + 1) + 4 := by
          have hml : m * Nat.log2 m ≤ 8 * B + Nat.log2 (B + 1) + 4 + 2 * m := by
            have := m_log_le B m hmpos hFact
            omega
          exact (Nat.sub_le_iff_le_add).2 hml
        rw [← hident] at this
        exact this
      have h36 : m * (36 * t) ≤ 8 * B + Nat.log2 (B + 1) + 4 := by
        have hcoef : 36 * t ≤ Nat.log2 m - 2 := by omega
        exact Nat.le_trans (Nat.mul_le_mul_left m hcoef) hsub
      have h4 : 4 * (9 * t * m) ≤ 8 * B + Nat.log2 (B + 1) + 4 := by
        have heq : 4 * (9 * t * m) = m * (36 * t) := by
          calc
            4 * (9 * t * m) = 4 * (9 * (t * m)) := by rw [Nat.mul_assoc]
            _ = (4 * 9) * (t * m) := by rw [← Nat.mul_assoc]
            _ = 36 * (t * m) := by rw [show (4 : Nat) * 9 = 36 by decide]
            _ = 36 * t * m := by rw [Nat.mul_assoc]
            _ = m * (36 * t) := by rw [Nat.mul_comm]
        rw [heq]
        exact h36
      have hroom : 8 * B + Nat.log2 (B + 1) + 4 ≤
          4 * (2 * B + Nat.log2 (B + 1) + 4) := by omega
      have h9 : 9 * t * m ≤ 2 * B + Nat.log2 (B + 1) + 4 :=
        Nat.le_of_mul_le_mul_left (Nat.le_trans h4 hroom) (by decide : 0 < 4)
      have hrest : Nat.log2 (B + 1) + 4 + 2 * (t * Nat.log2 (B + 1)) + 20 * t ≤ 6 * B := by
        have h20 : 20 * t ≤ B := by
          have : 20 * t ≤ 24 * t := Nat.mul_le_mul_right t (by decide)
          exact Nat.le_trans this (Nat.le_trans h24 hB)
        calc
          Nat.log2 (B + 1) + 4 + 2 * (t * Nat.log2 (B + 1)) + 20 * t
              ≤ B + B + 2 * B + B := by
                exact Nat.add_le_add (Nat.add_le_add (Nat.add_le_add hlg (by omega : 4 ≤ B)) h2log) h20
          _ = 5 * B := by omega
          _ ≤ 6 * B := by omega
      have hsum : (9 * m + 2 * Nat.log2 (B + 1) + 20) * t =
          9 * t * m + 2 * (t * Nat.log2 (B + 1)) + 20 * t := by
        calc
          (9 * m + 2 * Nat.log2 (B + 1) + 20) * t
              = 9 * m * t + (2 * Nat.log2 (B + 1)) * t + 20 * t := by
                rw [Nat.add_mul, Nat.add_mul]
          _ = 9 * (t * m) + 2 * (t * Nat.log2 (B + 1)) + 20 * t := by
                rw [Nat.mul_assoc, Nat.mul_comm m t, Nat.mul_assoc,
                  Nat.mul_comm (Nat.log2 (B + 1)) t]
          _ = 9 * t * m + 2 * (t * Nat.log2 (B + 1)) + 20 * t := by
                rw [← Nat.mul_assoc]
      calc
        (9 * m + 2 * Nat.log2 (B + 1) + 20) * t
            = 9 * t * m + 2 * (t * Nat.log2 (B + 1)) + 20 * t := hsum
        _ ≤ (2 * B + Nat.log2 (B + 1) + 4) + 2 * (t * Nat.log2 (B + 1)) + 20 * t :=
              Nat.add_le_add_right (Nat.add_le_add_right h9 _) _
        _ = 2 * B + (Nat.log2 (B + 1) + 4 + 2 * (t * Nat.log2 (B + 1)) + 20 * t) := by
              ac_rfl
        _ ≤ 2 * B + 6 * B := Nat.add_le_add_left hrest _
        _ = 8 * B := by omega
    · have hsmall : Nat.log2 m + 1 ≤ 36 * t + 2 := by omega
      have hmle : m ≤ 2 ^ (36 * t + 2) :=
        Nat.le_of_lt (Nat.lt_of_lt_of_le (lt_two_pow_log2_succ m)
          (Nat.pow_le_pow_right (by decide) hsmall))
      have h9 : 9 * t * m ≤ 9 * t * 2 ^ (36 * t + 2) := Nat.mul_le_mul_left _ hmle
      have hconst : 9 * t * 2 ^ (36 * t + 2) + 24 * t ≤ B := by
        have : 9 * t * 2 ^ (36 * t + 2) + 24 * t ≤ expansionB0 t := by
          unfold expansionB0
          exact Nat.le_add_right _ _
        exact Nat.le_trans this hB
      have hsum : (9 * m + 2 * Nat.log2 (B + 1) + 20) * t =
          9 * m * t + 2 * Nat.log2 (B + 1) * t + 20 * t := by
        repeat rw [Nat.add_mul]
      have h9' : 9 * m * t ≤ 9 * t * 2 ^ (36 * t + 2) := by
        have he : 9 * m * t = 9 * t * m := by rw [Nat.mul_assoc, Nat.mul_comm m t, ← Nat.mul_assoc]
        rw [he]
        exact h9
      have h2 : 2 * Nat.log2 (B + 1) * t ≤ 2 * B := by
        rw [Nat.mul_assoc, Nat.mul_comm (Nat.log2 (B + 1)) t]
        exact h2log
      have h20 : 20 * t ≤ 24 * t := Nat.mul_le_mul_right t (by decide)
      omega
  have absorb (L : Nat) (hL : L ≤ 24 * B + (9 * m + 2 * Nat.log2 (B + 1) + 20)) :
      L * t ≤ (24 * B) * t + 8 * B := by
    have hmul := Nat.mul_le_mul_right t hL
    rw [Nat.add_mul] at hmul
    exact Nat.le_trans hmul (Nat.add_le_add_left herr _)
  have henv : Nat.log2 (digestEnvelope B m) ≤
      24 * B + (9 * m + 2 * Nat.log2 (B + 1) + 20) := by
    by_cases hm0 : m = 0
    · subst hm0
      simp [digestEnvelope, fact, Nat.pow_zero, Nat.mul_one]
      omega
    · exact Nat.le_trans (envelope_log_le B m (Nat.pos_of_ne_zero hm0) hFact) (by omega)
  have hshift : Nat.log2 (digestEnvelope B m * 2 ^ m) ≤
      24 * B + (9 * m + 2 * Nat.log2 (B + 1) + 20) := by
    have hmul := log2_mul_le (digestEnvelope B m) (2 ^ m)
    rw [log2_two_pow] at hmul
    by_cases hm0 : m = 0
    · subst hm0
      simp [digestEnvelope, fact, Nat.pow_zero, Nat.mul_one] at hmul ⊢
      omega
    · have htight := envelope_log_le B m (Nat.pos_of_ne_zero hm0) hFact
      omega
  exact ⟨absorb _ henv, absorb _ hshift⟩

/-! ### The envelope really bounds `kappaFull` -/

/-- Factoradic place `j`, with digit `c ≤ j`, has UniqueVal at most `(a+3)·j`. -/
theorem uniqueVal_le_slot (c j a : Nat) (hc : c ≤ j) (hj : 1 ≤ j) :
    uniqueVal c j a ≤ (a + 3) * j := by
  unfold uniqueVal
  have hc' : (a + 1) * c ≤ (a + 1) * j := Nat.mul_le_mul_left _ hc
  have hjj : j + j = (1 + 1) * j := by
    have hsum : 1 * j + 1 * j = (1 + 1) * j := by rw [← Nat.add_mul]
    rw [← hsum, Nat.one_mul]
  calc
    (a + 1) * c + j + 1 ≤ (a + 1) * j + j + 1 :=
      Nat.add_le_add_right (Nat.add_le_add_right hc' j) 1
    _ ≤ (a + 1) * j + j + j := Nat.add_le_add_left hj _
    _ = (a + 1) * j + (j + j) := by rw [Nat.add_assoc]
    _ = (a + 1) * j + (1 + 1) * j := by rw [hjj]
    _ = ((a + 1) + (1 + 1)) * j := by rw [← Nat.add_mul]
    _ = (a + 3) * j := by
      have : (a + 1) + (1 + 1) = a + 3 := by omega
      rw [this]

/-- Entries of `us` are `≤ bound·j, bound·(j+1), …` in order. -/
def slotBounded (bound : Nat) : Nat → List Nat → Prop
  | _, [] => True
  | j, u :: us => u ≤ bound * j ∧ slotBounded bound (j + 1) us

def rising : Nat → Nat → Nat
  | _, 0 => 1
  | c, len + 1 => (c + 1) * rising (c + 1) len

theorem rising_fact (len : Nat) : rising 0 len = fact len := by
  have aux : ∀ c len, rising c (len + 1) = (c + len + 1) * rising c len := by
    intro c len
    induction len generalizing c with
    | zero =>
        simp only [rising, Nat.mul_one]
    | succ len ih =>
        rw [show rising c (len + 1 + 1) = (c + 1) * rising (c + 1) (len + 1) from rfl]
        rw [ih (c + 1), Nat.mul_left_comm]
        have : c + 1 + len + 1 = c + (len + 1) + 1 := by omega
        rw [this, show rising c (len + 1) = (c + 1) * rising (c + 1) len from rfl]
  induction len with
  | zero => rfl
  | succ len ih =>
      rw [aux 0 len, Nat.zero_add, ih, fact_succ]

theorem prodUs_rising (bound j : Nat) (us : List Nat) (hj : 1 ≤ j)
    (h : slotBounded bound j us) :
    prodUs us ≤ bound ^ us.length * rising (j - 1) us.length := by
  induction us generalizing j with
  | nil =>
      simp [prodUs, rising, Nat.pow_zero]
  | cons u us ih =>
      rcases h with ⟨hu, ht⟩
      have ih' := ih (j + 1) (by omega) ht
      have hr : rising (j - 1) ((u :: us).length) = j * rising j us.length := by
        have hlen : (u :: us).length = us.length + 1 := rfl
        rw [hlen]
        have hdef : rising (j - 1) (us.length + 1) =
            ((j - 1) + 1) * rising ((j - 1) + 1) us.length := rfl
        have hj' : (j - 1) + 1 = j := by omega
        rw [hdef, hj']
      calc
        prodUs (u :: us) = u * prodUs us := rfl
        _ ≤ (bound * j) * (bound ^ us.length * rising j us.length) := Nat.mul_le_mul hu ih'
        _ = bound ^ (us.length + 1) * (j * rising j us.length) := by
              calc
                (bound * j) * (bound ^ us.length * rising j us.length)
                    = bound * bound ^ us.length * (j * rising j us.length) := by ac_rfl
                _ = bound ^ us.length * bound * (j * rising j us.length) := by
                  rw [Nat.mul_comm bound (bound ^ us.length)]
                _ = bound ^ (us.length + 1) * (j * rising j us.length) := by
                  rw [← Nat.pow_succ]
        _ = bound ^ (u :: us).length * rising (j - 1) (u :: us).length := by
              rw [← hr, show (u :: us).length = us.length + 1 from rfl]

theorem prodUs_slotBounded (bound : Nat) (us : List Nat) (h : slotBounded bound 1 us) :
    prodUs us ≤ bound ^ us.length * fact us.length := by
  have hle := prodUs_rising bound 1 us (Nat.le_refl _) h
  rw [Nat.sub_self, rising_fact] at hle
  exact hle

theorem mix_le_shift (n0 : Nat) (us : List Nat) (h : ∀ u ∈ us, 1 ≤ u) :
    mix n0 us ≤ (n0 + 1) * prodUs us * 2 ^ us.length := by
  induction us generalizing n0 with
  | nil =>
      simp [mix, prodUs, Nat.pow_zero]
  | cons u us ih =>
      rw [mix_cons]
      have hu : 1 ≤ u := h u List.mem_cons_self
      have htail : ∀ v ∈ us, 1 ≤ v := fun v hv => h v (List.mem_cons_of_mem u hv)
      have ih' := ih (n0 * u + 1) htail
      have hnu : n0 * u + 2 ≤ 2 * (n0 + 1) * u := by
        have hu2 : 2 ≤ 2 * u := Nat.mul_le_mul_left 2 hu
        have hsum : 2 * n0 + 2 = 2 * (n0 + 1) := by omega
        calc
          n0 * u + 2 ≤ n0 * u + 2 * u := Nat.add_le_add_left hu2 _
          _ = (n0 + 2) * u := by rw [Nat.add_mul]
          _ ≤ (2 * n0 + 2) * u := Nat.mul_le_mul_right u (by omega)
          _ = 2 * (n0 + 1) * u := by rw [hsum]
      have hgrow : (n0 * u + 2) * prodUs us * 2 ^ us.length ≤
          (n0 + 1) * (u * prodUs us) * 2 ^ (us.length + 1) := by
        have hassoc : (n0 * u + 2) * prodUs us * 2 ^ us.length =
            (n0 * u + 2) * (prodUs us * 2 ^ us.length) := by rw [Nat.mul_assoc]
        have hmul := Nat.mul_le_mul_right (prodUs us * 2 ^ us.length) hnu
        have hR : (2 * (n0 + 1) * u) * (prodUs us * 2 ^ us.length) =
            (n0 + 1) * (u * prodUs us) * 2 ^ (us.length + 1) := by
          rw [show 2 ^ (us.length + 1) = 2 * 2 ^ us.length by rw [Nat.pow_succ']]
          ac_rfl
        rw [hassoc]
        exact Nat.le_trans hmul (Nat.le_of_eq hR)
      calc
        mix n0 (u :: us) = mix (n0 * u + 1) us := rfl
        _ ≤ (n0 * u + 2) * prodUs us * 2 ^ us.length := ih'
        _ ≤ (n0 + 1) * (u * prodUs us) * 2 ^ (us.length + 1) := hgrow
        _ = (n0 + 1) * prodUs (u :: us) * 2 ^ (u :: us).length := by
              rw [show prodUs (u :: us) = u * prodUs us from rfl,
                show (u :: us).length = us.length + 1 from rfl]

theorem kappaFull_le_mix (n0 : Nat) (us : List Nat) :
    kappaFull n0 us ≤ mix n0 us := by
  have hm := mix_eq n0 us
  unfold kappaFull kappaNat
  rw [hm]
  have hsub : n0 * (prodUs us - 2 * us.length) ≤ n0 * prodUs us :=
    Nat.mul_le_mul_left _ (Nat.sub_le _ _)
  omega

/-- A full-length digest whose UniqueVal list is slot-bounded by `m+3`
is at most the upper envelope times the `2^m` Horner slack. -/
theorem kappaFull_le_digestEnvelope (B m n0 : Nat) (us : List Nat)
    (hn : n0 < 2 ^ (8 * B))
    (hlen : us.length = m)
    (hslot : slotBounded (m + 3) 1 us)
    (hpos : ∀ u ∈ us, 1 ≤ u) :
    kappaFull n0 us ≤ digestEnvelope B m * 2 ^ m := by
  have hmix := kappaFull_le_mix n0 us
  have hshift := mix_le_shift n0 us hpos
  have hprod := prodUs_slotBounded (m + 3) us hslot
  have hn1 : n0 + 1 ≤ 2 ^ (8 * B) := Nat.succ_le_of_lt hn
  calc
    kappaFull n0 us ≤ mix n0 us := hmix
    _ ≤ (n0 + 1) * prodUs us * 2 ^ us.length := hshift
    _ ≤ 2 ^ (8 * B) * prodUs us * 2 ^ m := by
          rw [hlen]
          exact Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ hn1)
    _ ≤ 2 ^ (8 * B) * ((m + 3) ^ us.length * fact us.length) * 2 ^ m := by
          exact Nat.mul_le_mul_right _
            (Nat.mul_le_mul_left (2 ^ (8 * B)) hprod)
    _ = digestEnvelope B m * 2 ^ m := by
          rw [hlen]
          simp [digestEnvelope, Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]

end FactHashLean

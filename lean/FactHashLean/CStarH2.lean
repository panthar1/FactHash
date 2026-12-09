/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.

H2 C★ packaging: Lemmas 24–25 cores (gap / odd-part / c_g) + ND5–ND7
seal constants. Axiom-audit safe (`decide` only; no `native_decide` / sorry).
See proofs/injectivity-attempt.md Lemmas 24–25 and (viii.e);
proofs/LEAN_PACKAGE.md for decide-vs-seal split.
-/
import FactHashLean.CStarND

namespace FactHashLean

/-! ### Odd-part / v₂ helpers (fuel-bounded for `decide`) -/

/-- Strip factors of 2 (fuel-bounded). -/
def oddPart (n : Nat) : Nat :=
  go n n
where
  go : Nat → Nat → Nat
  | 0, n => n
  | f + 1, n =>
    if n = 0 then 0
    else if n % 2 = 0 then go f (n / 2)
    else n

/-- 2-adic valuation (fuel-bounded; `v2(0)=0`). -/
def v2Nat (n : Nat) : Nat :=
  go n 0 n
where
  go : Nat → Nat → Nat → Nat
  | 0, acc, _ => acc
  | f + 1, acc, n =>
    if n = 0 then acc
    else if n % 2 = 0 then go f (acc + 1) (n / 2)
    else acc

theorem oddPart_of_even_example : oddPart 24 = 3 := by
  decide

theorem oddPart_of_odd_example : oddPart 15 = 15 := by
  decide

theorem v2Nat_eight : v2Nat 8 = 3 := by
  decide

theorem v2Nat_odd : v2Nat 7 = 0 := by
  decide

theorem v2Nat_25000 : v2Nat 25000 = 3 := by
  decide

/-! ### Gap coefficient \(c_g = g \cdot !(g-1) \cdot (g+1)!\) (note x.j form) -/

/-- Subfactorial `!n` via recurrence `!0=1`, `!1=0`, `!(n+1)=n*(!n+!(n-1))`. -/
def subfact : Nat → Nat
  | 0 => 1
  | 1 => 0
  | n + 2 => (n + 1) * (subfact (n + 1) + subfact n)

/-- Paper formula \(c_g = g \cdot !(g-1) \cdot (g+1)!\). -/
def cGap (g : Nat) : Nat :=
  match g with
  | 0 => 0
  | g + 1 => (g + 1) * subfact g * natFact (g + 2)

theorem cGap_3_eq : cGap 3 = 72 := by
  decide

theorem cGap_4_eq : cGap 4 = 960 := by
  decide

theorem cGap_5_eq : cGap 5 = 32400 := by
  decide

/-- Note (x.i) table: \(c_6=1330560\), \(c_7=74793600\). -/
theorem cGap_6_eq : cGap 6 = 1330560 := by
  decide

theorem cGap_7_eq : cGap 7 = 74793600 := by
  decide

/-- Note identity \( !g-(-1)^g = g\cdot !(g-1) \) (odd/even sign). -/
theorem subfact_identity_g3 :
    subfact 3 + 1 = 3 * subfact 2 := by
  decide

theorem subfact_identity_g4 :
    subfact 4 - 1 = 4 * subfact 3 := by
  decide

theorem oddPart_cGap_3 : oddPart (cGap 3) = 9 := by
  decide

theorem oddPart_cGap_4 : oddPart (cGap 4) = 15 := by
  decide

theorem v2_cGap_3 : v2Nat (cGap 3) = 3 := by
  decide

theorem v2_cGap_4 : v2Nat (cGap 4) = 6 := by
  decide

/-! ### ND5 / ND6 / ND7 note-sealed census constants -/

/-- ND5: sealed count of \(m=28\) gap-2 zero-deep excess hits (note). -/
def nd5ExcessHitCount : Nat := 112

/-- ND5: sealed odd-part C8 failure count among those hits (= 0). -/
def nd5OddPartC8Failures : Nat := 0

theorem nd5_seal_excess_count : nd5ExcessHitCount = 112 := rfl

theorem nd5_seal_zero_failures : nd5OddPartC8Failures = 0 := rfl

theorem nd5_failures_lt_hits : nd5OddPartC8Failures < nd5ExcessHitCount := by
  decide

/-- ND6: \(m\)-values with empty positive affine \(C^\star\) (note seal). -/
def nd6EmptyMs : List Nat := [19, 20, 21, 22, 24, 25, 26, 27]

theorem nd6_list_length : nd6EmptyMs.length = 8 := by
  decide

theorem nd6_all_in_band :
    nd6EmptyMs.all (fun m => decide (19 ≤ m) && decide (m ≤ 27) && decide (m ≠ 23)) = true := by
  decide

theorem nd6_excludes_23 : ¬ (23 ∈ nd6EmptyMs) := by
  decide

/-- ND7: one-deep secondary band \(8\le m\le 40\). -/
def nd7BandLo : Nat := 8
def nd7BandHi : Nat := 40

theorem nd7_band_width : nd7BandHi - nd7BandLo = 32 := by
  decide

theorem nd7_band_nonempty : nd7BandLo ≤ nd7BandHi := by
  decide

/-- C8 length-\(B\) lower shape \(N\ge 8B\) (for \(L=B\), \(n=0\)). -/
def c8ValuationLower (B : Nat) : Nat := 8 * B

theorem c8ValuationLower_B1 : c8ValuationLower 1 = 8 := by
  decide

theorem c8ValuationLower_B16 : c8ValuationLower 16 = 128 := by
  decide

theorem c8ValuationLower_pos (B : Nat) (h : 0 < B) : 0 < c8ValuationLower B := by
  simpa [c8ValuationLower] using Nat.mul_pos (Nat.succ_pos 7) h

end FactHashLean

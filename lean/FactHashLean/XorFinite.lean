/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.

XorFinite — the 2011 XOR digest of FactHash.py is injective on M_2.

Digest (FactHash.py, single block, B-byte blocks, message of L ≤ B bytes, value n₀):
  N     = L·256^B + body,  body = n₀·256^(B−L)  (L = 0: 0x80·256^(B−1))
  κ     = n₀·(P − 2m) + (Q − 1)  via the factoradic digits of N
  H     = κ XOR T,  T = the 2L-hex-digit message tiled to κ's hex width
          (L = 0: H = κ)

Proof: build a lookup table from digests to messages and check, for every
message x in M_B, that the table maps digest x back to x.  If two messages
shared a digest, the table could return only one of them and the check
would fail for the other.  The check is discharged by `native_decide`
(trusts the compiled evaluator: axiom `Lean.ofReduceBool`).
-/
import Std.Data.HashMap

namespace FactHashLean.XorFinite

def fact : Nat → Nat
  | 0 => 1
  | n + 1 => (n + 1) * fact n

/-- Largest m with m! ≤ N (N ≥ 1). -/
def topFact (N : Nat) : Nat := go 1 N
where
  go (m fuel : Nat) : Nat :=
    match fuel with
    | 0 => m
    | fuel + 1 => if fact (m + 1) ≤ N then go (m + 1) fuel else m

/-- Injective block integer (C8). -/
def blockInt (B L n0 : Nat) : Nat :=
  L * 256 ^ B + (if L = 0 then 0x80 * 256 ^ (B - 1) else n0 * 256 ^ (B - L))

/-- κ as computed by FactHash.py (as an Int, to mirror its signed arithmetic). -/
def kappa (B L n0 : Nat) : Int :=
  let N := blockInt B L n0
  let m := topFact N
  let rec loop : Nat → Nat → Int → Int
    | 0, _, acc => acc
    | k + 1, rem, acc =>
      let c := rem / fact (k + 1)
      let u : Int := (m + 1) * c + (k + 1) + 1
      loop k (rem - c * fact (k + 1)) (acc * u + 1)
  loop m N n0 - (2 * n0 * m + 1)

/-- Number of hex digits of n (0 has one digit). -/
def hexLen (n : Nat) : Nat := go n 0
where
  go (n acc : Nat) : Nat :=
    if h : n < 16 then acc + 1 else go (n / 16) (acc + 1)
  termination_by n
  decreasing_by omega

/-- The 2L-hex-digit message, tiled from the left to `w` hex digits. -/
def tiledMask (L n0 w : Nat) : Nat :=
  let d := 2 * L
  (List.range w).foldl
    (fun acc i => acc * 16 + (n0 / 16 ^ (d - 1 - i % d)) % 16) 0

/-- FactHash.py digest with the 2011 XOR combiner (κ ≥ 0 on the domain; checked). -/
def digest (B : Nat) (x : Nat × Nat) : Nat :=
  let (L, n0) := x
  let k := (kappa B L n0).toNat
  if L = 0 then k else tiledMask L n0 (hexLen k) ^^^ k

/-- M_B: every (length, value) pair with length ≤ B. -/
def domain (B : Nat) : List (Nat × Nat) :=
  (List.range (B + 1)).flatMap fun L => (List.range (256 ^ L)).map fun n => (L, n)

def table (B : Nat) : Std.HashMap Nat (Nat × Nat) :=
  (domain B).foldl (fun t x => t.insert (digest B x) x) {}

def decode (t : Std.HashMap Nat (Nat × Nat)) (h : Nat) : Option (Nat × Nat) := t[h]?

/-- Every message decodes back to itself, and κ is never negative. -/
def certificate (B : Nat) : Bool :=
  let t := table B
  (domain B).all fun x =>
    decide (decode t (digest B x) = some x) && decide (0 ≤ kappa B x.1 x.2)

theorem certificate_inj (B : Nat) (hc : certificate B = true) :
    ∀ x ∈ domain B, ∀ y ∈ domain B, digest B x = digest B y → x = y := by
  intro x hx y hy h
  have hall := List.all_eq_true.mp hc
  have h1 := of_decide_eq_true (Bool.and_eq_true _ _ ▸ hall x hx).1
  have h2 := of_decide_eq_true (Bool.and_eq_true _ _ ▸ hall y hy).1
  rw [h] at h1
  rw [h1] at h2
  exact Option.some.inj h2

theorem mem_domain {B L n : Nat} : (L, n) ∈ domain B ↔ L ≤ B ∧ n < 256 ^ L := by
  simp [domain, List.mem_flatMap, List.mem_map, List.mem_range]
  omega

/-- The 2011 XOR digest is injective on every message of at most 2 bytes (B = 2). -/
theorem digest_injective_M2 :
    ∀ L₁ n₁ L₂ n₂, L₁ ≤ 2 → n₁ < 256 ^ L₁ → L₂ ≤ 2 → n₂ < 256 ^ L₂ →
      digest 2 (L₁, n₁) = digest 2 (L₂, n₂) → L₁ = L₂ ∧ n₁ = n₂ := by
  intro L₁ n₁ L₂ n₂ h1 h1' h2 h2' h
  have := certificate_inj 2 (by native_decide) _ (mem_domain.mpr ⟨h1, h1'⟩)
    _ (mem_domain.mpr ⟨h2, h2'⟩) h
  exact Prod.mk.inj this

end FactHashLean.XorFinite

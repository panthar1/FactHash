/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.

Published — the digest FactHash.py publishes for one block, and its
injectivity on M_2.  A one-block message takes the final mix like any other;
X itself is never published.

  X = κ ⊕ T                       (`XorFinite.digest`)
  H = _finalize(X, 8L, B)
    = _mix_fold(X, (8L << 64) | FINAL_TAG, B)

`mixFold` is FactHash.py's `_mix_fold` operation for operation.  Every
intermediate value is a natural number, so `_mod_mersenne` is `% (2^w − 1)`.
The ring floor is 16B bits; a wider X or tag sets the width.

Proof: build a lookup table from published digests to messages and check,
for every message x in M_B, that the table maps H(x) back to x.  If two
messages shared a digest, the table could return only one of them and the
check would fail for the other.  The check is discharged by `native_decide`
(trusts the compiled evaluator: axiom `Lean.ofReduceBool`).
-/
import Std.Data.HashMap
import FactHashLean.XorFinite

namespace FactHashLean.Published

open FactHashLean.XorFinite

def ADD : Nat := 0xD1B54A32D192ED03
def MIX : Nat := 0xBF58476D1CE4E5B9
def SPREAD : Nat := 0x9E3779B97F4A7C15
def FINAL_TAG : Nat := 0xC13FA9A902A6328F

/-- Python's `int.bit_length`. -/
def bitLen (n : Nat) : Nat := if n = 0 then 0 else Nat.log2 n + 1

/-- `_mix_fold(y, x, b)`: y is the state, x the new block, b the block size. -/
def mixFold (y x b : Nat) : Nat :=
  let w := max (max (max (bitLen x) (bitLen y)) (16 * b)) 1
  let r := 2 ^ w - 1
  let x0 := x % 2
  let y0 := y % 2
  let xf := (((x ^^^ (y <<< 2)) ^^^ MIX) ||| 1)
    ^^^ (x0 <<< 11) ^^^ (x0 <<< 23) ^^^ (x0 <<< 41)
  let yf := (((y ^^^ (x <<< 1)) ^^^ ADD) ||| 1)
    ^^^ (y0 <<< 7) ^^^ (y0 <<< 19) ^^^ (y0 <<< 37)
  let mixed := (((x + y + ADD) * xf * yf)
    ^^^ (y >>> 7) ^^^ (x >>> 19) ^^^ ((x * SPREAD) >>> 3)) % r
  let folded := (mixed * ((((mixed ^^^ (x <<< 1)) ^^^ (y <<< 3)) ^^^ ADD) ||| 1))
    ^^^ (mixed >>> 17) ^^^ (x >>> 11) ^^^ ((x * SPREAD) >>> 5)
  folded % r

/-- `_finalize(s, ℓ, b)`. -/
def finalize (s ℓ b : Nat) : Nat := mixFold s ((ℓ <<< 64) ||| FINAL_TAG) b

/-- The published single-block digest H. -/
def published (B : Nat) (x : Nat × Nat) : Nat :=
  finalize (digest B x) (8 * x.1) B

def table (B : Nat) : Std.HashMap Nat (Nat × Nat) :=
  (domain B).foldl (fun t x => t.insert (published B x) x) {}

/-- Every message decodes back to itself, and κ is never negative. -/
def certificate (B : Nat) : Bool :=
  let t := table B
  (domain B).all fun x =>
    decide (t[published B x]? = some x) && decide (0 ≤ kappa B x.1 x.2)

theorem certificate_inj (B : Nat) (hc : certificate B = true) :
    ∀ x ∈ domain B, ∀ y ∈ domain B, published B x = published B y → x = y := by
  intro x hx y hy h
  have hall := List.all_eq_true.mp hc
  have h1 := of_decide_eq_true (Bool.and_eq_true _ _ ▸ hall x hx).1
  have h2 := of_decide_eq_true (Bool.and_eq_true _ _ ▸ hall y hy).1
  rw [h] at h1
  rw [h1] at h2
  exact Option.some.inj h2

/-- The published digest is injective on every message of at most 2 bytes (B = 2). -/
theorem published_injective_M2 :
    ∀ L₁ n₁ L₂ n₂, L₁ ≤ 2 → n₁ < 256 ^ L₁ → L₂ ≤ 2 → n₂ < 256 ^ L₂ →
      published 2 (L₁, n₁) = published 2 (L₂, n₂) → L₁ = L₂ ∧ n₁ = n₂ := by
  intro L₁ n₁ L₂ n₂ h1 h1' h2 h2' h
  have := certificate_inj 2 (by native_decide) _ (mem_domain.mpr ⟨h1, h1'⟩)
    _ (mem_domain.mpr ⟨h2, h2'⟩) h
  exact Prod.mk.inj this

end FactHashLean.Published

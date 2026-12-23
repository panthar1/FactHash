/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.

XorFinite — FactHash.py's single-block map up to the 2011 XOR step, and the
finite message domains M_B.

Model (FactHash.py, single block, B-byte blocks, message of L ≤ B bytes, value n₀):
  N     = L·256^B + body,  body = n₀·256^(B−L)  (L = 0: 0x80·256^(B−1))
  s, p  = n₀, 1;  (s, p) ↦ (s·u_k + p, s) for k = m..1  (u_k from the
          factoradic digits of N);  κ = s − (2m·n₀ + 1)
  X     = κ XOR T,  T = the 2L-hex-digit message tiled to κ's hex width
          (L = 0: X = κ)

`digest` below is X.  X is never published, even for one block: FactHash.py
publishes H = _finalize(X, 8L, B), one more mix with the length as tag in a
ring of at least 16B bits; that step and the injectivity certificates for H
are in `Published`.
-/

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
  let rec loop : Nat → Nat → Int → Int → Int
    | 0, _, acc, _ => acc
    | k + 1, rem, acc, prev =>
      let c := rem / fact (k + 1)
      let u : Int := (m + 1) * c + (k + 1) + 1
      loop k (rem - c * fact (k + 1)) (acc * u + prev) acc
  loop m N n0 1 - (2 * n0 * m + 1)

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

theorem mem_domain {B L n : Nat} : (L, n) ∈ domain B ↔ L ≤ B ∧ n < 256 ^ L := by
  simp [domain, List.mem_flatMap, List.mem_map, List.mem_range]
  omega

end FactHashLean.XorFinite

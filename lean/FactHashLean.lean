/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.

FactHashLean — Lean 4 formalization for papers/FactHash-Short-Proof.pdf:

1. Injective length-prefixed block padding (C8)
2. (Historical) constant XOR H=κ⊕B inj. iff κ is — digest is now H=κ
3. Factoradic / UniqueVal; at most one n₀ per UniqueVal list
4. κ ≡ 2n + S_m − 1 (mod m+1); same-m seed spacing (KappaCongruence)
5. Per-length injectivity ⇒ |κ⁻¹(h)| ≤ B+1 (conditional)
6. Exhaustive-search necessity; finite-domain evidence bridge
7. Large-block digest envelope within 1/t of 3× the input (Expansion)

Claim package: κ-injectivity on every single-block M_B
(same-m + Lemma 28 / all-B / gap-2; see CStarInjectivity).
`CStarInjectivity` now holds quantified Lemma 7 / gap-2 / abutting
theorems (not only decide samples). Full face enumeration lives in
`proofs/injectivity-attempt.md` with `proofs/run_injectivity_proof.py`.
-/
import FactHashLean.NatLemmas
import FactHashLean.Basic
import FactHashLean.Factoradic
import FactHashLean.UniqueVal
import FactHashLean.Mix
import FactHashLean.Pad
import FactHashLean.Bound
import FactHashLean.Preimage
import FactHashLean.Digest
import FactHashLean.CStarBasic
import FactHashLean.CStarND
import FactHashLean.CStarH2
import FactHashLean.CStarH3Top
import FactHashLean.CStarH3Deep
import FactHashLean.CStarPort
import FactHashLean.CStarTopTwo
import FactHashLean.CStarH4
import FactHashLean.CStarCrossM
import FactHashLean.CStarInjectivity
import FactHashLean.Evidence
import FactHashLean.Expansion
import FactHashLean.XorStructure
import FactHashLean.XorAffine
import FactHashLean.XorMod3
import FactHashLean.XorSuccTwoAdic
import FactHashLean.XorTwoBlock
import FactHashLean.XorBirthday

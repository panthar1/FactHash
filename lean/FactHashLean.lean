/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.

FactHashLean — Lean 4 formalization for papers/FactHash-Unique-Preimage.pdf:

1. Injective length-prefixed block padding (C8)
2. Factoradic uniqueness; UniqueVal injectivity
3. XOR with a constant mask: H injective iff κ is (Digest)
4. Message-dependent XOR: collision iff, invariant/decoder criteria
   (XorReduction); tiled mask XOR-linear (XorTile); mod-3 tile form (XorMod3);
   width-loss condition (XorWidth)
5. The final mix `_finalize` and the published digest H = Fin(κ ⊕ T)
   (Published); H is injective on M_1 (PublishedM1), M_2 (Published) and
   M_3 (PublishedM3, built separately: about an hour and a half).  Every message takes
   the final mix, one block included.
6. Unique preimages ⇒ exhaustive search is necessary (Preimage); finite-domain
   evidence bridge (Evidence)

`XorFinite.digest` and the Xor* lemmas are about X = κ ⊕ T, the value before
the final mix.  Injectivity of H on every single-block M_B is not proved.
-/
import FactHashLean.NatLemmas
import FactHashLean.Basic
import FactHashLean.Factoradic
import FactHashLean.UniqueVal
import FactHashLean.Pad
import FactHashLean.Preimage
import FactHashLean.Digest
import FactHashLean.Evidence
import FactHashLean.XorFinite
import FactHashLean.Published
import FactHashLean.PublishedM1
import FactHashLean.XorReduction
import FactHashLean.XorTile
import FactHashLean.XorMod3
import FactHashLean.XorWidth

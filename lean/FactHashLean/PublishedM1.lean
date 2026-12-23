/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.

PublishedM1 — the published digest of FactHash.py is injective on M_1
(all 257 messages of at most 1 byte, B = 1).

Same certificate as `Published.published_injective_M2`, one size down.  At
B = 1 the 64-bit length tag is wider than the 16-bit ring floor.
-/
import FactHashLean.Published

namespace FactHashLean.Published

open FactHashLean.XorFinite

/-- The published digest is injective on every message of at most 1 byte (B = 1). -/
theorem published_injective_M1 :
    ∀ L₁ n₁ L₂ n₂, L₁ ≤ 1 → n₁ < 256 ^ L₁ → L₂ ≤ 1 → n₂ < 256 ^ L₂ →
      published 1 (L₁, n₁) = published 1 (L₂, n₂) → L₁ = L₂ ∧ n₁ = n₂ := by
  intro L₁ n₁ L₂ n₂ h1 h1' h2 h2' h
  have := certificate_inj 1 (by native_decide) _ (mem_domain.mpr ⟨h1, h1'⟩)
    _ (mem_domain.mpr ⟨h2, h2'⟩) h
  exact Prod.mk.inj this

end FactHashLean.Published

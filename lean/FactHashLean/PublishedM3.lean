/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.

PublishedM3 — the published digest of FactHash.py is injective on M_3
(all 16,843,009 messages of at most 3 bytes, B = 3).

Same certificate as `Published.published_injective_M2`, one size up.  Kept
in its own file because the `native_decide` check takes about an hour.
-/
import FactHashLean.Published

namespace FactHashLean.Published

open FactHashLean.XorFinite

set_option maxHeartbeats 0 in
theorem certificate_M3 : certificate 3 = true := by native_decide

/-- The published digest is injective on every message of at most 3 bytes (B = 3). -/
theorem published_injective_M3 :
    ∀ L₁ n₁ L₂ n₂, L₁ ≤ 3 → n₁ < 256 ^ L₁ → L₂ ≤ 3 → n₂ < 256 ^ L₂ →
      published 3 (L₁, n₁) = published 3 (L₂, n₂) → L₁ = L₂ ∧ n₁ = n₂ := by
  intro L₁ n₁ L₂ n₂ h1 h1' h2 h2' h
  have := certificate_inj 3 certificate_M3 _ (mem_domain.mpr ⟨h1, h1'⟩)
    _ (mem_domain.mpr ⟨h2, h2'⟩) h
  exact Prod.mk.inj this

end FactHashLean.Published

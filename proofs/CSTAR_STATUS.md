- SCOPE: Plan 1→5. Lean-ready fixes.
- DONE H3 seals; port 4–8; top-two Thm 18D (`CStarTopTwo`).
- DONE Hamming ≥4 Lemma 27 (note + `CStarH4.lean`).
- DONE cross-m Lemma 28 for **all B** (note + `CStarCrossM.lean`):
  factorial identity, subfactorial `cGap`, floor T-lift,
  lattice odd(i!)|u, half-fact, L-divisibility;
  2-adic floor skips (B>L); top-digit c_{m+1}=1; U_1=2;
  mod-4 / pure floor-2 / W-knife / seed G0 (same-L);
  double-face CRT; ND-X;
  **all-B**: ≤2 factorials in M_B; abutting vacuous;
  ≤1-factorial ⇒ m'∈{m,m+1};
  **gap-2 knife**: n=O(m) budget + gcd elimination /
  Diophantine remainder (`_seal_cross_m_allB.py`,
  `_seal_cross_m_gap2.py`).
  Leftover (0): none.
- DONE Lean depth: `CStarInjectivity.lean` quantified structure
  (Lemma 7; `crossM_boundary_id`; `gap2_spine` =
  elim + `(m+1)!>(m+1)^4`; abutting odd(10!);
  `kappa_injectivity_structure`;
  `simplified_no_gap_ge_3_in_length_class`) + Evidence sync;
  runner `proofs/run_injectivity_proof.py`.
- DONE note: **Simplified architecture** (4-branch map) + gap-2
  spine rewrite in Lemma 28(vii).
- DONE papers in `papers/`: Unique-Preimage §injection (human-readable);
  Short-Proof injectivity sketch; READMEs synced.
- AXIOM BAR: only propext / Quot.sound / Classical.choice.
  Kernel `decide` only — never `native_decide`.
- RULE: when a seal is Lean-ready, land Lean in the same pass.
- NEXT: optional face-by-face ports of note-sealed orthotopes
  (not an injectivity leftover).

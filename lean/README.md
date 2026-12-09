# FactHashLean

Lean 4 Lake project for combinatorial lemmas in
[`papers/FactHash-Short-Proof.pdf`](../papers/FactHash-Short-Proof.pdf)
and the κ-injectivity write-up in
[`papers/FactHash-Unique-Preimage.pdf`](../papers/FactHash-Unique-Preimage.pdf).

No mathlib — Lean **4.36** core only (`lean-toolchain`).

### Author’s note

I am not a mathematician by trade. These lean proofs
were produced with AI assistance, and as best as I can judge, accurate. Inspect the theorems, run `lake build` /
`lake env lean Axioms.lean`, and judge for yourself.

## Status

**Claim package:** κ-injectivity on every single-block \(\mathcal{M}_B\)
(same-\(m\) + Lemma 28 / all-\(B\) / gap-2). Note leftovers = 0; see
[`proofs/CSTAR_STATUS.md`](../proofs/CSTAR_STATUS.md).

**In Lean today**

- Core pad / factoradic / UniqueVal / mix / digest / preimage bounds
- Digest envelope within \(1/t\) of \(3\times\) the input bit length
  for large blocks (`Expansion`)
- Quantified Lemma 7 / gap-2 spine / abutting / closedness markers
  (`CStarInjectivity`)
- Large decide-sample libraries for H2–H4 / cross-\(m\) (`CStar*`)
- Axiom bar: only `propext` / `Quot.sound` / `Classical.choice`
  (no `sorry`; kernel `decide` only — never `native_decide`)

**Outside the kernel** (Python seals + research note)

- Full face / orthotope enumerations and Diophantine knife certificates
- Driver: [`proofs/run_injectivity_proof.py`](../proofs/run_injectivity_proof.py)
- Case tree: [`proofs/injectivity-attempt.md`](../proofs/injectivity-attempt.md)
- Module map detail: [`proofs/LEAN_PACKAGE.md`](../proofs/LEAN_PACKAGE.md)

Finite-domain exhaustion of \(H\) itself stays in
[`FactHash_Tests.py`](../FactHash_Tests.py).

## Build

```bash
cd lean
lake build
lake env lean Axioms.lean      # curated theorem list
lake env lean AuditAll.lean    # every FactHashLean.* theorem in env
```

Windows helper: `build_and_audit.ps1`.

## Map to the papers / note

| Claim | Lean theorem / module |
|-------|------------------------|
| Injective pad | `padBlock_injective` (`Pad`) |
| Digest \(H=\kappa\) | `digest_inj_iff_kappa_inj` (`Digest`) |
| Factoradic uniqueness | `factoradic_unique` (`Factoradic`) |
| UniqueVal injectivity | `uniqueVal_injective` (`UniqueVal`) |
| ≤1 \(n_0\) per UniqueVal list | `atMostOne_n0_per_fibre` (`Mix`) |
| Conditional \(B+1\) bound | `conditional_multiplicity_le_B_plus_one` (`Bound`) |
| Exhaustion logic | `injective_on_mem_of_nodup_image` (`Evidence`) |
| \(\lvert\mathcal{M}_B\rvert=(256^{B+1}-1)/255\) | `domainSize` / `exhaustiveDomainSize_B*` (`Evidence`) |
| Search necessary if injective | `exhaustive_needed_for_guaranteed_recovery` (`Preimage`) |
| Unit-Δ / ND samples (H2–H3) | `CStarBasic` … `CStarPort` |
| Top-two Thm 18D | `CStarTopTwo` |
| Hamming ≥4 Lemma 27 | `CStarH4` |
| Cross-\(m\) Lemma 28 samples | `CStarCrossM` (`crossM_gap2_closed`, L-div, ND-X, …) |
| Lemma 7 / gap-2 spine / abutting | `gap2_spine`, `kappa_injectivity_structure` (`CStarInjectivity`) |
| Same-\(m\) + cross-\(m\) leftovers 0 | `kappa_injectivity_closed_marker` (`CStarInjectivity`) |
| Envelope within \(1/t\) of \(3\times\) input bits | `expansion_ratio_within` (`Expansion`) |
| Full-length \(\kappa\) under that envelope | `kappaFull_le_digestEnvelope` (`Expansion`) |
| Phase-0: collision \(\Rightarrow a\equiv b\pmod{2^{v_2(m+1)}}\) | `phase0_collision_low_bits` (`XorSuccTwoAdic`) |
| \(T_w(n)\bmod 3\) closed form (\(L=2\)) | `tiledMask_two_mod_three_width` (`XorMod3`) |
| \(\kappa\) mod \(m+1\) → XOR only via \(2^{v_2(m+1)}\) | `xor_low_bits_of_kappa_mod` (`XorAffine`) |
| Mod-5 Top2 kill is false | `not_top2_L1_mod_five_kill` (`XorBirthday`) |

Same-\(m\) residue / spacing (`kappa_mod_succ_m`, `same_m_collision_seed_spacing`)
lives in `KappaCongruence.lean` (with leading-digit geometry in
`Orthotope.lean`). Those two files are **not** yet imported by
`FactHashLean.lean`, so they are off the default `lake build` / axiom audit
path until wired.

## Layout

Default library root: `FactHashLean.lean` (imports everything below except
`KappaCongruence`, `Orthotope`, and the deprecated `CStarRoadmap` stub).

```
FactHashLean/
  NatLemmas.lean         # Nat cancel / assoc helpers
  Basic.lean             # fac, evalDigits
  Factoradic.lean        # factoradic_unique
  UniqueVal.lean         # uniqueVal_injective
  Mix.lean               # Horner mix; ≤1 n₀ per fibre
  Pad.lean               # C8 length-prefix injectivity
  Bound.lean             # conditional B+1
  Digest.lean            # H ↔ κ
  Preimage.lean          # exhaustive-search necessity
  Evidence.lean          # |M_B| closed form; exhaustion bridge
  Expansion.lean         # digest envelope within 1/t of 3× input bits
  CStarBasic.lean        # slotU / unit-Δ core
  CStarND.lean           # ND8 / ND10–12 sample constants
  CStarH2.lean           # Lemmas 24–25; cGap / oddPart / v2
  CStarH3Top.lean        # C★; Case I/II; ND1 / ND12 band
  CStarH3Deep.lean       # T-lift; Wilson; ND9–10
  CStarPort.lean         # viii.f packaging
  CStarTopTwo.lean       # Thm 18D
  CStarH4.lean           # Lemma 27
  CStarCrossM.lean       # Lemma 28 decide samples / all-B markers
  CStarInjectivity.lean  # quantified Lemma 7 / gap-2 / abutting / closed
  KappaCongruence.lean   # same-m residue (not yet in root import)
  Orthotope.lean         # leading-digit face (not yet in root import)
  CStarRoadmap.lean      # deprecated stub pointers (off audit)
  XorReduction.lean      # general message-dependent XOR masks
  XorTile.lean           # tiled mask; exact collision condition
  XorStructure.lean      # low-bit / width-gap / Top2 / period sieves
  XorAffine.lean         # κ mod (m+1) → XOR only through 2^{v₂(m+1)}
  XorMod3.lean           # L=2 tiledMask mod 3 closed form
  XorSuccTwoAdic.lean    # phase0_collision_low_bits / 256^L | m+1 kill
  XorTwoBlock.lean       # parity / mod-3 collision kills
  XorBirthday.lean       # Top2 certificates; mod-5 kill refuted
  XorFinite.lean         # H injective on M_2 (native_decide)
  XorFiniteM3.lean       # H injective on M_3 (native_decide)
  XorSyndrome.lean       # syndrome helpers

Axioms.lean              # curated axiom audit
AuditAll.lean            # full-env axiom audit
```

# FactHashLean

Lean 4 Lake project for the combinatorial lemmas in
[`papers/FactHash-Unique-Preimage.pdf`](../papers/FactHash-Unique-Preimage.pdf).

No mathlib — Lean **4.36** core only (`lean-toolchain`).

### Author’s note

I am not a mathematician by trade. These lean proofs
were produced with AI assistance, and as best as I can judge, accurate. Inspect the theorems, run `lake build` /
`lake env lean Axioms.lean`, and judge for yourself.

## Status

**Not proved:** injectivity of the digest on every single-block \(\mathcal{M}_B\).
The papers give the evidence that it is likely; nothing here claims it.

**What "digest" means here.** `FactHash.py` publishes \(H=\mathrm{Fin}(X)\),
where \(X=\kappa\oplus T\) is the 2011 XOR step and \(\mathrm{Fin}\) is one
more `_finalize` mix of \(X\), tagged with the message length, in a ring of
at least \(16B\) bits. Every message takes it, a one-block message included:
\(X\) itself is never published. `XorFinite.digest` and the `Xor*` lemmas are about \(X\).
`Published` models `_mix_fold` / `_finalize` operation for operation, and
the finite certificates are about the published \(H\).

**In Lean today**

- Pad / factoradic / UniqueVal / constant-XOR / preimage-search lemmas
  (axiom bar: only `propext` / `Quot.sound` / `Classical.choice`; no `sorry`)
- General message-dependent XOR facts (`XorReduction`), the exact
  same-width collision condition (`XorTile`), the width-loss and
  leading-period force lemmas (`XorWidth`) and the \(L=2\) tile mod 3 (`XorMod3`)
- Finite certificates: the published \(H\), final mix included, is injective
  on \(\mathcal{M}_1\) (`PublishedM1`), \(\mathcal{M}_2\) (`Published`) and
  \(\mathcal{M}_3\) (`PublishedM3`).
  These use `native_decide`, so they also trust the compiled evaluator
  (`Lean.ofReduceBool`)

[`FactHash_Tests.py`](../FactHash_Tests.py) re-checks the same domains in
Python.

## Build

```bash
cd lean
lake build                              # default library (includes the M_1 and M_2 certificates)
lake build FactHashLean.PublishedM3     # M_3 certificate (about an hour and a half)
lake env lean Axioms.lean               # curated axiom audit
```

Windows helper: `build_and_audit.ps1`.

## Map to the papers

| Claim | Lean theorem / module |
|-------|------------------------|
| Injective pad | `padBlock_injective` (`Pad`) |
| Factoradic uniqueness | `factoradic_unique` (`Factoradic`) |
| UniqueVal injectivity | `uniqueVal_injective` (`UniqueVal`) |
| Constant XOR: \(H\) injective iff \(\kappa\) is | `digest_inj_iff_kappa_inj` (`Digest`) |
| Message-dependent XOR collision iff | `xdigest_eq_iff` (`XorReduction`) |
| Same-width collision \(\iff \kappa_a\oplus\kappa_b = T_w(a\oplus b)\) | `digest_collision_iff` (`XorTile`) |
| Width-gap condition | `collision_width_gap` (`XorWidth`) |
| Leading periods \(n\), \(n\|n\), \(n\|n\|n\) | `collision_forces_tile_prefix` / `_two_block_prefix` / `_three_block_prefix` (`XorWidth`) |
| Two-block \(\iff\) signature / limb form | `two_block_iff_signature_eq`, `two_block_iff_limb_xors`, `three_block_iff_of_two_block` (`XorWidth`) |
| Period-modulus kill | `no_collision_of_period_mod_ne`, `period_mod_iff_tail` (`XorWidth`) |
| \(T_w(n)\bmod 3\) closed form (\(L=2\)) | `tiledMask_two_mod_three_width` (`XorMod3`) |
| Published \(H\) injective on \(\mathcal{M}_1\) / \(\mathcal{M}_2\) / \(\mathcal{M}_3\) | `published_injective_M1` / `published_injective_M2` / `published_injective_M3` (`Published*`) |
| Exhaustion logic | `injective_on_mem_of_nodup_image` (`Evidence`) |
| \(\lvert\mathcal{M}_B\rvert=(256^{B+1}-1)/255\) | `domainSize` / `exhaustiveDomainSize_B*` (`Evidence`) |
| Search necessary if injective | `exhaustive_needed_for_guaranteed_recovery` (`Preimage`) |

## Layout

Default library root: `FactHashLean.lean` (imports everything below except
`PublishedM3`, which is built on its own).

```
FactHashLean/
  NatLemmas.lean         # Nat cancel / assoc helpers
  Basic.lean             # fac, evalDigits
  Factoradic.lean        # factoradic_unique
  UniqueVal.lean         # uniqueVal_injective
  Pad.lean               # C8 length-prefix injectivity
  Digest.lean            # constant XOR mask: H ↔ κ
  Preimage.lean          # exhaustive-search necessity
  Evidence.lean          # |M_B| closed form; exhaustion bridge
  XorReduction.lean      # general message-dependent XOR masks
  XorTile.lean           # tiled mask; exact collision condition
  XorWidth.lean          # width loss; leading-period / period-modulus force lemmas
  XorMod3.lean           # L=2 tiledMask mod 3 closed form
  XorFinite.lean         # model up to X = κ ⊕ T; the domains M_B
  Published.lean         # _mix_fold / _finalize; published H injective on M_2 (native_decide)
  PublishedM1.lean       # published H injective on M_1 (native_decide)
  PublishedM3.lean       # published H injective on M_3 (native_decide)

Axioms.lean              # curated axiom audit
AuditAll.lean            # full-env axiom audit (flags only the native_decide
                         # certificates published_injective_M1 / _M2)
```

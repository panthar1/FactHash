# FactHash proofs

Research note, seals, and runnable certificates for current
[`FactHash.py`](../FactHash.py): **κ-injectivity on every `M_B`**
(same-`m` + Lemma 28 / all-B / gap-2).

Published LaTeX / PDF write-ups live in [`../papers/`](../papers/).

## Documents

| File | Description |
|------|-------------|
| [../papers/FactHash-Unique-Preimage.pdf](../papers/FactHash-Unique-Preimage.pdf) | Full write-up |
| [../papers/FactHash-Short-Proof.pdf](../papers/FactHash-Short-Proof.pdf) | Short form |
| [injectivity-attempt.md](injectivity-attempt.md) | Research note (Lemma 28 / all-B) |
| [CSTAR_STATUS.md](CSTAR_STATUS.md) | Seal / Lean status checklist |

## Runnable proof

```bash
# Core seals (all-B + gap-2 + diff-L)
py -3 proofs/run_injectivity_proof.py --seals-only-core

# Full structural seal checklist
py -3 proofs/run_injectivity_proof.py

# Seals + lake build + FactHash_Tests --quick
py -3 proofs/run_injectivity_proof.py --full
```

Lean: [`../lean/`](../lean/) (`CStarInjectivity.lean`).
Tests: `py -3 FactHash_Tests.py --quick`.

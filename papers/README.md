# FactHash papers

LaTeX / PDF write-ups for the combinatorial claims on current
[`FactHash.py`](../FactHash.py).

| File | Description |
|------|-------------|
| **[FactHash-Unique-Preimage.pdf](FactHash-Unique-Preimage.pdf)** | Full write-up (human-readable injection proof; XOR step; multi-block fold) |
| [FactHash-Short-Proof.pdf](FactHash-Short-Proof.pdf) | Short form |
| `*.tex` | Sources |

Research note and seals stay in [`../proofs/`](../proofs/)
(`injectivity-attempt.md`, `run_injectivity_proof.py`).
Lean: [`../lean/`](../lean/).

## Rebuild PDFs

```bash
cd papers
pdflatex FactHash-Unique-Preimage.tex
pdflatex FactHash-Unique-Preimage.tex
pdflatex FactHash-Short-Proof.tex
pdflatex FactHash-Short-Proof.tex
```

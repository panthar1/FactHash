# FactHash paper

LaTeX / PDF write-up for the combinatorial claims on current
[`FactHash.py`](../FactHash.py).

| File | Description |
|------|-------------|
| **[FactHash-Unique-Preimage.pdf](FactHash-Unique-Preimage.pdf)** | The paper (why injectivity is likely; XOR step and final mix; multi-block fold) |
| [`FactHash-Unique-Preimage.tex`](FactHash-Unique-Preimage.tex) | Source |

Lean: [`../lean/`](../lean/).

## Rebuild the PDF

```bash
cd papers
pdflatex FactHash-Unique-Preimage.tex
pdflatex FactHash-Unique-Preimage.tex
```

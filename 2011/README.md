# FactHash 2011 (historical)

Original **2011** Python 2 sources and the public challenge, kept for comparison
with the maintained Python 3 implementation in the repo root.

| File | Role |
|------|------|
| `FactHash.py` | 2011 algorithm |
| `test.py` | 2011 example helpers |
| `CHALLENGE.md` | Historical preimage/collision challenge (outdated vs 2026) |

In 2011 the design was released with a challenge because unique preimages were
**believed** but **not proved**. The 2011 code already included the important
mix term $2 n_0 m + 1$ in $\kappa = M_0 - (2 n_0 m + 1)$. What was really
needed to turn that into proofs was **injective block padding** (the old
trailing-`0` fill was not 1–1) together with keeping that $2 n_0 m + 1$
algebra — those are what the current root proofs rest on. The
message-dependent XOR combiner here was never shown to preserve uniqueness
and is not part of the proved 2026 map.

The challenge digest remains a historical target under **this** folder’s
`FactHash.py` only.

```bash
cd 2011
py -2   # if you still have Python 2
# then: from FactHash import FactHash
```

Do not confuse these files with the current root `FactHash.py` (C8 pad, full
$\kappa$ digest, proved lemmas in [`papers/`](../papers/), [`proofs/`](../proofs/),
and [`lean/`](../lean/)).

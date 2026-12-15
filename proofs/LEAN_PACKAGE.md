# Lean package map (H2 / H3 C★)

Axiom audit (`Axioms.lean` / `AuditAll.lean`) stays sorry-free.
Modules `CStarBasic` through `CStarPort` are wired into `FactHashLean.lean`.

## Module order

| Module | Contents | Depends on |
|--------|----------|------------|
| `CStarBasic` | `slotU`, `topPack`, `packGate`, unit-Δ Diophantine core | UniqueVal |
| `CStarND` | ND8 Wilson samples; ND12 endpoints; ND11 shapes; ND10 bound | CStarBasic |
| `CStarH2` | Lemmas 24–25: `cGap`, fuel `oddPart`/`v2Nat`; ND5–ND7 seal constants | CStarND |
| `CStarH3Top` | \(C^\star=N-t\); Case I/II constants; ND1 hits+\(v_2\); ND11/13 shapes; **ND12 full band 64..383** | CStarH2 |
| `CStarH3Deep` | \(T\)-lift \(v_2(F)\); Wilson \(B(k)\); ND9 gap-smooth list; ND10 \(\lvert\Delta N\rvert\) | CStarH3Top |
| `CStarPort` | viii.f: odd-part divide, Q-corridor, Φ-gap, neg-\(C^\star\) vs C8 | CStarH3Deep, Mix |
| `CStarTopTwo` | **Thm 18D:** head expand id.; `c8Head` \(v_2\ge 8\); ND-T samples | CStarPort |
| `CStarH4` | **Lemma 27:** odd(\(i!\)) budgets \(i\ge5\); Wilson/gap/ND-H4 bands | CStarTopTwo |
| `CStarCrossM` | **Lemma 28:** factorial id.; \(L\)-div; floor-2 W-knife; double-face; ND-X; all-B / gap-2 markers | CStarH4 |
| `CStarInjectivity` | **All-B κ-injectivity claim:** leftover counts 0; gap-2 elim samples; abutting / ≤2-factorial shapes | CStarCrossM |

## What Lean discharges vs note-seals

**Kernel `decide` / short proofs in-tree**
- Unit-Δ sign exclusion (`CStarBasic`)
- ND12: \(\mathrm{floor}_2\cdot 767>R_\bullet\) for all \(m\in[64,383]\)
- ND1: six hit absolutes, \(\max v_2=3\), \((m,c_m)\) list
- ND8: Wilson \(B(k)\) values + leading-vanishing residue samples
- ND10: \(\max\lvert\Delta N\rvert=5016\); \(U=(m+1)(c+1)\) algebra
- ND11/13: power-of-2 / \(m=2^\alpha u-1\) shape checks
- ND5–ND7 / ND9: sealed census constants and band lists (not orthotope re-runs)
- viii.f packaging: odd-part divide Bool, Q-corridor, Φ-gap, neg≠C8

**Note-sealed (no Lean orthotope re-enumeration)**
- ND2, ND3, ND4, ND4b emptiness; ND5 excess odd-part census; ND6/ND7
  emptiness/valuation; ND8 full residue inventory; ND9 leftovers empty;
  ND10 full \(d\mid\Delta N\) filter; ND11/13 Case II secondary empty

## Finite inventory IDs (viii.e)

ND1–ND13 as in `injectivity-attempt.md` (viii.e). Prefer kernel `decide`
over `native_decide`.

## Top-two (Thm 18D; ND-T)

Factorial head identity \(DH=(m-1)!\rho+e+DN_{\mathrm{deep}}+t\);
C8 requires \(H=B\cdot 256^B\) hence \(v_2\ge 8\); survivors with \(H>0\)
have \(v_2(H)<8\). Finite \((m,B)\) list for decide packaging.

## Cross-m (Lemma 28 Partial; floor T-lift + lattice + diff-L)

Factorial boundary identity \(\Phi-\Phi'=m!+s\); subfactorial gap
\(c_g=g\cdot!(g-1)\cdot(g+1)!\); floor congruence
\(\Phi\equiv-2n\pmod{\mathrm{odd}(i!)}\); half-fact
\(g!/2\mid(n+(m+1)\delta)\); lattice \(\mathrm{odd}(i!)\mid u\) and
same-\(L\) \(L\)-divisibility \(\mathrm{odd}(g!)\mid L\) (kills the
\(c_g\)-window); top-digit face \(c_{m+1}=1\) with
\(\Phi'=2n'(\pi'-1)+R'\), \(\pi'\ge(m+1)!\); double-face
\(\delta=m!+e-r\) when \(\mathrm{depth}_m<m!\); model \(e>0\) via
\(m!\cdot((m+1)!-1)\) residue-disjointness (\(m\le 10\)); floor-2
W-knife (\(A'=W m!\), \(W=2(m+2)^2\pi'_{\mathrm{mid}}\)) closing hard
same-\(L\); ND-X for \(256^L\le 2^{16}\); different-\(L\) has
\(m'\in\{m,m+1\}\) on the ≤1-factorial regime (all \(B\)); all-B
≤2 factorials / abutting; gap-2 Diophantine knife
(`_seal_cross_m_gap2.py`).

## Still open

- Optional: promote individual Lemma 28 seals from `decide` markers to
  full tactic proofs (claim package already records leftovers = 0).

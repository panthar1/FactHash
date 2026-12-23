# FactHash

FactHash is a hashing algorithm originally conceived in **2011** and updated in **2026** (see the **[paper](papers/FactHash-Unique-Preimage.pdf)**) — what sets it apart from typical hashes (SHA-2, SHA-3, …) is a **fixed-length block input** (the block size $B$ is itself **variable** — choose any security amount you want via `BLOCK_SIZE_BYTES`; default 256 bytes) with an **output digest 2× to 4× the size of the block**: once $B$ is chosen, every input block is that width after padding, and every message, a one-block message included, ends with one final mix. The digest is that whole value, not a truncated tag. The 2011 release did not yet use injective padding and had some minor implementation bugs; the 2026 revision fixes those with AI assistance. Structurally the most important part of the algorithm is maintained: turn a message into a large integer using the **factorial number system** (factoradic), then mix those digits into a single digest.

FactHash is **not proved injective** for every block size, but it is very likely injective: distinct single-block messages are expected to give distinct digests. The published digest is **proved in Lean to be collision-free on $\mathcal{M}_1$, $\mathcal{M}_2$ and $\mathcal{M}_3$** (all 257 messages of up to 1 byte; all 65,793 of up to 2 bytes; all 16.8 million of up to 3 bytes). For larger blocks the evidence is structural and statistical: every message gets a different multiplier list, every digit is amplified through the whole mix, and the digest is 2× to 4× as wide as the block. If digests behaved like random values of their width, the expected number of colliding pairs would be about $2^{-33}$ at 4-byte blocks, $2^{-116}$ at 16-byte blocks and $2^{-237}$ at 32-byte blocks. See the [paper](papers/FactHash-Unique-Preimage.pdf), section *Why injectivity is likely*.

#### With FactHash, you choose your own security level based on your needs!

▶️ **Video: [Watch the FactHash video on YouTube](https://youtu.be/wFqWpkOi5n8)** *(click the thumbnail to play)*

<a href="https://www.youtube.com/watch?v=wFqWpkOi5n8"><img src="https://img.youtube.com/vi/wFqWpkOi5n8/hqdefault.jpg" alt="▶ Play video: FactHash" width="360"></a>

### FactHash Implementations

| Repository | Description |
|---|---|
| [FactHash (Python)](https://github.com/panthar1/FactHash) | Original Python implementation of FactHash, with proofs and paper |
| [FactHashJS](https://github.com/panthar1/FactHashJS) | JavaScript implementation of FactHash. |
| [FactHashJava](https://github.com/panthar1/FactHashJava) | Java implementation of FactHash. |
| [FactHashPHP](https://github.com/panthar1/FactHashPHP) | PHP implementation of FactHash. |
| [FactHashC](https://github.com/panthar1/FactHashC) | C implementation of FactHash. |
| [FactHashRust](https://github.com/panthar1/FactHashRust) | Rust implementation of FactHash. |

### How it works

**Step 1 — Pad.** Turn the message into one block-scale integer $N$, with the message length in the high bits so that different messages always give different $N$ (see [Block padding](#block-padding-injective) below).

**Step 2 — Factoradic digits.** Write $N$ in the factorial number system. Every $N \ge 0$ has exactly one expansion

```math
N = \sum_{k=1}^{m} c_k \cdot k!
```

with $0 \le c_k \le k$ (classical factorial number system: Laisant; Knuth, TAOCP Vol. 2). FactHash takes the greedy digits $c_m,\ldots,c_1$.

**Step 3 — UniqueVal.** Encode each digit together with its place:

```math
U(c_k,k,m)=(m+1)c_k+k+1
```

Different (digit, place) pairs always give different values.

**Step 4 — Mix.** Fold those values into the message seed $n_0$ one at a time, each step multiplying by the next value and adding the previous result, then subtract $2 n_0 m + 1$:

```math
M_{m+1} = 1, \quad M_m = n_0, \quad M_{k-1} = M_k \cdot U(c_k,k,m) + M_{k+1}, \quad \kappa = M_0 - (2 n_0 m + 1)
```

Equivalently $\kappa = n_0(A-2m)+(C-1)$, where $A=K(u_m,\ldots,u_1)$ and $C=K(u_{m-1},\ldots,u_1)$ are continuants of the multipliers $u_k=U(c_k,k,m)$ (the numerators of the continued fraction they define). Since $A>2m$ and $C\ge 1$, $\kappa$ is always positive. This $\kappa$ is the keystream.

**Step 5 — XOR with the tiled message** (the 2011 combiner). Repeat the message's hex digits from the left until they reach the hex width of $\kappa$, and XOR:

```math
X = \kappa \oplus T, \qquad T = \text{message hex repeated and cut to the width of } \kappa
```

**Step 6 — Final mix.** $X$ is not published, even for a message of one block. One more `_mix_fold` mixes in a final block made of the message bit length $8L$ above a fixed 64-bit tag:

```math
H = \mathrm{Fin}(X) = \texttt{\_finalize}(X,\,8L,\,B) = \texttt{\_mix\_fold}\bigl(X,\ (8L \ll 64) \mid \mathrm{TAG},\ B\bigr)
```

The ring is $2^{w}-1$ with $w = \max(\mathrm{bitlen}\,X,\ \mathrm{bitlen}\,\mathrm{tag},\ 16B)$, so the digest $H$ is 2× to 4× the block size: 1,024 to about 1,550 hex digits at default $B=256$. (Blocks of 1–2 bytes come out wider, because the 64-bit tag is longer than the block.) A message longer than one block runs steps 1–5 on each block, chains the values $X$ together with `_mix_fold`, and then applies `_finalize` once at the end, with the same floor.

**Fixed-length block in (tunable $B$), $2\times$ to $4\times$ digest out.** The block size is a free security parameter (`BLOCK_SIZE_BYTES`; default **256 bytes / 2048 bits**) — raise it for a larger domain / stronger single-block regime. For a chosen $B$, every processed block is that fixed width after padding. A single-block digest is the whole ring value (4096 to about 6200 bits at default $B$), not a cut to $B$ bytes. Uniqueness claims target the single-block regime (`|M|` at most one block).

**Proved:** injective length-prefixed block padding; distinct messages give distinct UniqueVal multiplier lists; $\kappa$ is affine in the seed with slope $A-2m>0$, $\kappa$ is always positive, and given the multiplier list $n_0$ follows from $\kappa$ without search; if the digest is injective, black-box and valid-coefficient search cost exactly $|\mathcal{M}_B|$ (**equal to** message brute force); unrestricted factoradic enum is $\ge|\mathcal{M}_B|$; greedy factoradic on a known $N$ uses exactly $m$ divisions and $m$ multiplications ($\approx 300$ at $B=256$). **Proved for the XOR step** (about $X=\kappa\oplus T$, before the final mix; an equal-length collision of $X$ would also be one of $H$): the exact collision condition for every $B$ (two same-length messages with same-width $\kappa$ collide iff $\kappa(a)\oplus\kappa(b)$ equals the tiled $a\oplus b$); a collision between messages whose $\kappa$ widths differ by $j$ hex digits needs the top $j$ digits of the wider $\kappa$ to equal its own message's first $j$ hex digits; leading-period and period-modulus sieves on same-width collisions; and injectivity of the published $H$ on $\mathcal{M}_1$, $\mathcal{M}_2$ and $\mathcal{M}_3$ (Lean certificates, final mix included). **Checked exhaustively:** no collision of $\kappa$ or of the published $H$ on $\mathcal{M}_1,\mathcal{M}_2,\mathcal{M}_3$. **Not proved:** injectivity of $\kappa$ or of the digest on every $\mathcal{M}_B$ (the evidence is in *Why injectivity is likely*); that *every* algorithm is $\ge$ brute force.

### Block padding (injective)

Before factoradic digits, the implementation builds

```math
N = L \cdot 256^{B} + \mathrm{body}
```

with byte-length $L=|M|$ and a fixed-width $B$-byte body (message left-aligned; empty uses an `0x80` marker). That is **length-prefix encoding**: different $(L, \mathrm{msg})$ pairs cannot share $N$. Any $L \ge 1$ gives $N \ge 256^{B}$ (block-scale, not clustered near 0).

Padding **must** be injective for a hash construction; otherwise collisions exist independent of the mix. Length-inclusive padding is classical (**Ralph Merkle**, **Ivan Damgård**). The modern characterization of collision-preserving MD padding (injectivity as a basic requirement; suffix-freeness for classical MD) is due to **Mridul Nandi**, [IACR ePrint 2009/325](https://eprint.iacr.org/2009/325) (ACISP 2009). FactHash’s $N = L \cdot 256^{B} + \mathrm{body}$ follows that length-prefix idea. See also the usual [MD length-padding discussion](https://crypto.stackexchange.com/questions/1427/why-does-the-padding-in-merkle-damg%C3%A5rd-hash-functions-like-md5-contain-the-message-length). Lean: `padBlock_injective` in [`lean/FactHashLean/Pad.lean`](lean/FactHashLean/Pad.lean).

## Use in your project

FactHash is a single Python 3 module. There is no pip package yet — drop [`FactHash.py`](FactHash.py) into your project (keep [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE) with it under Apache-2.0), or clone the repo and put the repo root on `PYTHONPATH` / `sys.path`.

```bash
# option A: copy the algorithm file next to your code
cp FactHash.py /path/to/your/app/

# option B: clone and import from the repo root
git clone https://github.com/panthar1/FactHash.git
cd your-app
# then: PYTHONPATH=/path/to/FactHash py -3 your_script.py
```

Sample usage (tunable fixed-length block $B$, variable-length hex digest):

```python
from FactHash import FactHash

# Default block size B = 256 bytes (2048-bit blocks); change B for the security level you want
h = FactHash()

# String → variable-length hex digest (full κ)
digest = h.facthash_digest_string("This is a test str!")
print(digest)
print(f"{len(digest) * 4} bits")

# Integer message
print(h.facthash_digest_number(6912))

# Different B → different security / domain size (and typically a different digest length)
# (slower for large B; raise the factorial table in FactHash.py if needed)
h64 = FactHash(block_size_bytes=64)
print(h64.facthash_digest_string("short block demo"))
```

More examples: [`test.py`](test.py). Uniqueness / one-way suite: `py -3 FactHash_Tests.py --quick`.

### Author’s note

FactHash is a hashing algorithm I built in 2011 and updated in 2026 with the help of AI. I used multiple AI models to achieve this. In light of the cryptography problems we are experiencing, I took a look back at that 2011 design — this time with AI as a proof assistant, paper writer, and bug auditor for the original code.

I am not a mathematician or cryptographer by trade. I understood enough in 2011 to do the research, design, and release FactHash (and to leave an open challenge) — but I could not reasonably produce a formal paper at the time; that write-up skillset came later, with AI assistance for the proofs and Lean. I always suspected it was as secure as a hashing algorithm can be in the sense that mattered to me: one digest, one message — so recovering `M` means searching. Finding the factoradic coefficients from the digest alone is the same kind of search: those coefficients biject with the padded message, so guessing them is no cheaper than brute-forcing `M` itself (and once you have the right coefficient list, recovering the seed is easy arithmetic). The proofs and tests in this repo are the formal write-up of that case: if digests are unique, there is nothing smarter than exhaustive search in the black-box model — and no hash can force the attacker to do *more*. Uniqueness itself is not proved for every block size. It is proved for blocks of up to 3 bytes, and the papers explain why a collision at larger sizes is astronomically unlikely. Asymptotic one-wayness remains open.

## Proofs

Mathematical write-up: what is proved about the construction, why each digest very likely has exactly one message, and why recovering `M` from a unique digest requires exhaustive search.

- **[Paper (PDF)](papers/FactHash-Unique-Preimage.pdf)** · [LaTeX](papers/FactHash-Unique-Preimage.tex)
- [Papers](papers/) · [Lean 4 formalization](lean/) (`cd lean && lake build`) · [machine-checked suite](FactHash_Tests.py) (`py -3 FactHash_Tests.py --quick`)

## License

**Apache License 2.0** — see [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE).

The 2011 release used the GPL. The project has been **relicensed to Apache-2.0** so others can use and redistribute it more freely while keeping attribution to Bobby Kramer as the creator.

## Files

### Current (maintained, Python 3)

| File | Role |
|------|------|
| `FactHash.py` | Algorithm |
| `test.py` | Simple usage examples |
| [`FactHash_Tests.py`](FactHash_Tests.py) | Machine-checked uniqueness / one-way suite |
| [`FactHash_Attacks.py`](FactHash_Attacks.py) | Black-box attack suite on published $H=\mathrm{Fin}(\kappa\oplus T)$ (see [Attack suite](#attack-suite) below) |
| [`FactHash_Combiner_Tests.py`](FactHash_Combiner_Tests.py) | Attack suite on the multi-block fold `_mix_fold` (see [Attack suite](#attack-suite) below) |
| [`papers/`](papers/) | LaTeX / PDF paper ([PDF](papers/FactHash-Unique-Preimage.pdf)) |
| [`lean/`](lean/) | Lean 4: padding injectivity, factoradic / UniqueVal, preimage bounds, exhaustion logic, XOR-step lemmas, final mix, $\mathcal{M}_2$ / $\mathcal{M}_3$ certificates of the published digest |

### 2011 originals (historical, Python 2)

Kept in the [`2011/`](2011/) directory **for comparison** with the current implementation:

| File | Role |
|------|------|
| [`2011/FactHash.py`](2011/FactHash.py) | Original 2011 algorithm |
| [`2011/test.py`](2011/test.py) | Original 2011 example script |
| [`2011/CHALLENGE.md`](2011/CHALLENGE.md) | Historical preimage/collision challenge (2011 map; outdated) |
| [`2011/README.md`](2011/README.md) | Notes for that folder |

The 2011 release already had the core idea — factoradic digits, UniqueVal, a multiplicative mix and the $2 n_0 m + 1$ adjustment in $\kappa = M_0 - (2 n_0 m + 1)$ — and the open challenge assumed unique preimages. The most important missing piece was **injective block padding**, so distinct messages cannot share a padded $N$ (the old trailing-`0` fill was not 1–1). The 2011 tree is the historical source, not the current map.

### Other

| File | Role |
|------|------|
| `LICENSE` | Apache-2.0 (no extension — GitHub license detection) |
| `NOTICE` | Required Apache attribution notice (no extension) |
| `COPYRIGHT` | Copyright / relicensing note (no extension, with `LICENSE` / `NOTICE`) |
| `.gitignore` | Ignores Python cache, LaTeX build junk (`*.aux` / `*.log` / …), and Lean Lake output (`.lake/`, `*.olean`, …). Keeps `.tex` / `.pdf` / `.lean` sources. |

Root naming: legal/attribution files (`LICENSE`, `NOTICE`, `COPYRIGHT`) stay extensionless, matching Apache / GitHub convention.

## Test suite (current version)

[`FactHash_Tests.py`](FactHash_Tests.py) is separate from the algorithm. It machine-checks the claims in the [`papers/`](papers/) write-up: factoradic uniqueness, injective pad, the seed-affine mix, exhaustive collision checks on small domains, XOR-step sieves, prefix / linearity barriers, and black-box preimage bounds (exhaustive search necessary and optimal in that model when digests are unique — equal to / at least brute force for the analyzed attacks).

```bash
py -3 FactHash_Tests.py --quick     # fast subset
py -3 FactHash_Tests.py             # full suite (includes 2-byte exhaustion)
py -3 FactHash_Tests.py --demo      # short digest demos only
```

See also: **[papers/FactHash-Unique-Preimage.pdf](papers/FactHash-Unique-Preimage.pdf)**.

### Attack suite

[`FactHash_Attacks.py`](FactHash_Attacks.py) runs 128 attacks on the published digest. The best one saves **0.13 bits** of brute-force work at the default 256-byte block: a preimage costs about $2^{2046.9}$ tries instead of $2^{2047}$.

**Combiner.** [`FactHash_Combiner_Tests.py`](FactHash_Combiner_Tests.py) runs 286 checks on the multi-block fold and the final mix, including published attacks on iterated hashes (multicollisions, herding, length extension). All pass, and no attack finds a collision cheaper than the generic $2^{2048}$ at the default block.

## Lean 4 formalization

Lean does **not** prove injectivity for every block size. It models the whole published digest, final mix included, and proves it injective on $\mathcal{M}_1$, $\mathcal{M}_2$ and $\mathcal{M}_3$ (exhaustive certificates), plus the structural lemmas below for every $B$ (about $X=\kappa\oplus T$, before the final mix).

[`lean/`](lean/) proves the combinatorial lemmas from the [paper](papers/FactHash-Unique-Preimage.pdf): injective pad, factoradic / UniqueVal, the digest envelope for a constant mask, and exhaustive-search necessity / optimality when the digest is injective. For the final XOR step: [`XorTile.lean`](lean/FactHashLean/XorTile.lean) proves the tiled mask is XOR-linear and the exact collision condition for every $B$; [`XorReduction.lean`](lean/FactHashLean/XorReduction.lean) proves general reductions for message-dependent masks; [`XorWidth.lean`](lean/FactHashLean/XorWidth.lean) proves the width-gap digit cancellation, the leading-period force lemmas and the period-modulus sieve; [`XorMod3.lean`](lean/FactHashLean/XorMod3.lean) gives the $L=2$ mod-$3$ tile form; [`XorFinite.lean`](lean/FactHashLean/XorFinite.lean) models the block up to $X$. For the published digest: [`Published.lean`](lean/FactHashLean/Published.lean) models `_mix_fold` / `_finalize` operation for operation and proves $H$ injective on $\mathcal{M}_2$, [`PublishedM1.lean`](lean/FactHashLean/PublishedM1.lean) on $\mathcal{M}_1$, and [`PublishedM3.lean`](lean/FactHashLean/PublishedM3.lean) on $\mathcal{M}_3$, each by an exhaustive certificate (`native_decide`, so they are outside the standard-axiom audit; `PublishedM3` is built separately with `lake build FactHashLean.PublishedM3`, about an hour and a half). No mathlib — Lean 4.36 core only. Map and author’s note: [`lean/README.md`](lean/README.md).

**Install** [elan](https://github.com/leanprover/elan) (pulls the toolchain pinned in `lean/lean-toolchain`). On Windows, put `%USERPROFILE%\.elan\bin` on `PATH`.

```bash
cd lean
lake build
lake env lean Axioms.lean   # standard-axiom audit
```

A successful build means a complete, kernel-checked proof with no `sorry`. The axiom audit allows only Lean’s standard foundations (`propext`, `Quot.sound`, `Classical.choice`) — the same solidity bar used for major Lean formalizations — and rejects `sorryAx` or custom axioms. The $\mathcal{M}_1$ / $\mathcal{M}_2$ / $\mathcal{M}_3$ certificates use `native_decide` and are outside this audit; [`FactHash_Tests.py`](FactHash_Tests.py) re-checks the same domains in Python.

## 2011 version (comparison only)

The original 2011 Python 2 sources live under [`2011/`](2011/). They are preserved so you can compare behavior and structure with the maintained root `FactHash.py`.

```bash
cd 2011
py -2   # if you still have Python 2
# then: from FactHash import FactHash
```

**What 2011 already had.** Factoradic digits, UniqueVal, a multiplicative mix, and the $2 n_0 m + 1$ subtraction. 2011 also XORed $\kappa$ with the tiled message; the current `FactHash.py` keeps that XOR step and adds one final mix after it.

**What was really needed.** Injective length-prefixed padding ($N=L\cdot 256^{B}+\mathrm{body}$, after Nandi / MD). The 2011 trailing hex-`0` pad was *not* injective (short message vs zero-suffix twin; all-zero collapses). Without a 1–1 pad, collisions exist before the mix matters. With injective padding, distinct messages give distinct multiplier lists, which is where the likely-injectivity argument starts.

The maintained algorithm and proofs describe **current** `FactHash.py` only.

## Challenge

**2026 challenge** (current root `FactHash.py`, default block size 256 bytes). Full write-up: [`CHALLENGE.md`](CHALLENGE.md). Call the digest below `H(M)`:

```
H(M) = 29b3a12e893241d31f50f54693e3fb62cb3d7613f1669b74f79adc75125842149f55cdafc1360ecdb8e4dd2405c279208e3af0dd84d8d9bbb365c68da162423e660c463903ce501e6a958131f4027eef093129deb85c9061bfaaa4a3b1e2bfc0ade801f27e87e9a1110ccdb5bf5337d388e32de5ad4cdd0130c52fdfad2743b884109210b86d1a0da0ba1931d4c70930333e306d222d54984b59d8556e63ae7f55457427c9b6ab9eebab87240e59e6992d506a54f90f2b4201f547ccb71313575e43d58296ba75efe9fd27ce5f640d0fe99f90ef8990af13f0937993300f4eb367849010309d587bceececbcdcc803c03dc9f80ffbfd62685c0364bd1392b8879948711518ef1adfa33847ecf7011133ac4e8917a1405ead16809a7ced5d8977dfce61eaaba387653ebf2a521c42be1cb536aa0273dbb116d4c85d909adcfe833d13d5dba733fcfe40731d6b892dd0db39dc6c720c8bcaad426170439ce309c667e766fcae933f2d6b07823b8c67b219b9d841e31dae0a191325f8ef52b96da6e54aff5e983dd6a2cd44b8fce7f56d49856428e05c6f907dd2288a18aa7a2369f86edf9a7cf569e8349e93c2c521e2246a3f043c1fa50dba9ad4e0ccea73e3204e8ba25385bb91c51320b3b7be596ff3c6aa0088c91212af66d3f4af61754ff82d9d94fc351c1a92a60a7e1441e0c14e94e2da79827387e252602c27bac095f38f57ca5f269923a5a87fe6d1a53b1ef37c223861db628936dcf2262de56a9faa5bd6b7df16347fabb4dc
```

Find either:

- the original message `M` such that `facthash_digest_string(M) = H` under the **current** algorithm, or
- any other attack on that `H` (collision, second preimage, etc.) under the current code.

**Hint:** `M` is an ASCII string using characters found on a standard keyboard, shorter than one block.

I will also **still accept answers to the 2011 challenge** in [`2011/CHALLENGE.md`](2011/CHALLENGE.md) (that digest is under the historical 2011 implementation only — digests differ from 2026).

Please notify me if you find an answer to either challenge, and I will confirm promptly.

---

Thanks.  
Bobby Kramer

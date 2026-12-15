# FactHash

FactHash is a hashing algorithm originally conceived in **2011** and updated in **2026** — what sets it apart from typical hashes (SHA-2, SHA-3, …) is a **fixed-length block input** (the block size $B$ is itself **variable** — choose any security amount you want via `BLOCK_SIZE_BYTES`; default 256 bytes) with a **variable-length output digest**: once $B$ is chosen, every input block is that width after padding, and the resulting digest is the keystream $\kappa$ XORed with the message tiled to $\kappa$'s width (bit length grows with the mix), not a truncated fixed-width tag. The 2011 release did not yet use injective padding and had some minor implementation bugs; the 2026 revision fixes those with AI assistance. Structurally the most important part of the algorithm is maintained: turn a message into a large integer using the **factorial number system** (factoradic), then mix those digits into a single digest.

The FactHash keystream $\kappa$ has been [proven injective](https://github.com/panthar1/FactHash/blob/main/papers/FactHash-Unique-Preimage.pdf): distinct single-block messages give distinct $\kappa$. The published digest adds one final step, an XOR of $\kappa$ with the tiled message (the 2011 combiner), which stops a modular (CRT) attack that recovers messages from bare $\kappa$. **That last XOR step is not proved to preserve injectivity for $B\ge 4$.** It is **proved in Lean to be collision-free on $\mathcal{M}_2$ and $\mathcal{M}_3$** (all 65,793 messages of up to 2 bytes; all 16.8 million of up to 3 bytes). Same-width collisions must hit a truncated Top2 birthday and then clear proved period/parity sieves; under the residual, expected colliding pairs are about $2^{-33}$ at 4-byte blocks and about $2^{-117}$ at 16-byte blocks. See the [short proof](papers/FactHash-Short-Proof.pdf), section *The final XOR step*.

#### With FactHash, you choose your own security level based on your needs!

### FactHash Implementations

| Repository | Description |
|---|---|
| [FactHash (Python)](https://github.com/panthar1/FactHash) | Original Python implementation of FactHash, with proofs and papers |
| [FactHashJS](https://github.com/panthar1/FactHashJS) | JavaScript implementation of FactHash. |
| [FactHashJava](https://github.com/panthar1/FactHashJava) | Java implementation of FactHash. |
| [FactHashPHP](https://github.com/panthar1/FactHashPHP) | PHP implementation of FactHash. |
| [FactHashC](https://github.com/panthar1/FactHashC) | C implementation of FactHash. |
| [FactHashRust](https://github.com/panthar1/FactHashRust) | Rust implementation of FactHash. |

### How it works

1. **Pad** the message injectively to a block-scale integer $N$ (length in the high bits — see below).
2. **Factoradic:** every $N \ge 0$ has a unique expansion

```math
N = \sum_{k=1}^{m} c_k \cdot k!
```

   with $0 \le c_k \le k$ (classical factorial number system: Laisant; Knuth, TAOCP Vol. 2). FactHash takes the greedy digits $c_m,\ldots,c_1$.
3. **UniqueVal** encodes each digit with its place:
   $U(c_k,k,m)=(m+1)c_k+k+1$ (injective on valid pairs).
4. **Horner mix** folds those multipliers into the message seed $n_0$, then subtracts $2 n_0 m + 1$:

```math
M_m = n_0, \quad M_{k-1} = M_k \cdot U(c_k,k,m) + 1, \quad \kappa = M_0 - (2 n_0 m + 1)
```

   Equivalently $\kappa = n_0(P-2m)+(Q-1)$ with $P=\prod U(c_k,k,m)$.
5. **XOR with the tiled message** (2011 combiner): repeat the message's hex digits from the left to the hex width of $\kappa$ and XOR:

```math
H = \kappa \oplus T, \qquad T = \text{message hex repeated and cut to the width of } \kappa
```

   The digest $H$ is a large integer hex string (for default $B=256$, often ~1000+ hex digits). Multi-block messages fold successive block digests.

**Fixed-length block in (tunable $B$), variable-length digest out.** The block size is a free security parameter (`BLOCK_SIZE_BYTES`; default **256 bytes / 2048 bits**) — raise it for a larger domain / stronger single-block regime. For a chosen $B$, every processed block is that fixed width after padding. The digest has the width of $\kappa$ (variable hex length; often ~1000+ digits at default $B$), not a cut to $B$ bytes or any other fixed output size. Uniqueness claims target the single-block regime (`|M|` at most one block).

**Proved:** injective length-prefixed block padding; at most one seed per fixed UniqueVal list; $\kappa\equiv 2n_0+S_m-1\pmod{m+1}$ and same-$m$ seed spacing; **one-to-one $\kappa$-injectivity on every single-block $\mathcal{M}_B$** (same-$m$ + cross-$m$ Lemma 28); given a UniqueVal list, $n_0$ from $\kappa$ is $O(1)$; black-box and valid-coefficient search cost exactly $|\mathcal{M}_B|$ (**equal to** message brute force); unrestricted factoradic enum is $\ge|\mathcal{M}_B|$; finite-domain exhaustion on $\mathcal{M}_1,\mathcal{M}_2,\mathcal{M}_3$; greedy factoradic on a known $N$ uses exactly $m$ divisions and $m$ multiplications ($\approx 300$ at $B=256$). **Proved for the XOR step:** the exact collision condition for every $B$ (two same-length messages with same-width $\kappa$ collide iff $\kappa(a)\oplus\kappa(b)$ equals the tiled $a\oplus b$); for every $B$, $\kappa$ is even for messages shorter than the block (so the digest's low bit is the tiled message's), the low $j$ bits of $\kappa$ are fixed by $m$, $n_0$ and $N \bmod (t+1)!$ once $2^j$ divides the $t$ lowest UniqueVals' product, and a collision between messages whose $\kappa$ widths differ by $j$ hex digits needs the top $j$ digits of the wider $\kappa$ to equal its own message's first $j$ hex digits; and digest injectivity on $\mathcal{M}_2$ and $\mathcal{M}_3$. **Not proved:** that the XOR step preserves injectivity on every $\mathcal{M}_B$ (heuristic and computational evidence only); that *every* algorithm is $\ge$ brute force. Bare $\kappa$ has a known modular shortcut, which is why the XOR step is there.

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

I am not a mathematician by trade. I read a lot of high-level mathematics and cryptography papers, and I understood enough in 2011 to do the research, design, and release FactHash (and to leave an open challenge) — but I could not reasonably produce a formal paper at the time; that write-up skillset came later, with AI assistance for the proofs and Lean. I always suspected it was as secure as a hashing algorithm can be in the sense that mattered to me: one digest, one message — so recovering `M` means searching. Finding the factoradic coefficients from the digest alone is the same kind of search: those coefficients biject with the padded message, so guessing them is no cheaper than brute-forcing `M` itself (and once you have the right coefficient list, recovering the seed is easy arithmetic). The proofs and tests in this repo are the formal write-up of that case: the best any hashing algorithm can be for unique recovery, because collision-freeness (unique preimages) means there is nothing smarter than exhaustive search in the black-box model — and no hash can force the attacker to do *more*. The papers now prove $\kappa$-injectivity on every single-block $\mathcal{M}_B$. Later testing found a modular shortcut against bare $\kappa$, so the digest restores the 2011 XOR with the tiled message, which stops it. I can prove everything up to that last XOR step, but not that the XOR step itself never collides; I can show heuristically, and exhaustively for small blocks, that it does not. Asymptotic one-wayness remains open.

## Proofs

Mathematical write-up: why each digest has at most one message, and why recovering `M` from the digest requires exhaustive search.

- **[Full proof (PDF)](papers/FactHash-Unique-Preimage.pdf)** · [LaTeX](papers/FactHash-Unique-Preimage.tex)
- **[Short proof (PDF)](papers/FactHash-Short-Proof.pdf)** · [LaTeX](papers/FactHash-Short-Proof.tex)
- [Injectivity research note](proofs/injectivity-attempt.md) ($\kappa$-injectivity, CLOSED for all $B$; the final XOR step is not covered)
- [Runnable injectivity proof](proofs/run_injectivity_proof.py) (`py -3 proofs/run_injectivity_proof.py`)
- [Papers](papers/) · [Proofs / seals](proofs/) · [Lean 4 formalization](lean/) (`cd lean && lake build`) · [machine-checked suite](FactHash_Tests.py) (`py -3 FactHash_Tests.py --quick`)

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
| [`FactHash_Attacks.py`](FactHash_Attacks.py) | Black-box attack suite on published $H=\kappa\oplus T$ (see [Attack suite](#attack-suite) below) |
| [`FactHash_Combiner_Tests.py`](FactHash_Combiner_Tests.py) | Attack suite on the multi-block fold `_mix_fold` (see [Attack suite](#attack-suite) below) |
| [`papers/`](papers/) | LaTeX / PDF write-ups ([full](papers/FactHash-Unique-Preimage.pdf), [short](papers/FactHash-Short-Proof.pdf)) |
| [`proofs/`](proofs/) | Research note, seals, runnable injectivity driver |
| [`lean/`](lean/) | Lean 4: padding injectivity, factoradic / UniqueVal / mix, preimage bounds, digest envelope, exhaustion logic |

### 2011 originals (historical, Python 2)

Kept in the [`2011/`](2011/) directory **for comparison** with the current implementation:

| File | Role |
|------|------|
| [`2011/FactHash.py`](2011/FactHash.py) | Original 2011 algorithm |
| [`2011/test.py`](2011/test.py) | Original 2011 example script |
| [`2011/CHALLENGE.md`](2011/CHALLENGE.md) | Historical preimage/collision challenge (2011 map; outdated) |
| [`2011/README.md`](2011/README.md) | Notes for that folder |

The 2011 release already had the core mix idea — including the $2 n_0 m + 1$ adjustment in $\kappa = M_0 - (2 n_0 m + 1)$ — and the open challenge assumed unique preimages. What was really missing to *prove* the story was (1) keeping that $2 n_0 m + 1$ term in a form you can reason about (same UniqueVal list ⇒ at most one seed), and (2) **injective block padding** so distinct messages cannot share a padded $N$ (the old trailing-`0` fill was not 1–1). Those two pieces — the mix term and the padding — are what the current proofs actually rest on; the 2011 tree is the historical source, not the proved map.

### Other

| File | Role |
|------|------|
| `LICENSE` | Apache-2.0 (no extension — GitHub license detection) |
| `NOTICE` | Required Apache attribution notice (no extension) |
| `COPYRIGHT` | Copyright / relicensing note (no extension, with `LICENSE` / `NOTICE`) |
| `.gitignore` | Ignores Python cache, LaTeX build junk (`*.aux` / `*.log` / …), and Lean Lake output (`.lake/`, `*.olean`, …). Keeps `.tex` / `.pdf` / `.lean` sources. |

Root naming: legal/attribution files (`LICENSE`, `NOTICE`, `COPYRIGHT`) stay extensionless, matching Apache / GitHub convention.

## Test suite (current version)

[`FactHash_Tests.py`](FactHash_Tests.py) is separate from the algorithm. It machine-checks the claims in the [`papers/`](papers/) write-up and [`proofs/`](proofs/) seals: factoradic uniqueness, injective pad, all-B injectivity spine, prefix / linearity barriers, and black-box preimage bounds (exhaustive search necessary and optimal in that model — equal to / at least brute force for the analyzed attacks).

```bash
py -3 FactHash_Tests.py --quick     # fast subset
py -3 FactHash_Tests.py             # full suite (includes 2-byte exhaustion)
py -3 FactHash_Tests.py --demo      # short digest demos only
```

See also: **[papers/FactHash-Unique-Preimage.pdf](papers/FactHash-Unique-Preimage.pdf)**.

### Attack suite

[`FactHash_Attacks.py`](FactHash_Attacks.py) probes the **published** digest $H=\kappa\oplus T$ (not bare $\kappa$). Each named section reports a measured number against a random-function ideal.

Findings so far: structural leaks from the tile/XOR shape — phase-0 $H\bmod 8$ / tiled low end (~2–3 bits of ordered-preimage advantage), top hex digit (~0.5 bit), length/width oracles, nibble-$\Delta$ carry into low $H$, and funnel-enriched truncated collisions — plus classical differentials / birthday / preimage checks, and algebra probes (`congrufilt`, `lowjrec`, `top2fun`, `mslice`, `limbrep`) aimed at the $\kappa$ congruence, low-$j$ formula, Top2 residual funnel, same-$m$ linear slices, and limb dependence after the tile cancels. **No full collision or preimage break.** The CRT shortcut that works on bare $\kappa$ recovers nothing on $H$.

```bash
py -3 FactHash_Attacks.py                  # all sections
py -3 FactHash_Attacks.py lowend phase8    # chosen sections
py -3 FactHash_Attacks.py congrufilt top2fun mslice
```

**Combiner.** [`FactHash_Combiner_Tests.py`](FactHash_Combiner_Tests.py) probes `_mix_fold`, the product that chains later block digests, and `_finalize`, the extra call after a multi-block message. A block digest is still $H=\kappa\oplus T$. A single block is printed as that integer. Each later block is folded in, and the printed multi-block value is one more fold of that state with the message bit length. That final result is not fed back as the next state.

The ring is $2^w-1$, with $w$ at least twice the block size in bits ($w \ge 16B$). The default $B=256$ floors at 4096 bits, so a generic collision search of a digest that fills the ring is $2^{2048}$, the same order as walking one block. A wider input keeps its wider width. A one-byte message is published as its block digest. The 4096-bit floor applies when a later block is folded in. A smaller `BLOCK_SIZE_BYTES` floors lower, in proportion: a 1-byte block floors at 16 bits.

Last full run: **286 passed, 0 failed.** On the domains it exhausts, the live function matches the product, squares through 8 bits stay collision-free inside the laboratory 32-bit ring, and every pair of 1-byte blocks (65,536 messages) is distinct. Sampled attacks that would invert or linearize the product missed: closed forms, including division by both odd factors, xor-linearity, a constant differential, a linear trail, a CRT leak through a small factor of $2^w-1$, low algebraic degree, a high/low split, hill-climbing, rotational and slide symmetries, and meet-in-the-middle across the shift cut. One input bit moves about half the published word. A further twenty checks, in the literature section, follow published attacks on iterated hashes and on multiply and mod-$n$ mixers. On the raw fold in a 16-bit ring, Joux's multicollision, a chosen-prefix meeting, and a Dean fixed point all succeed, and the length tag separates those equal states. The other seventeen stay at generic rates.

The same run records the structure that is still in the formula. The fold's own output is the chaining value, so length extension of that raw fold succeeds. A one-block published digest is that block digest, so a second block can be folded onto it and then finalized. A multi-block published digest is the extra length-tagged fold, so appending a block to that printed value does not extend it. A chosen block can set the first factor to 1, and $x = -y - C$ deletes the first product; the outer multiply still moves the word. The first product is reduced into the ring before the second multiply, and the published digest still reaches the bottom of the word. A collision found by searching 32-bit integers is the birthday of that laboratory ring. It is a brute-force hit on small integers, not a collision of two real blocks.

Claimed so far: on a default-block digest that fills the 4096-bit ring, collision search costs $2^{2048}$. Whether some collision is shorter than that search is still open, and so is a SHA-3-style proof. The unit factor and the zero sum are the reasons that figure stays a generic bound.

```bash
py -3 FactHash_Combiner_Tests.py
py -3 FactHash_Combiner_Tests.py avalanche inverse
```

## Lean 4 formalization

Yes: Lean proves **$\kappa$-injectivity on every single-block $\mathcal{M}_B$**. What remains open in general is injectivity of the published digest after the final XOR ($H=\kappa\oplus T$); that is proved only on $\mathcal{M}_2$ and $\mathcal{M}_3$ (exhaustive), with structural sieves for every $B$.

[`lean/`](lean/) proves the combinatorial lemmas from the [short proof](papers/FactHash-Short-Proof.pdf): injective pad, factoradic / UniqueVal, same-list uniqueness (via $2 n_0 m + 1$), $\kappa$ residue / same-$m$ spacing (`KappaCongruence.lean`), conditional $B+1$ bound, exhaustive-search necessity, and the large-block digest envelope (`expansion_ratio_within` in [`lean/FactHashLean/Expansion.lean`](lean/FactHashLean/Expansion.lean)). For the final XOR step: [`XorTile.lean`](lean/FactHashLean/XorTile.lean) proves the tiled mask is XOR-linear and the exact collision condition for every $B$; [`XorReduction.lean`](lean/FactHashLean/XorReduction.lean) proves general reductions for message-dependent masks; [`XorStructure.lean`](lean/FactHashLean/XorStructure.lean) proves, for every $B$, the low-bit, low-$j$-bit and digit-cancellation restrictions on collisions; companions [`XorAffine.lean`](lean/FactHashLean/XorAffine.lean) / [`XorMod3.lean`](lean/FactHashLean/XorMod3.lean) / [`XorSuccTwoAdic.lean`](lean/FactHashLean/XorSuccTwoAdic.lean) / [`XorTwoBlock.lean`](lean/FactHashLean/XorTwoBlock.lean) / [`XorBirthday.lean`](lean/FactHashLean/XorBirthday.lean) cover the $2$-adic phase-0 sieve, $L=2$ mod-$3$ tile form, Top2 certificates, and the refuted mod-$5$ kill; [`XorFinite.lean`](lean/FactHashLean/XorFinite.lean) proves digest injectivity on $\mathcal{M}_2$ and [`XorFiniteM3.lean`](lean/FactHashLean/XorFiniteM3.lean) on $\mathcal{M}_3$, each by an exhaustive certificate (`native_decide`, so they are built separately with `lake build FactHashLean.XorFinite` and `lake build FactHashLean.XorFiniteM3` — the latter takes about an hour — and are outside the standard-axiom audit). No mathlib — Lean 4.36 core only. Map and author’s note: [`lean/README.md`](lean/README.md).

**Install** [elan](https://github.com/leanprover/elan) (pulls the toolchain pinned in `lean/lean-toolchain`). On Windows, put `%USERPROFILE%\.elan\bin` on `PATH`.

```bash
cd lean
lake build
lake env lean Axioms.lean   # standard-axiom audit
```

A successful build means a complete, kernel-checked proof with no `sorry`. The axiom audit allows only Lean’s standard foundations (`propext`, `Quot.sound`, `Classical.choice`) — the same solidity bar used for major Lean formalizations — and rejects `sorryAx` or custom axioms. Concrete finite-domain injectivity of `H` itself stays in [`FactHash_Tests.py`](FactHash_Tests.py) (short-proof Step 3).

## 2011 version (comparison only)

The original 2011 Python 2 sources live under [`2011/`](2011/). They are preserved so you can compare behavior and structure with the maintained root `FactHash.py`.

```bash
cd 2011
py -2   # if you still have Python 2
# then: from FactHash import FactHash
```

**What 2011 already had.** Factoradic digits, UniqueVal, the Horner mix, and the $2 n_0 m + 1$ subtraction that makes $\kappa = n_0(P-2m)+(Q-1)$. That last term is essential to the same-list uniqueness proof (at most one $n_0$ when $P>2m$). 2011 also XORed $\kappa$ with the tiled message; the current `FactHash.py` restores exactly that XOR step, because without it bare $\kappa$ falls to a modular (CRT) attack.

**What was really needed to prove it.** Injective length-prefixed padding ($N=L\cdot 256^{B}+\mathrm{body}$, after Nandi / MD). The 2011 trailing hex-`0` pad was *not* injective (short message vs zero-suffix twin; all-zero collapses). Without a 1–1 pad, collisions exist before the mix matters. With injective padding plus the $2 n_0 m + 1$ mix algebra, the papers/Lean can prove the combinatorial claims the 2011 challenge only conjectured.

The maintained algorithm and proofs describe **current** `FactHash.py` only.

## Challenge

**2026 challenge** (current root `FactHash.py`, default block size 256 bytes). Full write-up: [`CHALLENGE.md`](CHALLENGE.md). Call the digest below `H(M)`:

```
H(M) = c0d41906cb7b78a7355ce751f84bcd7785f3b19e8653721de7dd772df2ecf9865b032bfe5eac770680103f19a1df998a350251eb84ec914b10efd493ddf672a2a230a8260829f428557a6337bbe45b11bfbab87fc80d5b6487e378b925c27758ad556cc1c1448b09f147b4722a7742ec81999a43ea411694cba8eb4e0fa213289f7c4e49798cbb90f951cdc307eb41a450f6c95a1026dafd62de66ff9fc5a50a7d3fc0ef9463475d39ee4b036d7352f453738ead332d38cbb762f479748050731edd4fcf6078ac760856a31f44e1f7833802072d84b2784e3c78bf26e0bdee3182c6eb3af2181db5e069f8b398d5697c67eb78f7f2a8cf4123cfdea20081bf17b7d49c159e8b1e30f728db3bee4f263d515e6f6b00733fe310f09a9076ffdb0b04608443a8622889b40cfc24c06e386527ffaa807577c540bf7325e116ea284bc20a34c45ac73d11671a6d96925b8a601f2aa9effc8454b0ee025bfde3545d54b50b2c4815fcebd1cabadca35c647437bdbc23a2251322fec79bec2effe1fdb6e845eb2f93ecb716097d828024573c8ec1c468232ef8d359d65c9a5f0f8b6f46265ee74c2273024b30fda505d19aa9fac2182f41d356c2280f44cc417d4e79aa3bf083aecb757c031dec70f66a109793c9c3c87ab97fd8f6f82bd0d042e3349906a4fdcd220fb9899300786213fb37e89994db83504d05d8f46a94b3bdfaf447199634999469243ce43de92ead5436477f09c34b33416de59591bd5c8aa372c244fdc954c34c87252f2e940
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

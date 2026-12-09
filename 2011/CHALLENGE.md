# FactHash challenge (2011 — historical)

**Status:** Valid but **outdated**. This challenge targets the **2011** algorithm in
[`FactHash.py`](FactHash.py) in this folder, **not** the maintained 2026 root
`FactHash.py` (which changed the final XOR combiner and other fixes).

In 2011 I believed single-block digests had unique preimages, but I could **not**
prove it — in particular I had no proof that the mix / \(2 n_0 m + 1\) adjustment
yields an injective keystream across fibres, nor that the message-dependent XOR
preserved uniqueness. That gap is why this was posed as a challenge rather than a
theorem. The published digest below was **not cracked** to my knowledge; answers
under the **2011** hash are still welcome as a historical result.

REVISED (at the time): I had an original challenge; though not cracked, I made a
couple small tweaks to the algorithm to further prevent issues when `M` is smaller
than the block size. I will still accept answers to the old challenge, and the
string is identical to the old one too.

For simplification, call the 4104-bit returned hash `H(M)`:

```
H(M) = 4b17630018cede2519843c07cc2f641eb09c392d87179bcd38d9fd24642530851e8141a44a62efbeb769378d61b5398c150d897230832ed55df659e523db9fc47802637f7fddeae70721310aa1f188d965ad00fae3f91d06aae718b4e929fc0bbbde0734809391d08865b08d6f1b2ba7fc043a4bf4628dcdde40fe86d219ceb4fcaf680c825c291b998f90a811fd180497e17f89c41b609e9977542730e1f4ee9587533df6158e6b001217eba1dce8bbc0eb48edc9c85e21fe62a61bbc6dc11158db34085f62ad4e6fe5be4322ee893d17d7452d7b683d72fa435602a8db3da9017d4dcefbbd814a9209dc3e181cf8287e401799831e525bb51f51e6f75561e887ada309e3caa8f42e5e39fab3e01d38012246314b46f4afff7867f2d5068a7844b4fa04a8bb868eeb8cb5bf91f2e093e94a936812c8d9772efe819029b1f6ad2f60c8d263ca3409d2b16e9ebf38dbe00a95807629d0151c3e1488ae948832577d3d824a56cf7c3f1516e48a5972bfeb8703d2bb622b40a4c3f6a7ae4839677877b4e040961e5ce14d6da838f9784642588907738aaa040cccd36bd8a34d68e837d5224d6f10685c3bb8de5ddc2a79cea024bc4360167303690afd0f7652bf4632dc18cc208c08996d015fd4c55fdf8ad073b58dec88f64785d897155be4e7fde705092473e9c9692da79598e3777063106517a2968c8be3f14c3a30ee49bd03adb5f166c9a2c9a5b4a7535933bde15b0771741ca59d8d49c298d45ee
```

I hereby challenge you to either find some message `K` such that `hash(K) = H`
under the **2011** implementation, thereby finding a collision. I will also
accept any other attacks on that `H(M)`, if you can find them.

Or, find the original message `M` associated with hash `H` such that
`hash(M) = H` under the **2011** code.

## Hint

The message `M` is an ASCII string using characters found on a standard
keyboard. The message `M` is less than the 2048-bit block size.

Please notify me if you find either answer to the challenge, and I will confirm
promptly.

## Relation to the 2026 tree

The maintained algorithm (root `FactHash.py`) publishes full kappa with
injective C8 padding. Digests differ; this 2011 challenge digest is **not** a
claim about the 2026 map. A separate **2026 challenge** lives in root [`CHALLENGE.md`](../CHALLENGE.md)
(and is summarized at the bottom of [`README.md`](../README.md)). Answers to
this 2011 challenge are still welcome. See `../proofs/` for what is proved
on the current map.

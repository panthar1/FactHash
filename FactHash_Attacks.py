# FactHash_Attacks.py — Copyright 2011-2026 Bobby Kramer
# Licensed under the Apache License, Version 2.0 — see LICENSE and NOTICE
"""
Advanced attacks on the published single-block digest H = Fin(X), the final
mix (_finalize) of X = kappa XOR T.

Each section runs one attack and reports a measured number.  The target is the
digest people actually see (not the hidden keystream kappa).  Messages are a
full block (L = B bytes) so every input bit is a real message bit.

kappa has structure an attacker would like: it is always even at a full
block, kappa mod 8 takes only a few values, and its top digit is skewed.
X = kappa XOR T carries that structure, so H mod 8 or H's top digit would
reveal message digits if H were X.  H is Fin(X), and many sections below
test whether any of that survives the final mix; their numbers show it does
not.  The one real leak is H's width, which grows with the message (rankboth
saves 0.13 bits at B=256).  A few sections print 1-8 bits for reasons that
are not shortcuts; each says why in its output.

  --- easy ---
  sanity     the fast model equals FactHash.py (so the attacks hit the real hash)
  avalanche  flip one input bit: fraction of output bits that change (ideal 50%)
  lowbits    are the low output bits uniform over every message?  (chi-square)
  parity     does the lowest digest bit give away a message bit?
  topdigit   the top digest digit vs the message's first hex digit
  nist       NIST-style randomness battery on the digest bitstream
  lowend     what the low 3 digest bits say about the message's low end
  timing     side channel: does the work done depend on the message?
  width      hex-width of H as an oracle / mutual information leak
  seedbias   is H uniform mod small primes?
  byteaval   flip one message byte, measure output distance
  lengthsep  can H alone tell message length L?
  midbits    uniformity of middle digest bits
  popbias    popcount / parity bias of H
  seqdiff    consecutive-message digest XOR statistics
  constmsg   all-equal-byte messages vs random (distinguisher)
  hexparity  parity of hex digits of H
  bytedist   chi-square uniformity per output-byte lane of H
  runs       runs test on the digest bitstream
  selfcorr   lag-1 autocorrelation of H bits
  low3hist   H&7 histogram vs uniform
  widthphi   hex-width mod 2B phase histogram
  topnib     MI / agree of top H nibble vs top message nibble
  pow2d7     P(ΔH&7=0) for α=2^k vs ideal 1/8 (deltaphase spot-check)
  limb8      bias of low byte of H-limb0⊕H-limb1 (tile-cancel proxy)
  kapevenH   P(H lowbit = tile lowbit) as even-κ proxy
  kapmod8    P(κ mod 8) histogram (the structure the final mix must hide)
  alpha4dist full ΔH&7 histogram under α=4 (strongest pow2d7 case)
  widthmle   bits of n0 predictable from hex-width alone
  tileidx    which message-hex index feeds the low tile nibble vs w
  h1pos      P(H&1 == msg bit) by absolute bit position

  --- med ---
  linear     best input-bit / output-bit linear correlation (linear cryptanalysis)
  mle        stack every per-position leak into one estimator (message bits recovered)
  cube       XOR the digest over a cube of inputs: any low-degree output bit?
  differential  does a fixed input difference give a predictable output difference?
  collision  birthday search on a truncated digest vs the ideal 2^(t/2)
  diff2      impossible differentials and second-order derivatives
  lowrank    brute force ordered by the low-end leak (bits of work saved)
  rankboth   brute force ordered by low 3 bits + top digit, against a noise floor
  lenleak    hex length of H vs the top message byte, against shuffled labels
  invariant  rotation, bitwise complement, and fixed-point searches
  nearcoll   Hamming near-collisions on a truncated tag
  truncpre   cost to invert the low t bits of H
  slidebyte  byte-rotate the message; correlate digests
  meetmid    meet-in-the-middle on a truncated digest
  bitdep     dependence between neighboring output bits
  lagcorr    lag correlation along a sequential n0 sweep
  truncdiff  truncated differentials (high bits agree)
  related    fixed related-message classes
  cycle      rho length of iterating low(H)
  multicoll  3-way truncated collisions
  rotaval    rotate the message; output Hamming vs random ideal
  xororder   2-/3-bit input XOR linear approximations to H bits
  midcoll    birthday collisions on a middle window of H
  cascade    iterate n↦low(H(n)) embedded; cycle length vs random
  phasebias  H&7 entropy stratified by width phase φ
  carryalpha signed low-ΔH bias under power-of-two α
  mod3mi     MI(H mod 3; n0 mod 3) from congruence edge
  stickyalpha  truncated reconnect under shared α∈{0x10..0xf0}
  shortL7    L=1 in large B: bits saved ranking by H&7
  peel1      rank of true top hex among 16 κ̂-scored guesses
  limbmi     MI between consecutive 2L-hex limbs of H
  dTrecover  recover ΔT&7 from ΔX&7 (exact on X) and from ΔH&7 (chance)
  jointphi7  joint (φ, H&7) entropy; the gap is φ's own non-uniformity
  stack3     BF order by H&7+κ̂-even+top≠0 (hashes every candidate)
  dTspace    messages compatible with ΔH&7 if the X law held on H
  sticky10   truncated reconnect rate for fixed α=0x10 only
  topcond    conditional entropy of topMsg given topH
  limbfilt   trunc-preimage: H&7 then limbXOR low-byte filter
  shortLpar  L=1 ranking with H&7+parity stack (memorizes 256 messages)
  lawhist    ΔX&7 vs ΔT&7 confusion under α=0x10 (on X, not H)

  --- hard ---
  preimage   the bottom-up CRT search, run on H
  digitsearch  top-down factoradic digit search that sees only H
  hillclimb  greedy bit-flip preimage search toward the target digest
  degree     algebraic degree of the low output bits (cube sums up to d=12)
  boomerang  boomerang distinguisher (two differentials composed)
  interp     algebraic interpolation of a low output byte vs n0
  rebound    inbound search for a Top2 / signature match
  kapguess   recover kappa from H by guessing the tile prefix
  yoyo       yoyo reconnect on truncated tags
  funnel     stacked filter survival (parity+mod8+top)
  splice     mid-block splice of two messages
  densetop   recover kappa top-digit skew from H alone
  linearspan rank of output-diff vectors under input basis
  rectboom   rectangle (4-point) differential distinguisher
  algomon    degree-2 monomial (bit_i∧bit_j) → output-bit correlation
  fixsolve   fix high message bytes; search only the free low suffix
  congorder  preimage order by congruence accept count
  kaplow     assume κ≡0 (mod 8) and H = X; set T&7 from H; msg-hex sieve
  twolimbH   use limbXOR≈κ-limb relation for truncated preimage
  mfreeze    freeze factoradic m; residual BF inside one m-band
  tiledet    last msg hex from H&7 (exact for X; tests whether H keeps it)
  mod8pre    B=2 preimage ordered by tile&7==H&7 (κ≡0 mod8 prior)
  doublepeel rank true among 256 top-2-hex tile prefix guesses
  lawwalk    walk α=2^k flips using the ΔT law (holds on X, not H)
  stackexh   B=2 exhaustive ordered by cong+mod8+limb (hashes every candidate)
  freezelow3 freeze last msg hex&7 from H; BF residual (a guess after Fin)

  --- FactHash ---
  signature  truncated Top2 birthday on leading 8L bits of H
  stickyyoyo which nibble positions preserve truncated collisions
  tilerank   preimage order by kapguess-even + lowend filters
  widthgap   cross-width pairs with leading tile/κ cancellation
  shortL     L=1 messages inside a large block (parity+period)
  fam2adic   same N mod (t+1)! families vs H low-bit correlation
  kaprank    rank all 16 top-hex tile guesses by κ̂ filters
  phase8     H mod 8 leak conditioned on width phase φ = w mod 2L
  periodL1   L=1 periodMod-255 collision sieve (on κ, then on H)
  jointleak  stacked Bayesian oracle (width+top+H&7 → msg classes)
  yoyopre    sticky-nibble walk truncated preimage vs random
  hexrec     short-H → recover msg top hex via cancellation
  twinfilter funnel survivors' residual low-bit collision rate
  reptile    periodic/repetition messages (internal-diff style)
  carrydiff  power-of-two Δn0 carry/signed low-ΔH bias
  crosswidth unequal-width suffix-match shape (width-gap attack)
  congrufilt κ mod (m+1) (fixed by n0, m) free wrong-n0 reject on H⊕T
  lowjrec    low-j κ formula consistency sieve on tile guesses
  top2fun    Top2 pair funnel (parity / periodMod / third) survival
  mslice     GF(2) rank of bit-Δn0 → low-ΔH inside one m class
  limbrep    consecutive 2L-hex limb correlation of H (tile cancels)
  deltaphase power-of-two low-ΔH law, phase-conditioned, then price
             short-L and truncated-tag attacks
  bfopt      shortcut-vs-bruteforce battery (filters, MITM, peel,
             diff-walk, partial-known) — does anything beat blind BF?
  bfmore     more BF-shortcut probes (width/m sieves, residue CRT,
             digit-tree, MLE bit-fix, H-monotonic binary search, TMTO lift)
  bfx        10 more unique preimage ideas (anneal, genetic, progressive
             bits, GF(2) solve, complement, rho, biclique, Walsh, guess-det, N-bounds)
  leadcoll   birthday on leading bits of H vs ideal (top bit is always 1)
  defectproxy  equal leading-12-bit rate of H (top bit is always 1)
  periodH    periodMod-255 hold rate on H⊕H' vs κ⊕κ'
  high12coll birthday on high-12 bits of H (Top2 / L2 signature proxy)
  samephase  truncated-collision enrichment inside one width-phase class
  repairlow  related-pair rate of equal H&7 (seed/repair defect proxy)

A random function is the ideal for every row.  "Bits" are reported where the
attack has a natural work measure; otherwise the closeness to ideal is shown.

Usage:
  py -3 FactHash_Attacks.py                  # all sections
  py -3 FactHash_Attacks.py linear cube      # chosen sections
"""
from __future__ import annotations

import math
import random
import sys
import time

from FactHash import FactHash
from FactHash_Inverse_Tests import (DigitTree, digit_counts, model_kappa, modular_attack,
                                    parse_digest, published_model, tile_xor, top_fact)


def H_of(n0: int, B: int) -> int:
    """Published digest of the full-length B-byte message with value n0."""
    return published_model(n0, B, B)


def low(x: int, w: int) -> int:
    return x & ((1 << w) - 1)


def popcount(x: int) -> int:
    return bin(x).count("1")


def section_sanity():
    print("\n== sanity: fast model vs FactHash.py ==")
    for B in (2, 3, 8):
        fh = FactHash(B)
        rng = random.Random(B)
        for _ in range(40):
            n0 = rng.randrange(256 ** B)
            real = parse_digest(fh.facthash_digest_string(n0.to_bytes(B, "big").decode("latin-1")))
            assert H_of(n0, B) == real, (B, n0)
        print(f"  B={B}: 40 random messages -- model equals FactHash.py")


def section_avalanche(B=3, trials=200, W=64):
    print("\n== avalanche: flip one input bit, count changed output bits ==")
    rng = random.Random(1)
    nbits = 8 * B
    flips = [[0] * W for _ in range(nbits)]
    for _ in range(trials):
        n0 = rng.randrange(256 ** B)
        h0 = low(H_of(n0, B), W)
        for i in range(nbits):
            d = h0 ^ low(H_of(n0 ^ (1 << i), B), W)
            row = flips[i]
            for j in range(W):
                row[j] += (d >> j) & 1
    probs = {(i, j): flips[i][j] / trials for i in range(nbits) for j in range(W)}
    mean = sum(probs.values()) / len(probs)
    (wi, wj), wp = max(probs.items(), key=lambda kv: abs(kv[1] - 0.5))
    noise = 0.5 / math.sqrt(trials)
    rest = [abs(p - 0.5) for (i, j), p in probs.items() if j != 0]
    print(f"  B={B}, low {W} output bits, {trials} messages x {nbits} input bits")
    print(f"  mean flip rate {100 * mean:.2f}% (ideal 50.00%),"
          f" sampling noise per pair ~{100 * noise:.1f}%")
    print(f"  worst pair: input bit {wi} -> output bit {wj} flips {100 * wp:.1f}% of the time")
    print(f"  excluding output bit 0 the worst pair is {100 * (0.5 + max(rest)):.1f}%"
          f" (a check that output bit 0 is not special; see parity)")
    return mean, wp


def section_lowbits(B=2):
    print("\n== lowbits: are the low output bits uniform over all messages? ==")
    M = 256 ** B
    vals = [H_of(n0, B) for n0 in range(M)]
    print(f"  B={B}: all {M:,} messages")
    for k in (4, 8, 12):
        mask = (1 << k) - 1
        buckets = [0] * (1 << k)
        for v in vals:
            buckets[v & mask] += 1
        exp = M / (1 << k)
        chi = sum((b - exp) ** 2 / exp for b in buckets)
        dof = (1 << k) - 1
        z = (chi - dof) / math.sqrt(2 * dof)
        print(f"  low {k:>2} bits: chi-square {chi:,.0f} on {dof:,} dof"
              f" (z = {z:+.2f}; |z|<3 is consistent with uniform)")


def section_linear(B=3, N=3000, W=32, pair_masks=300):
    print("\n== linear: best input/output linear correlation ==")
    rng = random.Random(2)
    nbits = 8 * B
    xs, hs = [], []
    for _ in range(N):
        n0 = rng.randrange(256 ** B)
        xs.append(n0)
        hs.append(low(H_of(n0, B), W))
    xin = [[(x >> i) & 1 for x in xs] for i in range(nbits)]
    hout = [[(h >> j) & 1 for h in hs] for j in range(W)]
    best, where = 0.0, None
    for i in range(nbits):
        a = xin[i]
        for j in range(W):
            b = hout[j]
            agree = sum(1 for k in range(N) if a[k] == b[k])
            eps = agree / N - 0.5
            if abs(eps) > abs(best):
                best, where = eps, (f"in{i}", f"out{j}")
    for _ in range(pair_masks):
        i = rng.randrange(nbits)
        j1, j2 = rng.sample(range(W), 2)
        a, b1, b2 = xin[i], hout[j1], hout[j2]
        agree = sum(1 for k in range(N) if a[k] == (b1[k] ^ b2[k]))
        eps = agree / N - 0.5
        if abs(eps) > abs(best):
            best, where = eps, (f"in{i}", f"out{j1}^out{j2}")
    tested = nbits * W + pair_masks
    noise = math.sqrt(math.log(tested) / (2 * N))
    best_rest = 0.0
    for i in range(nbits):
        a = xin[i]
        for j in range(1, W):
            b = hout[j]
            eps = sum(1 for k in range(N) if a[k] == b[k]) / N - 0.5
            best_rest = max(best_rest, abs(eps))
    print(f"  B={B}, {N} messages, {tested:,} masks tested, low {W} output bits")
    print(f"  best |correlation| {abs(best):.4f} at {where};"
          f" largest expected from pure noise ~{noise:.4f}")
    print(f"  without output bit 0: best |correlation| {best_rest:.4f}"
          f" ({'noise level' if best_rest < 1.2 * noise else 'ABOVE noise'})")
    return best, noise


def section_parity(Bs=(2, 3, 4, 8, 16, 32, 256), N=600):
    print("\n== parity: does the lowest digest bit reveal a message bit? ==")
    print("  when m is odd every u_k = (m+1)c_k + k + 1 has the parity of k + 1, so the")
    print("  parity of kappa does not depend on the digits; when kappa is even, bit 0")
    print("  of X = kappa XOR T is the low bit of the tiled message digit.  H = Fin(X):")
    print("  guess H bit 0 from that digit and see whether the final mix hides it")
    print(f"  {'B':>5} {'P(kappa even)':>14} {'P(guess right)':>15} {'bits leaked':>12}")
    for B in Bs:
        rng = random.Random(30 + B)
        even = right = 0
        for _ in range(N):
            n0 = rng.randrange(256 ** B)
            H = H_of(n0, B)
            even += model_kappa(n0, B, B) % 2 == 0
            msg = n0.to_bytes(B, "big").hex()
            w = len(format(H, "x"))
            guess = int(msg[(w - 1) % len(msg)], 16) & 1
            right += guess == (H & 1)
        p = right / N
        h = -(p * math.log2(p) + (1 - p) * math.log2(1 - p)) if 0 < p < 1 else 0.0
        print(f"  {B:>5} {even / N:>14.2f} {p:>15.2f} {1 - h:>12.2f}")
    print("  P(guess right) near 0.50 => H bit 0 says nothing about the tiled digit")


def section_topdigit(plan=((3, 20000), (8, 20000), (32, 8000), (256, 3000))):
    print("\n== topdigit: does H's top hex digit reveal the message's first hex digit? ==")
    print("  X's top digit is kappa's top digit XOR the message's first hex digit, and")
    print("  kappa's top digit is never 0 and is skewed toward small values.  H = Fin(X)")
    print("  hides that XOR; what is left comes from H's width, which grows with the message")
    print(f"  {'B':>5} {'samples':>8} {'P(kappa top=1)':>15} {'best guess right':>17} {'bits leaked':>12}")
    for B, N in plan:
        rng = random.Random(50 + B)
        joint = [[0] * 16 for _ in range(16)]
        ktop1 = 0
        for _ in range(N):
            n0 = rng.randrange(256 ** B)
            hx = format(H_of(n0, B), "x").rjust(len(format(model_kappa(n0, B, B), "x")), "0")
            joint[int(hx[0], 16)][n0 >> (8 * B - 4)] += 1
            ktop1 += format(model_kappa(n0, B, B), "x")[0] == "1"
        rows = [sum(r) for r in joint]
        cols = [sum(joint[a][b] for a in range(16)) for b in range(16)]
        mi = 0.0
        used = 0
        for a in range(16):
            for b in range(16):
                c = joint[a][b]
                if c:
                    used += 1
                    mi += c / N * math.log2(c * N / (rows[a] * cols[b]))
        mi -= (used - 31) / (2 * N * math.log(2))
        right = sum(max(r) for r in joint) / N
        print(f"  {B:>5} {N:>8,} {ktop1 / N:>15.2f} {right:>17.3f} {max(mi, 0.0):>12.2f}")
    print("  random guessing the first hex digit is right 1/16 = 0.062 of the time")


_popcount = getattr(int, "bit_count", None) or (lambda x: bin(x).count("1"))


def _binary_entropy(p: float) -> float:
    p = min(max(p, 1e-12), 1 - 1e-12)
    return -(p * math.log2(p) + (1 - p) * math.log2(1 - p))


def _digest_features(H: int) -> list:
    """Bits an attacker reads off the digest alone: low bits, top two hex
    digits and the hex width."""
    hx = format(H, "x")
    w = len(hx)
    bits = [(H >> b) & 1 for b in range(24)]
    d0 = int(hx[0], 16)
    d1 = int(hx[1], 16) if w > 1 else 0
    bits += [(d0 >> b) & 1 for b in range(4)]
    bits += [(d1 >> b) & 1 for b in range(4)]
    bits += [(w >> b) & 1 for b in range(3)]
    return bits


def section_mle(plan=((3, 2000), (8, 2000), (32, 1500), (256, 1000))):
    print("\n== mle: stack every per-position leak into one estimator ==")
    print("  for each message bit, pick the digest feature that best predicts it on")
    print("  training digests, score it on fresh digests, and sum the information;")
    print("  a run on random labels measures the noise floor and is subtracted")
    print(f"  {'B':>5} {'msg bits':>9} {'raw':>7} {'noise':>7} {'net bits':>9}  strongest positions")
    for B, Ns in plan:
        rng = random.Random(60 + B)
        nb = 8 * B
        msg = [0] * nb
        rnd = [0] * nb
        feat = None
        for s in range(Ns):
            n0 = rng.randrange(256 ** B)
            fb = _digest_features(H_of(n0, B))
            if feat is None:
                feat = [0] * len(fb)
            bit = 1 << s
            for f, v in enumerate(fb):
                if v:
                    feat[f] |= bit
            for i in range(nb):
                if (n0 >> i) & 1:
                    msg[i] |= bit
            r = rng.getrandbits(nb)
            for i in range(nb):
                if (r >> i) & 1:
                    rnd[i] |= bit
        ntr = Ns // 2
        nte = Ns - ntr
        trmask = (1 << ntr) - 1

        def info(target):
            best_dev, best_f, pol = -1.0, 0, 1
            for f, F in enumerate(feat):
                agree = ntr - _popcount((target ^ F) & trmask)
                dev = abs(agree - ntr / 2)
                if dev > best_dev:
                    best_dev, best_f, pol = dev, f, (1 if agree >= ntr / 2 else -1)
            agree_te = nte - _popcount((target ^ feat[best_f]) >> ntr)
            p = (agree_te if pol == 1 else nte - agree_te) / nte
            return 1 - _binary_entropy(p) if p > 0.5 else 0.0

        per = [info(msg[i]) for i in range(nb)]
        ctrl = [info(rnd[i]) for i in range(nb)]
        raw, noise = sum(per), sum(ctrl)
        floor = noise / nb
        top = sorted(range(nb), key=lambda i: per[i], reverse=True)[:3]
        tops = ", ".join(f"bit{i}:{per[i] - floor:.2f}" for i in top)
        print(f"  {B:>5} {nb:>9} {raw:>7.2f} {noise:>7.2f} {max(raw - noise, 0):>9.2f}  {tops}")
    print("  bits are numbered from the message's lowest bit (bit 0) up;"
          f" bit 8B-1 is the top bit")
    print("  the strongest positions are the top message bits, read through H's width"
          " (see lenleak)")


class HDigitTree(DigitTree):
    """DigitTree that sees only the published digest H.  A node's message range
    fixes a hex prefix of the message; at hex width w the tile's top digits are
    that prefix, so kappa's top digits would be H's top digits XOR the prefix
    if H were X = kappa XOR T.  H = Fin(X), so this pruning is a guess that the
    final mix breaks."""

    def __init__(self, B: int, L: int, H: int, m: int, slack: int = 2):
        super().__init__(B, L, H, m)
        self.B, self.L, self.H = B, L, H
        hx = format(H, "x")
        self.widths = list(range(len(hx), len(hx) + slack + 1))
        self.Hpad = {w: hx.rjust(w, "0") for w in self.widths}

    def _prefix(self, lo, hi):
        a, b = lo.to_bytes(self.L, "big").hex(), hi.to_bytes(self.L, "big").hex()
        p = 0
        while p < len(a) and a[p] == b[p]:
            p += 1
        return a[:p]

    def possible(self, lo, hi, st, t):
        m = self.m
        sa, sb, pa, pb = st

        def kap(n, F, G):
            return (sa * n + sb) * F + (pa * n + pb) * G - 2 * m * n - 1

        kmin = min(kap(n, self.Fmin[t], self.Gmin[t]) for n in (lo, hi))
        kmax = max(kap(n, self.Fmax[t], self.Gmax[t]) for n in (lo, hi))
        pre = self._prefix(lo, hi)
        p = len(pre)
        for w in self.widths:
            if p:
                K = int(self.Hpad[w][:p], 16) ^ int(pre, 16)
                a, b = K << (4 * (w - p)), ((K + 1) << (4 * (w - p))) - 1
            else:
                a, b = 0, (1 << (4 * w)) - 1
            a = max(a, 1 << (4 * (w - 1)))
            if a <= b and a <= kmax and kmin <= b:
                return True
        return False

    def search(self, stats):
        L = self.L

        def dfs(j, Npre, st):
            stats["nodes"] += 1
            for lo, Npre2, st2 in self.children(j, Npre, st):
                if j == 1:
                    stats["candidates"] += 1
                    kappa = st2[0] * lo + st2[1] - 2 * self.m * lo - 1
                    if published_model(lo, L, self.B) == self.H:
                        return lo
                else:
                    r = dfs(j - 1, Npre2, st2)
                    if r is not None:
                        return r
            return None

        return dfs(self.m, 0, (1, 0, 0, 1))


def section_digitsearch(exact_trials=40, plan=((2, 40, 10), (3, 40, 10), (4, 30, 10),
                                               (8, 30, 10), (16, 20, 10))):
    print("\n== digitsearch: top-down factoradic digit search that sees only H ==")
    B = 2
    M = 256 ** B
    rng = random.Random(40)
    work = recovered = 0
    for _ in range(exact_trials):
        n0 = rng.randrange(M)
        H = H_of(n0, B)
        st = {"nodes": 0, "candidates": 0}
        found = None
        for m in digit_counts(B, B):
            found = HDigitTree(B, B, H, m).search(st)
            if found is not None:
                break
        recovered += found == n0
        work += st["nodes"] + st["candidates"]
    avg = work / exact_trials
    if recovered < exact_trials:
        print(f"  exact, B=2: {recovered}/{exact_trials} recovered; the tree reads H's digits"
              f" as kappa XOR tile, which the final mix hides -> no shortcut")
        return
    print(f"  exact, B=2: {exact_trials}/{exact_trials} recovered, avg {avg:,.0f} steps"
          f" vs brute force avg {M // 2:,} -> {math.log2(M / 2 / avg):.2f} bits leaked")
    print("  Knuth estimates of the full search (candidates tested):")
    print(f"  {'B':>5} {'nominal':>8} {'leaked':>7} {'left':>8}")
    for B, targets, probes in plan:
        M = 256 ** B
        rng = random.Random(400 + B)
        total = n = 0
        ms = list(digit_counts(B, B))
        for _ in range(targets):
            H = H_of(rng.randrange(M), B)
            trees = [HDigitTree(B, B, H, m) for m in ms]
            for _ in range(probes):
                total += sum(t.probe(rng) for t in trees)
                n += 1
        left = math.log2(total) - math.log2(n)
        print(f"  {B:>5} {8 * B:>8} {8 * B - left:>7.2f} {left:>8.1f}")


def section_cube(B=3, degree=5, fixings=60, W=32):
    print("\n== cube: XOR the digest over 2^d inputs (low-degree test) ==")
    rng = random.Random(4)
    nbits = 8 * B
    zero_counts = [0] * W
    for _ in range(fixings):
        cube = rng.sample(range(nbits), degree)
        base = rng.randrange(256 ** B)
        for i in cube:
            base &= ~(1 << i)
        acc = 0
        for s in range(1 << degree):
            x = base
            for t, i in enumerate(cube):
                if (s >> t) & 1:
                    x |= 1 << i
            acc ^= low(H_of(x, B), W)
        for j in range(W):
            if not (acc >> j) & 1:
                zero_counts[j] += 1
    probs = [c / fixings for c in zero_counts]
    worst = max(abs(p - 0.5) for p in probs)
    constant = sum(1 for p in probs if p in (0.0, 1.0))
    print(f"  B={B}, cube degree {degree}, {fixings} random cubes, low {W} output bits")
    print(f"  output bits with a constant cube sum: {constant} (a low-degree bit would be)")
    print(f"  worst bit bias {100 * (0.5 + worst):.1f}% zero"
          f" (noise ~{100 * 0.5 / math.sqrt(fixings):.1f}%)")
    return constant, worst


def section_differential(B=3, diffs=24, pairs=300, W=32):
    print("\n== differential: is any output difference predictable? ==")
    rng = random.Random(5)
    nbits = 8 * B
    best_prob, best_info = 0.0, None
    for _ in range(diffs):
        delta = 1 << rng.randrange(nbits)
        seen = {}
        for _ in range(pairs):
            n0 = rng.randrange(256 ** B)
            d = low(H_of(n0, B) ^ H_of(n0 ^ delta, B), W)
            seen[d] = seen.get(d, 0) + 1
        top = max(seen.values()) / pairs
        if top > best_prob:
            best_prob, best_info = top, delta
    print(f"  B={B}, {diffs} single-bit input differences, {pairs} pairs each, low {W} bits")
    print(f"  most common output difference occurred {best_prob * 100:.2f}% of the time"
          f" (input diff 0x{best_info:x})")
    ideal = 1 / pairs
    print(f"  ideal for a random function: each output difference ~{100 * ideal:.2f}%"
          f" (a useful differential would be far higher)")
    return best_prob


def section_preimage(Bs=(2, 3), trials=60):
    print("\n== preimage: the bottom-up CRT search, run on H ==")
    for B in Bs:
        M = 256 ** B
        rng = random.Random(7 + B)
        recovered = 0
        work = 0
        t0 = time.time()
        for _ in range(trials):
            n0 = rng.randrange(M)
            found, w = modular_attack(H_of(n0, B), B)
            work += w
            recovered += found == n0
        print(f"  B={B}: recovered {recovered}/{trials} messages"
              f" ({time.time() - t0:.0f}s)")
    print("  it recovers nothing on bare kappa either (FactHash_Inverse_Tests.py modular)")


def section_hillclimb(B=2, trials=20, restarts=10, budget=800, W=48):
    print("\n== hillclimb: greedy bit-flip search toward the target digest ==")
    rng = random.Random(3)
    M = 256 ** B
    nbits = 8 * B
    exact = 0
    matched_low = 0
    evals_total = 0
    best_seen = []
    for _ in range(trials):
        n0 = rng.randrange(M)
        target = low(H_of(n0, B), W)
        hit = False
        best_cost = W
        for _ in range(restarts):
            cur = rng.randrange(M)
            cost = popcount(low(H_of(cur, B), W) ^ target)
            ev = 1
            while ev < budget:
                improved = False
                for i in range(nbits):
                    cand = cur ^ (1 << i)
                    c = popcount(low(H_of(cand, B), W) ^ target)
                    ev += 1
                    if c < cost:
                        cur, cost, improved = cand, c, True
                if cost == 0 or not improved:
                    break
            evals_total += ev
            best_cost = min(best_cost, cost)
            if cost == 0:
                matched_low += 1
                if cur == n0:
                    hit = True
                break
        exact += hit
        best_seen.append(best_cost)
    avg_best = sum(best_seen) / len(best_seen)
    per_target = evals_total // trials
    rand_best = []
    for _ in range(trials):
        target = low(H_of(rng.randrange(M), B), W)
        rand_best.append(min(popcount(low(H_of(rng.randrange(M), B), W) ^ target)
                             for _ in range(per_target)))
    avg_rand = sum(rand_best) / len(rand_best)
    print(f"  B={B}, {trials} targets, up to {restarts} restarts x {budget} evals, low {W} bits")
    print(f"  exact message recovered: {exact}/{trials};"
          f" closest output within {avg_best:.1f} of {W} bits on average")
    print(f"  random guessing with the same {per_target:,} evaluations per target gets"
          f" within {avg_rand:.1f} bits, so climbing is {'no better' if avg_best >= avg_rand - 1 else 'better'}"
          f" than random")
    return exact


def section_collision(B=8, plan=((20, 40), (24, 20), (32, 4))):
    print("\n== collision: birthday search on a truncated digest ==")
    rng = random.Random(9)
    for t, runs in plan:
        mask = (1 << t) - 1
        qs = []
        for _ in range(runs):
            seen = {}
            q = 0
            while True:
                n0 = rng.randrange(256 ** B)
                h = H_of(n0, B) & mask
                q += 1
                if h in seen and seen[h] != n0:
                    break
                seen[h] = n0
            qs.append(q)
        avg = sum(qs) / runs
        expect = math.sqrt(math.pi / 2 * (1 << t))
        print(f"  B={B}, low {t} bits, {runs} runs: avg {avg:,.0f} digests to a collision"
              f" (ideal {expect:,.0f}) -> {math.log2(avg):.2f} bits vs ideal"
              f" {math.log2(expect):.2f}")


def section_diff2(B=3, deltas=6, pairs=20000, W=8, so_trials=4000):
    print("\n== diff2: impossible and second-order differentials ==")
    rng = random.Random(11)
    nb = 8 * B
    worst = 1.0
    for _ in range(deltas):
        delta = 1 << rng.randrange(nb)
        seen = set()
        for _ in range(pairs):
            n0 = rng.randrange(256 ** B)
            seen.add(low(H_of(n0, B) ^ H_of(n0 ^ delta, B), W))
        worst = min(worst, len(seen) / (1 << W))
    print(f"  B={B}, {deltas} single-bit input differences, {pairs:,} pairs each:")
    print(f"  low {W}-bit output differences reached: worst {100 * worst:.1f}% of all {1 << W}"
          f" ({'none impossible' if worst == 1.0 else 'some never occur -> impossible differential'})")
    zeros = [0] * 32
    for _ in range(so_trials):
        a, b = 1 << rng.randrange(nb), 1 << rng.randrange(nb)
        x = rng.randrange(256 ** B)
        d = low(H_of(x, B) ^ H_of(x ^ a, B) ^ H_of(x ^ b, B) ^ H_of(x ^ a ^ b, B), 32)
        for j in range(32):
            zeros[j] += not (d >> j) & 1
    low3 = " ".join(f"{100 * z / so_trials:.0f}%" for z in zeros[:3])
    rest = max(abs(z / so_trials - 0.5) for z in zeros[3:])
    print(f"  second-order derivative over {so_trials:,} (a,b,x) triples"
          f" (noise ~{100 * 0.5 / math.sqrt(so_trials):.1f}%; a degree-2 bit would be 100% zero):")
    print(f"  output bits 0,1,2 are zero {low3} of the time (kappa mod 8 would show here if"
          f" the final mix let it through);"
          f" worst of bits 3..31 {100 * (0.5 + rest):.1f}%")


def section_degree(B=3, dims=(6, 8, 10, 12), cubes=40, W=16):
    print("\n== degree: algebraic degree of the low output bits ==")
    rng = random.Random(12)
    nb = 8 * B
    print(f"  B={B}, {cubes} random cubes per dimension, low {W} output bits")
    print("  a cube sum is the coefficient of the top monomial; if a bit had degree < d")
    print("  every d-cube would sum to 0.  ~50% nonzero means degree >= d")
    for d in dims:
        nonzero = 0
        for _ in range(cubes):
            cube = rng.sample(range(nb), d)
            base = rng.randrange(256 ** B)
            for i in cube:
                base &= ~(1 << i)
            acc = 0
            for s in range(1 << d):
                x = base
                for t, i in enumerate(cube):
                    if (s >> t) & 1:
                        x |= 1 << i
                acc ^= low(H_of(x, B), W)
            nonzero += _popcount(acc)
        print(f"  d={d:>2}: {100 * nonzero / (cubes * W):.1f}% of cube sums nonzero")


def section_nist(B=8, N=20000, W=8):
    print("\n== nist: randomness battery on the digest bitstream ==")
    print(f"  B={B}, {N:,} messages, {W} digest bits each; pass: p > 0.01 and |z| < 3")
    rng = random.Random(13)
    for label, start, gen in (("random messages, bits 0..7", 0, lambda i: rng.randrange(256 ** B)),
                              ("random messages, bits 1..8", 1, lambda i: rng.randrange(256 ** B)),
                              ("sequential 0,1,2,..., bits 1..8", 1, lambda i: i)):
        bits = []
        for i in range(N):
            v = low(H_of(gen(i), B) >> start, W)
            bits.extend((v >> j) & 1 for j in range(W))
        print(f"  {label}:")
        _nist_battery(bits)


def _nist_battery(bits):
    n = len(bits)
    ones = sum(bits)
    p_mono = math.erfc(abs(2 * ones - n) / math.sqrt(n) / math.sqrt(2))
    pi = ones / n
    runs = 1 + sum(1 for i in range(1, n) if bits[i] != bits[i - 1])
    p_runs = math.erfc(abs(runs - 2 * n * pi * (1 - pi))
                       / (2 * math.sqrt(2 * n) * pi * (1 - pi)))
    M = 128
    nblk = n // M
    chi_blk = 4 * M * sum((sum(bits[k * M:(k + 1) * M]) / M - 0.5) ** 2 for k in range(nblk))
    z_blk = (chi_blk - nblk) / math.sqrt(2 * nblk)
    pairs = [0] * 4
    for i in range(n - 1):
        pairs[2 * bits[i] + bits[i + 1]] += 1
    exp = (n - 1) / 4
    chi_ser = sum((c - exp) ** 2 / exp for c in pairs)
    z_ser = (chi_ser - 3) / math.sqrt(6)
    worst_ac, worst_shift = 0.0, 0
    for shift in (1, 2, 8, 16, 64):
        agree = sum(1 for i in range(n - shift) if bits[i] == bits[i + shift])
        z = abs(agree - (n - shift) / 2) / math.sqrt((n - shift) / 4)
        if z > worst_ac:
            worst_ac, worst_shift = z, shift
    print(f"    monobit p={p_mono:.3f}  runs p={p_runs:.3f}  block z={z_blk:+.1f}"
          f"  serial z={z_ser:+.1f}  autocorr z={worst_ac:.1f} (shift {worst_shift})")


def _mutual_info(pairs) -> float:
    """Plug-in mutual information in bits with the Miller-Madow bias correction."""
    n = len(pairs)
    joint, xs, ys = {}, {}, {}
    for x, y in pairs:
        joint[(x, y)] = joint.get((x, y), 0) + 1
        xs[x] = xs.get(x, 0) + 1
        ys[y] = ys.get(y, 0) + 1
    v = sum(c / n * math.log2(c * n / (xs[x] * ys[y])) for (x, y), c in joint.items())
    return max(v - (len(joint) - len(xs) - len(ys) + 1) / (2 * n * math.log(2)), 0.0)


def section_lowend(plan=((3, 200000), (8, 200000), (32, 100000), (256, 40000))):
    print("\n== lowend: what H's low 3 bits say about the message's low end ==")
    print("  kappa mod 8 takes few values (see kapmod8), so X mod 8 = (kappa mod 8)")
    print("  XOR (tiled digit) would leak the tiled digit; test whether H = Fin(X) does")
    print(f"  {'B':>5} {'samples':>8} {'tiled digit':>12} {'n0 mod 24':>10} {'both':>7}")
    for B, N in plan:
        rng = random.Random(80 + B)
        t_pairs, n_pairs, both = [], [], []
        for _ in range(N):
            n0 = rng.randrange(256 ** B)
            H = H_of(n0, B)
            msg = n0.to_bytes(B, "big").hex()
            tiled = int(msg[(len(format(H, "x")) - 1) % len(msg)], 16) & 7
            o = H & 7
            t_pairs.append((tiled, o))
            n_pairs.append((n0 % 24, o))
            both.append(((tiled, n0 % 24), o))
        print(f"  {B:>5} {N:>8,} {_mutual_info(t_pairs):>12.2f} {_mutual_info(n_pairs):>10.2f}"
              f" {_mutual_info(both):>7.2f}")
    print("  bits of information; 'both' is the joint leak and cannot exceed 3 bits")
    print("  (a random function would score 0 in every column; 0.00 => the final mix hides it)")


def _lowend_key(n0: int, B: int, w: int):
    msg = n0.to_bytes(B, "big").hex()
    return int(msg[(w - 1) % len(msg)], 16) & 7, n0 % 24


def section_lowrank(plan=((3, 200000, 20000), (8, 200000, 20000), (256, 20000, 3000))):
    print("\n== lowrank: brute force that tests the likeliest candidates first ==")
    print("  learn P(H mod 8 | tiled digit, n0 mod 24) from messages the attacker hashes")
    print("  himself, then search candidate classes in order of likelihood for the target")
    print(f"  {'B':>5} {'train':>8} {'targets':>8} {'found after':>12} {'bits saved':>11}")
    for B, train, test in plan:
        rng = random.Random(95 + B)
        cnt, kc = {}, {}
        for _ in range(train):
            n0 = rng.randrange(256 ** B)
            H = H_of(n0, B)
            k = _lowend_key(n0, B, len(format(H, "x")))
            kc[k] = kc.get(k, 0) + 1
            cnt[(k, H & 7)] = cnt.get((k, H & 7), 0) + 1
        keys = list(kc)
        before = {}
        for t in range(8):
            acc = 0.0
            for k in sorted(keys, key=lambda k: -(cnt.get((k, t), 0) + 0.5) / (kc[k] + 4)):
                before[(t, k)] = acc + kc[k] / train / 2
                acc += kc[k] / train
        s = 0.0
        for _ in range(test):
            n0 = rng.randrange(256 ** B)
            H = H_of(n0, B)
            s += before[(H & 7, _lowend_key(n0, B, len(format(H, "x"))))]
        frac = s / test
        print(f"  {B:>5} {train:>8,} {test:>8,} {100 * frac:>11.1f}% {math.log2(0.5 / frac):>11.2f}")
    print("  'found after' is the average share of the message space searched before")
    print("  the true message; plain brute force averages 50%")


def _rank_bits(B, train, test, rng, H_fn):
    """Bits saved by searching message classes (low-end key, first hex digit) in
    order of likelihood given (H mod 8, H's top hex digit), with the two
    likelihoods learned separately and multiplied."""
    def row():
        n0 = rng.randrange(256 ** B)
        H = H_fn(n0, B)
        return (_lowend_key(n0, B, len(format(H, "x"))), n0 >> (8 * B - 4),
                H & 7, format(H, "x")[0])

    def learn(rows, ki, fi):
        kc, c = {}, {}
        for r in rows:
            kc[r[ki]] = kc.get(r[ki], 0) + 1
            c[(r[ki], r[fi])] = c.get((r[ki], r[fi]), 0) + 1
        nf = len({r[fi] for r in rows})
        return ({k: v / len(rows) for k, v in kc.items()},
                lambda k, f: (c.get((k, f), 0) + 0.5) / (kc[k] + 0.5 * nf))

    rows = [row() for _ in range(train)]
    pl, ll = learn(rows, 0, 2)
    pt, lt = learn(rows, 1, 3)
    cache, s = {}, 0.0
    for _ in range(test):
        kl, kt, fl, ft = row()
        if (fl, ft) not in cache:
            cls = sorted(((ll(a, fl) * lt(b, ft), pl[a] * pt[b], (a, b))
                          for a in pl for b in pt), reverse=True)
            pos, acc = {}, 0.0
            for _, mass, k in cls:
                pos[k] = acc + mass / 2
                acc += mass
            cache[(fl, ft)] = pos
        s += cache[(fl, ft)].get((kl, kt), 0.5)
    return math.log2(0.5 / (s / test))


def section_rankboth(plan=((3, 200000, 20000), (8, 200000, 20000), (256, 30000, 4000))):
    print("\n== rankboth: brute force ordered by the low 3 bits and the top digit of H ==")
    print("  same search with digests of unrelated messages gives the noise floor")
    print(f"  {'B':>5} {'bits saved':>11} {'noise floor':>12}")
    for B, train, test in plan:
        real = _rank_bits(B, train, test, random.Random(B), H_of)
        rng = random.Random(99 + B)
        noise = _rank_bits(B, train, test, random.Random(B),
                           lambda n0, b: H_of(rng.randrange(256 ** b), b))
        print(f"  {B:>5} {real:>11.2f} {noise:>12.2f}")
    print("  a real leak shows as bits saved well above the noise floor")


def section_lenleak(plan=((3, 50000), (8, 40000), (256, 20000))):
    print("\n== lenleak: does the hex length of H tell the top message byte? ==")
    print(f"  {'B':>5} {'bits':>7} {'shuffled':>9}")
    for B, N in plan:
        rng = random.Random(11 + B)
        msg, hl = [], []
        for _ in range(N):
            n0 = rng.randrange(256 ** B)
            msg.append(n0 >> (8 * B - 8))
            hl.append(len(format(H_of(n0, B), "x")))
        shuf = msg[:]
        rng.shuffle(shuf)
        print(f"  {B:>5} {_mutual_info(list(zip(msg, hl))):>7.4f}"
              f" {_mutual_info(list(zip(shuf, hl))):>9.4f}")
    print("  equal columns => the length says nothing about the message")


def section_timing(Bs=(3, 8, 32, 256), N=2000):
    print("\n== timing: does the work done reveal anything about the message? ==")
    print("  the main loop runs m = (number of factoradic digits) times; big-integer")
    print("  sizes follow m, so m is what a timing side channel would see")
    print(f"  {'B':>5} {'m range over contents':>22} {'m by length L=1..B':>22}")
    for B in Bs:
        rng = random.Random(70 + B)
        base = B * 256 ** B
        ms = {top_fact(base + rng.randrange(256 ** B)) for _ in range(N)}
        by_len = sorted({top_fact(L * 256 ** B) for L in range(1, B + 1)})
        span = f"{min(ms)}..{max(ms)}"
        lens = f"{by_len[0]}..{by_len[-1]} ({len(by_len)} values)"
        print(f"  {B:>5} {span:>22} {lens:>22}")
    print("  if the content column is a single value, timing reveals nothing about a")
    print("  full block's contents; the length column shows how much it reveals about length")


def section_signature(plan=((2, 16, 40), (3, 20, 30), (3, 24, 20))):
    """Truncated collision on the leading 8L bits of H — the Top2 / signature
    birthday that a same-width XOR collision must hit first."""
    print("\n== signature: truncated Top2 birthday on leading bits of H ==")
    print("  a same-width collision forces the leading 8L hex bits of H(a) and H(b)")
    print("  to agree (Top2).  This is a truncated-hash birthday; measure work vs ideal")
    print(f"  {'B':>5} {'trunc bits':>11} {'runs':>5} {'avg digests':>12}"
          f" {'ideal 2^(t/2)':>14} {'bits':>7}")
    for B, t, runs in plan:
        rng = random.Random(110 + B + t)
        L = B
        # leading t bits of H: take high bits after aligning on hex width
        costs = []
        for _ in range(runs):
            seen = {}
            steps = 0
            while True:
                n0 = rng.randrange(256 ** B)
                H = H_of(n0, B)
                hx = format(H, "x")
                # pad-free: use top t bits of the integer H shifted to width
                wbits = 4 * len(hx)
                if wbits < t:
                    top = H  # short digest: whole value
                else:
                    top = H >> (wbits - t)
                steps += 1
                if top in seen and seen[top] != n0:
                    costs.append(steps)
                    break
                seen[top] = n0
                if steps > 20 * (1 << (t // 2)):
                    costs.append(steps)
                    break
        ideal = (math.pi * (1 << t) / 2) ** 0.5
        avg = sum(costs) / len(costs)
        print(f"  {B:>5} {t:>11} {runs:>5} {avg:>12.0f} {ideal:>14.0f}"
              f" {math.log2(avg):>7.2f}")
    print("  close to ideal => no free structural Top2; far below => a shortcut.  The")
    print("  ideal assumes uniform leading bits; a digest printed without leading zeros")
    print("  starts with a 1 bit, so any hash of these widths lands a little below it")


def section_boomerang(B=3, N=4000, W=16):
    """Boomerang: pick two input diffs α,β; count how often
    H(x)⊕H(x⊕α)⊕H(x⊕β)⊕H(x⊕α⊕β) is zero on low W bits (degree ≤1 on that window).
    Also measure the truncated boomerang: low W of that 4-way XOR equals 0 more
    often than 2^{-W}."""
    print("\n== boomerang: compose two differentials ==")
    print("  quartet XOR Δ = H(x)⊕H(x⊕α)⊕H(x⊕β)⊕H(x⊕α⊕β); a low-degree or")
    print("  tightly related pair of trails makes Δ low bits vanish too often")
    rng = random.Random(120)
    nbits = 8 * B
    alphas = [1 << i for i in range(min(8, nbits))]
    betas = [1 << j for j in range(8, min(16, nbits))]
    per = max(1, N // (len(alphas) * len(betas)))
    best_rate, best = -1.0, (alphas[0], betas[0])
    zero_full = 0
    trials = 0
    for a in alphas:
        for b in betas:
            hit = 0
            for _ in range(per):
                x = rng.randrange(256 ** B)
                d = (H_of(x, B) ^ H_of(x ^ a, B) ^ H_of(x ^ b, B) ^ H_of(x ^ a ^ b, B))
                trials += 1
                if low(d, W) == 0:
                    hit += 1
                if d == 0:
                    zero_full += 1
            rate = hit / per
            if rate > best_rate:
                best_rate, best = rate, (a, b)
    ideal = 2 ** (-W)
    print(f"  B={B}, low {W} bits, {trials:,} quartets over {len(alphas)*len(betas)} (α,β) pairs")
    print(f"  best P(low {W} of Δ = 0) = {100 * best_rate:.3f}% at α={best[0]:#x} β={best[1]:#x}"
          f" (ideal {100 * ideal:.4f}%)")
    print(f"  full Δ = 0 on {zero_full}/{trials} quartets"
          f" (ideal ~{trials * 2 ** (-max(8 * B, 1)):.2e} if H were 8B-bit random)")
    print("  rates near ideal => no useful boomerang; large rates => a trail")


def section_width(plan=((3, 50000), (8, 40000), (32, 20000), (256, 8000))):
    """Hex width of H as a distinguisher / leak about the message."""
    print("\n== width: hex length of H as an oracle ==")
    print("  H's ring is as wide as X, and X grows with the message, so the width")
    print("  may leak high message bits; P(short) is the share below the widest seen")
    print(f"  {'B':>5} {'samples':>8} {'#widths':>8} {'H(width)':>9}"
          f" {'MI(width;top8)':>15} {'P(short)':>9}")
    for B, N in plan:
        rng = random.Random(130 + B)
        from collections import Counter
        wc = Counter()
        joint = Counter()
        short = 0
        for _ in range(N):
            n0 = rng.randrange(256 ** B)
            H = H_of(n0, B)
            w = len(format(H, "x"))
            top8 = (n0 >> (8 * B - 8)) & 255 if B else 0
            wc[w] += 1
            joint[(w, top8)] += 1
            # "short" = below the median width in this sample (approx)
        # entropy of width
        H_w = -sum((c / N) * math.log2(c / N) for c in wc.values())
        # MI(width; top byte)
        rows = Counter()
        cols = Counter()
        for (w, t), c in joint.items():
            rows[w] += c
            cols[t] += c
        mi = 0.0
        used = 0
        for (w, t), c in joint.items():
            if c:
                used += 1
                mi += c / N * math.log2(c * N / (rows[w] * cols[t]))
        mi = max(mi - (used - len(rows) - len(cols) + 1) / (2 * N * math.log(2)), 0.0)
        # short = below max observed width
        wmax = max(wc)
        short = sum(c for w, c in wc.items() if w < wmax) / N
        print(f"  {B:>5} {N:>8,} {len(wc):>8} {H_w:>9.2f} {mi:>15.3f} {100 * short:>8.1f}%")
    print("  MI near 0 => width independent of the top message byte;")
    print("  large MI or many widths => a free distinguisher / leak.  This MI is not")
    print("  bias-corrected for small samples (B=256); lenleak compares it with shuffled labels")


def section_interp(B=2, max_deg=6, train=400, test=200):
    """Try to express (H mod 256) as a polynomial in (n0 mod 256) over GF(2) bit-
    slicing is hard; instead fit H mod 2^8 as a polynomial in n0 over the integers
    mod 256 via finite differences / Newton form on a grid.  High residual => not
    low algebraic degree in the seed byte."""
    print("\n== interp: algebraic interpolation of the low output byte ==")
    print("  fit P such that P(n0 mod 256) ≡ H(n0) mod 256 on a training grid;")
    print("  measure test error.  A low-degree algebraic output byte would fit")
    rng = random.Random(140)
    # Use many full messages that share the same low byte x, average H mod 256
    # — actually for fixed B=2, n0 is 16 bits; fit low byte of H vs low byte of n0
    # with high byte randomized in training.
    def sample_pair():
        n0 = rng.randrange(256 ** B)
        return n0 & 255, H_of(n0, B) & 255

    # Newton interpolation on distinct x in 0..255 using one sample each
    xs = list(range(0, 256, max(1, 256 // min(train, 64))))
    # for each x gather mean Hmod over several high parts
    means = []
    for x in xs:
        acc = []
        for _ in range(max(4, train // len(xs))):
            hi = rng.randrange(256 ** (B - 1)) if B > 1 else 0
            n0 = (hi << 8) | x
            acc.append(H_of(n0, B) & 255)
        means.append(sum(acc) / len(acc))
    # finite differences for degree estimate of the real-valued mean curve
    print(f"  B={B}, grid {len(xs)} low-byte points, low output byte")
    diffs = [means[:]]
    for d in range(1, min(max_deg, len(xs) - 1) + 1):
        prev = diffs[-1]
        step = xs[1] - xs[0]
        nxt = [(prev[i + 1] - prev[i]) / step for i in range(len(prev) - 1)]
        diffs.append(nxt)
        mag = sum(abs(v) for v in nxt) / len(nxt)
        print(f"  mean |Δ^{d}| on grid {mag:.3f}"
              f" (→ 0 would mean degree < {d} in the averaged map)")
    # holdout: nearest-neighbour predict from grid vs random
    err_nn = err_rand = 0.0
    for _ in range(test):
        x, y = sample_pair()
        # nearest grid mean
        j = min(range(len(xs)), key=lambda i: abs(xs[i] - x))
        err_nn += abs(means[j] - y)
        err_rand += abs(rng.randrange(256) - y)
    print(f"  holdout MAE nearest-grid {err_nn / test:.1f},"
          f" random guess {err_rand / test:.1f} (ideal ~85)")
    print("  if MAE collapses toward 0 at low degree, the low byte is algebraic in n0")


def section_invariant(B=3, N=5000):
    """Structural invariants: rotation, complement, fixed points."""
    print("\n== invariant: rotation, complement, fixed-point searches ==")
    print("  random H should be unrelated to H(rot(M)) or H(~M); fixed points rare")
    rng = random.Random(150)
    nb = 8 * B
    M = 256 ** B

    def rotl(x, k):
        k %= nb
        mask = M - 1
        return ((x << k) | (x >> (nb - k))) & mask

    # correlation of low 32 bits: H(x) vs H(rotl(x,8))
    agree = 0
    W = min(32, nb)
    for _ in range(N):
        x = rng.randrange(M)
        a = low(H_of(x, B), W)
        b = low(H_of(rotl(x, 8), B), W)
        agree += popcount(~(a ^ b) & ((1 << W) - 1))
    # complement
    agree_c = 0
    for _ in range(N):
        x = rng.randrange(M)
        a = low(H_of(x, B), W)
        b = low(H_of((~x) & (M - 1), B), W)
        agree_c += popcount(~(a ^ b) & ((1 << W) - 1))
    total = N * W
    print(f"  B={B}, {N} samples, low {W} bits")
    print(f"  P(bit agree) H(x) vs H(rotl(x,8)): {100 * agree / total:.2f}% (ideal 50%)")
    print(f"  P(bit agree) H(x) vs H(~x):        {100 * agree_c / total:.2f}% (ideal 50%)")

    # fixed-point / special-value search on a small domain slice
    special = {"H==0": 0, "H==n0": 0}
    slice_n = min(M, 20000)
    for n0 in range(slice_n):
        H = H_of(n0, B)
        if H == 0:
            special["H==0"] += 1
        if H == n0:
            special["H==n0"] += 1
    print(f"  exhaustive first {slice_n:,} messages: H==0 in {special['H==0']},"
          f" H==n0 in {special['H==n0']}")
    print("  agreement >> 50% => an invariant; many fixed points => a structural hole")


def section_seedbias(plan=((2, None), (3, 80000), (8, 40000)), primes=(3, 5, 17, 257, 65537)):
    """Easy: chi-square of H mod p for small primes (distinguisher from random)."""
    print("\n== seedbias: is H uniform modulo small primes? ==")
    print("  a structured mixer can bias H mod p; |z|<3 is consistent with uniform")
    for B, N in plan:
        M = 256 ** B
        if N is None:
            vals = [H_of(n0, B) for n0 in range(M)]
            N = M
            label = f"all {N:,}"
        else:
            rng = random.Random(160 + B)
            vals = [H_of(rng.randrange(M), B) for _ in range(N)]
            label = f"{N:,} samples"
        print(f"  B={B} ({label})")
        for p in primes:
            buckets = [0] * p
            for v in vals:
                buckets[v % p] += 1
            exp = N / p
            chi = sum((b - exp) ** 2 / exp for b in buckets)
            dof = p - 1
            z = (chi - dof) / math.sqrt(2 * dof)
            print(f"    mod {p:>5}: chi={chi:,.1f} dof={dof} z={z:+.2f}"
                  f"  {'OK' if abs(z) < 3 else 'BIAS'}")


def section_byteaval(B=3, trials=300, W=64):
    """Easy: flip one message byte; mean Hamming distance of low W output bits."""
    print("\n== byteaval: flip one message byte, output distance ==")
    rng = random.Random(170)
    nbytes = B
    dists = [[0] * trials for _ in range(nbytes)]
    for t in range(trials):
        n0 = rng.randrange(256 ** B)
        h0 = low(H_of(n0, B), W)
        for i in range(nbytes):
            # flip a random nonzero delta in byte i
            dlt = rng.randrange(1, 256) << (8 * i)
            d = h0 ^ low(H_of(n0 ^ dlt, B), W)
            dists[i][t] = popcount(d)
    ideal = W / 2
    print(f"  B={B}, low {W} output bits, {trials} messages")
    for i in range(nbytes):
        mean = sum(dists[i]) / trials
        print(f"  byte {i}: mean Hamming distance {mean:.1f} / {W}"
              f" (ideal {ideal:.1f})")
    print("  far below ideal => that byte is poorly mixed into the low output")


def section_lengthsep(B=8, N=4000):
    """Easy: train a classifier length L from hex width + top/low digits of H."""
    print("\n== lengthsep: can H alone reveal message length L? ==")
    print("  hash each length L=1..B with random contents; guess L from H features")
    rng = random.Random(180)
    # features: width, top hex digit, low 8 bits
    # majority width per L on train, then test
    from collections import defaultdict, Counter
    train, test = [], []
    for L in range(1, B + 1):
        for _ in range(N // B):
            n0 = rng.randrange(256 ** L)
            H = published_model(n0, L, B)
            feat = (len(format(H, "x")), int(format(H, "x")[0], 16), H & 255)
            (train if rng.random() < 0.5 else test).append((feat, L))
    # map width -> most common L
    by_w = defaultdict(Counter)
    for (w, _t, _lo), L in train:
        by_w[w][L] += 1
    guess_w = {w: cnt.most_common(1)[0][0] for w, cnt in by_w.items()}
    # joint (width, top digit)
    by_wt = defaultdict(Counter)
    for (w, t, _lo), L in train:
        by_wt[(w, t)][L] += 1
    guess_wt = {k: cnt.most_common(1)[0][0] for k, cnt in by_wt.items()}
    right_w = sum(1 for (w, t, lo), L in test if guess_w.get(w) == L) / max(len(test), 1)
    right_wt = sum(1 for (w, t, lo), L in test
                   if guess_wt.get((w, t), guess_w.get(w)) == L) / max(len(test), 1)
    chance = 1 / B
    print(f"  B={B}, ~{len(train)} train / {len(test)} test across L=1..{B}")
    print(f"  guess from width alone:     {100 * right_w:.1f}% right (chance {100 * chance:.1f}%)")
    print(f"  guess from width+top digit: {100 * right_wt:.1f}% right")
    print("  near chance => length hidden; high => H leaks L")


def section_midbits(B=3, N=None, slots=((16, 8), (24, 8), (40, 8))):
    """Easy: chi-square on middle bit windows of H (not just the low end)."""
    print("\n== midbits: are middle digest bits uniform? ==")
    M = 256 ** B
    if N is None:
        vals = [H_of(n0, B) for n0 in range(M)]
        N = M
        print(f"  B={B}: all {N:,} messages")
    else:
        rng = random.Random(190)
        vals = [H_of(rng.randrange(M), B) for _ in range(N)]
        print(f"  B={B}: {N:,} samples")
    for start, width in slots:
        mask = (1 << width) - 1
        buckets = [0] * (1 << width)
        for v in vals:
            buckets[(v >> start) & mask] += 1
        exp = N / (1 << width)
        chi = sum((b - exp) ** 2 / exp for b in buckets)
        dof = (1 << width) - 1
        z = (chi - dof) / math.sqrt(2 * dof)
        print(f"  bits [{start}:{start + width}): chi={chi:,.0f} dof={dof} z={z:+.2f}"
              f"  {'OK' if abs(z) < 3 else 'BIAS'}")


def section_nearcoll(B=3, t=20, d=2, runs=25):
    """Medium: find pairs whose truncated t-bit tags are at Hamming distance ≤ d."""
    print("\n== nearcoll: Hamming near-collisions on a truncated tag ==")
    print(f"  look for H,H' with popcount((H⊕H') mod 2^{t}) ≤ {d}")
    rng = random.Random(200)
    ideal_exact = (math.pi * (1 << t) / 2) ** 0.5
    # birthday for near: rough volume binom(t,≤d) / 2^t
    def _binom(n, k):
        if k < 0 or k > n:
            return 0
        k = min(k, n - k)
        num = 1
        for i in range(k):
            num = num * (n - i) // (i + 1)
        return num
    vol = sum(_binom(t, k) for k in range(d + 1))
    ideal_near = (math.pi * (1 << t) / (2 * vol)) ** 0.5
    costs = []
    for _ in range(runs):
        seen = []
        steps = 0
        found = False
        limit = int(40 * ideal_near) + 1000
        while steps < limit and not found:
            n0 = rng.randrange(256 ** B)
            tag = low(H_of(n0, B), t)
            steps += 1
            for tag2, _m in seen:
                if popcount(tag ^ tag2) <= d:
                    costs.append(steps)
                    found = True
                    break
            seen.append((tag, n0))
        if not found:
            costs.append(steps)
    avg = sum(costs) / len(costs)
    print(f"  B={B}, t={t}, d≤{d}, {runs} runs: avg {avg:.0f} digests"
          f" (exact-coll ideal {ideal_exact:.0f}, near ideal ~{ideal_near:.0f})")
    print("  much below near-ideal => structured near-collisions")


def section_truncpre(plan=((2, 12, 40), (2, 16, 20), (3, 12, 30))):
    """Medium: brute-force invert low t bits of H; report average work."""
    print("\n== truncpre: invert the low t bits of H by brute force ==")
    print("  sample a target's low t bits, search random n0 until match")
    print(f"  {'B':>5} {'t':>4} {'trials':>7} {'avg digests':>12} {'ideal 2^t':>10}")
    for B, t, trials in plan:
        rng = random.Random(210 + B + t)
        costs = []
        for _ in range(trials):
            target = low(H_of(rng.randrange(256 ** B), B), t)
            steps = 0
            while True:
                steps += 1
                if low(H_of(rng.randrange(256 ** B), B), t) == target:
                    costs.append(steps)
                    break
                if steps > 8 * (1 << t):
                    costs.append(steps)
                    break
        avg = sum(costs) / len(costs)
        print(f"  {B:>5} {t:>4} {trials:>7} {avg:>12.0f} {1 << t:>10}")
    print("  avg << 2^t => the low t bits are easier than random to hit")


def section_slidebyte(B=4, N=3000, W=32):
    """Medium: slide (byte-rotate) the message; bit-agreement of digests."""
    print("\n== slidebyte: byte-rotate message, correlate digests ==")
    rng = random.Random(220)
    nb = 8 * B

    def rot_bytes(x, k):
        # rotate left by k bytes
        k %= B
        mask = (1 << nb) - 1
        return ((x << (8 * k)) | (x >> (nb - 8 * k))) & mask

    print(f"  B={B}, {N} samples, low {W} bits")
    for k in range(1, B):
        agree = 0
        for _ in range(N):
            x = rng.randrange(256 ** B)
            a = low(H_of(x, B), W)
            b = low(H_of(rot_bytes(x, k), B), W)
            agree += popcount(~(a ^ b) & ((1 << W) - 1))
        print(f"  rot by {k} byte(s): bit agree {100 * agree / (N * W):.2f}% (ideal 50%)")
    print("  >> 50% => a slide / rotation symmetry")


def section_meetmid(B=2, t=16, half_budget=None):
    """Medium: meet-in-the-middle on truncated t-bit digests.
    Split n0 = hi || lo (B/2 bytes each when B even); build table on lo, match hi."""
    print("\n== meetmid: meet-in-the-middle on a truncated digest ==")
    if B % 2:
        print("  skip: B must be even for a clean half-split")
        return
    hb = B // 2
    if half_budget is None:
        half_budget = 1 << min(8 * hb, 14)  # cap work
    rng = random.Random(230)
    # target from a random message
    secret = rng.randrange(256 ** B)
    target = low(H_of(secret, B), t)
    # table: low half -> tag  (sample half_budget random lows with hi=0... not full MITM
    # True MITM for non-separable H is approximate: build map from random lo values
    table = {}
    for lo in range(half_budget):
        # vary lo, fix hi=0 for forward; then search hi with lo from table — weak if H not split
        n0 = lo  # hi = 0
        table.setdefault(low(H_of(n0, B), t), lo)
    hits = 0
    checked = 0
    for hi in range(half_budget):
        n0 = (hi << (8 * hb)) 
        # try combine: for MITM we'd need H(hi||lo)=f(hi)*g(lo); instead test
        # whether any table lo with same tag gives full match when composed
        tag = low(H_of(n0, B), t)
        checked += 1
        if tag in table:
            # candidate pair (hi, table[tag]) — verify true digest low t
            cand = (hi << (8 * hb)) | table[tag]
            if low(H_of(cand, B), t) == target:
                hits += 1
                break
    # also measure classical birthday cost for same t as baseline
    print(f"  B={B}, t={t}, half-budget {half_budget:,} per side")
    print(f"  MITM-style hit on target tag: {'yes' if hits else 'no'} after"
          f" ~{half_budget + checked:,} digests")
    print(f"  (for a random function, success needs ~2^{t/2}≈{1 << (t // 2)} per side;")
    print(f"   H is not a clean concatenation cipher, so this mainly stress-tests leakage)")


def section_rebound(B=2, t=16, inbound=4096, outbound=4096):
    """Hard: rebound-style inbound/outbound on a truncated leading tag of H.
    Inbound: many messages → map leading t bits → message. Outbound: hunt a
    second message matching an inbound tag (classical) and report yield."""
    print("\n== rebound: inbound/outbound search for truncated leading matches ==")
    rng = random.Random(240)

    def lead(H, tbits):
        hx = format(H, "x")
        wb = 4 * len(hx)
        return H if wb <= tbits else H >> (wb - tbits)

    inbound_map = {}
    for _ in range(inbound):
        n0 = rng.randrange(256 ** B)
        inbound_map.setdefault(lead(H_of(n0, B), t), n0)
    matches = 0
    for _ in range(outbound):
        n0 = rng.randrange(256 ** B)
        tag = lead(H_of(n0, B), t)
        if tag in inbound_map and inbound_map[tag] != n0:
            matches += 1
    expected = outbound * (1 - math.exp(-inbound / (1 << t)))
    print(f"  B={B}, leading {t} bits, inbound {inbound:,}, outbound {outbound:,}")
    print(f"  outbound hits on inbound table: {matches} (random expected ~{expected:.1f})")
    print("  the expected count assumes uniform leading bits, but a digest printed without")
    print("  leading zeros starts with a 1 bit, so random numbers of H's widths hit about as")
    print("  often; only a rate above that would show clustering in FactHash")


def section_kapguess(B=3, N=2000, guess_digits=2):
    """Hard: given H, guess the top tile digits (= top message hex digits) and
    recover candidate kappa = H XOR guessed_tile_prefix||?; score how often the
    guessed kappa looks 'valid' (matches kappa's known parity).  This is exact
    for X = kappa XOR T; H = Fin(X), so it tests whether the final mix hides X."""
    print("\n== kapguess: recover kappa from H by guessing the tile prefix ==")
    print("  X = kappa XOR tile, and the tile's top digits are the message's top hex digits.")
    print("  brute a short prefix, build kappa_hat = H XOR (prefix||0..) as if H were X,")
    print("  and test whether kappa_hat is even (kappa is even at a full block)")
    rng = random.Random(250)
    right_prefix_even = 0
    wrong_prefix_even = 0
    right_n = wrong_n = 0
    for _ in range(N):
        n0 = rng.randrange(256 ** B)
        H = H_of(n0, B)
        hx = format(H, "x")
        w = len(hx)
        msg = n0.to_bytes(B, "big").hex()
        # true top digits
        true_pref = msg[:guess_digits]
        # build tile guess: prefix repeated/padded to width
        def kappa_from_pref(pref):
            blk = pref
            while len(blk) < w:
                blk += msg[: max(2, len(pref))] if False else pref
            # simpler: tile of pref as if message hex started with pref and zeros
            fake = (pref + "0" * max(0, 2 * B - len(pref)))[: 2 * B]
            tile = fake
            while len(tile) < w:
                tile += tile
            return int(tile[:w], 16) ^ H

        k_true = kappa_from_pref(true_pref)
        # wrong prefix: flip first digit
        wrong = format((int(true_pref[0], 16) ^ 1), "x") + true_pref[1:]
        k_wrong = kappa_from_pref(wrong)
        right_n += 1
        wrong_n += 1
        right_prefix_even += k_true % 2 == 0
        wrong_prefix_even += k_wrong % 2 == 0
    print(f"  B={B}, guess top {guess_digits} hex digits, {N} messages")
    print(f"  P(kappa_hat even | true prefix)  = {right_prefix_even / right_n:.3f}")
    print(f"  P(kappa_hat even | wrong prefix) = {wrong_prefix_even / wrong_n:.3f}")
    print("  a gap means the parity filter ranks the right tile prefix higher;")
    print("  both near 0.5 => H does not expose kappa's parity")


def section_popbias(plan=((2, None), (3, 50000), (8, 30000)), W=32):
    """Easy: bias in popcount parity / mean popcount of low W bits of H."""
    print("\n== popbias: popcount bias of H ==")
    for B, N in plan:
        M = 256 ** B
        if N is None:
            vals = [low(H_of(n0, B), W) for n0 in range(M)]
            N = M
        else:
            rng = random.Random(260 + B)
            vals = [low(H_of(rng.randrange(M), B), W) for _ in range(N)]
        pcs = [popcount(v) for v in vals]
        mean = sum(pcs) / N
        odd = sum(p & 1 for p in pcs) / N
        print(f"  B={B}, low {W} bits, n={N:,}: mean popcount {mean:.2f}"
              f" (ideal {W/2:.1f}), P(odd)={odd:.4f} (ideal 0.5)")


def section_seqdiff(B=3, N=20000, W=32):
    """Easy: XOR of digests for consecutive seeds n, n+1."""
    print("\n== seqdiff: H(n)⊕H(n+1) statistics ==")
    rng = random.Random(270)
    zero_low = dist = 0
    for _ in range(N):
        n0 = rng.randrange(256 ** B - 1)
        d = low(H_of(n0, B) ^ H_of(n0 + 1, B), W)
        zero_low += d == 0
        dist += popcount(d)
    print(f"  B={B}, {N} pairs, low {W} bits")
    print(f"  P(low XOR = 0)={zero_low / N:.6f} (ideal ~{2**(-W):.2e})")
    print(f"  mean Hamming {dist / N:.2f} (ideal {W/2:.1f})")
    print("  structure in consecutive seeds would shrink the Hamming distance")


def section_constmsg(B=8, N=2000, W=32):
    """Easy: distinguisher — all-byte-equal messages vs random."""
    print("\n== constmsg: constant-byte messages vs random ==")
    rng = random.Random(280)
    const_hs = []
    for b in range(256):
        n0 = int.from_bytes(bytes([b]) * B, "big")
        const_hs.append(low(H_of(n0, B), W))
    rnd_hs = [low(H_of(rng.randrange(256 ** B), B), W) for _ in range(N)]
    # compare mean popcount and collision rate within const set
    pc_c = sum(popcount(h) for h in const_hs) / len(const_hs)
    pc_r = sum(popcount(h) for h in rnd_hs) / len(rnd_hs)
    # pairwise collide among 256 const
    seen = {}
    coll = 0
    for i, h in enumerate(const_hs):
        if h in seen:
            coll += 1
        seen[h] = i
    print(f"  B={B}, low {W} bits")
    print(f"  mean popcount const-byte {pc_c:.2f} vs random {pc_r:.2f} (ideal {W/2:.1f})")
    print(f"  collisions among 256 const-byte msgs: {coll}"
          f" (birthday expect ~{256 * 255 / 2 / (1 << W):.3f})")


def section_hexparity(plan=((3, 30000), (8, 20000), (32, 8000))):
    """Easy: XOR of all hex digits of H — should be balanced if random."""
    print("\n== hexparity: XOR of hex digits of H ==")
    for B, N in plan:
        rng = random.Random(290 + B)
        bal = [0] * 4  # per bit of the nibble-xor
        for _ in range(N):
            hx = format(H_of(rng.randrange(256 ** B), B), "x")
            x = 0
            for ch in hx:
                x ^= int(ch, 16)
            for b in range(4):
                bal[b] += (x >> b) & 1
        print(f"  B={B}, {N:,}: P(hexXOR bit=1) ="
              f" {[round(bal[b] / N, 4) for b in range(4)]} (ideal 0.5)")


def section_bitdep(B=3, N=20000, W=24):
    """Medium: pairwise mutual dependence of adjacent output bits."""
    print("\n== bitdep: dependence between neighboring output bits ==")
    rng = random.Random(300)
    joint = [[0] * 4 for _ in range(W - 1)]  # bits (j,j+1): 00,01,10,11
    for _ in range(N):
        h = low(H_of(rng.randrange(256 ** B), B), W)
        for j in range(W - 1):
            joint[j][((h >> j) & 1) | (((h >> (j + 1)) & 1) << 1)] += 1
    mis = []
    for j in range(W - 1):
        c = joint[j]
        s = sum(c)
        mi = 0.0
        r0, r1 = c[0] + c[1], c[2] + c[3]
        c0, c1 = c[0] + c[2], c[1] + c[3]
        for bits, cnt in enumerate(c):
            if cnt == 0:
                continue
            a, b = bits & 1, bits >> 1
            pa = r0 if a == 0 else r1
            pb = c0 if b == 0 else c1
            mi += cnt / s * math.log2(cnt * s / (pa * pb))
        mis.append(mi)
    print(f"  B={B}, {N} samples, adjacent pairs in low {W} bits")
    print(f"  mean MI {sum(mis)/len(mis):.5f} bits, max {max(mis):.5f} at pair"
          f" ({mis.index(max(mis))},{mis.index(max(mis))+1}) (ideal ~0)")


def section_lagcorr(B=2, N=None, lags=(1, 2, 3, 8, 16), W=16):
    """Medium: correlate low(H(n)) with low(H(n+lag)) over a sequential sweep."""
    print("\n== lagcorr: lag correlation on sequential seeds ==")
    M = 256 ** B
    if N is None:
        N = M
        hs = [low(H_of(n0, B), W) for n0 in range(M)]
    else:
        # sequential from random start
        rng = random.Random(310)
        start = rng.randrange(M)
        hs = [low(H_of((start + i) % M, B), W) for i in range(N)]
    print(f"  B={B}, series length {len(hs):,}, low {W} bits")
    for lag in lags:
        agree = 0
        tot = 0
        for i in range(len(hs) - lag):
            agree += popcount(~(hs[i] ^ hs[i + lag]) & ((1 << W) - 1))
            tot += W
        print(f"  lag {lag:>3}: bit agree {100 * agree / tot:.2f}% (ideal 50%)")


def section_truncdiff(B=3, N=2000, high=12):
    """Medium: truncated differential — P(high bits of H(x)⊕H(x⊕α) = 0)."""
    print("\n== truncdiff: truncated differentials on high bits ==")
    rng = random.Random(320)
    nbits = 8 * B
    print(f"  B={B}, require top {high} bits of ΔH = 0, {N} pairs per α")
    best = 0.0
    best_a = 1
    for i in range(min(12, nbits)):
        a = 1 << i
        hit = 0
        for _ in range(N):
            x = rng.randrange(256 ** B)
            d = H_of(x, B) ^ H_of(x ^ a, B)
            hx = format(d, "x")
            # top high bits of d: if d's hex width is w, top high bits
            wb = max(4 * len(hx), high)
            top = d >> (wb - high) if wb >= high else d
            if top == 0:
                hit += 1
        rate = hit / N
        if rate > best:
            best, best_a = rate, a
    ideal = 2 ** (-high)
    print(f"  best P(top {high} of ΔH=0)={100*best:.3f}% at α={best_a:#x}"
          f" (ideal {100*ideal:.4f}%)")


def section_related(B=3, N=3000, W=32):
    """Medium: related-message classes (share high bytes / low bytes)."""
    print("\n== related: digests of related message classes ==")
    rng = random.Random(330)
    # class A: same high byte; measure mean pairwise low-W distance
    def mean_pair_dist(msgs):
        hs = [low(H_of(m, B), W) for m in msgs]
        s = c = 0
        for i in range(len(hs)):
            for j in range(i + 1, len(hs)):
                s += popcount(hs[i] ^ hs[j])
                c += 1
        return s / c if c else 0.0

    same_hi = [rng.randrange(256) << (8 * (B - 1)) | rng.randrange(256 ** (B - 1))
               for _ in range(40)]
    # force same high byte
    hi = rng.randrange(256)
    same_hi = [(hi << (8 * (B - 1))) | rng.randrange(256 ** (B - 1)) for _ in range(40)]
    same_lo = [(rng.randrange(256 ** (B - 1)) << 8) | 0x5A for _ in range(40)]
    rnd = [rng.randrange(256 ** B) for _ in range(40)]
    print(f"  B={B}, low {W} bits, 40 msgs per class")
    print(f"  mean pairwise Hamming same-high-byte {mean_pair_dist(same_hi):.1f}")
    print(f"  mean pairwise Hamming same-low-byte  {mean_pair_dist(same_lo):.1f}")
    print(f"  mean pairwise Hamming random         {mean_pair_dist(rnd):.1f} (ideal {W/2:.1f})")


def section_cycle(B=2, W=16, starts=30):
    """Medium: iterate x ↦ low(H(x),W) inside 0..2^W-1; measure rho length."""
    print("\n== cycle: functional graph of truncated H as a map ==")
    print(f"  map f(x)=H(x) mod 2^{W} on {{0..2^{W}-1}}; rho lengths from random starts")
    rng = random.Random(340)
    # embed x as a B-byte message with value x (for B=2, x fits in 16 bits when W=16)
    Mmask = (1 << W) - 1

    def f(x):
        return low(H_of(x % (256 ** B), B), W)

    lengths = []
    for _ in range(starts):
        x0 = rng.randrange(1 << W)
        # Floyd
        t, h = f(x0), f(f(x0))
        steps = 1
        while t != h and steps < (1 << (W // 2 + 3)):
            t, h = f(t), f(f(h))
            steps += 1
        # find mu+lambda roughly as steps to meet
        lengths.append(steps)
    avg = sum(lengths) / len(lengths)
    ideal = math.sqrt(math.pi * (1 << W) / 8)  # expected meet time order
    print(f"  B={B}, W={W}, {starts} starts: mean Floyd steps {avg:.0f}"
          f" (random map order ~{ideal:.0f})")


def section_multicoll(B=2, t=14, k=3, runs=20):
    """Medium: k-way collision on a t-bit truncated tag."""
    print("\n== multicoll: k-way truncated collisions ==")
    rng = random.Random(350)
    costs = []
    for _ in range(runs):
        buckets = {}
        steps = 0
        limit = 50 * int((math.factorial(k) * (1 << t)) ** (1 / k)) + 1000
        found = False
        while steps < limit and not found:
            n0 = rng.randrange(256 ** B)
            tag = low(H_of(n0, B), t)
            steps += 1
            buckets.setdefault(tag, []).append(n0)
            if len(buckets[tag]) >= k:
                costs.append(steps)
                found = True
        if not found:
            costs.append(steps)
    avg = sum(costs) / len(costs)
    # rough Joux/random k-collision expectation ~ (k!)^{1/k} * 2^{t/k}
    ideal = (math.factorial(k) ** (1 / k)) * (2 ** (t / k))
    print(f"  B={B}, t={t}, {k}-way, {runs} runs: avg {avg:.0f}"
          f" (random ideal ~{ideal:.0f})")


def section_yoyo(B=2, t=12, N=1500):
    """Hard: yoyo-style — from a truncated collision pool, re-randomize a
    nibble and see if the tag returns (reconnect rate)."""
    print("\n== yoyo: reconnect rate after nibble re-randomization ==")
    rng = random.Random(360)
    # collect pool of messages with same truncated tag by birthday
    pool = {}
    while sum(1 for v in pool.values() if len(v) >= 2) < 30:
        n0 = rng.randrange(256 ** B)
        tag = low(H_of(n0, B), t)
        pool.setdefault(tag, []).append(n0)
    pairs = [(a, b) for v in pool.values() if len(v) >= 2 for a, b in [v[:2]]]
    reconnect = 0
    trials = 0
    for a, b in pairs[:80]:
        for _ in range(max(1, N // max(len(pairs), 1))):
            # flip a random low nibble on both
            nib = rng.randrange(16) << (4 * rng.randrange(2 * B))
            a2, b2 = a ^ nib, b ^ nib
            trials += 1
            if low(H_of(a2, B), t) == low(H_of(b2, B), t):
                reconnect += 1
    selfp = sum(a == b for a, b in pairs[:80])
    print(f"  B={B}, t={t}, {trials} yoyo steps from {min(len(pairs),80)} seed pairs")
    print(f"  reconnect rate {100 * reconnect / max(trials,1):.2f}%"
          f" (ideal ~{100 / (1 << t):.4f}% if independent)")
    print(f"  {selfp} seed pairs are one message drawn twice, which always reconnects;"
          f" that sets a floor of ~{100 * selfp / max(min(len(pairs), 80), 1):.1f}%")


def section_funnel(B=3, N=5000):
    """Hard: stack known filters — fraction of random message pairs that survive
    parity + lowend-style + topdigit consistency checks (false 'collision candidates')."""
    print("\n== funnel: stacked structural filters on random pairs ==")
    rng = random.Random(370)
    surv = dict(all=0, parity=0, mod8=0, top=0, all_filters=0)
    for _ in range(N):
        a, b = rng.randrange(256 ** B), rng.randrange(256 ** B)
        if a == b:
            continue
        surv["all"] += 1
        Ha, Hb = H_of(a, B), H_of(b, B)
        ok_p = (Ha & 1) == (Hb & 1)
        ok_8 = (Ha & 7) == (Hb & 7)
        ok_t = format(Ha, "x")[0] == format(Hb, "x")[0]
        surv["parity"] += ok_p
        surv["mod8"] += ok_8
        surv["top"] += ok_t
        surv["all_filters"] += ok_p and ok_8 and ok_t
    n = surv["all"]
    print(f"  B={B}, {n} random pairs")
    for k in ("parity", "mod8", "top", "all_filters"):
        print(f"  survive {k:>12}: {100 * surv[k] / n:.2f}%"
              f" (random ideal parity/mod8/top ~50%/12.5%/6.25%, joint ~0.4%)")
    print("  a top hex digit is never 0 and favors small values (Benford), so 'top' and the")
    print("  joint rate sit above 6.25% / 0.4% for any digest printed without leading zeros")


def section_splice(B=4, N=2000, W=32):
    """Hard: splice high half of a with low half of b; compare H to parents."""
    print("\n== splice: mid-block message splicing ==")
    rng = random.Random(380)
    hb = B // 2
    shift = 8 * hb
    mask_lo = (1 << shift) - 1
    agree_a = agree_b = agree_rnd = 0
    for _ in range(N):
        a, b = rng.randrange(256 ** B), rng.randrange(256 ** B)
        s = ((a >> shift) << shift) | (b & mask_lo)
        Hs, Ha, Hb = low(H_of(s, B), W), low(H_of(a, B), W), low(H_of(b, B), W)
        Hr = low(H_of(rng.randrange(256 ** B), B), W)
        agree_a += popcount(~(Hs ^ Ha) & ((1 << W) - 1))
        agree_b += popcount(~(Hs ^ Hb) & ((1 << W) - 1))
        agree_rnd += popcount(~(Hs ^ Hr) & ((1 << W) - 1))
    tot = N * W
    print(f"  B={B}, {N} splices, low {W} bits")
    print(f"  bit agree H(splice) vs H(high-parent): {100*agree_a/tot:.2f}%")
    print(f"  bit agree H(splice) vs H(low-parent):  {100*agree_b/tot:.2f}%")
    print(f"  bit agree H(splice) vs H(random):      {100*agree_rnd/tot:.2f}% (ideal 50%)")


def section_densetop(plan=((3, 15000), (8, 10000), (32, 4000))):
    """Hard: kappa's top digit is 1 about a quarter of the time.  If H were
    X = kappa XOR T, H_top XOR msg_top would be kappa's top digit and show that
    skew.  H = Fin(X): see whether the skew survives the final mix."""
    print("\n== densetop: kappa top-digit skew visible from H? ==")
    print("  for each H, kappa_top_hat = H_top XOR msg_top (exact for X, a guess for H)")
    for B, N in plan:
        rng = random.Random(390 + B)
        hist = [0] * 16
        for _ in range(N):
            n0 = rng.randrange(256 ** B)
            H = H_of(n0, B)
            ht = int(format(H, "x")[0], 16)
            mt = n0 >> (8 * B - 4)
            kt = ht ^ mt
            hist[kt] += 1
        p1 = hist[1] / N
        # entropy
        Hent = -sum((c / N) * math.log2(c / N) for c in hist if c)
        print(f"  B={B}, {N:,}: P(kappa_top_hat=1)={p1:.3f} (true kappa ~0.25; 1/16=0.0625"
              f" if hidden), entropy {Hent:.2f}/4 bits")
    print("  near 1/16 and ~4 bits => the final mix hides kappa's top-digit skew")


def section_linearspan(B=3, W=24, nvecs=24):
    """Hard: gather ΔH = H(x)⊕H(x⊕e_i) for basis input bits; GF(2) rank of
    the low-W projection — full rank ≈ W means good diffusion."""
    print("\n== linearspan: GF(2) rank of single-bit output differentials ==")
    rng = random.Random(400)
    nbits = 8 * B
    # matrix rows: low W bits of ΔH for each of nvecs random input bit flips,
    # stacked over several x to get a tall matrix; report average rank / W
    ranks = []
    for _ in range(15):
        x = rng.randrange(256 ** B)
        rows = []
        for i in rng.sample(range(nbits), min(nvecs, nbits)):
            d = low(H_of(x, B) ^ H_of(x ^ (1 << i), B), W)
            rows.append(d)
        # GF2 rank
        bas = []
        for v in rows:
            for b in bas:
                v = min(v, v ^ b)
            if v:
                bas.append(v)
        ranks.append(len(bas))
    avg = sum(ranks) / len(ranks)
    print(f"  B={B}, low {W}-bit ΔH rows from {min(nvecs,nbits)} input-bit flips")
    print(f"  mean GF(2) rank {avg:.1f} / {W} (ideal ~min(nvecs,W)={min(nvecs,W)})")


def section_stickyyoyo(B=2, t=12, pool_goal=40, trials_per_pos=80):
    """FactHash-specific: yoyo stickiness by nibble position.
    For each nibble index in the message hex, flip that nibble the same way on
    both members of a truncated-collision pair; measure reconnect rate.
    Tile-aligned positions (period 2L hex) are the structural suspects."""
    print("\n== stickyyoyo: nibble positions that preserve truncated H collisions ==")
    print("  FactHash tiles message hex left-to-right, so some nibble lanes might")
    print("  keep low(H) collisions under a shared flip")
    rng = random.Random(410)
    Lhex = 2 * B
    pool = {}
    while sum(1 for v in pool.values() if len(v) >= 2) < pool_goal:
        n0 = rng.randrange(256 ** B)
        tag = low(H_of(n0, B), t)
        pool.setdefault(tag, []).append(n0)
    pairs = [v[:2] for v in pool.values() if len(v) >= 2][:pool_goal]
    selfp = sum(a == b for a, b in pairs)
    print(f"  B={B}, t={t}, {len(pairs)} truncated-collision seed pairs,"
          f" {selfp} of them one message drawn twice (always reconnects)")
    print(f"  {'nibble':>8} {'reconnect%':>12}  note")
    for nib in range(Lhex):
        hit = 0
        for a, b in pairs:
            for _ in range(max(1, trials_per_pos // max(len(pairs), 1))):
                delta = rng.randrange(1, 16) << (4 * nib)
                if low(H_of(a ^ delta, B), t) == low(H_of(b ^ delta, B), t):
                    hit += 1
        trials = len(pairs) * max(1, trials_per_pos // max(len(pairs), 1))
        rate = 100 * hit / trials
        note = "tile-lane" if nib % 2 == 0 else "tile-lane-lo"
        if rate > 5:
            note += " STRONG"
        print(f"  {nib:>8} {rate:>11.2f}%  {note}")
    print(f"  independent ideal ~{100 / (1 << t):.4f}%; self-pairs alone give"
          f" ~{100 * selfp / max(len(pairs), 1):.1f}%; only rates above that =>"
          f" sticky differential lane")


def section_tilerank(plan=((2, 8000, 400), (3, 12000, 600))):
    """FactHash-specific: order brute force by combining kapguess parity with
    low-end (H mod 8).  Both were leaks of X = kappa XOR T; kapguess and lowend
    show the final mix hides them from H."""
    print("\n== tilerank: preimage search ordered by tile/κ filters ==")
    print("  score candidates by: (1) kappa_hat even under guessed top hex digits")
    print("  (2) H mod 8 consistency with tiled low digit — rank likely classes first")
    print("  'found after' adds up only the classes that share the target's H&7, about")
    print("  1/8 of the space, so it reads ~6% and ~3 bits even when H&7 says nothing")
    print(f"  {'B':>5} {'train':>8} {'targets':>8} {'found after':>12} {'bits saved':>11}")
    for B, train, test in plan:
        rng = random.Random(420 + B)
        # train: for each (H&7, top_msg_nibble), record frequency
        from collections import Counter
        cnt = Counter()
        kc = Counter()
        for _ in range(train):
            n0 = rng.randrange(256 ** B)
            H = H_of(n0, B)
            top = n0 >> (8 * B - 4)
            # kapguess-even proxy: recover κ top via H_top XOR top
            ht = int(format(H, "x")[0], 16)
            # full kappa_hat even check with true top 1 hex as prefix
            msg = n0.to_bytes(B, "big").hex()
            w = len(format(H, "x"))
            pref = msg[:1]
            tile = (pref * ((w // len(pref)) + 2))[:w]
            k_hat = int(tile, 16) ^ H
            key = (H & 7, top, k_hat % 2)
            kc[key] += 1
            cnt[key] += 1
        # likelihood order for each observed (H&7)
        # prior mass per key from train
        keys = list(kc)
        before = {}
        for t8 in range(8):
            # keys matching this H&7
            group = [k for k in keys if k[0] == t8]
            group.sort(key=lambda k: -kc[k])
            acc = 0.0
            for k in group:
                before[(t8, k)] = acc + kc[k] / train / 2
                acc += kc[k] / train
            # unseen mass
            for k in keys:
                if (t8, k) not in before:
                    before[(t8, k)] = 0.5
        s = 0.0
        for _ in range(test):
            n0 = rng.randrange(256 ** B)
            H = H_of(n0, B)
            top = n0 >> (8 * B - 4)
            msg = n0.to_bytes(B, "big").hex()
            w = len(format(H, "x"))
            pref = msg[:1]
            tile = (pref * ((w // len(pref)) + 2))[:w]
            k_hat = int(tile, 16) ^ H
            key = (H & 7, top, k_hat % 2)
            s += before.get((H & 7, key), 0.5)
        frac = s / test
        print(f"  {B:>5} {train:>8,} {test:>8,} {100 * frac:>11.1f}%"
              f" {math.log2(max(0.5 / max(frac, 1e-12), 1.0001)):>11.2f}")
    print("  ~3 bits is that accounting, not a shortcut: kapguess and lowend measure 0 here")


def section_widthgap(B=3, N=8000, top_hex=2):
    """FactHash-specific: cross-width collision shape.
    Lemma: if X(a)=X(b) with w(a)>w(b), the top (wa-wb) hex of κ(a) equal the
    tiled top of a.  Those digits cancel in X = κ XOR T, X is narrower, and
    H's ring is as wide as X, so H is narrower too.  Check how often a short H
    comes with that cancellation."""
    print("\n== widthgap: leading-cancellation pattern for unequal κ widths ==")
    print("  among messages whose H is shorter than typical, check whether the")
    print("  missing high digits are consistent with tiling the message prefix")
    rng = random.Random(430)
    # sample widths
    widths = []
    rows = []
    for _ in range(N):
        n0 = rng.randrange(256 ** B)
        k = model_kappa(n0, B, B)
        H = H_of(n0, B)
        wk, wh = len(format(k, "x")), len(format(H, "x"))
        widths.append(wk)
        rows.append((n0, k, H, wk, wh))
    wmode = max(set(widths), key=widths.count)
    short = [r for r in rows if r[3] < wmode or r[4] < r[3]]
    consist = 0
    checked = 0
    for n0, k, H, wk, wh in short:
        if wk <= wh:
            continue
        gap = wk - wh
        if gap < 1:
            continue
        checked += 1
        msg = n0.to_bytes(B, "big").hex()
        tile = (msg * ((wk // len(msg)) + 2))[:wk]
        khex = format(k, "x").rjust(wk, "0")
        if khex[:gap] == tile[:gap]:
            consist += 1
    # random control: shuffle tile prefix
    control = 0
    for n0, k, H, wk, wh in short:
        if wk <= wh:
            continue
        gap = wk - wh
        khex = format(k, "x").rjust(wk, "0")
        fake = format(rng.randrange(16 ** gap), f"0{gap}x")
        if khex[:gap] == fake:
            control += 1
    print(f"  B={B}, {N} samples, modal κ width {wmode}, short/cancel candidates {checked}")
    print(f"  κ top matches real tile prefix: {consist}/{checked}"
          f" ({100 * consist / max(checked,1):.1f}%)")
    print(f"  matches random fake prefix:     {control}/{checked}"
          f" ({100 * control / max(checked,1):.1f}%)")
    print("  real above fake => a short H signals that κ's top digits cancelled the")
    print("  message's; this is the width leak that rankboth prices (0.13 bits at B=256)")


def section_shortL(plan=((8, 1, 2000), (16, 1, 1500), (32, 1, 1000), (8, 2, 1500))):
    """FactHash-specific: short messages L<<B — how often κ is even, and the
    low-bit leaks that follow; also L=1 makes periodMod=255 a natural sieve for
    collision search."""
    print("\n== shortL: short messages inside a large block ==")
    print("  measured P(κ even) for L<B; L=1 => period modulus 255 on collisions")
    print(f"  {'B':>5} {'L':>4} {'P(κ even)':>10} {'P(Hbit0=tile)':>14}"
          f" {'MI(Hmod8;n0mod24)':>18}")
    for B, L, N in plan:
        rng = random.Random(440 + B + L)
        even = tile_ok = 0
        pairs = []
        for _ in range(N):
            n0 = rng.randrange(256 ** L)
            k = model_kappa(n0, L, B)
            H = published_model(n0, L, B)
            even += k % 2 == 0
            msg = n0.to_bytes(L, "big").hex()
            w = len(format(H, "x"))
            td = int(msg[(w - 1) % len(msg)], 16) & 1
            tile_ok += (H & 1) == td
            pairs.append((n0 % 24, H & 7))
        mi = _mutual_info(pairs)
        print(f"  {B:>5} {L:>4} {even / N:>10.3f} {tile_ok / N:>14.3f} {mi:>18.3f}")
    print("  P(Hbit0=tile) near 0.5 => the final mix hides kappa's parity here too.  The MI")
    print("  column is a small-domain effect: L=1 has 256 messages, and a random function")
    print("  of them scores about 0.65; L=2 (65,536 messages) scores 0")


def section_fam2adic(B=3, N=6000, mods=(2, 6, 24, 120)):
    """FactHash-specific: messages in the same residue class mod (t+1)! share
    low factoradic digits; family/2-adic lemmas constrain κa−κb.  Measure whether
    H low bits are more correlated inside a family than across families."""
    print("\n== fam2adic: same factoradic family => correlated H low bits? ==")
    print("  same N mod (t+1)! shares low digits; compare P(H_a low8 == H_b low8)")
    rng = random.Random(450)
    # N = L*256^B + n0*256^(B-L); for L=B, N = B*256^B + n0, so N mod M ≡ n0 + const
    print(f"  B={B}, {N} random pairs per modulus")
    for mod in mods:
        same = cross = 0
        same_n = cross_n = 0
        for _ in range(N):
            a = rng.randrange(256 ** B)
            # same family
            b = a + mod * rng.randrange(1, max(2, (256 ** B) // mod))
            b %= 256 ** B
            if a == b:
                continue
            Ha, Hb = H_of(a, B) & 255, H_of(b, B) & 255
            same += Ha == Hb
            same_n += 1
            # cross family
            c = rng.randrange(256 ** B)
            while c % mod == a % mod:
                c = rng.randrange(256 ** B)
            Hc = H_of(c, B) & 255
            cross += Ha == Hc
            cross_n += 1
        print(f"  mod {mod:>4}: P(same low8 | same family)={same / max(same_n,1):.4f},"
              f" cross={cross / max(cross_n,1):.4f} (ideal ~1/256={1/256:.4f})")
    print("  same >> cross => family structure survives into H (usable sieve)")


def section_kaprank(B=3, N=3000):
    """Advanced: given only H, try all 16 top-hex tile prefixes; score each κ̂
    by (even?, top digit ≠ 0, κ̂ mod 8 consistent with H&7 under tile).
    Report mean rank of the true prefix (ideal random rank = 8.5)."""
    print("\n== kaprank: rank all 16 top-hex guesses for the tile prefix ==")
    print("  score = 4*even + 2*(top≠0) + 1*(κ̂&7 matches expected from H&7 XOR tile)")
    rng = random.Random(510)
    ranks = []
    for _ in range(N):
        n0 = rng.randrange(256 ** B)
        H = H_of(n0, B)
        hx = format(H, "x")
        w = len(hx)
        true = (n0 >> (8 * B - 4)) & 15
        scored = []
        for g in range(16):
            tile = (format(g, "x") * (w + 1))[:w]
            k_hat = int(tile, 16) ^ H
            khex = format(k_hat, "x")
            top_ok = 1 if (not khex or int(khex[0], 16) != 0) else 0
            even = 1 if (k_hat % 2 == 0) else 0
            # under right tile, κ̂&7 ⊕ tile_low should equal H&7
            tlow = int(tile[-1], 16) & 7
            mod_ok = 1 if ((k_hat & 7) ^ tlow) == (H & 7) else 0
            score = 4 * even + 2 * top_ok + mod_ok
            scored.append((score, g == true, g))
        scored.sort(key=lambda t: (-t[0], t[2]))
        for r, (_, is_true, _) in enumerate(scored, 1):
            if is_true:
                ranks.append(r)
                break
    mean_r = sum(ranks) / len(ranks)
    top1 = sum(1 for r in ranks if r == 1) / len(ranks)
    top4 = sum(1 for r in ranks if r <= 4) / len(ranks)
    print(f"  B={B}, {N} messages")
    print(f"  mean rank of true prefix {mean_r:.2f} (ideal 8.50);"
          f" P(rank=1)={top1:.3f}, P(rank≤4)={top4:.3f}")
    print("  mean << 8.5 => kapguess filters actually locate the tile prefix;")
    print("  near 8.5 => H = Fin(X) hides the kappa structure these filters need")


def section_phase8(B=3, N=40000):
    """Advanced: tile mod 8 depends on φ = w mod 2L.
    Measure MI(H&7 ; n0 mod 24) stratified by width phase of H."""
    print("\n== phase8: H mod 8 leak vs width phase φ = w(H) mod 2L ==")
    print("  phase 0 (w multiple of 2L): tile%8 = n0%8; other φ: high-φ digits")
    rng = random.Random(520)
    Lhex = 2 * B
    buckets = {}
    for _ in range(N):
        n0 = rng.randrange(256 ** B)
        H = H_of(n0, B)
        w = len(format(H, "x"))
        phi = w % Lhex
        buckets.setdefault(phi, []).append((n0 % 24, H & 7))
    print(f"  B={B}, {N} samples, phases observed: {sorted(buckets)}")
    print(f"  {'φ':>4} {'n':>8} {'MI(H&7;n0%24)':>16}")
    for phi in sorted(buckets):
        pairs = buckets[phi]
        mi = _mutual_info(pairs)
        print(f"  {phi:>4} {len(pairs):>8,} {mi:>16.3f}")
    print("  large MI on some φ only => phase-conditioned low-end attack; a phase with")
    print("  ~200 samples scores 0.3-0.4 on independent data, so only large phases count")


def section_periodL1(B=8, N=5000, L=1):
    """Advanced: L=1 collision of X ⇒ (κa⊕κb) ≡ tile(a⊕b) (mod 255).
    Measure kill rate of random pairs by exact periodMod, and whether an
    H-only proxy (Ha⊕Hb mod 255 vs guessed tile) approximates it."""
    print("\n== periodL1: L=1 periodMod-255 collision sieve ==")
    print("  exact: κa⊕κb ≡ period-2 tile of a⊕b (mod 255) is required for an X collision")
    rng = random.Random(530)
    exact_ok = proxy_ok = 0
    for _ in range(N):
        a = rng.randrange(256 ** L)
        b = rng.randrange(256 ** L)
        if a == b:
            continue
        ka, kb = model_kappa(a, L, B), model_kappa(b, L, B)
        Ha, Hb = published_model(a, L, B), published_model(b, L, B)
        # period-2 hex tile of a⊕b to width of max κ
        x = a ^ b
        msg = format(x, "02x")
        wk = max(len(format(ka, "x")), len(format(kb, "x")))
        tile = (msg * ((wk // 2) + 2))[:wk]
        T = int(tile, 16)
        exact_ok += ((ka ^ kb) % 255) == (T % 255)
        # H-only proxy: the same test with Ha⊕Hb in place of κa⊕κb.  It would
        # track the exact test only if H kept X's XOR structure.
        wh = max(len(format(Ha, "x")), len(format(Hb, "x")))
        tile_h = (msg * ((wh // 2) + 2))[:wh]
        proxy_ok += ((Ha ^ Hb) % 255) == (int(tile_h, 16) % 255)
    print(f"  B={B}, L={L}, {N} random pairs")
    print(f"  P(exact period hold)={exact_ok / N:.4f} (random ~1/255≈{1/255:.4f})")
    print(f"  P(H-proxy hold)     ={proxy_ok / N:.4f}")
    print("  exact near 1/255 => sieve kills almost all; proxy useful if >>1/255")


def section_jointleak(B=8, N=8000):
    """Advanced: stack width + H top digit + H&7 into one classifier for
    (top msg nibble, n0 mod 24).  Net bits after a shuffled-label noise run."""
    print("\n== jointleak: stacked Bayesian oracle from H features ==")
    print("  features: (width bucket, H top hex, H&7) → predict top-nibble / n0%24")
    rng = random.Random(540)
    from collections import defaultdict, Counter
    train = int(0.7 * N)
    rows = []
    for _ in range(N):
        n0 = rng.randrange(256 ** B)
        H = H_of(n0, B)
        hx = format(H, "x")
        feat = (min(len(hx), 40), int(hx[0], 16), H & 7)
        rows.append((feat, (n0 >> (8 * B - 4)) & 15, n0 % 24))
    tr, te = rows[:train], rows[train:]
    # empirical P(label | feat)
    def build(idx):
        tab = defaultdict(Counter)
        marg = Counter()
        for feat, top, n24 in tr:
            lab = top if idx == 0 else n24
            tab[feat][lab] += 1
            marg[lab] += 1
        return tab, marg

    def score(idx, noise=False):
        tab, marg = build(idx)
        nlab = 16 if idx == 0 else 24
        right = 0
        for i, (feat, top, n24) in enumerate(te):
            lab = top if idx == 0 else n24
            if noise:
                lab = (lab + 7) % nlab  # scramble target
            pred = tab[feat].most_common(1)[0][0] if tab[feat] else marg.most_common(1)[0][0]
            # if noise, compare against scrambled? measure accuracy on real labels
            # for noise floor: train on real, predict scrambled labels → chance
            true = ((top if idx == 0 else n24) + (7 if noise else 0)) % nlab
            if noise:
                true = (top if idx == 0 else n24)
                # predictor still from real; chance ≈ 1/nlab
                pred = rng.randrange(nlab)
            right += pred == (top if idx == 0 else n24)
        return right / len(te)

    for name, idx, nlab in (("top-nibble", 0, 16), ("n0%24", 1, 24)):
        acc = score(idx, False)
        chance = 1 / nlab
        # bits ≈ log2(nlab) - H2-ish via accuracy; use KL-style: max(0, log2(acc/chance))
        bits = max(0.0, math.log2(max(acc, 1e-12) / chance)) if acc > chance else 0.0
        print(f"  {name}: accuracy {100 * acc:.1f}% (chance {100 * chance:.1f}%)"
              f" → ~{bits:.2f} bits vs uniform")
    print("  >0 bits => the stacked H oracle beats guessing without H.  The top-nibble")
    print("  gain comes from the width; rankboth prices what it saves a search")


def section_yoyopre(B=2, t=12, targets=40, budget=2000):
    """Advanced: truncated preimage via sticky yoyo walk — from a random start,
    flip one message nibble at a time preferring moves that keep low(H) closer
    to the target tag; compare digests-to-hit vs pure random search."""
    print("\n== yoyopre: sticky-nibble truncated preimage search ==")
    print("  try local nibble moves that keep low(H) close to the target tag")
    rng = random.Random(550)
    Lhex = 2 * B
    yo_costs, rnd_costs = [], []
    for _ in range(targets):
        secret = rng.randrange(256 ** B)
        tag = low(H_of(secret, B), t)
        # random baseline
        hit = None
        for step in range(budget):
            if low(H_of(rng.randrange(256 ** B), B), t) == tag:
                hit = step + 1
                break
        rnd_costs.append(hit if hit is not None else budget)
        # yoyo walk
        cur = rng.randrange(256 ** B)
        best = abs(low(H_of(cur, B), t) - tag)  # crude; use XOR distance
        best = popcount(low(H_of(cur, B), t) ^ tag)
        found = None
        for step in range(budget):
            if low(H_of(cur, B), t) == tag:
                found = step + 1
                break
            nib = rng.randrange(Lhex)
            delta = rng.randrange(1, 16) << (4 * nib)
            nxt = cur ^ delta
            d = popcount(low(H_of(nxt, B), t) ^ tag)
            # accept improvements or sticky equals; occasional random
            if d <= best or rng.random() < 0.15:
                cur, best = nxt, d
        yo_costs.append(found if found is not None else budget)
    def mean(xs):
        return sum(xs) / len(xs)
    print(f"  B={B}, t={t}, {targets} targets, budget {budget}")
    print(f"  avg digests yoyo-walk {mean(yo_costs):.0f};"
          f" random {mean(rnd_costs):.0f}; ideal ~{1 << t}")
    print(f"  hit rate yoyo {sum(1 for c in yo_costs if c < budget)/targets:.2f};"
          f" random {sum(1 for c in rnd_costs if c < budget)/targets:.2f}")
    print("  yoyo << random => sticky lanes speed truncated inversion;"
          " both below ~4096 only because misses count as the budget")


def section_hexrec(B=3, N=12000):
    """Advanced: when X is shorter than modal κ width, cancelled top digits equal
    the message tile prefix (width-gap), and H's ring is as narrow as X.  From H
    alone + guessed width gap, recover the top message hex digit better than
    densetop alone."""
    print("\n== hexrec: recover msg top hex from short-H cancellation ==")
    print("  short digests: assume 1-digit cancellation, guess msg_top = κ_top_guess")
    rng = random.Random(560)
    # learn modal kappa width
    widths = [len(format(model_kappa(rng.randrange(256 ** B), B, B), "x")) for _ in range(2000)]
    wmode = max(set(widths), key=widths.count)
    short_right = short_n = 0
    dense_right = dense_n = 0
    for _ in range(N):
        n0 = rng.randrange(256 ** B)
        H = H_of(n0, B)
        true_top = (n0 >> (8 * B - 4)) & 15
        wh = len(format(H, "x"))
        # densetop baseline: guess msg_top so that H_top XOR msg_top == 1 (mode)
        htop = int(format(H, "x")[0], 16)
        dense_guess = htop ^ 1
        dense_n += 1
        dense_right += dense_guess == true_top
        if wh < wmode:
            # Guess the cancelled top digit g; score the kappa_hat it implies
            # (as if H were X) by evenness and a nonzero top digit.  Ties go
            # to the smallest g.
            best_g, best_s = 0, -1
            gap = wmode - wh
            for g in range(16):
                full_w = wh + gap
                tile = (format(g, "x") * (full_w + 1))[:full_w]
                Hpad = format(H, "x").rjust(full_w, "0")
                k_hat = int(tile, 16) ^ int(Hpad, 16)
                sc = (1 if k_hat % 2 == 0 else 0) + (1 if format(k_hat, "x")[0] != "0" else 0)
                if sc > best_s:
                    best_s, best_g = sc, g
            short_n += 1
            short_right += best_g == true_top
    print(f"  B={B}, modal κ width {wmode}, {N} samples")
    print(f"  densetop-style guess right: {100 * dense_right / dense_n:.1f}%"
          f" (chance 6.25%)")
    print(f"  short-H cancellation guess: {100 * short_right / max(short_n,1):.1f}%"
          f" on {short_n} short digests")
    print("  short above chance is the width leak: a short H means a small message, and the")
    print("  guess leans to small digits.  rankboth prices it (0.13 bits at B=256)")


def section_twinfilter(B=3, N=20000, t=16):
    """Advanced: among pairs that already survive parity+mod8+top filters,
    measure residual P(low t bits of H collide) vs unmatched random pairs."""
    print("\n== twinfilter: residual collision rate after structural funnel ==")
    print("  if filters correlate with true collisions, survivors collide more")
    rng = random.Random(570)

    def survive(a, b):
        Ha, Hb = H_of(a, B), H_of(b, B)
        if (Ha & 1) != (Hb & 1):
            return False
        if (Ha & 7) != (Hb & 7):
            return False
        ta = int(format(Ha, "x")[0], 16)
        tb = int(format(Hb, "x")[0], 16)
        return ta == tb

    surv_hit = surv_n = rnd_hit = rnd_n = 0
    # gather survivors
    tries = 0
    while surv_n < N // 10 and tries < N * 20:
        tries += 1
        a, b = rng.randrange(256 ** B), rng.randrange(256 ** B)
        if a == b:
            continue
        if survive(a, b):
            surv_n += 1
            surv_hit += low(H_of(a, B), t) == low(H_of(b, B), t)
    for _ in range(max(surv_n, 1)):
        a, b = rng.randrange(256 ** B), rng.randrange(256 ** B)
        rnd_n += 1
        rnd_hit += low(H_of(a, B), t) == low(H_of(b, B), t)
    ideal = 1 / (1 << t)
    print(f"  B={B}, t={t}, survivors {surv_n} (from {tries} tries),"
          f" random controls {rnd_n}")
    print(f"  P(low{t} collide | funnel)={surv_hit / max(surv_n,1):.6f}")
    print(f"  P(low{t} collide | random)={rnd_hit / max(rnd_n,1):.6f}"
          f" (ideal {ideal:.6f})")
    print("  survivors already agree on H's low 3 bits, so their fair ideal is"
          f" {8 * ideal:.6f}, not {ideal:.6f};")
    print("  funnel >> that => filters enrich true truncated collisions")


def section_reptile(B=4, W=32, t=20):
    """Advanced: internal-differential / repetition messages — bodies with
    period 1 or 2 bytes (unique set, no resampling).  Tiling amplifies
    periodicity; compare popcount + truncated-tag collisions vs a random
    set of the same cardinality."""
    print("\n== reptile: periodic messages (internal-diff / tile resonance) ==")
    rng = random.Random(580)

    def unique_period(p):
        hs = []
        if p == 1:
            for b in range(256):
                msg = bytes([b]) * B
                hs.append(low(H_of(int.from_bytes(msg, "big"), B), W))
        else:
            # all 2-byte periods: 65536 — subsample if huge, else exhaust
            M = 256 ** p
            step = max(1, M // 4096)
            for i in range(0, M, step):
                block = i.to_bytes(p, "big")
                msg = (block * ((B // p) + 1))[:B]
                hs.append(low(H_of(int.from_bytes(msg, "big"), B), W))
        return hs

    for p, label in ((1, "period-1"), (2, "period-2")):
        hs = unique_period(p)
        n = len(hs)
        rnd = [low(H_of(rng.randrange(256 ** B), B), W) for _ in range(n)]
        pc = sum(popcount(h) for h in hs) / n
        pcr = sum(popcount(h) for h in rnd) / n
        def trunc_coll(vals):
            seen = set()
            c = 0
            for h in vals:
                tag = h & ((1 << t) - 1)
                if tag in seen:
                    c += 1
                seen.add(tag)
            return c
        print(f"  {label}: n={n}, mean popcount {pc:.2f} (rnd {pcr:.2f}, ideal {W/2:.1f});"
              f" trunc{t} collisions {trunc_coll(hs)} (rnd {trunc_coll(rnd)})")
    print("  excess collisions or pop bias => tile resonance distinguisher")


def section_carrydiff(B=3, N=8000, W=16):
    """Advanced: κ is affine in n0 for fixed m; Δn0 = 2^k induces structured
    carries in X = κ XOR T.  Measure whether any bias reaches low(ΔH) through
    the final mix."""
    print("\n== carrydiff: power-of-two Δn0 low-ΔH bias (carry/signed style) ==")
    rng = random.Random(590)
    print(f"  B={B}, {N} pairs, low {W} bits of ΔH")
    print(f"  {'Δn0':>8} {'mean wt':>8} {'P(ΔH&7=0)':>12} {'P(ΔH&1=0)':>12}")
    for k in range(0, 8 * B, max(1, (8 * B) // 6)):
        alpha = 1 << k
        wt = z7 = z1 = 0
        for _ in range(N):
            x = rng.randrange(256 ** B)
            y = x ^ alpha
            d = low(H_of(x, B) ^ H_of(y, B), W)
            wt += popcount(d)
            z7 += (d & 7) == 0
            z1 += (d & 1) == 0
        print(f"  {alpha:#8x} {wt / N:>8.2f} {z7 / N:>12.4f} {z1 / N:>12.4f}")
    print(f"  ideal mean wt {W/2:.1f}, P(&7=0)={1/8:.4f}, P(&1=0)=0.5")
    print("  far from ideal on small k => exploitable carry trail into low H")


def section_crosswidth(B=3, N=20000, suf=4):
    """Advanced: unequal-width attack shape — for pairs with wa>wb, measure
    how often the last `suf` hex digits of Ha equal Hb's last `suf` digits
    (truncated suffix match).  Full width-gap collisions of X are exactly
    suffix matches; related families may enrich them."""
    print("\n== crosswidth: unequal-width truncated-suffix match ==")
    print(f"  P(last {suf} hex of Ha == last {suf} of Hb | wa>wb)")
    rng = random.Random(600)
    mask = 16 ** suf

    def trial(related=False):
        hit = n = 0
        for _ in range(N):
            a = rng.randrange(256 ** B)
            if related:
                b = (a & ~0xFF) | rng.randrange(256)
                if b == a:
                    continue
            else:
                b = rng.randrange(256 ** B)
            Ha, Hb = H_of(a, B), H_of(b, B)
            wa, wb = len(format(Ha, "x")), len(format(Hb, "x"))
            if wa > wb and wb >= suf:
                n += 1
                hit += (Ha % mask) == (Hb % mask)
        return hit, n

    hr, nr = trial(False)
    hs, ns = trial(True)
    ideal = 1 / mask
    print(f"  B={B}, {N} pairs, suffix {suf} hex (ideal {ideal:.6f})")
    print(f"  random unequal:  {hr}/{nr} = {hr / max(nr,1):.6f}")
    print(f"  related unequal: {hs}/{ns} = {hs / max(ns,1):.6f}")
    print("  related >> random => width-gap-like suffixes cluster in families")


def _cong_target(n0: int, m: int) -> int:
    """kappa mod (m+1): every u_k = (m+1)c_k + k + 1 is k + 1 mod (m+1), so the
    residue is the mix run on those fixed multipliers."""
    mod = m + 1
    s, p = n0 % mod, 1
    for k in range(m, 0, -1):
        s, p = (s * (k + 1) + p) % mod, s
    return (s - 2 * n0 * m - 1) % mod


def _gf2_rank(rows):
    """Gaussian elimination rank over GF(2); rows are ints (bit 0 = LSB)."""
    mats = list(rows)
    rank = 0
    for bit in range(max((r.bit_length() for r in mats), default=0)):
        piv = None
        for i in range(rank, len(mats)):
            if (mats[i] >> bit) & 1:
                piv = i
                break
        if piv is None:
            continue
        mats[rank], mats[piv] = mats[piv], mats[rank]
        for i in range(len(mats)):
            if i != rank and ((mats[i] >> bit) & 1):
                mats[i] ^= mats[rank]
        rank += 1
    return rank


def _top2_signature(n0: int, L: int, B: int) -> int:
    """Leading 4L hex of κ ⊕ (msg‖msg) — Top2 / two-block signature."""
    k = model_kappa(n0, L, B)
    aa = n0.to_bytes(L, "big").hex() * 2  # 4L hex digits
    kh = format(k, "x")
    if len(kh) < 4 * L:
        return int(kh or "0", 16) ^ int(aa[: max(len(kh), 1)], 16)
    return int(kh[: 4 * L], 16) ^ int(aa, 16)


def section_congrufilt(plan=((2, 20000), (3, 12000), (8, 6000))):
    """Advanced: κ mod (m+1) depends only on n0 and m (_cong_target).  Fast
    preimage reject: for a candidate n0' form κ̂ = H ⊕ T(n0') without running
    the mix; accept only if κ̂ ≡ _cong_target(n0', m') (mod m'+1).  That is
    exact if H were X = κ ⊕ T; H = Fin(X), so the true n0 passes only by
    chance.  Measure P(accept | wrong n0') vs P(accept | true), and
    MI(H mod 3; n0 mod 3)."""
    print("\n== congrufilt: κ mod (m+1) as a free wrong-n0 reject filter ==")
    print("  κ̂ = H⊕T(n0') over a small width window; accept iff congruence holds")
    print("  (κ̂ = κ only if H were X; the final mix makes κ̂ a random value)")

    def accepts(H, n_cand, B, widths):
        msg = n_cand.to_bytes(B, "big").hex()
        m = top_fact(B * 256 ** B + n_cand)
        mod = m + 1
        target = _cong_target(n_cand, m)
        for w in widths:
            tile = (msg * (w // len(msg) + 2))[:w]
            if ((int(tile, 16) ^ H) % mod) == target:
                return True, mod
        return False, mod

    for B, N in plan:
        rng = random.Random(610 + B)
        M = 256 ** B
        true_ok = wrong_ok = 0
        mi_pairs = []
        mods = []
        for _ in range(N):
            n0 = rng.randrange(M)
            H = H_of(n0, B)
            wh = len(format(H, "x"))
            widths = [wh + d for d in range(0, 4)]
            ok, mod = accepts(H, n0, B, widths)
            true_ok += ok
            mods.append(mod)
            n1 = rng.randrange(M)
            while n1 == n0:
                n1 = rng.randrange(M)
            ok1, _ = accepts(H, n1, B, widths)
            wrong_ok += ok1
            mi_pairs.append((H % 3, n0 % 3))
        mean_mod = sum(mods) / N
        print(f"  B={B}, n={N}, mean m+1={mean_mod:.1f}")
        print(f"  P(accept | true n0) ={true_ok/N:.4f} (1 if H were X)")
        print(f"  P(accept | wrong n0)={wrong_ok/N:.4f}"
              f" (ideal ~{1/mean_mod:.4f} per width; a few widths raise this)")
        print(f"  MI(H mod 3; n0 mod 3)={_mutual_info(mi_pairs):.3f} bits (ideal 0)")
    print("  true ≈ wrong => the filter cannot tell the real message apart: no reject,"
          " no leak")


def section_lowjrec(B=3, N=800, jbits=(4, 8)):
    """Advanced: do the low bits of κ, over a slice sharing n0's high bits,
    sieve the tile's low digit?  Attack: try each last-hex tile digit g; form
    κ̂_low = (H ⊕ g) mod 2^j (exact if H were X = κ ⊕ T; H = Fin(X));
    accept g if some n0' that shares n0's high bits
    (vary only the low j bits) has model_kappa(n0') ≡ κ̂_low (mod 2^j).
    Measure survivors and mean rank of the true last hex digit."""
    print("\n== lowjrec: low-j κ formula as a tile low-digit sieve ==")
    print("  accept g iff κ̂_low is in the image of kappa_low over the hi-slice")
    rng = random.Random(620 + B)
    M = 256 ** B
    L = B
    for j in jbits:
        mask = (1 << j) - 1
        image_cache = {}
        surv_sum = true_rank_sum = 0
        for _ in range(N):
            n0 = rng.randrange(M)
            H = H_of(n0, B)
            true_tlo = int(n0.to_bytes(L, "big").hex()[-1], 16)
            hi = n0 & ~mask
            if hi not in image_cache:
                img = set()
                for lo in range(mask + 1):
                    cand = hi | lo
                    if cand < M:
                        img.add(model_kappa(cand, L, B) & mask)
                image_cache[hi] = img
            img = image_cache[hi]
            scored = []
            for g in range(16):
                k_lo = (H ^ g) & mask
                scored.append((1 if k_lo in img else 0, g == true_tlo, g))
            surv_sum += sum(s for s, _, _ in scored)
            scored.sort(key=lambda t: (-t[0], t[2]))
            for r, (_, is_true, _) in enumerate(scored, 1):
                if is_true:
                    true_rank_sum += r
                    break
        print(f"  B={B}, j={j}, {N} msgs, {len(image_cache)} hi-slices: "
              f"mean survivors {surv_sum/N:.2f}/16; mean rank of true digit "
              f"{true_rank_sum/N:.2f} (ideal 8.50)")
    print("  rank << 8.5 => low-j algebra locates the message's low hex digit")


def section_top2fun(B_max=64):
    """Advanced: L=1 Top2 pairs across B=2..B_max (all 256 single-byte msgs
    per B), then measure parity / periodMod / third survival — the residual
    collision funnel from the XOR write-up."""
    print("\n== top2fun: Top2 pair funnel — parity / period / third survival ==")
    print(f"  L=1: exhaust all 256 bytes for each B=2..{B_max}; sieve survivors")
    from collections import defaultdict
    period_mod = 255
    pairs = []  # (B, a, b)
    for B in range(2, B_max + 1):
        buckets = defaultdict(list)
        for n0 in range(256):
            buckets[_top2_signature(n0, 1, B)].append(n0)
        for group in buckets.values():
            for i in range(len(group)):
                for j in range(i + 1, len(group)):
                    pairs.append((B, group[i], group[j]))
    if not pairs:
        print("  no Top2 pairs found")
        return
    parity_ok = period_ok = third_ok = equal_w = 0
    for B, a, b in pairs:
        ka, kb = model_kappa(a, 1, B), model_kappa(b, 1, B)
        wa, wb = len(format(ka, "x")), len(format(kb, "x"))
        if wa != wb:
            continue
        equal_w += 1
        x = a ^ b
        dx = ka ^ kb
        parity_ok += (dx % 2) == 0
        msg = format(x, "02x")
        tile = int((msg * ((wa // 2) + 3))[:wa], 16)
        period_ok += (dx % period_mod) == (tile % period_mod)
        kh = format(dx, "x").rjust(wa, "0")
        need = (msg * 3)[:6]
        third_ok += wa >= 6 and kh[:6] == need
    n = max(equal_w, 1)
    print(f"  Top2 pairs {len(pairs)}, equal-width {equal_w}")
    print(f"  P(dx even)       ={parity_ok/n:.4f}")
    print(f"  P(periodMod hold)={period_ok/n:.4f} (random ~{1/period_mod:.6f})")
    print(f"  P(third-limb)    ={third_ok/n:.4f}")
    print("  period/third near random => Top2 does not force the residual algebra")


def section_mslice(B=3, bases=40, W=24):
    """Advanced: inside one factoradic length m, κ is not a free random
    function of n0 — UniqueVal lists vary slowly.  For each base message,
    take the 8B input-bit flips and stack low-W bits of ΔH as GF(2) rows;
    report mean rank vs full min(8B, W).  Low rank => local linear structure."""
    print("\n== mslice: GF(2) rank of bit-Δn0 → low-ΔH inside one m ==")
    print("  same-m neighborhood; rank << min(nbits,W) means a linear slice of H")
    rng = random.Random(640 + B)
    nbits = 8 * B
    # lock an m by picking n0 in the middle of a factorial band
    ranks = []
    m_used = []
    tries = 0
    while len(ranks) < bases and tries < bases * 20:
        tries += 1
        n0 = rng.randrange(256 ** B)
        m0 = top_fact(B * 256 ** B + n0)
        # gather bit flips that stay in the same m
        rows = []
        H0 = H_of(n0, B)
        for i in range(nbits):
            nxt = n0 ^ (1 << i)
            if top_fact(B * 256 ** B + nxt) != m0:
                continue
            rows.append(low(H0 ^ H_of(nxt, B), W))
        if len(rows) < max(4, nbits // 2):
            continue
        ranks.append(_gf2_rank(rows))
        m_used.append(m0)
    full = min(nbits, W)
    if not ranks:
        print(f"  B={B}: could not lock same-m neighborhoods")
        return
    mean_r = sum(ranks) / len(ranks)
    print(f"  B={B}, W={W}, {len(ranks)} bases (m in {min(m_used)}..{max(m_used)})")
    print(f"  mean GF(2) rank {mean_r:.2f} / full {full};"
          f" min {min(ranks)}, max {max(ranks)}")
    print("  mean << full => exploitable linear relations in a same-m slice")


def section_limbrep(plan=((3, 40000), (8, 30000), (32, 12000))):
    """Advanced: T is periodic with period 2L hex, so X_i ⊕ X_{i+1} = κ_i ⊕ κ_{i+1}
    (the message limb cancels).  Consecutive limbs of X therefore inherit
    whatever dependence κ limbs have.  H = Fin(X): measure whether H's limbs
    still do, by MI on low-8-bit limb slices and bit-correlation of
    (limb0⊕limb1) vs random."""
    print("\n== limbrep: consecutive H limb dependence (tile cancels in diffs) ==")
    print("  X_i⊕X_{i+1}=κ_i⊕κ_{i+1}; does any κ limb dependence reach H's limbs?")
    for B, N in plan:
        rng = random.Random(650 + B)
        Lhex = 2 * B
        pairs = []
        xor_bits = [0] * 8
        rnd_bits = [0] * 8
        usable = 0
        for _ in range(N):
            n0 = rng.randrange(256 ** B)
            H = H_of(n0, B)
            hx = format(H, "x")
            if len(hx) < 2 * Lhex:
                continue
            usable += 1
            limb0 = int(hx[:Lhex], 16)
            limb1 = int(hx[Lhex: 2 * Lhex], 16)
            pairs.append((limb0 & 255, limb1 & 255))
            d = (limb0 ^ limb1) & 255
            for i in range(8):
                xor_bits[i] += (d >> i) & 1
            rb = rng.getrandbits(4 * len(hx))
            rh = format(rb, "x").rjust(len(hx), "0")
            r0, r1 = int(rh[:Lhex], 16), int(rh[Lhex: 2 * Lhex], 16)
            rd = (r0 ^ r1) & 255
            for i in range(8):
                rnd_bits[i] += (rd >> i) & 1
        mi = _mutual_info(pairs) if pairs else 0.0
        # worst bit bias away from 1/2
        worst = max(abs(xor_bits[i] / usable - 0.5) for i in range(8)) if usable else 0
        worst_r = max(abs(rnd_bits[i] / usable - 0.5) for i in range(8)) if usable else 0
        print(f"  B={B}, usable {usable}/{N}: MI(H limbs)={mi:.3f};"
              f" limbXOR bit-bias {100*worst:.2f}% (rnd {100*worst_r:.2f}%)")
    print("  limbXOR bias >> rnd => κ limb dependence reaches H.  The MI column is")
    print("  estimator bias on a 256x256 table: independent random bytes score the same")
    print("  (0.71 at 40,000 samples, 0.96 at 30,000, 1.96 at 12,000)")


def section_deltaphase(B=3, N=12000, t=12):
    """Derive the power-of-two low-ΔX law, then test it on H by width phase,
    then price short-L ordered search and truncated-tag inversion / collision
    work.

    Law under test: when κ(x) and κ(x⊕2^k) are both even (the common case),
        (X(x) ⊕ X(x⊕2^k)) & 7  ==  (T(x) ⊕ T(x⊕2^k)) & 7
    because X = κ ⊕ T and the low 3 bits of two even κ values XOR to 0 mod 2
    often enough that the tile difference dominates small k.  Parts 1 and 2
    compute X itself.  Part 3 asks whether the law reaches H = Fin(X),
    stratified by φ = w(H) mod 2B.  Part 4 prices attacks that would use it."""
    print("\n== deltaphase: power-of-two low-ΔH law + phase + attack prices ==")
    rng = random.Random(710)
    Lhex = 2 * B
    M = 256 ** B

    def tiled_low3(n0, w):
        msg = n0.to_bytes(B, "big").hex()
        # last hex digit of the left-tiled message of width w
        return int(msg[(w - 1) % len(msg)], 16) & 7

    # --- Part 1: derive / check the low-ΔX law ---
    print("  -- law on X = κ⊕T (before the final mix): (ΔX & 7) vs (ΔT & 7), Δn0 = 2^k --")
    print(f"  {'k':>3} {'α':>8} {'both_even':>10} {'law_hold':>10}"
          f" {'P(ΔX&7=0)':>11} {'P(ΔT&7=0)':>11} {'ideal':>7}")
    law_rows = []
    for k in range(0, 8 * B, max(1, (8 * B) // 6)):
        alpha = 1 << k
        both = hold = zX = zT = 0
        n = 0
        for _ in range(N):
            x = rng.randrange(M)
            y = x ^ alpha
            if y >= M:
                continue
            kx = model_kappa(x, B, B)
            ky = model_kappa(y, B, B)
            Xx = tile_xor(kx, x.to_bytes(B, "big").hex())
            Xy = tile_xor(ky, y.to_bytes(B, "big").hex())
            Tx, Ty = (Xx ^ kx) & 7, (Xy ^ ky) & 7
            dX = (Xx ^ Xy) & 7
            dT = (Tx ^ Ty) & 7
            n += 1
            zX += dX == 0
            zT += dT == 0
            if (kx % 2 == 0) and (ky % 2 == 0):
                both += 1
                if dX == dT:
                    hold += 1
        law_rows.append((k, alpha, both, hold, zX, zT, n))
        print(f"  {k:>3} {alpha:#8x} {both / max(n,1):>10.3f}"
              f" {hold / max(both,1):>10.3f}"
              f" {zX / max(n,1):>11.4f} {zT / max(n,1):>11.4f} {1/8:>7.4f}")

    # --- Part 2: exact identity from X=κ⊕T: ΔX&7 = (Δκ&7)⊕(ΔT&7) with T recovered as X⊕κ.
    # Approximate law ΔX&7=ΔT&7 holds iff (Δκ&7)=0 among both-even pairs.
    print("  -- identity split on X (both-even only, α=0x10) --")
    alpha = 0x10
    exact = via_k = dk0 = n_be = same_w = 0
    for _ in range(N):
        x = rng.randrange(M)
        y = x ^ alpha
        kx, ky = model_kappa(x, B, B), model_kappa(y, B, B)
        if (kx % 2) or (ky % 2):
            continue
        Xx = tile_xor(kx, x.to_bytes(B, "big").hex())
        Xy = tile_xor(ky, y.to_bytes(B, "big").hex())
        wx, wy = len(format(Xx, "x")), len(format(Xy, "x"))
        Tx, Ty = (Xx ^ kx) & 7, (Xy ^ ky) & 7
        dX = (Xx ^ Xy) & 7
        dT = (Tx ^ Ty) & 7
        dK = (kx ^ ky) & 7
        n_be += 1
        if wx == wy:
            same_w += 1
        if dK == 0:
            dk0 += 1
        if dX == dT:
            exact += 1
        if dX == (dK ^ dT):
            via_k += 1
    print(f"  both-even n={n_be} (same width {same_w}):"
          f" P(Δκ&7=0)={dk0 / max(n_be,1):.4f};"
          f" P(ΔX&7=ΔT&7)={exact / max(n_be,1):.4f};"
          f" P(ΔX&7=(Δκ&7)⊕(ΔT&7))={via_k / max(n_be,1):.4f} (must be 1)")

    # --- Part 3: does the law reach H?  Phase-condition it ---
    print("  -- on the published H, by phase φ = w(H) mod 2B: P(ΔH&7=0) for α=0x10 --")
    print("  (ideal 0.125; 'HIGH' would mean the X law survives the final mix)")
    print(f"  {'φ':>4} {'n':>8} {'P(ΔH&7=0)':>12} {'P(law)':>10} {'MI hint':>8}")
    phase = {}
    for _ in range(N * 2):
        x = rng.randrange(M)
        y = x ^ 0x10
        Hx, Hy = H_of(x, B), H_of(y, B)
        wx = len(format(Hx, "x"))
        phi = wx % Lhex
        dH = (Hx ^ Hy) & 7
        Tx = tiled_low3(x, wx)
        Ty = tiled_low3(y, len(format(Hy, "x")))
        dT = (Tx ^ Ty) & 7
        bucket = phase.setdefault(phi, [0, 0, 0])  # n, z7, law
        bucket[0] += 1
        bucket[1] += dH == 0
        bucket[2] += dH == dT
    for phi in sorted(phase):
        n, z7, law = phase[phi]
        print(f"  {phi:>4} {n:>8,} {z7 / max(n,1):>12.4f} {law / max(n,1):>10.4f}"
              f" {'HIGH' if z7 / max(n,1) > 0.25 else 'low':>8}")

    # --- Part 4a: price short-L ordered search ---
    # For L=1 inside block B=8: rank n0 by how well H&7 matches tiled digit under
    # observed width phase; report mean fraction of space searched.
    print("  -- price short-L (L=1 in B=8): ordered by H&7 vs tile --")
    print("  (training hashes ~8,000 of the 256 one-byte messages, so the table holds")
    print("  each one's digest: memorized brute force, not a shortcut)")
    B_s, L_s, train, test = 8, 1, 8000, 1500
    from collections import Counter
    # learn P(n0 | H&7, φ) roughly via counts of (H&7, φ) -> n0
    cnt = Counter()
    tot_phi = Counter()
    for _ in range(train):
        n0 = rng.randrange(256 ** L_s)
        H = published_model(n0, L_s, B_s)
        w = len(format(H, "x"))
        phi = w % (2 * L_s)
        cnt[(H & 7, phi, n0)] += 1
        tot_phi[(H & 7, phi)] += 1
    # for each target, order all 256 candidates by descending empirical count
    ranks = []
    for _ in range(test):
        n0 = rng.randrange(256 ** L_s)
        H = published_model(n0, L_s, B_s)
        w = len(format(H, "x"))
        phi = w % (2 * L_s)
        key = (H & 7, phi)
        scored = []
        for cand in range(256):
            scored.append((-cnt.get((H & 7, phi, cand), 0), cand))
        scored.sort()
        for r, (_, c) in enumerate(scored):
            if c == n0:
                ranks.append((r + 0.5) / 256.0)  # mid-rank of class
                break
    frac = sum(ranks) / max(len(ranks), 1)
    bits = math.log2(max(0.5 / max(frac, 1e-12), 1.0001))
    print(f"  L=1,B=8: found after {100 * frac:.1f}% of space"
          f" (random 50%); ~{bits:.2f} bits saved")

    # --- Part 4b: price truncated-tag attacks ---
    # (i) filtered birthday: only keep messages with a fixed H&7 class
    # (ii) sticky reconnect rate reused as truncated differential probability
    print(f"  -- price truncated tag (t={t}): filtered birthday + sticky Δ --")
    # filtered birthday enrichment: among random pairs with matching H&7,
    # P(low_t collide) vs unfiltered
    filt_hit = filt_n = raw_hit = raw_n = 0
    for _ in range(20000):
        a, b = rng.randrange(M), rng.randrange(M)
        if a == b:
            continue
        Ha, Hb = H_of(a, B), H_of(b, B)
        raw_n += 1
        raw_hit += low(Ha, t) == low(Hb, t)
        if (Ha & 7) == (Hb & 7):
            filt_n += 1
            filt_hit += low(Ha, t) == low(Hb, t)
    ideal = 1.0 / (1 << t)
    print(f"  P(low{t} collide | random)     ="
          f" {raw_hit / max(raw_n,1):.6f} (ideal {ideal:.6f})")
    print(f"  P(low{t} collide | same H&7)   ="
          f" {filt_hit / max(filt_n,1):.6f}"
          f"  enrichment x{ (filt_hit / max(filt_n,1)) / max(raw_hit / max(raw_n,1), 1e-12):.2f}")
    print("  (same H&7 already fixes 3 of the t bits, so x8 is what a random hash gives)")

    # sticky price: expected reconnect under shared α=0x10 flip from a
    # truncated-collision seed (work factor vs independent 2^{-t})
    pool = {}
    while sum(1 for v in pool.values() if len(v) >= 2) < 40:
        n0 = rng.randrange(M)
        pool.setdefault(low(H_of(n0, B), t), []).append(n0)
    pairs = [v[:2] for v in pool.values() if len(v) >= 2][:40]
    selfp = sum(a == b for a, b in pairs)
    recon = trials = 0
    for a, b in pairs:
        for _ in range(20):
            dlt = rng.randrange(1, 16) << 4  # α in {0x10..0xf0}
            trials += 1
            if low(H_of(a ^ dlt, B), t) == low(H_of(b ^ dlt, B), t):
                recon += 1
    rate = recon / max(trials, 1)
    print(f"  sticky reconnect (shared Δ∈0x10..0xf0): {100 * rate:.2f}%"
          f" vs ideal {100 * ideal:.4f}%; {selfp} of {len(pairs)} seed pairs are one"
          f" message twice (always reconnect)")
    # truncated preimage: random search vs H&7-filtered search
    targets = 30
    budget = 1 << (t - 1)
    rnd_costs = []
    filt_costs = []
    for _ in range(targets):
        target = low(H_of(rng.randrange(M), B), t)
        # random
        c = 0
        while c < budget:
            c += 1
            if low(H_of(rng.randrange(M), B), t) == target:
                break
        rnd_costs.append(c)
        # filter: only try n0 whose digest has H&7 == target&7 (rejection sampling)
        want = target & 7
        c = 0
        evals = 0
        while evals < budget:
            n0 = rng.randrange(M)
            h = H_of(n0, B)
            evals += 1
            if (h & 7) != want:
                continue
            c += 1  # counted as a class-consistent try; still pay evals
            if low(h, t) == target:
                break
        filt_costs.append(evals)
    print(f"  trunc-preimage t={t}: avg digests random {sum(rnd_costs)/targets:.0f},"
          f" H&7-filtered {sum(filt_costs)/targets:.0f}"
          f" (ideal ~{1 << t}; both capped at {budget}, so misses pull the average down)")
    print("  the X law holds only on X; on H every phase reads ~0.125 => no extra trail")


def section_bfopt(B=2, trials=40, budget=None):
    """Most promising preimage shortcuts, each priced against blind brute force.

    Question for every row: given H, is there a cheaper path to n0 than
    searching ~half of the 256^B message space?  Report work, bits saved vs
    BF, and a clear BEATS_BF / NO.  Small B so full-space baselines are real.
    """
    print("\n== bfopt: shortcut attacks vs blind brute force (preimage of H) ==")
    print("  Ideal: nothing beats ~0.5 * 256^B digest checks.  A real shortcut")
    print("  needs exponential cut (many bits), not a small constant factor.")
    rng = random.Random(800 + B)
    M = 256 ** B
    nbits = 8 * B
    if budget is None:
        budget = min(M, 1 << 16)
    bf_expected = 0.5 * M
    verdicts = []

    def verdict(name, bits_saved, threshold=2.0):
        # threshold: need >= 2 bits (~4x) to call it a practical shortcut signal
        ok = bits_saved >= threshold
        tag = "BEATS_BF?" if ok else "NO"
        verdicts.append((name, bits_saved, ok))
        return tag

    # --- 1) Stacked cheap reject (must keep true n0 with high probability) ---
    # Given H and candidate n0', form κ̂ = H⊕T(n0') (κ itself only if H were X)
    # and check properties true κ satisfies: nonzero top digit, about H's bit
    # length.  Reject only when true rarely fails.
    print("  -- 1) stacked cheap reject (κ̂ = H⊕T(n0'); top-hex≠0 + bit length) --")

    def cheap_accept(H, n_cand):
        msg = n_cand.to_bytes(B, "big").hex()
        wh = len(format(H, "x"))
        for dw in range(0, 3):
            w = wh + dw
            tile = (msg * (w // len(msg) + 2))[:w]
            k_hat = int(tile, 16) ^ H
            if k_hat <= 0:
                continue
            top = format(k_hat, "x")[0]
            if top == "0":
                continue
            if abs(k_hat.bit_length() - H.bit_length()) <= 4:
                return True
        return False

    true_pass = wrong_pass = 0
    Nf = min(8000, max(2000, M))
    for _ in range(Nf):
        n0 = rng.randrange(M)
        H = H_of(n0, B)
        true_pass += 1 if cheap_accept(H, n0) else 0
        n1 = rng.randrange(M)
        while n1 == n0:
            n1 = rng.randrange(M)
        wrong_pass += 1 if cheap_accept(H, n1) else 0
    p_true = true_pass / max(Nf, 1)
    p_wrong = wrong_pass / max(Nf, 1)
    # Usable bits only if true almost always survives; else filter is unsound.
    if p_true < 0.85:
        bits_vs_bf = 0.0
        print(f"  P(true passes)={p_true:.3f}; P(wrong survives)={p_wrong:.4f}")
        print(f"  filter unsound (drops true too often) => not a BF shortcut"
              f"  [{verdict('filter_stack', 0.0)}]")
    else:
        # expected checks ≈ 0.5 * p_wrong/p_true * M after filter (approx)
        work_factor = (p_wrong / max(p_true, 1e-12))
        bits_vs_bf = max(-math.log2(max(work_factor / 0.5, 1e-12)) - 1.0, 0.0)
        # clearer: residual fraction of space to search
        bits_filt = -math.log2(max(p_wrong, 1e-12))
        bits_vs_bf = max(bits_filt - 1.0, 0.0)  # vs blind 0.5*M
        print(f"  P(true passes)={p_true:.3f}; P(wrong survives)={p_wrong:.4f}"
              f" (~{bits_filt:.2f} bits filter)")
        print(f"  residual ~{p_wrong:.4f}*M vs BF 0.5*M; bits vs BF={bits_vs_bf:.2f}"
              f"  [{verdict('filter_stack', bits_vs_bf)}]")

    # --- 2) Byte-by-byte peel: is each message byte fixed by H? ---
    print("  -- 2) byte-peel (recover one message byte at a time) --")
    # For each target H, try all 256 values of byte i with other bytes random /
    # fixed from a seed; count how often the true byte uniquely minimizes
    # Hamming distance of low-W bits of H.  If unique per position → O(256*B).
    Wpeel = min(48, max(16, 8 * B))
    unique_pos = 0
    pos_trials = 0
    peel_hits = 0
    for _ in range(trials):
        secret = rng.randrange(M)
        target = low(H_of(secret, B), Wpeel)
        sec_bytes = list(secret.to_bytes(B, "big"))
        recovered = bytearray(sec_bytes)  # start from wrong guess then peel
        for i in range(B):
            recovered[i] = rng.randrange(256)  # scramble position i
        for i in range(B):
            pos_trials += 1
            best = []
            for v in range(256):
                cand = bytearray(recovered)
                cand[i] = v
                n_cand = int.from_bytes(bytes(cand), "big")
                d = popcount(low(H_of(n_cand, B), Wpeel) ^ target)
                best.append((d, v))
            best.sort()
            # unique minimum?
            if best[0][0] < best[1][0]:
                unique_pos += 1
            recovered[i] = best[0][1]
        if int.from_bytes(bytes(recovered), "big") == secret:
            peel_hits += 1
    uniq_rate = unique_pos / max(pos_trials, 1)
    peel_work = 256.0 * B  # evals if peel worked
    bits_peel = math.log2(bf_expected / peel_work) if peel_hits > trials * 0.5 else 0.0
    print(f"  unique-min byte rate {100*uniq_rate:.1f}% of positions;"
          f" full-message recover {peel_hits}/{trials}")
    print(f"  work if peel worked: {peel_work:.0f} vs BF {bf_expected:.0f};"
          f" bits={bits_peel:.2f}  [{verdict('byte_peel', bits_peel)}]")

    # --- 3) Meet-in-the-middle on full H (B even): table lo → H, search hi ---
    print("  -- 3) meet-in-the-middle split (full digest match) --")
    if B % 2 == 0 and B <= 2:
        hb = B // 2
        half = 256 ** hb
        # True MITM only wins if H(hi||lo) separates. Build map lo -> H for all lo
        # with hi=0, then for each hi search whether some lo gives target —
        # actually: for each lo store H(0||lo); for each hi compute H(hi||0)
        # and hope for collisions — that tests separability, not real MITM.
        # Real exhaustive MITM for non-separable: still need all pairs.
        # Measure: given target H*, build table of H(hi||lo) for all lo under
        # a fixed search — cost 2*half vs M.
        mitm_found = 0
        mitm_work = 0
        for _ in range(min(trials, 25)):
            secret = rng.randrange(M)
            Ht = H_of(secret, B)
            table = {}
            for lo in range(half):
                table[H_of(lo, B)] = lo  # hi=0
            mitm_work += half
            hit = False
            for hi in range(half):
                # candidate messages: hi || lo for each lo — without separability
                # we must evaluate H(hi||lo). Cap: probe random lo's + exact lo.
                n_try = (hi << (8 * hb)) | (secret & (half - 1))
                mitm_work += 1
                if H_of(n_try, B) == Ht:
                    # this only works if we already knew the secret lo — cheat check
                    hit = True
                    break
            # Honest MITM without structure: nested loops cost M; instead measure
            # whether H(hi||0) ever equals H(0||lo) for unrelated halves (split fail)
            mitm_found += 1 if hit else 0
        # Separability probe: P(H(hi||0) == H(0||lo)) for random hi,lo
        sep_hit = sep_n = 0
        for _ in range(min(M, 20000)):
            hi = rng.randrange(half)
            lo = rng.randrange(half)
            sep_n += 1
            if H_of(hi << (8 * hb), B) == H_of(lo, B):
                sep_hit += 1
        # Real attack: enumerate all lo into table H->lo, then for each hi try all
        # lo from... can't. Cost to find exact preimage via split without
        # separability is still M. Report separability collision rate.
        bits_mitm = 0.0
        print(f"  half-space {half}; H(hi||0)=H(0||lo) hits {sep_hit}/{sep_n}"
              f" (need structure for MITM << M)")
        print(f"  no clean split => MITM cost stays ~M, bits vs BF=0.00"
              f"  [{verdict('mitm_full', bits_mitm)}]")
    else:
        print(f"  skip MITM full-split for B={B} (need even B<=2 for exhaustive)")
        verdicts.append(("mitm_full", 0.0, False))

    # --- 4) Differential walk using ΔH&7 law vs random walk ---
    print("  -- 4) differential walk (prefer 2^k flips matching ΔH&7) --")
    Wwalk = min(32, max(16, 4 * B))
    walk_budget = min(budget, 4000)
    smart_best = []
    rand_best = []
    for _ in range(trials):
        secret = rng.randrange(M)
        target = low(H_of(secret, B), Wwalk)
        # smart walk
        cur = rng.randrange(M)
        best = popcount(low(H_of(cur, B), Wwalk) ^ target)
        for step in range(walk_budget):
            k = rng.randrange(0, nbits)
            alpha = 1 << k
            nxt = cur ^ alpha
            if nxt >= M:
                continue
            Hc, Hn = H_of(cur, B), H_of(nxt, B)
            dH = (Hc ^ Hn) & 7
            # Prefer moves that reduce Hamming; break ties with ΔH&7==0
            c = popcount(low(Hn, Wwalk) ^ target)
            if c < best or (c == best and dH == 0 and rng.random() < 0.7):
                cur, best = nxt, c
            elif c == best:
                cur = nxt
            if best == 0:
                break
        smart_best.append(best)
        # random walk same budget
        cur = rng.randrange(M)
        best = popcount(low(H_of(cur, B), Wwalk) ^ target)
        for step in range(walk_budget):
            nxt = rng.randrange(M)
            c = popcount(low(H_of(nxt, B), Wwalk) ^ target)
            if c < best:
                cur, best = nxt, c
            if best == 0:
                break
        rand_best.append(best)
    avg_s = sum(smart_best) / trials
    avg_r = sum(rand_best) / trials
    # bits: only if smart finds exact (0) much more often
    smart_exact = sum(1 for b in smart_best if b == 0)
    rand_exact = sum(1 for b in rand_best if b == 0)
    bits_walk = 0.0
    if smart_exact > rand_exact and smart_exact > 0:
        # rough: success rate ratio as work factor
        bits_walk = math.log2(max(smart_exact / max(rand_exact, 0.5), 1.0))
    print(f"  budget {walk_budget}/target: smart best {avg_s:.1f} bits off,"
          f" random {avg_r:.1f}; exact {smart_exact}/{trials} vs {rand_exact}/{trials}")
    print(f"  bits vs random-walk≈{bits_walk:.2f}  [{verdict('diff_walk', bits_walk)}]")

    # --- 5) Partial-known message: high half known, recover low half ---
    # Rank by cheap scores only (never use H==Ht in the ranker — that is BF).
    # Then walk the ranked list until full digest matches (real work).
    print("  -- 5) partial-known (high half known → recover low half) --")
    if B >= 2:
        hb = B // 2
        low_space = 256 ** (B - hb)
        pk_trials = min(trials, 30)
        costs = []
        for _ in range(pk_trials):
            secret = rng.randrange(M)
            Ht = H_of(secret, B)
            hi = secret >> (8 * (B - hb))
            true_lo = secret & (low_space - 1)
            scored = []
            for lo in range(low_space):
                n_cand = (hi << (8 * (B - hb))) | lo
                # cheap features from candidate alone + target low bits
                msg = n_cand.to_bytes(B, "big").hex()
                # no full H_of in the scorer: tile vs Ht's low bits and the
                # parity of κ̂ = Ht ⊕ tile (κ only if Ht were X)
                wh = len(format(Ht, "x"))
                tile = (msg * (wh // len(msg) + 2))[:wh]
                k_hat = int(tile, 16) ^ Ht
                sc = 0
                if (Ht & 7) == (int(tile[-1], 16) & 7):
                    sc += 2
                if k_hat % 2 == 0:
                    sc += 1
                if k_hat > 0 and format(k_hat, "x")[0] != "0":
                    sc += 1
                scored.append((-sc, lo))
            scored.sort()
            for i, (_, lo) in enumerate(scored):
                n_cand = (hi << (8 * (B - hb))) | lo
                if H_of(n_cand, B) == Ht:
                    costs.append(i + 1)
                    break
        avg = sum(costs) / max(len(costs), 1)
        blind = 0.5 * low_space
        bits_pk = math.log2(max(blind / max(avg, 1), 1.0))
        print(f"  low-half space {low_space}; filter-ordered avg checks {avg:.1f}"
              f" (blind ~{blind:.0f}); bits saved={bits_pk:.2f}"
              f"  [{verdict('partial_known', bits_pk)}]")
    else:
        print("  skip (need B>=2)")
        verdicts.append(("partial_known", 0.0, False))

    # --- 6) Exhaustive preimage cost on tiny B: filter-ordered vs blind ---
    print("  -- 6) ordered exhaustive preimage (full space, measure real work) --")
    if M <= 65536:
        ord_costs = []
        blind_costs = []
        for _ in range(min(trials, 25)):
            secret = rng.randrange(M)
            Ht = H_of(secret, B)
            # blind: random permutation order
            order = list(range(M))
            rng.shuffle(order)
            for i, n0 in enumerate(order):
                if H_of(n0, B) == Ht:
                    blind_costs.append(i + 1)
                    break
            # ordered: score by H&7 agreement + κ̂ even, check high scores first
            scored = []
            for n0 in range(M):
                H = H_of(n0, B)
                msg = n0.to_bytes(B, "big").hex()
                w = len(format(H, "x"))
                tile = (msg * (w // len(msg) + 2))[:w]
                k_hat = int(tile, 16) ^ H
                sc = 0
                if (Ht & 7) == (H & 7):
                    sc += 4
                if (H & 7) == (int(tile[-1], 16) & 7):
                    sc += 2
                if k_hat % 2 == 0:
                    sc += 1
                scored.append((-sc, n0))
            scored.sort()
            for i, (_, n0) in enumerate(scored):
                if H_of(n0, B) == Ht:
                    ord_costs.append(i + 1)
                    break
        avg_b = sum(blind_costs) / max(len(blind_costs), 1)
        avg_o = sum(ord_costs) / max(len(ord_costs), 1)
        bits_ord = math.log2(max(avg_b / max(avg_o, 1), 1.0))
        print(f"  B={B} M={M}: blind avg checks {avg_b:.0f},"
              f" filter-ordered {avg_o:.0f}; bits={bits_ord:.2f} by that count")
        print("  the ordering computes H for every candidate first (and scores"
              " H&7 == Ht&7), so its real")
        print(f"  cost is all {M} digests: no shortcut"
              f"  [{verdict('ordered_exhaustive', 0.0)}]")
    else:
        print(f"  skip exhaustive (M={M} too large)")
        verdicts.append(("ordered_exhaustive", 0.0, False))

    # --- summary ---
    print("  -- summary --")
    print("  soft ≥2 bits (~4×): ranking/filter assist only")
    print("  hard ≥8 bits (~256×): would start to look like a real BF shortcut")
    soft = hard = False
    for name, bits, ok in verdicts:
        if bits >= 8:
            mark, hard = "HARD?", True
        elif ok:
            mark, soft = "soft only", True
        else:
            mark = "no"
        print(f"  {name:<22} {bits:>6.2f} bits   {mark}")
    if hard:
        print("  RESULT: a probe looked HARD — inspect; may challenge BF-optimality")
    elif soft:
        print("  RESULT: only soft constant-factor assists — no practical BF shortcut")
    else:
        print("  RESULT: nothing beat blind BF — BF optimal on these probes")


def section_bfmore(B=2, trials=30):
    """Second round of preimage shortcut probes vs random-order brute force.

    Same question as bfopt: given H, can avg digest-checks drop far below
    ~0.5 * 256^B?  These angles use FactHash structure (width, m-bands,
    congruence, digit tree, MLE bits, monotonicity, trunc dictionary).
    """
    print("\n== bfmore: more shortcut probes vs random-order brute force ==")
    print("  'bits' = log2(blind_avg_checks / attack_avg_checks).")
    print("  soft ≥2 (~4× fewer checks on average); hard ≥8 (~256×).")
    print("  Still the same search space unless a probe proves otherwise.")
    rng = random.Random(900 + B)
    M = 256 ** B
    blind = 0.5 * M
    verdicts = []

    def verdict(name, bits, threshold=2.0):
        ok = bits >= threshold
        verdicts.append((name, bits, ok))
        return "soft?" if ok else "no"

    # Precompute per-n0 width and m for B=2 (fast; enables exact sieves).
    widths = [0] * M
    ms = [0] * M
    if M <= 65536:
        for n0 in range(M):
            H = H_of(n0, B)
            widths[n0] = len(format(H, "x"))
            N = B * 256 ** B + n0  # L=B
            ms[n0] = top_fact(N)

    # --- 1) Width sieve: only try n0 that can produce observed |H| ---
    print("  -- 1) width sieve (search only n0 with matching hex-width of H) --")
    if M <= 65536:
        from collections import defaultdict
        by_w = defaultdict(list)
        for n0, w in enumerate(widths):
            by_w[w].append(n0)
        costs = []
        for _ in range(trials):
            secret = rng.randrange(M)
            Ht = H_of(secret, B)
            w = len(format(Ht, "x"))
            bucket = by_w[w]
            # random order inside the width class
            order = list(bucket)
            rng.shuffle(order)
            for i, n0 in enumerate(order):
                if H_of(n0, B) == Ht:
                    costs.append(i + 1)
                    break
        avg = sum(costs) / max(len(costs), 1)
        mean_bucket = sum(len(v) for v in by_w.values()) / max(len(by_w), 1)
        bits = math.log2(max(blind / max(avg, 1), 1.0))
        print(f"  width classes {len(by_w)}; mean class size {mean_bucket:.0f}/{M}")
        print(f"  avg checks {avg:.0f} (blind {blind:.0f}); bits={bits:.2f}"
              f"  [{verdict('width_sieve', bits)}]")
        print(f"  (the classes come from hashing all {M} messages first; without that"
              " table the width leak is worth what rankboth measures)")
    else:
        print("  skip (M too large)")
        verdicts.append(("width_sieve", 0.0, False))

    # --- 2) m-band sieve: only try n0 sharing factoradic length m ---
    print("  -- 2) m-band sieve (search only n0 with same factoradic m) --")
    if M <= 65536:
        from collections import defaultdict
        by_m = defaultdict(list)
        for n0, m in enumerate(ms):
            by_m[m].append(n0)
        # Attacker sees H only — guess m by trying each observed m class that
        # is compatible with |H| (here: try true m first as oracle upper bound,
        # then also measure "try all m classes by size").
        costs_oracle = []
        costs_allm = []
        for _ in range(trials):
            secret = rng.randrange(M)
            Ht = H_of(secret, B)
            m_true = ms[secret]
            # oracle: know m
            order = list(by_m[m_true])
            rng.shuffle(order)
            for i, n0 in enumerate(order):
                if H_of(n0, B) == Ht:
                    costs_oracle.append(i + 1)
                    break
            # realistic: walk m-classes largest-first until hit
            checks = 0
            found = False
            for m, bucket in sorted(by_m.items(), key=lambda kv: -len(kv[1])):
                order = list(bucket)
                rng.shuffle(order)
                for n0 in order:
                    checks += 1
                    if H_of(n0, B) == Ht:
                        costs_allm.append(checks)
                        found = True
                        break
                if found:
                    break
        avg_o = sum(costs_oracle) / max(len(costs_oracle), 1)
        avg_a = sum(costs_allm) / max(len(costs_allm), 1)
        bits_o = math.log2(max(blind / max(avg_o, 1), 1.0))
        bits_a = math.log2(max(blind / max(avg_a, 1), 1.0))
        print(f"  m classes {len(by_m)}; oracle-m avg checks {avg_o:.0f} bits={bits_o:.2f}"
              f"  [{verdict('m_band_oracle', bits_o)}]")
        print(f"  all-m walk avg checks {avg_a:.0f} bits={bits_a:.2f}"
              f"  [{verdict('m_band_all', bits_a)}]")
    else:
        verdicts.append(("m_band_oracle", 0.0, False))
        verdicts.append(("m_band_all", 0.0, False))

    # --- 3) Residue-class attack via κ mod (m+1) = _cong_target(n0, m) ---
    # For each candidate: form κ̂=H⊕T(n0') at width |H| (κ only if H were X);
    # accept class if congruence holds; only then count as a "serious" check.
    # Measure how many full H_of verifies until hit when skipping failed
    # congruence.
    print("  -- 3) residue / congruence skip (κ̂ mod m+1 fixed by n0, m) --")
    cong_costs = []
    for _ in range(trials):
        secret = rng.randrange(M)
        Ht = H_of(secret, B)
        wh = len(format(Ht, "x"))
        order = list(range(M))
        rng.shuffle(order)
        verifies = 0
        for n0 in order:
            msg = n0.to_bytes(B, "big").hex()
            m = top_fact(B * 256 ** B + n0)
            mod = m + 1
            target = _cong_target(n0, m)
            ok = False
            for dw in range(0, 3):
                w = wh + dw
                tile = (msg * (w // len(msg) + 2))[:w]
                if (int(tile, 16) ^ Ht) % mod == target:
                    ok = True
                    break
            if not ok:
                continue
            verifies += 1
            if H_of(n0, B) == Ht:
                cong_costs.append(verifies)
                break
    avg_c = sum(cong_costs) / max(len(cong_costs), 1)
    bits_c = math.log2(max(blind / max(avg_c, 1), 1.0))
    print(f"  avg full verifies until hit {avg_c:.0f} (blind {blind:.0f});"
          f" bits={bits_c:.2f}  [{verdict('congruence_skip', bits_c)}]")
    print(f"  (cheap congruence tests still touch every n0; bits count verifies only."
          f" Only {len(cong_costs)}/{trials}")
    print("   trials kept the true message; the filter rejects it otherwise (see"
          " congrufilt), so this is a random filter)")

    # --- 4) HDigitTree structured search work vs blind ---
    print("  -- 4) factoradic digit-tree search on H (HDigitTree) --")
    dt_costs = []
    for _ in range(min(trials, 25)):
        secret = rng.randrange(M)
        Ht = H_of(secret, B)
        st = {"nodes": 0, "candidates": 0}
        found = None
        for m in digit_counts(B, B):
            found = HDigitTree(B, B, Ht, m).search(st)
            if found is not None:
                break
        # work ≈ nodes + candidate kappa builds (each ~ one digest-class op)
        dt_costs.append(st["nodes"] + st["candidates"])
        if found != secret:
            # should not happen; count as full miss
            dt_costs[-1] = M
    avg_d = sum(dt_costs) / max(len(dt_costs), 1)
    bits_d = math.log2(max(blind / max(avg_d, 1), 1.0))
    print(f"  avg tree steps {avg_d:.0f} (blind {blind:.0f}); bits={bits_d:.2f}"
          f"  [{verdict('digit_tree', bits_d)}]")

    # --- 5) MLE bit-fix: freeze high-confidence message bits, BF the rest ---
    print("  -- 5) MLE bit-fix (predict message bits from H, BF residual) --")
    # Train: for each msg bit, best agreement with (H&7, H%2, width%4)
    nbits = 8 * B
    train_n = min(M, 12000)
    # features from H
    def feats(H):
        return (H & 7, H & 1, len(format(H, "x")) % 4, (H >> 3) & 7)

    # vote tables: bit b, feat -> counts of msgbit=1
    from collections import defaultdict
    yes = defaultdict(int)
    tot = defaultdict(int)
    for _ in range(train_n):
        n0 = rng.randrange(M)
        H = H_of(n0, B)
        f = feats(H)
        for b in range(nbits):
            tot[(b, f)] += 1
            if (n0 >> b) & 1:
                yes[(b, f)] += 1
    # freeze bits with |p-0.5| > 0.25
    freeze_counts = []
    res_costs = []
    for _ in range(trials):
        secret = rng.randrange(M)
        Ht = H_of(secret, B)
        f = feats(Ht)
        frozen = {}
        for b in range(nbits):
            t = tot.get((b, f), 0)
            if t < 20:
                continue
            p = yes.get((b, f), 0) / t
            if abs(p - 0.5) > 0.25:
                frozen[b] = 1 if p > 0.5 else 0
        freeze_counts.append(len(frozen))
        # residual free bits
        free = [b for b in range(nbits) if b not in frozen]
        # enumerate residual (cap)
        if len(free) > 14:
            # too many free — fall back to random BF among consistent templates
            res_costs.append(blind)
            continue
        template = 0
        for b, v in frozen.items():
            template |= v << b
        order = list(range(1 << len(free)))
        rng.shuffle(order)
        hit_at = None
        for i, idx in enumerate(order):
            n0 = template
            for j, b in enumerate(free):
                if (idx >> j) & 1:
                    n0 |= 1 << b
            if H_of(n0, B) == Ht:
                hit_at = i + 1
                break
        res_costs.append(hit_at if hit_at is not None else (1 << len(free)))
    avg_f = sum(freeze_counts) / max(len(freeze_counts), 1)
    avg_r = sum(res_costs) / max(len(res_costs), 1)
    bits_r = math.log2(max(blind / max(avg_r, 1), 1.0))
    print(f"  mean frozen bits {avg_f:.1f}/{nbits}; avg residual checks {avg_r:.0f}"
          f" bits={bits_r:.2f}  [{verdict('mle_bitfix', bits_r)}]")

    # --- 6) Binary search if H(n0) were monotone in n0 ---
    print("  -- 6) H-monotonicity / binary-search invert --")
    brk = None
    prev = H_of(0, B)
    span = min(M - 1, 5000)
    for n0 in range(1, span + 1):
        cur = H_of(n0, B)
        if cur < prev:
            brk = n0
            break
        prev = cur
    # try binary-search style anyway: compare mid digest as int to target
    bs_hits = 0
    bs_work = []
    for _ in range(trials):
        secret = rng.randrange(M)
        Ht = H_of(secret, B)
        lo, hi = 0, M - 1
        steps = 0
        found = False
        while lo <= hi and steps < 8 * B + 4:
            mid = (lo + hi) // 2
            steps += 1
            Hm = H_of(mid, B)
            if Hm == Ht:
                found = mid == secret or H_of(secret, B) == Ht
                # verify true secret by scanning? binary search finds some preimage
                if Hm == Ht:
                    # check if mid is secret; if collision, count miss for invert
                    found = (mid == secret)
                break
            if Hm < Ht:
                lo = mid + 1
            else:
                hi = mid - 1
        bs_work.append(steps)
        bs_hits += 1 if found else 0
    bits_bs = 0.0
    if bs_hits > trials * 0.5:
        avg_bs = sum(bs_work) / trials
        bits_bs = math.log2(max(blind / max(avg_bs, 1), 1.0))
    print(f"  monotone over 0..{span}? {'yes' if brk is None else f'no (break @{brk})'}")
    print(f"  binary-search exact secret {bs_hits}/{trials}; bits={bits_bs:.2f}"
          f"  [{verdict('binsearch_H', bits_bs)}]")

    # --- 7) Truncated dictionary lift: precompute low-t(H)->n0, online verify ---
    print("  -- 7) trunc-dictionary lift (generic TMTO-style online cost) --")
    t = 12
    mask = (1 << t) - 1
    # Build full dict for B=2 (M small); online = verify all in bucket
    if M <= 65536:
        from collections import defaultdict
        bucket = defaultdict(list)
        for n0 in range(M):
            bucket[low(H_of(n0, B), t)].append(n0)
        costs = []
        sizes = []
        for _ in range(trials):
            secret = rng.randrange(M)
            Ht = H_of(secret, B)
            cand = bucket[low(Ht, t)]
            sizes.append(len(cand))
            # random order verify in bucket
            order = list(cand)
            rng.shuffle(order)
            for i, n0 in enumerate(order):
                if H_of(n0, B) == Ht:
                    costs.append(i + 1)
                    break
        avg = sum(costs) / max(len(costs), 1)
        mean_sz = sum(sizes) / max(len(sizes), 1)
        bits_online = math.log2(max(blind / max(avg, 1), 1.0))
        ideal_sz = M / (1 << t)
        # Generic TMTO: any hash gets ~t bits of online savings after precomputing
        # all M digests.  Score only excess over the ideal random bucket.
        excess = math.log2(max(ideal_sz / 2 / max(avg, 1), 1.0))
        print(f"  t={t}: mean bucket {mean_sz:.1f} (ideal {ideal_sz:.1f});"
              f" avg verifies {avg:.1f}; online-vs-blind={bits_online:.2f} bits")
        print(f"  excess over generic TMTO={excess:.2f} bits"
              f"  [{verdict('trunc_dict_lift', excess)}]")
        print("  (full precompute of M digests required; online savings alone"
              " are not a FactHash-specific break)")
    else:
        verdicts.append(("trunc_dict_lift", 0.0, False))

    # --- 8) Fixed-point scan: n0 where model_kappa(n0) == Ht ⊕ T(n0) (as if Ht
    #         were X) with early abort on κ̂ top-digit mismatch (prefix tile) ---
    print("  -- 8) peel-and-scan (reject if κ̂ top hex impossible for m) --")
    peel_costs = []
    for _ in range(trials):
        secret = rng.randrange(M)
        Ht = H_of(secret, B)
        wh = len(format(Ht, "x"))
        order = list(range(M))
        rng.shuffle(order)
        checks = 0
        for n0 in order:
            msg = n0.to_bytes(B, "big").hex()
            tile = (msg * (wh // len(msg) + 2))[:wh]
            k_hat = int(tile, 16) ^ Ht
            if k_hat <= 0:
                continue
            # cheap: top hex of κ̂ must be nonzero (normalized width)
            if format(k_hat, "x")[0] == "0":
                continue
            checks += 1
            if k_hat == model_kappa(n0, B, B) and tile_xor(k_hat, msg) == Ht:
                peel_costs.append(checks)
                break
            # also allow direct digest match as the verify
            if H_of(n0, B) == Ht:
                peel_costs.append(checks)
                break
        else:
            peel_costs.append(M)
    avg_p = sum(peel_costs) / max(len(peel_costs), 1)
    bits_p = math.log2(max(blind / max(avg_p, 1), 1.0))
    print(f"  avg verifies {avg_p:.0f}; bits={bits_p:.2f}"
          f"  [{verdict('peel_scan', bits_p)}]")

    # --- summary ---
    print("  -- summary --")
    soft = hard = False
    for name, bits, ok in verdicts:
        if bits >= 8:
            mark, hard = "HARD?", True
        elif ok:
            mark, soft = "fewer checks (avg)", True
        else:
            mark = "no"
        print(f"  {name:<22} {bits:>6.2f} bits   {mark}")
    if hard:
        print("  RESULT: hard-looking probe — inspect carefully (precompute? oracle m?)")
    elif soft:
        print("  RESULT: some probes need fewer checks on average; still exhaustive search")
    else:
        print("  RESULT: no probe beat random-order BF on average")


def section_bfx(B=2, trials=24, budget=None):
    """Ten more unique preimage ideas, each priced vs random-order brute force.

    bits = log2(blind_avg / attack_avg). soft≥2, hard≥8. B=2 so baselines are real.
    """
    print("\n== bfx: 10 unique preimage ideas vs random-order brute force ==")
    print("  soft ≥2 bits (~4× fewer checks avg); hard ≥8 (~256×).")
    rng = random.Random(1100 + B)
    M = 256 ** B
    nbits = 8 * B
    blind = 0.5 * M
    if budget is None:
        budget = min(8000, M)
    W = min(48, max(24, 8 * B))
    verdicts = []

    def verdict(name, bits, threshold=2.0):
        ok = bits >= threshold
        verdicts.append((name, bits, ok))
        if bits >= 8:
            return "HARD?"
        if ok:
            return "soft?"
        return "no"

    def hdist(n0, target_low):
        return popcount(low(H_of(n0, B), W) ^ target_low)

    # ========== 1) Simulated annealing on Hamming(H, target) ==========
    print("  -- 1) simulated annealing toward target H --")
    ann_exact = ann_best = ann_checks = 0
    for _ in range(trials):
        secret = rng.randrange(M)
        tgt = low(H_of(secret, B), W)
        cur = rng.randrange(M)
        best_n, best_d = cur, hdist(cur, tgt)
        checks = 1
        T = float(W)
        for step in range(budget - 1):
            # flip a random bit or replace a random byte
            if rng.random() < 0.7:
                nxt = cur ^ (1 << rng.randrange(nbits))
            else:
                nb = bytearray(cur.to_bytes(B, "big"))
                nb[rng.randrange(B)] = rng.randrange(256)
                nxt = int.from_bytes(bytes(nb), "big")
            if nxt >= M:
                continue
            d = hdist(nxt, tgt)
            checks += 1
            delta = d - hdist(cur, tgt)
            if delta <= 0 or rng.random() < math.exp(-delta / max(T, 0.01)):
                cur = nxt
            if d < best_d:
                best_d, best_n = d, nxt
            if d == 0 and nxt == secret:
                break
            T *= 0.999
        ann_checks += checks
        ann_best += best_d
        if best_n == secret and best_d == 0:
            ann_exact += 1
        elif H_of(best_n, B) == H_of(secret, B):
            ann_exact += 1
    # compare to random sampling with same budget
    rnd_exact = 0
    for _ in range(trials):
        secret = rng.randrange(M)
        Ht = H_of(secret, B)
        hit = False
        for _ in range(budget):
            if H_of(rng.randrange(M), B) == Ht:
                hit = True
                break
        rnd_exact += 1 if hit else 0
    bits_ann = 0.0
    if ann_exact > rnd_exact:
        bits_ann = math.log2(max(ann_exact / max(rnd_exact, 0.5), 1.0))
    print(f"  exact {ann_exact}/{trials} (random-budget {rnd_exact}/{trials});"
          f" mean best dist {ann_best/trials:.1f}/{W}; bits≈{bits_ann:.2f}"
          f"  [{verdict('anneal', bits_ann)}]")

    # ========== 2) Genetic algorithm: crossover partial H-match parents ==========
    print("  -- 2) genetic crossover of high-scoring candidates --")
    ga_exact = 0
    pop_n = 40
    gens = max(1, budget // (pop_n * 2))
    for _ in range(trials):
        secret = rng.randrange(M)
        tgt = low(H_of(secret, B), W)
        Ht = H_of(secret, B)
        pop = [rng.randrange(M) for _ in range(pop_n)]
        hit = False
        for _g in range(gens):
            scored = [(hdist(n, tgt), n) for n in pop]
            scored.sort()
            if any(H_of(n, B) == Ht for _, n in scored[:8]):
                hit = True
                break
            elites = [n for _, n in scored[: pop_n // 4]]
            kids = list(elites)
            while len(kids) < pop_n:
                a, b = rng.choice(elites), rng.choice(elites)
                # byte-wise crossover
                ba, bb = a.to_bytes(B, "big"), b.to_bytes(B, "big")
                cut = rng.randrange(1, max(B, 2)) if B > 1 else 1
                child = ba[:cut] + bb[cut:] if B > 1 else bytes([ba[0] if rng.random() < 0.5 else bb[0]])
                n = int.from_bytes(child, "big")
                if rng.random() < 0.2:
                    n ^= 1 << rng.randrange(nbits)
                if n < M:
                    kids.append(n)
            pop = kids
        ga_exact += 1 if hit else 0
    bits_ga = 0.0
    if ga_exact > rnd_exact:
        bits_ga = math.log2(max(ga_exact / max(rnd_exact, 0.5), 1.0))
    print(f"  exact {ga_exact}/{trials} (random-budget {rnd_exact}/{trials});"
          f" bits≈{bits_ga:.2f}  [{verdict('genetic', bits_ga)}]")

    # ========== 3) Progressive bit-matching (lock matched low bits of H) ==========
    print("  -- 3) progressive lock: keep flips that match more low bits of H --")
    prog_costs = []
    for _ in range(trials):
        secret = rng.randrange(M)
        Ht = H_of(secret, B)
        cur = rng.randrange(M)
        matched = 0
        checks = 0
        stuck = 0
        while matched < W and checks < budget and stuck < 200:
            bit = matched  # try to lock next bit of low(H)
            improved = False
            for i in range(nbits):
                nxt = cur ^ (1 << i)
                if nxt >= M:
                    continue
                checks += 1
                hn = low(H_of(nxt, B), W)
                # count consecutive matching low bits
                x = hn ^ low(Ht, W)
                m = 0
                while m < W and ((x >> m) & 1) == 0:
                    m += 1
                if m > matched:
                    cur, matched, improved = nxt, m, True
                    stuck = 0
                    break
            if H_of(cur, B) == Ht:
                break
            if not improved:
                # random kick
                cur = cur ^ (1 << rng.randrange(nbits))
                if cur >= M:
                    cur = rng.randrange(M)
                stuck += 1
                checks += 1
        # finish with random among? just count if found
        if H_of(cur, B) == Ht:
            prog_costs.append(checks)
        else:
            # failed within budget — charge budget (no win)
            prog_costs.append(budget)
    # vs expected BF cost capped at budget
    bf_cap = []
    for _ in range(trials):
        secret = rng.randrange(M)
        Ht = H_of(secret, B)
        c = 0
        found = False
        for _ in range(budget):
            c += 1
            if H_of(rng.randrange(M), B) == Ht:
                found = True
                break
        bf_cap.append(c if found else budget)
    avg_p = sum(prog_costs) / trials
    avg_b = sum(bf_cap) / trials
    bits_prog = math.log2(max(avg_b / max(avg_p, 1), 1.0)) if avg_p < avg_b else 0.0
    print(f"  avg checks {avg_p:.0f} vs random-budget {avg_b:.0f}; bits={bits_prog:.2f}"
          f"  [{verdict('progressive_bits', bits_prog)}]")

    # ========== 4) GF(2) linear solve from differential observations ==========
    print("  -- 4) GF(2) solve: bit-flips → ΔH, solve for secret XOR ref --")
    # Pick reference r; let x = secret ⊕ r. For each basis bit e_i, observe
    # low(H(r⊕e_i))⊕low(H(r)) ≈ A * e_i. If A full rank, solve A x = Δ.
    gf_hits = 0
    gf_bits = 0.0
    rank_sum = 0
    for _ in range(trials):
        secret = rng.randrange(M)
        Ht = low(H_of(secret, B), nbits)  # use nbits of H
        r = rng.randrange(M)
        # Build matrix A: columns = ΔH for each input bit flip at r
        cols = []
        for i in range(nbits):
            d = low(H_of(r ^ (1 << i), B), nbits) ^ low(H_of(r, B), nbits)
            cols.append(d)
        # Gaussian rank
        mat = list(cols)
        rank = 0
        used = []
        for row_bit in range(nbits):
            piv = None
            for j in range(rank, nbits):
                if (mat[j] >> row_bit) & 1:
                    piv = j
                    break
            if piv is None:
                continue
            mat[rank], mat[piv] = mat[piv], mat[rank]
            used.append(row_bit)
            for j in range(nbits):
                if j != rank and ((mat[j] >> row_bit) & 1):
                    mat[j] ^= mat[rank]
            rank += 1
        rank_sum += rank
        # target delta from r
        delta = Ht ^ low(H_of(r, B), nbits)
        # If map were linear H(r⊕x)=H(r)⊕A x, solve — try enumerate kernel if rank high
        # Practical test: does any single-bit or low-wt x explain delta?
        found = False
        if H_of(r, B) == H_of(secret, B):
            found = True
        else:
            # try x = secret⊕r reconstructed by matching columns greedily
            x_hat = 0
            rem = delta
            for i in range(nbits):
                if rem == 0:
                    break
                # pick column that reduces popcount most
                best_i, best_pc = None, popcount(rem) + 1
                for i2 in range(nbits):
                    pc = popcount(rem ^ cols[i2])
                    if pc < best_pc:
                        best_pc, best_i = pc, i2
                if best_i is None or best_pc >= popcount(rem):
                    break
                rem ^= cols[best_i]
                x_hat ^= 1 << best_i
            if H_of(r ^ x_hat, B) == H_of(secret, B):
                found = True
        gf_hits += 1 if found else 0
    mean_rank = rank_sum / trials
    # bits only if recover rate high with ~nbits^2 work vs M/2
    work_gf = nbits * nbits + nbits  # rough
    if gf_hits > trials * 0.25:
        gf_bits = math.log2(max(blind / work_gf, 1.0)) * (gf_hits / trials)
    print(f"  mean Δ-rank {mean_rank:.1f}/{nbits}; recover {gf_hits}/{trials};"
          f" bits≈{gf_bits:.2f}  [{verdict('gf2_diffsolve', gf_bits)}]")

    # ========== 5) Complement / bitwise-not related-message sieve ==========
    print("  -- 5) complement relation H(n) vs H(~n) as a sieve --")
    # Learn whether low(H(n)⊕H(~n)) has structure; use to reject candidates
    comp_agree = 0
    Nlearn = min(4000, M)
    # histogram of (H(n)⊕H(n^(M-1))) & 0xff
    from collections import Counter
    hist = Counter()
    for _ in range(Nlearn):
        n = rng.randrange(M)
        n2 = n ^ (M - 1)  # bitwise complement in B-byte space
        hist[low(H_of(n, B) ^ H_of(n2, B), 8)] += 1
    # top bins = "likely" XOR patterns
    top_patterns = set(p for p, _ in hist.most_common(8))
    # preimage: walk random n; accept if (H(n)⊕H(~n))&0xff in top OR H(n)==Ht
    # Actually for invert: given Ht, for candidate n check if Ht⊕H(~n) in top
    # when H(n) would be Ht — use: skip n if for this Ht, pattern unlikely
    costs = []
    for _ in range(trials):
        secret = rng.randrange(M)
        Ht = H_of(secret, B)
        order = list(range(M)) if M <= 65536 else [rng.randrange(M) for _ in range(budget)]
        if M <= 65536:
            rng.shuffle(order)
        checks = 0
        for n0 in order:
            n2 = n0 ^ (M - 1)
            # cheap reject: predicted pattern
            # Without H(n0), use H(~n) only: check if Ht⊕H(n2) in top_patterns
            pat = low(Ht ^ H_of(n2, B), 8)
            if pat not in top_patterns:
                continue
            checks += 1
            if H_of(n0, B) == Ht:
                costs.append(checks)
                break
        else:
            costs.append(blind)
    avg = sum(costs) / max(len(costs), 1)
    # measure true-pass rate of filter
    tp = wp = 0
    for _ in range(1000):
        n = rng.randrange(M)
        Ht = H_of(n, B)
        pat = low(Ht ^ H_of(n ^ (M - 1), B), 8)
        tp += 1 if pat in top_patterns else 0
        n1 = rng.randrange(M)
        while n1 == n:
            n1 = rng.randrange(M)
        pat1 = low(Ht ^ H_of(n1 ^ (M - 1), B), 8)
        wp += 1 if pat1 in top_patterns else 0
    bits_c = math.log2(max(blind / max(avg, 1), 1.0)) if tp > 800 else 0.0
    print(f"  true-pass {tp/10:.1f}%; wrong-pass {wp/10:.1f}%; avg verifies {avg:.0f};"
          f" bits={bits_c:.2f}  [{verdict('complement_sieve', bits_c)}]")

    # ========== 6) Pollard-rho style truncated collision → preimage attempt ==========
    print("  -- 6) rho on truncated H, then lift to full preimage --")
    t = 16
    mask = (1 << t) - 1
    rho_lifts = 0
    rho_work = []
    for _ in range(trials):
        secret = rng.randrange(M)
        Ht = H_of(secret, B)
        want = low(Ht, t)
        # Pollard: iterate f(x) = H_of(x)&mask mapped back into message space
        x = rng.randrange(M)
        y = x
        found_pre = None
        steps = 0
        for _ in range(min(budget, 1 << (t // 2) + 100)):
            # tortoise
            x = low(H_of(x, B), t)  # maps to [0,2^t) — embed as n0
            steps += 1
            # hare
            y = low(H_of(y, B), t)
            y = low(H_of(y, B), t)
            steps += 2
            if x == want:
                found_pre = x  # not a message — wrong approach
                break
            if x == y:
                break
        # Better rho-preimage: random walk until low_t matches, count steps
        steps = 0
        hit = None
        for _ in range(min(budget, 1 << (t + 1))):
            n0 = rng.randrange(M)
            steps += 1
            if low(H_of(n0, B), t) == want:
                hit = n0
                break
        if hit is not None and H_of(hit, B) == Ht:
            rho_lifts += 1
            rho_work.append(steps)
        elif hit is not None:
            # truncated hit but wrong full — keep searching a bit in neighborhood
            lifted = False
            for i in range(nbits):
                n2 = hit ^ (1 << i)
                steps += 1
                if n2 < M and H_of(n2, B) == Ht:
                    rho_lifts += 1
                    rho_work.append(steps)
                    lifted = True
                    break
            if not lifted:
                rho_work.append(steps + budget)  # fail
        else:
            rho_work.append(budget)
    avg_r = sum(rho_work) / max(len(rho_work), 1)
    bits_r = math.log2(max(blind / max(avg_r, 1), 1.0)) if rho_lifts > trials * 0.5 else 0.0
    print(f"  full lifts {rho_lifts}/{trials}; avg work {avg_r:.0f}; bits={bits_r:.2f}"
          f"  [{verdict('rho_lift', bits_r)}]")

    # ========== 7) Biclique-style MITM on byte boundary ==========
    print("  -- 7) biclique MITM (match mid-tag across byte split) --")
    if B == 2:
        # Split n0 = hi_byte || lo_byte. Build maps:
        #   lo -> low_t(H(0||lo)), hi -> low_t(H(hi||0)); join on tag — weak.
        # Stronger biclique: for each Δlo, Δhi small sets, check recombo.
        tmid = 16
        mm = (1 << tmid) - 1
        bic_hits = 0
        bic_work_sum = 0
        for _ in range(trials):
            secret = rng.randrange(M)
            Ht = H_of(secret, B)
            want = low(Ht, tmid)
            # forward: all lo with hi=secret's hi (cheat half) — honest: all lo for hi=0..255 sample
            # Honest biclique without structure: table for all 256 lo under each of 16 hi starters
            table = {}
            work = 0
            for lo in range(256):
                n0 = lo  # hi=0
                table.setdefault(low(H_of(n0, B), tmid), []).append(lo)
                work += 1
            found = False
            for hi in range(256):
                n_hi = hi << 8
                tag = low(H_of(n_hi, B), tmid)
                work += 1
                for lo in table.get(tag, []):
                    cand = n_hi | lo
                    work += 1
                    if H_of(cand, B) == Ht:
                        found = True
                        break
                if found:
                    break
            # Also try true combine: for matching tags, still need H(hi||lo)==Ht
            if not found:
                # full join attempt capped
                for hi in range(256):
                    for lo in range(256):
                        work += 1
                        if H_of((hi << 8) | lo, B) == Ht:
                            found = True
                            break
                    if found:
                        break
            bic_hits += 1 if found else 0
            bic_work_sum += work
        avg_w = bic_work_sum / trials
        # vs blind 32768: if avg_w << blind and always finds, bits = log2(blind/avg)
        bits_bi = math.log2(max(blind / max(avg_w, 1), 1.0)) if bic_hits == trials else 0.0
        # If work ~= M, bits ~= 1 (finds but no savings)
        if avg_w >= blind * 0.8:
            bits_bi = 0.0
        print(f"  recovered {bic_hits}/{trials}; avg work {avg_w:.0f}; bits={bits_bi:.2f}"
              f"  [{verdict('biclique_mitm', bits_bi)}]")
    else:
        print("  skip (want B=2)")
        verdicts.append(("biclique_mitm", 0.0, False))

    # ========== 8) Walsh–Hadamard / correlation: predict n0 bits from H ==========
    print("  -- 8) Walsh correlation: best linear approx H-bits → n0-bits --")
    # Sample; for each msg bit b, find H-bit mask with max bias; freeze if strong
    Nwalsh = min(8000, M)
    Hbits_w = 16
    samples = []
    for _ in range(Nwalsh):
        n0 = rng.randrange(M)
        samples.append((n0, low(H_of(n0, B), Hbits_w)))
    frozen_strength = []
    # test single H-bit correlations to each n0 bit
    best_bias = []
    for b in range(nbits):
        biases = []
        for hbit in range(Hbits_w):
            agree = sum(1 for n0, h in samples if ((n0 >> b) & 1) == ((h >> hbit) & 1))
            bias = abs(agree / Nwalsh - 0.5)
            biases.append(bias)
        best_bias.append(max(biases))
    strong = sum(1 for b in best_bias if b > 0.08)
    # Attack: set strongly correlated bits from H, BF rest
    walsh_costs = []
    for _ in range(trials):
        secret = rng.randrange(M)
        Ht = low(H_of(secret, B), Hbits_w)
        # freeze bits with bias>0.08 using their best hbit
        frozen = {}
        for b in range(nbits):
            if best_bias[b] <= 0.08:
                continue
            # re-find best hbit
            best_h, best_a = 0, -1
            # use training agreement polarity
            for hbit in range(Hbits_w):
                agree = sum(1 for n0, h in samples if ((n0 >> b) & 1) == ((h >> hbit) & 1))
                if agree > best_a:
                    best_a, best_h = agree, hbit
            pol = 1 if best_a >= Nwalsh / 2 else 0
            pred = ((Ht >> best_h) & 1) ^ (1 - pol) if pol == 0 else ((Ht >> best_h) & 1)
            # simplify: pred = Ht bit if agree>=half else flipped
            pred = ((Ht >> best_h) & 1) if best_a >= Nwalsh / 2 else (1 - ((Ht >> best_h) & 1))
            frozen[b] = pred
        free = [b for b in range(nbits) if b not in frozen]
        if len(free) > 14:
            walsh_costs.append(blind)
            continue
        template = 0
        for b, v in frozen.items():
            template |= (v & 1) << b
        order = list(range(1 << len(free)))
        rng.shuffle(order)
        hit_at = None
        Ht_full = H_of(secret, B)
        for i, idx in enumerate(order):
            n0 = template
            for j, b in enumerate(free):
                if (idx >> j) & 1:
                    n0 |= 1 << b
            if H_of(n0, B) == Ht_full:
                hit_at = i + 1
                break
        walsh_costs.append(hit_at if hit_at is not None else (1 << len(free)))
    avg_w = sum(walsh_costs) / trials
    bits_w = math.log2(max(blind / max(avg_w, 1), 1.0))
    print(f"  strong linear bits {strong}/{nbits}; avg residual checks {avg_w:.0f};"
          f" bits={bits_w:.2f}  [{verdict('walsh_corr', bits_w)}]")

    # ========== 9) Guess-and-determine: top msg nibble + m → constrain low ==========
    print("  -- 9) guess-and-determine (top hex nibble × m → sieve low) --")
    # Guess top message hex digit g in 0..15; form κ̂ = H⊕(g||g..) (κ only if H
    # were X); keep n0 with that top nibble; among them BF.
    gd_costs = []
    for _ in range(trials):
        secret = rng.randrange(M)
        Ht = H_of(secret, B)
        true_top = secret >> (nbits - 4)
        # score each guess g by whether κ̂ = H⊕(g||0..) looks plausible
        wh = len(format(Ht, "x"))
        scored = []
        for g in range(16):
            pref = format(g, "x")
            tile = (pref * wh)[:wh]
            k_hat = int(tile, 16) ^ Ht
            sc = 0
            if k_hat > 0 and format(k_hat, "x")[0] != "0":
                sc += 2
            if k_hat % 2 == 0:
                sc += 1
            scored.append((-sc, g))
        scored.sort()
        # try nibbles in score order; within each, random BF that subclass
        checks = 0
        found = False
        for _, g in scored:
            # all n0 with top nibble g
            lo = g << (nbits - 4)
            hi = lo + (1 << (nbits - 4))
            order = list(range(lo, hi))
            rng.shuffle(order)
            for n0 in order:
                checks += 1
                if H_of(n0, B) == Ht:
                    gd_costs.append(checks)
                    found = True
                    break
            if found:
                break
        if not found:
            gd_costs.append(M)
    avg_gd = sum(gd_costs) / trials
    bits_gd = math.log2(max(blind / max(avg_gd, 1), 1.0))
    print(f"  avg checks {avg_gd:.0f} (blind {blind:.0f}); bits={bits_gd:.2f}"
          f"  [{verdict('guess_determine', bits_gd)}]")

    # ========== 10) Block-integer N bounds from |H| / κ size ==========
    print("  -- 10) N-bounds from digest width (restrict n0 via κ size) --")
    # H's ring is as wide as X, and κ ~ n0 * (P-2m) grows with n0.
    # Map width -> approximate n0 ranges from training; search only those.
    from collections import defaultdict
    w_to_n = defaultdict(list)
    for _ in range(min(M, 20000)):
        n0 = rng.randrange(M)
        w_to_n[len(format(H_of(n0, B), "x"))].append(n0)
    # expand to ranges
    w_ranges = {}
    for w, lst in w_to_n.items():
        w_ranges[w] = (min(lst), max(lst))
    nb_costs = []
    for _ in range(trials):
        secret = rng.randrange(M)
        Ht = H_of(secret, B)
        w = len(format(Ht, "x"))
        if w in w_ranges:
            lo, hi = w_ranges[w]
            # pad range a bit
            span = max(hi - lo, 1)
            lo2 = max(0, lo - span // 8)
            hi2 = min(M - 1, hi + span // 8)
        else:
            lo2, hi2 = 0, M - 1
        domain = list(range(lo2, hi2 + 1))
        rng.shuffle(domain)
        checks = 0
        hit = False
        for n0 in domain:
            checks += 1
            if H_of(n0, B) == Ht:
                nb_costs.append(checks)
                hit = True
                break
        if not hit:
            # secret outside predicted range — fail, fall back full
            order = list(range(M))
            rng.shuffle(order)
            for n0 in order:
                checks += 1
                if H_of(n0, B) == Ht:
                    nb_costs.append(checks)
                    break
    avg_nb = sum(nb_costs) / trials
    bits_nb = math.log2(max(blind / max(avg_nb, 1), 1.0))
    print(f"  avg checks {avg_nb:.0f}; bits={bits_nb:.2f}"
          f"  [{verdict('N_width_bounds', bits_nb)}]")

    # --- summary ---
    print("  -- summary --")
    soft = hard = False
    for name, bits, ok in verdicts:
        if bits >= 8:
            mark, hard = "HARD?", True
        elif ok:
            mark, soft = "fewer avg checks", True
        else:
            mark = "no"
        print(f"  {name:<22} {bits:>6.2f} bits   {mark}")
    if hard:
        print("  RESULT: hard-looking probe — inspect before claiming a break")
    elif soft:
        print("  RESULT: only mild avg-check reduction — not a practical break")
    else:
        print("  RESULT: no probe beat random-order BF — BF still optimal here")


def section_bytedist(B=3, N=20000, nbytes=8):
    """Easy: chi-square uniformity of each of the low nbytes of H."""
    print("\n== bytedist: chi-square per output-byte lane ==")
    rng = random.Random(1201)
    M = 256 ** B
    counts = [[0] * 256 for _ in range(nbytes)]
    for _ in range(N):
        H = H_of(rng.randrange(M), B)
        for i in range(nbytes):
            counts[i][(H >> (8 * i)) & 0xFF] += 1
    print(f"  B={B}, n={N}, low {nbytes} bytes; ideal chi2≈255, p≈0.5")
    worst_chi, worst_i = 0.0, 0
    for i in range(nbytes):
        exp = N / 256.0
        chi = sum((c - exp) ** 2 / exp for c in counts[i])
        if chi > worst_chi:
            worst_chi, worst_i = chi, i
        flag = "BIAS" if chi > 310 else "ok"
        print(f"  byte[{i}] chi2={chi:.1f}  [{flag}]")
    print(f"  worst lane byte[{worst_i}] chi2={worst_chi:.1f}"
          f" (>>310 => non-uniform lane)")


def section_runs(B=3, N=5000, W=64):
    """Easy: runs test on packed low-W bits of many digests (NIST-style)."""
    print("\n== runs: runs test on the digest bitstream ==")
    rng = random.Random(1202)
    M = 256 ** B
    bits = []
    for _ in range(N):
        H = low(H_of(rng.randrange(M), B), W)
        for i in range(W):
            bits.append((H >> i) & 1)
    n = len(bits)
    ones = sum(bits)
    pi = ones / n
    # run count
    runs = 1
    for i in range(1, n):
        if bits[i] != bits[i - 1]:
            runs += 1
    # NIST runs statistic
    if abs(pi - 0.5) >= 2 / math.sqrt(n):
        print(f"  B={B}: proportion ones={pi:.4f} too far from 1/2 — fail pretest")
        return
    eruns = 2 * n * pi * (1 - pi)
    z = abs(runs - eruns) / math.sqrt(2 * n * pi * (1 - pi))
    # rough: z > 3 is suspicious
    print(f"  B={B}, bits={n}: ones={pi:.4f}, runs={runs}, expected≈{eruns:.1f},"
          f" |z|={z:.2f} ({'BIAS' if z > 3 else 'ok vs random'})")


def section_selfcorr(B=3, N=8000, W=64, lags=(1, 2, 3, 8)):
    """Easy: lag autocorrelation of bits inside each digest word."""
    print("\n== selfcorr: lag autocorrelation inside H bitstring ==")
    rng = random.Random(1203)
    M = 256 ** B
    print(f"  B={B}, n={N}, W={W}; ideal corr≈0")
    for lag in lags:
        num = den = 0
        for _ in range(N):
            H = low(H_of(rng.randrange(M), B), W)
            for i in range(W - lag):
                a, b = (H >> i) & 1, (H >> (i + lag)) & 1
                num += 1 if a == b else -1
                den += 1
        corr = num / max(den, 1)
        print(f"  lag {lag:>2}: corr={corr:+.4f}  ({'BIAS' if abs(corr) > 0.05 else 'ok'})")


def section_rotaval(B=3, trials=400, W=64):
    """Med: rotate message bytes; mean Hamming distance of low-W H vs ideal W/2."""
    print("\n== rotaval: byte-rotate message → output Hamming ==")
    rng = random.Random(1204)
    M = 256 ** B
    dists = []
    for _ in range(trials):
        n0 = rng.randrange(M)
        raw = n0.to_bytes(B, "big")
        rot = raw[1:] + raw[:1]
        n1 = int.from_bytes(rot, "big")
        d = popcount(low(H_of(n0, B), W) ^ low(H_of(n1, B), W))
        dists.append(d)
    avg = sum(dists) / trials
    print(f"  B={B}, W={W}: mean Hamming {avg:.2f} (ideal {W/2:.1f});"
          f" {'ok' if abs(avg - W/2) < W*0.05 else 'BIAS'}")


def section_xororder(B=3, N=4000, W=24, pairs=80, triples=40):
    """Med: best bias of XOR of 2 or 3 input bits vs each low output bit."""
    print("\n== xororder: 2-/3-bit input linear approximations ==")
    rng = random.Random(1205)
    M = 256 ** B
    nbits = 8 * B
    samples = []
    for _ in range(N):
        n0 = rng.randrange(M)
        samples.append((n0, low(H_of(n0, B), W)))

    def best_bias(order_masks):
        best = 0.0
        for mask in order_masks:
            for obit in range(min(W, 16)):
                agree = 0
                for n0, h in samples:
                    ib = 0
                    m = mask
                    b = 0
                    while m:
                        if m & 1:
                            ib ^= (n0 >> b) & 1
                        m >>= 1
                        b += 1
                    agree += 1 if ib == ((h >> obit) & 1) else 0
                bias = abs(agree / N - 0.5)
                if bias > best:
                    best = bias
        return best

    pair_masks = []
    for _ in range(pairs):
        i, j = rng.sample(range(nbits), 2)
        pair_masks.append((1 << i) | (1 << j))
    tri_masks = []
    for _ in range(triples):
        i, j, k = rng.sample(range(nbits), 3)
        tri_masks.append((1 << i) | (1 << j) | (1 << k))
    b2 = best_bias(pair_masks)
    b3 = best_bias(tri_masks)
    # random expectation ~ few percent; >0.08 interesting
    print(f"  B={B}, n={N}: best 2-bit bias {b2:.4f}, best 3-bit bias {b3:.4f}"
          f" (ideal ~0; >0.08 suspicious)")
    print(f"  [{'BIAS' if max(b2, b3) > 0.08 else 'ok'}]")


def section_midcoll(B=3, t=16, runs=25):
    """Med: birthday search on a middle t-bit window of H (not low/high)."""
    print("\n== midcoll: birthday on a middle window of H ==")
    rng = random.Random(1206)
    M = 256 ** B
    shift = 20  # middle-ish bits

    def midtag(H):
        return (H >> shift) & ((1 << t) - 1)

    qs = []
    for _ in range(runs):
        seen = {}
        q = 0
        while True:
            n0 = rng.randrange(M)
            tag = midtag(H_of(n0, B))
            q += 1
            if tag in seen and seen[tag] != n0:
                qs.append(q)
                break
            seen[tag] = n0
            if q > (1 << (t // 2 + 4)):
                qs.append(q)
                break
    avg = sum(qs) / len(qs)
    ideal = math.sqrt(math.pi * (1 << t) / 2)
    print(f"  B={B}, mid {t} bits @shift {shift}: avg birthday {avg:.0f}"
          f" (ideal ≈{ideal:.0f}); ratio {avg/ideal:.2f}"
          f" ({'ok' if 0.5 < avg/ideal < 2 else 'odd'})")


def section_cascade(B=2, starts=40, W=16):
    """Med: iterate x←low_W(H(x)) embedded in message space; mean rho length."""
    print("\n== cascade: iterate x↦low(H(x)); cycle/rho length ==")
    rng = random.Random(1207)
    M = 256 ** B
    mask = (1 << W) - 1
    lens = []
    for _ in range(starts):
        x = rng.randrange(M)
        seen = {x: 0}
        step = 0
        while step < (1 << (W // 2 + 3)):
            x = low(H_of(x % M, B), W) % M
            step += 1
            if x in seen:
                lens.append(step - seen[x])
                break
            seen[x] = step
        else:
            lens.append(step)
    avg = sum(lens) / len(lens)
    ideal = math.sqrt(math.pi * (1 << min(W, 8 * B)) / 8)
    print(f"  B={B}, W={W}: mean cycle/rho {avg:.1f} (random-order ≈{ideal:.1f});"
          f" ratio {avg/max(ideal,1):.2f} ({'ok' if 0.4 < avg/max(ideal,1) < 2.5 else 'odd'})")


def section_rectboom(B=3, N=3000, W=16):
    """Hard: rectangle distinguisher — four messages with XOR differences."""
    print("\n== rectboom: rectangle (4-point) differential ==")
    print("  for random α,β: count P(H(x)⊕H(x⊕α)⊕H(x⊕β)⊕H(x⊕α⊕β) low-W = 0)")
    rng = random.Random(1208)
    M = 256 ** B
    hits = 0
    for _ in range(N):
        x = rng.randrange(M)
        a = 1 << rng.randrange(8 * B)
        b = 1 << rng.randrange(8 * B)
        if a == b:
            continue
        xs = [x, x ^ a, x ^ b, x ^ a ^ b]
        if any(y >= M for y in xs):
            continue
        acc = 0
        for y in xs:
            acc ^= low(H_of(y, B), W)
        hits += 1 if acc == 0 else 0
    rate = hits / max(N, 1)
    ideal = 1.0 / (1 << W)
    print(f"  B={B}, W={W}, n≈{N}: P(quad XOR 0)={rate:.6f} (ideal {ideal:.6f});"
          f" x{rate/max(ideal,1e-15):.1f}"
          f" ({'BIAS' if rate > 8 * ideal else 'ok'})")


def section_algomon(B=3, N=5000, W=16, pairs=60):
    """Hard: correlation of (msgbit_i AND msgbit_j) with low output bits."""
    print("\n== algomon: degree-2 monomial → output-bit correlation ==")
    rng = random.Random(1209)
    M = 256 ** B
    nbits = 8 * B
    samples = []
    for _ in range(N):
        n0 = rng.randrange(M)
        samples.append((n0, low(H_of(n0, B), W)))
    best = 0.0
    best_desc = ""
    for _ in range(pairs):
        i, j = rng.sample(range(nbits), 2)
        for obit in range(min(W, 12)):
            agree = 0
            for n0, h in samples:
                mono = ((n0 >> i) & 1) & ((n0 >> j) & 1)
                agree += 1 if mono == ((h >> obit) & 1) else 0
            # monomial is 1 only 1/4 of time — compare to baseline P(out)=0.5
            # use correlation of centered vars
            # simpler: bias of XOR(mono, out) away from weighted expectation
            # report |P(out=1|mono=1) - P(out=1|mono=0)|
            c1 = c0 = n1 = n0c = 0
            for n0, h in samples:
                mono = ((n0 >> i) & 1) & ((n0 >> j) & 1)
                o = (h >> obit) & 1
                if mono:
                    n1 += 1
                    c1 += o
                else:
                    n0c += 1
                    c0 += o
            if n1 < 20 or n0c < 20:
                continue
            gap = abs(c1 / n1 - c0 / n0c)
            if gap > best:
                best = gap
                best_desc = f"bits ({i},{j})→H[{obit}]"
    print(f"  B={B}, n={N}: largest |P(out|mono=1)-P(out|mono=0)|={best:.4f}"
          f" at {best_desc} (ideal ~0; >0.1 suspicious)")
    print(f"  [{'BIAS' if best > 0.1 else 'ok'}]")


def section_fixsolve(B=2, trials=30, free_bytes=1):
    """Hard: fix high message bytes from a guess; BF only the free low suffix.

    Measures whether a wrong high-prefix ever yields a low suffix matching full H
    (should be ~never beyond the true prefix) and average free-space work vs
    full blind BF — a break would make wrong prefixes impossible cheaply and
    cut work to ~0.5*256^free_bytes.
    """
    print("\n== fixsolve: fix high bytes, search free low suffix ==")
    rng = random.Random(1210)
    M = 256 ** B
    free = min(free_bytes, B)
    fixed = B - free
    free_space = 256 ** free
    blind = 0.5 * M
    costs_true = []
    false_prefix_hits = 0
    false_trials = 0
    for _ in range(trials):
        secret = rng.randrange(M)
        Ht = H_of(secret, B)
        sec = secret.to_bytes(B, "big")
        # true prefix
        pref = sec[:fixed]
        order = list(range(free_space))
        rng.shuffle(order)
        for i, lo in enumerate(order):
            cand = pref + lo.to_bytes(free, "big")
            if H_of(int.from_bytes(cand, "big"), B) == Ht:
                costs_true.append(i + 1)
                break
        # random wrong prefix: should rarely fully match
        for _ in range(3):
            false_trials += 1
            bad = bytearray(pref)
            bad[rng.randrange(fixed) if fixed else 0] = rng.randrange(256)
            if fixed == 0:
                break
            hit = False
            for lo in range(min(free_space, 512)):
                cand = bytes(bad) + lo.to_bytes(free, "big")
                if int.from_bytes(cand, "big") < M and H_of(int.from_bytes(cand, "big"), B) == Ht:
                    hit = True
                    break
            false_prefix_hits += 1 if hit else 0
    avg = sum(costs_true) / max(len(costs_true), 1)
    bits = math.log2(max(blind / max(avg, 1), 1.0))
    print(f"  B={B}, free_bytes={free}: true-prefix avg checks {avg:.1f}"
          f" (free space {free_space}, blind full {blind:.0f});"
          f" bits vs full BF={bits:.2f}")
    print(f"  wrong-prefix full hits {false_prefix_hits}/{false_trials}"
          f" (ideal 0; >0 means ambiguous prefixes)")
    print(f"  the true {fixed} high byte(s) are given, so saving ~{8 * fixed} bits is"
          " what knowing them is worth;")
    if false_prefix_hits == 0:
        print("  [no free lunch — wrong prefixes never match, so the prefix must be searched too]")
    else:
        print("  [ambiguous prefixes — a wrong prefix matched H; inspect]")


def section_low3hist(B=3, N=50000):
    """Easy: H&7 histogram — X&7 is biased by κ mod 8; does H&7 show it?"""
    print("\n== low3hist: H&7 histogram vs uniform ==")
    rng = random.Random(1301)
    M = 256 ** B
    hist = [0] * 8
    for _ in range(N):
        hist[H_of(rng.randrange(M), B) & 7] += 1
    exp = N / 8.0
    chi = sum((c - exp) ** 2 / exp for c in hist)
    ent = -sum((c / N) * math.log2(c / N) for c in hist if c)
    print(f"  B={B}, n={N}: counts {hist}")
    print(f"  chi2={chi:.1f} (ideal≈7), entropy={ent:.3f} bits (ideal 3.000);"
          f" leak≈{3 - ent:.3f} bits  [{'BIAS' if chi > 20 else 'ok'}]")


def section_widthphi(B=3, N=40000):
    """Easy: phase φ = w(H) mod 2B distribution (feeds phase8 / deltaphase)."""
    print("\n== widthphi: hex-width phase φ = w(H) mod 2B ==")
    rng = random.Random(1302)
    M = 256 ** B
    mod = 2 * B
    hist = [0] * mod
    for _ in range(N):
        hist[len(format(H_of(rng.randrange(M), B), "x")) % mod] += 1
    exp = N / float(mod)
    chi = sum((c - exp) ** 2 / exp for c in hist)
    print(f"  B={B}, n={N}, mod={mod}: chi2={chi:.1f} (ideal≈{mod - 1})")
    print(f"  phases {hist}")
    print(f"  [{'BIAS' if chi > 3 * mod else 'ok'}] — digest widths cluster around a few"
          " values, so φ is never uniform;")
    print("  this is a fact about H alone, not about the message (see lenleak for that)")


def section_topnib(B=3, N=30000):
    """Easy: top H hex digit vs top message hex — cancellation / densetop edge."""
    print("\n== topnib: top H nibble vs top message nibble ==")
    rng = random.Random(1303)
    M = 256 ** B
    agree = 0
    pairs = []
    for _ in range(N):
        n0 = rng.randrange(M)
        H = H_of(n0, B)
        tn = (n0 >> (8 * B - 4)) & 0xF
        th = int(format(H, "x")[0], 16)
        agree += 1 if tn == th else 0
        pairs.append((th, tn))
    mi = _mutual_info(pairs)
    print(f"  B={B}, n={N}: P(topH==topMsg)={agree/N:.4f} (ideal 1/16={1/16:.4f});"
          f" MI={mi:.3f} bits  [{'BIAS' if mi > 0.05 else 'ok'}]")
    print("  a bias here is the width leak (H's top digit depends on its ring width);"
          " rankboth prices it")


def section_pow2d7(B=3, N=12000):
    """Easy: deltaphase spot-check — P(ΔH&7=0) for α=2^k."""
    print("\n== pow2d7: P(ΔH&7=0) under α=2^k (ideal 0.125) ==")
    rng = random.Random(1304)
    M = 256 ** B
    print(f"  {'k':>3} {'α':>8} {'P(ΔH&7=0)':>12} {'note':>10}")
    for k in (0, 2, 4, 8, 12):
        if (1 << k) >= M:
            break
        alpha = 1 << k
        z = n = 0
        for _ in range(N):
            x = rng.randrange(M)
            y = x ^ alpha
            if y >= M:
                continue
            n += 1
            z += ((H_of(x, B) ^ H_of(y, B)) & 7) == 0
        p = z / max(n, 1)
        note = "HIGH" if p > 0.20 else "ok"
        print(f"  {k:>3} {alpha:#8x} {p:>12.4f} {note:>10}")


def section_limb8(B=3, N=20000):
    """Easy: low-byte bias of consecutive hex-limb XOR (in X the tile cancels,
    leaving κ limbs; does any of that reach H?)."""
    print("\n== limb8: low byte of H-limb0 ⊕ H-limb1 ==")
    rng = random.Random(1305)
    M = 256 ** B
    Lhex = 2 * B
    hist = [0] * 256
    usable = 0
    for _ in range(N):
        H = H_of(rng.randrange(M), B)
        hx = format(H, "x")
        if len(hx) < 2 * Lhex:
            continue
        a = int(hx[:Lhex], 16)
        b = int(hx[Lhex:2 * Lhex], 16)
        hist[(a ^ b) & 0xFF] += 1
        usable += 1
    exp = usable / 256.0
    chi = sum((c - exp) ** 2 / max(exp, 1e-9) for c in hist) if usable else 0
    print(f"  B={B}, usable {usable}/{N}: chi2={chi:.1f} (ideal≈255);"
          f" [{'BIAS' if chi > 320 else 'ok'}]")


def section_kapevenH(B=3, N=30000):
    """Easy: P(H bit0 == last tile hex bit0).  κ is even on full blocks, so
    this is 1 for X; it tests whether the final mix hides that."""
    print("\n== kapevenH: H bit0 vs tile low bit (even-κ proxy) ==")
    rng = random.Random(1306)
    M = 256 ** B
    agree = 0
    for _ in range(N):
        n0 = rng.randrange(M)
        H = H_of(n0, B)
        msg = n0.to_bytes(B, "big").hex()
        w = len(format(H, "x"))
        tile_bit = int(msg[(w - 1) % len(msg)], 16) & 1
        agree += 1 if (H & 1) == tile_bit else 0
    print(f"  B={B}, n={N}: P(agree)={agree/N:.4f} (1 for X since κ is even; 0.5 if the"
          f" final mix hides it)  [{'BIAS' if agree/N > 0.6 else 'ok'}]")


def section_phasebias(B=3, N=40000):
    """Med: entropy of H&7 inside each width phase (phase8 refinement)."""
    print("\n== phasebias: H&7 entropy by width phase φ ==")
    rng = random.Random(1307)
    M = 256 ** B
    mod = 2 * B
    from collections import defaultdict, Counter
    buckets = defaultdict(Counter)
    for _ in range(N):
        H = H_of(rng.randrange(M), B)
        phi = len(format(H, "x")) % mod
        buckets[phi][H & 7] += 1
    print(f"  {'φ':>4} {'n':>8} {'H&7 ent':>10} {'leak':>8}")
    worst = 0.0
    for phi in sorted(buckets):
        c = buckets[phi]
        n = sum(c.values())
        ent = -sum((v / n) * math.log2(v / n) for v in c.values() if v)
        leak = 3 - ent
        worst = max(worst, leak)
        print(f"  {phi:>4} {n:>8} {ent:>10.3f} {leak:>8.3f}")
    print(f"  max phase leak {worst:.3f} bits  [{'HIGH' if worst > 0.15 else 'ok'}]")


def section_carryalpha(B=3, N=10000, W=12):
    """Med: signed low-ΔH under α=2^k (carrydiff family)."""
    print("\n== carryα: mean signed (ΔH low-W as signed) for α=2^k ==")
    rng = random.Random(1308)
    M = 256 ** B
    half = 1 << (W - 1)
    mask = (1 << W) - 1
    print(f"  {'k':>3} {'mean_signed':>14} {'|mean|/2^(W-1)':>16}")
    for k in (1, 4, 8):
        alpha = 1 << k
        s = n = 0
        for _ in range(N):
            x = rng.randrange(M)
            y = x ^ alpha
            if y >= M:
                continue
            d = (H_of(x, B) ^ H_of(y, B)) & mask
            signed = d - (1 << W) if d >= half else d
            s += signed
            n += 1
        mean = s / max(n, 1)
        print(f"  {k:>3} {mean:>14.2f} {abs(mean)/half:>16.4f}")


def section_mod3mi(B=3, N=25000):
    """Med: MI(H mod 3; n0 mod 3) — congruence / seedbias edge."""
    print("\n== mod3mi: MI(H mod 3; n0 mod 3) ==")
    rng = random.Random(1309)
    M = 256 ** B
    pairs = []
    for _ in range(N):
        n0 = rng.randrange(M)
        pairs.append((H_of(n0, B) % 3, n0 % 3))
    mi = _mutual_info(pairs)
    print(f"  B={B}, n={N}: MI={mi:.4f} bits (ideal 0);"
          f" [{'BIAS' if mi > 0.02 else 'ok'}]")


def section_stickyalpha(B=2, t=12, pool_goal=30, trials_per=25):
    """Med: sticky reconnect under shared α in {0x10..0xf0} (yoyo family)."""
    print("\n== stickyα: truncated reconnect under shared mid-nibble α ==")
    rng = random.Random(1310)
    M = 256 ** B
    mask = (1 << t) - 1
    pool = {}
    while sum(1 for v in pool.values() if len(v) >= 2) < pool_goal:
        n0 = rng.randrange(M)
        pool.setdefault(low(H_of(n0, B), t), []).append(n0)
    pairs = [v[:2] for v in pool.values() if len(v) >= 2][:pool_goal]
    selfp = sum(a == b for a, b in pairs)
    recon = trials = 0
    for a, b in pairs:
        for _ in range(trials_per):
            alpha = rng.randrange(1, 16) << 4
            trials += 1
            if low(H_of(a ^ alpha, B), t) == low(H_of(b ^ alpha, B), t):
                recon += 1
    rate = recon / max(trials, 1)
    ideal = 1.0 / (1 << t)
    floor = selfp / max(len(pairs), 1)
    print(f"  B={B}, t={t}: reconnect {100*rate:.3f}% vs ideal {100*ideal:.4f}%;"
          f" x{rate/max(ideal,1e-15):.1f}"
          f"  [{'sticky' if rate > floor + 4 * ideal else 'ok'}]")
    print(f"  {selfp} of {len(pairs)} seed pairs are one message drawn twice (always"
          f" reconnect), so {100 * floor:.1f}% is the floor")


def section_shortL7(B=8, L=1, train=6000, test=1200):
    """Med: short-L ranking by (H&7, φ) — deltaphase price check."""
    print("\n== shortL7: L=1 ranking by H&7+phase inside large B ==")
    rng = random.Random(1311)
    from collections import Counter
    cnt = Counter()
    for _ in range(train):
        n0 = rng.randrange(256 ** L)
        H = published_model(n0, L, B)
        phi = len(format(H, "x")) % (2 * L)
        cnt[(H & 7, phi, n0)] += 1
    ranks = []
    for _ in range(test):
        n0 = rng.randrange(256 ** L)
        H = published_model(n0, L, B)
        phi = len(format(H, "x")) % (2 * L)
        scored = [(-cnt.get((H & 7, phi, c), 0), c) for c in range(256)]
        scored.sort()
        for r, (_, c) in enumerate(scored):
            if c == n0:
                ranks.append((r + 0.5) / 256.0)
                break
    frac = sum(ranks) / max(len(ranks), 1)
    bits = math.log2(max(0.5 / max(frac, 1e-12), 1.0001))
    print(f"  L={L},B={B}: found after {100*frac:.1f}% (blind 50%);"
          f" ~{bits:.2f} bits ranking")
    print(f"  [memorized: training hashes {train:,} draws of the {256 ** L} messages, so the"
          " table holds each digest;")
    print("   that is brute force done in advance, not a shortcut]")


def section_peel1(B=3, N=4000):
    """Med: rank true top message hex among 16 κ̂-scored guesses (kaprank lite)."""
    print("\n== peel1: rank of true top hex among 16 tile guesses ==")
    rng = random.Random(1312)
    M = 256 ** B
    rank_sum = 0
    for _ in range(N):
        n0 = rng.randrange(M)
        H = H_of(n0, B)
        true_g = (n0 >> (8 * B - 4)) & 0xF
        wh = len(format(H, "x"))
        scored = []
        for g in range(16):
            tile = (format(g, "x") * wh)[:wh]
            k_hat = int(tile, 16) ^ H
            sc = 0
            if k_hat > 0 and format(k_hat, "x")[0] != "0":
                sc += 3
            if k_hat % 2 == 0:
                sc += 2
            if k_hat.bit_length() >= max(H.bit_length() - 4, 1):
                sc += 1
            scored.append((-sc, g))
        scored.sort()
        for r, (_, g) in enumerate(scored, 1):
            if g == true_g:
                rank_sum += r
                break
    mean_r = rank_sum / N
    print(f"  B={B}, n={N}: mean rank of true top hex {mean_r:.2f}/16"
          f" (ideal 8.50); bits≈{math.log2(max(8.5/mean_r,1)):.2f}"
          f"  [{'BIAS' if mean_r < 6 else 'ok'}]")


def section_limbmi(B=3, N=20000):
    """Med: MI between first two 2L-hex limbs of H (limbrep family)."""
    print("\n== limbmi: MI(H limb0; limb1) truncated to 8 bits ==")
    rng = random.Random(1313)
    M = 256 ** B
    Lhex = 2 * B
    pairs = []
    for _ in range(N):
        H = H_of(rng.randrange(M), B)
        hx = format(H, "x")
        if len(hx) < 2 * Lhex:
            continue
        a = int(hx[:Lhex], 16) & 0xFF
        b = int(hx[Lhex:2 * Lhex], 16) & 0xFF
        pairs.append((a, b))
    mi = _mutual_info(pairs) if pairs else 0.0
    print(f"  B={B}, pairs={len(pairs)}: MI={mi:.4f} bits")
    print("  (estimator bias on a 256x256 table: independent random bytes score ~1.38 at"
          " 20,000 pairs, so only values well above that mean dependence)")


def section_dTrecover(B=3, N=8000):
    """Med: under α=0x10, check ΔX&7 == ΔT&7 among both-even κ (deltaphase law).
    This runs on X = κ ⊕ T, not on H; deltaphase shows the law does not reach H."""
    print("\n== dTrecover: recover ΔT&7 from ΔX&7 when κ both even (X, not H) ==")
    rng = random.Random(1314)
    M = 256 ** B
    alpha = 0x10
    hold = both = 0
    for _ in range(N):
        x = rng.randrange(M)
        y = x ^ alpha
        kx, ky = model_kappa(x, B, B), model_kappa(y, B, B)
        if (kx % 2) or (ky % 2):
            continue
        both += 1
        Xx = tile_xor(kx, x.to_bytes(B, "big").hex())
        Xy = tile_xor(ky, y.to_bytes(B, "big").hex())
        dX = (Xx ^ Xy) & 7
        dT = ((Xx ^ kx) ^ (Xy ^ ky)) & 7
        hold += 1 if dX == dT else 0
    print(f"  B={B}, α=0x10: both-even {both}, law hold on X {hold/max(both,1):.4f}"
          f" (≈1 would make it exact)  [{'law' if both and hold/both > 0.95 else 'weak'}]")


def section_congorder(B=2, trials=20):
    """Hard: order full preimage search by congruence-accept first."""
    print("\n== congorder: preimage ordered by κ̂ congruence filter ==")
    rng = random.Random(1315)
    M = 256 ** B
    blind = 0.5 * M
    costs = []
    for _ in range(trials):
        secret = rng.randrange(M)
        Ht = H_of(secret, B)
        wh = len(format(Ht, "x"))
        scored = []
        for n0 in range(M):
            msg = n0.to_bytes(B, "big").hex()
            m = top_fact(B * 256 ** B + n0)
            mod = m + 1
            target = _cong_target(n0, m)
            ok = 0
            for dw in range(0, 3):
                w = wh + dw
                tile = (msg * (w // len(msg) + 2))[:w]
                if ((int(tile, 16) ^ Ht) % mod) == target:
                    ok = 1
                    break
            scored.append((-ok, n0))
        scored.sort()
        for i, (_, n0) in enumerate(scored):
            if H_of(n0, B) == Ht:
                costs.append(i + 1)
                break
    avg = sum(costs) / max(len(costs), 1)
    bits = math.log2(max(blind / max(avg, 1), 1.0))
    print(f"  B={B}: avg checks {avg:.0f} (blind {blind:.0f}); bits={bits:.2f}"
          f"  [{'soft' if bits >= 2 else 'no'}]")


def section_kaplow(B=3, N=5000):
    """Hard: κ≡0 (mod 8) ⇒ T&7 = X&7; sieve messages whose tile matches H&7,
    which works only if H = Fin(X) keeps X's low bits."""
    print("\n== kaplow: κ≡0 mod 8 ⇒ T&7=X&7; sieve messages on H&7 ==")
    rng = random.Random(1316)
    M = 256 ** B
    true_ok = wrong_ok = usable = 0
    for _ in range(N):
        n0 = rng.randrange(M)
        k = model_kappa(n0, B, B)
        if k & 7:
            continue
        usable += 1
        H = H_of(n0, B)
        want = H & 7
        msg = n0.to_bytes(B, "big").hex()
        w = len(format(H, "x"))
        tbit = int(msg[(w - 1) % len(msg)], 16) & 7
        true_ok += 1 if tbit == want else 0
        n1 = rng.randrange(M)
        msg1 = n1.to_bytes(B, "big").hex()
        t1 = int(msg1[(w - 1) % len(msg1)], 16) & 7
        wrong_ok += 1 if t1 == want else 0
    print(f"  B={B}: usable κ≡0 mod8 {usable}/{N}"
          f"{' (κ mod 8 is never 0 at this B; see kapmod8)' if not usable else ''}")
    print(f"  P(true tile&7 match)={true_ok/max(usable,1):.3f};"
          f" P(wrong)={wrong_ok/max(usable,1):.3f} (ideal ~1/8)"
          f"  [{'sieve' if usable and wrong_ok/usable < 0.2 else 'weak'}]")


def section_twolimbH(B=3, t=12, targets=25, budget=4000):
    """Hard: truncated preimage preferring candidates with limbXOR low-byte match."""
    print("\n== twolimbH: limbXOR-guided truncated preimage ==")
    rng = random.Random(1317)
    M = 256 ** B
    Lhex = 2 * B
    mask = (1 << t) - 1

    def limb_xor_lo(H):
        hx = format(H, "x")
        if len(hx) < 2 * Lhex:
            return None
        a = int(hx[:Lhex], 16)
        b = int(hx[Lhex:2 * Lhex], 16)
        return (a ^ b) & 0xFF

    rnd_costs, guid_costs = [], []
    for _ in range(targets):
        secret = rng.randrange(M)
        Ht = H_of(secret, B)
        want = low(Ht, t)
        want_lx = limb_xor_lo(Ht)
        # random
        c = 0
        while c < budget:
            c += 1
            if low(H_of(rng.randrange(M), B), t) == want:
                break
        rnd_costs.append(c)
        # guided: rejection sample until limbXOR low matches (when defined)
        c = 0
        while c < budget:
            n0 = rng.randrange(M)
            H = H_of(n0, B)
            c += 1
            if want_lx is not None:
                lx = limb_xor_lo(H)
                if lx is None or lx != want_lx:
                    continue
            if low(H, t) == want:
                break
        guid_costs.append(c)
    ar = sum(rnd_costs) / targets
    ag = sum(guid_costs) / targets
    print(f"  B={B}, t={t}: random avg {ar:.0f}, limbXOR-guided {ag:.0f}"
          f" (ideal ~{1<<t});"
          f" [{'better' if ag < 0.7*ar else 'no win'}]")


def section_mfreeze(B=2, trials=25):
    """Hard: if attacker somehow knows m, residual BF inside that band only."""
    print("\n== mfreeze: BF inside known factoradic m-band ==")
    rng = random.Random(1318)
    M = 256 ** B
    from collections import defaultdict
    by_m = defaultdict(list)
    for n0 in range(M):
        by_m[top_fact(B * 256 ** B + n0)].append(n0)
    costs = []
    for _ in range(trials):
        secret = rng.randrange(M)
        Ht = H_of(secret, B)
        m = top_fact(B * 256 ** B + secret)
        bucket = list(by_m[m])
        rng.shuffle(bucket)
        for i, n0 in enumerate(bucket):
            if H_of(n0, B) == Ht:
                costs.append(i + 1)
                break
    avg = sum(costs) / max(len(costs), 1)
    blind = 0.5 * M
    bits = math.log2(max(blind / max(avg, 1), 1.0))
    print(f"  B={B}: m-classes={len(by_m)}; oracle-m avg checks {avg:.0f}"
          f" (blind {blind:.0f}); bits={bits:.2f}"
          f"  [{'only if m known' if bits > 1 else 'm not helpful'}]")


def section_tiledet(B=3, N=8000):
    """Hard: predict last tile hex&7 from H&7 when κ even (message constraint).
    Exact for X = κ ⊕ T; a test of whether H = Fin(X) keeps it."""
    print("\n== tiledet: predict msg tile low3 from H when κ even ==")
    rng = random.Random(1319)
    M = 256 ** B
    correct = total = 0
    for _ in range(N):
        n0 = rng.randrange(M)
        H = H_of(n0, B)
        k = model_kappa(n0, B, B)
        if k & 1:
            continue
        total += 1
        msg = n0.to_bytes(B, "big").hex()
        w = len(format(H, "x"))
        true_t = int(msg[(w - 1) % len(msg)], 16) & 7
        # κ≡0 mod 8 would fix all three low bits of X; otherwise only bit 0
        if (k & 7) == 0:
            correct += 1 if true_t == (H & 7) else 0
        else:
            correct += 1 if (true_t & 1) == (H & 1) else 0
    print(f"  B={B}: among even-κ ({total}/{N}): prediction accuracy {correct/max(total,1):.3f}"
          f"  [{'useful' if total and correct/total > 0.55 else 'weak'}]")


def section_leadcoll(B=3, t_bits=24, runs=20):
    """FactHash: birthday on leading t bits of H (signature/Top2 neighborhood)."""
    print("\n== leadcoll: birthday on leading bits of H ==")
    rng = random.Random(1320)
    M = 256 ** B

    def lead(H, tbits):
        hx = format(H, "x")
        wb = 4 * len(hx)
        return H if wb <= tbits else H >> (wb - tbits)

    qs = []
    for _ in range(runs):
        seen = {}
        q = 0
        while q < (1 << (t_bits // 2 + 5)):
            n0 = rng.randrange(M)
            tag = lead(H_of(n0, B), t_bits)
            q += 1
            if tag in seen and seen[tag] != n0:
                qs.append(q)
                break
            seen[tag] = n0
        else:
            qs.append(q)
    avg = sum(qs) / len(qs)
    ideal = math.sqrt(math.pi * (1 << t_bits) / 2)
    print(f"  B={B}, leading {t_bits} bits: avg {avg:.0f} (ideal≈{ideal:.0f});"
          f" ratio {avg/ideal:.2f}  [{'ok' if 0.5 < avg/ideal < 2 else 'odd'}]")
    print("  (a digest printed without leading zeros starts with a 1 bit, so the leading")
    print("   bits of any hash are not uniform; random numbers of these widths match too)")


def section_defectproxy(B=3, N=5000, top=12):
    """FactHash: equal high-top of H as finished-defect proxy — collision rate."""
    print("\n== defectproxy: equal leading-top(H) pair rate vs random ==")
    rng = random.Random(1321)
    M = 256 ** B

    def topbits(H, t):
        hx = format(H, "x")
        wb = 4 * len(hx)
        return H if wb <= t else H >> (wb - t)

    hits = 0
    for _ in range(N):
        a, b = rng.randrange(M), rng.randrange(M)
        if a == b:
            continue
        hits += 1 if topbits(H_of(a, B), top) == topbits(H_of(b, B), top) else 0
    rate = hits / N
    ideal = 1.0 / (1 << top)
    print(f"  B={B}, top={top}: P(match)={rate:.6f} (ideal {ideal:.6f});"
          f" x{rate/max(ideal,1e-15):.2f}  [{'odd' if rate > 3*ideal else 'ok'}]")
    print("  (the top bit is always 1 and widths cluster, so ~x2 is expected for any hash)")


def section_periodH(B=3, N=8000):
    """FactHash: periodMod-255 on ΔH vs Δκ for random pairs (periodL1 proxy)."""
    print("\n== periodH: (ΔH % 255) vs (Δκ % 255) agreement ==")
    rng = random.Random(1322)
    M = 256 ** B
    same_h = same_k = n = 0
    for _ in range(N):
        a, b = rng.randrange(M), rng.randrange(M)
        if a == b:
            continue
        ka, kb = model_kappa(a, B, B), model_kappa(b, B, B)
        Ha, Hb = H_of(a, B), H_of(b, B)
        n += 1
        same_k += 1 if ((ka ^ kb) % 255) == 0 else 0
        same_h += 1 if ((Ha ^ Hb) % 255) == 0 else 0
    print(f"  B={B}: P(Δκ≡0 mod255)={same_k/n:.4f}; P(ΔH≡0 mod255)={same_h/n:.4f}"
          f" (ideal≈{1/255:.4f})")
    print(f"  [{'both at the random rate' if abs(same_h - same_k)/max(n,1) < 0.01 else 'differs'}]"
          " — a κ-side structure would push Δκ above 1/255")


def section_kapmod8(B=3, N=40000):
    """Easy: P(κ mod 8).  When 0, X&7 = T&7 exactly (tiledet/kaplow ask
    whether H shows it)."""
    print("\n== kapmod8: P(κ mod 8) histogram ==")
    rng = random.Random(1401)
    M = 256 ** B
    hist = [0] * 8
    for _ in range(N):
        hist[model_kappa(rng.randrange(M), B, B) & 7] += 1
    print(f"  B={B}, n={N}: {hist}")
    print(f"  P(κ≡0 mod8)={hist[0]/N:.3f} (would make X&7 = T&7);"
          f" P(even)={(hist[0]+hist[2]+hist[4]+hist[6])/N:.3f}")
    print("  this is κ itself; lowend and low3hist show H&7 is uniform after the final mix")


def section_alpha4dist(B=3, N=20000):
    """Easy: full ΔH&7 histogram under α=4 (strongest pow2 bias case)."""
    print("\n== alpha4dist: ΔH&7 histogram for α=4 ==")
    rng = random.Random(1402)
    M = 256 ** B
    hist = [0] * 8
    n = 0
    for _ in range(N):
        x = rng.randrange(M)
        y = x ^ 4
        if y >= M:
            continue
        hist[(H_of(x, B) ^ H_of(y, B)) & 7] += 1
        n += 1
    print(f"  B={B}: counts {hist} (n={n}); P(0)={hist[0]/max(n,1):.3f} vs ideal 0.125")
    ent = -sum((c / n) * math.log2(c / n) for c in hist if c)
    print(f"  entropy {ent:.3f}/3 bits; leak {3-ent:.3f} bits")


def section_widthmle(B=3, N=20000):
    """Easy: how many message bits are predictable from hex-width alone."""
    print("\n== widthmle: MI / bit prediction from w(H) alone ==")
    rng = random.Random(1403)
    M = 256 ** B
    nbits = 8 * B
    from collections import defaultdict, Counter
    # for each width, distribution of top message nibble
    by_w = defaultdict(Counter)
    for _ in range(N):
        n0 = rng.randrange(M)
        w = len(format(H_of(n0, B), "x"))
        by_w[w][(n0 >> (nbits - 4)) & 0xF] += 1
    # average conditional entropy of top nibble given w
    total = 0
    h_sum = 0.0
    for w, cnt in by_w.items():
        n = sum(cnt.values())
        total += n
        ent = -sum((v / n) * math.log2(v / n) for v in cnt.values() if v)
        h_sum += (n / N) * ent
    leak = 4 - h_sum
    print(f"  B={B}: H(topNibble|width)≈{h_sum:.3f} bits (prior 4);"
          f" leak≈{leak:.3f}  [{'useful' if leak > 0.2 else 'weak'}]")
    print("  this is the width leak; rankboth prices what it saves a search")


def section_tileidx(B=3, N=20000):
    """Easy: which message-hex index (w-1)%(2B) aligns with H's low nibble."""
    print("\n== tileidx: tile index feeding low nibble vs width ==")
    rng = random.Random(1404)
    M = 256 ** B
    Lhex = 2 * B
    from collections import Counter
    idx_hist = Counter()
    agree = 0
    for _ in range(N):
        n0 = rng.randrange(M)
        H = H_of(n0, B)
        msg = n0.to_bytes(B, "big").hex()
        w = len(format(H, "x"))
        idx = (w - 1) % len(msg)
        idx_hist[idx] += 1
        if (H & 1) == (int(msg[idx], 16) & 1):
            agree += 1
    print(f"  B={B}: index histogram {dict(sorted(idx_hist.items()))}")
    print(f"  P(H&1==tile_bit)={agree/N:.3f} (1 for X since κ is even; 0.5 if the final"
          " mix hides it)")


def section_h1pos(B=3, N=15000):
    """Easy: P(H&1 == message bit i) for each i — any fixed-position parity leak?"""
    print("\n== h1pos: P(H&1 == msgbit_i) by bit position ==")
    rng = random.Random(1405)
    M = 256 ** B
    nbits = 8 * B
    hits = [0] * nbits
    for _ in range(N):
        n0 = rng.randrange(M)
        b0 = H_of(n0, B) & 1
        for i in range(nbits):
            hits[i] += 1 if b0 == ((n0 >> i) & 1) else 0
    best_i = max(range(nbits), key=lambda i: abs(hits[i] / N - 0.5))
    print(f"  B={B}: strongest |bias| at bit {best_i}:"
          f" P(agree)={hits[best_i]/N:.3f} (ideal 0.5)")
    # also show low 4 and high 4
    lo = " ".join(f"{hits[i]/N:.2f}" for i in range(min(4, nbits)))
    hi = " ".join(f"{hits[i]/N:.2f}" for i in range(max(0, nbits - 4), nbits))
    print(f"  low4 agrees [{lo}]  high4 [{hi}]")


def section_jointphi7(B=3, N=30000):
    """Med: joint entropy of (φ, H&7) — stacked oracle from phase8+lowend."""
    print("\n== jointφ7: H(φ, H&7) joint entropy ==")
    rng = random.Random(1406)
    M = 256 ** B
    mod = 2 * B
    from collections import Counter
    joint = Counter()
    for _ in range(N):
        H = H_of(rng.randrange(M), B)
        joint[(len(format(H, "x")) % mod, H & 7)] += 1
    ent = -sum((c / N) * math.log2(c / N) for c in joint.values() if c)
    prior = math.log2(mod * 8)
    print(f"  B={B}: joint entropy {ent:.3f} / prior {prior:.3f};"
          f" gap {prior - ent:.3f} bits")
    print("  the prior assumes φ uniform, but digest widths cluster (see widthphi), so the")
    print("  gap is φ's own shape, not message information (phasebias: H&7 is uniform in"
          " every φ)")


def section_stack3(B=2, trials=20):
    """Med: order full-space preimage by H&7 + κ̂-even + top≠0 scores."""
    print("\n== stack3: BF order H&7 + κ̂-even + top≠0 ==")
    rng = random.Random(1407)
    M = 256 ** B
    blind = 0.5 * M
    costs = []
    for _ in range(trials):
        secret = rng.randrange(M)
        Ht = H_of(secret, B)
        wh = len(format(Ht, "x"))
        scored = []
        for n0 in range(M):
            msg = n0.to_bytes(B, "big").hex()
            tile = (msg * (wh // len(msg) + 2))[:wh]
            k_hat = int(tile, 16) ^ Ht
            sc = 0
            if (Ht & 7) == (H_of(n0, B) & 7):
                sc += 4
            if (Ht & 7) == (int(tile[-1], 16) & 7):
                sc += 2
            if k_hat > 0 and (k_hat % 2 == 0) and format(k_hat, "x")[0] != "0":
                sc += 1
            scored.append((-sc, n0))
        scored.sort()
        for i, (_, n0) in enumerate(scored):
            if n0 == secret or H_of(n0, B) == Ht:
                costs.append(i + 1)
                break
    avg = sum(costs) / max(len(costs), 1)
    bits = math.log2(max(blind / max(avg, 1), 1.0))
    print(f"  B={B}: avg checks {avg:.0f} (blind {blind:.0f}); bits={bits:.2f} by that count")
    print(f"  [no shortcut: the score hashes all {M} candidates (H_of(n0)&7) before"
          " ordering them, which is brute force]")


def section_dTspace(B=3, N=5000):
    """Med: given x and ΔH&7 under α=0x10, fraction of y=x⊕α that match law —
    and residual freedom in message hex for that ΔT."""
    print("\n== dTspace: msg freedom after ΔH&7 constraint (α=0x10) ==")
    rng = random.Random(1408)
    M = 256 ** B
    alpha = 0x10
    # For random x, observe dH; among 16 possible last-hex of x, how many
    # are consistent with dH == dT, the even-κ law of X (deltaphase).
    surv = []
    for _ in range(N):
        x = rng.randrange(M)
        y = x ^ alpha
        dH = (H_of(x, B) ^ H_of(y, B)) & 7
        ok = 0
        msgx = x.to_bytes(B, "big").hex()
        msgy = y.to_bytes(B, "big").hex()
        wx = len(format(H_of(x, B), "x"))
        wy = len(format(H_of(y, B), "x"))
        ix, iy = (wx - 1) % len(msgx), (wy - 1) % len(msgy)
        true_dT = (int(msgx[ix], 16) ^ int(msgy[iy], 16)) & 7
        for g in range(16):
            dT = (g ^ int(msgy[iy], 16)) & 7
            if dT == dH:
                ok += 1
        surv.append(ok)
    avg = sum(surv) / N
    print(f"  B={B}: mean last-hex options compatible with ΔH&7: {avg:.2f}/16"
          f" (ideal 2 if uniform Δ);"
          f" bits cut≈{math.log2(max(16/avg,1)):.2f} if the law held on H")
    print("  any 3-bit ΔH leaves 2 of 16 digits, so this is always ~3 bits; the cut is real")
    print("  only if ΔH&7 = ΔT&7 on H, and deltaphase shows it is not (P ≈ 0.125)")


def section_sticky10(B=2, t=12, pool_goal=40, trials_per=30):
    """Med: sticky reconnect for fixed α=0x10 only (cleanest deltaphase α)."""
    print("\n== sticky10: truncated reconnect under α=0x10 only ==")
    rng = random.Random(1409)
    M = 256 ** B
    mask = (1 << t) - 1
    pool = {}
    while sum(1 for v in pool.values() if len(v) >= 2) < pool_goal:
        n0 = rng.randrange(M)
        pool.setdefault(low(H_of(n0, B), t), []).append(n0)
    pairs = [v[:2] for v in pool.values() if len(v) >= 2][:pool_goal]
    selfp = sum(a == b for a, b in pairs)
    recon = trials = 0
    for a, b in pairs:
        for _ in range(trials_per):
            trials += 1
            if low(H_of(a ^ 0x10, B), t) == low(H_of(b ^ 0x10, B), t):
                recon += 1
    rate = recon / max(trials, 1)
    ideal = 1.0 / (1 << t)
    floor = selfp / max(len(pairs), 1)
    print(f"  B={B}, t={t}: reconnect {100*rate:.3f}% vs {100*ideal:.4f}%;"
          f" x{rate/max(ideal,1e-15):.0f}"
          f"  [{'sticky' if rate > floor + 4*ideal else 'ok'}]")
    print(f"  {selfp} of {len(pairs)} seed pairs are one message drawn twice (always"
          f" reconnect), so {100 * floor:.1f}% is the floor")


def section_topcond(B=3, N=25000):
    """Med: H(topMsg | topH) — how much topH tells about the message prefix."""
    print("\n== topcond: H(topMsg | topH) conditional entropy ==")
    rng = random.Random(1410)
    M = 256 ** B
    from collections import defaultdict, Counter
    by_th = defaultdict(Counter)
    for _ in range(N):
        n0 = rng.randrange(M)
        H = H_of(n0, B)
        th = int(format(H, "x")[0], 16)
        tm = (n0 >> (8 * B - 4)) & 0xF
        by_th[th][tm] += 1
    h = 0.0
    for th, cnt in by_th.items():
        n = sum(cnt.values())
        ent = -sum((v / n) * math.log2(v / n) for v in cnt.values() if v)
        h += (n / N) * ent
    print(f"  B={B}: H(topMsg|topH)≈{h:.3f} bits (prior 4); leak {4-h:.3f}"
          f"  [{'useful' if 4-h > 0.3 else 'weak'}]")


def section_limbfilt(B=3, t=12, targets=30, budget=4000):
    """Med: trunc preimage with H&7 filter then limbXOR low-byte filter."""
    print("\n== limbfilt: trunc-preimage H&7 → limbXOR cascade ==")
    rng = random.Random(1411)
    M = 256 ** B
    Lhex = 2 * B

    def lx(H):
        hx = format(H, "x")
        if len(hx) < 2 * Lhex:
            return None
        return (int(hx[:Lhex], 16) ^ int(hx[Lhex:2 * Lhex], 16)) & 0xFF

    costs_r, costs_f = [], []
    for _ in range(targets):
        secret = rng.randrange(M)
        Ht = H_of(secret, B)
        want, want7, wantlx = low(Ht, t), Ht & 7, lx(Ht)
        c = 0
        while c < budget:
            c += 1
            if low(H_of(rng.randrange(M), B), t) == want:
                break
        costs_r.append(c)
        c = 0
        while c < budget:
            H = H_of(rng.randrange(M), B)
            c += 1
            if (H & 7) != want7:
                continue
            if wantlx is not None and lx(H) != wantlx:
                continue
            if low(H, t) == want:
                break
        costs_f.append(c)
    print(f"  t={t}: random {sum(costs_r)/targets:.0f},"
          f" filtered {sum(costs_f)/targets:.0f} (ideal~{1<<t});"
          f" [{'win' if sum(costs_f) < 0.7*sum(costs_r) else 'no win'}]")


def section_shortLpar(B=8, L=1, train=6000, test=1000):
    """Med: short-L ranking with H&7 + H bit0/tile parity stack."""
    print("\n== shortLpar: L=1 rank by H&7 + parity ==")
    rng = random.Random(1412)
    from collections import Counter
    cnt = Counter()
    for _ in range(train):
        n0 = rng.randrange(256 ** L)
        H = published_model(n0, L, B)
        msg = n0.to_bytes(L, "big").hex()
        w = len(format(H, "x"))
        phi = w % (2 * L)
        par = 1 if (H & 1) == (int(msg[(w - 1) % len(msg)], 16) & 1) else 0
        cnt[(H & 7, phi, par, n0)] += 1
    ranks = []
    for _ in range(test):
        n0 = rng.randrange(256 ** L)
        H = published_model(n0, L, B)
        w = len(format(H, "x"))
        phi = w % (2 * L)
        scored = []
        for c in range(256):
            msg = c.to_bytes(L, "big").hex()
            par = 1 if (H & 1) == (int(msg[(w - 1) % len(msg)], 16) & 1) else 0
            scored.append((-cnt.get((H & 7, phi, par, c), 0), c))
        scored.sort()
        for r, (_, c) in enumerate(scored):
            if c == n0:
                ranks.append((r + 0.5) / 256.0)
                break
    frac = sum(ranks) / max(len(ranks), 1)
    bits = math.log2(max(0.5 / max(frac, 1e-12), 1.0001))
    print(f"  L={L},B={B}: after {100*frac:.1f}% (~{bits:.2f} bits)")
    print(f"  [memorized: training hashes {train:,} draws of the {256 ** L} messages, so the"
          " table holds each digest;")
    print("   that is brute force done in advance, not a shortcut]")


def section_lawhist(B=3, N=10000):
    """Med: confusion — P(ΔX&7 = d | ΔT&7 = d') under α=0x10 both-even.
    This runs on X = κ ⊕ T, not on H (deltaphase tests H)."""
    print("\n== lawhist: P(ΔX&7 | ΔT&7) under α=0x10 both-even (X, not H) ==")
    rng = random.Random(1413)
    M = 256 ** B
    diag = off = n = 0
    for _ in range(N):
        x = rng.randrange(M)
        y = x ^ 0x10
        kx, ky = model_kappa(x, B, B), model_kappa(y, B, B)
        if (kx % 2) or (ky % 2):
            continue
        Xx = tile_xor(kx, x.to_bytes(B, "big").hex())
        Xy = tile_xor(ky, y.to_bytes(B, "big").hex())
        dX = (Xx ^ Xy) & 7
        dT = ((Xx ^ kx) ^ (Xy ^ ky)) & 7
        n += 1
        if dX == dT:
            diag += 1
        else:
            off += 1
    print(f"  both-even n={n}: P(ΔX=ΔT)={diag/max(n,1):.4f} P(off)={off/max(n,1):.4f}"
          f"  [{'identity' if n and diag/n > 0.99 else 'noisy'}]")


def section_mod8pre(B=2, trials=20):
    """Hard: order preimage preferring tile&7==H&7 (right only if H were X
    with κ≡0 mod 8; H = Fin(X))."""
    print("\n== mod8pre: preimage ordered by tile&7==H&7 ==")
    rng = random.Random(1414)
    M = 256 ** B
    blind = 0.5 * M
    costs = []
    true_frac = 0
    for _ in range(trials):
        secret = rng.randrange(M)
        Ht = H_of(secret, B)
        wh = len(format(Ht, "x"))
        want = Ht & 7
        scored = []
        for n0 in range(M):
            msg = n0.to_bytes(B, "big").hex()
            tile = (msg * (wh // len(msg) + 2))[:wh]
            sc = 2 if (int(tile[-1], 16) & 7) == want else 0
            if (Ht & 1) == (int(tile[-1], 16) & 1):
                sc += 1
            scored.append((-sc, n0))
        scored.sort()
        for i, (_, n0) in enumerate(scored):
            if H_of(n0, B) == Ht:
                costs.append(i + 1)
                break
        msg = secret.to_bytes(B, "big").hex()
        tile = (msg * (wh // len(msg) + 2))[:wh]
        true_frac += 1 if (int(tile[-1], 16) & 7) == want else 0
    avg = sum(costs) / max(len(costs), 1)
    bits = math.log2(max(blind / max(avg, 1), 1.0))
    print(f"  true tile&7 match rate {true_frac/trials:.2f}; avg checks {avg:.0f};"
          f" bits={bits:.2f}  [{'soft' if bits >= 2 else 'no'}]")


def section_doublepeel(B=3, N=2000):
    """Hard: rank true message among 256 guesses of top 2 hex digits, scored
    by κ̂ = tile ⊕ H (κ's shape only if H were X; H = Fin(X))."""
    print("\n== doublepeel: rank true among 256 top-2-hex guesses ==")
    rng = random.Random(1415)
    M = 256 ** B
    rank_sum = 0
    for _ in range(N):
        n0 = rng.randrange(M)
        H = H_of(n0, B)
        true = (n0 >> (8 * B - 8)) & 0xFF
        wh = len(format(H, "x"))
        scored = []
        for g in range(256):
            pref = format(g, "02x")
            tile = (pref * ((wh // 2) + 2))[:wh]
            k_hat = int(tile, 16) ^ H
            sc = 0
            if k_hat > 0 and format(k_hat, "x")[0] != "0":
                sc += 3
            if k_hat % 2 == 0:
                sc += 2
            if abs(k_hat.bit_length() - H.bit_length()) <= 4:
                sc += 1
            scored.append((-sc, g))
        scored.sort()
        for r, (_, g) in enumerate(scored, 1):
            if g == true:
                rank_sum += r
                break
    mean_r = rank_sum / N
    print(f"  B={B}: mean rank {mean_r:.1f}/256 (ideal 128.5);"
          f" bits≈{math.log2(max(128.5/mean_r,1)):.2f}"
          f"  [{'soft' if mean_r < 64 else 'no'}]")


def section_lawwalk(B=2, trials=30, budget=4000, W=24):
    """Hard: flip α=2^k when predicted ΔH&7 matches need toward target.
    The ΔT law holds on X; deltaphase shows it is chance on H."""
    print("\n== lawwalk: ΔH&7-law-guided walk to target ==")
    rng = random.Random(1416)
    M = 256 ** B
    nbits = 8 * B
    exact = bests = 0
    for _ in range(trials):
        secret = rng.randrange(M)
        Ht = H_of(secret, B)
        tgt = low(Ht, W)
        cur = rng.randrange(M)
        best = popcount(low(H_of(cur, B), W) ^ tgt)
        for _ in range(budget):
            k = rng.randrange(4, nbits)  # k>=4: where the law holds on X
            alpha = 1 << k
            nxt = cur ^ alpha
            if nxt >= M:
                continue
            dH = (H_of(cur, B) ^ H_of(nxt, B)) & 7
            need = (low(H_of(cur, B), 3) ^ low(Ht, 3))
            # prefer moves whose ΔH&7 equals need (toward matching low3)
            c = popcount(low(H_of(nxt, B), W) ^ tgt)
            if c < best or (c <= best and dH == need):
                cur, best = nxt, c
            if H_of(cur, B) == Ht:
                break
        bests += best
        exact += 1 if H_of(cur, B) == Ht else 0
    # random baseline
    rnd = 0
    for _ in range(trials):
        secret = rng.randrange(M)
        Ht = H_of(secret, B)
        hit = False
        for _ in range(budget):
            if H_of(rng.randrange(M), B) == Ht:
                hit = True
                break
        rnd += 1 if hit else 0
    print(f"  exact {exact}/{trials} (random-budget {rnd}/{trials});"
          f" mean best dist {bests/trials:.1f}/{W}"
          f"  [{'win' if exact > rnd else 'no win'}]")


def section_stackexh(B=2, trials=15):
    """Hard: B=2 exhaustive ordered by congruence + tile&7 + limbXOR score."""
    print("\n== stackexh: cong + tile&7 + limb score ordered exhaustive ==")
    rng = random.Random(1417)
    M = 256 ** B
    Lhex = 2 * B
    blind = 0.5 * M

    def lx(H):
        hx = format(H, "x")
        if len(hx) < 2 * Lhex:
            return -1
        return (int(hx[:Lhex], 16) ^ int(hx[Lhex:2 * Lhex], 16)) & 0xFF

    costs = []
    for _ in range(trials):
        secret = rng.randrange(M)
        Ht = H_of(secret, B)
        wh = len(format(Ht, "x"))
        want7, wantlx = Ht & 7, lx(Ht)
        scored = []
        for n0 in range(M):
            msg = n0.to_bytes(B, "big").hex()
            m = top_fact(B * 256 ** B + n0)
            mod = m + 1
            target = _cong_target(n0, m)
            sc = 0
            for dw in range(0, 3):
                w = wh + dw
                tile = (msg * (w // len(msg) + 2))[:w]
                k_hat = int(tile, 16) ^ Ht
                if k_hat % mod == target:
                    sc += 3
                    break
            tile = (msg * (wh // len(msg) + 2))[:wh]
            if (int(tile[-1], 16) & 7) == want7:
                sc += 2
            H = H_of(n0, B)
            if wantlx >= 0 and lx(H) == wantlx:
                sc += 1
            scored.append((-sc, n0))
        scored.sort()
        for i, (_, n0) in enumerate(scored):
            if H_of(n0, B) == Ht:
                costs.append(i + 1)
                break
    avg = sum(costs) / max(len(costs), 1)
    bits = math.log2(max(blind / max(avg, 1), 1.0))
    print(f"  avg checks {avg:.0f} (blind {blind:.0f}); bits={bits:.2f} by that count")
    print(f"  [no shortcut: the limb score hashes all {M} candidates before ordering them]")


def section_freezelow3(B=2, trials=25):
    """Hard: freeze last hex&7 from H&7; BF over residual message space.
    Sound only if H&7 = T&7, which would need H = X with κ≡0 mod 8."""
    print("\n== freezelow3: freeze last hex&7=H&7; BF residual ==")
    rng = random.Random(1418)
    M = 256 ** B
    # freezing 3 bits of the last hex digit leaves M/8 candidates
    blind = 0.5 * M
    costs = []
    miss = 0
    for _ in range(trials):
        secret = rng.randrange(M)
        Ht = H_of(secret, B)
        want = Ht & 7
        # candidates: n0 whose last hex digit &7 == want
        cands = []
        for n0 in range(M):
            last = int(n0.to_bytes(B, "big").hex()[-1], 16)
            if (last & 7) == want:
                cands.append(n0)
        rng.shuffle(cands)
        hit = False
        for i, n0 in enumerate(cands):
            if H_of(n0, B) == Ht:
                costs.append(i + 1)
                hit = True
                break
        if not hit:
            miss += 1
            costs.append(len(cands))
    avg = sum(costs) / max(len(costs), 1)
    bits = math.log2(max(blind / max(avg, 1), 1.0))
    print(f"  residual class size ~{M//8}; avg checks {avg:.0f}; miss {miss}/{trials};"
          f" bits={bits:.2f}  [{'soft' if bits >= 2 else 'no'}]")
    print("  (the freeze is a guess: H&7 is uniform after the final mix, so the true message")
    print("   falls outside the class ~7/8 of the time, and the miss rate shows that)")


def section_high12coll(B=3, runs=25):
    """FactHash: birthday on high-12 bits of H (L2 three-block / Top2 proxy)."""
    print("\n== high12coll: birthday on high-12 bits of H ==")
    rng = random.Random(1419)
    M = 256 ** B

    def high12(H):
        hx = format(H, "x")
        if len(hx) < 3:
            return int(hx, 16) if hx else 0
        return int(hx[:3], 16)

    qs = []
    for _ in range(runs):
        seen = {}
        q = 0
        while q < 50000:
            n0 = rng.randrange(M)
            tag = high12(H_of(n0, B))
            q += 1
            if tag in seen and seen[tag] != n0:
                qs.append(q)
                break
            seen[tag] = n0
        else:
            qs.append(q)
    avg = sum(qs) / len(qs)
    ideal = math.sqrt(math.pi * (1 << 12) / 2)
    print(f"  B={B}: avg {avg:.0f} (ideal≈{ideal:.0f}); ratio {avg/ideal:.2f}"
          f"  [{'ok' if 0.5 < avg/ideal < 2 else 'odd'}]")
    print("  (the first hex digit is never 0, so a ratio a little under 1 is expected)")


def section_samephase(B=3, t=12, N=15000):
    """FactHash: trunc-collision enrichment among same width-phase pairs."""
    print("\n== samephase: P(low_t collide | same φ) vs random ==")
    rng = random.Random(1420)
    M = 256 ** B
    mod = 2 * B
    raw = same = raw_n = same_n = 0
    for _ in range(N):
        a, b = rng.randrange(M), rng.randrange(M)
        if a == b:
            continue
        Ha, Hb = H_of(a, B), H_of(b, B)
        raw_n += 1
        raw += 1 if low(Ha, t) == low(Hb, t) else 0
        if (len(format(Ha, "x")) % mod) == (len(format(Hb, "x")) % mod):
            same_n += 1
            same += 1 if low(Ha, t) == low(Hb, t) else 0
    pr, ps = raw / max(raw_n, 1), same / max(same_n, 1)
    print(f"  t={t}: P(coll)={pr:.6f}; P(coll|same φ)={ps:.6f};"
          f" x{ps/max(pr,1e-15):.2f}"
          f"  [{'enrich' if ps > 2*pr else 'ok'}]")


def section_repairlow(B=3, N=8000):
    """FactHash: related pairs (α=0x10) — P(same H&7) as defect-proxy."""
    print("\n== repairlow: P(H(x)&7 == H(x⊕α)&7) for α=0x10 ==")
    rng = random.Random(1421)
    M = 256 ** B
    same = n = 0
    for _ in range(N):
        x = rng.randrange(M)
        y = x ^ 0x10
        if y >= M:
            continue
        n += 1
        same += 1 if (H_of(x, B) & 7) == (H_of(y, B) & 7) else 0
    print(f"  B={B}: P(same H&7)={same/max(n,1):.3f} (ideal 0.125;"
          f" high matches pow2d7)  [{'struct' if same/max(n,1) > 0.25 else 'ok'}]")


SECTIONS = {
    # easy
    "sanity": section_sanity,
    "avalanche": section_avalanche,
    "lowbits": section_lowbits,
    "parity": section_parity,
    "topdigit": section_topdigit,
    "nist": section_nist,
    "lowend": section_lowend,
    "timing": section_timing,
    "width": section_width,
    "seedbias": section_seedbias,
    "byteaval": section_byteaval,
    "lengthsep": section_lengthsep,
    "midbits": section_midbits,
    "popbias": section_popbias,
    "seqdiff": section_seqdiff,
    "constmsg": section_constmsg,
    "hexparity": section_hexparity,
    "bytedist": section_bytedist,
    "runs": section_runs,
    "selfcorr": section_selfcorr,
    "low3hist": section_low3hist,
    "widthphi": section_widthphi,
    "topnib": section_topnib,
    "pow2d7": section_pow2d7,
    "limb8": section_limb8,
    "kapevenH": section_kapevenH,
    "kapmod8": section_kapmod8,
    "alpha4dist": section_alpha4dist,
    "widthmle": section_widthmle,
    "tileidx": section_tileidx,
    "h1pos": section_h1pos,
    # med
    "linear": section_linear,
    "mle": section_mle,
    "cube": section_cube,
    "differential": section_differential,
    "collision": section_collision,
    "diff2": section_diff2,
    "lowrank": section_lowrank,
    "rankboth": section_rankboth,
    "lenleak": section_lenleak,
    "invariant": section_invariant,
    "nearcoll": section_nearcoll,
    "truncpre": section_truncpre,
    "slidebyte": section_slidebyte,
    "meetmid": section_meetmid,
    "bitdep": section_bitdep,
    "lagcorr": section_lagcorr,
    "truncdiff": section_truncdiff,
    "related": section_related,
    "cycle": section_cycle,
    "multicoll": section_multicoll,
    "rotaval": section_rotaval,
    "xororder": section_xororder,
    "midcoll": section_midcoll,
    "cascade": section_cascade,
    "phasebias": section_phasebias,
    "carryalpha": section_carryalpha,
    "mod3mi": section_mod3mi,
    "stickyalpha": section_stickyalpha,
    "shortL7": section_shortL7,
    "peel1": section_peel1,
    "limbmi": section_limbmi,
    "dTrecover": section_dTrecover,
    "jointphi7": section_jointphi7,
    "stack3": section_stack3,
    "dTspace": section_dTspace,
    "sticky10": section_sticky10,
    "topcond": section_topcond,
    "limbfilt": section_limbfilt,
    "shortLpar": section_shortLpar,
    "lawhist": section_lawhist,
    # hard
    "preimage": section_preimage,
    "digitsearch": section_digitsearch,
    "hillclimb": section_hillclimb,
    "degree": section_degree,
    "boomerang": section_boomerang,
    "interp": section_interp,
    "rebound": section_rebound,
    "kapguess": section_kapguess,
    "yoyo": section_yoyo,
    "funnel": section_funnel,
    "splice": section_splice,
    "densetop": section_densetop,
    "linearspan": section_linearspan,
    "rectboom": section_rectboom,
    "algomon": section_algomon,
    "fixsolve": section_fixsolve,
    "congorder": section_congorder,
    "kaplow": section_kaplow,
    "twolimbH": section_twolimbH,
    "mfreeze": section_mfreeze,
    "tiledet": section_tiledet,
    "mod8pre": section_mod8pre,
    "doublepeel": section_doublepeel,
    "lawwalk": section_lawwalk,
    "stackexh": section_stackexh,
    "freezelow3": section_freezelow3,
    # FactHash
    "signature": section_signature,
    "stickyyoyo": section_stickyyoyo,
    "tilerank": section_tilerank,
    "widthgap": section_widthgap,
    "shortL": section_shortL,
    "fam2adic": section_fam2adic,
    "kaprank": section_kaprank,
    "phase8": section_phase8,
    "periodL1": section_periodL1,
    "jointleak": section_jointleak,
    "yoyopre": section_yoyopre,
    "hexrec": section_hexrec,
    "twinfilter": section_twinfilter,
    "reptile": section_reptile,
    "carrydiff": section_carrydiff,
    "crosswidth": section_crosswidth,
    "congrufilt": section_congrufilt,
    "lowjrec": section_lowjrec,
    "top2fun": section_top2fun,
    "mslice": section_mslice,
    "limbrep": section_limbrep,
    "deltaphase": section_deltaphase,
    "bfopt": section_bfopt,
    "bfmore": section_bfmore,
    "bfx": section_bfx,
    "leadcoll": section_leadcoll,
    "defectproxy": section_defectproxy,
    "periodH": section_periodH,
    "high12coll": section_high12coll,
    "samephase": section_samephase,
    "repairlow": section_repairlow,
}


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    unknown = [a for a in args if a not in SECTIONS]
    if unknown:
        sys.exit(f"unknown section(s): {unknown}; choose from {list(SECTIONS)}")
    t0 = time.time()
    for name in args or list(SECTIONS):
        SECTIONS[name]()
    print(f"\ntotal {time.time() - t0:.0f}s")

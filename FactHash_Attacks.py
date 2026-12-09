# FactHash_Attacks.py — Copyright 2011-2026 Bobby Kramer
# Licensed under the Apache License, Version 2.0 — see LICENSE and NOTICE
"""
Advanced attacks on the published single-block digest H = kappa XOR T.

Each section runs one attack and reports a measured number.  The target is the
digest people actually see (not the hidden keystream kappa).  Messages are a
full block (L = B bytes) so every input bit is a real message bit.

  sanity     easy: the fast model equals FactHash.py (so the attacks hit the real hash)
  avalanche  easy: flip one input bit: fraction of output bits that change (ideal 50%)
  lowbits    easy: are the low output bits uniform over every message?  (chi-square)
  parity     easy: the lowest digest bit is a message bit (kappa is usually even)
  topdigit   easy: the top digest digit vs the message's first hex digit
  nist       easy: NIST-style randomness battery on the digest bitstream
  lowend     easy: what the low 3 digest bits say about the message's low end
  timing     easy: side channel: does the work done depend on the message?
  width      easy: hex-width of H as an oracle / mutual information leak
  seedbias   easy: is H uniform mod small primes?
  byteaval   easy: flip one message byte, measure output distance
  lengthsep  easy: can H alone tell message length L?
  midbits    easy: uniformity of middle digest bits
  popbias    easy: popcount / parity bias of H
  seqdiff    easy: consecutive-message digest XOR statistics
  constmsg   easy: all-equal-byte messages vs random (distinguisher)
  hexparity  easy: parity of hex digits of H
  linear     med: best input-bit / output-bit linear correlation (linear cryptanalysis)
  mle        med: stack every per-position leak into one estimator (message bits recovered)
  cube       med: XOR the digest over a cube of inputs: any low-degree output bit?
  differential  med: does a fixed input difference give a predictable output difference?
  collision  med: birthday search on a truncated digest vs the ideal 2^(t/2)
  diff2      med: impossible differentials and second-order derivatives
  lowrank    med: brute force ordered by the low-end leak (bits of work saved)
  invariant  med: rotation, bitwise complement, and fixed-point searches
  nearcoll   med: Hamming near-collisions on a truncated tag
  truncpre   med: cost to invert the low t bits of H
  slidebyte  med: byte-rotate the message; correlate digests
  meetmid    med: meet-in-the-middle on a truncated digest
  bitdep     med: dependence between neighboring output bits
  lagcorr    med: lag correlation along a sequential n0 sweep
  truncdiff  med: truncated differentials (high bits agree)
  related    med: fixed related-message classes
  cycle      med: rho length of iterating low(H)
  multicoll  med: 3-way truncated collisions
  preimage   hard: the CRT shortcut that beats brute force on kappa, run on H
  digitsearch  hard: top-down factoradic digit search that sees only H
  hillclimb  hard: greedy bit-flip preimage search toward the target digest
  degree     hard: algebraic degree of the low output bits (cube sums up to d=12)
  boomerang  hard: boomerang distinguisher (two differentials composed)
  interp     hard: algebraic interpolation of a low output byte vs n0
  rebound    hard: inbound search for a Top2 / signature match
  kapguess   hard: recover kappa from H by guessing the tile prefix
  yoyo       hard: yoyo reconnect on truncated tags
  funnel     hard: stacked filter survival (parity+mod8+top)
  splice     hard: mid-block splice of two messages
  densetop   hard: recover kappa top-digit skew from H alone
  linearspan hard: rank of output-diff vectors under input basis
  signature  FactHash: truncated Top2 birthday on leading 8L bits of H
  stickyyoyo FactHash: which nibble positions preserve truncated collisions
  tilerank   FactHash: preimage order by kapguess-even + lowend filters
  widthgap   FactHash: cross-width pairs with leading tile/κ cancellation
  shortL     FactHash: L=1 messages inside a large block (parity+period)
  fam2adic   FactHash: same N mod (t+1)! families vs H low-bit correlation
  kaprank    FactHash: rank all 16 top-hex tile guesses by κ̂ filters
  phase8     FactHash: H mod 8 leak conditioned on width phase φ = w mod 2L
  periodL1   FactHash: L=1 periodMod-255 collision sieve (κ exact + H proxy)
  jointleak  FactHash: stacked Bayesian oracle (width+top+H&7 → msg classes)
  yoyopre    FactHash: sticky-nibble walk truncated preimage vs random
  hexrec     FactHash: short-H → recover msg top hex via cancellation
  twinfilter FactHash: funnel survivors' residual low-bit collision rate
  reptile    FactHash: periodic/repetition messages (internal-diff style)
  carrydiff  FactHash: power-of-two Δn0 carry/signed low-ΔH bias
  crosswidth FactHash: unequal-width suffix-match shape (width-gap attack)
  congrufilt FactHash: κ≡2n0+S−1 (mod m+1) free wrong-n0 reject on H⊕T
  lowjrec    FactHash: low-j κ formula consistency sieve on tile guesses
  top2fun    FactHash: Top2 pair funnel (parity / periodMod / third) survival
  mslice     FactHash: GF(2) rank of bit-Δn0 → low-ΔH inside one m class
  limbrep    FactHash: consecutive 2L-hex limb correlation of H (tile cancels)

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
from FactHash_Inverse_Tests import (DigitTree, FACT, digest_model, digit_counts, model_kappa,
                                    modular_attack, parse_digest, tile_xor, top_fact)


def H_of(n0: int, B: int) -> int:
    """Published digest of the full-length B-byte message with value n0."""
    return digest_model(n0, B, B)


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
          f" (output bit 0 carries a message bit; see parity)")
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
    print("  kappa = n0*(P-2m) + Q-1 and u_1 divides P and Q-1, with u_1 = (m+1)c_1 + 2;")
    print("  u_1 is even when m is odd or c_1 = 0, then kappa is even and")
    print("  H bit 0 = lowest bit of the message hex digit tiled into the last position")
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
    print("  the attacker reads the width of H, picks the tiled message digit,"
          " and learns its low bit")


def section_topdigit(plan=((3, 20000), (8, 20000), (32, 8000), (256, 3000))):
    print("\n== topdigit: does H's top hex digit reveal the message's first hex digit? ==")
    print("  H's top digit = kappa's top digit XOR the message's first hex digit, and")
    print("  kappa's top digit is never 0 and is skewed toward small values")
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
    print("  this sweep sees fixed positions only; the width-dependent parity leak"
          " (see parity) moves between positions and is only partly counted here")


class HDigitTree(DigitTree):
    """DigitTree that sees only the published digest H.  A node's message range
    fixes a hex prefix of the message; at hex width w the tile's top digits are
    that prefix, so kappa's top digits are H's top digits XOR the prefix."""

    def __init__(self, B: int, L: int, H: int, m: int, slack: int = 2):
        super().__init__(B, L, H, m)
        self.L, self.H = L, H
        hx = format(H, "x")
        self.widths = list(range(len(hx), len(hx) + slack + 1))
        self.Hpad = {w: hx.rjust(w, "0") for w in self.widths}

    def _prefix(self, lo, hi):
        a, b = lo.to_bytes(self.L, "big").hex(), hi.to_bytes(self.L, "big").hex()
        p = 0
        while p < len(a) and a[p] == b[p]:
            p += 1
        return a[:p]

    def possible(self, lo, hi, Ptop, Qtop, t):
        m = self.m
        Pmin, Pmax = Ptop * self.SPmin[t], Ptop * self.SPmax[t]
        Qmin = Qtop * self.SPmin[t] + self.Hmin[t]
        Qmax = Qtop * self.SPmax[t] + self.Hmax[t]
        corners = [n * (p - 2 * m) for n in (lo, hi) for p in (Pmin, Pmax)]
        kmin, kmax = min(corners) + Qmin - 1, max(corners) + Qmax - 1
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

        def dfs(j, Npre, Ptop, Qtop):
            stats["nodes"] += 1
            for lo, Npre2, Ptop2, Qtop2 in self.children(j, Npre, Ptop, Qtop):
                if j == 1:
                    stats["candidates"] += 1
                    kappa = lo * (Ptop2 - 2 * self.m) + Qtop2 - 1
                    if tile_xor(kappa, lo.to_bytes(L, "big").hex()) == self.H:
                        return lo
                else:
                    r = dfs(j - 1, Npre2, Ptop2, Qtop2)
                    if r is not None:
                        return r
            return None

        return dfs(self.m, 0, 1, 0)


def section_digitsearch(exact_trials=40, plan=((2, 40, 10), (3, 40, 10), (4, 30, 10),
                                               (8, 30, 10), (16, 20, 10))):
    print("\n== digitsearch: top-down factoradic digit search that sees only H ==")
    B = 2
    M = 256 ** B
    rng = random.Random(40)
    work = 0
    for _ in range(exact_trials):
        n0 = rng.randrange(M)
        H = H_of(n0, B)
        st = {"nodes": 0, "candidates": 0}
        found = None
        for m in digit_counts(B, B):
            found = HDigitTree(B, B, H, m).search(st)
            if found is not None:
                break
        assert found == n0, (n0, found)
        work += st["nodes"] + st["candidates"]
    avg = work / exact_trials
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
    print("\n== preimage: the CRT shortcut that beats brute force on kappa, run on H ==")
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
    print("  on bare kappa this attack leaks ~10 bits at B=2; on H it recovers nothing")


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
    print(f"  output bits 0,1,2 are zero {low3} of the time (the kappa mod 8 structure, see lowend);"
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
    print("  kappa mod 8 is simple: kappa is even and kappa(n+1) - kappa(n) = 2 mod 4,")
    print("  so H mod 8 = (kappa mod 8) XOR (tiled digit) leaks more than bit 0 alone")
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
    print("  (a random function would score 0 in every column)")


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
    print("  close to ideal => no free structural Top2; far below => a shortcut")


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
    print("  ~6% of digests lose leading hex digits; width may leak high message bits")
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
    print("  large MI or many widths => a free distinguisher / leak")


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
    special = {"H==0": 0, "H==n0": 0, "H==n0*(2^(8B)-1)//255 approx tile-eq": 0}
    # for full-block, tile of n0 at width w is not n0; check H == n0 as weak fixed point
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
            H = digest_model(n0, L, B)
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
    print("  far above expected => inbound structure / clustering of leading bits")


def section_kapguess(B=3, N=2000, guess_digits=2):
    """Hard: given H, guess the top tile digits (= top message hex digits) and
    recover candidate kappa = H XOR guessed_tile_prefix||?; score how often the
    guessed kappa looks 'valid' (nonzero top digit, matches known parity)."""
    print("\n== kapguess: recover kappa from H by guessing the tile prefix ==")
    print("  H = kappa XOR tile; tile's top digits are the message's top hex digits.")
    print("  brute a short prefix, build kappa_hat = H XOR (prefix||0..), test filters")
    rng = random.Random(250)
    # filters: kappa_hat top hex ≠ 0; kappa_hat even when we expect even (full-block
    # often odd m — use: low bit of kappa_hat == 0 more often after right guess)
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
    print("  a gap means the parity filter ranks the right tile prefix higher")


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
    print(f"  B={B}, t={t}, {trials} yoyo steps from {min(len(pairs),80)} seed pairs")
    print(f"  reconnect rate {100 * reconnect / max(trials,1):.2f}%"
          f" (ideal ~{100 / (1 << t):.4f}% if independent)")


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
        # parity: same H bit0 only if same tiled low bit — require Ha&1 == Hb&1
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
    """Hard: from H alone, estimate P(kappa top digit = 1) by undoing top tile
    digit guesses — actually use: for each H, try all 16 msg top digits,
    recover kappa top = H_top XOR guess; see if distribution matches known skew."""
    print("\n== densetop: kappa top-digit skew visible from H ==")
    print("  for each H, kappa_top = H_top XOR msg_top; avg over random msgs")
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
        print(f"  B={B}, {N:,}: P(kappa_top=1)={p1:.3f} (known ~0.25),"
              f" entropy {Hent:.2f}/4 bits")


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
    Truncated collisions on H often survived a shared nibble flip (~14%).
    Here: for each nibble index in the message hex, flip that nibble the same
    way on both members of a truncated-collision pair; measure reconnect rate.
    Tile-aligned positions (period 2L hex) are the structural suspects."""
    print("\n== stickyyoyo: nibble positions that preserve truncated H collisions ==")
    print("  builds on the yoyo finding; FactHash tiles message hex left-to-right,")
    print("  so some nibble lanes may keep low(H) collisions under a shared flip")
    rng = random.Random(410)
    Lhex = 2 * B
    pool = {}
    while sum(1 for v in pool.values() if len(v) >= 2) < pool_goal:
        n0 = rng.randrange(256 ** B)
        tag = low(H_of(n0, B), t)
        pool.setdefault(tag, []).append(n0)
    pairs = [v[:2] for v in pool.values() if len(v) >= 2][:pool_goal]
    print(f"  B={B}, t={t}, {len(pairs)} truncated-collision seed pairs")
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
        # mark high stickiness
        if rate > 5:
            note += " STRONG"
        print(f"  {nib:>8} {rate:>11.2f}%  {note}")
    print(f"  independent ideal ~{100 / (1 << t):.4f}%; large rates => sticky differential lane")


def section_tilerank(plan=((2, 8000, 400), (3, 12000, 600))):
    """FactHash-specific: order brute force by combining kapguess parity with
    low-end (H mod 8) — both are real leaks from even-κ + left tile."""
    print("\n== tilerank: preimage search ordered by tile/κ filters ==")
    print("  score candidates by: (1) kappa_hat even under guessed top hex digits")
    print("  (2) H mod 8 consistency with tiled low digit — rank likely classes first")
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
    print("  better than lowrank alone means the κ-even tile guess adds ranking power")


def section_widthgap(B=3, N=8000, top_hex=2):
    """FactHash-specific: cross-width collision shape.
    Lemma: if H(a)=H(b) with w(a)>w(b), the top (wa-wb) hex of κ(a) equal the
    tiled top of a.  Hunt pairs where leading H digits look like a pure tile
    of a (cancellation pattern) more often than random."""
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
    # for short H relative to kappa: top digits cancelled => top(κ)=top(tile)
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
        # cancelled top gap digits of κ should equal tile's top gap digits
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
    print("  high real vs fake => width-gap lemma is visible operationally on H/κ")


def section_shortL(plan=((8, 1, 2000), (16, 1, 1500), (32, 1, 1000), (8, 2, 1500))):
    """FactHash-specific: short messages L<<B force κ even and stronger low-bit
    leaks; also L=1 makes periodMod=255 a natural sieve for collision search."""
    print("\n== shortL: short messages inside a large block ==")
    print("  L<B => κ even (proved); L=1 => period modulus 255 on collisions")
    print(f"  {'B':>5} {'L':>4} {'P(κ even)':>10} {'P(Hbit0=tile)':>14}"
          f" {'MI(Hmod8;n0mod24)':>18}")
    for B, L, N in plan:
        rng = random.Random(440 + B + L)
        even = tile_ok = 0
        pairs = []
        for _ in range(N):
            n0 = rng.randrange(256 ** L)
            k = model_kappa(n0, L, B)
            H = digest_model(n0, L, B)
            even += k % 2 == 0
            msg = n0.to_bytes(L, "big").hex()
            w = len(format(H, "x"))
            td = int(msg[(w - 1) % len(msg)], 16) & 1
            tile_ok += (H & 1) == td
            pairs.append((n0 % 24, H & 7))
        mi = _mutual_info(pairs)
        print(f"  {B:>5} {L:>4} {even / N:>10.3f} {tile_ok / N:>14.3f} {mi:>18.3f}")
    print("  P(Hbit0=tile) near 1 and large MI => short-L domain is the soft underbelly")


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
    print("  mean << 8.5 => kapguess filters actually locate the tile prefix")


def section_phase8(B=3, N=40000):
    """Advanced: Lean phase lemmas — tile mod 8 depends on φ = w mod 2L.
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
    print("  large MI on some φ only => phase-conditioned low-end attack")


def section_periodL1(B=8, N=5000, L=1):
    """Advanced: L=1 collision ⇒ (κa⊕κb) ≡ tile(a⊕b) (mod 255).
    Measure kill rate of random pairs by exact periodMod, and whether an
    H-only proxy (Ha⊕Hb mod 255 vs guessed tile) approximates it."""
    print("\n== periodL1: L=1 periodMod-255 collision sieve ==")
    print("  exact: κa⊕κb ≡ period-2 tile of a⊕b (mod 255) is required for collision")
    rng = random.Random(530)
    exact_ok = proxy_ok = 0
    for _ in range(N):
        a = rng.randrange(256 ** L)
        b = rng.randrange(256 ** L)
        if a == b:
            continue
        ka, kb = model_kappa(a, L, B), model_kappa(b, L, B)
        Ha, Hb = digest_model(a, L, B), digest_model(b, L, B)
        # period-2 hex tile of a⊕b to width of max κ
        x = a ^ b
        msg = format(x, "02x")
        wk = max(len(format(ka, "x")), len(format(kb, "x")))
        tile = (msg * ((wk // 2) + 2))[:wk]
        T = int(tile, 16)
        exact_ok += ((ka ^ kb) % 255) == (T % 255)
        # H-only proxy: Ha⊕Hb should equal κ-xor ⊕ tile_msg_diff; without κ
        # use Ha⊕Hb ≡ tile_of(a⊕b) mod 255 as a false-positive-prone test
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
    print("  >0 bits => the stacked H oracle beats guessing without H")


def section_yoyopre(B=2, t=12, targets=40, budget=2000):
    """Advanced: truncated preimage via sticky yoyo walk — from a random start,
    flip one message nibble at a time preferring moves that keep low(H) closer
    to the target tag; compare digests-to-hit vs pure random search."""
    print("\n== yoyopre: sticky-nibble truncated preimage search ==")
    print("  exploit yoyo stickiness: local nibble moves that preserve low(H)")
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
    print("  yoyo << random => sticky lanes speed truncated inversion")


def section_hexrec(B=3, N=12000):
    """Advanced: when H is shorter than modal κ width, cancelled top digits equal
    the message tile prefix (width-gap).  From H alone + guessed width gap,
    recover the top message hex digit better than densetop alone."""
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
            # cancellation of (wmode-wh) digits: top of κ = top of tile = true_top
            # so H's missing high digit was true_top; we don't see it — instead
            # κ_top = true_top, and H_top = κ_{wh} digit. Use: most likely
            # cancelled digit is true_top itself when gap=1: recover via
            # msg_top ≈ mode of (htop XOR ktop_prior).  Operational attack:
            # guess msg_top = htop XOR 1 still, but ALSO try msg_top such that
            # extending H with msg_top yields even kappa_hat.
            best_g, best_s = 0, -1
            gap = wmode - wh
            for g in range(16):
                # pretend cancelled prefix is g (should equal msg tile = g)
                # kappa_hat high = g || (H XOR tile_rest)
                # score evenness of reconstructed κ̂ with tile = g repeated
                full_w = wh + gap
                tile = (format(g, "x") * (full_w + 1))[:full_w]
                # reconstruct: κ = tile XOR (g_hex || H_padded)
                Hpad = format(H, "x").rjust(full_w, "0")
                # if cancellation, high digits of Hpad should be 0 and κ high = tile high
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
    print("  short >> densetop => width-gap gives a real message-hex recovery path")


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
    print("  funnel >> random => filters enrich true truncated collisions")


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
    carries through tile XOR.  Measure bias of low(ΔH) bit weights vs ideal."""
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
    (truncated suffix match).  Full width-gap collisions are exactly suffix
    matches; related families may enrich them."""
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


def _sum_fact(m: int) -> int:
    return sum(FACT[j] for j in range(1, m + 1))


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
    """Advanced: proved κ ≡ 2n0 + S_m − 1 (mod m+1).  Fast preimage reject:
    for a candidate n0' form κ̂ = H ⊕ T(n0') without running the mix; accept
    only if κ̂ ≡ 2n0'+S−1 (mod m'+1).  Measure P(accept | wrong n0') vs
    P(accept | true), and MI(H mod 3; n0 mod 3)."""
    print("\n== congrufilt: κ mod (m+1) as a free wrong-n0 reject filter ==")
    print("  κ̂ = H⊕T(n0') over a small width window; accept iff congruence holds")

    def accepts(H, n_cand, B, widths):
        msg = n_cand.to_bytes(B, "big").hex()
        m = top_fact(B * 256 ** B + n_cand)
        S = _sum_fact(m)
        mod = m + 1
        target = (2 * n_cand + S - 1) % mod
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
            # H may be shorter than κ after leading cancellation — try a few widths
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
        print(f"  P(accept | true n0) ={true_ok/N:.4f} (must be 1)")
        print(f"  P(accept | wrong n0)={wrong_ok/N:.4f}"
              f" (ideal ~{1/mean_mod:.4f} per width; a few widths raise this)")
        print(f"  MI(H mod 3; n0 mod 3)={_mutual_info(mi_pairs):.3f} bits (ideal 0)")
    print("  wrong near ideal => free reject is sound; wrong >> ideal => leak")


def section_lowjrec(B=3, N=800, jbits=(4, 8)):
    """Advanced: Lean low-j lemma — low bits of κ are a short formula in
    (m, n0, N mod (t+1)!).  Attack: try each last-hex tile digit g; form
    κ̂_low = (H ⊕ g) mod 2^j; accept g if some n0' that shares n0's high bits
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
    """Advanced: T is periodic with period 2L hex, so H_i ⊕ H_{i+1} = κ_i ⊕ κ_{i+1}
    (the message limb cancels).  Consecutive digest limbs therefore inherit
    whatever dependence κ limbs have.  Measure MI on low-8-bit limb slices
    (enough samples to debias) and bit-correlation of (limb0⊕limb1) vs random."""
    print("\n== limbrep: consecutive H limb dependence (tile cancels in diffs) ==")
    print("  H_i⊕H_{i+1}=κ_i⊕κ_{i+1}; correlated κ limbs => H limb MI > 0")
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
        print(f"  B={B}, usable {usable}/{N}: MI(H limbs)={mi:.3f} (both are fns of n0);"
              f" limbXOR bit-bias {100*worst:.2f}% (rnd {100*worst_r:.2f}%)"
              f" — limbXOR = κ0⊕κ1, tile-free")
    print("  limbXOR bias >> rnd => κ limb dependence; MI alone is not a break")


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
    # med
    "linear": section_linear,
    "mle": section_mle,
    "cube": section_cube,
    "differential": section_differential,
    "collision": section_collision,
    "diff2": section_diff2,
    "lowrank": section_lowrank,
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

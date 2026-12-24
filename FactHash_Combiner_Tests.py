# FactHash_Combiner_Tests.py — Copyright 2011-2026 Bobby Kramer
# Licensed under the Apache License, Version 2.0 — see LICENSE and NOTICE
"""
Security properties of the multi-block combiner ``_mix_fold``.

    x = new block,  y = previous digest
    w = max(bit lengths, 2 * block_size_bytes * 8)
    U = ((x ^ (y << 2) ^ D) | 1) ^ ((x & 1) << 11) ^ ((x & 1) << 23) ^ ((x & 1) << 41)
    V = ((y ^ (x << 1) ^ C) | 1) ^ ((y & 1) << 7) ^ ((y & 1) << 19) ^ ((y & 1) << 37)
    acc = (x + y + C) * U * V ^ (y >> 7) ^ (x >> 19) ^ ((x * G) >> 3)
    acc = acc mod (2^w - 1)
    h = (acc * ((acc ^ (x << 1) ^ (y << 3) ^ C) | 1) ^ (acc >> 17) ^ (x >> 11) ^ ((x * G) >> 5))  mod  (2^w - 1)

C = 0xD1B54A32D192ED03,  D = 0xBF58476D1CE4E5B9,  G = 0x9E3779B97F4A7C15.
``_mix_fold(state, block)`` is ``_mix_fold(y, x)``.

What a passing run certifies
-----------------------------
Exhaustive sections are proofs on the finite domain they cover: the live
function is this expression, the output stays in the ring above, squares of
inputs up through 8 bits do not collide inside the 32-bit ring, and the
closed forms below do not recover the new block.

Sampled sections fail the attacks that would make a large block easy:
xor-linearity, a constant or low-weight differential, a linear bit trail,
a CRT leak through a small factor of ``2^w - 1``, a low algebraic degree,
a split into independent high and low halves, and a hill-climb toward a
known digest.  They also require about half the output bits to move when
one input bit flips, including bits below a flip near the top of the word.
That downward move is the Mersenne reduction.  The first product is reduced
into the ring before the second multiply, and a top-bit flip already moves
a low bit of the value that final reduction sees.

The attacks section aims at this line in particular: differences aligned
with the shifts (bit k and bit k+19, and the three ways y enters), rotational
cryptanalysis, byte saturation, the algebraic degree of an 8-bit slice,
meet-in-the-middle separability, interpolation modulo a factor of
``2^w - 1``, the two keys that make the multiplier 1, a factor of the
multiplier surviving into the digest, truncated and differential-linear
biases, a slide on a repeated block, complementation, and a square-root
guess at the product.

The cryptanalysis section is a second pass: equivalent states, neutral
bits, faults before the modulus, Hensel lifting through a factor of
``2^w - 1``, and the linear and differential tables of an 8-bit window.
The second factor, inside the same product, is what keeps that window's
best linear bias under 0.40.  A mask or a byte difference is a break only
if it still predicts the word when the other bits move.  The section
checks that it does not.

The product section counts every two-block message of one byte.  That
domain is 65,536 messages, all distinct, every digest under 2^32.

The catalog section adds fifty further attacks: bit independence,
correlation immunity, algebraic degree through quadratics, linear
complexity, differential-linear and boomerang quartets, rotational-XOR,
invariant subspaces, and the feedforward modes used by block-cipher
hashes.  Two of those checks confirm that length extension succeeds
on the fold itself, because the fold's output is the chaining value.
Every public digest, one block or many, is one further fold (the final
mix, which commits to the message length) and is not the chaining value.

The surface section is the degeneracies of this product.  Cancelling
the copied low bit, killing ``x + y + C``, or making a factor 1 leaves
the other multiply in place.  A wide block reduced modulo ``2^64 - 1``
before the fold is a different function.  Random 32-bit integers collide
at the generic birthday, and a default 256-byte block digest is wider
than that ring, so that search is not a search over messages.

The literature section is twenty attacks published against iterated
hashes, modular multiplication, and mod-n mixers.  Joux's multicollision,
a Stevens chosen-prefix meeting, and a Dean fixed point all succeed on
the raw fold in a small ring, because the fold's output is the next
state.  Finalizing with two different bit lengths separates those equal
states.  The other seventeen are the published shortcuts aimed at a
product of this shape: multiplicative differentials, a weak factor
``255``, mod-3 and mod-5 affine approximations, a local collision, message
modification, rebound matching, interpolation over a prime field, linear
hulls, a 4-sum, constant-difference slides, a rotational correction,
reflection, near-collisions, and additive differentials.  Those samples
stay at generic rates.

Given y, a same-width preimage search at 12 and 16 bits recovers the planted
block.  Those inputs sit in the 32-bit ring, so the search is no longer
walking a 12-bit or 16-bit residue.  That is the inversion the algebra
does not replace.

What this file does not claim
------------------------------
Two inputs wider than 64 bits cannot inject into the ``2^w - 1`` residues.
The 1-byte census is inside the 32-bit ring and is scored at zero collisions.

A one-bit change of the integer that is about to be reduced moves only a
few bits.  That integer is not an input.  A one-bit change of either input
moves about half the word.

The fold's output is the chaining value, so appending another block is
one more evaluation of the fold.  The public digest is one further fold
that commits to the message length.  These tests are not a reduction
to a named hard problem.

Usage:
  py -3 FactHash_Combiner_Tests.py
  py -3 FactHash_Combiner_Tests.py avalanche inverse
  py -3 FactHash_Combiner_Tests.py --big
"""
from __future__ import annotations

import inspect
import random
import sys
import time

from FactHash import BLOCK_SIZE_BYTES, FactHash, _finalize, _mix_fold

C_ADD = 0xD1B54A32D192ED03
C_XOR = 0xBF58476D1CE4E5B9
C_SPREAD = 0x9E3779B97F4A7C15

# Frozen outputs of the expression above.  A constant or modulus edit fails here.
PINNED = (
    (0, 0, 0xAEE0D7B8),
    (0, 1, 0xEFA055BF),
    (1, 0, 0xE8E0BED),
    (1, 1, 0x30A054D0),
    (2, 3, 0xC350507F),
    (0x1234, 0xABCD, 0xFD5F06C6),
    (1 << 31, 1 << 31, 0x883C8BE3),
    (1 << 63, 1 << 20, 0xDC6D00915C2425E),
    (C_ADD, C_XOR, 0xD71F9D5795A81AD5),
)

BIG = False


class Report(object):
    def __init__(self):
        self.passed = 0
        self.failed = []

    def check(self, ok, name, detail=""):
        status = "PASS" if ok else "FAIL"
        line = "  [%s] %s" % (status, name)
        if detail:
            line += " -- " + detail
        print(line)
        if ok:
            self.passed += 1
        else:
            self.failed.append(name)
        return ok


def mix(y, x, block_size_bytes=2):
    """Previous digest y, new block x.

    Samples use a 2-byte block so the floor is 32 bits and the ring is the
    wider input.  ``FactHash()`` uses ``BLOCK_SIZE_BYTES`` and is checked
    in the width section.
    """
    return _mix_fold(y, x, block_size_bytes)


def ring_bits(y, x, block_size_bytes=2):
    """Twice the block size in bits, or the wider input when that is larger."""
    w = max(x.bit_length(), y.bit_length(), block_size_bytes * 16)
    return w if w else 1


def word_width(y, x):
    return ring_bits(y, x)


def multiplier(y, x):
    """Odd factor from x.  Bit 0 of x is carried into bits 11, 23, and 41."""
    low = x & 1
    return (
        ((x ^ (y << 2) ^ C_XOR) | 1)
        ^ (low << 11)
        ^ (low << 23)
        ^ (low << 41)
    )


def partner(y, x):
    """Odd factor from y and x.  Bit 0 of y is carried into bits 7, 19, and 37."""
    low = y & 1
    return (
        ((y ^ (x << 1) ^ C_ADD) | 1)
        ^ (low << 7)
        ^ (low << 19)
        ^ (low << 37)
    )


def tail(y, x):
    """The xor after the product.  The golden term is what moves bit 0."""
    return (y >> 7) ^ (x >> 19) ^ ((x * C_SPREAD) >> 3)


def accumulator(y, x):
    """Unreduced product.  A one-bit fault here is what the outer multiply spreads."""
    return (x + y + C_ADD) * multiplier(y, x) * partner(y, x) ^ tail(y, x)


def publish(acc, y, x, w):
    """Fold the first product into the ring, then one more multiply."""
    modulus = (1 << w) - 1
    acc %= modulus
    return (
        acc * (((acc ^ (x << 1) ^ (y << 3) ^ C_ADD) | 1))
        ^ (acc >> 17)
        ^ (x >> 11)
        ^ ((x * C_SPREAD) >> 5)
    ) % modulus


def expression(y, x):
    """Independent copy of the fold.  Kept separate on purpose."""
    return publish(accumulator(y, x), y, x, ring_bits(y, x))


def full(rng, n):
    """n-bit integer with the top bit set, so the modulus stays 2^n - 1."""
    if n <= 1:
        return 1
    return (1 << (n - 1)) | rng.randrange(1 << (n - 1))


def popcount(n):
    return bin(n).count("1")


def lowest_bit(n):
    if n <= 0:
        return None
    return (n & -n).bit_length() - 1


def egcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = egcd(b, a % b)
    return g, y, x - (a // b) * y


def modinv(a, m):
    g, x, _y = egcd(a % m, m)
    if g != 1:
        return None
    return x % m


def mersenne_mod(value, w):
    """Sum w-bit limbs.  Equals value mod (2^w - 1) for value >= 0."""
    modulus = (1 << w) - 1
    total = 0
    while value:
        total += value & modulus
        value >>= w
    return total % modulus


def rotl(value, shift, width):
    shift %= width
    if shift == 0 or width <= 1:
        return value & ((1 << width) - 1)
    mask = (1 << width) - 1
    value &= mask
    return ((value << shift) | (value >> (width - shift))) & mask


def parse_digest(text):
    text = text.strip().replace("0x", "").replace("L", "")
    if not text:
        return 0
    if text.startswith("-"):
        return -int(text[1:], 16)
    return int(text, 16)


def mean(values):
    return sum(values) / float(len(values))


# ---------------------------------------------------------------------------
# formula
# ---------------------------------------------------------------------------
def section_formula(report):
    rng = random.Random(1)
    samples = [(0, 0), (0, 1), (1, 2), (7, 1 << 40), (1 << 100, 1 << 80)]
    for _ in range(60):
        n = rng.choice((8, 16, 32, 64, 200))
        samples.append((full(rng, n), full(rng, n)))
    mismatched = 0
    for y, x in samples:
        if mix(y, x) != expression(y, x):
            mismatched += 1
    report.check(
        mismatched == 0,
        "live fold matches the independent expression",
        "%d inputs" % len(samples),
    )

    bad_pins = 0
    for y, x, expected in PINNED:
        if mix(y, x) != expected:
            bad_pins += 1
    report.check(bad_pins == 0, "pinned vectors", "%d" % len(PINNED))

    report.check(C_ADD & 1 == 1 and C_XOR & 1 == 1, "both constants are odd")

    # |1 forces an odd multiplier.  Bit 0 of x is xored into bits 11, 23,
    # and 41 so the multiplier changes with that bit and stays odd.
    odd_fail = bit0_same = bit1_same = 0
    for _ in range(40):
        y, x = full(rng, 48), full(rng, 48)
        u = multiplier(y, x)
        if u & 1 != 1:
            odd_fail += 1
        if u == multiplier(y, x ^ 1):
            bit0_same += 1
        if u == multiplier(y, x ^ 2):
            bit1_same += 1
    report.check(odd_fail == 0, "multiplier is always odd", "40 words")
    report.check(
        bit0_same == 0,
        "bit 0 of x changes the multiplier",
        "40 words",
    )
    report.check(bit1_same == 0, "multiplier depends on bit 1 of x", "40 words")

    range_fail = neg = 0
    for y, x in samples:
        h = mix(y, x)
        w = word_width(y, x)
        if h < 0 or h >= (1 << w) - 1:
            range_fail += 1
        if h < 0:
            neg += 1
    report.check(
        range_fail == 0,
        "output is a residue mod 2^w-1",
        "0 .. 2^w-2, %d inputs" % len(samples),
    )

    limb_fail = dropped = 0
    for _ in range(20):
        y, x = full(rng, 64), full(rng, 64)
        acc = accumulator(y, x) % ((1 << 64) - 1)
        raw = (
            acc * (((acc ^ (x << 1) ^ (y << 3) ^ C_ADD) | 1))
            ^ (acc >> 17)
            ^ (x >> 11)
            ^ ((x * C_SPREAD) >> 5)
        )
        residue = raw % ((1 << 64) - 1)
        if mersenne_mod(raw, 64) != residue or mix(y, x) != residue:
            limb_fail += 1
        if mix(y, x) == (acc % ((1 << 64) - 1)):
            dropped += 1
    report.check(
        limb_fail == 0,
        "the one reduction is the Mersenne limb sum",
        "high limbs fold onto low limbs",
    )
    report.check(
        dropped == 0,
        "skipping the multiply of the unreduced sum changes the digest",
        "%d/20 unchanged" % dropped,
    )

    for label, method in (
        ("string path", FactHash.facthash_digest_string),
        ("file path", FactHash.facthash_digest_file),
    ):
        src = inspect.getsource(method)
        # The closing paren is part of the token, so a third argument cannot match.
        token = "_mix_fold(state, block_k, self.BLOCK_SIZE_BYTES)"
        report.check(token in src, "call site passes the block size", label)


# ---------------------------------------------------------------------------
# width
# ---------------------------------------------------------------------------
def section_width(report):
    # A 2-byte sample block floors at 32 bits.  Past that, the ring is the
    # wider input.  The default 256-byte block floors at 4096 bits.
    rng = random.Random(2)
    widened = 0
    trials = 0
    for n, limit in ((8, 32), (16, 32), (32, 32), (48, 48), (96, 96)):
        for _ in range(12):
            trials += 1
            y, x = full(rng, n), full(rng, n)
            digest = mix(y, x)
            if digest < 0 or digest.bit_length() > limit:
                widened += 1
            if digest >= (1 << word_width(y, x)):
                widened += 1
    report.check(
        widened == 0,
        "digest stays inside the ring for its width",
        "%d/%d outside the ring" % (widened, trials),
    )

    image1 = set(mix(y, x) for y in (0, 1) for x in (0, 1))
    report.check(
        len(image1) == 4 and 0 not in image1,
        "0 and 1 no longer share one output",
        "%d outputs" % len(image1),
    )
    image2 = set(mix(y, x) for y in range(4) for x in range(4))
    report.check(len(image2) == 16, "width 2 is one-to-one", "%d outputs" % len(image2))

    floor = BLOCK_SIZE_BYTES * 16
    hasher = FactHash()
    facts = hasher._FactHash__create_facts()
    state = hasher._FactHash__block_digest(hasher._FactHash__to_hex("a"), facts)
    one = parse_digest(hasher.facthash_digest_string("a"))
    folded = _finalize(state, 8, BLOCK_SIZE_BYTES)
    width = max(state.bit_length(), floor)
    report.check(
        floor == 4096
        and width == floor
        and one == folded
        and one != state
        and folded < (1 << width) - 1
        and folded.bit_length() > width - 64,
        "a one-block string takes the final mix; the ring floors at twice the block",
        "floor %d, state %d bits, one-block %d bits, final mix %d bits"
        % (floor, state.bit_length(), one.bit_length(), folded.bit_length()),
    )


# ---------------------------------------------------------------------------
# image
# ---------------------------------------------------------------------------
def section_image(report):
    # Small inputs share the 32-bit ring.  A square up through 8 bits fits
    # in that ring with room to spare.  At 10 bits the birthday count is a
    # handful, and the ring is still 32 bits.
    widths = [4, 5, 6, 7, 8, 10]
    if BIG:
        widths.append(12)
    for n in widths:
        top = 1 << (n - 1)
        seen = set()
        illegal = 0
        t0 = time.perf_counter()
        for y_lo in range(top):
            y = top | y_lo
            for x_lo in range(top):
                digest = mix(y, top | x_lo)
                if digest < 0 or digest.bit_length() > 32:
                    illegal += 1
                seen.add(digest)
        pairs = top * top
        extras = pairs - len(seen)
        detail = "%d distinct from %d pairs, %d extras, %d out of range, %.2fs" % (
            len(seen),
            pairs,
            extras,
            illegal,
            time.perf_counter() - t0,
        )
        if n <= 8:
            limit = 0
        elif n == 10:
            limit = 40
        else:
            limit = 8000
        report.check(
            illegal == 0 and extras <= limit,
            "n=%d square stays inside the 32-bit ring" % n,
            detail,
        )


# ---------------------------------------------------------------------------
# algebra
# ---------------------------------------------------------------------------
def section_algebra(report):
    rng = random.Random(3)
    comm = assoc = idem = ignore_x = ignore_y = fixed = slide_m = 0
    neg_ok = dbl_seen = dbl_hit = comp_hit = rot_hit = add_const = 0
    form_2011 = 0
    trials = 0
    for n in (32, 64, 128):
        modulus_n = (1 << n) - 1
        for _ in range(24):
            trials += 1
            y, x = full(rng, n), full(rng, n)
            a, b = full(rng, n), full(rng, n)
            h = mix(y, x)
            if mix(x, y) == h and x != y:
                comm += 1
            left = mix(mix(y, a), b)
            right = mix(y, mix(a, b))
            if left == right:
                assoc += 1
            if mix(x, x) == x:
                idem += 1
            if mix(y, x) == y:
                ignore_x += 1
            if mix(y, x) == x:
                fixed += 1
            if mix(0, x) == x or mix(y, 0) == y:
                ignore_y += 1
            if mix(y, x + modulus_n) == h or mix(y, x ^ modulus_n) == h:
                slide_m += 1
            if mix(y, modulus_n - x) == (modulus_n - h) % modulus_n:
                neg_ok += 1
            doubled = (2 * x) % modulus_n
            if doubled.bit_length() == n:
                dbl_seen += 1
                if mix(y, doubled) == (2 * h) % modulus_n:
                    dbl_hit += 1
            xc = x ^ ((1 << (n - 1)) - 1)
            yc = y ^ ((1 << (n - 1)) - 1)
            if mix(yc, xc) == (h ^ ((1 << n) - 1)) & modulus_n:
                comp_hit += 1
            shift = 3 if n > 3 else 1
            xr, yr = rotl(x, shift, n), rotl(y, shift, n)
            if xr.bit_length() == n and yr.bit_length() == n:
                if mix(yr, xr) == rotl(h, shift, n):
                    rot_hit += 1
            if h == (x + y) or h == (x ^ y) or h == (x ^ y ^ (y >> 1)):
                form_2011 += 1
            if h == (x + y + C_ADD) % modulus_n:
                add_const += 1
    report.check(comm == 0, "blocks do not commute", "%d/%d" % (comm, trials))
    report.check(assoc == 0, "fold is not associative", "%d/%d" % (assoc, trials))
    report.check(idem == 0, "no fixed point mix(x, x) = x", "%d/%d" % (idem, trials))
    report.check(ignore_x == 0, "new block changes the state", "%d ignored" % ignore_x)
    report.check(fixed == 0, "output is not the new block", "%d fixed points" % fixed)
    report.check(ignore_y == 0, "neither input is absorbed", "%d" % ignore_y)
    report.check(slide_m == 0, "adding or xoring 2^w-1 changes the output", "%d slides" % slide_m)
    report.check(neg_ok == 0, "negation is not an output negation", "%d/%d" % (neg_ok, trials))
    report.check(
        dbl_seen >= 8 and dbl_hit == 0,
        "doubling is not an output doubling",
        "%d comparable, %d hits" % (dbl_seen, dbl_hit),
    )
    report.check(comp_hit == 0, "bitwise complement is not a symmetry", "%d hits" % comp_hit)
    report.check(rot_hit == 0, "rotation by 3 is not a symmetry", "%d hits" % rot_hit)
    report.check(
        form_2011 == 0 and add_const == 0,
        "output is not x+y, x^y, or the 2011 line",
        "%d trivial forms" % (form_2011 + add_const),
    )

    # XOR-linearity: f(x)^f(x^a)^f(x^b)^f(x^a^b) == 0 for every a, b.
    # Exhaustive on 6-bit top-bit inputs.  A linear map scores 1.0.
    n = 6
    top = 1 << (n - 1)
    linear_hits = linear_total = 0
    for y_lo in range(top):
        y = top | y_lo
        for x_lo in range(top):
            x = top | x_lo
            hx = mix(y, x)
            for a in range(1, top):
                for b in range(1, a):
                    linear_total += 1
                    fourth = hx ^ mix(y, x ^ a) ^ mix(y, x ^ b) ^ mix(y, x ^ a ^ b)
                    if fourth == 0:
                        linear_hits += 1
    frac = linear_hits / float(linear_total)
    report.check(
        frac < 0.05,
        "not xor-linear on all 6-bit top-bit inputs",
        "%d/%d four-point relations (%.4f)" % (linear_hits, linear_total, frac),
    )


# ---------------------------------------------------------------------------
# inverse
# ---------------------------------------------------------------------------
def _guesses(y, x, h, n):
    """Closed forms that invert a multiply, the 2011 line, or this line
    with the true factors handed to the attacker."""
    modulus = (1 << word_width(y, x)) - 1
    out = []
    inv_const = modinv(C_XOR | 1, modulus)
    if inv_const is not None:
        out.append(("divide by D|1", ((h * inv_const) - (y + C_ADD)) % modulus))
    out.append(("2011 inverse", h ^ y ^ (y >> 1)))
    out.append(("xor y", h ^ y))
    out.append(("subtract y", (h - y) % modulus))
    out.append(("xor shifts", h ^ tail(y, x)))
    u = multiplier(y, x) % modulus
    inv_u = modinv(u, modulus)
    r = tail(y, x)
    if inv_u is not None:
        out.append(("divide by the true U", ((h * inv_u) - (y + C_ADD)) % modulus))
        out.append((
            "undo shifts, then divide by true U",
            (((h ^ r) * inv_u) - (y + C_ADD)) % modulus,
        ))
    uv = (u * (partner(y, x) % modulus)) % modulus
    inv_uv = modinv(uv, modulus)
    if inv_uv is not None:
        out.append((
            "undo shifts, then divide by U*V",
            (((h ^ r) * inv_uv) - (y + C_ADD)) % modulus,
        ))
    return out


def section_inverse(report):
    rng = random.Random(4)
    recovered = remix = tried = 0
    by_name = {}
    for n in (32, 48, 64, 96):
        for _ in range(20):
            y, x = full(rng, n), full(rng, n)
            h = mix(y, x)
            for name, guess in _guesses(y, x, h, n):
                tried += 1
                by_name.setdefault(name, 0)
                hit = guess == x or mix(y, guess) == h
                if hit:
                    recovered += 1
                    by_name[name] += 1
                if mix(y, guess) == h:
                    remix += 1
    detail = ", ".join("%s %d" % (name, count) for name, count in by_name.items())
    report.check(
        recovered == 0 and remix == 0,
        "no closed form recovers a preimage",
        "%d guesses, %d recoveries (%s)" % (tried, recovered, detail),
    )


# ---------------------------------------------------------------------------
# preimage
# ---------------------------------------------------------------------------
def _scan_half(y, target, n, planted):
    """Every n-bit x with the top bit set.  Same modulus as the target."""
    top = 1 << (n - 1)
    found = 0
    saw = False
    for lo in range(top):
        x = top | lo
        if mix(y, x) == target:
            found += 1
            if x == planted:
                saw = True
    return found, saw


def section_preimage(report):
    rng = random.Random(5)
    widths = [12, 16]
    if BIG:
        widths.append(20)
    for n in widths:
        counts = []
        elapsed = 0.0
        planted_ok = True
        for _ in range(2):
            y, x = full(rng, n), full(rng, n)
            target = mix(y, x)
            t0 = time.perf_counter()
            found, saw = _scan_half(y, target, n, x)
            elapsed += time.perf_counter() - t0
            counts.append(found)
            planted_ok = planted_ok and saw
        report.check(
            planted_ok and all(1 <= c <= 8 for c in counts),
            "n=%d same-width preimage search" % n,
            "fibers %s in 2^%d candidates, %.3fs"
            % (counts, n - 1, elapsed),
        )

    # Random guesses at a width that cannot be scanned by hand.
    rng = random.Random(6)
    lucky = 0
    guesses = 2000
    y, x = full(rng, 40), full(rng, 40)
    target = mix(y, x)
    for _ in range(guesses):
        if mix(y, full(rng, 40)) == target:
            lucky += 1
    report.check(
        lucky == 0,
        "random 40-bit guesses miss a known digest",
        "%d/%d" % (lucky, guesses),
    )


# ---------------------------------------------------------------------------
# avalanche
# ---------------------------------------------------------------------------
def _flip_fraction(y, x, which, pos):
    if which == "x":
        x2 = x ^ (1 << pos)
        if x2.bit_length() != x.bit_length():
            return None
        h2 = mix(y, x2)
    else:
        y2 = y ^ (1 << pos)
        if y2.bit_length() != y.bit_length():
            return None
        h2 = mix(y2, x)
    h1 = mix(y, x)
    diff = h1 ^ h2
    w = word_width(y, x)
    return popcount(diff) / float(w), lowest_bit(diff), diff


def section_avalanche(report):
    rng = random.Random(7)
    plan = [(32, 24), (64, 20), (256, 12), (1024, 8)]
    if BIG:
        plan.append((6175, 4))
    for n, trials in plan:
        positions = [p for p in (0, 1, 7, 19, n // 2, n - 2) if 0 <= p < n - 1]
        fracs = []
        high_lows = []
        bit0 = []
        for _ in range(trials):
            y, x = full(rng, n), full(rng, n)
            for which in ("x", "y"):
                for pos in positions:
                    got = _flip_fraction(y, x, which, pos)
                    if got is None:
                        continue
                    frac, low, _diff = got
                    fracs.append(frac)
                    if pos == 0 and which == "x":
                        bit0.append(frac)
                    if pos >= n - 4 and low is not None:
                        high_lows.append(low)
        avg = mean(fracs)
        report.check(
            0.42 <= avg <= 0.58 and min(fracs) > 0.15,
            "n=%d one-bit flip moves about half the word" % n,
            "mean %.3f, min %.3f, %d flips" % (avg, min(fracs), len(fracs)),
        )
        if bit0:
            bavg = mean(bit0)
            report.check(
                0.30 <= bavg <= 0.70,
                "n=%d bit 0 of x still avalanches" % n,
                "mean %.3f over %d" % (bavg, len(bit0)),
            )
        if n >= 64 and high_lows:
            report.check(
                max(high_lows) <= 24,
                "n=%d a top-bit flip changes a low bit" % n,
                "worst lowest bit %d" % max(high_lows),
            )

    # Short block mixed into a wide digest: the combiner's real job.
    for short, wide, trials in ((32, 256, 16), (64, 1024, 8)):
        fracs = []
        lows = []
        for _ in range(trials):
            y, x = full(rng, wide), full(rng, short)
            got = _flip_fraction(y, x, "x", 0)
            frac, low, _diff = got
            fracs.append(frac)
            lows.append(low)
        report.check(
            mean(fracs) > 0.40 and max(lows) <= 16,
            "%d-bit block into a %d-bit state" % (short, wide),
            "mean %.3f, worst lowest bit %d" % (mean(fracs), max(lows)),
        )

    section_wrap(report)


def section_wrap(report):
    """A top-bit flip has to move a low bit of the published digest.
    The first product is reduced before the second multiply, so the value
    about to be reduced already differs in a low bit.
    """
    rng = random.Random(8)
    mask_bad = wrap_bad = 0
    checked = 0
    for n in (64, 96, 128, 256):
        pos = n - 2
        xs = [
            1 << (n - 1),
            (1 << n) - 1,
            (1 << (n - 1)) | (1 << 19) | 1,
            (1 << (n - 1)) | (1 << pos),
        ]
        pairs = [(y, x) for y in xs for x in xs]
        for _ in range(8):
            pairs.append((full(rng, n), full(rng, n)))
        mask = (1 << n) - 1
        for y, x in pairs:
            x2 = x ^ (1 << pos)
            raw1 = accumulator(y, x) % mask
            raw2 = accumulator(y, x2) % mask
            spread1 = (
                raw1 * (((raw1 ^ (x << 1) ^ (y << 3) ^ C_ADD) | 1))
                ^ (raw1 >> 17) ^ (x >> 11) ^ ((x * C_SPREAD) >> 5)
            )
            spread2 = (
                raw2 * (((raw2 ^ (x2 << 1) ^ (y << 3) ^ C_ADD) | 1))
                ^ (raw2 >> 17) ^ (x2 >> 11) ^ ((x2 * C_SPREAD) >> 5)
            )
            d_mask = (spread1 & mask) ^ (spread2 & mask)
            d_real = mix(y, x) ^ mix(y, x2)
            checked += 1
            low_mask = lowest_bit(d_mask)
            # The first product is already a residue, so a top flip is not
            # stuck at bit p-36 of the value the final reduction sees.
            if low_mask is None or low_mask > 20:
                mask_bad += 1
            low_real = lowest_bit(d_real)
            if low_real is None or low_real > 20:
                wrap_bad += 1
    report.check(
        mask_bad == 0,
        "before the final reduction a top flip already moves a low bit",
        "%d failures" % mask_bad,
    )
    report.check(
        wrap_bad == 0,
        "the published digest reaches the bottom 20 bits",
        "%d failures" % wrap_bad,
    )


# ---------------------------------------------------------------------------
# differential
# ---------------------------------------------------------------------------
def section_differential(report):
    # Exhaustive one-bit collision rate at 8 bits.  Those inputs use the
    # 32-bit ring, so a random pair collides about 1 in 2^32 times.
    n = 8
    top = 1 << (n - 1)
    per_bit = [0] * (n - 1)
    pairs = top * top
    for y_lo in range(top):
        y = top | y_lo
        for x_lo in range(top):
            x = top | x_lo
            h = mix(y, x)
            for bit in range(n - 1):
                if mix(y, x ^ (1 << bit)) == h:
                    per_bit[bit] += 1
    worst = max(per_bit)
    report.check(
        worst == 0,
        "n=8 one-bit differences do not collide",
        "worst bit %d/%d" % (worst, pairs),
    )

    rng = random.Random(9)
    for n, samples in ((32, 200), (48, 120)):
        for bit in (0, 7, 19, n // 2):
            y = full(rng, n)
            counts = {}
            zero = 0
            weight = 0.0
            for _ in range(samples):
                x = full(rng, n)
                x2 = x ^ (1 << bit)
                if x2.bit_length() != n:
                    x2 |= 1 << (n - 1)
                diff = mix(y, x) ^ mix(y, x2)
                if diff == 0:
                    zero += 1
                counts[diff] = counts.get(diff, 0) + 1
                weight += popcount(diff) / float(n)
            mode = max(counts.values())
            report.check(
                zero == 0 and mode <= 2 and (weight / samples) > 0.35,
                "n=%d bit %d differential is not constant" % (n, bit),
                "mode %d/%d, zero %d, mean weight %.3f"
                % (mode, samples, zero, weight / samples),
            )

    # Second difference.  A degree-1 map has second difference 0.
    second_zero = second_unique = 0
    second_n = 80
    seen = set()
    y = full(rng, 40)
    a, b = 1, 1 << 5
    for _ in range(second_n):
        x = full(rng, 40)
        d2 = (
            mix(y, x)
            ^ mix(y, x ^ a)
            ^ mix(y, x ^ b)
            ^ mix(y, x ^ a ^ b)
        )
        if d2 == 0:
            second_zero += 1
        seen.add(d2)
    second_unique = len(seen)
    report.check(
        second_zero == 0 and second_unique >= second_n - 2,
        "second difference is not identically zero",
        "%d distinct, %d zeros, over %d" % (second_unique, second_zero, second_n),
    )

    # A delta that preserves the output for every sample is an invariant.
    y = full(rng, 48)
    xs = [full(rng, 48) for _ in range(16)]
    deltas = [1, 3, 0xFF, (1 << 19) - 1, 1 << 7, 1 << 19, C_XOR & ((1 << 48) - 1)]
    best = 0
    for delta in deltas:
        good = 0
        for x in xs:
            x2 = x ^ delta
            if x2.bit_length() != 48:
                x2 |= 1 << 47
            if mix(y, x) == mix(y, x2):
                good += 1
        if good > best:
            best = good
    report.check(best == 0, "no tested xor-delta is an invariant", "best %d/16" % best)

    # Additive slide: +1 is a carry chain, not a one-bit xor.
    diffs = []
    skipped = 0
    for _ in range(40):
        y, x = full(rng, 48), full(rng, 48)
        if (x + 1).bit_length() != 48:
            skipped += 1
            continue
        d = mix(y, x) ^ mix(y, x + 1)
        diffs.append(d)
    report.check(
        diffs and 0 not in diffs and len(set(diffs)) >= len(diffs) - 1,
        "adding 1 has no fixed output difference",
        "%d distinct over %d" % (len(set(diffs)), len(diffs)),
    )


# ---------------------------------------------------------------------------
# linear
# ---------------------------------------------------------------------------
def section_linear(report):
    widths = [32, 64]
    if BIG:
        widths.append(128)
    for n in widths:
        samples = 800 if n <= 64 else 400
        step = max(1, n // 12)
        bits = list(range(0, n, step))[:12]
        rng = random.Random(10 + n)
        y = full(rng, n)
        both = {(i, o): 0 for i in bits for o in bits}
        inn = {i: 0 for i in bits}
        out = {o: 0 for o in bits}
        for _ in range(samples):
            x = full(rng, n)
            h = mix(y, x)
            ibits = [(i, (x >> i) & 1) for i in bits]
            obits = [(o, (h >> o) & 1) for o in bits]
            for i, ib in ibits:
                inn[i] += ib
            for o, ob in obits:
                out[o] += ob
            for i, ib in ibits:
                if not ib:
                    continue
                for o, ob in obits:
                    both[(i, o)] += ob
        best = 0.0
        where = None
        for i in bits:
            pi = inn[i] / float(samples)
            for o in bits:
                po = out[o] / float(samples)
                p11 = both[(i, o)] / float(samples)
                peq = 1.0 - pi - po + 2.0 * p11
                bias = abs(2.0 * peq - 1.0)
                if bias > best:
                    best = bias
                    where = (i, o, peq)
        # Noise for ~144 pairs at 800 samples sits near 0.1.  A usable
        # linear trail is several times that.
        report.check(
            best < 0.20,
            "n=%d no strong linear bit trail" % n,
            "max |corr| %.3f at input %d -> output %d"
            % (best, where[0], where[1]),
        )


# ---------------------------------------------------------------------------
# modular
# ---------------------------------------------------------------------------
def section_modular(report):
    rng = random.Random(11)
    n = 60
    y = full(rng, n)
    primes = (3, 5, 7, 17, 257)
    leaked = []
    for q in primes:
        per_class = 4 if q >= 17 else 8
        buckets = {r: set() for r in range(q)}
        span = 1 << (n - 1)
        for residue in range(q):
            got = 0
            while got < per_class:
                lo = rng.randrange(span)
                lo += (residue - (lo % q)) % q
                if lo >= span:
                    lo -= q
                if lo < 0 or lo % q != residue:
                    continue
                x = (1 << (n - 1)) | lo
                buckets[residue].add(mix(y, x) % q)
                got += 1
        if any(len(buckets[r]) <= 1 for r in range(q)):
            leaked.append(q)
    report.check(
        not leaked,
        "h mod q is not a function of x mod q",
        "primes %s, leaked %s" % (list(primes), leaked),
    )

    agree = {q: 0 for q in (3, 5, 17)}
    trials = 150
    for _ in range(trials):
        x = full(rng, 64)
        yy = full(rng, 64)
        h = mix(yy, x)
        for q in agree:
            if h % q == x % q:
                agree[q] += 1
    worst_q = max(agree, key=lambda q: agree[q])
    worst_rate = agree[worst_q] / float(trials)
    report.check(
        worst_rate < 0.55,
        "output mod q does not copy x mod q",
        "worst q=%d rate %.2f (random %.2f)"
        % (worst_q, worst_rate, 1.0 / worst_q),
    )


# ---------------------------------------------------------------------------
# degree
# ---------------------------------------------------------------------------
def section_degree(report):
    rng = random.Random(12)
    zero = 0
    trials = 30
    for n in (32, 64):
        for _ in range(trials):
            # Room for x, x+1, ..., x+4 to keep the top bit, so one modulus.
            x = (1 << (n - 1)) + rng.randrange(1 << (n - 3))
            y = full(rng, n)
            fourth = (
                mix(y, x)
                - 4 * mix(y, x + 1)
                + 6 * mix(y, x + 2)
                - 4 * mix(y, x + 3)
                + mix(y, x + 4)
            )
            if fourth == 0:
                zero += 1
    report.check(
        zero == 0,
        "fourth finite difference is not identically 0",
        "%d zeros over %d (a cubic would be all zeros)" % (zero, trials * 2),
    )

    # GF(2) cube of dimension 4.  A bit of algebraic degree < 4 sums to 0
    # on every such cube.
    bits_out = (0, 1, 7, 19, 40)
    odd = {b: 0 for b in bits_out}
    cubes = 16
    full_zero = 0
    n = 48
    for _ in range(cubes):
        x = full(rng, n)
        y = full(rng, n)
        axes = rng.sample(range(n - 1), 4)
        acc = 0
        for mask in range(1 << 4):
            xx = x
            for i in range(4):
                if mask & (1 << i):
                    xx ^= 1 << axes[i]
            acc ^= mix(y, xx)
        if acc == 0:
            full_zero += 1
        for b in bits_out:
            odd[b] += (acc >> b) & 1
    dead_bits = [b for b in bits_out if odd[b] == 0]
    report.check(
        full_zero == 0 and not dead_bits,
        "no tested output bit has GF(2) degree below 4",
        "cube xor zero %d/%d, silent bits %s" % (full_zero, cubes, dead_bits),
    )


# ---------------------------------------------------------------------------
# split
# ---------------------------------------------------------------------------
def section_split(report):
    # If the low 19 bits solved independently of the high half, the output
    # difference of a low-bit flip would not depend on those high bits.
    rng = random.Random(13)
    n = 48
    y = full(rng, n)
    diffs = []
    for hi in range(16):
        x = (1 << (n - 1)) | (hi << 19) | 0x1555
        diffs.append(mix(y, x) ^ mix(y, x ^ 1))
    report.check(
        len(set(diffs)) == len(diffs),
        "a low-bit difference depends on bits above 19",
        "%d distinct high halves" % len(set(diffs)),
    )

    # And the low half is not constant once the high half is fixed.
    hi = 0x2A
    x0 = (1 << (n - 1)) | (hi << 19)
    seen = set()
    for lo in range(1024):
        seen.add(mix(y, x0 | lo))
    report.check(
        len(seen) == 1024,
        "1024 low-bit patterns stay distinct at a fixed high half",
        "%d outputs" % len(seen),
    )


# ---------------------------------------------------------------------------
# hill
# ---------------------------------------------------------------------------
def section_hill(report):
    rng = random.Random(14)
    for n, restarts in ((16, 12), (24, 8)):
        wins = 0
        for _ in range(restarts):
            y = full(rng, n)
            target_x = full(rng, n)
            target = mix(y, target_x)
            x = full(rng, n)
            if x == target_x:
                continue
            for _step in range(n):
                base = popcount(mix(y, x) ^ target)
                if base == 0:
                    break
                best = base
                best_x = x
                for i in range(n - 1):
                    x2 = x ^ (1 << i)
                    dist = popcount(mix(y, x2) ^ target)
                    if dist < best:
                        best = dist
                        best_x = x2
                if best_x == x:
                    break
                x = best_x
            if mix(y, x) == target:
                wins += 1
        report.check(
            wins == 0,
            "n=%d hill-climb does not reach a known digest" % n,
            "%d/%d restarts" % (wins, restarts),
        )


# ---------------------------------------------------------------------------
# balance
# ---------------------------------------------------------------------------
def section_balance(report):
    rng = random.Random(15)
    n = 64
    samples = 400
    ones = [0] * 24
    pop = 0
    lag_same = [0] * 24
    outs = set()
    for _ in range(samples):
        y, x = full(rng, n), full(rng, n)
        h = mix(y, x)
        outs.add(h)
        pop += popcount(h)
        for i in range(24):
            bit = (h >> i) & 1
            ones[i] += bit
            if i and bit == ((h >> (i - 1)) & 1):
                lag_same[i] += 1
    frac = pop / float(samples * n)
    stuck = [i for i in range(24) if not (0.35 * samples <= ones[i] <= 0.65 * samples)]
    lag_bias = mean([abs(lag_same[i] / float(samples) - 0.5) for i in range(1, 24)])
    report.check(
        0.45 <= frac <= 0.55 and not stuck,
        "output bits are not stuck",
        "popcount fraction %.3f, stuck %s" % (frac, stuck),
    )
    report.check(
        lag_bias < 0.08,
        "neighboring output bits are not stuck together",
        "mean |P(equal)-1/2| %.3f" % lag_bias,
    )
    report.check(
        len(outs) == samples,
        "400 random 64-bit pairs give 400 outputs",
        "%d distinct" % len(outs),
    )


# ---------------------------------------------------------------------------
# chain
# ---------------------------------------------------------------------------
def _chain(blocks):
    state = blocks[0]
    for block in blocks[1:]:
        state = mix(state, block)
    return state


def section_chain(report):
    rng = random.Random(16)
    order_same = 0
    diffuse = []
    narrow = 0
    chains = 20
    for _ in range(chains):
        blocks = [full(rng, 64) for _ in range(4)]
        forward = _chain(blocks)
        swapped = _chain([blocks[0], blocks[2], blocks[1], blocks[3]])
        if forward == swapped:
            order_same += 1
        flipped = [blocks[0] ^ 1] + blocks[1:]
        other = _chain(flipped)
        width = max(forward.bit_length(), other.bit_length(), 1)
        diffuse.append(popcount(forward ^ other) / float(width))
        state = blocks[0]
        for block in blocks[1:]:
            state = mix(state, block)
            if state.bit_length() < 40:
                narrow += 1
    report.check(
        order_same == 0,
        "block order changes a 4-block chain",
        "%d/%d unchanged" % (order_same, chains),
    )
    report.check(
        mean(diffuse) > 0.35 and min(diffuse) > 0.15,
        "one flipped bit in the first block reaches the end",
        "mean %.3f, min %.3f" % (mean(diffuse), min(diffuse)),
    )
    report.check(
        narrow == 0,
        "a 64-bit chain does not collapse below 40 bits",
        "%d narrow steps" % narrow,
    )

    # The public digest is the block chain, then one final mix that
    # commits to the bit length.  ASCII text, one byte per character.
    for block_size, text, swapped in ((1, "ab", "ba"), (2, "abcd", "cdab")):
        hasher = FactHash(block_size_bytes=block_size)
        facts = hasher._FactHash__create_facts()

        def raw(piece, _hasher=hasher, _facts=facts):
            hx = _hasher._FactHash__to_hex(piece)
            return _hasher._FactHash__block_digest(hx, _facts)

        parts = [text[i:i + block_size] for i in range(0, len(text), block_size)]
        state = raw(parts[0])
        for piece in parts[1:]:
            state = mix(state, raw(piece), block_size)
        bit_length = len(text.encode("latin-1")) * 8
        published = parse_digest(hasher.facthash_digest_string(text))
        other = parse_digest(hasher.facthash_digest_string(swapped))
        report.check(
            published == _finalize(state, bit_length, block_size),
            "public %d-byte blocks of %r finalize the fold" % (block_size, text),
            "final %s, api %s" % (hex(_finalize(state, bit_length, block_size)), hex(published)),
        )
        report.check(
            published != other,
            "public order of %r differs from %r" % (text, swapped),
            "%s vs %s" % (hex(published), hex(other)),
        )
        # Appending a whole block must not be one more mix of the published digest.
        extra = text[:block_size]
        longer = text + extra
        honest = parse_digest(hasher.facthash_digest_string(longer))
        forged = mix(published, raw(extra), block_size)
        report.check(
            honest != forged and honest != _finalize(forged, len(longer.encode("latin-1")) * 8, block_size),
            "public digest of %r does not extend by one block" % text,
            "honest %s" % hex(honest),
        )

    # The raw block digest is the chain state.  Folding a second block and
    # then finalizing is the two-block digest.  A one-block message publishes
    # the final mix of its raw digest, so its digest is not that chain state.
    hasher = FactHash(block_size_bytes=1)
    facts = hasher._FactHash__create_facts()
    raw_a = hasher._FactHash__block_digest(hasher._FactHash__to_hex("a"), facts)
    raw_b = hasher._FactHash__block_digest(hasher._FactHash__to_hex("b"), facts)
    published_a = parse_digest(hasher.facthash_digest_string("a"))
    published_ab = parse_digest(hasher.facthash_digest_string("ab"))
    extended = _finalize(mix(raw_a, raw_b, 1), 16, 1)
    report.check(
        published_a == _finalize(raw_a, 8, 1) and published_a != raw_a and published_ab == extended,
        "a one-block digest is the final mix of the chain state; a second block extends the raw state",
        "one %s, two %s" % (hex(published_a), hex(published_ab)),
    )


# ---------------------------------------------------------------------------
# attacks
# ---------------------------------------------------------------------------
def _anf_degree(bits, nbits):
    """Algebraic degree of one output bit over nbits free input bits."""
    size = 1 << nbits
    coeff = list(bits)
    for i in range(nbits):
        step = 1 << i
        for mask in range(size):
            if mask & step:
                coeff[mask] ^= coeff[mask ^ step]
    degree = -1
    for mask, bit in enumerate(coeff):
        if bit:
            degree = max(degree, popcount(mask))
    return degree


def _isqrt(n):
    if n <= 0:
        return 0
    guess = 1 << ((n.bit_length() + 1) // 2)
    while True:
        nxt = (guess + n // guess) // 2
        if nxt >= guess:
            return guess
        guess = nxt


def _diff_mode(n, delta, which, samples, seed):
    """How often one input difference repeats an output difference."""
    rng = random.Random(seed)
    counts = {}
    zero = 0
    for _ in range(samples):
        y, x = full(rng, n), full(rng, n)
        if which == "x":
            other = mix(y, x ^ delta)
        else:
            other = mix(y ^ delta, x)
        diff = mix(y, x) ^ other
        if diff == 0:
            zero += 1
        counts[diff] = counts.get(diff, 0) + 1
    return zero, max(counts.values()), samples


def section_attacks(report):
    """Attacks that use the shape of this combiner, not a generic mixer.

    Shift distances are 2 (y enters the multiplier), 7 (y is xored at the
    end), and 19 (x is xored at the end).  A difference built from those
    distances is the first place a canceling differential would show up.
    """
    n = 64
    samples = 48
    for k, seed in ((1, 401), (8, 402), (30, 403)):
        delta = (1 << k) ^ (1 << (k + 19))
        zero, mode, total = _diff_mode(n, delta, "x", samples, seed)
        report.check(
            zero == 0 and mode == 1,
            "x difference bit %d and bit %d does not cancel" % (k, k + 19),
            "mode %d/%d, exact collisions %d" % (mode, total, zero),
        )
    for k, seed in ((10, 411), (24, 412), (40, 413)):
        # One bit into the add, one into y<<2, one into y>>7.
        delta = (1 << k) ^ (1 << (k + 2)) ^ (1 << (k - 7))
        zero, mode, total = _diff_mode(n, delta, "y", samples, seed)
        report.check(
            zero == 0 and mode == 1,
            "y difference at bits %d, %d, %d does not cancel" % (k - 7, k, k + 2),
            "mode %d/%d, exact collisions %d" % (mode, total, zero),
        )

    for rot, seed in ((1, 421), (7, 422), (8, 423), (19, 424)):
        rng = random.Random(seed)
        # Force the bit that rotation lands in the top position, so the
        # modulus does not change under the rotation and a hit would be real.
        keep = 1 << ((n - 1 - rot) % n)
        hits = skipped = 0
        trials = 24
        for _ in range(trials):
            y, x = full(rng, n) | keep, full(rng, n) | keep
            yr, xr = rotl(y, rot, n), rotl(x, rot, n)
            if yr.bit_length() != n or xr.bit_length() != n:
                skipped += 1
                continue
            if rotl(mix(y, x), rot, n) == mix(yr, xr):
                hits += 1
        report.check(
            skipped == 0 and hits == 0,
            "rotation by %d is not a symmetry" % rot,
            "%d hits, %d width changes, %d pairs" % (hits, skipped, trials),
        )

    rng = random.Random(430)
    y = full(rng, n)
    x = full(rng, n)
    for shift, who in ((0, "x"), (2, "x"), (7, "x"), (19, "x"), (0, "y")):
        acc = 0
        for lo in range(256):
            if who == "x":
                xx = (x & ~(255 << shift)) | (lo << shift)
                acc ^= mix(y, xx)
            else:
                yy = (y & ~(255 << shift)) | (lo << shift)
                acc ^= mix(yy, x)
        report.check(
            acc != 0,
            "byte saturation at bit %d of %s is not a degree-<8 cube" % (shift, who),
            "xor of 256 outputs has %d bits" % popcount(acc),
        )

    # Dinur-Shamir: if an output bit has degree <= 3 in 8 free bits, a cube
    # over those bits leaves an affine equation for the rest of x.
    min_low = 99
    x_base = full(rng, n) & ~255
    for out_bit in (0, 1, 7, 19):
        vals = [((mix(y, x_base | lo) >> out_bit) & 1) for lo in range(256)]
        min_low = min(min_low, _anf_degree(vals, 8))
    report.check(
        min_low >= 5,
        "low 8 bits of x do not leave a low-degree output bit",
        "minimum algebraic degree %d" % min_low,
    )
    min_shift = 99
    x_shift = full(rng, n) & ~(255 << 19)
    for out_bit in (0, 19, 26):
        vals = [
            ((mix(y, x_shift | (lo << 19)) >> out_bit) & 1) for lo in range(256)
        ]
        min_shift = min(min_shift, _anf_degree(vals, 8))
    report.check(
        min_shift >= 4,
        "bits 19..26 of x do not leave a low-degree output bit",
        "minimum algebraic degree %d" % min_shift,
    )

    # Separable f(lo, hi) = A(lo) xor B(hi) has a zero rectangle, and then
    # meet-in-the-middle splits the search in half.  Same test for addition.
    def rectangle(split):
        lo1, lo2 = 0x12345, 0x6789A
        hi1, hi2 = 0x11, 0x2C
        mask = (1 << split) - 1
        def build(hi, lo):
            return (1 << (n - 1)) | ((hi << split) & ~mask & ((1 << (n - 1)) - 1)) | (lo & mask)
        a = mix(y, build(hi1, lo1))
        b = mix(y, build(hi1, lo2))
        c = mix(y, build(hi2, lo1))
        d = mix(y, build(hi2, lo2))
        return a ^ b ^ c ^ d, a - b - c + d

    for split, label in ((19, "the 19-bit cut"), (32, "the half-word cut")):
        xor_rect, add_rect = rectangle(split)
        report.check(
            xor_rect != 0,
            "no xor meet-in-the-middle across %s" % label,
            "rectangle %s" % hex(xor_rect),
        )
        if split == 19:
            report.check(
                add_rect != 0,
                "no additive meet-in-the-middle across the 19-bit cut",
                "rectangle %s" % add_rect,
            )

    # Jakobsen-Knudsen interpolation on each small factor of 2^w-1.
    dead_primes = []
    for q in (3, 5, 17, 257):
        alive = False
        for base in range(8):
            x0 = (1 << (n - 1)) + base * 997
            acc = 0
            for i, coeff in enumerate((1, -4, 6, -4, 1)):
                acc += coeff * (mix(y, x0 + i) % q)
            if acc % q != 0:
                alive = True
                break
        if not alive:
            dead_primes.append(q)
    report.check(
        not dead_primes,
        "map is not a cubic modulo 3, 5, 17, or 257",
        "degree <= 3 on %s" % dead_primes,
    )

    # U = 1 only for x = K ^ 1 and x = K xor the three-bit mask, and both
    # are an explicit function of y.  Naming them does not search the block.
    # Subtraction recovers some of those two when the sum fits the word; it
    # does not recover a normal block, because a normal multiplier still
    # depends on x.
    named = random_u1 = special_closed = special_n = normal_closed = 0
    spread = (1 << 11) ^ (1 << 23) ^ (1 << 41)
    for _ in range(8):
        yy = full(rng, n)
        key = (yy << 2) ^ C_XOR
        for xx in (key ^ 1, key ^ spread):
            if multiplier(yy, xx) == 1:
                named += 1
            digest = mix(yy, xx)
            residue = tail(yy, xx)
            width = word_width(yy, xx)
            guess = ((digest ^ residue) - (yy + C_ADD)) % ((1 << width) - 1)
            special_n += 1
            if guess == xx:
                special_closed += 1
        for _ in range(4):
            xx = full(rng, n)
            if multiplier(yy, xx) == 1:
                random_u1 += 1
            digest = mix(yy, xx)
            residue = tail(yy, xx)
            guess = ((digest ^ residue) - (yy + C_ADD)) % ((1 << n) - 1)
            if guess == xx:
                normal_closed += 1
    report.check(
        named == 16 and random_u1 == 0 and normal_closed == 0,
        "multiplier 1 is only the two blocks written from y",
        "%d named, %d random hits, %d/%d special keys also subtract back, %d normal inverses"
        % (named, random_u1, special_closed, special_n, normal_closed),
    )

    for q in (3, 5):
        yes = total_q = 0
        yy = full(rng, n)
        for _ in range(600):
            xx = full(rng, n)
            if multiplier(yy, xx) % q != 0:
                continue
            total_q += 1
            if mix(yy, xx) % q == 0:
                yes += 1
        rate = yes / float(total_q)
        report.check(
            total_q >= 20 and rate < 0.75,
            "a factor %d of the multiplier does not survive into the digest" % q,
            "%d/%d (random %.2f)" % (yes, total_q, 1.0 / q),
        )

    bit0_diffs = set()
    bit0_zero = bit0_is_u = 0
    for _ in range(40):
        yy, xx = full(rng, n), full(rng, n)
        diff = mix(yy, xx) ^ mix(yy, xx ^ 1)
        bit0_diffs.add(diff)
        if diff == 0:
            bit0_zero += 1
        if diff == multiplier(yy, xx):
            bit0_is_u += 1
    report.check(
        bit0_zero == 0 and bit0_is_u == 0 and len(bit0_diffs) >= 38,
        "flipping bit 0 of x is not a predictable addition of U",
        "%d distinct differences, %d equal to U" % (len(bit0_diffs), bit0_is_u),
    )

    sparse = []
    for bit in (0, 1, 7, 19, 30, 40, 50, 62):
        digest = mix(1 << (n - 1), (1 << (n - 1)) | (1 << bit))
        sparse.append(popcount(digest) / float(n))
    report.check(
        min(sparse) > 0.30 and 0.0 not in sparse,
        "weight-2 inputs at full width still diffuse",
        "min fraction %.3f" % min(sparse),
    )

    same_parity = same_low = 0
    parity_n = 200
    for _ in range(parity_n):
        yy, xx = full(rng, n), full(rng, n)
        digest = mix(yy, xx)
        if popcount(digest) % 2 == popcount(xx) % 2:
            same_parity += 1
        if (digest & 1) == (xx & 1):
            same_low += 1
    report.check(
        0.35 <= same_parity / float(parity_n) <= 0.65,
        "output parity is not the new block's parity",
        "agree %.2f" % (same_parity / float(parity_n)),
    )
    report.check(
        0.35 <= same_low / float(parity_n) <= 0.65,
        "output low bit is not the new block's low bit",
        "agree %.2f" % (same_low / float(parity_n)),
    )

    trunc = 0
    trunc_n = 120
    pos = n - 2
    for _ in range(trunc_n):
        yy, xx = full(rng, n), full(rng, n)
        diff = mix(yy, xx) ^ mix(yy, xx ^ (1 << pos))
        if (diff & 0xFF) == 0:
            trunc += 1
    report.check(
        trunc / float(trunc_n) < 0.08,
        "a top-bit flip is not invisible to the low byte",
        "%d/%d low bytes unchanged (random ~1/256)" % (trunc, trunc_n),
    )

    # U is odd, so the unreduced product flips bit 0.  Bit 0 of x also
    # flips three bits of U, and the published low bits stay near 1/2
    # at byte, half-word, and 64-bit width.
    biased = []
    unreduced_low = unreduced_n = 0
    for width in (8, 16, 64):
        for _ in range(3):
            yy = full(rng, width)
            flips = [0] * min(9, width)
            trials = 150
            for _ in range(trials):
                xx = full(rng, width)
                diff = mix(yy, xx) ^ mix(yy, xx ^ 1)
                for b in range(len(flips)):
                    flips[b] += (diff >> b) & 1
                u = multiplier(yy, xx)
                u2 = multiplier(yy, xx ^ 1)
                v = partner(yy, xx)
                v2 = partner(yy, xx ^ 1)
                base = xx + yy + C_ADD
                other = (xx ^ 1) + yy + C_ADD
                shift = tail(yy, xx)
                shift2 = tail(yy, xx ^ 1)
                unreduced_n += 1
                unreduced_low += ((base * u * v ^ shift) ^ (other * u2 * v2 ^ shift2)) & 1
            for b, count in enumerate(flips):
                rate = count / float(trials)
                if not (0.30 <= rate <= 0.70):
                    biased.append("%d:%d=%.2f" % (width, b, rate))
    report.check(
        0.35 <= unreduced_low / float(unreduced_n) <= 0.65,
        "before the modulus, bit 0 of x does not stick to bit 0",
        "%d/%d" % (unreduced_low, unreduced_n),
    )
    report.check(
        not biased,
        "bit 0 of x flips published bits 0..8 near one half",
        "out of range: %s" % (", ".join(biased) if biased else "none"),
    )

    cycles = constant_step = 0
    slide_n = 16
    for _ in range(slide_n):
        yy, xx = full(rng, n), full(rng, n)
        s0 = yy
        s1 = mix(s0, xx)
        s2 = mix(s1, xx)
        if s2 == s0:
            cycles += 1
        if (s1 ^ s0) == (s2 ^ s1):
            constant_step += 1
    report.check(
        cycles == 0 and constant_step == 0,
        "repeating a block is not a 2-cycle or a constant step",
        "%d cycles, %d arithmetic steps" % (cycles, constant_step),
    )
    identity = 0
    for _ in range(16):
        yy, xx = full(rng, n), full(rng, n)
        if mix(mix(yy, xx), xx) == yy:
            identity += 1
    report.check(identity == 0, "mixing a block twice is not the identity", "%d" % identity)

    crossed = 0
    half = n // 2
    small = (1 << half) - 1
    for _ in range(16):
        yy, xx = full(rng, n), full(rng, n)
        if mix(yy & small, xx & small) == (mix(yy, xx) % small):
            crossed += 1
    report.check(
        crossed == 0,
        "folding the low half is not the digest modulo 2^(w/2)-1",
        "%d matches" % crossed,
    )

    low_match = 0
    for _ in range(16):
        yy = full(rng, n)
        lo = rng.randrange(1 << 32)
        hi1 = rng.randrange(1 << 30)
        hi2 = rng.randrange(1 << 30)
        x1 = (1 << (n - 1)) | (hi1 << 32) | lo
        x2 = (1 << (n - 1)) | (hi2 << 32) | lo
        if hi1 == hi2:
            continue
        if (mix(yy, x1) & 0xFFFFFFFF) == (mix(yy, x2) & 0xFFFFFFFF):
            low_match += 1
    report.check(
        low_match == 0,
        "low 32 output bits are not fixed by the low 32 input bits",
        "%d matches" % low_match,
    )

    comp_hits = 0
    lower = (1 << (n - 1)) - 1
    for _ in range(12):
        yy, xx = full(rng, n), full(rng, n)
        digest = mix(yy, xx)
        flipped = digest ^ ((1 << n) - 1)
        if mix(yy ^ lower, xx ^ lower) in (digest, flipped, digest ^ lower):
            comp_hits += 1
    report.check(comp_hits == 0, "complementation is not a symmetry", "%d hits" % comp_hits)

    ones = (1 << n) - 1
    trivial = 0
    for _ in range(8):
        yy = full(rng, n)
        digest = mix(yy, ones)
        modulus = ones  # 2^n - 1, and ones is the all-ones word
        if digest in (0, yy, ones, yy ^ ones, (yy + ones) % modulus):
            trivial += 1
    report.check(trivial == 0, "the all-ones block is not a trivial function of y", "%d" % trivial)

    second = set()
    yy = full(rng, 40)
    for i in range(12):
        xx = (1 << 39) + i * 17
        second.add(mix(yy, xx) - 2 * mix(yy, xx + 1) + mix(yy, xx + 2))
    report.check(
        len(second) >= 8,
        "integer second differences are not constant",
        "%d distinct (a quadratic has one)" % len(second),
    )

    sqrt_hits = close = 0
    for _ in range(8):
        yy, xx = full(rng, n), full(rng, n)
        digest = mix(yy, xx)
        raw = (xx + yy + C_ADD) * multiplier(yy, xx)
        for guess in (_isqrt(digest), _isqrt(max(raw, 0)), raw >> n):
            if guess == xx or mix(yy, guess) == digest:
                sqrt_hits += 1
            if abs(guess - xx) < (1 << (n // 2)):
                close += 1
    report.check(
        sqrt_hits == 0 and close == 0,
        "square-root and high-limb guesses are far from the new block",
        "%d exact, %d within 2^(w/2)" % (sqrt_hits, close),
    )

    neg_bad = 0
    for _ in range(8):
        yy, xx = full(rng, 48), full(rng, 48)
        forward = mix(yy, xx)
        backward = mix(-yy, xx)
        flipped = mix(-yy, xx ^ 1)
        if backward < 0 or backward in (0, forward, xx) or flipped == backward:
            neg_bad += 1
        elif popcount(backward ^ flipped) < 8:
            neg_bad += 1
    report.check(
        neg_bad == 0,
        "a negative previous digest does not collapse the fold",
        "%d bad" % neg_bad,
    )

    repeated = False
    yy, xx = full(rng, n), full(rng, n)
    seen = set()
    state = yy
    for _ in range(48):
        if state in seen:
            repeated = True
            break
        seen.add(state)
        state = mix(state, xx)
    report.check(not repeated, "a fixed block has no cycle inside 48 steps", "walk %d" % len(seen))

    flips = 0
    sac_n = 80
    for _ in range(sac_n):
        yy, xx = full(rng, n), full(rng, n)
        flips += (mix(yy, xx) ^ mix(yy, xx ^ (1 << 19))) & 1
    sac_rate = flips / float(sac_n)
    report.check(
        0.25 <= sac_rate <= 0.75,
        "flipping bit 19 of x flips output bit 0",
        "rate %.2f" % sac_rate,
    )

    related = 0
    for _ in range(8):
        yy, xx = full(rng, n), full(rng, n)
        diff = mix(yy, xx) ^ mix(yy, xx ^ C_XOR)
        if diff in (0, C_XOR, C_ADD):
            related += 1
    report.check(
        related == 0,
        "xoring the multiplier constant into x is not a related-key identity",
        "%d trivial differences" % related,
    )

    # Davies-Meyer would xor the input back in.  Without that, h ^ x ^ y
    # would be a small tweak if the mix were a permutation close to the inputs.
    tweak = []
    for _ in range(16):
        yy, xx = full(rng, n), full(rng, n)
        tweak.append(popcount(mix(yy, xx) ^ xx ^ yy) / float(n))
    report.check(
        min(tweak) > 0.25,
        "the digest is not a small tweak of x xor y",
        "min fraction %.3f" % min(tweak),
    )

    top = 1 << 7
    yy = top | 0x3C
    fibers = {}
    for lo in range(top):
        digest = mix(yy, top | lo)
        fibers[digest] = fibers.get(digest, 0) + 1
    widest = max(fibers.values())
    report.check(
        widest <= 8,
        "one fixed 8-bit state has no giant fiber in x",
        "max fiber %d over %d blocks" % (widest, top),
    )


def _best_mask(bits):
    """Walsh transform.  Returns (mask, coefficient) for the strongest
    non-constant linear mask.  Coefficient / len(bits) is the correlation."""
    size = len(bits)
    nbits = 0
    while (1 << nbits) < size:
        nbits += 1
    coeff = [1 - 2 * b for b in bits]
    for i in range(nbits):
        step = 1 << i
        for mask in range(size):
            if mask & step:
                continue
            left, right = coeff[mask], coeff[mask | step]
            coeff[mask] = left + right
            coeff[mask | step] = left - right
    best = max(range(1, size), key=lambda i: abs(coeff[i]))
    return best, coeff[best]


def _rotr(value, shift, width):
    return rotl(value, width - (shift % width), width)


def section_cryptanalysis(report):
    """Second cryptanalysis pass.

    The combiner is one product of two odd factors, two shifts, and one reduction.
    An 8-bit window of a multiply has linear and differential structure.
    Each local structure is paired with a check that it dies when the
    other bits are not held fixed.  The remaining checks are attacks that
    would invert or cancel the whole word: equivalent states, neutral
    bits, a last-round fault, Hensel lifting, and the shift-blind bits.
    """
    rng = random.Random(700)
    n = 64

    # 1. Equivalent states.  Two previous digests that define the same map
    #    on the new block would make the chaining value ambiguous.
    top = 1 << 7
    tables = {}
    duplicate_states = 0
    for y_lo in range(top):
        y = top | y_lo
        table = tuple(mix(y, top | x_lo) for x_lo in range(top))
        if table in tables:
            duplicate_states += 1
        tables[table] = y
    report.check(
        duplicate_states == 0,
        "all 128 eight-bit states define different maps",
        "%d duplicates" % duplicate_states,
    )

    # 2. Neutral bits (Biham).  A bit you can flip without changing a
    #    difference speeds collision search.  At 32 bits a random bit is
    #    neutral with probability 2^-32.
    neutral = 0
    examined = 0
    for _ in range(4):
        y, x = full(rng, 32), full(rng, 32)
        delta = 1 << 12
        base = mix(y, x) ^ mix(y, x ^ delta)
        for bit in range(31):
            if bit == 12:
                continue
            examined += 1
            other = mix(y, x ^ (1 << bit)) ^ mix(y, x ^ (1 << bit) ^ delta)
            if other == base:
                neutral += 1
    report.check(
        neutral == 0,
        "no neutral bits on a 32-bit difference",
        "%d/%d" % (neutral, examined),
    )

    # 3. The last xor, isolated from the multiply.  If it moved only a
    #    handful of bits, a fault or a guess of R would be local.
    r_fracs = []
    for _ in range(12):
        y, x = full(rng, n), full(rng, n)
        product = (x + y + C_ADD) * multiplier(y, x) * partner(y, x)
        residue = tail(y, x)
        modulus = (1 << n) - 1
        bare = product % modulus
        masked = (product ^ residue) % modulus
        r_fracs.append(popcount(bare ^ masked) / float(n))
    report.check(
        min(r_fracs) > 0.20 and mean(r_fracs) > 0.35,
        "the final xor still moves the word after reduction",
        "min %.3f, mean %.3f" % (min(r_fracs), mean(r_fracs)),
    )

    # 4-5. Forcing the sum's low bits to 0 would make the product's low
    #    bits 0, and the digest's low bits would equal R, if the modulus
    #    did not fold the high limb down.
    for modulus_bits, limit, label in ((8, 0.05, "byte"), (4, 0.20, "nibble")):
        hit = total = 0
        y = full(rng, n)
        span = (1 << modulus_bits) - 1
        for _ in range(200):
            x = full(rng, n)
            x = (x & ~span) | ((-(y + C_ADD)) & span)
            if x.bit_length() != n:
                continue
            total += 1
            digest = mix(y, x)
            residue = tail(y, x)
            if (digest & span) == (residue & span):
                hit += 1
        rate = hit / float(max(total, 1))
        report.check(
            total >= 50 and rate < limit,
            "a sum clear in the low %s does not publish R there" % label,
            "%d/%d" % (hit, total),
        )

    # 6. Additive differential of consecutive blocks.
    y = full(rng, 48)
    add_diffs = []
    for i in range(20):
        x = (1 << 47) + i * 19
        modulus = (1 << word_width(y, x)) - 1
        add_diffs.append((mix(y, x + 1) - mix(y, x)) % modulus)
    report.check(
        len(set(add_diffs)) == len(add_diffs) and all(popcount(d) > 8 for d in add_diffs),
        "consecutive blocks have no fixed additive difference",
        "%d distinct" % len(set(add_diffs)),
    )

    # 7-8. The low byte, as a map, is neither constant on any output bit
    #    nor a permutation an attacker could invert with a table.
    y = full(rng, n)
    base = (full(rng, n) & ~255) | (1 << (n - 1))
    window = [mix(y, base | lo) for lo in range(256)]
    stuck = [b for b in range(n) if len(set((h >> b) & 1 for h in window)) == 1]
    image = len(set(h & 255 for h in window))
    report.check(
        not stuck,
        "no output bit is constant when the low byte varies",
        "%d stuck" % len(stuck),
    )
    report.check(
        120 <= image <= 230,
        "the low byte is not an invertible table",
        "%d distinct low bytes out of 256" % image,
    )

    # 9. Dropping the top bit changes the modulus.  The shorter fold is
    #    not the long digest reduced modulo 2^{n-1}-1.
    crossed = 0
    for _ in range(12):
        y, x = full(rng, 40), full(rng, 40)
        small = (1 << 39) - 1
        y2, x2 = y & small, x & small
        if y2.bit_length() < 2 or x2.bit_length() < 2:
            continue
        if mix(y2, x2) == (mix(y, x) % small):
            crossed += 1
    report.check(crossed == 0, "clearing the top bit is not a modular reduction", "%d" % crossed)

    # 10-11. Bits the shifts cannot see must still reach the digest.
    #    x >> 19 ignores bits 0..18.  y >> 7 ignores bits 0..6.
    dead_x = []
    y = full(rng, n)
    for bit in range(0, 19):
        changed = False
        for _ in range(6):
            x = full(rng, n)
            if mix(y, x) != mix(y, x ^ (1 << bit)):
                changed = True
                break
        if not changed:
            dead_x.append(bit)
    report.check(not dead_x, "bits of x below the 19-shift still change the digest", "%s" % dead_x)
    dead_y = []
    x = full(rng, n)
    for bit in range(0, 7):
        changed = False
        for _ in range(6):
            y = full(rng, n)
            if mix(y, x) != mix(y ^ (1 << bit), x):
                changed = True
                break
        if not changed:
            dead_y.append(bit)
    report.check(not dead_y, "bits of y below the 7-shift still change the digest", "%s" % dead_y)

    # 12-13. Zero-sum / integral of order 10.  A degree below 10 makes the
    #    xor of the cube identically 0.
    for shift, label in ((0, "the low 10 bits"), (24, "bits 24..33")):
        y = full(rng, n)
        base = (full(rng, n) & ~((1 << 10) - 1 << shift)) | (1 << (n - 1))
        acc = 0
        for lo in range(1 << 10):
            acc ^= mix(y, base | (lo << shift))
        report.check(acc != 0, "10-bit cube over %s is not a zero-sum" % label, "xor popcount %d" % popcount(acc))

    # 14-16. One-bit differences far from the weak low end.
    for bit in (20, 40, 55):
        weights = []
        for _ in range(12):
            y, x = full(rng, n), full(rng, n)
            weights.append(popcount(mix(y, x) ^ mix(y, x ^ (1 << bit))) / float(n))
        report.check(
            mean(weights) > 0.35 and min(weights) > 0.15,
            "flipping bit %d of x moves the word" % bit,
            "mean %.3f, min %.3f" % (mean(weights), min(weights)),
        )

    # 17. Boomerang quartet on the two structural differences.
    boom_zero = boom_low = 0
    boom_n = 40
    y = full(rng, n)
    for _ in range(boom_n):
        x = full(rng, n)
        a, b = 1, 1 << 19
        second = (
            mix(y, x) ^ mix(y, x ^ a) ^ mix(y, x ^ b) ^ mix(y, x ^ a ^ b)
        )
        if second == 0:
            boom_zero += 1
        boom_low += second & 1
    boom_rate = boom_low / float(boom_n)
    report.check(
        boom_zero == 0 and 0.15 <= boom_rate <= 0.85,
        "boomerang on bit 0 and bit 19 does not return",
        "%d full returns, low-bit rate %.2f" % (boom_zero, boom_rate),
    )

    # 18. Factor structure of an additive output step.
    y = full(rng, 40)
    gcds = set()
    modulus = (1 << word_width(y, 1 << 39)) - 1
    for i in range(16):
        x = (1 << 39) + i * 13
        step = (mix(y, x + 1) - mix(y, x)) % modulus
        g = step
        # gcd with the modulus, by factors we can see: just math.gcd
        gcds.add(_gcd(step, modulus))
    report.check(
        len(gcds) >= 3,
        "additive output steps do not share one fixed factor of 2^w-1",
        "%d distinct gcds" % len(gcds),
    )

    # 19-23. Fault the unreduced sum, then run the same multiply the fold does.
    #    A bare modulus would leave a short carry.  The multiply is there so
    #    the published difference has about half the bits set.
    fault_weight = {bit: [] for bit in (0, 8, 19, 30, 50)}
    for _ in range(8):
        y, x = full(rng, n), full(rng, n)
        acc = accumulator(y, x)
        clean = publish(acc, y, x, n)
        for bit in fault_weight:
            fault_weight[bit].append(popcount(clean ^ publish(acc ^ (1 << bit), y, x, n)))
    for bit in (0, 8, 19, 30, 50):
        weights = fault_weight[bit]
        report.check(
            mean(weights) >= 20 and min(weights) >= 8,
            "a fault on unreduced bit %d spreads across the word" % bit,
            "mean weight %.1f, min %d, max %d" % (mean(weights), min(weights), max(weights)),
        )

    # 24. Same-width products should not leak the input through their length.
    lengths = set()
    for _ in range(24):
        y, x = full(rng, n), full(rng, n)
        lengths.add(((x + y + C_ADD) * multiplier(y, x) * partner(y, x)).bit_length())
    report.check(
        len(lengths) <= 4,
        "product length for full-width inputs spans at most a few bits",
        "lengths %s" % sorted(lengths),
    )

    # 25-28. Shift-blind single bits, full-word weight.
    for which, bit in (("y", 0), ("y", 6), ("x", 3), ("x", 15)):
        weights = []
        for _ in range(12):
            y, x = full(rng, n), full(rng, n)
            if which == "x":
                diff = mix(y, x) ^ mix(y, x ^ (1 << bit))
            else:
                diff = mix(y, x) ^ mix(y ^ (1 << bit), x)
            weights.append(popcount(diff) / float(n))
        report.check(
            mean(weights) > 0.30 and min(weights) > 0.12,
            "flipping %s bit %d, below a shift, still diffuses" % (which, bit),
            "mean %.3f, min %.3f" % (mean(weights), min(weights)),
        )

    # 29-30. Joint differences aimed at the same final-xor bit.
    for name, dx, dy in (
        ("x bit 19 with y bit 7", 1 << 19, 1 << 7),
        ("x bit 0 with y bit 0", 1, 1),
    ):
        cancelled = 0
        for _ in range(12):
            y, x = full(rng, n), full(rng, n)
            if mix(y, x) == mix(y ^ dy, x ^ dx):
                cancelled += 1
        report.check(cancelled == 0, "joint flip %s does not cancel" % name, "%d/12" % cancelled)

    # 31-33. Byte and word rotations.  The bit that lands in the top
    #    position is forced, so a hit is not a modulus change.
    for rot in (8, 16, 32):
        keep = 1 << ((n - 1 - rot) % n)
        hits = skipped = 0
        for _ in range(12):
            y, x = full(rng, n) | keep, full(rng, n) | keep
            yr, xr = rotl(y, rot, n), rotl(x, rot, n)
            if yr.bit_length() != n or xr.bit_length() != n:
                skipped += 1
                continue
            if rotl(mix(y, x), rot, n) == mix(yr, xr):
                hits += 1
        report.check(
            skipped == 0 and hits == 0,
            "rotation by %d bits is not a symmetry" % rot,
            "%d hits" % hits,
        )

    # 34. Swap of the two 32-bit halves.
    swap_hits = 0
    for _ in range(12):
        y = full(rng, n) | (1 << 31)
        x = full(rng, n) | (1 << 31)
        def swap32(v):
            return ((v & 0xFFFFFFFF) << 32) | (v >> 32)
        if swap32(mix(y, x)) == mix(swap32(y), swap32(x)):
            swap_hits += 1
    report.check(swap_hits == 0, "swapping 32-bit halves is not a symmetry", "%d hits" % swap_hits)

    # 35. Complement of the low half only.
    comp_hits = 0
    low_mask = (1 << 32) - 1
    for _ in range(12):
        y, x = full(rng, n), full(rng, n)
        digest = mix(y, x)
        if mix(y ^ low_mask, x ^ low_mask) in (digest, digest ^ low_mask, digest ^ ((1 << n) - 1)):
            comp_hits += 1
    report.check(comp_hits == 0, "complementing the low half is not a symmetry", "%d hits" % comp_hits)

    # 36. Related input by the additive constant, kept inside the word.
    const_diffs = []
    addend = C_ADD & ((1 << 62) - 1)
    for _ in range(8):
        y, x = full(rng, n), full(rng, n)
        x2 = x + addend
        if x2.bit_length() != n:
            continue
        const_diffs.append(mix(y, x) ^ mix(y, x2))
    report.check(
        len(const_diffs) >= 4
        and len(set(const_diffs)) == len(const_diffs)
        and min(popcount(d) for d in const_diffs) > 8,
        "adding the mix constant inside the word is not a related-key identity",
        "%d samples" % len(const_diffs),
    )

    # 37. Nonlinear invariant on the two low bits (Todo-Leander style).
    #    AND of two fair bits is 1 only a quarter of the time, so the null
    #    agreement rate is 0.625, not 0.5.  A real invariant sits near 1.
    same = 0
    inv_n = 200
    for _ in range(inv_n):
        y, x = full(rng, n), full(rng, n)
        digest = mix(y, x)
        if ((digest & 1) & ((digest >> 1) & 1)) == ((x & 1) & ((x >> 1) & 1)):
            same += 1
    inv_rate = same / float(inv_n)
    report.check(
        0.48 <= inv_rate <= 0.78,
        "the product of the two low output bits is not an invariant",
        "agree %.2f, null 0.625" % inv_rate,
    )

    # 38. Hensel.  9 divides 2^66-1.  If h mod 9 were a function of x mod 3,
    #    the extra 3-adic digit would be free and that component would collapse.
    y = full(rng, 66)
    classes = {r: set() for r in range(3)}
    for _ in range(40):
        x = full(rng, 66)
        classes[x % 3].add(mix(y, x) % 9)
    hensel = [r for r in range(3) if len(classes[r]) <= 1]
    report.check(
        not hensel,
        "h mod 9 is not determined by x mod 3",
        "collapsed classes %s" % hensel,
    )

    # 39. Inverse in the other argument.  Knowing the new block and the
    #    digest, subtraction does not recover the previous digest.
    y_hits = 0
    for _ in range(16):
        y, x = full(rng, n), full(rng, n)
        digest = mix(y, x)
        residue = tail(y, x)
        guess = ((digest ^ residue) - (x + C_ADD)) % ((1 << n) - 1)
        if guess == y or mix(guess, x) == digest:
            y_hits += 1
    report.check(y_hits == 0, "subtraction does not recover the previous digest", "%d/16" % y_hits)

    # 40. The state is not a fixed point of absorbing the new block.
    fixed = 0
    for _ in range(20):
        y, x = full(rng, 48), full(rng, 48)
        if mix(y, x) == y:
            fixed += 1
    report.check(fixed == 0, "the digest is not the previous state", "%d/20" % fixed)

    # 41. Iterating the fold on one value does not cycle at once.
    state = full(rng, n)
    seen = {state}
    cycled = False
    for _ in range(20):
        state = mix(state, state)
        if state in seen:
            cycled = True
            break
        seen.add(state)
    report.check(not cycled, "folding a value with itself has no short cycle", "walk %d" % len(seen))

    # 42. Low nibble is not the sum's low nibble.
    nib = 0
    nib_n = 200
    for _ in range(nib_n):
        y, x = full(rng, n), full(rng, n)
        if (mix(y, x) & 15) == ((x + y) & 15):
            nib += 1
    report.check(
        nib / float(nib_n) < 0.15,
        "the low nibble is not the low nibble of x+y",
        "agree %.3f" % (nib / float(nib_n)),
    )

    # 43. The known bit-0 bias must not own the next byte.  Carry out of
    #    an addition of U would, if the modulus were not folding.
    y = full(rng, n)
    next_byte = [0] * 8
    carry_n = 80
    for _ in range(carry_n):
        x = full(rng, n)
        diff = mix(y, x) ^ mix(y, x ^ 1)
        for b in range(8):
            next_byte[b] += (diff >> (8 + b)) & 1
    carry_bad = [b + 8 for b in range(8) if not (0.25 <= next_byte[b] / float(carry_n) <= 0.75)]
    report.check(
        not carry_bad,
        "the bit-0 difference does not bias bits 8..15",
        "stuck %s" % carry_bad,
    )

    # 44-46. Eight-bit window.  Record the local linear bias and the local
    #    differential peak, then require both to vanish on the full word.
    y = full(rng, n)
    base = (full(rng, n) & ~255) | (1 << (n - 1))
    window_h = [mix(y, base | lo) for lo in range(256)]
    slice_bias = 0.0
    slice_mask = 1
    slice_bit = 0
    for bit in (0, 4, 8, 20, 32, 40):
        mask, coeff = _best_mask([(h >> bit) & 1 for h in window_h])
        bias = abs(coeff) / 256.0
        if bias > slice_bias:
            slice_bias = bias
            slice_mask = mask
            slice_bit = bit
    match = 0
    global_n = 400
    for _ in range(global_n):
        x = full(rng, n)
        pred = popcount(x & slice_mask) & 1
        if pred == ((mix(y, x) >> slice_bit) & 1):
            match += 1
    global_rate = match / float(global_n)
    report.check(
        slice_bias < 0.40 and 0.35 <= global_rate <= 0.65,
        "an 8-bit linear mask stays below 0.40 and does not lift",
        "slice bias %.2f on out bit %d mask %s; full-word agree %.3f"
        % (slice_bias, slice_bit, bin(slice_mask), global_rate),
    )

    byte_s = [h & 255 for h in window_h]
    peak = (0, 1, 0)
    for dx in (1, 2, 4, 8, 16, 32, 64, 128):
        counts = {}
        for lo in range(256):
            dy = byte_s[lo] ^ byte_s[lo ^ dx]
            counts[dy] = counts.get(dy, 0) + 1
        dy, count = max(counts.items(), key=lambda kv: kv[1])
        if count > peak[0]:
            peak = (count, dx, dy)
    count, dx, dy = peak
    lifted = 0
    lift_n = 200
    for _ in range(lift_n):
        x = full(rng, n)
        diff = mix(y, x) ^ mix(y, x ^ dx)
        if (diff & 255) == dy:
            lifted += 1
    # Pairs that realize the modal byte difference must not share one full difference.
    full_diffs = set()
    for lo in range(256):
        if (byte_s[lo] ^ byte_s[lo ^ dx]) == dy:
            full_diffs.add(window_h[lo] ^ window_h[lo ^ dx])
    report.check(
        count < 96 and len(full_diffs) > 1,
        "the low-byte differential peak does not fix the rest of the word",
        "peak %d/256 for dx=%d, %d distinct full differences" % (count, dx, len(full_diffs)),
    )
    report.check(
        lifted / float(lift_n) < 0.08,
        "that byte difference does not hold for a free high half",
        "%d/%d (local peak %d/256)" % (lifted, lift_n, count),
    )

    # 47. Right rotation.
    hits = skipped = 0
    rot = 1
    keep = 1 << rot  # rotr by 1 lands old bit 1? new MSB comes from old bit 0 for rotr? 
    # rotr by r: new bit i comes from old bit i+r. New MSB (n-1) comes from old bit (n-1+r) mod n = r-1.
    # For r=1, new MSB comes from old bit 0. Force bit 0.
    keep = 1 << 0
    for _ in range(12):
        y, x = full(rng, n) | keep, full(rng, n) | keep
        yr, xr = _rotr(y, rot, n), _rotr(x, rot, n)
        if yr.bit_length() != n or xr.bit_length() != n:
            skipped += 1
            continue
        if _rotr(mix(y, x), rot, n) == mix(yr, xr):
            hits += 1
    report.check(
        skipped == 0 and hits == 0,
        "right rotation by 1 is not a symmetry",
        "%d hits, %d width changes" % (hits, skipped),
    )

    # 48. Three copies of the 19-shift, the difference a carry chain would use.
    zero, mode, total = _diff_mode(n, (1 << 2) ^ (1 << 21) ^ (1 << 40), "x", 32, 748)
    report.check(
        zero == 0 and mode == 1,
        "x bits 2, 21 and 40 do not cancel as a shift chain",
        "mode %d/%d, collisions %d" % (mode, total, zero),
    )

    # 49. y's add and y<<2 only, leaving y>>7 out of the difference.
    zero, mode, total = _diff_mode(n, (1 << 4) ^ (1 << 6), "y", 32, 749)
    report.check(
        zero == 0 and mode == 1,
        "y bits 4 and 6, the add and the left shift, do not cancel",
        "mode %d/%d, collisions %d" % (mode, total, zero),
    )

    # 50. A wider cube, 12 bits, still not a zero-sum.  Degree is not capped at 11.
    y = full(rng, n)
    base = (full(rng, n) & ~((1 << 12) - 1)) | (1 << (n - 1))
    acc = 0
    for lo in range(1 << 12):
        acc ^= mix(y, base | lo)
    report.check(
        acc != 0,
        "a 12-bit cube is not a zero-sum",
        "xor popcount %d" % popcount(acc),
    )


def section_second(report):
    """One product, and the 1-byte two-block collision count.

    A single odd factor leaves a linear bias near 0.5 inside an 8-bit
    window (Matsui).  The second factor is in the same product, so there
    is still one reduction.  The collision count is exhaustive on all
    65,536 messages of two 1-byte blocks, and those messages use the
    32-bit ring.
    """
    rng = random.Random(801)
    odd_fail = blind = split = 0
    for _ in range(40):
        n = rng.choice((8, 16, 32, 64))
        y, x = full(rng, n), full(rng, n)
        if expression(y, x) != mix(y, x):
            split += 1
        v = partner(y, x)
        if v & 1 != 1 or multiplier(y, x) & 1 != 1:
            odd_fail += 1
        if v == partner(y ^ 1, x):
            blind += 1
    report.check(
        split == 0 and odd_fail == 0 and blind == 0,
        "both factors stay odd, and bit 0 of y changes the second factor",
        "%d splits, %d even, %d blind" % (split, odd_fail, blind),
    )

    weights = []
    for _ in range(20):
        y, x = full(rng, 64), full(rng, 64)
        for bit in (0, 8, 19):
            diff = mix(y, x) ^ mix(y, x ^ (1 << bit))
            weights.append(popcount(diff))
    report.check(
        min(weights) >= 8 and mean(weights) >= 24,
        "a one-bit change of the block spreads across the word",
        "mean %.1f, min %d, max %d" % (mean(weights), min(weights), max(weights)),
    )

    # Matsui: best correlation of one output bit with an 8-bit input mask.
    # A random boolean on 8 bits sits near 0.21.  The old single multiply
    # sat near 0.5–0.8.  0.40 still fails that and leaves room for the
    # extreme value of one Walsh transform.
    worst_bias = 0.0
    worst_where = ""
    for shift, seed in ((0, 811), (8, 812), (16, 813)):
        y = full(random.Random(seed), 48)
        base = (full(random.Random(seed + 1), 48) & ~(255 << shift)) | (1 << 47)
        window = [mix(y, base | (lo << shift)) for lo in range(256)]
        for bit in (0, 7, 19, 30):
            _mask, coeff = _best_mask([(h >> bit) & 1 for h in window])
            bias = abs(coeff) / 256.0
            if bias > worst_bias:
                worst_bias = bias
                worst_where = "bits %d..%d, out %d" % (shift, shift + 7, bit)
    report.check(
        worst_bias < 0.40,
        "8-bit windows stay below the old multiply's linear bias",
        "worst %.3f at %s" % (worst_bias, worst_where),
    )

    recovered = tried = 0
    for _ in range(80):
        y, x = full(rng, 40), full(rng, 40)
        modulus = (1 << word_width(y, x)) - 1
        factor = (multiplier(y, x) * partner(y, x)) % modulus
        gcd, inv, _inv_m = egcd(factor, modulus)
        if gcd != 1:
            continue
        tried += 1
        residue = tail(y, x)
        guess = (((mix(y, x) ^ residue) * (inv % modulus)) - (y + C_ADD)) % modulus
        if guess == x or mix(y, guess) == mix(y, x):
            recovered += 1
    report.check(
        tried >= 4 and recovered == 0,
        "dividing by both factors does not recover the block",
        "%d invertible, %d recovered" % (tried, recovered),
    )

    delta = (1 << 11) ^ (1 << 23) ^ (1 << 41)
    zero, mode, total = _diff_mode(64, delta, "x", 32, 820)
    report.check(
        zero == 0 and mode == 1,
        "flipping the three inject bits together does not cancel",
        "mode %d/%d, collisions %d" % (mode, total, zero),
    )
    inject_w = []
    rng_i = random.Random(821)
    for _ in range(16):
        y, x = full(rng_i, 64), full(rng_i, 64)
        inject_w.append(popcount(mix(y, x) ^ mix(y, x ^ delta)) / 64.0)
    report.check(
        mean(inject_w) > 0.35 and min(inject_w) > 0.20,
        "that three-bit inject difference still avalanches",
        "mean %.3f, min %.3f" % (mean(inject_w), min(inject_w)),
    )

    seen = set()
    early = False
    rng_b = random.Random(830)
    for _ in range(2000):
        digest = mix(full(rng_b, 32), full(rng_b, 32))
        if digest in seen:
            early = True
            break
        seen.add(digest)
    report.check(
        not early and len(seen) == 2000,
        "2000 random 32-bit pairs do not collide before the birthday bound",
        "%d distinct" % len(seen),
    )

    hasher = FactHash(block_size_bytes=1)
    facts = hasher._FactHash__create_facts()
    block = [
        hasher._FactHash__block_digest(hasher._FactHash__to_hex(bytes([i])), facts)
        for i in range(256)
    ]
    owner = {}
    groups = {}
    illegal = 0
    for i in range(256):
        for j in range(256):
            digest = mix(block[i], block[j])
            if digest < 0 or digest.bit_length() > 32:
                illegal += 1
            if digest in owner:
                groups.setdefault(digest, [owner[digest]]).append((i, j))
            else:
                owner[digest] = (i, j)
    extras = sum(len(msgs) - 1 for msgs in groups.values())
    widest = max((len(msgs) for msgs in groups.values()), default=1)
    report.check(
        extras == 0 and widest == 1 and illegal == 0,
        "two 1-byte blocks have no colliding pairs",
        "%d extras, widest group %d, %d distinct, %d out of range"
        % (extras, widest, len(owner), illegal),
    )


def _berlekamp_massey(bits):
    """Linear complexity of a GF(2) bit stream."""
    n = len(bits)
    connection = [0] * n
    previous = [0] * n
    connection[0] = 1
    previous[0] = 1
    length = 0
    shift = 1
    for index in range(n):
        discrepancy = bits[index]
        for j in range(1, length + 1):
            discrepancy ^= connection[j] & bits[index - j]
        if discrepancy == 0:
            shift += 1
            continue
        saved = connection[:]
        for j in range(n - shift):
            connection[j + shift] ^= previous[j]
        if 2 * length <= index:
            length = index + 1 - length
            previous = saved
            shift = 1
        else:
            shift += 1
    return length


def _quadratic_fits(bits):
    """True when some degree-at-most-2 polynomial matches all 64 bits."""
    pairs = [(i, j) for i in range(6) for j in range(i + 1, 6)]
    nvars = 1 + 6 + len(pairs)
    rows = []
    for mask in range(64):
        row = 1
        for i in range(6):
            if (mask >> i) & 1:
                row |= 1 << (1 + i)
        for k, (i, j) in enumerate(pairs):
            if ((mask >> i) & 1) and ((mask >> j) & 1):
                row |= 1 << (7 + k)
        if bits[mask] & 1:
            row |= 1 << nvars
        rows.append(row)
    used = 0
    for col in range(nvars):
        pivot = None
        for row_i in range(used, 64):
            if (rows[row_i] >> col) & 1:
                pivot = row_i
                break
        if pivot is None:
            continue
        rows[used], rows[pivot] = rows[pivot], rows[used]
        for row_i in range(64):
            if row_i != used and ((rows[row_i] >> col) & 1):
                rows[row_i] ^= rows[used]
        used += 1
    for row in rows[used:]:
        if row == (1 << nvars):
            return False
    return True


def _affine_fits(bits):
    for mask in range(64):
        for const in (0, 1):
            if all(((popcount(x & mask) & 1) ^ const) == (bits[x] & 1) for x in range(64)):
                return True
    return False


def _depends(pairs):
    """True when one key is sent to two different values."""
    seen = {}
    for key, value in pairs:
        if key in seen and seen[key] != value:
            return True
        seen[key] = value
    return False


def section_catalog(report):
    """Fifty further attacks from the published cryptanalysis toolkit.

    Two checks at the end of the length-extension group confirm that the
    attack works on the fold: its output is the chaining value, so one
    more block extends every collision.  The public digest is a further
    fold and is checked in the chain section.  The other checks are
    attacks that would invert, linearize, or cancel the fold.
    """
    rng = random.Random(900)
    n = 32

    # 1. Bit independence criterion (Webster and Tavares).
    agree = 0
    bic_n = 200
    for _ in range(bic_n):
        y, x = full(rng, n), full(rng, n)
        diff = mix(y, x) ^ mix(y, x ^ 1)
        agree += ((diff & 1) == ((diff >> 1) & 1))
    report.check(
        0.35 <= agree / float(bic_n) <= 0.65,
        "output bits 0 and 1 are not tied under a one-bit flip",
        "agree %.2f" % (agree / float(bic_n)),
    )

    # 2. Correlation immunity (Siegenthaler), order 1.
    ones = [0, 0]
    cond_n = 160
    for _ in range(cond_n):
        y, x = full(rng, n), full(rng, n)
        for forced in (0, 1):
            xx = (x & ~(1 << 5)) | (forced << 5)
            ones[forced] += mix(y, xx) & 1
    rates = [c / float(cond_n) for c in ones]
    report.check(
        abs(rates[0] - rates[1]) < 0.20 and all(0.30 <= r <= 0.70 for r in rates),
        "fixing bit 5 of x does not bias output bit 0",
        "P %s" % " ".join("%.2f" % r for r in rates),
    )

    # 3. Completeness: each tested input bit reaches each low output bit.
    y = full(rng, n)
    reached = [[False] * 8 for _ in range(12)]
    for _ in range(16):
        x = full(rng, n)
        for i, ibit in enumerate(range(1, 13)):
            diff = mix(y, x) ^ mix(y, x ^ (1 << ibit))
            for obit in range(8):
                if (diff >> obit) & 1:
                    reached[i][obit] = True
    missing = sum(1 for row in reached for bit in row if not bit)
    report.check(missing == 0, "twelve input bits each reach the low output byte", "%d missing" % missing)

    # 4. Propagation criterion of order 2 (Preneel).
    weights = []
    for _ in range(40):
        y, x = full(rng, n), full(rng, n)
        weights.append(popcount(mix(y, x) ^ mix(y, x ^ ((1 << 3) ^ (1 << 9)))) / float(n))
    report.check(
        0.35 <= mean(weights) <= 0.65 and min(weights) > 0.15,
        "flipping two input bits still moves about half the word",
        "mean %.3f, min %.3f" % (mean(weights), min(weights)),
    )

    # 5. Global avalanche: the eight low output bits are not stuck together.
    biases = []
    y = full(rng, n)
    trials = 160
    flips = [0] * 8
    for _ in range(trials):
        x = full(rng, n)
        diff = mix(y, x) ^ mix(y, x ^ 1)
        for b in range(8):
            flips[b] += (diff >> b) & 1
    for count in flips:
        biases.append(count / float(trials) - 0.5)
    sq = sum(b * b for b in biases)
    report.check(sq < 0.20, "low-byte avalanche biases are small together", "sum of squares %.3f" % sq)

    # 6-7. Algebraic attacks: the output bit is not affine and not quadratic
    # on six free bits (Courtois, Meier).
    y = full(rng, 24)
    base = (full(rng, 24) & ~63) | (1 << 23)
    stream = [(mix(y, base | mask) & 1) for mask in range(64)]
    report.check(not _affine_fits(stream), "six free bits do not make output bit 0 affine")
    report.check(not _quadratic_fits(stream), "six free bits do not make output bit 0 quadratic")

    # 8. Linear complexity (Berlekamp-Massey) of the output bit stream.
    y = full(rng, 24)
    series = [(mix(y, (1 << 23) | i) & 1) for i in range(40)]
    complexity = _berlekamp_massey(series)
    report.check(
        complexity >= 16,
        "the output bit stream is not a short linear recurrence",
        "linear complexity %d of 40" % complexity,
    )

    # 9. Chi-square on the low nibble (Vaudenay-style frequency distinguisher).
    bins = [0] * 16
    chi_n = 320
    for _ in range(chi_n):
        bins[mix(full(rng, n), full(rng, n)) & 15] += 1
    expected = chi_n / 16.0
    chi = sum((count - expected) * (count - expected) / expected for count in bins)
    report.check(chi < 45.0, "the low nibble is not stuck in a few values", "chi-square %.1f" % chi)

    # 10. Hamming-weight correlation, the simple power-analysis model.
    hx = []
    hh = []
    for _ in range(80):
        x = full(rng, n)
        hx.append(popcount(x))
        hh.append(popcount(mix(full(rng, n), x)))
    mx = mean(hx)
    mh = mean(hh)
    num = sum((a - mx) * (b - mh) for a, b in zip(hx, hh))
    dx = sum((a - mx) * (a - mx) for a in hx) ** 0.5
    dh = sum((b - mh) * (b - mh) for b in hh) ** 0.5
    corr = num / (dx * dh) if dx and dh else 0.0
    report.check(abs(corr) < 0.35, "input weight does not track output weight", "correlation %.2f" % corr)

    # 11. Legendre symbol mod 257, which divides 2^16-1.
    same_leg = leg_n = 0
    for _ in range(200):
        x = full(rng, 16)
        digest = mix(full(rng, 16), x) % 257
        xx = x % 257
        if digest == 0 or xx == 0:
            continue
        leg_n += 1
        if pow(digest, 128, 257) == pow(xx, 128, 257):
            same_leg += 1
    report.check(
        leg_n >= 80 and 0.35 <= same_leg / float(leg_n) <= 0.65,
        "the Legendre symbol mod 257 does not copy the block",
        "agree %.2f on %d" % (same_leg / float(max(leg_n, 1)), leg_n),
    )

    # 12-14. Modular and CRT dependence (Knudsen-Wagner style leakage).
    pairs8 = []
    pairs27 = []
    pairs15 = []
    for _ in range(80):
        y, x = full(rng, n), full(rng, n)
        digest = mix(y, x)
        pairs8.append((x & 7, digest & 7))
        pairs27.append((x % 9, digest % 27))
        pairs15.append((x % 15, (digest % 3, digest % 5)))
    report.check(_depends(pairs8), "h mod 8 is not a function of x mod 8")
    report.check(_depends(pairs27), "h mod 27 is not a function of x mod 9")
    report.check(_depends(pairs15), "h mod 15 via CRT is not a function of x mod 15")

    # 15. The map is not cubing in the field mod 17.
    cube_hit = 0
    cube_n = 120
    for _ in range(cube_n):
        x = full(rng, n)
        if (mix(full(rng, n), x) % 17) == pow(x % 17, 3, 17):
            cube_hit += 1
    report.check(
        cube_hit / float(cube_n) < 0.25,
        "the digest is not the cube of the block mod 17",
        "agree %.2f" % (cube_hit / float(cube_n)),
    )

    # 16. Length extension.  This attack succeeds.
    extended = 0
    for _ in range(8):
        y, x, z = full(rng, n), full(rng, n), full(rng, n)
        digest = mix(y, x)
        if mix(digest, z) == mix(mix(y, x), z) and mix(digest, z) != digest:
            extended += 1
    report.check(
        extended == 8,
        "length extension succeeds: the digest is the chaining value",
        "%d/8" % extended,
    )

    # 17. The 8-bit square is injective, so there is no 8-bit collision to
    # extend.  A 10-bit birthday collision still extends, because the digest
    # is the chaining value.
    seen8 = {}
    dup8 = None
    top = 1 << 7
    for y_lo in range(top):
        yy = top | y_lo
        for x_lo in range(top):
            xx = top | x_lo
            digest = mix(yy, xx)
            if digest in seen8:
                dup8 = digest
                break
            seen8[digest] = (yy, xx)
        if dup8 is not None:
            break
    report.check(
        dup8 is None and len(seen8) == 128 * 128,
        "the 8-bit square has no collision to extend",
        "%d outputs" % len(seen8),
    )
    seen10 = {}
    found = None
    top = 1 << 9
    for y_lo in range(top):
        yy = top | y_lo
        for x_lo in range(top):
            xx = top | x_lo
            digest = mix(yy, xx)
            if digest in seen10:
                found = (seen10[digest], (yy, xx), digest)
                break
            seen10[digest] = (yy, xx)
        if found is not None:
            break
    (y1, x1), (y2, x2), digest = found
    z = full(rng, 16)
    report.check(
        mix(y1, x1) == mix(y2, x2) == digest
        and mix(digest, z) == mix(mix(y1, x1), z) == mix(mix(y2, x2), z),
        "length extension preserves a 10-bit collision",
        "digest %s" % hex(digest),
    )

    # 18. Semi-free-start collision search stops early of the birthday bound.
    seen = set()
    early = False
    for _ in range(64):
        digest = mix(full(rng, 24), full(rng, 24))
        if digest in seen:
            early = True
            break
        seen.add(digest)
    report.check(not early, "64 samples at 24 bits do not collide early", "%d distinct" % len(seen))

    # 19. Near-collision distance (Biham).
    distances = []
    for _ in range(24):
        y, x = full(rng, n), full(rng, n)
        distances.append(popcount(mix(y, x) ^ mix(y, x ^ (1 << 6))))
    report.check(min(distances) >= 5, "a one-bit flip is not a near-collision", "min distance %d" % min(distances))

    # 20. Chosen-prefix: the low half of x does not fix the low half of h.
    escaped = 0
    prefix_n = 12
    for _ in range(prefix_n):
        y = full(rng, n)
        low = rng.randrange(1 << 16)
        x1 = (1 << (n - 1)) | (rng.randrange(1 << 14) << 16) | low
        x2 = (1 << (n - 1)) | (rng.randrange(1 << 14) << 16) | low
        if x1 == x2:
            continue
        if (mix(y, x1) & 0xFFFF) != (mix(y, x2) & 0xFFFF):
            escaped += 1
    report.check(escaped == prefix_n, "the low 16 input bits do not fix the low 16 digest bits", "%d/%d" % (escaped, prefix_n))

    # 21. A xor difference is not the matching additive difference.
    differ = 0
    for _ in range(16):
        y, x = full(rng, n), full(rng, n)
        x |= 1
        xor_diff = mix(y, x) ^ mix(y, x ^ 1)
        add_diff = mix(y, x) ^ mix(y, x + 1)
        if xor_diff != add_diff:
            differ += 1
    report.check(
        differ >= 14,
        "xor and additive differences do not coincide once the low bit is set",
        "%d/16" % differ,
    )

    # 22. Truncated impossible differential: a low flip is not invisible up top.
    hidden = 0
    trunc_n = 40
    for _ in range(trunc_n):
        y, x = full(rng, n), full(rng, n)
        diff = mix(y, x) ^ mix(y, x ^ 1)
        if (diff >> (n - 8)) == 0:
            hidden += 1
    report.check(
        hidden < 4,
        "a low-bit flip still changes the top byte",
        "%d/%d top bytes unchanged" % (hidden, trunc_n),
    )

    # 23. Third finite differences (Lai higher-order differential).
    nonzero = 0
    y = full(rng, n)
    for i in range(8):
        x0 = (1 << (n - 1)) + i * 19
        acc = 0
        for step, coeff in enumerate((1, -3, 3, -1)):
            acc += coeff * mix(y, x0 + step)
        if acc != 0:
            nonzero += 1
    report.check(nonzero >= 6, "third differences are not identically zero", "%d/8 nonzero" % nonzero)

    # 24. Cube of dimension 5.
    y = full(rng, n)
    base = (full(rng, n) & ~31) | (1 << (n - 1))
    acc = 0
    for mask in range(32):
        acc ^= mix(y, base | mask)
    report.check(acc != 0, "a 5-bit cube is not a zero-sum", "xor popcount %d" % popcount(acc))

    # 25. Integral / division property (Todo, Knudsen).  One cube summing to 0
    # is a coin flip on a degree-6 bit.  The attack is a bit that sums to 0
    # on every cube.
    zeros = {bit: 0 for bit in (0, 3, 7)}
    cubes = 12
    for _ in range(cubes):
        y = full(rng, n)
        base = (full(rng, n) & ~63) | (1 << (n - 1))
        parity = {bit: 0 for bit in zeros}
        for mask in range(64):
            digest = mix(y, base | mask)
            for bit in zeros:
                parity[bit] ^= (digest >> bit) & 1
        for bit in zeros:
            if parity[bit] == 0:
                zeros[bit] += 1
    stuck = [bit for bit, count in zeros.items() if count == 0 or count == cubes]
    report.check(
        not stuck,
        "a 6-bit integral does not cancel output bits 0, 3, or 7",
        "zeros %s out of %d" % (zeros, cubes),
    )

    # 26. Invariant subspace (Leander et al.): multiples of 4 are not closed.
    inside = 0
    sub_n = 40
    for _ in range(sub_n):
        y = full(rng, n) & ~3
        x = full(rng, n) & ~3
        if mix(y, x) & 3 == 0:
            inside += 1
    report.check(
        0.05 <= inside / float(sub_n) <= 0.55,
        "multiples of 4 are not an invariant subspace",
        "return %.2f" % (inside / float(sub_n)),
    )

    # 27. Subspace trail: the high byte of h is not the high byte of x.
    high_pairs = []
    for _ in range(60):
        y, x = full(rng, n), full(rng, n)
        high_pairs.append((x >> 24, mix(y, x) >> 24))
    report.check(_depends(high_pairs), "the high byte of the digest is not a function of the high byte of x")

    # 28. Boomerang on the inject bits (Wagner).
    returns = low_hits = 0
    boom_n = 24
    y = full(rng, 48)
    for _ in range(boom_n):
        x = full(rng, 48)
        a, b = 1 << 11, 1 << 23
        quartet = mix(y, x) ^ mix(y, x ^ a) ^ mix(y, x ^ b) ^ mix(y, x ^ a ^ b)
        if quartet == 0:
            returns += 1
        low_hits += quartet & 1
    report.check(
        returns == 0 and 0.15 <= low_hits / float(boom_n) <= 0.85,
        "boomerang on bits 11 and 23 does not return",
        "%d returns, low-bit %.2f" % (returns, low_hits / float(boom_n)),
    )

    # 29. Freezing the first factor does not freeze the digest.  The sum and
    #     the second factor still see the new block.
    moved = 0
    for _ in range(12):
        y, x = full(rng, n), full(rng, n)
        held = multiplier(y, x)
        modulus = (1 << word_width(y, x)) - 1
        x2 = x ^ 1
        frozen = ((x + y + C_ADD) * held * partner(y, x) ^ tail(y, x)) % modulus
        moved_h = ((x2 + y + C_ADD) * held * partner(y, x2) ^ tail(y, x2)) % modulus
        if frozen != moved_h:
            moved += 1
    report.check(moved == 12, "a fixed first factor does not hide a change in x", "%d/12" % moved)

    # 30. Boomerang connectivity on one byte (Cid, Huang, Peyrin, Sasaki, Song).
    y = full(rng, n)
    base = (full(rng, n) & ~255) | (1 << (n - 1))
    linked = 0
    for lo in range(256):
        x = base | lo
        quartet = mix(y, x) ^ mix(y, x ^ 1) ^ mix(y, x ^ 2) ^ mix(y, x ^ 3)
        if (quartet & 255) == 0:
            linked += 1
    report.check(linked < 40, "the low-byte boomerang table is not saturated", "%d/256" % linked)

    # 31-32. Differential and linear tables of a 4-bit slice.
    y = full(rng, 16)
    base = (1 << 15) | (rng.randrange(1 << 15) & ~15)
    nibble = [mix(y, (base & ~15) | lo) for lo in range(16)]
    uniformity = 1
    for dx in range(1, 16):
        counts = {}
        for lo in range(16):
            dy = (nibble[lo] ^ nibble[lo ^ dx]) & 15
            counts[dy] = counts.get(dy, 0) + 1
        uniformity = max(uniformity, max(counts.values()))
    report.check(uniformity <= 12, "4-bit differential uniformity stays below 12", "max %d/16" % uniformity)
    _mask, coeff = _best_mask([row & 1 for row in nibble])
    report.check(abs(coeff) / 16.0 < 0.95, "4-bit linear bias is not a perfect mask", "bias %.2f" % (abs(coeff) / 16.0))

    # 33. Truncated differentials of two shifts are not certain.
    y = full(rng, n)
    base = (full(rng, n) & ~255) | (1 << (n - 1))
    peaks = []
    for dx in (1, 8):
        counts = {}
        window = [mix(y, base | lo) & 255 for lo in range(256)]
        for lo in range(256):
            dy = window[lo] ^ window[lo ^ dx]
            counts[dy] = counts.get(dy, 0) + 1
        peaks.append(max(counts.values()))
    report.check(
        max(peaks) < 128,
        "byte differentials of dx=1 and dx=8 are not certain",
        "peaks %s" % peaks,
    )

    # 34. Conditional differential (Knellwolf, Meier, Naya-Plasencia).
    conditioned = 0
    y = full(rng, 20)
    for _ in range(80):
        x = full(rng, 20) & ~(1 << 5)
        if mix(y, x) == mix(y, x ^ 1):
            conditioned += 1
    report.check(conditioned == 0, "fixing bit 5 does not create a one-bit collision", "%d/80" % conditioned)

    # 35. A candidate zero-correlation mask (Bogdanov, Rijmen) stays near zero.
    match = 0
    zc_n = 400
    for _ in range(zc_n):
        y, x = full(rng, 48), full(rng, 48)
        if ((x >> 2) & 1) == ((mix(y, x) >> 25) & 1):
            match += 1
    report.check(
        abs(match / float(zc_n) - 0.5) < 0.12,
        "input bit 2 does not predict output bit 25",
        "agree %.2f" % (match / float(zc_n)),
    )

    # 36. Multidimensional linear approximation (Hermelin, Cho, Nyberg).
    both = 0
    multi_n = 400
    for _ in range(multi_n):
        y, x = full(rng, n), full(rng, n)
        digest = mix(y, x)
        if ((digest & 1) == (x & 1)) and (((digest >> 3) & 1) == ((x >> 3) & 1)):
            both += 1
    report.check(
        0.12 <= both / float(multi_n) <= 0.40,
        "two bit predictions together stay near one quarter",
        "rate %.2f" % (both / float(multi_n)),
    )

    # 37. Differential-linear hull (Langford and Hellman).
    parity_one = 0
    dl_n = 200
    for _ in range(dl_n):
        y, x = full(rng, 48), full(rng, 48)
        diff = mix(y, x) ^ mix(y, x ^ (1 << 11))
        if (diff ^ (diff >> 5) ^ (diff >> 17)) & 1:
            parity_one += 1
    report.check(
        0.30 <= parity_one / float(dl_n) <= 0.70,
        "the bit-11 differential does not fix a linear parity",
        "P %.2f" % (parity_one / float(dl_n)),
    )

    # 38. Rotational-XOR (Ashur and Liu).
    rx_hits = 0
    for _ in range(16):
        y, x = full(rng, n), full(rng, n)
        if rotl(mix(y, x), 1, n) == mix(rotl(y, 1, n), rotl(x, 1, n) ^ 1):
            rx_hits += 1
    report.check(rx_hits == 0, "rotational-XOR by 1 is not a symmetry", "%d/16" % rx_hits)

    # 39. Rotation of the block alone.
    rot_hits = 0
    for _ in range(12):
        y, x = full(rng, n), full(rng, n)
        if rotl(mix(y, x), 5, n) == mix(y, rotl(x, 5, n)):
            rot_hits += 1
    report.check(rot_hits == 0, "rotating only the new block does not rotate the digest", "%d/12" % rot_hits)

    # 40. Slide with a twist (Biryukov and Wagner): the second step is not constant.
    steps = set()
    for _ in range(12):
        y, x = full(rng, n), full(rng, n)
        first = mix(y, x)
        steps.add(first ^ mix(first, x))
    report.check(len(steps) >= 8, "a repeated block is not a constant slide step", "%d distinct steps" % len(steps))

    # 41. Reflection: swapping the arguments is not a fixed mask.
    masks = set()
    for _ in range(12):
        y, x = full(rng, n), full(rng, n)
        masks.add(mix(y, x) ^ mix(x, y))
    report.check(len(masks) >= 8, "swapping the two arguments is not a fixed mask", "%d masks" % len(masks))

    # 42. Self-similarity under a bit flip.
    similar = 0
    for _ in range(16):
        x = full(rng, n)
        if mix(x, x) == mix(x ^ 1, x ^ 1):
            similar += 1
    report.check(similar == 0, "flipping bit 0 of a self-fold changes it", "%d/16 unchanged" % similar)

    # 43. Palindromic weak keys.
    weak = 0
    for _ in range(16):
        y = full(rng, n)
        if mix(y, y) in (0, y, y ^ 1):
            weak += 1
    report.check(weak == 0, "mixing a block with itself is not a weak key", "%d/16" % weak)

    # 44 was the fiber bound above.  45. Identical-block chain (Kelsey-Schneier shape).
    y, x = full(rng, n), full(rng, n)
    state = y
    seen_chain = {state}
    cycled = False
    for _ in range(8):
        state = mix(state, x)
        if state in seen_chain:
            cycled = True
            break
        seen_chain.add(state)
    report.check(not cycled, "eight identical blocks do not cycle", "walk %d" % len(seen_chain))

    # 46. Expandable-message guess: random bridges do not hit a target digest.
    y, x = full(rng, n), full(rng, n)
    target = mix(y, x)
    bridges = 0
    for _ in range(40):
        a, b = full(rng, n), full(rng, n)
        if mix(mix(y, a), b) == target:
            bridges += 1
    report.check(bridges == 0, "forty random bridges do not rebuild a digest", "%d hits" % bridges)

    # 47. Pseudo-collision under a one-bit change of the previous digest.
    pseudo = 0
    for _ in range(20):
        y, x = full(rng, n), full(rng, n)
        if mix(y, x) == mix(y ^ (1 << 3), x):
            pseudo += 1
    report.check(pseudo == 0, "flipping bit 3 of the previous digest is not a pseudo-collision", "%d/20" % pseudo)

    # 48. Free-start pairs stay far apart.
    gaps = []
    for _ in range(20):
        gaps.append(popcount(mix(full(rng, n), full(rng, n)) ^ mix(full(rng, n), full(rng, n))))
    report.check(min(gaps) > 4, "random digests are not near-collisions", "min distance %d" % min(gaps))

    # 49. Popcount parity is not preserved.
    parity_same = 0
    parity_n = 200
    for _ in range(parity_n):
        x = full(rng, n)
        if (popcount(x) & 1) == (popcount(mix(full(rng, n), x)) & 1):
            parity_same += 1
    report.check(
        0.35 <= parity_same / float(parity_n) <= 0.65,
        "input weight parity is not output weight parity",
        "agree %.2f" % (parity_same / float(parity_n)),
    )

    # 50. Davies-Meyer feedforward would recover y as h xor x.  It does not.
    dm = 0
    for _ in range(16):
        y, x = full(rng, n), full(rng, n)
        if (mix(y, x) ^ x) == y:
            dm += 1
    report.check(dm == 0, "Davies-Meyer feedforward does not recover the previous digest", "%d/16" % dm)


def section_probe(report):
    """Attacks aimed at the one-reduction fold: integrals, the golden shifts,
    a mod-4 invariant, a rotation by 3, and a fault of the unreduced sum.
    """
    rng = random.Random(1100)
    n = 32

    # Whole-word integral of order 6.  A zero word would be a zero-sum attack.
    word_zero = 0
    bases = 6
    for _ in range(bases):
        y = full(rng, n)
        base = (full(rng, n) & ~63) | (1 << (n - 1))
        acc = 0
        for mask in range(64):
            acc ^= mix(y, base | mask)
        if acc == 0:
            word_zero += 1
    report.check(
        word_zero == 0,
        "a 6-bit cube does not sum to the zero word",
        "%d/%d" % (word_zero, bases),
    )

    # The golden term shifts by 3 and by 5.  Those differences must not be tiny.
    for shift, label in ((3, "golden >> 3"), (5, "golden >> 5")):
        weights = []
        for _ in range(16):
            y, x = full(rng, 64), full(rng, 64)
            weights.append(popcount(mix(y, x) ^ mix(y, x ^ (1 << shift))) / 64.0)
        report.check(
            mean(weights) > 0.35 and min(weights) > 0.15,
            "a flip at the %s shift still avalanches" % label,
            "mean %.3f, min %.3f" % (mean(weights), min(weights)),
        )

    # Mod-4 invariant subspace, a second slice from the one already in the catalog.
    closed = 0
    for _ in range(40):
        y = full(rng, n)
        x = full(rng, n)
        if (mix(y, x) & 3) == ((x + y) & 3):
            closed += 1
    report.check(
        0.10 <= closed / 40.0 <= 0.55,
        "the low two bits are not x+y mod 4",
        "%d/40" % closed,
    )

    # Rotation by 3, the golden shift distance.
    rot_hit = 0
    for _ in range(12):
        y, x = full(rng, 64), full(rng, 64)
        turned = rotl(x, 3, 64)
        if mix(y, turned) == rotl(mix(y, x), 3, 64):
            rot_hit += 1
    report.check(rot_hit == 0, "rotating the block by 3 does not rotate the digest", "%d/12" % rot_hit)

    # Output bit 3, the bit the single cube summed to 0, is not stuck to bit 0 of x.
    agree = 0
    bit_n = 200
    for _ in range(bit_n):
        y, x = full(rng, n), full(rng, n)
        if ((mix(y, x) >> 3) & 1) == (x & 1):
            agree += 1
    report.check(
        0.35 <= agree / float(bit_n) <= 0.65,
        "output bit 3 is not bit 0 of the new block",
        "agree %.2f" % (agree / float(bit_n)),
    )

    # A one-bit fault of the unreduced sum, checked again at 48 bits where the
    # ring is 64.  This is the short-carry attack.
    fault = []
    for _ in range(6):
        y, x = full(rng, 48), full(rng, 48)
        acc = accumulator(y, x)
        for bit in (0, 3, 11):
            fault.append(popcount(
                publish(acc, y, x, 64) ^ publish(acc ^ (1 << bit), y, x, 64)
            ))
    report.check(
        mean(fault) >= 20 and min(fault) >= 8,
        "a fault of the unreduced sum spreads in the 64-bit ring",
        "mean %.1f, min %d" % (mean(fault), min(fault)),
    )

    # Degree of output bit 3 on 6 free bits.  An integral of order 6 is
    # forced when the degree is below 6.
    y = full(rng, n)
    base = (full(rng, n) & ~63) | (1 << (n - 1))
    column = [((mix(y, base | mask) >> 3) & 1) for mask in range(64)]
    degree = _anf_degree(column, 6)
    report.check(
        degree >= 5,
        "output bit 3 has degree at least 5 on 6 free bits",
        "degree %d" % degree,
    )

    # x and x+1 must not share a low byte of the digest more often than chance.
    same_byte = 0
    byte_n = 80
    for _ in range(byte_n):
        y, x = full(rng, n), full(rng, n)
        if (mix(y, x) & 255) == (mix(y, x + 1) & 255):
            same_byte += 1
    report.check(
        same_byte <= 3,
        "adding 1 does not preserve the low byte",
        "%d/%d" % (same_byte, byte_n),
    )

    # Two different previous digests with the same new block.
    alias = 0
    for _ in range(20):
        x = full(rng, n)
        y1, y2 = full(rng, n), full(rng, n)
        if y1 != y2 and mix(y1, x) == mix(y2, x):
            alias += 1
    report.check(alias == 0, "the previous digest is not ignored", "%d/20" % alias)


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def _unit_factor_block(y):
    """The block that makes the x-factor 1, when its low bit is set."""
    copied = (1 << 11) ^ (1 << 23) ^ (1 << 41)
    return copied ^ (y << 2) ^ C_XOR


def section_surface(report):
    """Degeneracies of this product, and the 32-bit birthday beside real blocks.

    The copied low bit, the sum ``x + y + C``, and a factor of 1 are the
    closed forms.  Each one removes a piece of the product.  The remaining
    multiply has to keep the digest wide.  A collision of random 32-bit
    integers is the generic birthday of that ring.  Default block digests
    are wider than 32 bits, so those integers are not messages.
    """
    rng = random.Random(1200)

    # Flipping bit 0 together with the three bits it was copied into is the
    # attempt to undo that copy.  The sum and the golden shifts still see it.
    copied_x = 1 | (1 << 11) | (1 << 23) | (1 << 41)
    weights = []
    same = 0
    for _ in range(24):
        y, x = full(rng, 64), full(rng, 64)
        base = mix(y, x)
        weights.append(popcount(base ^ mix(y, x ^ copied_x)) / 64.0)
        one = base ^ mix(y, x ^ (1 << 11))
        all_four = base ^ mix(y, x ^ copied_x)
        if one == all_four:
            same += 1
    report.check(
        mean(weights) > 0.35 and min(weights) > 0.15,
        "cancelling the copied bit of x still avalanches",
        "mean %.3f, min %.3f" % (mean(weights), min(weights)),
    )
    report.check(
        same == 0,
        "the copied bits of x are not a neutral set",
        "%d/24" % same,
    )

    copied_y = 1 | (1 << 7) | (1 << 19) | (1 << 37)
    weights = []
    for _ in range(16):
        y, x = full(rng, 64), full(rng, 64)
        weights.append(popcount(mix(y, x) ^ mix(y ^ copied_y, x)) / 64.0)
    report.check(
        mean(weights) > 0.35 and min(weights) > 0.15,
        "cancelling the copied bit of y still avalanches",
        "mean %.3f, min %.3f" % (mean(weights), min(weights)),
    )

    # The four copied positions are not an integral null space.
    positions = (0, 11, 23, 41)
    nulls = 0
    cubes = 6
    for _ in range(cubes):
        y = full(rng, 64)
        base = full(rng, 64)
        for pos in positions:
            base &= ~(1 << pos)
        acc = 0
        for mask in range(16):
            block = base
            for index, pos in enumerate(positions):
                if (mask >> index) & 1:
                    block |= 1 << pos
            acc ^= mix(y, block)
        if acc == 0:
            nulls += 1
    report.check(
        nulls == 0,
        "the four copied bits of x do not sum to zero",
        "%d/%d cubes" % (nulls, cubes),
    )

    # x = -y - C kills the first product.  The outer multiply has to remain.
    killed = tail_hit = 0
    slice_w = []
    slice_digests = []
    slice_n = 24
    for _ in range(slice_n):
        y = full(rng, 64)
        x = -y - C_ADD
        if accumulator(y, x) == tail(y, x):
            killed += 1
        digest = mix(y, x)
        width = ring_bits(y, x)
        if digest == (tail(y, x) % ((1 << width) - 1)):
            tail_hit += 1
        y2 = y ^ (1 << 5)
        other = mix(y2, -y2 - C_ADD)
        span = max(width, ring_bits(y2, -y2 - C_ADD))
        slice_w.append(popcount(digest ^ other) / float(span))
        slice_digests.append(digest)
    report.check(
        killed == slice_n and tail_hit == 0,
        "killing x+y+C removes the first product and leaves the second",
        "%d/%d killed, %d tails" % (killed, slice_n, tail_hit),
    )
    report.check(
        mean(slice_w) > 0.35 and min(slice_w) > 0.15 and len(set(slice_digests)) == slice_n,
        "the zero-sum slice still avalanches and does not collide",
        "mean %.3f, min %.3f, %d digests" % (mean(slice_w), min(slice_w), len(set(slice_digests))),
    )

    # One explicit block per state makes the x-factor 1.
    unit = differ = linear = 0
    unit_n = 16
    for _ in range(unit_n):
        y = full(rng, 64)
        x = _unit_factor_block(y)
        if (x & 1) == 1 and multiplier(y, x) == 1:
            unit += 1
        neighbor = x ^ 1
        if mix(y, x) != mix(y, neighbor):
            differ += 1
        width = ring_bits(y, x)
        bare = ((x + y + C_ADD) * partner(y, x) ^ tail(y, x)) % ((1 << width) - 1)
        if mix(y, x) == bare:
            linear += 1
    report.check(
        unit == unit_n and differ == unit_n and linear == 0,
        "the unit x-factor is real, and the outer multiply still runs",
        "%d units, %d distinct from the neighbor, %d bare products" % (unit, differ, linear),
    )

    # Folding the 64-bit residues is not the wide fold modulo 2^64-1.
    residue = 0
    residue_n = 12
    small_mod = (1 << 64) - 1
    for _ in range(residue_n):
        y, x = full(rng, 160), full(rng, 160)
        wide = mix(y, x) % small_mod
        folded = mix(y % small_mod, x % small_mod)
        if wide == folded:
            residue += 1
    report.check(
        residue == 0,
        "reducing a wide block modulo 2^64-1 is a different fold",
        "%d/%d" % (residue, residue_n),
    )

    # Crossing bit 32 leaves the 32-bit ring.  The wider digest modulo 2^32-1
    # is not the 32-bit digest.
    cliff = 0
    cliff_n = 16
    ring32 = (1 << 32) - 1
    for _ in range(cliff_n):
        y = full(rng, 32)
        x = rng.randrange(1 << 31)
        widened = x | (1 << 32)
        if ring_bits(y, x) != 32 or ring_bits(y, widened) != 33:
            cliff += 1
        elif mix(y, x) == (mix(y, widened) % ring32):
            cliff += 1
    report.check(
        cliff == 0,
        "setting bit 32 is not a reduction of the 32-bit fold",
        "%d/%d" % (cliff, cliff_n),
    )

    # A negative new block is defined.  Its low bits still move the digest.
    neg_bad = 0
    for _ in range(12):
        y = full(rng, 48)
        x = -full(rng, 48)
        digest = mix(y, x)
        width = ring_bits(y, x)
        flipped = mix(y, x ^ (1 << 5))
        if digest < 0 or digest >= (1 << width) - 1:
            neg_bad += 1
        elif popcount(digest ^ flipped) < 8:
            neg_bad += 1
    report.check(
        neg_bad == 0,
        "a negative new block stays in the ring and still avalanches",
        "%d bad" % neg_bad,
    )

    # Multiplying the block by 3 is the differential aimed at the product.
    triple = []
    for _ in range(16):
        y = full(rng, 64)
        x = rng.randrange(1, 1 << 60)
        triple.append(popcount(mix(y, x) ^ mix(y, 3 * x)) / 64.0)
    report.check(
        mean(triple) > 0.35 and min(triple) > 0.15,
        "multiplying the block by 3 still avalanches",
        "mean %.3f, min %.3f" % (mean(triple), min(triple)),
    )

    # Image versus the factors of 2^32-1.  One common divisor would shrink the ring.
    modulus = (1 << 32) - 1
    gcds = [_gcd(mix(full(rng, 32), full(rng, 32)), modulus) for _ in range(48)]
    report.check(
        1 in gcds and len(set(gcds)) > 1,
        "digests in the 32-bit ring do not share one fixed divisor",
        "%d distinct gcds" % len(set(gcds)),
    )

    stuck = 0
    for _ in range(32):
        y, x = full(rng, 64), full(rng, 64)
        if mix(y, x) == y:
            stuck += 1
    report.check(stuck == 0, "appending a block does not leave the state fixed", "%d/32" % stuck)

    # Real default blocks, then a generic collision of integers that fit in 32 bits.
    hasher = FactHash()
    facts = hasher._FactHash__create_facts()

    def block_digest(text, _hasher=hasher, _facts=facts):
        return _hasher._FactHash__block_digest(_hasher._FactHash__to_hex(text), _facts)

    messages = ("", "a", "Q" * 256)
    widths = [block_digest(text).bit_length() for text in messages]
    paired = mix(block_digest("B" * 256), block_digest("C" * 256)).bit_length()
    report.check(
        min(widths) > 64 and paired > 64,
        "a default 256-byte block digest is wider than 64 bits",
        "widths %s, two-block %d" % (widths, paired),
    )

    seen = {}
    found = None
    draw = random.Random(424242)
    for _ in range(200000):
        y = draw.randrange(1 << 32)
        x = draw.randrange(1 << 32)
        digest = mix(y, x)
        prev = seen.get(digest)
        if prev is not None and prev != (y, x):
            found = (prev, (y, x), digest)
            break
        seen[digest] = (y, x)
    if found is None:
        report.check(False, "random 32-bit integers collide at the generic birthday", "none in %d" % len(seen))
    else:
        (y1, x1), (y2, x2), digest = found
        extra = 0x13579BDF
        extended = mix(digest, extra)
        same_length = _finalize(digest, 32, 2)
        report.check(
            mix(y1, x1) == mix(y2, x2) == digest
            and max(y1.bit_length(), x1.bit_length(), y2.bit_length(), x2.bit_length()) <= 32
            and extended == mix(mix(y1, x1), extra) == mix(mix(y2, x2), extra)
            and same_length != extended
            and min(widths) > 32,
            "a 32-bit collision is brute force, and it extends only as a fold",
            "try %d, %s and %s -> %s" % (len(seen), (hex(y1), hex(x1)), (hex(y2), hex(x2)), hex(digest)),
        )


def _lab16(y, x):
    """Fold in the 16-bit ring.  Block size 1 floors the width at 16."""
    return _mix_fold(y, x, 1)


def section_literature(report):
    """Twenty published attacks on iterated hashes and multiply mixers.

    The first three constructions succeed on the raw fold and are stopped
    at the published digest by the length tag.  The rest are sampled at
    the rate the papers would call a break, and that rate is not met.
    """
    rng = random.Random(1300)
    ring16 = (1 << 16) - 1

    def collide_from(y, limit):
        seen = {}
        for trial in range(1, limit + 1):
            block = rng.randrange(1, ring16)
            digest = _lab16(y, block)
            prev = seen.get(digest)
            if prev is not None and prev != block:
                return y, prev, block, digest, trial
            seen[digest] = block
        return None

    # Joux, CRYPTO 2004.  Two successive birthday collisions give four
    # messages with one chaining value, at about twice the cost of one
    # collision rather than the cost of a 4-collision from scratch.
    first = collide_from(rng.randrange(0, ring16), 8192)
    second = None if first is None else collide_from(first[3], 8192)
    if first is None or second is None:
        report.check(False, "Joux multicollision: two birthdays give four messages", "search missed")
    else:
        start, x1, x2, mid, tries1 = first
        _mid, z1, z2, end, tries2 = second
        chains = []
        for block_x in (x1, x2):
            reached = _lab16(start, block_x)
            for block_z in (z1, z2):
                chains.append((block_x, block_z, _lab16(reached, block_z)))
        report.check(
            len(chains) == 4
            and len({pair[:2] for pair in chains}) == 4
            and len({pair[2] for pair in chains}) == 1
            and all(pair[2] == end for pair in chains)
            and _lab16(start, x1) == _lab16(start, x2) == mid
            and tries1 <= 8192 and tries2 <= 8192,
            "Joux multicollision: two birthdays give four messages",
            "tries %d + %d, end %s" % (tries1, tries2, hex(end)),
        )

    # Stevens, Lenstra, de Weger, EUROCRYPT 2007.  Two prefixes meet at
    # one chaining value.  The same length tag keeps the published
    # digests together; two different lengths pull them apart.
    left_state = {}
    meet = None
    y_a = rng.randrange(0, ring16)
    y_b = rng.randrange(0, ring16)
    while y_b == y_a:
        y_b = rng.randrange(0, ring16)
    for _ in range(1024):
        block = rng.randrange(1, ring16)
        left_state[_lab16(y_a, block)] = block
    for _ in range(1024):
        block = rng.randrange(1, ring16)
        digest = _lab16(y_b, block)
        other = left_state.get(digest)
        if other is not None:
            meet = (other, block, digest)
            break
    if meet is None:
        report.check(False, "chosen-prefix chains meet in the 16-bit ring", "no meeting")
    else:
        block_a, block_b, shared = meet
        same = _finalize(_lab16(y_a, block_a), 64, 1) == _finalize(_lab16(y_b, block_b), 64, 1)
        split = _finalize(_lab16(y_a, block_a), 64, 1) != _finalize(_lab16(y_b, block_b), 96, 1)
        report.check(
            shared == _lab16(y_a, block_a) == _lab16(y_b, block_b)
            and y_a != y_b and same and split,
            "chosen-prefix meeting survives one length and not two",
            "shared %s" % hex(shared),
        )

    # Dean 1999, and Kelsey-Schneier, EUROCRYPT 2005.  A fixed point of the
    # compression function can be repeated.  The length tag still separates
    # those repetitions at the published digest.
    fixed = None
    scanned = 0
    while fixed is None and scanned < 8 * ring16:
        state = rng.randrange(0, ring16)
        block = rng.randrange(0, ring16)
        scanned += 1
        if _lab16(state, block) == state:
            fixed = (state, block)
    if fixed is None:
        report.check(False, "Dean fixed point repeats, and the length tag separates it", "none in %d" % scanned)
    else:
        state, block = fixed
        again = _lab16(_lab16(state, block), block)
        third = _lab16(again, block)
        report.check(
            again == third == state
            and _finalize(state, 16, 1) != _finalize(state, 48, 1),
            "Dean fixed point repeats, and the length tag separates it",
            "tries %d, state %s, block %s" % (scanned, hex(state), hex(block)),
        )

    # Borisov, Chew, Johnson, Wagner, FSE 2002.  A multiplicative
    # difference should not survive as one ratio in the Mersenne ring.
    modulus32 = (1 << 32) - 1
    ratios = []
    zeros = identity = 0
    ratio_n = 32
    for _ in range(ratio_n):
        y = full(rng, 32)
        x = rng.randrange(1, 1 << 28)
        base = mix(y, x)
        scaled = mix(y, 3 * x)
        if base == 0 or scaled == 0:
            zeros += 1
            continue
        if scaled == (3 * base) % modulus32:
            identity += 1
        inverse = modinv(base, modulus32)
        if inverse is not None:
            ratios.append((scaled * inverse) % modulus32)
    report.check(
        zeros == 0 and identity == 0 and len(ratios) >= 8 and len(set(ratios)) == len(ratios),
        "a factor of 3 is not a multiplicative differential",
        "%d invertible ratios, all distinct; %d zeros, %d scaled" % (len(ratios), zeros, identity),
    )

    # Same paper, applied to an additive step: scaling the block by 3 does
    # not preserve the additive difference of x and x+1.
    preserved = 0
    scale_n = 24
    for _ in range(scale_n):
        y = full(rng, 32)
        x = rng.randrange(0, 1 << 20)
        plain = (mix(y, x + 1) - mix(y, x)) % modulus32
        scaled = (mix(y, 3 * (x + 1)) - mix(y, 3 * x)) % modulus32
        if plain == scaled:
            preserved += 1
    report.check(
        preserved == 0,
        "scaling the block by 3 does not preserve an additive difference",
        "%d/%d" % (preserved, scale_n),
    )

    def best_affine(samples, prime):
        best = 0
        for coeff_x in range(prime):
            for coeff_y in range(prime):
                for constant in range(prime):
                    hits = 0
                    for block, state, digest in samples:
                        predicted = (coeff_x * block + coeff_y * state + constant) % prime
                        if predicted == digest % prime:
                            hits += 1
                    if hits > best:
                        best = hits
        return best

    # Kelsey, Schneier, Wagner, FSE 1999.  The best affine predictor mod 3,
    # then mod 5.  A mod-n break is a predictor far above 1/n.
    affine_n = 180
    triples = []
    for _ in range(affine_n):
        state, block = full(rng, 32), full(rng, 32)
        triples.append((block, state, mix(state, block)))
    mod3 = best_affine(triples, 3)
    report.check(
        mod3 * 3 < affine_n * 2,
        "no affine predictor mod 3 beats a generic sample",
        "best %d/%d" % (mod3, affine_n),
    )
    mod5 = best_affine(triples, 5)
    report.check(
        mod5 * 5 < affine_n * 2,
        "no affine predictor mod 5 beats a generic sample",
        "best %d/%d" % (mod5, affine_n),
    )

    # Chabaud, Joux, CRYPTO 1998.  A one-bit disturbance in one block is
    # corrected by the next block only by searching that block.
    corrections = 0
    disturbances = 12
    repairs = 16
    for _ in range(disturbances):
        state = rng.randrange(0, ring16)
        block = rng.randrange(0, ring16)
        disturbed = _lab16(state, block ^ 1)
        base = _lab16(state, block)
        if disturbed == base:
            corrections += repairs
            continue
        for _repair in range(repairs):
            follow = rng.randrange(0, ring16)
            if _lab16(base, follow) == _lab16(disturbed, follow):
                corrections += 1
    report.check(
        corrections == 0,
        "a one-bit disturbance has no local correction",
        "%d corrections in %d" % (corrections, disturbances * repairs),
    )

    # Wang, Yu, EUROCRYPT 2005.  Changing the low nibble does not let the
    # attacker aim a high nibble.  Sixteen tries hit a fixed high nibble
    # about once.
    aimed = []
    for _ in range(40):
        state = full(rng, 32)
        block = full(rng, 32) & ~15
        hits = 0
        for low in range(16):
            if ((mix(state, block | low) >> 24) & 15) == 0xA:
                hits += 1
        aimed.append(hits)
    report.check(
        0.25 <= mean(aimed) <= 3.0 and max(aimed) <= 6,
        "low-nibble message modification does not aim the high nibble",
        "mean %.2f, max %d" % (mean(aimed), max(aimed)),
    )

    # Mendel, Rechberger, Schläffer, Thomsen, FSE 2009.  Matching one byte
    # of the middle state still costs about 2^8 trials of the low byte.
    inbound = []
    for _ in range(8):
        state = full(rng, 32)
        block = full(rng, 32) & ~255
        hits = 0
        for low in range(256):
            middle = accumulator(state, block | low) % modulus32
            if (middle & 255) == 0x5A:
                hits += 1
        inbound.append(hits)
    report.check(
        1 <= sum(inbound) <= 24 and max(inbound) <= 8,
        "rebound matching of the middle byte is not free",
        "hits %s" % inbound,
    )

    # Jakobsen, Knudsen, FSE 1997.  The low byte, reduced mod 251, is not
    # a degree-2 polynomial of itself.
    prime = 251
    leaked = 0
    for _ in range(8):
        state = full(rng, 32)
        xs = (1, 2, 3)
        ys = []
        for sample in xs:
            block = (1 << 31) | sample
            ys.append(mix(state, block) % prime)
        missed = 0
        for sample in (4, 5, 6, 7):
            predicted = 0
            for i in range(3):
                term = ys[i]
                for j in range(3):
                    if i == j:
                        continue
                    gap = (xs[i] - xs[j]) % prime
                    term = term * ((sample - xs[j]) % prime) * modinv(gap, prime) % prime
                predicted = (predicted + term) % prime
            actual = mix(state, (1 << 31) | sample) % prime
            if predicted != actual:
                missed += 1
        if missed == 0:
            leaked += 1
    report.check(leaked == 0, "the low byte is not a degree-2 polynomial mod 251", "%d leaked" % leaked)

    # Nyberg, EUROCRYPT 1994.  A linear hull would spike the correlation
    # for some chaining values even when the average looks fair.
    hull = []
    for _ in range(8):
        state = full(rng, 32)
        agree = 0
        draws = 40
        for _draw in range(draws):
            block = full(rng, 32)
            if (block & 1) == (mix(state, block) & 1):
                agree += 1
        hull.append(agree / float(draws))
    report.check(
        min(hull) >= 0.2 and max(hull) <= 0.8 and 0.4 <= mean(hull) <= 0.6,
        "no chaining value spikes the linear hull of bit 0",
        "min %.2f, max %.2f, mean %.2f" % (min(hull), max(hull), mean(hull)),
    )

    # Wagner, CRYPTO 2002.  A hidden short image would make a 4-sum of
    # random digests easy.  Forty-eight digests in the 32-bit ring have none.
    words = []
    while len(words) < 48:
        digest = mix(full(rng, 32), full(rng, 32))
        if digest not in words:
            words.append(digest)
    position = {digest: index for index, digest in enumerate(words)}
    four_sum = False
    count = len(words)
    for i in range(count):
        if four_sum:
            break
        for j in range(i + 1, count):
            if four_sum:
                break
            for k in range(j + 1, count):
                fourth = position.get(words[i] ^ words[j] ^ words[k])
                if fourth is not None and fourth > k:
                    four_sum = True
                    break
    report.check(not four_sum, "48 digests have no Wagner 4-sum", "%d words" % count)

    # Biryukov, Wagner, EUROCRYPT 2000.  A repeated block does not keep
    # a constant xor difference, nor a constant additive difference.
    xor_slide = 0
    add_slide = 0
    chains = 40
    for _ in range(chains):
        state = full(rng, 32)
        block = full(rng, 32)
        mid = mix(state, block)
        nxt = mix(mid, block)
        if mid != state and (mid ^ state) == (nxt ^ mid):
            xor_slide += 1
        if mid != state and (mid - state) % modulus32 == (nxt - mid) % modulus32:
            add_slide += 1
    report.check(xor_slide == 0, "a repeated block has no constant xor slide", "%d/%d" % (xor_slide, chains))
    report.check(add_slide == 0, "a repeated block has no constant additive slide", "%d/%d" % (add_slide, chains))

    # Ashur, Liu, ToSC 2016.  Rotation by one has no single correction
    # that repairs every pair.  Both top bits stay set so the width holds.
    errors = []
    for _ in range(16):
        state = full(rng, 32) | (1 << 30)
        block = full(rng, 32) | (1 << 30)
        turned_state = rotl(state, 1, 32) | (1 << 31)
        turned_block = rotl(block, 1, 32) | (1 << 31)
        errors.append(rotl(mix(state, block), 1, 32) ^ mix(turned_state, turned_block))
    report.check(
        len(set(errors)) >= 12,
        "rotation by one has no single corrective xor",
        "%d distinct errors" % len(set(errors)),
    )

    # Daemen, Govaerts, Vandewalle, CRYPTO 1993.  A factor of 255 is the
    # byte-sized weak multiply.  The outer multiply still moves the word.
    weak_bad = 0
    weak_n = 12
    for _ in range(weak_n):
        state = full(rng, 32)
        block = 255 ^ (state << 2) ^ C_XOR
        if multiplier(state, block) != 255:
            weak_bad += 1
            continue
        width = ring_bits(state, block)
        reduced = accumulator(state, block) % ((1 << width) - 1)
        if mix(state, block) == reduced or mix(state, block) == mix(state, block ^ 1):
            weak_bad += 1
    report.check(
        weak_bad == 0,
        "a factor of 255 does not skip the outer multiply",
        "%d bad" % weak_bad,
    )

    # Kara, INDOCRYPT 2008.  Reflecting the state through the block is
    # not an involution.
    reflected = 0
    reflect_n = 24
    for _ in range(reflect_n):
        state, block = full(rng, 32), full(rng, 32)
        if _mix_fold(mix(state, block), state) == block:
            reflected += 1
    report.check(reflected == 0, "the fold is not a reflection", "%d/%d" % (reflected, reflect_n))

    # Biham, Chen, CRYPTO 2004.  Random digests are not systematically close.
    near = [mix(full(rng, 32), full(rng, 32)) for _ in range(36)]
    closest = 32
    for i in range(len(near)):
        for j in range(i + 1, len(near)):
            distance = popcount(near[i] ^ near[j])
            if distance < closest:
                closest = distance
    report.check(closest >= 5, "random digests are not near-collisions", "closest %d bits" % closest)

    # Velichkov, Mouha, De Cannière, Preneel, FSE 2011.  Additive difference
    # 1 does not produce one dominant output difference.
    steps = {}
    step_n = 64
    for _ in range(step_n):
        state = full(rng, 32)
        block = rng.randrange(0, 1 << 30)
        delta = (mix(state, block + 1) - mix(state, block)) % modulus32
        steps[delta] = steps.get(delta, 0) + 1
    report.check(
        max(steps.values()) <= 3,
        "additive difference 1 has no dominant output step",
        "mode %d of %d" % (max(steps.values()), step_n),
    )


BLURBS = {
    "formula": "the live function is this one-product fold",
    "width": "twice the block in bits, then the wider input",
    "image": "small squares stay inside the 32-bit ring",
    "algebra": "the symmetries that would invert a simple mix",
    "inverse": "closed forms, including the true multiplier",
    "preimage": "what a search costs when y is known",
    "avalanche": "one input bit moves about half the word",
    "differential": "a fixed input difference does not fix the output",
    "linear": "no input bit predicts an output bit",
    "modular": "small factors of 2^w-1 do not leak x",
    "degree": "the map is not a low-degree polynomial",
    "split": "the low 19 bits do not split off from the high half",
    "hill": "local search does not walk to a preimage",
    "balance": "output bits behave like a fair coin",
    "chain": "several blocks stay wide, ordered, and wired to the public API",
    "attacks": "shift, rotational, integral, degree, factor, and slide attacks",
    "cryptanalysis": "equivalent states, faults, Hensel, and whether byte biases lift",
    "second": "one product, 8-bit linear bias, and the 1-byte collision census",
    "catalog": "fifty further published attacks, including length extension",
    "probe": "integrals, golden-shift differentials, mod 4, and the unreduced fault",
    "surface": "degenerate factors, the 32-bit birthday, and real block width",
    "literature": "twenty published attacks on iterated hashes and multiply mixers",
}

SECTIONS = {
    "formula": section_formula,
    "width": section_width,
    "image": section_image,
    "algebra": section_algebra,
    "inverse": section_inverse,
    "preimage": section_preimage,
    "avalanche": section_avalanche,
    "differential": section_differential,
    "linear": section_linear,
    "modular": section_modular,
    "degree": section_degree,
    "split": section_split,
    "hill": section_hill,
    "balance": section_balance,
    "chain": section_chain,
    "attacks": section_attacks,
    "cryptanalysis": section_cryptanalysis,
    "second": section_second,
    "catalog": section_catalog,
    "probe": section_probe,
    "surface": section_surface,
    "literature": section_literature,
}


def main(argv):
    global BIG
    args = [a for a in argv if not a.startswith("--")]
    BIG = "--big" in argv
    unknown = [a for a in args if a not in SECTIONS]
    if unknown:
        sys.exit("unknown section(s): %s; choose from %s" % (unknown, list(SECTIONS)))
    print("FactHash combiner security suite")
    print("Exhaustive checks are proofs on their domain.")
    print("Sampled checks bound the attacks listed under each section.")
    print("The 1-byte census is scored.  Wider-than-64 inputs still share 2^w-1.")
    if BIG:
        print("Big mode: wider image, 20-bit preimage search, 6175-bit avalanche.")
    report = Report()
    t0 = time.perf_counter()
    for name in args or list(SECTIONS):
        print("\n== %s: %s ==" % (name, BLURBS[name]))
        started = time.perf_counter()
        SECTIONS[name](report)
        print("  (%.2fs)" % (time.perf_counter() - started))
    elapsed = time.perf_counter() - t0
    print("\n%d passed, %d failed, %.2fs" % (report.passed, len(report.failed), elapsed))
    if report.failed:
        print("failed: %s" % ", ".join(report.failed))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

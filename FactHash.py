# FactHash.py — Copyright 2011-2026 Bobby Kramer
# Licensed under the Apache License, Version 2.0 — see LICENSE and NOTICE
#
# Usage:
#   from FactHash import FactHash
#   print(FactHash().facthash_digest_string("hello"))
# Papers / proofs: papers/ , proofs/ , lean/

from __future__ import annotations

import binascii
import sys
from typing import Dict, List, Optional, Sequence, Tuple

BLOCK_SIZE_BYTES = 256


def _mod_mersenne(value: int, width: int) -> int:
    # Same residue as value % (2^width - 1). The width-bit limbs are added
    # instead of dividing. An exact multiple of the modulus is 0.
    modulus = (1 << width) - 1
    negative = value < 0
    n = -value if negative else value
    while n > modulus:
        n = (n & modulus) + (n >> width)
    if n == modulus:
        n = 0
    if negative and n:
        n = modulus - n
    return n


def _mix_fold(state: int, block_k: int, block_size_bytes: int = BLOCK_SIZE_BYTES) -> int:
    # Mix one new block into the previous digest.
    # x is the new block. y is the digest so far.
    # The ring is 2^width - 1. The width is at least twice the block size
    # in bits, so a collision search meets a brute-force walk of one block.
    # A wider input keeps that wider width.
    x = block_k
    y = state

    # Three odd public words. Each has one job. None of them is a key.
    # ADD is the offset in the sum x + y + ADD, and it is xored into the
    # y-side factor. The product's first term is zero at x = -y - ADD,
    # which is not the same pair as x = -y, and not the pair of zeros.
    ADD = 0xD1B54A32D192ED03
    # MIX is xored into the x-side factor only. That factor is then not
    # the y-side factor with the two inputs swapped.
    MIX = 0xBF58476D1CE4E5B9
    # SPREAD is the 64-bit golden-ratio word. The new block is multiplied
    # by it and shifted into both xor tails, so a high bit of that block
    # moves down into bits the product would otherwise leave still.
    SPREAD = 0x9E3779B97F4A7C15

    width = max(x.bit_length(), y.bit_length(), block_size_bytes * 16)
    if width < 1:
        width = 1

    # | 1 forces each factor odd, which erases that factor's own bit 0.
    # Copy the erased bit into three higher positions first, or a one-bit
    # change of the input's low bit would vanish from the digest.
    x_bit0 = x & 1
    y_bit0 = y & 1
    x_factor = (
        ((x ^ (y << 2) ^ MIX) | 1)
        ^ (x_bit0 << 11)
        ^ (x_bit0 << 23)
        ^ (x_bit0 << 41)
    )
    y_factor = (
        ((y ^ (x << 1) ^ ADD) | 1)
        ^ (y_bit0 << 7)
        ^ (y_bit0 << 19)
        ^ (y_bit0 << 37)
    )

    # One product of both inputs and both factors. The shifts move a
    # high-bit change down into bits the product would otherwise leave still.
    mixed = (
        (x + y + ADD) * x_factor * y_factor
        ^ (y >> 7)
        ^ (x >> 19)
        ^ ((x * SPREAD) >> 3)
    )

    # That product is wider than the ring. Add its limbs down before the
    # second multiply so the multiply stays at this width. The second
    # multiply still runs before the final reduction, so a one-bit change
    # of the residue spreads across the word.
    mixed = _mod_mersenne(mixed, width)
    folded = (
        mixed * ((mixed ^ (x << 1) ^ (y << 3) ^ ADD) | 1)
        ^ (mixed >> 17)
        ^ (x >> 11)
        ^ ((x * SPREAD) >> 5)
    )
    return _mod_mersenne(folded, width)


# Low 64 bits of the one extra block mixed in after a multi-block message.
# The message bit length is shifted above this tag. The tag is odd, and it
# is not ADD, MIX, or SPREAD, so that final block is neither a bare length
# nor one of the three mix words.
_FINAL_TAG = 0xC13FA9A902A6328F


def _finalize(state: int, bit_length: int, block_size_bytes: int = BLOCK_SIZE_BYTES) -> int:
    # One extra mix after a multi-block message. A single block is published
    # as its block digest, so this is not called for that case. The result
    # is not fed back in as the state of another block. The length sits
    # above the tag, so two multi-block messages of different lengths do
    # not share a final block.
    return _mix_fold(state, (bit_length << 64) | _FINAL_TAG, block_size_bytes)


class FactHash:
    """FactHash — factoradic mix hash (Python 3)."""

    _FACTS_CACHE: Optional[Dict[int, int]] = None
    _FACTS_LIST_CACHE: Optional[List[int]] = None  # index k holds (k+1)!
    # m -> [(first k, last k, product of divisors (k+1))].  32 divisors each.
    _DIVISOR_BUNDLES: Dict[int, List[Tuple[int, int, int]]] = {}

    def __init__(self, block_size_bytes: Optional[int] = None):
        self.BLOCK_SIZE_BYTES = (
            BLOCK_SIZE_BYTES
            if block_size_bytes is None
            else int(block_size_bytes)
        )

    # ------------------------------------------------------------------
    # Internals
    # ------------------------------------------------------------------
    def __find_coefficient(self, k: int, total: int) -> int:
        return total // k

    def __factorial_add_until_hits_total(self, total: int, fact_list: Optional[List[int]] = None) -> int:
        """Largest m with m! ≤ total.  Uses cached factorials when available."""
        if total <= 0:
            return 0
        facts = fact_list if fact_list is not None else self.__fact_list()
        # facts[i] == (i+1)!; find largest i with facts[i] <= total, return i+1
        lo, hi = 0, len(facts) - 1
        ans = 0
        while lo <= hi:
            mid = (lo + hi) // 2
            if facts[mid] <= total:
                ans = mid + 1  # (mid+1)!
                lo = mid + 1
            else:
                hi = mid - 1
        return ans

    def __to_hex(self, s) -> str:
        if not s:
            return ""
        if isinstance(s, str):
            s = s.encode("latin-1")
        return binascii.hexlify(s).decode("ascii")

    def __create_facts(self) -> Dict[int, int]:
        # Max injective block int is < (B+1)*256^B; only need m! past that.
        # Grow the class cache if a later instance needs a larger B.
        B = self.BLOCK_SIZE_BYTES
        limit = (B + 1) << (8 * B)

        facts = FactHash._FACTS_CACHE
        if facts is not None:
            assert FactHash._FACTS_LIST_CACHE is not None
            if FactHash._FACTS_LIST_CACHE[-1] > limit:
                return facts
            i = len(facts) + 1
            tmp = FactHash._FACTS_LIST_CACHE[-1]
        else:
            facts = {}
            tmp = 1
            i = 1

        while True:
            tmp *= i
            facts[i - 1] = tmp
            if tmp > limit:
                break
            i += 1

        FactHash._FACTS_CACHE = facts
        FactHash._FACTS_LIST_CACHE = [facts[j] for j in range(len(facts))]
        return facts

    def __fact_list(self) -> List[int]:
        self.__create_facts()
        assert FactHash._FACTS_LIST_CACHE is not None
        return FactHash._FACTS_LIST_CACHE

    def __unique_val(self, x: int, y: int, a: int) -> int:
        return ((a + 1) * x) + y + 1

    def factoradic_coefficients(self, n: int, fact_arr: Optional[Dict[int, int]] = None) -> Tuple[int, List[int]]:
        """
        Return (m, [c_m, c_{m-1}, ..., c_1]) for n ≥ 0 — the greedy factoradic digits.
        Public so the proof suite can audit the algebraic core directly.
        """
        if fact_arr is None:
            fact_arr = self.__create_facts()
        fact_list = self.__fact_list()
        if n <= 0:
            return 0, []
        m = self.__factorial_add_until_hits_total(n, fact_list)
        coeffs: List[int] = []
        rem = n
        for k in range(m, 0, -1):
            fk = fact_arr[k - 1]
            c = self.__find_coefficient(fk, rem)
            coeffs.append(c)
            rem -= fk * c
        return m, coeffs

    def reconstruct_from_factoradic(self, coeffs_high_to_low: Sequence[int]) -> int:
        """Inverse of factoradic_coefficients: Σ c_k·k! with coeffs = [c_m..c_1]."""
        m = len(coeffs_high_to_low)
        total = 0
        for i, c in enumerate(coeffs_high_to_low):
            k = m - i
            # k!
            fk = 1
            for j in range(2, k + 1):
                fk *= j
            total += c * fk
        return total

    def __injective_block_int(self, hex_str: str) -> int:
        """(C8) Injective block integer: N = L·256^B + body; see header (C8)."""
        h = hex_str.replace("0x", "").replace("L", "")
        if len(h) % 2 == 1:
            h = "0" + h
        raw = binascii.unhexlify(h) if h else b""
        B = self.BLOCK_SIZE_BYTES
        if len(raw) > B:
            raw = raw[:B]
        L = len(raw)
        if L == 0:
            body = (b"\x80" + b"\x00" * (B - 1)) if B else b"\x80"
        else:
            body = raw + b"\x00" * (B - L)
        return (L << (8 * B)) | int.from_bytes(body, "big")

    def __divisor_bundles(self, m: int) -> List[Tuple[int, int, int]]:
        # 2·3·…·33, then the next 32 divisors, and so on.  Built once per m.
        cached = FactHash._DIVISOR_BUNDLES.get(m)
        if cached is not None:
            return cached
        bundles: List[Tuple[int, int, int]] = []
        k = 1
        while k <= m:
            end = min(m, k + 31)
            prod = 1
            for j in range(k, end + 1):
                prod *= j + 1
            bundles.append((k, end, prod))
            k = end + 1
        FactHash._DIVISOR_BUNDLES[m] = bundles
        return bundles

    def __block_digest(self, n: str, fact_arr: Dict[int, int]) -> int:
        """Single-block digest as an integer (format with __format_kappa later)."""
        n = n.replace("0x", "").replace("L", "")
        original_hex_len = len(n)
        coe_mult = int(n, 16) if n else 0
        tmp_n = coe_mult

        # (C8) factoradic digits from injective block int — not zero-fill pad
        n_int = self.__injective_block_int(n)

        fact_list = self.__fact_list()
        highest_tmp_fact = self.__factorial_add_until_hits_total(n_int, fact_list)
        m = highest_tmp_fact

        # Factoradic digits n_int = c_m*m! + ... + c_1*1!.  Divide the divisors
        # out in bundles (2·3·…·33, then the next 32, and so on).  The remainder
        # of each bundle splits into the same c_k as dividing by 2, 3, 4, ...
        coe = [0] * (m + 1)
        rest = n_int
        for start, end, prod in self.__divisor_bundles(m):
            rest, rem = divmod(rest, prod)
            for k in range(start, end + 1):
                rem, coe[k] = divmod(rem, k + 1)

        # Mix from the top digit down (UniqueVal per digit).  Batch consecutive
        # s ↦ s·U+1 steps while the composed multiplier fits in a machine word.
        unique_val = self.__unique_val
        k = m
        while k > 0:
            mul, add = 1, 0
            while k > 0:
                u = unique_val(coe[k], k, m)
                add = add * u + 1
                mul *= u
                k -= 1
            coe_mult = coe_mult * mul + add

        # (B5) m=0: κ = -(ℓ+1) (signed); see header.  m≥1: κ = M0 − (2 n0 m + 1).
        if highest_tmp_fact == 0:
            coe_mult = -(original_hex_len + 1)
        else:
            coe_mult = coe_mult - ((2 * tmp_n * highest_tmp_fact) + 1)
        return self.__do_xor_on_hex(self.__format_kappa(coe_mult), n)

    def __format_kappa(self, kappa: int) -> str:
        if kappa >= 0:
            return format(kappa, "x")
        return "-" + format(-kappa, "x")

    def __parse_kappa(self, num: str) -> int:
        num = num.replace("0x", "").replace("L", "")
        if not num:
            return 0
        if num.startswith("-"):
            return -int(num[1:], 16)
        return int(num, 16)

    def __do_xor_on_hex(self, num: str, blk: str) -> int:
        # 2011 combiner: XOR κ with the message hex tiled to κ's hex width.
        if not blk:
            return self.__parse_kappa(num)
        width = len(num)
        blk = (blk * (width // len(blk) + 1))[:width]
        return int(blk, 16) ^ self.__parse_kappa(num)

    # ------------------------------------------------------------------
    # Public digests — full κ (large integer hex), not truncated to B bytes
    # ------------------------------------------------------------------
    def facthash_digest_number(self, input_num: int, fact_arr: Optional[Dict[int, int]] = None) -> str:
        if fact_arr is None:
            fact_arr = self.__create_facts()
        number = int(input_num)
        hk = format(number, "x")
        # A number is one block.  Publish that block digest.
        state = self.__block_digest(hk, fact_arr)
        return self.__format_kappa(state)

    def facthash_digest_string(self, str_input: str) -> str:
        fact_arr = self.__create_facts()
        BLOCK_SIZE = self.BLOCK_SIZE_BYTES * 2  # hex digits
        c = self.__to_hex(str_input)
        # (B6) Do not alias empty message to hex "00" (that is already byte 0x00).
        bit_length = (len(c) // 2) * 8

        if len(c) <= BLOCK_SIZE:
            # One block.  The block digest is the published value.
            state = self.__block_digest(c, fact_arr)
        else:
            state = 0
            first = True
            for offset in range(0, len(c), BLOCK_SIZE):
                block = c[offset:offset + BLOCK_SIZE]
                block_k = self.__block_digest(block, fact_arr)  # (B1) self. restored
                if first:
                    state = block_k
                    first = False
                else:
                    state = _mix_fold(state, block_k, self.BLOCK_SIZE_BYTES)
            state = _finalize(state, bit_length, self.BLOCK_SIZE_BYTES)
        return self.__format_kappa(state)

    def facthash_digest_file(self, file_input: str) -> Optional[str]:
        fact_arr = self.__create_facts()
        BLOCK_SIZE = self.BLOCK_SIZE_BYTES
        state = 0
        total_bytes = 0
        blocks = 0
        try:
            with open(file_input, "rb") as f:
                blk = f.read(BLOCK_SIZE)
                while blk:  # (B4)
                    c = self.__to_hex(blk)
                    block_k = self.__block_digest(c, fact_arr)
                    if blocks == 0:
                        state = block_k
                    else:
                        state = _mix_fold(state, block_k, self.BLOCK_SIZE_BYTES)
                    blocks += 1
                    total_bytes += len(blk)
                    blk = f.read(BLOCK_SIZE)
        except OSError:
            return None
        # One block is published as that block digest.  An empty file has
        # no block, so the value stays 0.  Two or more blocks take the final mix.
        if blocks > 1:
            state = _finalize(state, total_bytes * 8, self.BLOCK_SIZE_BYTES)
        return self.__format_kappa(state)

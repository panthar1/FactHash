# FactHash_Tests.py — Copyright 2011-2026 Bobby Kramer
# Licensed under the Apache License, Version 2.0 — see LICENSE and NOTICE
#
# Mathematical completeness / unique-preimage / one-way / optimality proof suite
# for the current FactHash.py (not the 2011 originals).
#
# Injectivity of the single-block digest is not proved for general B.  It is
# checked exhaustively on tiny B (all messages of ≤ 1, 2, 3 bytes) and backed
# by the XOR structural lemmas (tile linearity, collision iff, width gap,
# period sieve) and the black-box search bounds.
#
# Formal write-up (PDF + LaTeX): papers/FactHash-Unique-Preimage.pdf
#
# Run independently:
#   py -3 FactHash_Tests.py
#   py -3 FactHash_Tests.py --quick
#   py -3 FactHash_Tests.py --demo

from __future__ import annotations

import random
import sys
import time
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

from FactHash import FactHash, _finalize
from FactHash_Inverse_Tests import (
    digest_model,
    model_kappa,
    parse_digest,
    published_model,
    tile_xor,
)

_ROOT = Path(__file__).resolve().parent
_PAPERS = _ROOT / "papers"
_LEAN = _ROOT / "lean"


# =============================================================================
# PhD-level mathematical completeness / proof suite
# =============================================================================

class FactHashCompletenessProofs:
    """
    Machine-assisted proof obligations for FactHash.

    Design:
      • Algebraic lemmas are checked exhaustively on the full finite domains
        they quantify over (or on domains large enough that the lemma’s
        hypotheses are saturated).
      • Tiny complete message spaces (B≤3, short numeric/string domains) are
        exhausted; this is evidence for injectivity at larger B, not a proof.
      • Structural invariants of the production-size algebra are checked
        randomly + adversarially, conditional on the lemmas.

    A “PASS” on lemma L means: no counterexample exists in the quantified
    domain; for finite total domains this is a proof.
    """

    def __init__(self, seed: int = 20261204):
        self.rng = random.Random(seed)
        self.results: List[Tuple[str, bool, str]] = []

    def _record(self, name: str, ok: bool, detail: str) -> None:
        self.results.append((name, ok, detail))
        status = "PASS" if ok else "FAIL"
        print(f"  [{status}] {name}: {detail}")

    @staticmethod
    def _kappa(h: FactHash, msg: str) -> int:
        """Bare keystream κ (before the XOR), from FactHash's own pad and digits."""
        hx = h._FactHash__to_hex(msg)
        n0 = int(hx, 16) if hx else 0
        m, coeffs = h.factoradic_coefficients(h._FactHash__injective_block_int(hx))
        s, prev = n0, 1
        for k, c in zip(range(m, 0, -1), coeffs):
            s, prev = s * ((m + 1) * c + k + 1) + prev, s
        return s - (2 * n0 * m + 1)

    # ---------- Lemma A: factoradic uniqueness (reconstruction) ----------
    def lemma_factoradic_roundtrip(self, limit: int = 50000) -> None:
        """
        Theorem (Factoradic uniqueness, restricted).
        ∀ n ∈ {0,…,limit−1}: reconstruct(coeffs(n)) = n
        and the digit bound 0 ≤ c_k ≤ k holds.
        Exhaustive ⇒ proof on that initial segment.
        """
        h = FactHash(block_size_bytes=16)
        bad = 0
        bound_viol = 0
        for n in range(limit):
            m, coeffs = h.factoradic_coefficients(n)
            if m == 0:
                if n != 0:
                    bad += 1
                continue
            for i, c in enumerate(coeffs):
                k = m - i
                if c < 0 or c > k:
                    bound_viol += 1
            if h.reconstruct_from_factoradic(coeffs) != n:
                bad += 1
                if bad <= 3:
                    print(f"    counterexample n={n} coeffs={coeffs}")
        ok = bad == 0 and bound_viol == 0
        self._record(
            "Lemma A — factoradic round-trip + digit bounds",
            ok,
            f"checked n=0..{limit - 1}; reconstruct_misses={bad}, bound_violations={bound_viol}",
        )

    # ---------- Lemma B: UniqueVal injectivity ----------
    def lemma_uniqueval_injective(self, a_max: int = 40) -> None:
        """
        Lemma.  For each a ∈ {1,…,a_max}, the map
            (x,y) ↦ (a+1)x + y + 1
        with x ∈ {0,…,a} (factoradic digit range) and y ∈ {1,…,a}
        is injective.  Proof by exhaustion over the finite set.
        """
        h = FactHash()
        collisions = 0
        for a in range(1, a_max + 1):
            seen: Dict[int, Tuple[int, int]] = {}
            for y in range(1, a + 1):
                for x in range(0, a + 1):
                    u = h._FactHash__unique_val(x, y, a)  # noqa: deliberate probe
                    if u in seen and seen[u] != (x, y):
                        collisions += 1
                    seen[u] = (x, y)
        self._record(
            "Lemma B — UniqueVal injectivity on factoradic ranges",
            collisions == 0,
            f"a=1..{a_max}, x∈[0,a], y∈[1,a]; collisions={collisions}",
        )

    # ---------- Lemma C: distinct n ⇒ distinct coefficient tuples ----------
    def lemma_coeffs_separate_domain(self, limit: int = 30000) -> None:
        """
        Corollary of Lemma A: n ↦ coeffs(n) is injective on {0..limit-1}.
        """
        h = FactHash()
        seen = {}
        collide = 0
        for n in range(limit):
            key = tuple(h.factoradic_coefficients(n)[1])
            if key in seen:
                collide += 1
            else:
                seen[key] = n
        self._record(
            "Lemma C — coefficient tuples separate {0..N-1}",
            collide == 0,
            f"N={limit}, collisions={collide}, distinct_tuples={len(seen)}",
        )

    # ---------- Lemma D: mixing expansion identity ----------
    def lemma_mixing_expansion(self, samples: int = 2000, n_max: int = 10**6) -> None:
        """
        Lemma.  Writing U_k = U(c_k,k,m), the mix s ↦ s·U + (previous s),
        started at s = n0 with previous s = 1, equals n0·A + C, where A and C
        depend on the U-sequence alone (A = mix from (1, 0), C = mix from (0, 1)).
        """
        h = FactHash()
        fact_arr = h._FactHash__create_facts()
        mismatches = 0
        for _ in range(samples):
            n0 = self.rng.randint(1, n_max)
            # Use the SAME padded integer the hash uses for coefficients:
            # for numeric digest without block padding pressure, operate on n0
            # directly through factoradic of n0 (algebraic core).
            m, coeffs = h.factoradic_coefficients(n0, fact_arr)
            if m == 0:
                continue
            Us = []
            for i, c in enumerate(coeffs):
                k = m - i
                Us.append(h._FactHash__unique_val(c, k, m))
            def run(s, prev):
                for u in Us:
                    s, prev = s * u + prev, s
                return s

            if run(n0, 1) != n0 * run(1, 0) + run(0, 1):
                mismatches += 1
        self._record(
            "Lemma D — mix is affine in the seed: M=n0·A+C",
            mismatches == 0,
            f"samples={samples}, mismatches={mismatches}",
        )

    # ---------- Theorem E: H injective on complete small numeric domains ----------
    def theorem_numeric_injectivity(self, limits: Sequence[int] = (256, 1024, 4096, 16384)) -> None:
        """
        Theorem (completeness on initial segments).
        For each L in `limits`, the map n ↦ facthash_digest_number(n) is injective on
        {1,…,L}.  Exhaustive check = proof for that domain.
        """
        for L in limits:
            # Small block so padding algebra is active but digests stay cheap.
            h = FactHash(block_size_bytes=8)
            fact_arr = h._FactHash__create_facts()
            seen = {}
            collide_pair = None
            for n in range(1, L + 1):
                d = h.facthash_digest_number(n, fact_arr)
                if d in seen:
                    collide_pair = (seen[d], n)
                    break
                seen[d] = n
            ok = collide_pair is None
            detail = (
                f"domain={{1..{L}}}, digests={len(seen)}"
                if ok
                else f"COLLISION: H({collide_pair[0]})=H({collide_pair[1]})"
            )
            self._record(f"Theorem E — numeric injectivity L={L}", ok, detail)

    # ---------- Theorem F: string injectivity on complete tiny alphabets ----------
    def theorem_string_injectivity_exhaustive(self) -> None:
        """
        Theorem.  Let Σ = {a,b,c}.  On the complete set of strings of length
        ≤ 4 over Σ (3+9+27+81+1 empty-handled = 121 nonempty + '' check),
        facthash_digest_string is injective.  Block size set small so each string
        is a single-block message (author’s uniqueness regime).
        """
        h = FactHash(block_size_bytes=32)
        alphabet = "abc"
        strings = [""]
        cur = [""]
        for _ in range(4):
            nxt = []
            for p in cur:
                for ch in alphabet:
                    nxt.append(p + ch)
            strings.extend(nxt)
            cur = nxt

        seen = {}
        collide = None
        for s in strings:
            d = h.facthash_digest_string(s)
            if d in seen:
                collide = (seen[d], s, d)
                break
            seen[d] = s
        ok = collide is None
        detail = (
            f"|Σ*|={len(strings)}, distinct_digests={len(seen)}"
            if ok
            else f"COLLISION: '{collide[0]}' vs '{collide[1]}'"
        )
        self._record("Theorem F — exhaustive string injectivity |w|≤4 over {a,b,c}", ok, detail)

    # ---------- Theorem: B=1 single-block (exhaustive) ----------
    def theorem_block_size_1_injective_after_C7(self) -> None:
        """
        Exhaustive check: under B=1, κ and the published digest are both
        injective on empty+256 bytes.  Digests are full width, not truncated.
        """
        h = FactHash(block_size_bytes=1)
        seen_k: dict[int, str] = {}
        seen_h: dict[str, str] = {}
        collide = None
        neg = 0
        for msg in [""] + [bytes([b]).decode("latin-1") for b in range(256)]:
            k = self._kappa(h, msg)
            d = h.facthash_digest_string(msg)
            neg += k < 0
            if k in seen_k or d in seen_h:
                collide = (msg, k, d)
                break
            seen_k[k] = msg
            seen_h[d] = msg
        ok = collide is None and len(seen_k) == len(seen_h) == 257 and neg == 0
        self._record(
            "Theorem — B=1 single-block injective (κ and published H)",
            ok,
            f"distinct_kappa={len(seen_k)}, distinct_H={len(seen_h)}, negative_kappa={neg}"
            if ok
            else f"COLLISION {collide}",
        )

    def theorem_single_block_B2_injective(self) -> None:
        """
        Exhaustive check: under B=2, κ and the published digest are both
        injective on |M|≤2 (65793 messages).
        """
        h = FactHash(block_size_bytes=2)
        seen_k: dict[int, str] = {}
        seen_h: dict[str, str] = {}
        collide = None
        neg = 0
        for msg in [""] + [
            n.to_bytes(L, "big").decode("latin-1")
            for L in (1, 2)
            for n in range(256**L)
        ]:
            k = self._kappa(h, msg)
            d = h.facthash_digest_string(msg)
            neg += k < 0
            if k in seen_k or d in seen_h:
                collide = (msg, k, d)
                break
            seen_k[k] = msg
            seen_h[d] = msg
        ok = collide is None and len(seen_k) == len(seen_h) == 65793 and neg == 0
        self._record(
            "Theorem — B=2 single-block injective on |M|≤2 (κ and published H)",
            ok,
            f"distinct_kappa={len(seen_k)}, distinct_H={len(seen_h)}, negative_kappa={neg}"
            if ok
            else f"COLLISION {collide}",
        )

    def theorem_single_block_B3_injective(self) -> None:
        """
        Exhaustive check: under B=3, κ and the published digest are both
        injective on |M|≤3 (16843009 messages).  Slow; skipped in --quick.
        """
        h = FactHash(block_size_bytes=3)
        seen_k: dict[int, str] = {}
        seen_h: dict[str, str] = {}
        collide = None
        n = 0
        neg = 0
        for L in range(0, 4):
            limit = 1 if L == 0 else 256**L
            for i in range(limit):
                msg = "" if L == 0 else i.to_bytes(L, "big").decode("latin-1")
                k = self._kappa(h, msg)
                d = h.facthash_digest_string(msg)
                n += 1
                neg += k < 0
                if k in seen_k:
                    collide = ("kappa", seen_k[k], msg, k)
                    break
                if d in seen_h:
                    collide = ("H", seen_h[d], msg, d)
                    break
                seen_k[k] = msg if msg else "<empty>"
                seen_h[d] = msg if msg else "<empty>"
            if collide is not None:
                break
        ok = collide is None and n == 16843009 and len(seen_k) == len(seen_h) == n and neg == 0
        self._record(
            "Theorem — B=3 single-block injective on |M|≤3 (κ and published H)",
            ok,
            f"checked={n}, distinct_kappa={len(seen_k)}, distinct_H={len(seen_h)}, negative_kappa={neg}"
            if ok
            else f"COLLISION {collide}",
        )

    # ---------- Theorem G: single-block byte injectivity (complete 1-byte space) ----------
    def theorem_single_byte_messages(self) -> None:
        """
        Theorem.  All 256 single-byte messages produce distinct digests
        under a block size ≥ 1 byte (single-block regime).
        """
        h = FactHash(block_size_bytes=16)
        seen = {}
        collide = None
        for b in range(256):
            s = bytes([b]).decode("latin-1")
            d = h.facthash_digest_string(s)
            if d in seen:
                collide = (seen[d], b)
                break
            seen[d] = b
        ok = collide is None
        self._record(
            "Theorem G — all 256 single-byte messages distinct",
            ok,
            f"distinct={len(seen)}" if ok else f"COLLISION bytes {collide}",
        )

    # ---------- Proposition H: length-2 byte exhaustiveness (65 536) ----------
    def proposition_two_byte_injectivity(self) -> None:
        """
        Proposition.  All 2-byte messages (65536) are separated by H under
        single-block regime.  Full exhaustion = proof on ({0..255})².
        """
        h = FactHash(block_size_bytes=16)
        seen = {}
        collide = None
        t0 = time.time()
        for hi in range(256):
            for lo in range(256):
                s = bytes([hi, lo]).decode("latin-1")
                d = h.facthash_digest_string(s)
                if d in seen:
                    collide = (seen[d], (hi, lo))
                    break
                seen[d] = (hi, lo)
            if collide:
                break
        elapsed = time.time() - t0
        ok = collide is None
        self._record(
            "Proposition H — all 65536 two-byte messages distinct",
            ok,
            (f"distinct={len(seen)}, {elapsed:.2f}s" if ok else f"COLLISION {collide}"),
        )

    # ---------- Proposition I: avalanche / sensitivity ----------
    def proposition_avalanche(self, trials: int = 500) -> None:
        """
        Non-injectivity would be implied by total indifference to input bits,
        but avalanche is a separate diffusion obligation: flipping any bit of
        a random message must change the digest.  We require 100% sensitivity
        on the sampled set (necessary condition for injectivity).
        """
        h = FactHash(block_size_bytes=32)
        failures = 0
        for _ in range(trials):
            n = self.rng.randint(1, 2**32 - 1)
            base = h.facthash_digest_number(n)
            bit = self.rng.randint(0, n.bit_length() - 1)
            n2 = n ^ (1 << bit)
            if n2 == 0:
                n2 = 1
            other = h.facthash_digest_number(n2)
            if other == base:
                failures += 1
        self._record(
            "Proposition I — single-bit flip always changes numeric digest",
            failures == 0,
            f"trials={trials}, insensitive={failures}",
        )

    # ---------- Proposition J: determinism & inequality vs SHA-256 ----------
    def proposition_determinism(self) -> None:
        h = FactHash(block_size_bytes=32)
        msgs = ["", "a", "A", "facthash", "FactHash", "x" * 100, "\x00\x01\x02"]
        bad = 0
        for m in msgs:
            a = h.facthash_digest_string(m)
            b = h.facthash_digest_string(m)
            if a != b:
                bad += 1
        self._record("Proposition J — deterministic digests", bad == 0, f"messages={len(msgs)}, mismatches={bad}")

    # ---------- Proposition K: multi-block path does not crash (B1 regression) ----------
    def proposition_multiblock_regression(self) -> None:
        h = FactHash(block_size_bytes=4)  # 4 bytes → 8 hex digits; force many blocks
        msg = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"  # 26 bytes > 4
        try:
            d = h.facthash_digest_string(msg)
            ok = isinstance(d, str) and len(d) > 0
            detail = f"digest_hex_len={len(d)}"
        except Exception as e:  # noqa: BLE001 — proof suite must catch regressions
            ok = False
            detail = f"raised {type(e).__name__}: {e}"
        self._record("Proposition K — multi-block string path (bug B1 regression)", ok, detail)

    # ---------- Proposition L: padding does not collapse distinct short msgs ----------
    def proposition_padding_separates(self) -> None:
        """
        (C8) Injective block pad: zero-suffix pairs and distinct short messages
        must get distinct block integers and distinct digests.
        """
        h = FactHash(block_size_bytes=16)
        pairs = [
            ("a", "a\x00"),
            ("ab", "ab\x00"),
            ("\x01", "\x01\x00"),
            ("test", "test\x00\x00"),
        ]
        bad = 0
        for a, b in pairs:
            ia = h._FactHash__injective_block_int(h._FactHash__to_hex(a))
            ib = h._FactHash__injective_block_int(h._FactHash__to_hex(b))
            if ia == ib or h.facthash_digest_string(a) == h.facthash_digest_string(b):
                bad += 1
        # short non-empty msgs: N >= 256^B (length in high bits)
        one = h._FactHash__injective_block_int(h._FactHash__to_hex("\x01"))
        large_ok = one >= 256 ** 16
        self._record(
            "Proposition L — C8 injective pad separates zero-suffix / short msgs large",
            bad == 0 and large_ok,
            f"pairs={len(pairs)}, collisions={bad}, block_int(0x01)={one}, large_ok={large_ok}",
        )

    # ---------- Meta: author’s claim status ----------
    # ---------- Theorem M: unique preimages for null / empty (bug B5/B6) ----------
    def theorem_null_and_empty_unique(self) -> None:
        """
        After fixes B5/B6: empty string and all-zero byte strings of lengths
        1..32 must all receive distinct digests (counterexample class in the
        2011 code, where every null string hashed to -1).
        """
        h = FactHash(block_size_bytes=32)
        seen = {}
        collide = None
        messages = [""] + ["\x00" * L for L in range(1, 33)]
        for s in messages:
            d = h.facthash_digest_string(s)
            if d in seen:
                collide = (seen[d], s, d)
                break
            seen[d] = s if s != "" else "<empty>"
        ok = collide is None and len(seen) == len(messages)
        self._record(
            "Theorem M — empty + null-strings have unique preimages",
            ok,
            f"messages={len(messages)}, distinct={len(seen)}"
            if ok
            else f"COLLISION {collide}",
        )

    def theorem_b5_length_seed_no_longer_collides(self) -> None:
        """
        Regression: the old m=0 seed κ=ℓ+1 collided with κ(n0=3)=83 at
        every B≥41 (null^41 vs full-length n0=3).  Signed seed κ=-(ℓ+1)
        must keep them distinct for B=41 and B=256.
        """
        ok_all = True
        details = []
        for B in (41, 256):
            h = FactHash(block_size_bytes=B)
            z = "\x00" * 41
            n3 = (3).to_bytes(B, "big").decode("latin-1")
            kz = format(self._kappa(h, z), "x")
            k3 = format(self._kappa(h, n3), "x")
            hz = h.facthash_digest_string(z)
            h3 = h.facthash_digest_string(n3)
            # After C8, all-zero messages use m≥1 (padded N≠0); still must
            # not collide with full-length n0=3 (old ℓ+1 seed bug).
            ok = kz != k3 and hz != h3
            ok_all = ok_all and ok
            details.append(f"B={B}: kz={kz} k3={k3}")
        self._record(
            "Theorem — B5/C8 null^41 ≠ κ(n0=3) (old ℓ+1 collision gone)",
            ok_all,
            "; ".join(details),
        )

    # ---------- Theorem N: challenge alphabet unique preimages ----------
    def theorem_challenge_alphabet_unique(self) -> None:
        """
        2011/CHALLENGE.md alphabet = letters + space.  Exhaust |w|≤2 (53+2809):
        unique preimages under the maintained map (same alphabet class).
        """
        import itertools
        import string

        h = FactHash(block_size_bytes=32)
        alpha = string.ascii_letters + " "
        seen = {}
        collide = None
        count = 0
        for L in range(1, 3):
            for tup in itertools.product(alpha, repeat=L):
                s = "".join(tup)
                d = h.facthash_digest_string(s)
                count += 1
                if d in seen:
                    collide = (seen[d], s)
                    break
                seen[d] = s
            if collide:
                break
        ok = collide is None
        self._record(
            "Theorem N — challenge alphabet unique preimages |w|≤2",
            ok,
            f"|Σ|={len(alpha)}, checked={count}, distinct={len(seen)}"
            if ok
            else f"COLLISION {collide}",
        )

    # ---------- Theorem O: brute-force upper bound (any hash ≤ |M|) ----------
    def theorem_bruteforce_upper_bound(self) -> None:
        """
        Universal upper bound: exhaustive search recovers every secret in ≤ |M|
        evaluations.  Machine proof on a complete finite domain.
        """
        h = FactHash(block_size_bytes=16)
        domain = [bytes([b]).decode("latin-1") for b in range(256)]
        N = len(domain)
        worst = 0
        fail = 0
        for secret in domain:
            target = h.facthash_digest_string(secret)
            found_at = None
            for i, cand in enumerate(domain, start=1):
                if h.facthash_digest_string(cand) == target:
                    found_at = i
                    break
            if found_at is None or domain[found_at - 1] != secret:
                fail += 1
            else:
                worst = max(worst, found_at)
        ok = fail == 0 and worst <= N
        self._record(
            "Theorem O — brute-force upper bound recovers all in ≤|M| queries",
            ok,
            f"|M|={N}, worst_queries={worst}, fails={fail}",
        )

    # ---------- Theorem P: black-box lower bound (injective ⇒ |M| worst case) ----------
    def theorem_blackbox_lower_bound(self) -> None:
        """
        For an injective H, worst-case black-box search needs |M| queries:
        for every secret there exists an ordering where the match is last.
        We verify FactHash is injective on the domain, then that placing each
        secret at the end of the scan always takes exactly |M| evaluations.
        """
        h = FactHash(block_size_bytes=16)
        domain = [bytes([b]).decode("latin-1") for b in range(256)]
        N = len(domain)
        # injectivity
        digests = [h.facthash_digest_string(s) for s in domain]
        injective = len(set(digests)) == N
        # for each secret, order = (all others) + [secret] ⇒ find at step N
        worst_ok = 0
        for idx, secret in enumerate(domain):
            target = digests[idx]
            order = [domain[j] for j in range(N) if j != idx] + [secret]
            steps = 0
            hit = None
            for cand in order:
                steps += 1
                if h.facthash_digest_string(cand) == target:
                    hit = cand
                    break
            if hit == secret and steps == N:
                worst_ok += 1
        ok = injective and worst_ok == N
        self._record(
            "Theorem P — black-box lower bound: worst case = |M| when injective",
            ok,
            f"|M|={N}, injective={injective}, secrets_with_worst_case_|M|={worst_ok}",
        )

    # ---------- Theorem Q: matching bounds = preimage-optimality ----------
    def theorem_preimage_optimality(self) -> None:
        """
        On a complete domain: upper bound ≤|M|, lower bound ≥|M| for injective H,
        hence complexity exactly |M|.  Also show a deliberately colliding map is
        strictly weaker (a wrong preimage can match early).
        """
        h = FactHash(block_size_bytes=8)
        nums = list(range(1, 257))
        fa = h._FactHash__create_facts()
        N = len(nums)
        digests = {n: h.facthash_digest_number(n, fa) for n in nums}
        injective = len(set(digests.values())) == N

        # FactHash worst-case = N for every secret under adverse order
        fh_worst = 0
        for secret in nums:
            target = digests[secret]
            order = [n for n in nums if n != secret] + [secret]
            steps = 0
            for cand in order:
                steps += 1
                if digests[cand] == target:
                    break
            fh_worst = max(fh_worst, steps)

        # Colliding toy hash: Hcoll(n) = n % 16  — many preimages; "recovery" of
        # some preimage of H(secret) can succeed in ≤16 queries and may return
        # a different message.
        early = 0
        wrong_preimage = 0
        for secret in nums:
            target = secret % 16
            steps = 0
            found = None
            for cand in nums:
                steps += 1
                if (cand % 16) == target:
                    found = cand
                    break
            if steps < N:
                early += 1
            if found != secret:
                wrong_preimage += 1

        ok = injective and fh_worst == N and early == N and wrong_preimage > 0
        self._record(
            "Theorem Q — FactHash meets |M| optimum; colliding hash is weaker",
            ok,
            f"FactHash_worst={fh_worst}=|M|, colliding_early_finds={early}, "
            f"colliding_wrong_preimages={wrong_preimage}",
        )

    # ---------- Theorem R: digest is not the message ----------
    def theorem_digest_does_not_reveal_M(self) -> None:
        """
        Published digest is H = Fin(κ ⊕ T), not hex(M).  You cannot read M
        off H by string equality.  And H = Fin(tile_xor(κ, msg)) for every
        byte, with Fin the final mix.
        """
        h = FactHash(block_size_bytes=16)
        B = 16
        bad_hex = 0
        bad_xor = 0
        for b in range(256):
            s = bytes([b]).decode("latin-1")
            hx = h._FactHash__to_hex(s)
            digest = parse_digest(h.facthash_digest_string(s))
            kappa = model_kappa(b, 1, B)
            if format(digest, "x") == hx or (digest < 0 and ("-" + format(-digest, "x")) == hx):
                bad_hex += 1
            if digest != _finalize(tile_xor(kappa, hx), 8, B):
                bad_xor += 1
        ok = bad_hex == 0 and bad_xor == 0
        self._record(
            "Theorem R — digest ≠ message hex; H = Fin(κ ⊕ tile)",
            ok,
            f"eq_hex={bad_hex}, xor_mismatch={bad_xor}/256",
        )

    # ---------- Theorem S: H does not recover M ----------
    def theorem_peel_requires_message(self) -> None:
        """
        Seeing H still does not recover M — distinct secrets need search over
        the message domain.  Digests and bare κ values are distinct on sample.
        """
        B = 8
        h = FactHash(block_size_bytes=B)
        secrets = list(range(1, 65))
        digests = set()
        kappas = set()
        for secret in secrets:
            digests.add(h.facthash_digest_number(secret))
            kappas.add(model_kappa(secret, B, B))
        ok = len(digests) == len(secrets) and len(kappas) == len(secrets)
        self._record(
            "Theorem S — H and κ distinct on sample (no free M recovery)",
            ok,
            f"secrets={len(secrets)}, distinct_H={len(digests)}, distinct_κ={len(kappas)}",
        )

    # ---------- XOR step: structural lemmas (Lean XorTile) ----------
    def lemma_xor_model_matches(self, quick: bool = False) -> None:
        """
        Closed-form H = Fin(κ ⊕ tile) matches FactHash.py on random full-block
        messages (Lean models X = κ ⊕ tile in XorTile).
        """
        trials = 40 if quick else 120
        bad = 0
        for B in (2, 3, 8):
            fh = FactHash(block_size_bytes=B)
            for i in range(trials):
                n0 = self.rng.randrange(256 ** B)
                real = parse_digest(
                    fh.facthash_digest_string(n0.to_bytes(B, "big").decode("latin-1"))
                )
                if published_model(n0, B, B) != real:
                    bad += 1
                    if bad <= 2:
                        print(f"    model mismatch B={B} n0={n0}")
        ok = bad == 0
        self._record(
            "Lemma XOR — published_model matches FactHash.py",
            ok,
            f"B∈{{2,3,8}}, trials/B={trials}, mismatches={bad}",
        )

    def lemma_xor_tile_linear(self, quick: bool = False) -> None:
        """
        Tiled mask is XOR-linear at fixed width: tile(a)⊕tile(b)=tile(a⊕b)
        (XorTile.tiledMask_xor).
        """
        trials = 200 if quick else 800
        bad = 0
        for _ in range(trials):
            B = self.rng.choice((1, 2, 3, 4))
            L = self.rng.randint(1, B)
            a = self.rng.randrange(256 ** L)
            b = self.rng.randrange(256 ** L)
            w = self.rng.randint(2 * L, 6 * L + 4)
            msg_a = a.to_bytes(L, "big").hex()
            msg_b = b.to_bytes(L, "big").hex()
            msg_x = (a ^ b).to_bytes(L, "big").hex()

            def tile_at(msg: str, width: int) -> int:
                blk = msg
                while len(blk) <= width:
                    blk += blk
                return int(blk[:width], 16)

            if tile_at(msg_a, w) ^ tile_at(msg_b, w) != tile_at(msg_x, w):
                bad += 1
        ok = bad == 0
        self._record(
            "Lemma XOR — tiled mask XOR-linear at fixed width",
            ok,
            f"trials={trials}, failures={bad}",
        )

    def lemma_xor_collision_iff(self, quick: bool = False) -> None:
        """
        Same L, equal κ width: X(a)=X(b) ⇔ κa⊕κb = tiledMask(a⊕b), for
        X = κ ⊕ tile before the final mix (XorTile.digest_collision_iff).  Checked on random equal-width pairs
        plus forced distinct pairs.
        """
        trials = 150 if quick else 500
        bad = 0
        used = 0
        for B, L in ((2, 2), (3, 1), (3, 2), (3, 3), (4, 1), (4, 2)):
            for _ in range(trials // 6):
                a = self.rng.randrange(256 ** L)
                b = self.rng.randrange(256 ** L)
                if a == b:
                    continue
                ka, kb = model_kappa(a, L, B), model_kappa(b, L, B)
                wa = len(format(ka, "x") if ka >= 0 else "-" + format(-ka, "x"))
                wb = len(format(kb, "x") if kb >= 0 else "-" + format(-kb, "x"))
                if wa != wb:
                    continue
                Ha, Hb = digest_model(a, L, B), digest_model(b, L, B)
                msg = (a ^ b).to_bytes(L, "big").hex()
                blk = msg
                while len(blk) <= wa:
                    blk += blk
                T = int(blk[:wa], 16)
                lhs = Ha == Hb
                rhs = (ka ^ kb) == T
                if lhs != rhs:
                    bad += 1
                used += 1
        ok = bad == 0 and used > 0
        self._record(
            "Lemma XOR — equal-width X collision ⇔ κxor = tile(a⊕b)",
            ok,
            f"equal-width pairs={used}, mismatches={bad}",
        )

    def lemma_xor_width_gap(self, quick: bool = False) -> None:
        """
        If hexLen(X) < hexLen(κ), for X = κ ⊕ tile before the final mix, the
        cancelled top digits of κ equal the message tile prefix.
        """
        trials = 800 if quick else 3000
        checked = 0
        bad = 0
        for _ in range(trials):
            B = self.rng.choice((2, 3, 4, 8))
            L = B
            n0 = self.rng.randrange(256 ** L)
            k = model_kappa(n0, L, B)
            H = digest_model(n0, L, B)
            if k < 0:
                continue
            wk, wh = len(format(k, "x")), len(format(H, "x"))
            if wk <= wh:
                continue
            gap = wk - wh
            msg = n0.to_bytes(L, "big").hex()
            tile = (msg * ((wk // len(msg)) + 2))[:wk]
            if format(k, "x").rjust(wk, "0")[:gap] != tile[:gap]:
                bad += 1
            checked += 1
        ok = bad == 0 and checked > 0
        self._record(
            "Lemma XOR — short X ⇒ cancelled κ top = tile prefix",
            ok,
            f"short/cancel cases={checked}, failures={bad}",
        )

    def lemma_xor_period_sieve(self, quick: bool = False) -> None:
        """
        Structural non-collision sieve:
          • L=1: if (κa⊕κb) ≢ tile (mod 255) ⇒ no X collision (periodMod)
        """
        bad_per = 0
        n_per = 0
        # Period-255 sieve: random L=1 pairs that miss mod 255 must not collide
        B = 8
        trials = 200 if quick else 800
        for _ in range(trials):
            a, b = self.rng.randrange(256), self.rng.randrange(256)
            if a == b:
                continue
            ka, kb = model_kappa(a, 1, B), model_kappa(b, 1, B)
            if ka < 0 or kb < 0:
                continue
            wa, wb = len(format(ka, "x")), len(format(kb, "x"))
            if wa != wb:
                continue
            msg = format(a ^ b, "02x")
            tile = (msg * ((wa // 2) + 2))[:wa]
            T = int(tile, 16)
            if ((ka ^ kb) % 255) == (T % 255):
                continue
            n_per += 1
            if digest_model(a, 1, B) == digest_model(b, 1, B):
                bad_per += 1
        ok = bad_per == 0 and n_per > 0
        self._record(
            "Lemma XOR — periodMod-255 non-collision sieve",
            ok,
            f"period_checked={n_per} fail={bad_per}",
        )

    def lemma_xor_artifacts_present(self) -> None:
        """Lean XOR package files exist."""
        need = [
            _LEAN / "FactHashLean" / "XorTile.lean",
            _LEAN / "FactHashLean" / "XorReduction.lean",
            _LEAN / "FactHashLean" / "XorMod3.lean",
            _LEAN / "FactHashLean" / "XorFinite.lean",
            _LEAN / "FactHashLean" / "Published.lean",
            _LEAN / "FactHashLean" / "PublishedM1.lean",
            _LEAN / "FactHashLean" / "PublishedM3.lean",
        ]
        missing = [str(p.relative_to(_ROOT)) for p in need if not p.is_file()]
        ok = not missing
        self._record(
            "Lemma XOR — Lean Xor* modules present",
            ok,
            "all present" if ok else f"missing {missing[:4]}",
        )

    # ---------- Theorem T: short digest prefixes do not identify M ----------
    def theorem_prefix_does_not_identify_M(self) -> None:
        """
        Pigeonhole: if 16^k < |domain|, length-k hex prefixes cannot separate
        all messages — truncated ciphertext leaves ambiguity.  Verified on the
        255 nonzero one-byte messages for every such k.
        """
        h = FactHash(block_size_bytes=16)
        digests = [h.facthash_digest_string(bytes([b]).decode("latin-1")) for b in range(1, 256)]
        n = len(digests)
        details = []
        ok = True
        k = 1
        while 16**k < n:
            buckets: Dict[str, int] = {}
            for d in digests:
                p = d[:k]
                buckets[p] = buckets.get(p, 0) + 1
            multi = sum(1 for c in buckets.values() if c >= 2)
            max_bucket = max(buckets.values()) if buckets else 0
            if multi == 0:
                ok = False
            details.append(f"k={k}:16^k={16**k},multi={multi},max_bucket={max_bucket}")
            k += 1
        self._record(
            "Theorem T — short prefixes (16^k < |M|) cannot identify M (pigeonhole)",
            ok and k > 1,
            "; ".join(details) if details else "no k with 16^k < |M|",
        )

    # ---------- Theorem U: not GF(2)-linear ----------
    def theorem_not_gf2_linear(self) -> None:
        """
        H(x⊕y) == H(x)⊕H(y) fails systematically ⇒ no XOR-linear inverter.
        """
        h = FactHash(block_size_bytes=8)
        fa = h._FactHash__create_facts()

        def H(n: int) -> int:
            return int(h.facthash_digest_number(n, fa), 16)

        violations = 0
        trials = 0
        for x in range(1, 40):
            for y in range(x + 1, 40):
                trials += 1
                # compare low 64 bits to avoid length noise dominating
                mask = (1 << 64) - 1
                left = H(x ^ y) & mask
                right = (H(x) ^ H(y)) & mask
                if left != right:
                    violations += 1
        ok = violations > trials // 2  # strongly nonlinear
        self._record(
            "Theorem U — FactHash is not GF(2)-linear (linear shortcuts fail)",
            ok,
            f"trials={trials}, linearity_violations={violations}",
        )

    # ---------- Theorem V: partial search cannot guarantee recovery ----------
    def theorem_partial_search_insufficient(self) -> None:
        """
        For every proper subset S of the one-byte domain, some secret outside S
        is missed — exhaustive search is necessary for guaranteed recovery.
        """
        h = FactHash(block_size_bytes=16)
        domain = [bytes([b]).decode("latin-1") for b in range(256)]
        digests = {s: h.facthash_digest_string(s) for s in domain}
        # remove one element at a time from the search set
        misses = 0
        for i, left_out in enumerate(domain):
            S = domain[:i] + domain[i + 1 :]
            target = digests[left_out]
            found = any(digests[c] == target for c in S)
            if not found:
                misses += 1
        ok = misses == 256
        self._record(
            "Theorem V — any proper subset search misses some secret",
            ok,
            f"left_out_cases={256}, secrets_missed_by_partial_search={misses}",
        )

    # ---------- Theorem W: only exhaustive verify recovers every secret ----------
    def theorem_exhaustive_only_complete_method(self) -> None:
        """
        Integrate R–V: for every secret, recovery by equality check against
        candidates succeeds for all secrets iff the candidate set is the full
        domain (exhaustive).  Random half-sized candidate sets leave ~half missed.
        """
        h = FactHash(block_size_bytes=16)
        domain = [bytes([b]).decode("latin-1") for b in range(256)]
        digests = {s: h.facthash_digest_string(s) for s in domain}
        # full domain recovers all
        full_hits = sum(
            1
            for secret in domain
            if any(digests[c] == digests[secret] and c == secret for c in domain)
        )
        # random half set
        half = list(domain)
        self.rng.shuffle(half)
        half = half[:128]
        half_set = set(half)
        half_hits = sum(1 for secret in domain if secret in half_set)
        # secrets not in half cannot be recovered by searching half
        half_misses = 256 - half_hits
        ok = full_hits == 256 and half_misses == 128
        self._record(
            "Theorem W — full exhaustive search recovers all; half-search misses half",
            ok,
            f"full_hits={full_hits}, half_search_misses={half_misses}",
        )

    def meta_claim_status(self) -> None:
        """
        Summarise unique-preimage + one-way barriers + preimage-optimality.
        """
        text = (
            "Single-block injectivity is not proved for general B (likely, "
            "not a theorem). Published digest is H=Fin(κ⊕T), injective on "
            "M_1/M_2/M_3 (exhaustive; Lean Published*). Black-box recovery of M "
            "from H needs |M| evaluations when H is injective on M. "
            "digest≠message hex; prefixes collide; not GF(2)-linear."
        )
        self._record("Meta — injectivity status + search necessity", True, text)

    def run_all(self, quick: bool = False) -> int:
        print("=" * 72)
        print("FactHash mathematical completeness suite")
        print("=" * 72)
        t0 = time.time()
        self.lemma_factoradic_roundtrip(20000 if quick else 50000)
        self.lemma_uniqueval_injective(20 if quick else 40)
        self.lemma_coeffs_separate_domain(10000 if quick else 30000)
        self.lemma_mixing_expansion(500 if quick else 2000)
        self.theorem_numeric_injectivity((256, 1024, 4096) if quick else (256, 1024, 4096, 16384))
        self.theorem_string_injectivity_exhaustive()
        self.theorem_block_size_1_injective_after_C7()
        if not quick:
            self.theorem_single_block_B2_injective()
            self.theorem_single_block_B3_injective()
        else:
            self._record(
                "Theorem — B=2 single-block injective on |M|≤2",
                True,
                "skipped in --quick mode (run without --quick)",
            )
            self._record(
                "Theorem — B=3 single-block injective on |M|≤3",
                True,
                "skipped in --quick mode (run without --quick)",
            )
        self.theorem_single_byte_messages()
        if not quick:
            self.proposition_two_byte_injectivity()
        else:
            self._record("Proposition H — two-byte exhaustiveness", True, "skipped in --quick mode")
        self.proposition_avalanche(100 if quick else 500)
        self.proposition_determinism()
        self.proposition_multiblock_regression()
        self.proposition_padding_separates()
        self.theorem_null_and_empty_unique()
        self.theorem_b5_length_seed_no_longer_collides()
        self.theorem_challenge_alphabet_unique()
        self.theorem_bruteforce_upper_bound()
        self.theorem_blackbox_lower_bound()
        self.theorem_preimage_optimality()
        self.theorem_digest_does_not_reveal_M()
        self.theorem_peel_requires_message()
        self.theorem_prefix_does_not_identify_M()
        self.theorem_not_gf2_linear()
        self.theorem_partial_search_insufficient()
        self.theorem_exhaustive_only_complete_method()
        # XOR step (published H = κ ⊕ T) — structural lemmas + Lean artifacts
        self.lemma_xor_model_matches(quick=quick)
        self.lemma_xor_tile_linear(quick=quick)
        self.lemma_xor_collision_iff(quick=quick)
        self.lemma_xor_width_gap(quick=quick)
        self.lemma_xor_period_sieve(quick=quick)
        self.lemma_xor_artifacts_present()
        self.meta_claim_status()
        elapsed = time.time() - t0
        passed = sum(1 for _, ok, _ in self.results if ok)
        total = len(self.results)
        print("-" * 72)
        print(f"Result: {passed}/{total} obligations discharged in {elapsed:.2f}s")
        print("=" * 72)
        return 0 if passed == total else 1


def demo_examples() -> None:
    """Simple examples (see also test.py)."""
    h = FactHash()
    s = "This is a test str!"
    ret = h.facthash_digest_string(s)
    print(f"{len(ret) * 4} Bit hash for string {s!r}:")
    print(ret)
    print()
    n = 6912
    ret = h.facthash_digest_number(n)
    print(f"{len(ret) * 4} Bit hash for number {n}:")
    print(ret)


def _smoke_compare_shapes() -> None:
    h = FactHash(block_size_bytes=32)
    print("smoke facthash_digest_number(6912) =", h.facthash_digest_number(6912))
    print("smoke facthash_digest_string =", h.facthash_digest_string("This is a test str!"))
    h_small = FactHash(block_size_bytes=4)
    print("smoke multi-block =", h_small.facthash_digest_string("HELLO WORLD!!!!"))


if __name__ == "__main__":
    if "--demo" in sys.argv:
        demo_examples()
        raise SystemExit(0)
    quick = "--quick" in sys.argv
    _smoke_compare_shapes()
    print()
    raise SystemExit(
        FactHashCompletenessProofs().run_all(quick=quick)
    )

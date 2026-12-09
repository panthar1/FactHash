/-
Copyright (c) 2011-2026 Bobby Kramer. Apache-2.0.

XorStructure — two structural facts about the 2011 XOR digest, for every block size.

1. Low bit (`kappa_even`, `digest_low_bit`).  For a message shorter than the
   block (L < B) the padded block integer N is even, so the last factoradic
   step multiplies by u₁ = 2 and κ is even.  The digest's lowest bit is then
   the lowest bit of the tiled message.

2. Width loss (`top_digits_cancel`, `collision_width_gap`).  The digest is
   κ ⊕ T with T the message tiled to κ's hex width w.  It has fewer than w − j
   hex digits only if the top j hex digits of κ equal the top j hex digits of T,
   which are the first j hex digits of the message, tiled.  So two messages
   whose κ widths differ by j can collide only if the wider κ begins with the
   first j hex digits of its own message.

3. Low j bits (`kappa_low_bits`, `digest_low_bits`).  The κ loop is affine in
   its seed, κ = n₀·P + Q − (2n₀m + 1).  If 2^j divides the product of the t
   lowest UniqueVals, the seed and every higher digit drop out of κ mod 2^j,
   which is then fixed by m, n₀ and N mod (t+1)! alone.  The digest's low j
   bits are those bits XOR the mask's low j bits.

3b. κ ≥ 0 (`kappa_nonneg`).  Every UniqueVal is at least 2, so P ≥ 2^m ≥ 2m and
   Q ≥ 1, hence κ = n₀(P − 2m) + Q − 1 ≥ 0 for every block size and message.

4. Pincer (`collision_pincer`, `kappa_family`, `collision_family`).  A collision
   κ(a) ⊕ κ(b) = D (D the tile of a ⊕ b) pins κ(a) − κ(b) at both ends: the two
   agree in their low i bits exactly when D does not reach bit i, and
   |κ(a) − κ(b)| ≤ D ≤ κ(a) + κ(b).  For a pair with the same m and the same
   N mod (t+1)!, section 3 gives κ(a) − κ(b) ≡ 2m(b − a) mod 2^j, so a collision
   forces D mod 2^i = 0 exactly when 2^i divides 2m(a − b), for every i ≤ j.

5. Phase zero (`tiledMask_low`, `phase_zero_no_collision`).  When w is a multiple
   of 2L the tile ends with a whole copy of the message, so D's lowest set bit is
   the lowest bit v where a and b differ.  The family law puts it at v + 1 + v₂(m)
   or higher, so such a family pair cannot collide once j > v.  For v = 0 this is
   the low-bit lemma; for v ≥ 1 it removes about 10–16% more of the phase-zero,
   same-m pairs (sampled at B = 4 … 64).

6. Every phase (`tiledMask_low_rot`, `family_no_collision`).  For any w ≥ 2L
   with φ = w mod 2L, the tile ends with the message rotated left by φ hex
   digits.  A family pair can collide only if the lowest set bit s of the
   rotated a ⊕ b equals k = 1 + v₂(m) + v₂(a − b) (when min(s, k) < min(j, 8L)).
   Together with the low-bit lemma this rules out about 62–65% of same-(w, m)
   pairs (sampled at B = 4 … 64), about 12–15% beyond the low-bit lemma.

6b. Odd m (`loopMul_odd_m`, `kappa_low_bits_odd_m`).  If m is odd, every UniqueVal
   u_k with k odd is even, so 2^⌈t/2⌉ divides u₁⋯u_t and κ mod 2^⌈t/2⌉ is fixed by
   m, n₀ and N mod (t+1)! for every message, with no divisibility side condition.

6c. Digit sub-torus (`blockInt_mod_255`, `blockInt_mod_24`, `loopMul_three`,
   `kappa_mod_four`).  N is a multiple of 256^(B−L), so the digits satisfy
   Σ c_k·k! ≡ 0 mod 2^v: c₁ = 0, c₃ = c₂ (u₃ = u₂ + 1), … .  And N ≡ L + n₀
   mod 255 for every B.  Hence κ mod 4 is fixed by m, n₀ and (L + n₀) mod 3.
6d. Sub-torus congruence in general (`digit_rigid`, `digit_determined`,
   `message_digit_rigid`, `message_c7_determined`).  With k! = 2^a·q (q odd) and
   2^(a+e) | N mod (k+1)!, the digit c_k mod 2^e is a function of c₁ … c_{k−1};
   when k + 1 = 2^e, c_k is fully determined (e.g. c₇ for every message with L < B).
6e. Families are message congruences (`kappa_low_mod`, `kappa_family_dvd`,
   `blockInt_congr`, `family_mod_three`, `family_odd_m_congr`, `family_mod_315`,
   `collision_congr_odd_m`).  The family law holds modulo all of u₁⋯u_t, and
   sharing N mod (t+1)! is just a ≡ b mod the odd part of (t+1)!, so the low-bit
   collision test is decided by a, b and m alone.
6f. κ is a mixed-radix repunit (`loopAdd_lt_loopMul`, `kappa_repunit`,
   `kappa_top_digit`).  κ + 2n₀m + 1 = n₀·P + Q with 0 ≤ Q < P: in the radix
   (u₁, …, u_m) it reads 1, 1, …, 1 with n₀ on top (an e-like tail Q/P).
6g. Digits as a torus line (`digit_torus`, `residue_chain`, `message_digit_periodic`,
   `loop_zero`).  c_k = ⌊(k+1)·{N/(k+1)!}⌋ reads one coordinate of the factorial torus
   lim ℤ/(k+1)!; the digit is periodic in the message while the odd part of (k+1)! is
   small; all-zero digits give P = (t+1)! and Q = 1! + ⋯ + t! (Kurepa).
6h. Collision-free classes for every B (`parity_class_no_collision`,
   `mod_three_class_no_collision`, `odd_m_class_no_collision`).  Each class is
   described by a, b, m and the phase w mod 2L alone; together they cover about 60%
   of same-width pairs at B = 16, 64, 256.
6i. Parity for full-length messages (`loop_odd_m`, `kappa_even_gen`,
   `kappa_even_full`, `digest_low_bit_gen`).  κ is even whenever N is even or m is
   odd; for L = B that means κ is even unless m is even and n₀ is odd.
6j. Certificates covering most pairs (`top_digits_certificate`,
   `tiledMask_leading`, `leading_digit_certificate`, `parity_class_no_collision_gen`).
   Gap-g: top g hex digits of κ ≠ g-digit tiled message ⇒ no collision with anything
   ≥ g hex digits narrower.  Gap 1 is exactly “leading hex of κ ≠ leading hex of n₀”
   (Benford: about 16^(−g)); edge-width anti-correlation cancels in the size-weighted average.
6k. Full-length structure (`blockInt_full_mod_two`, `blockInt_full_mod_six`,
   `loop_two_of_three`, `kappa_odd_of_N_mod_six`, `kappa_odd_full`).  For L = B,
   N ≡ n₀ (mod 2), N ≡ 4B + n₀ (mod 6), and c₃ = c₂ fails; when m is even and
   4B + n₀ ≡ 3 (mod 6), κ is odd — the ~54% vs ~76% same-width low-bit gap.
6l. Bulk-domain parity XOR (`digest_low_bit_xor`, `collision_forces_parity_xor`,
   `parity_xor_no_collision`, `odd_parity_class_no_collision`,
   `mixed_parity_class_no_collision`, `full_parity_class_no_collision`).  A
   same-width collision forces (κ_a ⊕ κ_b) ≡ (T_a ⊕ T_b) (mod 2); known even/odd
   κ (including the L = B odd law) therefore kills any pair whose tile low bits
   disagree with that XOR.     Residual: kappa_even_of_N_mod_twelve (N ≡ 1 or 5 mod 12 ⇒ κ even);
   for odd n₀, kappa_mod_two_odd_n0 says κ ≡ P+Q+1 (mod 2).
6m. Leading-odd UniqueVal parity (`uVal`, `allOddU`, `firstEvenAt`, `loop_of_all_odd`,
   `loop_of_first_even`, `kappa_parity_of_first_even`, `firstEvenAt_one_of_even`,
   `kappa_even_of_N_even`, `digest_low_bit_first_even`, `uVal_even_of_odd_m`,
   `uVal_even_of_even_rem`, `not_allOddU_of_odd_m`, `not_allOddU_of_even_rem`,
   `allOddU_full_implies`, `not_allOddU_subtorus_rem`, `all_odd_same_parity_no_collision`).
   Q is the mixed-radix repunit 1+u₁+u₁u₂+⋯: if the first even UniqueVal is u_r then
   Q ≡ r (mod 2) and P is even, so κ ≡ r+1 (mod 2) for every n₀.  N even forces r = 1.
   All-odd is impossible for odd m (u₀ always even) and for even N; hence impossible
   on the subtorus rem∈{0,8,16}.  Surviving all-odd pairs with matching m%2 and n₀%2
   are killed when tile low bits disagree.
6n. 2-adic ladder (loop_three_PQ, loopAdd_three_of_mod6, kappa_mod_four_pred_pure,
   blockInt_rem24_subtorus, kappa_mod_four_pred_subtorus).  Q₃ depends only on N%6.
   Pure rem ({0..5,8,12,14,15,16,20}) give 4 | P₃ for even m, so κ ≡ Q−1 (mod 4).
   For 1≤L<B one has N%24 ∈ {0,8,16} only (impure rem never arise), and κ mod 4 is
   closed-form for every m>3.  Impure P₃ mod 4 is still rigid (L=B edge).

6o. Mod-4 collision certificates (`kappa_toNat_mod4`, `digest_mod4`,
   `collision_forces_mod4_xor`, `mod4_xor_no_collision`,
   `subtorus_even_mod4_no_collision`, `same_mod4_forces_tile`,
   `same_mod4_tile_no_collision`, `same_mod4_phase0_no_collision`).  H%4 =
   T%4 ⊕ κ.toNat%4, so a same-width collision forces (κ_a ⊕ κ_b) ≡ (T_a ⊕ T_b)
   (mod 4).  On the even-m subtorus the left side is the closed-form
   kappaMod4Pred; disagreeing tiles therefore certify non-collision.  When
   widths are multiples of 2L (phase 0), tile%4 = n₀%4, so a%4 ≠ b%4 alone
   kills the pair.

6p. 2-adic ladder κ mod 8 (loopMul_rem0_eq, loopMul_eight_dvd_*,
   kappa_mod_eight_rem0_simp, kappa_mod_eight_rem16_odd_simp,
   kappa_mod_eight_rem8_mod4_simp).  On the subtorus, rem 0 always and rem 16
   (m odd) give κ ≡ −2 n₀ m (mod 8); rem 8 with m ≡ 0 ∨ 3 (mod 4) gives
   κ ≡ 2m + 10 − 2 n₀ m (mod 8).


6q. Mod-8 collision certificates (kappa_toNat_mod8, digest_mod8,
   collision_forces_mod8_xor, mod8_xor_no_collision,
   same_kappa_mod8_phase0_no_collision, same_kappa_mod8_tile_no_collision,
   tiledMask_mod8_of_rot_pos, same_kappa_mod8_rot_pos_no_collision,
   rem0_phase0_mod8_no_collision, rem16_odd_phase0_mod8_no_collision,
   rem8_odd_phase0_mod8_no_collision, rem8_mod4_phase0_mod8_no_collision,
   rem16_even_phase0_mod8_no_collision, rem8_m2_c4_odd_phase0_mod8_no_collision,
   kappa_mod_eight_rem8_m2_peel_simp, rem8_m2_same_peel_phase0_mod8_no_collision).
   Same XOR force as mod 4 at residue 8; phase-0 rem slices reduce to a%8 ≠ b%8.
   Rem-8 odd-m closes via even peeled acc (loop_split_even_acc).  Leak-class
   phase-0 certs: rem-16 even via −2n₀m+4(1+c₄); rem-8 m≡2 c₄-odd via 2−2n₀m;
   rem-8 m≡2 any c₄ via 2m+10−2n₀m+4·peelAccParity (covers former c₄-even leak).
   Non-phase-0 (φ≥1): tile%8 equals the high-φ hex digits % 8, so matching κ mod 8
   plus disagreeing high-hex % 8 kills without requiring phase 0.

6r. Leak-class κ mod 8 (loopMul_rem8_eq_four_mod8, loopMul_rem16_eq_four_mod8_even,
   kappa_mod_eight_of_P_eq_four, kappa_mod_eight_rem8_m2, kappa_mod_eight_rem16_even).
   When P₃ ≡ 4 (mod 8) — rem 8 with m ≡ 2 (mod 4), and rem 16 with m even —
   κ ≡ (Q₃ − 2 n₀ m − 1) + 4 · (acc' % 2) (mod 8).

6s. Rem-16 even closed via c₄ (factCoeff, pow_256_mod_forty_eight,
   peel_acc_mod2_rem16_even, kappa_mod_eight_rem16_even_c4).  N≡16 (mod 48)
   forces c₄≡c₅ (mod 2); even-m UniqueVal parity then gives acc'≡c₄ (mod 2),
   so κ ≡ (Q₃ − 2 n₀ m − 1) + 4 · c₄ (mod 8).

6t. Rem-8 m≡2 closed via peelAccParity (loop_peel_acc_parity,
   kappa_mod_eight_rem8_m2_peel, kappa_mod_eight_rem8_m2_c4_odd).  Even UniqueVal
   resets acc parity to 1, odd flips; peelAccParity is that law.  When c₄ is odd,
   u₄ and u₅ are both even (c₄≢c₅), so κ ≡ base + 4 (mod 8).

6u. L=B impure P≡2 rem ladder (two_n0_m_zero_mod4, kappa_mod_four_even_m,
   mul_two_mod4, kappa_mod_four_of_P_eq_two, loopMul_mod4_eq_two_impureP2,
   kappa_mod_four_impureP2_peel, blockInt_full_mod_twenty_four).  Even m ⇒
   2n₀m ≡ 0 (mod 4), so κ ≡ acc'·P₃ + Q₃ − 1 (mod 4).  On rem ∈ {6,10,13,17,18,22}
   one has P₃ ≡ 2 (mod 4), hence κ ≡ Q₃ − 1 + 2·peelAccParity (mod 4).  Full-length
   N ≡ 16B + n₀ (mod 24).

6v. Remaining impure rem (kappa_mod_four_of_P_eq_zero/one/three, rem9/21 m0/m2,
   peelAccMod4, kappa_mod_four_rem7/11/19/23_peel).  rem{9,21}: P≡0/2 by m%4;
   rem{7,23} P≡1 and rem{11,19} P≡3 closed via peelAccMod4.

6w. L=B phase-0 mod-4 certificates (full_same_kappa_mod4_phase0_no_collision,
   full_rem9/21_m0_phase0_mod4_no_collision, full_rem9_21_m0_phase0_mod4_no_collision,
   full_rem7/23/11/19_same_peel_phase0_mod4_no_collision,
   full_impureP2_same_peel_phase0_mod4_no_collision,
   kappa_mod_four_rem9/21_m2, full_rem9/21_m2_same_peel_phase0_mod4_no_collision,
   full_rem9_21_m2_same_peel_phase0_mod4_no_collision).  Same closed-form κ mod 4
   plus a%4 ≠ b%4 kills full-length phase-0 pairs.  rem{9,21} m≡2 folds to
   κ ≡ −1 + 2·peelAccParity; matching peel (incl. cross rem9↔21) certifies.

6x. Odd-m L=B impure collapse (loopMul_four_dvd_odd_m, uVal_one_odd_of_odd_m,
   loopAdd_mod4_eq_one_odd_m, two_n0_m_mod4_of_odd_m, kappa_mod_four_odd_m,
   kappa_toNat_mod4_odd_m, full_odd_m_same_n0parity_phase0_mod4_no_collision,
   full_odd_m_phase0_mod4_coverage, kappa_toNat_mod4_odd_m_diff_parity).
   Odd m ⇒ 4|P₃, Q₃≡1 (U₀ even, U₁ odd), 2n₀m ≡ 2·(n₀%2) (mod 4), so
   κ ≡ 2·(n₀%2) (mod 4) for every rem.  Rem-free phase-0 coverage: same n₀
   parity + a%4 ≠ b%4 kills; different n₀ parity ⇒ different κ mod 4.

6y. Even-m peel master + odd-m diff-parity + mod-4 rot_pos
   (kappa_mod_four_even_m_P0/P1/P2/P3, full_even_m_same_peel_phase0_mod4_coverage,
   opposite_parity_tile_xor_odd, full_odd_m_diff_n0parity_phase0_mod4_no_collision,
   tiledMask_mod4_of_rot_pos, same_kappa_mod4_rot_pos_no_collision,
   full_odd_m_same_n0parity_rot_pos_mod4_no_collision,
   full_odd_m_diff_n0parity_rot_pos_mod4_no_collision).
   Even m: κ%4 is a function of P₃%4, Q₃, peelAccParity / peelAccMod4 only.
   Odd-m opposite n₀ parity: κ-xor≡2 (even) vs tile-xor odd at phase 0 — killed.
   φ≥1: tile%4 equals the high-φ hex digits % 4 (mod-4 rot_pos).

6z. Coverage assemble + even-m peel-mismatch + highxor=2 mod8
   (full_odd_m_phase0/rot_pos_mod4_assembled, a4_ne_of_diff_parity, peelAccParity_bit,
   full_even_m_P0/P2_same_Q_diff_n0parity_phase0_mod4_no_collision,
   full_even_m_P02_same_Q_diff_n0parity_phase0_mod4_coverage,
   full_odd_m_diff_n0parity_rot_pos_highxor2_mod8_no_collision).
   Odd-m phase-0/rot_pos case-split assembled.  Even-m same P∈{0,2}+Q with
   opposite n₀ parity: equal peels ⇒ same κ; unequal P≡2 peels ⇒ κ-xor≡2 vs
   odd tile.  high%4 xor=2 with high%8 xor=6 and κ%8 xor=2 killed at mod 8.

6aa. Same-rem vacuity + even-m opp-parity assemble + highxor2 mod8 symmetric
   (full_length_same_rem24_imp_same_n0_mod24/parity,
   full_even_m_same_rem_diff_n0parity_phase0_vacuous,
   full_even_m_diff_n0parity_phase0_mod4_coverage,
   nat_mod8_of_mod4_zero/two, kappa_toNat_mod8_odd_m_residue,
   kappa_mod8_xor_odd_m_of_parity, xor_mod4_eq, high_mod8_xor_of_mod4_xor_two,
   full_odd_m_diff_n0parity_rot_pos_highxor2_mod8_mismatch_no_collision).
   L=B: N ≡ 16B+n₀ (mod 24) ⇒ same rem ⇒ same n₀ (mod 24) ⇒ same parity —
   opposite-parity same-rem is empty (covers P∈{1,3} rem-locked pairs).
   Even-m opp-parity assemble: same rem (vacuous) or P∈{0,2} same Q.
   Odd m: κ%4 = 2·(n₀%2) lifts to κ%8 ∈ {0,4}/{2,6}; parity pins κ%8-xor
   class {0,4}/{2,6}.  high%4-xor=2 ⇒ high%8-xor ∈ {2,6}.  Mismatched
   pairs among those kill at mod 8 (symmetric 2↔6).

6ab. Residual highxor2 empty at L=1 (XorTile.digest_collision_iff + mod 255)
   (byte_xor_nibbles, highxor2_L1_residual_ok, highxor2_L1_all_residual_ok,
   highxor2_L1_residual_ok_of_lt, highxor2_L1_kappa_xor_ne_tile_mod255,
   full_odd_m_L1_rot_pos_highxor2_no_collision).
   Collision ⇒ κ(a)⊕κ(b) = tile_w(a⊕b).  For L=1 the tile is the period-2
   hex expansion of the byte-nibble xor; mod 255 (=16²−1) that expansion is
   incompatible with residual highxor2 constraints on κ⊕κ.  Certified over
   the full byte domain by native_decide on highxor2_L1_residual_ok — so the
   matched highxor2 branch is empty for one-byte messages.

6ac. Period modulus 16^{2L}−1 (middle-digit obstruction) + even-m / L>1 hooks
   (periodMod, collision_forces_period_mod, no_collision_of_period_mod_ne,
   periodSe, periodSo, tiledMask_one_eq_se_so, periodMod_one,
   topFact_full_one, topFact_full_three_lo/hi,
   highxor2_period_mod_no_collision, even_m_period_mod_no_collision,
   full_odd_m_L1_rot_pos_highxor2_period_no_collision).
   Collision ⇒ (κa⊕κb) ≡ tile (mod 16^{2L}−1).  Tile is the period-2L hex
   expansion; residual highxor2 (L=1,3) and even-m match8 (L=2) samples all
   miss that residue.  Reusable kill: no_collision_of_period_mod_ne.  L=1 is
   mod 255 (=periodMod 1).  Full-length B=1 has m=5; B=3 has m=11.

6ad. Period-mod discharged via CRT factors (16^L±1) + even-m P/Q residuals
   (periodMod_factor, mod_ne_of_left/right_factor, no_collision_of_period_factor_ne,
   sixteen_pow_twoL_mod_powL_add_one, sixteen_pow_L_mod_powL_add_one,
   tiledMask_one_mod_seventeen_phase0_decide, tiledMask_two_mod_257_phase0_decide,
   hexTop, no_collision_of_top_hex_ne, no_collision_of_period_or_top_ne,
   even_m_period_factor_no_collision, even_m_PQ_period_factor_no_collision,
   even_m_period_or_top_no_collision, highxor2_L1_period_factor_no_collision,
   topFact_full_two, even_m_B2_PQ_residual_no_collision).
   periodMod L = (16^L−1)(16^L+1).  Miss either factor ⇒ miss the product ⇒
   no collision.  Under 16^L≡−1 the phase-0 tile residue is
   Σ_j (d_{j+L}−d_j)·place_j (certified L=1 mod 17, L=2 mod 257).  Even-m
   P/Q leftovers after mod-4: factor-miss kill (any B) or period∨top-digit kill.
   Full-length even m starts at B=2 (m=8; B=1/3 are odd-m); B=2 residuals
   close by XorFinite.digest_injective_M2.

6ae. se/so closed forms + cross-length + L<B / highxor2 L>1
   (periodSe/So_mod_fifteen, periodSeSo_mod_seventeen_odd/even,
   powL3_add_one_factor, digest_collision_iff_cross_same_width,
   crossTileEff_one_two, tiledMask_cross_one_two,
   no_collision_cross_one_two_of_tile_ne, highxor2_period_or_top_no_collision,
   subblock_period_or_top_no_collision, highxor2_L3_residual_ok,
   full_odd_m_L3_match8_slice_no_collision).
   se/so collapse mod 15/17 to counting formulas.  Same-width cross-L:
   κa⊕κb=Ta⊕Tb, and (1,2) RHS is a period-4 tile of crossTileEff.  L=3
   match8 slice misses period∨top; 16³+1=17·241.  L<B reuses period∨top.

6af. Q₀ width bound + general crossEff + width-gap / period≠ hooks
   (Qzero, Qzero_five/eight/eleven, kappa_hexLen_full_one/two/three_*,
   crossPeriod, crossLstar, crossTileEff, tiledMask_cross_one_three/two_three,
   no_collision_cross_of_eff_period_ne, collision_forces_kappa_xor_periodic,
   width_gap_top_ne_no_collision, full_two_top_ne_lead_slice,
   match8_L2_residual_ok, full_even_m_L2_match8_slice_no_collision).
   Q₀(m) is the all-zero UniqueVal fold; full-length B≤3 have w≥2L (certified).
   crossTileEff via lcm(2L₁,2L₂); (1,3)/(2,3) tiles certified.  Collision ⇒
   κxor is the period-2L tile — the period≠ obligation.  B=2 match8 slice
   kills via period∨top; gap-1 lead mismatch on a B=2 slice.

6ag. Q₀ = ∑k! + loopAdd ≥ Q₀ + cross / all-B period hooks
   (sumFact, Qzero_go, Qzero_eq_sumFact, uVal_ge, loopMul_ge_factorial,
   loopAdd_ge_Qzero, kappa_ge_Qzero_sub_one, kappa_toNat_ge_Qzero_sub_one,
   hexLen_mono, Qzero_hexLen_*, kappa_hexLen_ge_Qzero,
   cross_period_or_top_no_collision, cross_*_residual_ok,
   full_cross_*_slice_no_collision, match8_allB_residual_ok,
   full_even_m_match8_allB_slice_no_collision).
   Q₀(m)=∑_{k=1}^m k!.  UniqueVal ≥ k+2 ⇒ P≥(n+1)! ⇒ Q≥Q₀ ⇒ κ≥Q₀−1
   ⇒ hexLen κ ≥ hexLen(Q₀−1).  Full-length m meets hexLen(Q₀−1)≥2L.
   Cross same-width: tile-XOR ≠ (or top≠) on B=3 slices.  Match8
   period∨top residual holds on all-B slices (B=2,3).

6ah. Same-L period≠ (L≥2) + w≥2L chain + width-gap residual + cross pm(L*)
   (fact_lt_fact_succ, topFact_ge_of_fact_le, blockInt_full_ge,
   fact_mneed_le_block_*, kappa_hexLen_ge_twoL_full_*,
   sameL_L2_period_residual_ok, full_sameL_L2_period_slice_no_collision,
   width_gap_residual_ok, full_width_gap_slice_no_collision,
   cross_eff_periodMod, no_collision_cross_of_eff_periodMod_ne,
   cross_one_two_periodMod_residual_ok, full_cross_one_two_periodMod_slice).
   L≥2 same-width: κxor always misses tile mod periodMod (slice).  fact k ≤ N
   ⇒ k ≤ topFact N; full-length N ≥ B·256^B ≥ fact(m_need) ⇒ w≥2L via Q₀.
   Unequal width: top≠ ∨ digest≠ (slice).  Cross: miss mod 16^{lcm(2L₁,2L₂)}−1.

6ai. Unified same-L (period∨top∨low16) + w≥2L B4/5 + width-gap B3 + cross CRT
   (no_collision_of_low_hex_ne, no_collision_of_period_or_top_or_low_ne,
   sameL_unified_residual_ok, full_sameL_unified_*_slice_no_collision,
   Qzero_hexLen_ge_*_of_ge_*, kappa_hexLen_ge_twoL_full_four/five,
   width_gap_B3_residual_ok, full_width_gap_B3_slice_no_collision,
   no_collision_cross_of_eff_factor_ne, cross_one_two_factor_residual_ok).
   Probe: period∧top survivors (L=1) always miss mod 16; the B=4 L=2
   period-hit still misses top.  Unified period∨top∨low16 kills same-L
   same-width on certified domains.  Cross 1×2 always misses a CRT factor
   of 16⁴−1=255·257.

6aj. hexLen threshold + Q₀≥m! + w≥2L from fact≥16^{2L−1} + L=1 odd-nibble
   (hexLen_ge_of_pow, Qzero_ge_fact, three_dvd_fact, fact_ne_pow_sixteen,
   hexLen_Qzero_ge_twoL_of_fact_ge, kappa_hexLen_ge_twoL_of_fact_ge,
   fact_mneed_le_block_six..twelve, tiledMask_one_mod_sixteen_even_w,
   no_collision_L1_odd_xor_low_of_even_kappa, sameL_unified_B3L3_slice).
   hexLen n ≥ k ↔ n ≥ 16^{k−1} (n>0).  Q₀≥m!; m≥3 ⇒ m!≠16^k ⇒
   16^{2L−1}≤m! ⇒ hexLen(Q₀−1)≥2L ⇒ hexLen κ≥2L.  L=1 even κ + odd
   (a⊕b)%16 ⇒ low-hex miss.  m_need block bounds through B=12.

6ak. mNeed packaging + odd-w L=1 + unified B3L1/L2 + cross 1×3 CRT + w≥2L↑
   (mNeed, mNeed_spec/mNeed_spec_all/mNeed_minimal/mNeed_succ_le,
   pow_twoL_le_fact_add4, no_collision_of_sameL_unified,
   kappa_hexLen_ge_twoL_full_of_le_thirtytwo, width_gap_residual_ok_gen,
   tiledMask_one_mod_sixteen_odd_w, sameL_unified_B3L1/B3L2,
   cross_one_three_factor_residual_ok).
   mNeed thr all L (add4 induction); step ≤+3 for L≥2; block ineq B≤32.
   Full-length w≥2L ⟸ block ineq.  Odd w high nibble.  Unified/gap residual
   ⇒ digest≠ (all B,L); B=3 all-L unified + L2×L1 gap; cross 1×3 CRT.

6al. Tile-mod-period = q·n + mNeed step≤2 (L≥3) + block↑
   (tiledMask_period_eq, tiledMask_append_period, tiledMask_mod_period_mul,
   no_collision_of_period_qn_ne, mNeed_succ_le_two, fact_mNeed_le_block≤48).
   Probe: when 2L∣w=q·(2L), tile ≡ q·n (mod 16^{2L}−1).  Collision ⇒
   κxor ≡ q·(a⊕b).  mNeed steps by ≤2 for L≥3 (256≤(m+1)(m+2) once m≥15).

6am. Unbounded block ineq: m! < m·16^{2L−1} ≤ (2L+5)·16^{2L−1} ≤ L·256^L
   (fact_mNeed_lt_mul_thr, twoL_add5_mul_thr_le_block, fact_mNeed_le_block,
   mNeed_ge_three, kappa_hexLen_ge_twoL_full).
   Minimality ⇒ (m−1)! < thr ⇒ m! < m·thr; m≤2L+5; 2L+5≤16L ⇒
   fact(mNeed L) ≤ L·256^L for every L≥1 ⇒ full-length w≥2L all B.

6an. Period∧low gap + short-width unified + mul-width odd-xor kill
   (periodMod_mod_sixteen, dvd_sub_of_mod_eq, eq_mod_period_and_low_hex_gap,
   hexTop_decomp, hexTop_eq_diff_lt, sixteen_mul_period_gt_pow,
   eq_of_period_top_low_of_width_le, tiledMask_low_hex_of_mul,
   no_collision_odd_xor_mul_of_even_kappa, sameL_unified_of_period_top_low_short).
   P≡−1 (mod 16) ⇒ period∧low ⇒ 16∣k ⇒ |x−y|≥16P.  Top-agree ⇒
   |x−y|<16^{w−1}.  For w≤2L+1: period∧top∧low ⇒ x=y.  When 2L∣w,
   T%16=n%16; L<B even κ + odd a⊕b ⇒ low-hex miss (all B).

6ao. Every-phase low hex + odd-nibble kill
   (tiledMask_low_hex_of_rot, no_collision_odd_rot_hex_of_even_kappa,
   no_collision_odd_xor_mul_of_even_kappa').
   φ=w mod 2L: T%16 = n%16 (φ=0) or (n/16^{2L−φ})%16 (φ≥1).  L<B even κ +
   odd that hex digit ⇒ low-hex miss at every phase (all B).

6ap. Cross odd-tile-XOR kill + L=1 odd-nibble lifts
   (no_collision_cross_odd_tile_of_even_kappa,
   no_collision_cross_odd_low_hex_of_even_kappa,
   L1_odd_xor_even_w_low_bit_ne, no_collision_L1_odd_xor_even_w,
   tiledMask_one_low_hex_odd_w, no_collision_L1_odd_high_nibble_odd_w).
   L₁,L₂ < B ⇒ both κ even ⇒ κxor even; odd Ta⊕Tb ⇒ no same-width cross
   collision (all B).  L=1: even w + odd a⊕b, or odd w + odd high nibble,
   with even κ ⇒ low-hex miss (unbounded w, all B).

6aq. Cross tile = L*-tile of eff; mod-period = q·eff (all B)
   (msgHexDigit_period, twoL_dvd_crossPeriod_left/right, crossLstar_mul_two,
   foldl_hex_digit_eq, crossPeriod_pos, crossTileEff_digit/_any/_lt,
   tiledMask_cross_eq_eff, tiledMask_cross_mod_period_mul).
   Ta⊕Tb = tiledMask L* (crossTileEff) w; when w=q·cp, ≡ q·eff mod 16^{cp}−1.
   `no_collision_cross_of_period_qn_ne`: miss q·eff mod 16^{cp}−1 ⇒ no collision.

6ar. Full-period tile prefix (collision forces leading 2L hex = message)
   (tiledMask_full_prefix, collision_forces_tile_prefix,
   no_collision_of_tile_prefix_ne, tiledMask_cross_full_prefix,
   collision_forces_cross_tile_prefix, no_collision_cross_of_tile_prefix_ne).
   For w ≥ 2L and n < 16^{2L}: tile / 16^{w−2L} = n.  Same-L collision ⇒
   κxor / 16^{w−2L} = a⊕b; miss ⇒ no collision.  Cross: / 16^{w−cp} = eff.

6as. Two-block / phase-0 end-block obligations
   (tiledMask_two_period_eq, tiledMask_two_block_prefix,
   collision_forces_two_block_prefix, no_collision_of_two_block_prefix_ne,
   collision_forces_tile_low, no_collision_of_tile_low_ne,
   no_collision_phase0_of_prefix_low_ne, sixteen_sq_mod_257,
   kappa_xor_of_tile_prefix_L1).
   For w ≥ 4L the leading 4L hex are n‖n; at phase 0 the low 2L hex are n.
   Collision forces both ends; a miss on either kills.  `16² ≡ −1 (mod 257)`
   seeds the L=1 mod-257 tile formula.
6at. L=1 mod-257 + limb XOR (xor_div/mod_sixteen_pow, tiledMask_one_append_pair,
   two_fifty_six_pow_even/odd_mod_257, sixteen_pow_w_minus_two_mod_257_even/odd_q,
   tiledMask_one_mod_257_of_even/odd_q, prefixRem_even_of_kappa_even,
   kappa_xor_prefix_mod_257, xor_mul_two_pow_add, xor_mul_sixteen_pow_add,
   two_block_iff_limb_xors, topLimb/secondLimb, top_two_limbs_eq,
   collision_forces_limb_xors, no_collision_of_second_limb_ne).
   Collision at `w≥4L` forces both period-limbs of κ to XOR to `a⊕b`; a second-
   limb miss kills.  Probe: second-limb hit is rare but real (L=1: 4 pairs;
   L=2: 3 pairs) — birthday rate on truncated digests; those miss periodMod /
   third period.
6au. Cross two-block + L=1 need + limb deltas (tiledMask_cross_two_block_prefix,
   collision_forces_cross_two_block_prefix, no_collision_cross_of_two_block_ne,
   kappa_prefix_mod_257_even/odd_q, tiledMask_one_mod_257_need_even/odd_q,
   xor_eq_iff_deltas, limb_xors_eq_iff_deltas, second_limb_ne_of_delta_ne,
   no_collision_of_limb_delta_ne).
   Cross collision at `w≥2·cp` forces `eff‖eff`.  L=1 even-q need `R≡n`,
   odd-q `R≡0`.  Limb parallelogram: first-limb hit + unequal deltas ⇒ second
   miss.  Probe: most prefixes have unequal deltas; two-block survivors
   exist at birthday rate and are killed by periodMod / third period.
6av. Limb identity (div_mul_add_of_lt_right, limb_carry_eq, limb_decomp,
   limb_bridge).  Pure Nat: M=M₂·p, Rs=r₂·p+r₀ ⇒ e=(a·Rs+R)//M equals
   (a·r₂+c)//M₂, so a·r₂+c = (A₁−a·Qs)·M₂+A₂.
6aw. Place-split Top2 (mul_add_div_place, top_two_of_mul_add,
   two_block_top_eq_iff).  `(a·S+R)//p = a·(S//p)+(a·(S%p)+R)//p`; two-block
   is `n·(M₂+1)`.
6ax. Even-width L=1 periodMod setup (sixteen_pow_even_mod_255,
   kappa_xor_prefix_mod_255_even_w, tiledMask_one_even_w_mod_255).
   Prefix ⇒ `κxor ≡ n+R` (mod 255); tile ≡ `q·n` (mod 255).
6ay. Three-block obligation (tiledMask_three_period_eq,
   tiledMask_three_block_prefix, collision_forces_three_block_prefix,
   no_collision_of_three_block_ne, thirdLimb, third_limb_ne_of_delta_ne).
   Collision at `w≥6L` forces `n‖n‖n`.  Two-block + unequal 1–3 deltas ⇒
   third miss.  Probe: every two-block survivor (L=1 and L=2) misses the
   third period / has unequal 1–3 deltas; Top3xor ≢ 0 (mod M₂²+M₂+1).
6az. Two-block = truncated-digest match (two_block_iff_signature_eq,
   top3_xor_of_two_block_sixteen, three_block_iff_of_two_block,
   period_mod_iff_tail, mul_add_mod_place, two_block_decomp_xor_tail,
   two_block_survivor_B7/B16/B31 + L1 B4/6/8/16).
   Leading-4L agreement at birthday rate; periodMod/third are independent
   tails; certified survivors miss periodMod.
6ba. L=1 two-block ⇒ tail needs (two_block_kappa_xor_mod_255_even_w,
   two_block_period_255_need_even_w).  After two-block on w=2q: need
   Y≡(q−2)n (mod 255); independent of the 257 need.
6bb. Probe conclusion (1/2): two-block is truncated-hash birthday; periodMod
   and third are independent tails.  Period can hit under Lean uncapped
   topFact (B=1839 (15,36): Top2+mod255, digests still differ); FactHash.py
   caps m at 999 so that pair has unequal widths.     Odd a⊕b + even width is
   killed by the parity sieve (`no_collision_L1_odd_xor_even_w`).  Congruence
   κ ≡ 2n₀+Sₘ−1 (mod m+1) only transfers to XOR through 2^{v₂(m+1)} bits
   (`XorAffine`).  Universal mod-5 Top2 kill is false (`XorBirthday`:
   B=476 (25,247) hits mod 5; B=1839 hits full mod 255 but misses 257;
   FactHash.py caps m at 999!, so B=1839 can disagree with Lean's uncapped topFact).
   Residual bits/moduli look birthday-random (~2.3M L=1 pairs; Top2 count ≈ birthday).
   Extra forced sieve (`XorSuccTwoAdic`): phase-0 collision forces
   a ≡ b (mod 2^{v₂(m+1)}); none at all when 256^L ∣ m+1.  Narrow (~35% after parity).
   Companion modules: `XorMod3`, `XorTwoBlock`, `XorBirthday`, `XorSuccTwoAdic`, `XorAffine`.

7. Ends no-go (`ends_nogo`).  At B = 2 the messages 0xf005 and 0xf9bf have
   different 13-digit digests that agree in their top 4 and bottom 4 hex
   digits, so arguments that look only at the ends cannot finish the proof.

None of these rules out a collision; they narrow what a collision must look like.
-/
import FactHashLean.XorFinite
import FactHashLean.XorTile
import FactHashLean.XorReduction

namespace FactHashLean.XorStructure

open FactHashLean.XorFinite FactHashLean.XorTile

/-! ## 1. κ is even for messages shorter than the block -/

theorem two_dvd_fact : ∀ k, 2 ∣ fact (k + 2)
  | 0 => ⟨1, rfl⟩
  | k + 1 => Nat.dvd_trans (two_dvd_fact k) (Nat.dvd_mul_left _ _)

theorem two_dvd_pow_256 (k : Nat) : 2 ∣ 256 ^ (k + 1) :=
  ⟨128 * 256 ^ k, by rw [Nat.pow_succ]; omega⟩

/-- The padded block integer is even when the message is shorter than the block. -/
theorem blockInt_even (B L n0 : Nat) (hL : L < B) : 2 ∣ blockInt B L n0 := by
  obtain ⟨b, rfl⟩ : ∃ b, B = b + 1 := ⟨B - 1, by omega⟩
  unfold blockInt
  apply Nat.dvd_add (Nat.dvd_mul_left_of_dvd (two_dvd_pow_256 b) L)
  split
  · exact Nat.dvd_mul_right_of_dvd ⟨64, rfl⟩ _
  · obtain ⟨d, hd⟩ : ∃ d, b + 1 - L = d + 1 := ⟨b - L, by omega⟩
    rw [hd]
    exact Nat.dvd_mul_left_of_dvd (two_dvd_pow_256 d) n0

theorem topFact_go_ge (N : Nat) : ∀ fuel m, m ≤ topFact.go N m fuel
  | 0, m => by simp [topFact.go]
  | fuel + 1, m => by
    simp only [topFact.go]
    split
    · exact Nat.le_of_succ_le (topFact_go_ge N fuel (m + 1))
    · exact Nat.le_refl m

theorem topFact_pos (N : Nat) : 1 ≤ topFact N := topFact_go_ge N N 1

theorem fact_pos (n : Nat) : 0 < fact n := by
  induction n with
  | zero => decide
  | succ n ih => simp [fact]; omega

theorem nat_lt_fact_add_two : ∀ n, n < fact (n + 2)
  | 0 => by decide
  | n + 1 => by
    have ih := nat_lt_fact_add_two n
    have h1 : n + 1 ≤ fact (n + 2) := Nat.succ_le_of_lt ih
    have h2 : 1 < n + 3 := by omega
    have hpos : 0 < fact (n + 2) := fact_pos _
    calc
      n + 1 ≤ fact (n + 2) := h1
      _ = 1 * fact (n + 2) := (Nat.one_mul _).symm
      _ < (n + 3) * fact (n + 2) := Nat.mul_lt_mul_of_pos_right h2 hpos
      _ = fact (n + 3) := by simp [fact]

theorem topFact_go_lt (N : Nat) : ∀ fuel m,
    N < fact (m + fuel + 1) → N < fact (topFact.go N m fuel + 1)
  | 0, m, h => by
    simpa [topFact.go] using h
  | fuel + 1, m, h => by
    simp only [topFact.go]
    split
    · exact topFact_go_lt N fuel (m + 1) (by
        have : m + 1 + fuel + 1 = m + (fuel + 1) + 1 := by omega
        rwa [this])
    · rename_i hnot
      exact Nat.lt_of_not_ge hnot

/-- N < (m+1)! for m = topFact N. -/
theorem topFact_lt (N : Nat) : N < fact (topFact N + 1) :=
  topFact_go_lt N N 1 (by
    have : 1 + N + 1 = N + 2 := by omega
    rw [this]
    exact nat_lt_fact_add_two N)

/-- The κ loop returns an odd value when the remainder entering it is even. -/
theorem loop_odd (m : Nat) : ∀ n rem (acc : Int), 0 < n → 2 ∣ rem →
    kappa.loop m n rem acc % 2 = 1
  | 0, _, _, h, _ => absurd h (by decide)
  | 1, rem, acc, _, ⟨r, hr⟩ => by
    subst hr
    simp only [kappa.loop, fact, Nat.mul_one, Nat.zero_add, Nat.div_one]
    push_cast
    rw [Int.mul_left_comm ((m : Int) + 1)]
    generalize ((m : Int) + 1) * (r : Int) = t
    rw [show 2 * t + 1 + 1 = 2 * (t + 1) by omega, Int.mul_left_comm]
    omega
  | k + 2, rem, acc, _, hr => by
    simp only [kappa.loop]
    apply loop_odd m (k + 1) _ _ (by omega)
    have hsub : rem - rem / fact (k + 2) * fact (k + 2) = rem % fact (k + 2) := by
      rw [Nat.mod_eq_sub_div_mul]
    rw [hsub]
    exact (Nat.dvd_mod_iff (two_dvd_fact k)).mpr hr

/-- **κ is even** for every message shorter than the block (every B). -/
theorem kappa_even (B L n0 : Nat) (hL : L < B) : kappa B L n0 % 2 = 0 := by
  unfold kappa
  simp only
  have hodd := loop_odd (topFact (blockInt B L n0)) (topFact (blockInt B L n0))
    (blockInt B L n0) n0 (topFact_pos _) (blockInt_even B L n0 hL)
  generalize kappa.loop _ _ _ _ = X at hodd ⊢
  rw [Int.mul_assoc]
  generalize (n0 : Int) * _ = s
  omega

/-- **The digest's lowest bit is the tiled message's lowest bit** (1 ≤ L < B). -/
theorem digest_low_bit (B L n0 : Nat) (h0 : L ≠ 0) (hL : L < B) :
    XorFinite.digest B (L, n0) % 2 = tiledMask L n0 (hexLen (kappa B L n0).toNat) % 2 := by
  have he := kappa_even B L n0 hL
  have hk : (kappa B L n0).toNat % 2 = 0 := by omega
  simp only [XorFinite.digest, h0, ↓reduceIte]
  rw [show (2 : Nat) = 2 ^ 1 from rfl, Nat.xor_mod_two_pow, ← show (2 : Nat) = 2 ^ 1 from rfl, hk,
    Nat.xor_zero]

/-! ## 2. Losing hex digits needs the top digits to cancel -/

/-- If `T ⊕ k` has fewer than `s` hex digits, `T` and `k` agree above digit `s`. -/
theorem top_digits_cancel (T k s : Nat) (h : T ^^^ k < 16 ^ s) : T / 16 ^ s = k / 16 ^ s := by
  have h0 : (T ^^^ k) / 16 ^ s = 0 := Nat.div_eq_of_lt h
  rw [sixteen_pow, Nat.xor_div_two_pow] at h0
  rw [sixteen_pow]
  apply Nat.eq_of_testBit_eq
  intro i
  have := congrArg (fun x => x.testBit i) h0
  simp only [Nat.testBit_xor, Nat.zero_testBit] at this
  revert this
  cases (T / 2 ^ (4 * s)).testBit i <;> cases (k / 2 ^ (4 * s)).testBit i <;> decide

theorem lt_hexLen_go : ∀ n acc, n < 16 ^ (hexLen.go n acc - acc) ∧ acc < hexLen.go n acc := by
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    intro acc
    rw [hexLen.go]
    split
    · simp only [Nat.add_sub_cancel_left, Nat.pow_one]
      omega
    · rename_i hn
      obtain ⟨h1, h2⟩ := ih (n / 16) (by omega) (acc + 1)
      generalize hexLen.go (n / 16) (acc + 1) = g at h1 h2 ⊢
      refine ⟨?_, by omega⟩
      have hg : g - acc = (g - (acc + 1)) + 1 := by omega
      rw [hg, Nat.pow_succ]
      generalize 16 ^ (g - (acc + 1)) = P at h1 ⊢
      omega

/-- A number is below 16 to the power of its hex length. -/
theorem lt_hexLen (n : Nat) : n < 16 ^ hexLen n := by
  have := (lt_hexLen_go n 0).1
  simpa [hexLen] using this

theorem foldl_step_lt (L n : Nat) :
    ∀ (l : List Nat) (x : Nat), x < 16 ^ a → l.foldl (step L n) x < 16 ^ (a + l.length)
  | [], x, h => by simpa using h
  | i :: l, x, h => by
    simp only [List.foldl_cons, List.length_cons]
    rw [show a + (l.length + 1) = (a + 1) + l.length by omega]
    apply foldl_step_lt L n l
    unfold step
    have hd := Nat.mod_lt (n / 16 ^ (2 * L - 1 - i % (2 * L))) (show 16 > 0 by decide)
    rw [Nat.pow_succ]
    generalize 16 ^ a = P at h ⊢
    generalize (n / 16 ^ (2 * L - 1 - i % (2 * L))) % 16 = d at hd ⊢
    have : x * 16 + 16 ≤ P * 16 := by omega
    omega

/-- The tiled mask has at most `w` hex digits. -/
theorem tiledMask_lt (L n w : Nat) : tiledMask L n w < 16 ^ w := by
  rw [tiledMask_eq_foldl]
  have := foldl_step_lt (a := 0) L n (List.range w) 0 (by decide)
  simpa using this

/-- The digest never has more hex digits than κ. -/
theorem digest_lt (B L n0 : Nat) :
    XorFinite.digest B (L, n0) < 16 ^ hexLen (kappa B L n0).toNat := by
  have hk := lt_hexLen (kappa B L n0).toNat
  simp only [XorFinite.digest]
  split
  · exact hk
  · have ht := tiledMask_lt L n0 (hexLen (kappa B L n0).toNat)
    rw [sixteen_pow] at hk ht ⊢
    exact Nat.xor_lt_two_pow ht hk

theorem foldl_step_shift (L n : Nat) :
    ∀ (l : List Nat) (x : Nat), l.foldl (step L n) x = x * 16 ^ l.length + l.foldl (step L n) 0
  | [], x => by simp
  | i :: l, x => by
    simp only [List.foldl_cons, List.length_cons]
    rw [foldl_step_shift L n l (step L n x i), foldl_step_shift L n l (step L n 0 i)]
    unfold step
    rw [Nat.pow_succ, Nat.zero_mul, Nat.zero_add, Nat.add_mul, Nat.mul_assoc,
      Nat.mul_comm 16 (16 ^ l.length), Nat.add_assoc]

/-- The top `j` hex digits of the width-`w` tile are the width-`j` tile. -/
theorem tiledMask_top (L n w j : Nat) (hj : j ≤ w) :
    tiledMask L n w / 16 ^ (w - j) = tiledMask L n j := by
  obtain ⟨r, rfl⟩ : ∃ r, w = j + r := ⟨w - j, by omega⟩
  rw [Nat.add_sub_cancel_left, tiledMask_eq_foldl, List.range_add, List.foldl_append,
    foldl_step_shift, List.length_map, List.length_range, ← tiledMask_eq_foldl]
  have hlt := foldl_step_lt (a := 0) L n (List.map (fun x => j + x) (List.range r)) 0 (by decide)
  simp only [List.length_map, List.length_range, Nat.zero_add] at hlt
  have hP : 0 < 16 ^ r := Nat.pow_pos (by decide)
  rw [Nat.mul_comm, Nat.mul_add_div hP, Nat.div_eq_of_lt hlt, Nat.add_zero]

/-- **Width-gap condition** for any collision.  If message 1's κ is at least as
    wide as message 2's, a shared digest forces the top `w₁ − w₂` hex digits of
    κ₁ to be the first `w₁ − w₂` hex digits of message 1, tiled. -/
theorem collision_width_gap (B L₁ n₁ L₂ n₂ : Nat) (h0 : L₁ ≠ 0)
    (hw : hexLen (kappa B L₂ n₂).toNat ≤ hexLen (kappa B L₁ n₁).toNat)
    (h : XorFinite.digest B (L₁, n₁) = XorFinite.digest B (L₂, n₂)) :
    (kappa B L₁ n₁).toNat / 16 ^ hexLen (kappa B L₂ n₂).toNat
      = tiledMask L₁ n₁ (hexLen (kappa B L₁ n₁).toNat - hexLen (kappa B L₂ n₂).toNat) := by
  have hlt := digest_lt B L₂ n₂
  rw [← h] at hlt
  generalize hw₁ : hexLen (kappa B L₁ n₁).toNat = w₁ at hw hlt ⊢
  generalize hw₂ : hexLen (kappa B L₂ n₂).toNat = w₂ at hw hlt ⊢
  simp only [XorFinite.digest, h0, ↓reduceIte, hw₁] at hlt
  rw [← top_digits_cancel _ _ _ hlt, ← tiledMask_top L₁ n₁ w₁ (w₁ - w₂) (by omega),
    show w₁ - (w₁ - w₂) = w₂ by omega]

/-! ## 3. The low j bits of κ come from the low factoradic digits -/

/-- Product of the multipliers of the last `n` loop steps. -/
def loopMul (m : Nat) : Nat → Nat → Int
  | 0, _ => 1
  | k + 1, rem =>
    let c := rem / fact (k + 1)
    let u : Int := (m + 1) * c + (k + 1) + 1
    u * loopMul m k (rem - c * fact (k + 1))

/-- Offset of the last `n` loop steps: 1 + u₁ + u₁u₂ + ⋯ (lowest multiplier first). -/
def loopAdd (m : Nat) : Nat → Nat → Int
  | 0, _ => 0
  | k + 1, rem =>
    let c := rem / fact (k + 1)
    loopMul m k (rem - c * fact (k + 1)) + loopAdd m k (rem - c * fact (k + 1))

/-- The κ loop is affine in its starting value. -/
theorem loop_eq (m : Nat) : ∀ n rem (acc : Int),
    kappa.loop m n rem acc = acc * loopMul m n rem + loopAdd m n rem
  | 0, _, acc => by simp [kappa.loop, loopMul, loopAdd]
  | k + 1, rem, acc => by
    simp only [kappa.loop, loopMul, loopAdd]
    rw [loop_eq m k, Int.add_mul, Int.one_mul, Int.mul_assoc, Int.add_assoc]

/-- UniqueVal at 0-based step `k` (1-based index `k+1`) for remainder `rem`. -/
def uVal (m rem k : Nat) : Int :=
  let c := rem / fact (k + 1)
  (m + 1) * c + (k + 1) + 1

theorem loopMul_succ (m rem k : Nat) :
    loopMul m (k + 1) rem = uVal m rem k * loopMul m k (rem % fact (k + 1)) := by
  simp only [loopMul, uVal]
  rw [Nat.mod_eq_sub_div_mul]

theorem loopAdd_succ (m rem k : Nat) :
    loopAdd m (k + 1) rem =
      loopMul m k (rem % fact (k + 1)) + loopAdd m k (rem % fact (k + 1)) := by
  simp only [loopAdd]
  rw [Nat.mod_eq_sub_div_mul]

theorem fact_dvd_fact {a b : Nat} (h : a ≤ b) : fact a ∣ fact b := by
  induction b with
  | zero => have : a = 0 := by omega
            subst this; exact Nat.dvd_refl _
  | succ b ih =>
    by_cases hab : a = b + 1
    · subst hab; exact Nat.dvd_refl _
    · exact Nat.dvd_trans (ih (by omega)) (Nat.dvd_mul_left _ _)

/-- Once `t` steps remain, the remainder is `rem mod (t+1)!`. -/
theorem loop_split (m : Nat) : ∀ n t rem (acc : Int), t < n →
    ∃ acc', kappa.loop m n rem acc = kappa.loop m t (rem % fact (t + 1)) acc'
  | 0, _, _, _, h => absurd h (by omega)
  | k + 1, t, rem, acc, h => by
    simp only [kappa.loop]
    have hsub : rem - rem / fact (k + 1) * fact (k + 1) = rem % fact (k + 1) := by
      rw [Nat.mod_eq_sub_div_mul]
    rw [hsub]
    by_cases htk : t = k
    · subst htk; exact ⟨_, rfl⟩
    · obtain ⟨acc', h'⟩ := loop_split m k t (rem % fact (k + 1)) _ (by omega)
      exact ⟨acc', by rw [h', Nat.mod_mod_of_dvd _ (fact_dvd_fact (by omega))]⟩

/-- **The low `j` bits of κ** (every B, every message).  If `2^j` divides the
    product of the `t` lowest UniqueVals, then κ mod 2^j is fixed by `m`, `n₀`
    and `N mod (t+1)!` alone: the seed and all higher digits drop out. -/
theorem kappa_low_bits (B L n0 t j : Nat)
    (ht : t < topFact (blockInt B L n0))
    (hdvd : (2 : Int) ^ j ∣
      loopMul (topFact (blockInt B L n0)) t (blockInt B L n0 % fact (t + 1))) :
    kappa B L n0 % 2 ^ j
      = (loopAdd (topFact (blockInt B L n0)) t (blockInt B L n0 % fact (t + 1))
          - (2 * n0 * topFact (blockInt B L n0) + 1)) % 2 ^ j := by
  unfold kappa
  simp only
  obtain ⟨acc', h⟩ := loop_split _ _ t (blockInt B L n0) (n0 : Int) ht
  rw [h, loop_eq]
  obtain ⟨q, hq⟩ := hdvd
  rw [hq, Int.mul_left_comm]
  generalize (2 : Int) ^ j = P
  generalize loopAdd _ _ _ = A
  generalize 2 * (n0 : Int) * _ + 1 = s
  rw [show P * (acc' * q) + A - s = (A - s) + P * (acc' * q) by omega,
    Int.add_mul_emod_self_left]

/-- The low `j` bits of the digest are the low `j` bits of κ XOR those of the mask. -/
theorem digest_low_bits (B L n0 j : Nat) (h0 : L ≠ 0) :
    XorFinite.digest B (L, n0) % 2 ^ j
      = tiledMask L n0 (hexLen (kappa B L n0).toNat) % 2 ^ j ^^^ (kappa B L n0).toNat % 2 ^ j := by
  simp only [XorFinite.digest, h0, ↓reduceIte]
  rw [Nat.xor_mod_two_pow]

/-! ## 3b. κ is never negative -/

/-- Every UniqueVal is at least 2, so the product of `n` of them is at least `2^n`. -/
theorem loopMul_ge (m : Nat) : ∀ n rem, (2 : Int) ^ n ≤ loopMul m n rem
  | 0, _ => by simp [loopMul]
  | k + 1, rem => by
    simp only [loopMul]
    have ih := loopMul_ge m k (rem - rem / fact (k + 1) * fact (k + 1))
    have hc : (0 : Int) ≤ ((m : Int) + 1) * ((rem / fact (k + 1) : Nat) : Int) :=
      Int.mul_nonneg (by omega) (by exact_mod_cast Nat.zero_le _)
    have hp : (0 : Int) ≤ 2 ^ k := Int.pow_nonneg (by decide)
    rw [Int.pow_succ, Int.mul_comm ((2 : Int) ^ k)]
    exact Int.mul_le_mul (by omega) ih hp (by omega)

theorem loopAdd_nonneg (m : Nat) : ∀ n rem, 0 ≤ loopAdd m n rem
  | 0, _ => by simp [loopAdd]
  | k + 1, rem => by
    simp only [loopAdd]
    have h1 := loopMul_ge m k (rem - rem / fact (k + 1) * fact (k + 1))
    have h2 := loopAdd_nonneg m k (rem - rem / fact (k + 1) * fact (k + 1))
    have hp : (0 : Int) ≤ 2 ^ k := Int.pow_nonneg (by decide)
    omega

theorem loopAdd_pos (m : Nat) : ∀ n rem, 0 < n → 1 ≤ loopAdd m n rem
  | 0, _, h => absurd h (by omega)
  | k + 1, rem, _ => by
    simp only [loopAdd]
    have h1 := loopMul_ge m k (rem - rem / fact (k + 1) * fact (k + 1))
    have h2 := loopAdd_nonneg m k (rem - rem / fact (k + 1) * fact (k + 1))
    have hp : (1 : Int) ≤ 2 ^ k := by exact_mod_cast (Nat.one_le_two_pow (n := k))
    omega

theorem two_mul_le_two_pow : ∀ m, 1 ≤ m → 2 * m ≤ 2 ^ m
  | 0, h => absurd h (by omega)
  | 1, _ => by decide
  | k + 2, _ => by
    have := two_mul_le_two_pow (k + 1) (by omega)
    rw [Nat.pow_succ]
    omega

/-- **κ ≥ 0** for every block size and every message:
    κ = n₀·(P − 2m) + (Q − 1) with P ≥ 2^m ≥ 2m and Q ≥ 1. -/
theorem kappa_nonneg (B L n0 : Nat) : 0 ≤ kappa B L n0 := by
  unfold kappa
  simp only
  rw [loop_eq]
  have hm := topFact_pos (blockInt B L n0)
  generalize topFact (blockInt B L n0) = m at hm ⊢
  have hP := loopMul_ge m m (blockInt B L n0)
  have hA := loopAdd_pos m m (blockInt B L n0) (by omega)
  have h2 : (2 * (m : Int)) ≤ (2 : Int) ^ m := by exact_mod_cast two_mul_le_two_pow m hm
  have hnP : (n0 : Int) * (2 * m) ≤ (n0 : Int) * loopMul m m (blockInt B L n0) :=
    Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
  rw [show 2 * (n0 : Int) * m = (n0 : Int) * (2 * m) by rw [Int.mul_comm 2, Int.mul_assoc]]
  omega

/-! ## 4. Pincer: what a collision forces at the 2-adic end and at the real end -/

/-- Two numbers agree in their low `j` bits exactly when their XOR does. -/
theorem xor_mod_eq_zero_iff (x y j : Nat) :
    (x ^^^ y) % 2 ^ j = 0 ↔ x % 2 ^ j = y % 2 ^ j := by
  rw [Nat.xor_mod_two_pow]
  constructor
  · intro h
    apply Nat.eq_of_testBit_eq
    intro i
    have := congrArg (fun z => z.testBit i) h
    simp only [Nat.testBit_xor, Nat.zero_testBit] at this
    revert this
    cases (x % 2 ^ j).testBit i <;> cases (y % 2 ^ j).testBit i <;> decide
  · intro h
    rw [h, Nat.xor_self]

theorem mod_two_xor_le (a b : Nat) : a % 2 ^^^ b % 2 ≤ a % 2 + b % 2 := by
  rcases Nat.mod_two_eq_zero_or_one a with ha | ha <;>
    rcases Nat.mod_two_eq_zero_or_one b with hb | hb <;> rw [ha, hb] <;> decide

/-- XOR never exceeds the sum. -/
theorem xor_le_add (a b : Nat) : a ^^^ b ≤ a + b := by
  induction a using Nat.strongRecOn generalizing b with
  | ind a ih =>
    by_cases ha : a = 0
    · subst ha
      simp
    · have hd := Nat.div_add_mod (a ^^^ b) 2
      have h1 : (a ^^^ b) / 2 = a / 2 ^^^ b / 2 := by
        rw [show (2 : Nat) = 2 ^ 1 from rfl, Nat.xor_div_two_pow]
      have h2 : (a ^^^ b) % 2 = a % 2 ^^^ b % 2 := by
        rw [show (2 : Nat) = 2 ^ 1 from rfl, Nat.xor_mod_two_pow]
      have ih' := ih (a / 2) (by omega) (b / 2)
      have hm := mod_two_xor_le a b
      rw [h1, h2] at hd
      omega

/-- **Real end.**  If `x ⊕ y = D` then `D ≤ x + y`, `x ≤ y + D` and `y ≤ x + D`. -/
theorem xor_pincer_real (x y D : Nat) (h : x ^^^ y = D) :
    D ≤ x + y ∧ x ≤ y + D ∧ y ≤ x + D := by
  subst h
  have ex : y ^^^ (x ^^^ y) = x := by
    rw [Nat.xor_comm x y, ← Nat.xor_assoc, Nat.xor_self, Nat.zero_xor]
  have ey : x ^^^ (x ^^^ y) = y := by
    rw [← Nat.xor_assoc, Nat.xor_self, Nat.zero_xor]
  have hx := xor_le_add y (x ^^^ y)
  have hy := xor_le_add x (x ^^^ y)
  rw [ex] at hx
  rw [ey] at hy
  exact ⟨xor_le_add x y, hx, hy⟩

/-- **Collision pincer** (same length L ≥ 1, same κ width w).  With D the
    width-w tile of a ⊕ b: κ(a) and κ(b) agree in their low i bits exactly when
    D does not reach bit i, and |κ(a) − κ(b)| ≤ D ≤ κ(a) + κ(b). -/
theorem collision_pincer (B L a b : Nat) (hL : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (h : XorFinite.digest B (L, a) = XorFinite.digest B (L, b)) :
    (∀ i, (kappa B L a).toNat % 2 ^ i = (kappa B L b).toNat % 2 ^ i ↔
        tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % 2 ^ i = 0) ∧
    (tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat)
        ≤ (kappa B L a).toNat + (kappa B L b).toNat ∧
      (kappa B L a).toNat
        ≤ (kappa B L b).toNat + tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) ∧
      (kappa B L b).toNat
        ≤ (kappa B L a).toNat + tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat)) := by
  have hx := (digest_collision_iff B L a b hL hw).mp h
  refine ⟨fun i => ?_, xor_pincer_real _ _ _ hx⟩
  rw [← hx, xor_mod_eq_zero_iff]

/-- **Family law.**  Two same-length messages with the same top factorial m and
    the same N mod (t+1)!, where 2^j divides the product of the t lowest
    UniqueVals, satisfy κ(a) − κ(b) ≡ 2m(b − a) (mod 2^j). -/
theorem kappa_family (B L a b t j : Nat)
    (hm : topFact (blockInt B L b) = topFact (blockInt B L a))
    (hr : blockInt B L b % fact (t + 1) = blockInt B L a % fact (t + 1))
    (ht : t < topFact (blockInt B L a))
    (hdvd : (2 : Int) ^ j ∣
      loopMul (topFact (blockInt B L a)) t (blockInt B L a % fact (t + 1))) :
    (2 : Int) ^ j ∣ (kappa B L a - kappa B L b)
      + (2 * (a : Int) * (topFact (blockInt B L a) : Int)
          - 2 * (b : Int) * (topFact (blockInt B L a) : Int)) := by
  have ha := kappa_low_bits B L a t j ht hdvd
  have hb := kappa_low_bits B L b t j (by rw [hm]; exact ht) (by rw [hm, hr]; exact hdvd)
  rw [hm, hr] at hb
  rw [Int.emod_eq_emod_iff_emod_sub_eq_zero, ← Int.dvd_iff_emod_eq_zero] at ha hb
  obtain ⟨q, hq⟩ := Int.dvd_sub ha hb
  exact ⟨q, by rw [← hq]; omega⟩

/-- **Family collision law.**  If such a family pair collides, then for every
    i ≤ j the tile of a ⊕ b vanishes mod 2^i
    exactly when 2m(a − b) does: the low bits of the message difference are
    forced by m alone. -/
theorem collision_family (B L a b t j i : Nat) (hL : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hm : topFact (blockInt B L b) = topFact (blockInt B L a))
    (hr : blockInt B L b % fact (t + 1) = blockInt B L a % fact (t + 1))
    (ht : t < topFact (blockInt B L a))
    (hdvd : (2 : Int) ^ j ∣
      loopMul (topFact (blockInt B L a)) t (blockInt B L a % fact (t + 1)))
    (hij : i ≤ j)
    (h : XorFinite.digest B (L, a) = XorFinite.digest B (L, b)) :
    tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % 2 ^ i = 0 ↔
      (2 : Int) ^ i ∣ 2 * (a : Int) * (topFact (blockInt B L a) : Int)
          - 2 * (b : Int) * (topFact (blockInt B L a) : Int) := by
  have hpow : (2 : Int) ^ i ∣ (2 : Int) ^ j :=
    Int.natCast_dvd_natCast.mpr (Nat.pow_dvd_pow 2 hij)
  have hf := Int.dvd_trans hpow (kappa_family B L a b t j hm hr ht hdvd)
  have hxy : (kappa B L a).toNat % 2 ^ i = (kappa B L b).toNat % 2 ^ i ↔
      (2 : Int) ^ i ∣ kappa B L a - kappa B L b := by
    rw [← Int.natCast_inj, Int.natCast_emod, Int.natCast_emod,
      Int.toNat_of_nonneg (kappa_nonneg B L a), Int.toNat_of_nonneg (kappa_nonneg B L b),
      Int.natCast_pow, Int.emod_eq_emod_iff_emod_sub_eq_zero,
      ← Int.dvd_iff_emod_eq_zero]
    rfl
  rw [← (collision_pincer B L a b hL hw h).1 i, hxy]
  exact ⟨fun hX => (Int.dvd_add_right hX).mp hf, fun hS => (Int.dvd_add_left hS).mp hf⟩

/-! ## 5. Phase zero: when the tile lines up at the bottom -/

theorem tiledMask_succ (L n k : Nat) :
    tiledMask L n (k + 1)
      = tiledMask L n k * 16 + (n / 16 ^ (2 * L - 1 - k % (2 * L))) % 16 := by
  rw [tiledMask_eq_foldl, tiledMask_eq_foldl, List.range_succ, List.foldl_append]
  rfl

/-- The first `k ≤ 2L` hex digits of the tile are the top `k` hex digits of the
    2L-digit message. -/
theorem tiledMask_prefix (L n : Nat) : ∀ k, k ≤ 2 * L →
    tiledMask L n k = n / 16 ^ (2 * L - k) % 16 ^ k
  | 0, _ => by simp [tiledMask, Nat.mod_one]
  | k + 1, hk => by
    rw [tiledMask_succ, tiledMask_prefix L n k (by omega),
      Nat.mod_eq_of_lt (show k < 2 * L by omega)]
    have hx : n / 16 ^ (2 * L - k) = n / 16 ^ (2 * L - 1 - k) / 16 := by
      rw [Nat.div_div_eq_div_mul, ← Nat.pow_succ]
      congr 2
      omega
    rw [hx, show 2 * L - (k + 1) = 2 * L - 1 - k by omega]
    generalize n / 16 ^ (2 * L - 1 - k) = x
    rw [show 16 ^ (k + 1) = 16 * 16 ^ k by rw [Nat.pow_succ, Nat.mul_comm], Nat.mod_mul]
    generalize x / 16 % 16 ^ k = y
    omega

/-- Shifting every index by a multiple of the period leaves the tiling steps unchanged. -/
theorem foldl_step_period (L n j : Nat) (hj : 2 * L ∣ j) :
    ∀ (l : List Nat) (x : Nat),
      (l.map (fun i => j + i)).foldl (step L n) x = l.foldl (step L n) x
  | [], _ => rfl
  | i :: l, x => by
    simp only [List.map_cons, List.foldl_cons]
    rw [foldl_step_period L n j hj l]
    have hs : step L n x (j + i) = step L n x i := by
      unfold step
      rw [Nat.add_mod, Nat.mod_eq_zero_of_dvd hj, Nat.zero_add, Nat.mod_mod]
    rw [hs]

/-- At phase zero (`2L ∣ w`, `w ≥ 2L`) the low 2L hex digits of the tile are the message. -/
theorem tiledMask_low (L n w : Nat) (hn : n < 16 ^ (2 * L)) (hw : 2 * L ∣ w)
    (hw2 : 2 * L ≤ w) : tiledMask L n w % 16 ^ (2 * L) = n := by
  obtain ⟨j, rfl⟩ : ∃ j, w = j + 2 * L := ⟨w - 2 * L, by omega⟩
  have hj : 2 * L ∣ j := by
    obtain ⟨c, hc⟩ := hw
    exact ⟨c - 1, by rw [Nat.mul_sub_one]; omega⟩
  rw [tiledMask_eq_foldl, List.range_add, List.foldl_append, foldl_step_shift, List.length_map,
    List.length_range, foldl_step_period L n j hj, ← tiledMask_eq_foldl, ← tiledMask_eq_foldl,
    Nat.mul_add_mod_of_lt (tiledMask_lt _ _ _), tiledMask_prefix L n (2 * L) (Nat.le_refl _),
    Nat.sub_self, Nat.pow_zero, Nat.div_one, Nat.mod_eq_of_lt hn]

/-- **Phase-zero elimination** (every B).  Two messages of length L ≥ 1 whose κ
    values share a hex width w that is a multiple of 2L, the same m and the same
    N mod (t+1)!, with 2^j dividing the product of the t lowest UniqueVals,
    cannot collide when a ⊕ b first differs at bit v with v < j and v < 8L.
    (A collision would put the tile's lowest set bit at v, but the family law
    puts it at v + 1 + v₂(m) or higher.) -/
theorem phase_zero_no_collision (B L a b t j v : Nat) (hL : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hp : 2 * L ∣ hexLen (kappa B L a).toNat) (hp2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hm : topFact (blockInt B L b) = topFact (blockInt B L a))
    (hr : blockInt B L b % fact (t + 1) = blockInt B L a % fact (t + 1))
    (ht : t < topFact (blockInt B L a))
    (hdvd : (2 : Int) ^ j ∣
      loopMul (topFact (blockInt B L a)) t (blockInt B L a % fact (t + 1)))
    (hv0 : (a ^^^ b) % 2 ^ v = 0) (hv1 : (a ^^^ b) % 2 ^ (v + 1) ≠ 0)
    (hvj : v + 1 ≤ j) (hvL : v + 1 ≤ 8 * L) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  intro h
  have hfam := collision_family B L a b t j (v + 1) hL hw hm hr ht hdvd hvj h
  have hab : (2 : Int) ^ v ∣ (a : Int) - b := by
    have hmod := congrArg (fun z : Nat => (z : Int)) ((xor_mod_eq_zero_iff a b v).mp hv0)
    simp only [Int.natCast_emod, Int.natCast_pow] at hmod
    rw [Int.dvd_iff_emod_eq_zero, ← Int.emod_eq_emod_iff_emod_sub_eq_zero]
    exact hmod
  have e : 2 * (a : Int) * (topFact (blockInt B L a) : Int)
      - 2 * (b : Int) * (topFact (blockInt B L a) : Int)
      = ((a : Int) - b) * (2 * (topFact (blockInt B L a) : Int)) := by
    rw [Int.sub_mul, Int.mul_comm (a : Int), Int.mul_comm (b : Int), Int.mul_right_comm 2 (a : Int),
      Int.mul_right_comm 2 (b : Int)]
  have hrhs := hfam.mpr (by
    rw [e, Int.pow_succ]
    exact Int.mul_dvd_mul hab (Int.dvd_mul_right 2 _))
  have h256 : (256 : Nat) ^ L = 2 ^ (4 * (2 * L)) := by
    rw [Nat.pow_mul, Nat.pow_mul]
  have hxlt : a ^^^ b < 16 ^ (2 * L) := by
    rw [sixteen_pow]
    exact Nat.xor_lt_two_pow (h256 ▸ ha) (h256 ▸ hb)
  have hdv : 2 ^ (v + 1) ∣ 16 ^ (2 * L) := by
    rw [sixteen_pow]
    exact Nat.pow_dvd_pow 2 (by omega)
  rw [← Nat.mod_mod_of_dvd _ hdv, tiledMask_low L (a ^^^ b) _ hxlt hp hp2] at hrhs
  exact hv1 hrhs

/-! ## 6. Every phase: the tile ends with the message rotated -/

/-- Tiling steps depend on the index only modulo the period. -/
theorem foldl_step_congr (L n j₁ j₂ : Nat) (hj : j₁ % (2 * L) = j₂ % (2 * L)) :
    ∀ (l : List Nat) (x : Nat),
      (l.map (fun i => j₁ + i)).foldl (step L n) x = (l.map (fun i => j₂ + i)).foldl (step L n) x
  | [], _ => rfl
  | i :: l, x => by
    simp only [List.map_cons, List.foldl_cons]
    have hs : step L n x (j₁ + i) = step L n x (j₂ + i) := by
      unfold step
      rw [Nat.add_mod j₁, Nat.add_mod j₂, hj]
    rw [hs, foldl_step_congr L n j₁ j₂ hj l]

/-- Hex digits `φ, φ+1, …, φ+k−1` of the 2L-digit message (`φ + k ≤ 2L`). -/
theorem foldl_step_window (L n φ : Nat) : ∀ k, φ + k ≤ 2 * L →
    ((List.range k).map (fun i => φ + i)).foldl (step L n) 0
      = n / 16 ^ (2 * L - φ - k) % 16 ^ k
  | 0, _ => by simp [Nat.mod_one]
  | k + 1, hk => by
    rw [List.range_succ, List.map_append, List.foldl_append, foldl_step_window L n φ k (by omega)]
    simp only [List.map_cons, List.map_nil, List.foldl_cons, List.foldl_nil]
    unfold step
    rw [Nat.mod_eq_of_lt (show φ + k < 2 * L by omega)]
    have hx : n / 16 ^ (2 * L - φ - k) = n / 16 ^ (2 * L - 1 - (φ + k)) / 16 := by
      rw [Nat.div_div_eq_div_mul, ← Nat.pow_succ]
      congr 2
      omega
    rw [hx, show 2 * L - φ - (k + 1) = 2 * L - 1 - (φ + k) by omega]
    generalize n / 16 ^ (2 * L - 1 - (φ + k)) = x
    rw [show 16 ^ (k + 1) = 16 * 16 ^ k by rw [Nat.pow_succ, Nat.mul_comm], Nat.mod_mul]
    generalize x / 16 % 16 ^ k = y
    omega

/-- **The low 2L hex digits of any tile** (`w ≥ 2L`, φ = w mod 2L): the message
    rotated left by φ hex digits. -/
theorem tiledMask_low_rot (L n w : Nat) (hL0 : L ≠ 0) (hn : n < 16 ^ (2 * L))
    (hw2 : 2 * L ≤ w) :
    tiledMask L n w % 16 ^ (2 * L)
      = n % 16 ^ (2 * L - w % (2 * L)) * 16 ^ (w % (2 * L)) + n / 16 ^ (2 * L - w % (2 * L)) := by
  have hL : 0 < 2 * L := by omega
  generalize hφ : w % (2 * L) = φ
  have hφL : φ < 2 * L := hφ ▸ Nat.mod_lt _ hL
  obtain ⟨j, rfl⟩ : ∃ j, w = j + 2 * L := ⟨w - 2 * L, by omega⟩
  have hj : j % (2 * L) = φ % (2 * L) := by
    rw [Nat.mod_eq_of_lt hφL, ← hφ, Nat.add_mod_right]
  rw [tiledMask_eq_foldl, List.range_add, List.foldl_append, foldl_step_shift, List.length_map,
    List.length_range, foldl_step_congr L n j φ hj]
  have hlt := foldl_step_lt (a := 0) L n ((List.range (2 * L)).map (fun i => φ + i)) 0 (by decide)
  simp only [List.length_map, List.length_range, Nat.zero_add] at hlt
  rw [Nat.mul_add_mod_of_lt hlt]
  have hr : List.range (2 * L) = List.range ((2 * L - φ) + φ) := by
    rw [Nat.sub_add_cancel (Nat.le_of_lt hφL)]
  have hf : (fun i => φ + i) ∘ (fun x => 2 * L - φ + x) = fun x => 2 * L + x := by
    funext x
    simp only [Function.comp]
    omega
  rw [hr, List.range_add, List.map_append, List.map_map, hf, List.foldl_append, foldl_step_shift,
    List.length_map, List.length_range, foldl_step_window L n φ (2 * L - φ) (by omega),
    foldl_step_period L n (2 * L) (Nat.dvd_refl _), ← tiledMask_eq_foldl,
    tiledMask_prefix L n φ (Nat.le_of_lt hφL), show 2 * L - φ - (2 * L - φ) = 0 by omega,
    Nat.pow_zero, Nat.div_one]
  have hq : n / 16 ^ (2 * L - φ) < 16 ^ φ := by
    rw [Nat.div_lt_iff_lt_mul (Nat.pow_pos (by decide)), ← Nat.pow_add,
      Nat.add_sub_cancel' (Nat.le_of_lt hφL)]
    exact hn
  rw [Nat.mod_eq_of_lt hq]

/-- **Family elimination at every phase** (every B).  Two messages of length
    L ≥ 1 whose κ values share a hex width w ≥ 2L, the same m and the same
    N mod (t+1)!, with 2^j dividing the product of the t lowest UniqueVals,
    cannot collide if for some i ≤ j, i ≤ 8L, "the rotated difference
    rot_φ(a ⊕ b) vanishes mod 2^i" and "2^i divides 2m(a − b)" disagree.
    With s the lowest set bit of rot_φ(a ⊕ b) and k = 1 + v₂(m) + v₂(a − b),
    they disagree at i = min(s, k) + 1 whenever s ≠ k. -/
theorem family_no_collision (B L a b t j i : Nat) (hL : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hm : topFact (blockInt B L b) = topFact (blockInt B L a))
    (hr : blockInt B L b % fact (t + 1) = blockInt B L a % fact (t + 1))
    (ht : t < topFact (blockInt B L a))
    (hdvd : (2 : Int) ^ j ∣
      loopMul (topFact (blockInt B L a)) t (blockInt B L a % fact (t + 1)))
    (hij : i ≤ j) (hiL : i ≤ 8 * L)
    (hdis : ¬ (((a ^^^ b) % 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))
                * 16 ^ (hexLen (kappa B L a).toNat % (2 * L))
              + (a ^^^ b) / 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))) % 2 ^ i = 0 ↔
        (2 : Int) ^ i ∣ 2 * (a : Int) * (topFact (blockInt B L a) : Int)
          - 2 * (b : Int) * (topFact (blockInt B L a) : Int))) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  intro h
  have hfam := collision_family B L a b t j i hL hw hm hr ht hdvd hij h
  have h256 : (256 : Nat) ^ L = 2 ^ (4 * (2 * L)) := by
    rw [Nat.pow_mul, Nat.pow_mul]
  have hxlt : a ^^^ b < 16 ^ (2 * L) := by
    rw [sixteen_pow]
    exact Nat.xor_lt_two_pow (h256 ▸ ha) (h256 ▸ hb)
  have hdv : 2 ^ i ∣ 16 ^ (2 * L) := by
    rw [sixteen_pow]
    exact Nat.pow_dvd_pow 2 (by omega)
  rw [← Nat.mod_mod_of_dvd _ hdv, tiledMask_low_rot L (a ^^^ b) _ hL hxlt hw2] at hfam
  exact hdis hfam

/-! ## 6b. Odd m: half the UniqueVals are even -/

/-- For odd `m`, `u_k = (m+1)c_k + k + 1` is even at every odd `k`, so the product
    of the `t` lowest UniqueVals is divisible by `2^⌈t/2⌉`. -/
theorem loopMul_odd_m (m : Nat) (hm : m % 2 = 1) :
    ∀ t rem, (2 : Int) ^ ((t + 1) / 2) ∣ loopMul m t rem
  | 0, _ => by simp [loopMul]
  | k + 1, rem => by
    simp only [loopMul]
    have ih := loopMul_odd_m m hm k (rem - rem / fact (k + 1) * fact (k + 1))
    rcases Nat.mod_two_eq_zero_or_one k with hk | hk
    · have hu : (2 : Int) ∣
          ((m : Int) + 1) * ((rem / fact (k + 1) : Nat) : Int) + ((k : Int) + 1) + 1 := by
        generalize ((rem / fact (k + 1) : Nat) : Int) = C
        obtain ⟨a, rfl⟩ : ∃ a, m = 2 * a + 1 := ⟨m / 2, by omega⟩
        obtain ⟨b, rfl⟩ : ∃ b, k = 2 * b := ⟨k / 2, by omega⟩
        refine ⟨((a : Int) + 1) * C + b + 1, ?_⟩
        push_cast
        rw [show (2 * (a : Int) + 1 + 1) = 2 * ((a : Int) + 1) by omega, Int.mul_assoc]
        omega
      rw [show (k + 1 + 1) / 2 = (k + 1) / 2 + 1 by omega, Int.pow_succ, Int.mul_comm ((2 : Int) ^ _)]
      exact Int.mul_dvd_mul hu ih
    · rw [show (k + 1 + 1) / 2 = (k + 1) / 2 by omega]
      exact Int.dvd_trans ih (Int.dvd_mul_left _ _)

/-- **Uniform low bits for odd m** (every B).  If `m` is odd and `t < m`, then
    κ mod 2^⌈t/2⌉ is fixed by `m`, `n₀` and `N mod (t+1)!`, for every message. -/
theorem kappa_low_bits_odd_m (B L n0 t : Nat)
    (hm : topFact (blockInt B L n0) % 2 = 1) (ht : t < topFact (blockInt B L n0)) :
    kappa B L n0 % 2 ^ ((t + 1) / 2)
      = (loopAdd (topFact (blockInt B L n0)) t (blockInt B L n0 % fact (t + 1))
          - (2 * n0 * topFact (blockInt B L n0) + 1)) % 2 ^ ((t + 1) / 2) :=
  kappa_low_bits B L n0 t _ ht (loopMul_odd_m _ hm t _)

/-! ## 6c. The digit sub-torus: N is a multiple of 256^(B−L), and N ≡ L + n₀ mod 255

The digits c₁ … c_t of N mod (t+1)! satisfy Σ c_k·k! ≡ 0 mod 2^v whenever 2^v | N,
so they live on a sub-torus of ℤ/2 × ℤ/3 × ⋯.  The first instances: c₁ = 0 and
c₃ = c₂ (so u₃ = u₂ + 1 and 4 | u₁u₂u₃ for every m).  Since 256 ≡ 1 mod 255,
N ≡ L + n₀ mod 255 for every block size, and N mod 24 is fixed by (L + n₀) mod 3. -/

theorem pow_256_mod_255 : ∀ k, 256 ^ k % 255 = 1
  | 0 => rfl
  | k + 1 => by rw [Nat.pow_succ, Nat.mul_mod, pow_256_mod_255 k]

/-- **N ≡ L + n₀ (mod 255)** for every block size. -/
theorem blockInt_mod_255 (B L n0 : Nat) (h0 : L ≠ 0) :
    blockInt B L n0 % 255 = (L + n0) % 255 := by
  unfold blockInt
  simp only [h0, ↓reduceIte]
  rw [Nat.add_mod, Nat.mul_mod, pow_256_mod_255, Nat.mul_mod n0, pow_256_mod_255]
  omega

theorem eight_dvd_pow_256 (k : Nat) : 8 ∣ 256 ^ (k + 1) :=
  ⟨32 * 256 ^ k, by rw [Nat.pow_succ]; omega⟩

theorem blockInt_eight_dvd (B L n0 : Nat) (hL : L < B) : 8 ∣ blockInt B L n0 := by
  obtain ⟨b, rfl⟩ : ∃ b, B = b + 1 := ⟨B - 1, by omega⟩
  unfold blockInt
  apply Nat.dvd_add (Nat.dvd_mul_left_of_dvd (eight_dvd_pow_256 b) L)
  split
  · exact Nat.dvd_mul_right_of_dvd ⟨16, rfl⟩ _
  · obtain ⟨d, hd⟩ : ∃ d, b + 1 - L = d + 1 := ⟨b - L, by omega⟩
    rw [hd]
    exact Nat.dvd_mul_left_of_dvd (eight_dvd_pow_256 d) n0

/-- **N mod 24 = 16·((L + n₀) mod 3) mod 24** for 1 ≤ L < B, every block size. -/
theorem blockInt_mod_24 (B L n0 : Nat) (h0 : L ≠ 0) (hL : L < B) :
    blockInt B L n0 % 24 = 16 * ((L + n0) % 3) % 24 := by
  have h8 := blockInt_eight_dvd B L n0 hL
  have h3 : blockInt B L n0 % 3 = (L + n0) % 3 := by
    rw [← Nat.mod_mod_of_dvd (blockInt B L n0) (show 3 ∣ 255 by decide),
      blockInt_mod_255 B L n0 h0, Nat.mod_mod_of_dvd _ (show 3 ∣ 255 by decide)]
  generalize blockInt B L n0 = N at h8 h3
  omega

theorem four_dvd_of (u1 u2 u3 : Int) (h1 : 2 ∣ u1) (h23 : u3 = u2 + 1) :
    (4 : Int) ∣ u3 * (u2 * (u1 * 1)) := by
  rw [Int.mul_one]
  by_cases h : u2 % 2 = 0
  · have h2 : (2 : Int) ∣ u2 := Int.dvd_of_emod_eq_zero h
    exact Int.dvd_trans (Int.mul_dvd_mul h2 h1) (Int.dvd_mul_left _ _)
  · have h3 : (2 : Int) ∣ u3 := Int.dvd_of_emod_eq_zero (by omega)
    rw [Int.mul_left_comm]
    exact Int.dvd_trans (Int.mul_dvd_mul h3 h1) (Int.dvd_mul_left _ _)

/-- On the sub-torus (8 | r, r < 24): c₁ = 0 and c₃ = c₂, so 4 | u₁u₂u₃ for every m. -/
theorem loopMul_three (m r : Nat) (h8 : 8 ∣ r) (h24 : r < 24) : (4 : Int) ∣ loopMul m 3 r := by
  simp only [loopMul, show fact 3 = 6 from rfl, show fact 2 = 2 from rfl,
    show fact 1 = 1 from rfl, Nat.div_one]
  generalize hq : r / 6 = q
  generalize hp : (r - q * 6) / 2 = p
  have hqp : q = p := by omega
  have hc1 : r - q * 6 - p * 2 = 0 := by omega
  subst hqp
  rw [hc1]
  apply four_dvd_of
  · exact ⟨1, by push_cast; omega⟩
  · push_cast
    omega

/-- **κ mod 4 for every block size** (1 ≤ L < B, m ≥ 4): fixed by m, n₀ and
    (L + n₀) mod 3 through the three lowest digits. -/
theorem kappa_mod_four (B L n0 : Nat) (h0 : L ≠ 0) (hL : L < B)
    (hm : 3 < topFact (blockInt B L n0)) :
    kappa B L n0 % 2 ^ 2
      = (loopAdd (topFact (blockInt B L n0)) 3 (16 * ((L + n0) % 3) % 24)
          - (2 * n0 * topFact (blockInt B L n0) + 1)) % 2 ^ 2 := by
  have h := kappa_low_bits B L n0 3 2 hm (by
    rw [show fact (3 + 1) = 24 from rfl]
    exact loopMul_three _ _
      ((Nat.dvd_mod_iff (show 8 ∣ 24 from ⟨3, rfl⟩)).mpr (blockInt_eight_dvd B L n0 hL))
      (Nat.mod_lt _ (by decide)))
  rw [show fact (3 + 1) = 24 from rfl, blockInt_mod_24 B L n0 h0 hL] at h
  exact h

/-! ## 6d. The sub-torus congruence in general

Write r = N mod (k+1)! = c_k·k! + s with s = r mod k! (the lower digits), and
k! = 2^a·q with q odd.  If 2^(a+e) divides r, then c_k mod 2^e is fixed by s:
two such remainders with the same lower digits have top digits congruent mod 2^e.
When k + 1 = 2^e the digit c_k is therefore a function of the lower digits.  Every
message has 2^(8(B−L)) | N, so its digits obey this whenever a + e ≤ 8(B − L). -/

/-- An odd factor can be cancelled from a power-of-two divisibility. -/
theorem two_pow_dvd_of_mul_odd : ∀ (e : Nat) (y q : Int), q % 2 = 1 →
    (2 : Int) ^ e ∣ y * q → (2 : Int) ^ e ∣ y
  | 0, _, _, _, _ => by simp
  | e + 1, y, q, hq, h => by
    have h2 : (2 : Int) ∣ y := by
      have h2e : (2 : Int) ∣ 2 ^ (e + 1) := ⟨2 ^ e, by rw [Int.pow_succ, Int.mul_comm]⟩
      have hm : (y * q) % 2 = 0 := Int.emod_eq_zero_of_dvd (Int.dvd_trans h2e h)
      rw [Int.mul_emod, hq] at hm
      exact Int.dvd_of_emod_eq_zero (by omega)
    obtain ⟨y', rfl⟩ := h2
    have h' : (2 : Int) * 2 ^ e ∣ 2 * (y' * q) := by
      rw [← Int.mul_assoc, Int.mul_comm 2 (2 ^ e), ← Int.pow_succ]
      exact h
    have ih := two_pow_dvd_of_mul_odd e y' q hq (Int.dvd_of_mul_dvd_mul_left (by decide) h')
    rw [Int.pow_succ, Int.mul_comm (2 ^ e) 2]
    exact Int.mul_dvd_mul_left 2 ih

/-- **Sub-torus rigidity.**  With k! = 2^a·q (q odd), two remainders divisible by
    2^(a+e) that share their lower digits (r mod k!) have top digits r / k!
    congruent mod 2^e. -/
theorem digit_rigid (k a e q r r' : Nat) (hk : fact k = 2 ^ a * q) (hq : q % 2 = 1)
    (hr : 2 ^ (a + e) ∣ r) (hr' : 2 ^ (a + e) ∣ r') (hs : r % fact k = r' % fact k) :
    (2 : Int) ^ e ∣ ((r / fact k : Nat) : Int) - ((r' / fact k : Nat) : Int) := by
  have e1 := Nat.div_add_mod r (fact k)
  have e2 := Nat.div_add_mod r' (fact k)
  rw [hs] at e1
  have hd : (2 : Int) ^ (a + e) ∣ (r : Int) - r' :=
    Int.dvd_sub (by exact_mod_cast hr) (by exact_mod_cast hr')
  generalize r / fact k = c at *
  generalize r' / fact k = c' at *
  generalize r' % fact k = s at *
  generalize fact k = F at *
  subst hk
  have e1' := congrArg (fun z : Nat => (z : Int)) e1
  have e2' := congrArg (fun z : Nat => (z : Int)) e2
  push_cast at e1' e2'
  have hdiff : (r : Int) - r' = ((2 : Int) ^ a) * ((q : Int) * ((c : Int) - c')) := by
    rw [Int.mul_sub, Int.mul_sub, ← Int.mul_assoc, ← Int.mul_assoc]
    omega
  rw [hdiff, Int.pow_add] at hd
  have hpos : (2 : Int) ^ a ≠ 0 := Int.ne_of_gt (Int.pow_pos (by decide))
  have hd' := Int.dvd_of_mul_dvd_mul_left hpos hd
  rw [Int.mul_comm] at hd'
  exact two_pow_dvd_of_mul_odd e _ q (by exact_mod_cast hq) hd'

/-- **Power-of-two digits are determined.**  If k + 1 = 2^e, then a remainder
    r < (k+1)! divisible by 2^(a+e) is fixed by its lower digits r mod k!. -/
theorem digit_determined (k a e q r r' : Nat) (hk : fact k = 2 ^ a * q) (hq : q % 2 = 1)
    (he : k + 1 = 2 ^ e) (hlt : r < fact (k + 1)) (hlt' : r' < fact (k + 1))
    (hr : 2 ^ (a + e) ∣ r) (hr' : 2 ^ (a + e) ∣ r') (hs : r % fact k = r' % fact k) :
    r = r' := by
  have hfk : 0 < fact k := by rw [hk]; exact Nat.mul_pos (Nat.pow_pos (by decide)) (by omega)
  have hc : r / fact k < k + 1 := (Nat.div_lt_iff_lt_mul hfk).mpr hlt
  have hc' : r' / fact k < k + 1 := (Nat.div_lt_iff_lt_mul hfk).mpr hlt'
  obtain ⟨z, hz⟩ := digit_rigid k a e q r r' hk hq hr hr' hs
  have hP : (2 : Int) ^ e = (k : Int) + 1 := by
    have := congrArg (fun x : Nat => (x : Int)) he
    push_cast at this
    omega
  rw [hP] at hz
  have key : ∀ c c' : Nat, c < k + 1 → c' < k + 1 →
      (c : Int) - c' = ((k : Int) + 1) * z → c = c' := by
    intro c c' h1 h2 h3
    rcases Int.lt_trichotomy z 0 with hz0 | hz0 | hz0
    · have : ((k : Int) + 1) * z ≤ ((k : Int) + 1) * (-1) :=
        Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
      omega
    · subst hz0; omega
    · have : ((k : Int) + 1) * 1 ≤ ((k : Int) + 1) * z :=
        Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
      omega
  have hcc : r / fact k = r' / fact k := key _ _ hc hc' hz
  rw [← Nat.div_add_mod r (fact k), ← Nat.div_add_mod r' (fact k), hcc, hs]

/-- Every message's padded integer is a multiple of 2^(8(B−L)). -/
theorem two_pow_dvd_blockInt (B L n0 : Nat) (h0 : L ≠ 0) (hL : L ≤ B) :
    2 ^ (8 * (B - L)) ∣ blockInt B L n0 := by
  unfold blockInt
  simp only [h0, ↓reduceIte]
  have h256 : ∀ x, 256 ^ x = 2 ^ (8 * x) := fun x => by rw [Nat.pow_mul]
  apply Nat.dvd_add
  · rw [h256]
    exact Nat.dvd_mul_left_of_dvd (Nat.pow_dvd_pow 2 (by omega)) L
  · rw [h256]
    exact Nat.dvd_mul_left _ n0

/-- **Sub-torus rigidity for messages** (every B).  For two messages of lengths
    1 ≤ L₁, L₂ ≤ B whose padded integers agree modulo k! (the lower digits), the
    digit c_k agrees modulo 2^e whenever 2^(a+e) divides (k+1)! and
    a + e ≤ 8(B − Lᵢ), with k! = 2^a·q, q odd. -/
theorem message_digit_rigid (B L₁ n₁ L₂ n₂ k a e q : Nat) (h₁ : L₁ ≠ 0) (h₂ : L₂ ≠ 0)
    (hL₁ : L₁ ≤ B) (hL₂ : L₂ ≤ B) (hk : fact k = 2 ^ a * q) (hq : q % 2 = 1)
    (hfact : 2 ^ (a + e) ∣ fact (k + 1))
    (hv₁ : a + e ≤ 8 * (B - L₁)) (hv₂ : a + e ≤ 8 * (B - L₂))
    (hs : blockInt B L₁ n₁ % fact k = blockInt B L₂ n₂ % fact k) :
    (2 : Int) ^ e ∣ ((blockInt B L₁ n₁ % fact (k + 1) / fact k : Nat) : Int)
      - ((blockInt B L₂ n₂ % fact (k + 1) / fact k : Nat) : Int) := by
  have hkk : fact k ∣ fact (k + 1) := fact_dvd_fact (by omega)
  apply digit_rigid k a e q _ _ hk hq
  · exact (Nat.dvd_mod_iff hfact).mpr
      (Nat.dvd_trans (Nat.pow_dvd_pow 2 hv₁) (two_pow_dvd_blockInt B L₁ n₁ h₁ hL₁))
  · exact (Nat.dvd_mod_iff hfact).mpr
      (Nat.dvd_trans (Nat.pow_dvd_pow 2 hv₂) (two_pow_dvd_blockInt B L₂ n₂ h₂ hL₂))
  · rw [Nat.mod_mod_of_dvd _ hkk, Nat.mod_mod_of_dvd _ hkk]
    exact hs

/-- Instance (every B): for messages with L < B, N mod 8! is a function of N mod 7!,
    i.e. the digit c₇ is forced by c₁ … c₆. -/
theorem message_c7_determined (B L₁ n₁ L₂ n₂ : Nat) (h₁ : L₁ ≠ 0) (h₂ : L₂ ≠ 0)
    (hL₁ : L₁ < B) (hL₂ : L₂ < B)
    (hs : blockInt B L₁ n₁ % fact 7 = blockInt B L₂ n₂ % fact 7) :
    blockInt B L₁ n₁ % fact 8 = blockInt B L₂ n₂ % fact 8 := by
  have hkk : fact 7 ∣ fact 8 := fact_dvd_fact (by omega)
  have h8 : 2 ^ 7 ∣ fact 8 := ⟨315, by decide⟩
  apply digit_determined 7 4 3 315 _ _ (by decide) (by decide) (by decide)
    (Nat.mod_lt _ (by decide)) (Nat.mod_lt _ (by decide))
  · exact (Nat.dvd_mod_iff h8).mpr
      (Nat.dvd_trans (Nat.pow_dvd_pow 2 (by omega)) (two_pow_dvd_blockInt B L₁ n₁ h₁ (by omega)))
  · exact (Nat.dvd_mod_iff h8).mpr
      (Nat.dvd_trans (Nat.pow_dvd_pow 2 (by omega)) (two_pow_dvd_blockInt B L₂ n₂ h₂ (by omega)))
  · rw [Nat.mod_mod_of_dvd _ hkk, Nat.mod_mod_of_dvd _ hkk]
    exact hs

/-! ## 6e. Families are message congruences

For two messages of the same length, N_a − N_b = (a − b)·256^(B−L).  Writing
(t+1)! = 2^v·o with o odd, the 2-part divides 256^(B−L) as soon as v ≤ 8(B − L),
so sharing N mod (t+1)! only asks a ≡ b (mod o).  By the sub-torus congruence o
does not grow when t+1 is a power of two (o(7!) = o(8!) = 315), and the family law
holds for every divisor of u₁⋯u_t, not only its 2-part. -/

/-- κ mod d is fixed by m, n₀ and N mod (t+1)! whenever d divides u₁⋯u_t. -/
theorem kappa_low_mod (B L n0 t : Nat) (d : Int)
    (ht : t < topFact (blockInt B L n0))
    (hdvd : d ∣ loopMul (topFact (blockInt B L n0)) t (blockInt B L n0 % fact (t + 1))) :
    kappa B L n0 % d
      = (loopAdd (topFact (blockInt B L n0)) t (blockInt B L n0 % fact (t + 1))
          - (2 * n0 * topFact (blockInt B L n0) + 1)) % d := by
  unfold kappa
  simp only
  obtain ⟨acc', h⟩ := loop_split _ _ t (blockInt B L n0) (n0 : Int) ht
  rw [h, loop_eq]
  obtain ⟨q, hq⟩ := hdvd
  rw [hq, Int.mul_left_comm]
  generalize loopAdd _ _ _ = A
  generalize 2 * (n0 : Int) * _ + 1 = s
  rw [show d * (acc' * q) + A - s = (A - s) + d * (acc' * q) by omega,
    Int.add_mul_emod_self_left]

/-- **Family law, full modulus.**  The family law holds modulo every divisor of
    u₁⋯u_t (odd primes included). -/
theorem kappa_family_dvd (B L a b t : Nat) (d : Int)
    (hm : topFact (blockInt B L b) = topFact (blockInt B L a))
    (hr : blockInt B L b % fact (t + 1) = blockInt B L a % fact (t + 1))
    (ht : t < topFact (blockInt B L a))
    (hdvd : d ∣ loopMul (topFact (blockInt B L a)) t (blockInt B L a % fact (t + 1))) :
    d ∣ (kappa B L a - kappa B L b)
      + (2 * (a : Int) * (topFact (blockInt B L a) : Int)
          - 2 * (b : Int) * (topFact (blockInt B L a) : Int)) := by
  have ha := kappa_low_mod B L a t d ht hdvd
  have hb := kappa_low_mod B L b t d (by rw [hm]; exact ht) (by rw [hm, hr]; exact hdvd)
  rw [hm, hr] at hb
  rw [Int.emod_eq_emod_iff_emod_sub_eq_zero, ← Int.dvd_iff_emod_eq_zero] at ha hb
  obtain ⟨q, hq⟩ := Int.dvd_sub ha hb
  exact ⟨q, by rw [← hq]; omega⟩

theorem coprime_two_of_odd (o : Nat) (ho : o % 2 = 1) : Nat.Coprime 2 o := by
  unfold Nat.Coprime
  rw [Nat.gcd_rec, ho]
  rfl

/-- **Families are congruences.**  Same-length messages with a ≡ b (mod o), o odd,
    share N mod 2^v·o whenever v ≤ 8(B − L). -/
theorem blockInt_congr (B L a b v o : Nat) (h0 : L ≠ 0) (ho : o % 2 = 1)
    (hv : v ≤ 8 * (B - L)) (hab : a % o = b % o) :
    blockInt B L a % (2 ^ v * o) = blockInt B L b % (2 ^ v * o) := by
  have hd : ((blockInt B L a : Nat) : Int) - blockInt B L b
      = ((a : Int) - b) * ((256 ^ (B - L) : Nat) : Int) := by
    unfold blockInt
    simp only [h0, ↓reduceIte]
    generalize 256 ^ (B - L) = Y
    generalize 256 ^ B = X
    push_cast
    rw [Int.sub_mul]
    omega
  have h2 : 2 ^ v ∣ (((a : Int) - b) * ((256 ^ (B - L) : Nat) : Int)).natAbs := by
    rw [Int.natAbs_mul, Int.natAbs_natCast]
    apply Nat.dvd_mul_left_of_dvd
    rw [show (256 : Nat) = 2 ^ 8 from rfl, ← Nat.pow_mul]
    exact Nat.pow_dvd_pow 2 hv
  have hoD : (o : Int) ∣ (a : Int) - b := by
    apply Int.dvd_of_emod_eq_zero
    rw [← Int.emod_eq_emod_iff_emod_sub_eq_zero]
    exact_mod_cast congrArg (fun z : Nat => (z : Int)) hab
  have h3 : o ∣ (((a : Int) - b) * ((256 ^ (B - L) : Nat) : Int)).natAbs := by
    rw [Int.natAbs_mul]
    exact Nat.dvd_mul_right_of_dvd (Int.ofNat_dvd_left.mp hoD) _
  have hF := Nat.Coprime.mul_dvd_of_dvd_of_dvd
    (Nat.Coprime.pow_left v (coprime_two_of_odd o ho)) h2 h3
  rw [← hd] at hF
  have hF' : ((2 ^ v * o : Nat) : Int) ∣ ((blockInt B L a : Nat) : Int) - blockInt B L b :=
    Int.ofNat_dvd_left.mpr hF
  rw [← Int.natCast_inj, Int.natCast_emod, Int.natCast_emod,
    Int.emod_eq_emod_iff_emod_sub_eq_zero]
  exact Int.emod_eq_zero_of_dvd hF'

/-- **Mod-3 family law** (every B).  Same length L < B, same m > 3 and a ≡ b (mod 3)
    give κ(a) − κ(b) ≡ 2m(b − a) (mod 4). -/
theorem family_mod_three (B L a b : Nat) (h0 : L ≠ 0) (hL : L < B)
    (hm : topFact (blockInt B L b) = topFact (blockInt B L a))
    (hm3 : 3 < topFact (blockInt B L a)) (h3 : a % 3 = b % 3) :
    (2 : Int) ^ 2 ∣ (kappa B L a - kappa B L b)
      + (2 * (a : Int) * (topFact (blockInt B L a) : Int)
          - 2 * (b : Int) * (topFact (blockInt B L a) : Int)) := by
  have h24 : fact (3 + 1) = 2 ^ 3 * 3 := rfl
  apply kappa_family B L a b 3 2 hm _ hm3
  · rw [h24]
    exact loopMul_three _ _
      ((Nat.dvd_mod_iff (show 8 ∣ 2 ^ 3 * 3 from ⟨3, rfl⟩)).mpr (blockInt_eight_dvd B L a hL))
      (Nat.mod_lt _ (by decide))
  · rw [h24]
    exact blockInt_congr B L b a 3 3 h0 rfl (by omega) h3.symm

/-- **Odd-m family law via congruence** (every B).  Same length, same odd m > t,
    (t+1)! = 2^v·o with o odd and v ≤ 8(B − L), and a ≡ b (mod o) give
    κ(a) − κ(b) ≡ 2m(b − a) (mod 2^⌈t/2⌉). -/
theorem family_odd_m_congr (B L a b t v o : Nat) (h0 : L ≠ 0)
    (hm : topFact (blockInt B L b) = topFact (blockInt B L a))
    (hodd : topFact (blockInt B L a) % 2 = 1) (ht : t < topFact (blockInt B L a))
    (hF : fact (t + 1) = 2 ^ v * o) (ho : o % 2 = 1) (hv : v ≤ 8 * (B - L))
    (hab : a % o = b % o) :
    (2 : Int) ^ ((t + 1) / 2) ∣ (kappa B L a - kappa B L b)
      + (2 * (a : Int) * (topFact (blockInt B L a) : Int)
          - 2 * (b : Int) * (topFact (blockInt B L a) : Int)) :=
  kappa_family B L a b t _ hm
    (by rw [hF]; exact blockInt_congr B L b a v o h0 ho hv hab.symm) ht
    (loopMul_odd_m _ hodd t _)

/-- Instance: odd m > 7 and a ≡ b (mod 315) share seven digits (c₇ for free), so
    κ(a) − κ(b) ≡ 2m(b − a) (mod 16) for every B > L. -/
theorem family_mod_315 (B L a b : Nat) (h0 : L ≠ 0) (hL : L < B)
    (hm : topFact (blockInt B L b) = topFact (blockInt B L a))
    (hodd : topFact (blockInt B L a) % 2 = 1) (ht : 7 < topFact (blockInt B L a))
    (hab : a % 315 = b % 315) :
    (2 : Int) ^ 4 ∣ (kappa B L a - kappa B L b)
      + (2 * (a : Int) * (topFact (blockInt B L a) : Int)
          - 2 * (b : Int) * (topFact (blockInt B L a) : Int)) :=
  family_odd_m_congr B L a b 7 7 315 h0 hm hodd ht rfl rfl (by omega) hab

/-- **Collision law via congruence.**  For a colliding same-length, same-width,
    same-odd-m pair with a ≡ b (mod o), the low i ≤ ⌈t/2⌉ bits of the tile of a ⊕ b
    vanish exactly when 2^i | 2m(a − b): decided by a, b and m alone. -/
theorem collision_congr_odd_m (B L a b t v o i : Nat) (h0 : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hm : topFact (blockInt B L b) = topFact (blockInt B L a))
    (hodd : topFact (blockInt B L a) % 2 = 1) (ht : t < topFact (blockInt B L a))
    (hF : fact (t + 1) = 2 ^ v * o) (ho : o % 2 = 1) (hv : v ≤ 8 * (B - L))
    (hab : a % o = b % o) (hi : i ≤ (t + 1) / 2)
    (h : XorFinite.digest B (L, a) = XorFinite.digest B (L, b)) :
    tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % 2 ^ i = 0 ↔
      (2 : Int) ^ i ∣ 2 * (a : Int) * (topFact (blockInt B L a) : Int)
          - 2 * (b : Int) * (topFact (blockInt B L a) : Int) :=
  collision_family B L a b t _ i h0 hw hm
    (by rw [hF]; exact blockInt_congr B L b a v o h0 ho hv hab.symm) ht
    (loopMul_odd_m _ hodd t _) hi h

/-! ## 6f. κ is a mixed-radix repunit

With κ' = κ + 2n₀m + 1 the loop is Horner's rule
κ' = 1 + u₁(1 + u₂(1 + ⋯ u_{m−1}(1 + u_m·n₀))), and every u_k ≥ 2.  So in the mixed
radix (u₁, …, u_m) κ' has digits 1, 1, …, 1 with the message n₀ on top:
κ' = n₀·P + Q with 0 ≤ Q < P.  When every c_k = 0, u_k = k + 1, Q is Kurepa's left
factorial and Q/P = 1/u_m + 1/(u_{m−1}u_m) + ⋯ is a tail of e = Σ 1/k!. -/

/-- The all-ones part is smaller than the radix product: Q < P. -/
theorem loopAdd_lt_loopMul (m : Nat) : ∀ n rem, loopAdd m n rem < loopMul m n rem
  | 0, _ => by simp [loopAdd, loopMul]
  | k + 1, rem => by
    simp only [loopAdd, loopMul]
    have ih := loopAdd_lt_loopMul m k (rem - rem / fact (k + 1) * fact (k + 1))
    have hM := loopMul_ge m k (rem - rem / fact (k + 1) * fact (k + 1))
    have hp : (0 : Int) ≤ 2 ^ k := Int.pow_nonneg (by decide)
    have hc : (0 : Int) ≤ ((m : Int) + 1) * ((rem / fact (k + 1) : Nat) : Int) :=
      Int.mul_nonneg (by omega) (by exact_mod_cast Nat.zero_le _)
    generalize loopMul m k _ = M at ih hM ⊢
    generalize loopAdd m k _ = A at ih ⊢
    generalize ((m : Int) + 1) * ((rem / fact (k + 1) : Nat) : Int) = C at hc ⊢
    have h2 : 2 * M ≤ (C + ((k : Int) + 1) + 1) * M :=
      Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
    omega

/-- **Repunit form** (every B, every message).  κ + 2n₀m + 1 = n₀·P + Q with
    0 ≤ Q < P: the message is the top mixed-radix digit of κ + 2n₀m + 1. -/
theorem kappa_repunit (B L n0 : Nat) :
    kappa B L n0 + 2 * n0 * topFact (blockInt B L n0) + 1
        = n0 * loopMul (topFact (blockInt B L n0)) (topFact (blockInt B L n0)) (blockInt B L n0)
          + loopAdd (topFact (blockInt B L n0)) (topFact (blockInt B L n0)) (blockInt B L n0) ∧
      0 ≤ loopAdd (topFact (blockInt B L n0)) (topFact (blockInt B L n0)) (blockInt B L n0) ∧
      loopAdd (topFact (blockInt B L n0)) (topFact (blockInt B L n0)) (blockInt B L n0)
        < loopMul (topFact (blockInt B L n0)) (topFact (blockInt B L n0)) (blockInt B L n0) := by
  refine ⟨?_, loopAdd_nonneg _ _ _, loopAdd_lt_loopMul _ _ _⟩
  unfold kappa
  simp only
  rw [loop_eq]
  omega

/-- The message is recovered from κ, m and P: n₀·P ≤ κ + 2n₀m + 1 < (n₀ + 1)·P. -/
theorem kappa_top_digit (B L n0 : Nat) :
    (n0 : Int) * loopMul (topFact (blockInt B L n0)) (topFact (blockInt B L n0)) (blockInt B L n0)
        ≤ kappa B L n0 + 2 * n0 * topFact (blockInt B L n0) + 1 ∧
      kappa B L n0 + 2 * n0 * topFact (blockInt B L n0) + 1
        < ((n0 : Int) + 1) * loopMul (topFact (blockInt B L n0)) (topFact (blockInt B L n0))
            (blockInt B L n0) := by
  obtain ⟨h, h0, h1⟩ := kappa_repunit B L n0
  rw [h, Int.add_mul, Int.one_mul]
  omega

/-! ## 6g. The digits are a line on a torus (factorial-base expansion)

The digit c_k = (N mod (k+1)!) / k! equals ⌊(k+1)·{N/(k+1)!}⌋: it reads the torus
coordinate x_k = {N/(k+1)!}, and x_k = {(k+2)·x_{k+1}}, so all digits are the
Cantor-series (factorial-base) expansion of the single point N/(m+1)!.  Moving to the
next message moves along a line of slope 2^(8(B−L))/(k+1)!; while the odd part of
(k+1)! is small the digit is periodic in the message.  With all digits zero the
repunit's radices are 2, 3, …, t+1, P = (t+1)! and Q = 1! + 2! + ⋯ + t!: Kurepa's
left factorial. -/

/-- The digit as a torus coordinate: c_k = ⌊(k+1)·(N mod (k+1)!)/(k+1)!⌋. -/
theorem digit_torus (N k : Nat) :
    N % fact (k + 1) / fact k = (k + 1) * (N % fact (k + 1)) / fact (k + 1) := by
  rw [show fact (k + 1) = (k + 1) * fact k from rfl, Nat.mul_div_mul_left _ _ (by omega)]

/-- The solenoid: the residue at level k is the residue at level k + 1, reduced. -/
theorem residue_chain (N k : Nat) :
    N % fact (k + 2) % fact (k + 1) = N % fact (k + 1) :=
  Nat.mod_mod_of_dvd _ (fact_dvd_fact (by omega))

/-- **Periodic regime.**  If (k+1)! = 2^v·o with o odd and v ≤ 8(B − L), the digit c_k
    of a message depends only on the message mod o. -/
theorem message_digit_periodic (B L a b k v o : Nat) (h0 : L ≠ 0)
    (hF : fact (k + 1) = 2 ^ v * o) (ho : o % 2 = 1) (hv : v ≤ 8 * (B - L))
    (hab : a % o = b % o) :
    blockInt B L a % fact (k + 1) / fact k = blockInt B L b % fact (k + 1) / fact k := by
  rw [hF, blockInt_congr B L a b v o h0 ho hv hab]

/-- 1! + 2! + ⋯ + t!. -/
def leftSum : Nat → Nat
  | 0 => 0
  | t + 1 => leftSum t + fact (t + 1)

/-- **All-zero digits give factorials.**  With remainder 0 the radices are 2, …, t+1:
    P = (t+1)! and Q = 1! + ⋯ + t! (Kurepa's left factorial !(t+1) − 1). -/
theorem loop_zero (m : Nat) : ∀ t,
    loopMul m t 0 = (fact (t + 1) : Int) ∧ loopAdd m t 0 = (leftSum t : Int)
  | 0 => by simp [loopMul, loopAdd, leftSum, fact]
  | k + 1 => by
    obtain ⟨h1, h2⟩ := loop_zero m k
    simp only [loopMul, loopAdd, Nat.zero_div, Nat.zero_mul, Nat.sub_self, h1, h2]
    constructor
    · rw [show fact (k + 1 + 1) = (k + 1 + 1) * fact (k + 1) from rfl, Int.natCast_zero,
        Int.mul_zero, Int.zero_add]
      push_cast
      rfl
    · simp only [leftSum]
      push_cast
      omega

/-! ## 6h. Classes of pairs that never collide, for every B

Each class is described by the two messages, m and the phase φ = w mod 2L alone;
κ itself is never computed.  rot_φ(x) = x mod 16^(2L−φ)·16^φ + x / 16^(2L−φ) is the
low period of the tile.
* Parity class: rot_φ(a) and rot_φ(b) have different lowest bits (κ is even).
* Mod-3 class: same m > 3, a ≡ b (mod 3), and the low i ≤ 2 bits of rot_φ(a ⊕ b)
  disagree with 2m(a − b).
* Odd-m congruence class: same odd m, a ≡ b mod the odd part of (t+1)!, and the low
  i ≤ ⌈t/2⌉ bits of rot_φ(a ⊕ b) disagree with 2m(a − b). -/

/-- **Parity class** (every B).  Same length 1 ≤ L < B, same width w ≥ 2L: if the
    lowest bits of rot_φ(a) and rot_φ(b) differ, the digests differ. -/
theorem parity_class_no_collision (B L a b : Nat) (h0 : L ≠ 0) (hL : L < B)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hpar : (a % 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))
                * 16 ^ (hexLen (kappa B L a).toNat % (2 * L))
              + a / 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))) % 2
      ≠ (b % 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))
                * 16 ^ (hexLen (kappa B L a).toNat % (2 * L))
              + b / 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))) % 2) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  intro h
  have hA := digest_low_bit B L a h0 hL
  have hB := digest_low_bit B L b h0 hL
  rw [h, hB, ← hw] at hA
  have h256 : (256 : Nat) ^ L = 16 ^ (2 * L) := by
    rw [show (256 : Nat) = 16 ^ 2 from rfl, ← Nat.pow_mul]
  have hdv : 2 ∣ 16 ^ (2 * L) := by
    rw [sixteen_pow, show 4 * (2 * L) = (4 * (2 * L) - 1) + 1 by omega, Nat.pow_succ]
    exact Nat.dvd_mul_left 2 _
  rw [← Nat.mod_mod_of_dvd (tiledMask L a _) hdv, ← Nat.mod_mod_of_dvd (tiledMask L b _) hdv,
    tiledMask_low_rot L a _ h0 (h256 ▸ ha) hw2, tiledMask_low_rot L b _ h0 (h256 ▸ hb) hw2] at hA
  exact hpar hA.symm

/-- **Mod-3 class** (every B).  Same length 1 ≤ L < B, same width w ≥ 2L, same m > 3,
    a ≡ b (mod 3): if the low i ≤ 2 bits of rot_φ(a ⊕ b) vanish exactly when
    2^i ∤ 2m(a − b) (i.e. the two conditions disagree), the digests differ. -/
theorem mod_three_class_no_collision (B L a b i : Nat) (h0 : L ≠ 0) (hL : L < B)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hm : topFact (blockInt B L b) = topFact (blockInt B L a))
    (hm3 : 3 < topFact (blockInt B L a)) (h3 : a % 3 = b % 3) (hi : i ≤ 2)
    (hdis : ¬ (((a ^^^ b) % 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))
                * 16 ^ (hexLen (kappa B L a).toNat % (2 * L))
              + (a ^^^ b) / 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))) % 2 ^ i = 0 ↔
        (2 : Int) ^ i ∣ 2 * (a : Int) * (topFact (blockInt B L a) : Int)
          - 2 * (b : Int) * (topFact (blockInt B L a) : Int))) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  have h24 : fact (3 + 1) = 2 ^ 3 * 3 := rfl
  apply family_no_collision B L a b 3 2 i h0 ha hb hw hw2 hm _ hm3 _ hi (by omega) hdis
  · rw [h24]
    exact blockInt_congr B L b a 3 3 h0 rfl (by omega) h3.symm
  · rw [h24]
    exact loopMul_three _ _
      ((Nat.dvd_mod_iff (show 8 ∣ 2 ^ 3 * 3 from ⟨3, rfl⟩)).mpr (blockInt_eight_dvd B L a hL))
      (Nat.mod_lt _ (by decide))

/-- **Odd-m congruence class** (every B).  Same length, same width w ≥ 2L, same odd
    m > t, (t+1)! = 2^v·o with o odd and v ≤ 8(B − L), a ≡ b (mod o): if the low
    i ≤ ⌈t/2⌉ bits of rot_φ(a ⊕ b) disagree with 2m(a − b), the digests differ. -/
theorem odd_m_class_no_collision (B L a b t v o i : Nat) (h0 : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hm : topFact (blockInt B L b) = topFact (blockInt B L a))
    (hodd : topFact (blockInt B L a) % 2 = 1) (ht : t < topFact (blockInt B L a))
    (hF : fact (t + 1) = 2 ^ v * o) (ho : o % 2 = 1) (hv : v ≤ 8 * (B - L))
    (hab : a % o = b % o) (hi : i ≤ (t + 1) / 2) (hiL : i ≤ 8 * L)
    (hdis : ¬ (((a ^^^ b) % 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))
                * 16 ^ (hexLen (kappa B L a).toNat % (2 * L))
              + (a ^^^ b) / 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))) % 2 ^ i = 0 ↔
        (2 : Int) ^ i ∣ 2 * (a : Int) * (topFact (blockInt B L a) : Int)
          - 2 * (b : Int) * (topFact (blockInt B L a) : Int))) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) :=
  family_no_collision B L a b t _ i h0 ha hb hw hw2 hm
    (by rw [hF]; exact blockInt_congr B L b a v o h0 ho hv hab.symm) ht
    (loopMul_odd_m _ hodd t _) hi hiL hdis

/-! ## 6i. Parity for full-length messages

The last loop step multiplies by u₁ = (m+1)c₁ + 2, which is even when c₁ = 0 (N even,
which holds for every L < B) or when m is odd.  Full-length messages (L = B) have
c₁ = n₀ mod 2, so κ is even unless m is even and n₀ is odd. -/

/-- The κ loop returns an odd value whenever m is odd. -/
theorem loop_odd_m (m : Nat) (hm : m % 2 = 1) : ∀ n rem (acc : Int), 0 < n →
    kappa.loop m n rem acc % 2 = 1
  | 0, _, _, h => absurd h (by decide)
  | 1, rem, acc, _ => by
    simp only [kappa.loop, fact, Nat.mul_one, Nat.zero_add, Nat.div_one]
    obtain ⟨q, hq⟩ : ∃ q, m + 1 = 2 * q := ⟨(m + 1) / 2, by omega⟩
    have hq' : ((m : Int) + 1) = 2 * (q : Int) := by exact_mod_cast hq
    rw [hq', Int.mul_assoc]
    generalize (q : Int) * (rem : Int) = t
    rw [show 2 * t + ((0 : Nat) + 1 : Int) + 1 = 2 * (t + 1) by omega, Int.mul_left_comm]
    omega
  | k + 2, rem, acc, _ => by
    simp only [kappa.loop]
    exact loop_odd_m m hm (k + 1) _ _ (by omega)

/-- **κ is even** whenever N is even or m is odd (every B, every length). -/
theorem kappa_even_gen (B L n0 : Nat)
    (h : 2 ∣ blockInt B L n0 ∨ topFact (blockInt B L n0) % 2 = 1) : kappa B L n0 % 2 = 0 := by
  unfold kappa
  simp only
  have hodd : kappa.loop (topFact (blockInt B L n0)) (topFact (blockInt B L n0))
      (blockInt B L n0) n0 % 2 = 1 := by
    rcases h with h | h
    · exact loop_odd _ _ _ _ (topFact_pos _) h
    · exact loop_odd_m _ h _ _ _ (topFact_pos _)
  generalize kappa.loop _ _ _ _ = X at hodd ⊢
  rw [Int.mul_assoc]
  generalize (n0 : Int) * _ = s
  omega

/-- **Full-length messages.**  For L = B ≥ 1, κ is even when n₀ is even or m is odd. -/
theorem kappa_even_full (B n0 : Nat) (hB : B ≠ 0)
    (h : n0 % 2 = 0 ∨ topFact (blockInt B B n0) % 2 = 1) : kappa B B n0 % 2 = 0 := by
  apply kappa_even_gen
  rcases h with h | h
  · left
    unfold blockInt
    simp only [hB, ↓reduceIte, Nat.sub_self, Nat.pow_zero, Nat.mul_one]
    obtain ⟨b, rfl⟩ : ∃ b, B = b + 1 := ⟨B - 1, by omega⟩
    exact Nat.dvd_add (Nat.dvd_mul_left_of_dvd (two_dvd_pow_256 b) _) (Nat.dvd_of_mod_eq_zero h)
  · exact Or.inr h

/-- The digest's lowest bit is the tile's lowest bit whenever N is even or m is odd. -/
theorem digest_low_bit_gen (B L n0 : Nat) (h0 : L ≠ 0)
    (h : 2 ∣ blockInt B L n0 ∨ topFact (blockInt B L n0) % 2 = 1) :
    XorFinite.digest B (L, n0) % 2 = tiledMask L n0 (hexLen (kappa B L n0).toNat) % 2 := by
  have he := kappa_even_gen B L n0 h
  have hk : (kappa B L n0).toNat % 2 = 0 := by omega
  simp only [XorFinite.digest, h0, ↓reduceIte]
  rw [show (2 : Nat) = 2 ^ 1 from rfl, Nat.xor_mod_two_pow, ← show (2 : Nat) = 2 ^ 1 from rfl, hk,
    Nat.xor_zero]

/-! ## 6k. Full-length structure (L = B)

For L = B, N = B·256^B + n₀ has no forced 2-power factor: c₁ = n₀ mod 2 and c₃ = c₂
fails (~1/4, as random).  N ≡ B + n₀ (mod 255) still.  When m is even and N ≡ 3 (mod 6)
(i.e. c₂ = 1), u₂ is even and κ is odd — the only odd-κ case.  That is why same-width
low-bit kill drops from ~76% (L ≪ B) to ~54% (L = B, m even): half the messages lose the
forced factors of 2 in u₁u₂u₃. -/

/-- For L = B ≥ 1, N ≡ n₀ (mod 2). -/
theorem blockInt_full_mod_two (B n0 : Nat) (hB : B ≠ 0) :
    blockInt B B n0 % 2 = n0 % 2 := by
  unfold blockInt
  simp only [hB, ↓reduceIte, Nat.sub_self, Nat.pow_zero, Nat.mul_one]
  obtain ⟨b, rfl⟩ : ∃ b, B = b + 1 := ⟨B - 1, by omega⟩
  have hE : (2 : Nat) ∣ (b + 1) * 256 ^ (b + 1) :=
    Nat.dvd_mul_left_of_dvd (two_dvd_pow_256 b) _
  obtain ⟨q, hq⟩ := hE
  rw [hq, Nat.add_mod, Nat.mul_mod_right, Nat.zero_add, Nat.mod_mod]

/-- Digits of remainder 3: c₁ = 1, c₂ = 1.  If m is even then u₂ = m + 4 is even, so
    the 2-step product is even, and the 2-step offset Q₂ = u₁ + 1 is even. -/
theorem loop_two_of_three (m : Nat) (hm : m % 2 = 0) :
    (2 : Int) ∣ loopMul m 2 3 ∧ (2 : Int) ∣ loopAdd m 2 3 := by
  obtain ⟨a, rfl⟩ : ∃ a, m = 2 * a := ⟨m / 2, by omega⟩
  have hdiv : (3 : Nat) / 2 = 1 := by decide
  have hsub : (3 : Nat) - 3 / 2 * 2 = 1 := by decide
  simp only [loopMul, loopAdd, show fact 2 = 2 from rfl, show fact 1 = 1 from rfl,
    hdiv, hsub]
  have ha : ((2 * a : Nat) : Int) = 2 * (a : Int) := by push_cast; rfl
  constructor
  · refine ⟨((a : Int) + 2) * (2 * (a : Int) + 3), ?_⟩
    simp only [ha, Int.mul_one, Int.natCast_one, Int.natCast_zero]
    rw [show (2 * (a : Int) + 1 + (1 + 1) + 1) = 2 * (a + 2) by omega,
      show (2 * (a : Int) + 1 + (0 + 1) + 1) = 2 * a + 3 by omega,
      Int.mul_assoc]
  · refine ⟨(a : Int) + 2, ?_⟩
    simp only [ha, Int.mul_one, Int.natCast_one, Int.natCast_zero]
    omega

private theorem odd_add_one {z : Int} (h : z % 2 = 1) : ¬ (2 : Int) ∣ z := by
  intro ⟨t, ht⟩
  have : z % 2 = 0 := by rw [ht, Int.mul_emod_right]
  omega

private theorem loopMul_three_one (a : Nat) : loopMul (2 * a) 3 1 = 12 * (2 * (a : Int) + 3) := by
  have d3 : (1 : Nat) / 6 = 0 := by decide
  have s3 : (1 : Nat) - 1 / 6 * 6 = 1 := by decide
  have d1 : (1 : Nat) / 1 = 1 := by decide
  have ha : ((2 * a : Nat) : Int) = 2 * (a : Int) := by push_cast; rfl
  simp only [loopMul, show fact 3 = 6 from rfl, show fact 2 = 2 from rfl, show fact 1 = 1 from rfl,
    d3, s3, d1, ha, Int.natCast_one, Int.natCast_zero, Int.mul_one]
  have hu3 : (2 * (a : Int) + 1) * 0 + (((2 : Nat) : Int) + 1) + 1 = 4 := by omega
  have hu2 : (2 * (a : Int) + 1) * 0 + (1 + 1) + 1 = 3 := by omega
  have hu1 : (2 * (a : Int) + 1) + (0 + 1) + 1 = 2 * (a : Int) + 3 := by omega
  rw [hu3, hu2, hu1]; omega

private theorem loopAdd_three_one (a : Nat) : loopAdd (2 * a) 3 1 = 4 * (2 * (a : Int) + 3) + 1 := by
  have d3 : (1 : Nat) / 6 = 0 := by decide
  have s3 : (1 : Nat) - 1 / 6 * 6 = 1 := by decide
  have d1 : (1 : Nat) / 1 = 1 := by decide
  have ha : ((2 * a : Nat) : Int) = 2 * (a : Int) := by push_cast; rfl
  simp only [loopAdd, loopMul, show fact 3 = 6 from rfl, show fact 2 = 2 from rfl,
    show fact 1 = 1 from rfl, d3, s3, d1, ha, Int.natCast_one, Int.natCast_zero, Int.mul_one]
  have hu2 : (2 * (a : Int) + 1) * 0 + (1 + 1) + 1 = 3 := by omega
  have hu1 : (2 * (a : Int) + 1) + (0 + 1) + 1 = 2 * (a : Int) + 3 := by omega
  rw [hu2, hu1]; omega

private theorem loop_three_one (a : Nat) :
    (2 : Int) ∣ loopMul (2 * a) 3 1 ∧ ¬ (2 : Int) ∣ loopAdd (2 * a) 3 1 := by
  rw [loopMul_three_one, loopAdd_three_one]; constructor
  · exact ⟨6 * (2 * (a : Int) + 3), by omega⟩
  · exact odd_add_one (by omega)

private theorem loopMul_three_five (a : Nat) :
    loopMul (2 * a) 3 5 = 4 * ((4 * (a : Int) + 5) * (2 * (a : Int) + 3)) := by
  have d3 : (5 : Nat) / 6 = 0 := by decide
  have s3 : (5 : Nat) - 5 / 6 * 6 = 5 := by decide
  have d2 : (5 : Nat) / 2 = 2 := by decide
  have s2 : (5 : Nat) - 5 / 2 * 2 = 1 := by decide
  have d1 : (1 : Nat) / 1 = 1 := by decide
  have ha : ((2 * a : Nat) : Int) = 2 * (a : Int) := by push_cast; rfl
  simp only [loopMul, show fact 3 = 6 from rfl, show fact 2 = 2 from rfl, show fact 1 = 1 from rfl,
    d3, s3, d2, s2, d1, ha, Int.natCast_one, Int.natCast_zero, Int.mul_one]
  have hu3 : (2 * (a : Int) + 1) * 0 + (((2 : Nat) : Int) + 1) + 1 = 4 := by omega
  have hu2 : (2 * (a : Int) + 1) * ((2 : Nat) : Int) + (1 + 1) + 1 = 4 * (a : Int) + 5 := by
    omega
  have hu1 : (2 * (a : Int) + 1) + (0 + 1) + 1 = 2 * (a : Int) + 3 := by omega
  rw [hu3, hu2, hu1]

private theorem loopAdd_three_five (a : Nat) :
    loopAdd (2 * a) 3 5 =
      (4 * (a : Int) + 5) * (2 * (a : Int) + 3) + (2 * (a : Int) + 3 + (1 + 0)) := by
  have d3 : (5 : Nat) / 6 = 0 := by decide
  have s3 : (5 : Nat) - 5 / 6 * 6 = 5 := by decide
  have d2 : (5 : Nat) / 2 = 2 := by decide
  have s2 : (5 : Nat) - 5 / 2 * 2 = 1 := by decide
  have d1 : (1 : Nat) / 1 = 1 := by decide
  have ha : ((2 * a : Nat) : Int) = 2 * (a : Int) := by push_cast; rfl
  simp only [loopAdd, loopMul, show fact 3 = 6 from rfl, show fact 2 = 2 from rfl,
    show fact 1 = 1 from rfl, d3, s3, d2, s2, d1, ha, Int.natCast_one, Int.natCast_zero, Int.mul_one]
  have hu2 : (2 * (a : Int) + 1) * ((2 : Nat) : Int) + (1 + 1) + 1 = 4 * (a : Int) + 5 := by
    omega
  have hu1 : (2 * (a : Int) + 1) + (0 + 1) + 1 = 2 * (a : Int) + 3 := by omega
  rw [hu2, hu1]

private theorem loopAdd_three_five_odd (a : Nat) : loopAdd (2 * a) 3 5 % 2 = 1 := by
  rw [loopAdd_three_five, Int.add_emod, Int.mul_emod]
  have h1 : (4 * (a : Int) + 5) % 2 = 1 := by omega
  have h2 : (2 * (a : Int) + 3) % 2 = 1 := by omega
  simp only [h1, h2, Int.reduceAdd]
  have h3 : (2 * (a : Int) + 3 + 1) % 2 = 0 := by omega
  simp [h3]

private theorem loop_three_five (a : Nat) :
    (2 : Int) ∣ loopMul (2 * a) 3 5 ∧ ¬ (2 : Int) ∣ loopAdd (2 * a) 3 5 :=
  ⟨⟨2 * ((4 * (a : Int) + 5) * (2 * (a : Int) + 3)), by rw [loopMul_three_five]; omega⟩,
    odd_add_one (loopAdd_three_five_odd a)⟩

private theorem loopMul_three_thirteen (a : Nat) :
    loopMul (2 * a) 3 13 = (4 * (a : Int) + 6) * (3 * (2 * (a : Int) + 3)) := by
  have d3 : (13 : Nat) / 6 = 2 := by decide
  have s3 : (13 : Nat) - 13 / 6 * 6 = 1 := by decide
  have d2 : (1 : Nat) / 2 = 0 := by decide
  have s2 : (1 : Nat) - 1 / 2 * 2 = 1 := by decide
  have d1 : (1 : Nat) / 1 = 1 := by decide
  have ha : ((2 * a : Nat) : Int) = 2 * (a : Int) := by push_cast; rfl
  simp only [loopMul, show fact 3 = 6 from rfl, show fact 2 = 2 from rfl, show fact 1 = 1 from rfl,
    d3, s3, d2, s2, d1, ha, Int.natCast_one, Int.natCast_zero, Int.mul_one]
  have hu3 : (2 * (a : Int) + 1) * ((2 : Nat) : Int) + (((2 : Nat) : Int) + 1) + 1
      = 4 * (a : Int) + 6 := by omega
  have hu2 : (2 * (a : Int) + 1) * 0 + (1 + 1) + 1 = 3 := by omega
  have hu1 : (2 * (a : Int) + 1) + (0 + 1) + 1 = 2 * (a : Int) + 3 := by omega
  rw [hu3, hu2, hu1]

private theorem loopAdd_three_thirteen (a : Nat) : loopAdd (2 * a) 3 13 = 4 * (2 * (a : Int) + 3) + 1 := by
  have d3 : (13 : Nat) / 6 = 2 := by decide
  have s3 : (13 : Nat) - 13 / 6 * 6 = 1 := by decide
  have d2 : (1 : Nat) / 2 = 0 := by decide
  have s2 : (1 : Nat) - 1 / 2 * 2 = 1 := by decide
  have d1 : (1 : Nat) / 1 = 1 := by decide
  have ha : ((2 * a : Nat) : Int) = 2 * (a : Int) := by push_cast; rfl
  simp only [loopAdd, loopMul, show fact 3 = 6 from rfl, show fact 2 = 2 from rfl,
    show fact 1 = 1 from rfl, d3, s3, d2, s2, d1, ha, Int.natCast_one, Int.natCast_zero, Int.mul_one]
  have hu2 : (2 * (a : Int) + 1) * 0 + (1 + 1) + 1 = 3 := by omega
  have hu1 : (2 * (a : Int) + 1) + (0 + 1) + 1 = 2 * (a : Int) + 3 := by omega
  rw [hu2, hu1]; omega

private theorem loop_three_thirteen (a : Nat) :
    (2 : Int) ∣ loopMul (2 * a) 3 13 ∧ ¬ (2 : Int) ∣ loopAdd (2 * a) 3 13 := by
  constructor
  · have h : (4 * (a : Int) + 6) = 2 * (2 * (a : Int) + 3) := by omega
    refine ⟨(2 * (a : Int) + 3) * (3 * (2 * (a : Int) + 3)), ?_⟩
    rw [loopMul_three_thirteen, h, Int.mul_assoc]
  · exact odd_add_one (by rw [loopAdd_three_thirteen]; omega)

private theorem loopMul_three_seventeen (a : Nat) :
    loopMul (2 * a) 3 17 =
      (4 * (a : Int) + 6) * ((4 * (a : Int) + 5) * (2 * (a : Int) + 3)) := by
  have d3 : (17 : Nat) / 6 = 2 := by decide
  have s3 : (17 : Nat) - 17 / 6 * 6 = 5 := by decide
  have d2 : (5 : Nat) / 2 = 2 := by decide
  have s2 : (5 : Nat) - 5 / 2 * 2 = 1 := by decide
  have d1 : (1 : Nat) / 1 = 1 := by decide
  have ha : ((2 * a : Nat) : Int) = 2 * (a : Int) := by push_cast; rfl
  simp only [loopMul, show fact 3 = 6 from rfl, show fact 2 = 2 from rfl, show fact 1 = 1 from rfl,
    d3, s3, d2, s2, d1, ha, Int.natCast_one, Int.natCast_zero, Int.mul_one]
  have hu3 : (2 * (a : Int) + 1) * ((2 : Nat) : Int) + (((2 : Nat) : Int) + 1) + 1
      = 4 * (a : Int) + 6 := by omega
  have hu2 : (2 * (a : Int) + 1) * ((2 : Nat) : Int) + (1 + 1) + 1 = 4 * (a : Int) + 5 := by
    omega
  have hu1 : (2 * (a : Int) + 1) + (0 + 1) + 1 = 2 * (a : Int) + 3 := by omega
  rw [hu3, hu2, hu1]

private theorem loopAdd_three_seventeen (a : Nat) :
    loopAdd (2 * a) 3 17 =
      (4 * (a : Int) + 5) * (2 * (a : Int) + 3) + (2 * (a : Int) + 3 + (1 + 0)) := by
  have d3 : (17 : Nat) / 6 = 2 := by decide
  have s3 : (17 : Nat) - 17 / 6 * 6 = 5 := by decide
  have d2 : (5 : Nat) / 2 = 2 := by decide
  have s2 : (5 : Nat) - 5 / 2 * 2 = 1 := by decide
  have d1 : (1 : Nat) / 1 = 1 := by decide
  have ha : ((2 * a : Nat) : Int) = 2 * (a : Int) := by push_cast; rfl
  simp only [loopAdd, loopMul, show fact 3 = 6 from rfl, show fact 2 = 2 from rfl,
    show fact 1 = 1 from rfl, d3, s3, d2, s2, d1, ha, Int.natCast_one, Int.natCast_zero, Int.mul_one]
  have hu2 : (2 * (a : Int) + 1) * ((2 : Nat) : Int) + (1 + 1) + 1 = 4 * (a : Int) + 5 := by
    omega
  have hu1 : (2 * (a : Int) + 1) + (0 + 1) + 1 = 2 * (a : Int) + 3 := by omega
  rw [hu2, hu1]

private theorem loopAdd_three_seventeen_odd (a : Nat) : loopAdd (2 * a) 3 17 % 2 = 1 := by
  rw [loopAdd_three_seventeen, Int.add_emod, Int.mul_emod]
  have h1 : (4 * (a : Int) + 5) % 2 = 1 := by omega
  have h2 : (2 * (a : Int) + 3) % 2 = 1 := by omega
  simp only [h1, h2, Int.reduceAdd]
  have h3 : (2 * (a : Int) + 3 + 1) % 2 = 0 := by omega
  simp [h3]

private theorem loop_three_seventeen (a : Nat) :
    (2 : Int) ∣ loopMul (2 * a) 3 17 ∧ ¬ (2 : Int) ∣ loopAdd (2 * a) 3 17 :=
  ⟨by
      have h : (4 * (a : Int) + 6) = 2 * (2 * (a : Int) + 3) := by omega
      refine ⟨(2 * (a : Int) + 3) * ((4 * (a : Int) + 5) * (2 * (a : Int) + 3)), ?_⟩
      rw [loopMul_three_seventeen, h, Int.mul_assoc],
    odd_add_one (loopAdd_three_seventeen_odd a)⟩

/-- Digits rem=1,5,13,17 (N≡1 or 5 mod 12): P3 even, Q3 odd when m even. -/
theorem loop_three_of_one (m : Nat) (hm : m % 2 = 0) :
    (2 : Int) ∣ loopMul m 3 1 ∧ ¬ (2 : Int) ∣ loopAdd m 3 1 := by
  obtain ⟨a, rfl⟩ : ∃ a, m = 2 * a := ⟨m / 2, by omega⟩
  exact loop_three_one a

theorem loop_three_of_five (m : Nat) (hm : m % 2 = 0) :
    (2 : Int) ∣ loopMul m 3 5 ∧ ¬ (2 : Int) ∣ loopAdd m 3 5 := by
  obtain ⟨a, rfl⟩ : ∃ a, m = 2 * a := ⟨m / 2, by omega⟩
  exact loop_three_five a

theorem loop_three_of_thirteen (m : Nat) (hm : m % 2 = 0) :
    (2 : Int) ∣ loopMul m 3 13 ∧ ¬ (2 : Int) ∣ loopAdd m 3 13 := by
  obtain ⟨a, rfl⟩ : ∃ a, m = 2 * a := ⟨m / 2, by omega⟩
  exact loop_three_thirteen a

theorem loop_three_of_seventeen (m : Nat) (hm : m % 2 = 0) :
    (2 : Int) ∣ loopMul m 3 17 ∧ ¬ (2 : Int) ∣ loopAdd m 3 17 := by
  obtain ⟨a, rfl⟩ : ∃ a, m = 2 * a := ⟨m / 2, by omega⟩
  exact loop_three_seventeen a

/-- **Even κ from N mod 12.**  m even and N ≡ 1 or 5 (mod 12) ⇒ κ even. -/
theorem kappa_even_of_N_mod_twelve (B L n0 : Nat)
    (hm : topFact (blockInt B L n0) % 2 = 0)
    (hN : blockInt B L n0 % 12 = 1 ∨ blockInt B L n0 % 12 = 5)
    (hm2 : 3 ≤ topFact (blockInt B L n0)) :
    kappa B L n0 % 2 = 0 := by
  unfold kappa
  simp only
  have ⟨acc', hsplit⟩ :=
    loop_split (topFact (blockInt B L n0)) (topFact (blockInt B L n0)) 3
      (blockInt B L n0) (n0 : Int) (by omega)
  have h24 : blockInt B L n0 % fact (3 + 1) = blockInt B L n0 % 24 := by
    rw [show fact 4 = 24 from rfl]
  have hrem : blockInt B L n0 % 24 = 1 ∨ blockInt B L n0 % 24 = 5
      ∨ blockInt B L n0 % 24 = 13 ∨ blockInt B L n0 % 24 = 17 := by
    have h12 := Nat.mod_mod_of_dvd (blockInt B L n0) (show 12 ∣ 24 by decide)
    rcases hN with hN | hN
    · have : blockInt B L n0 % 24 % 12 = 1 := by rw [h12, hN]
      have hlt : blockInt B L n0 % 24 < 24 := Nat.mod_lt _ (by decide)
      omega
    · have : blockInt B L n0 % 24 % 12 = 5 := by rw [h12, hN]
      have hlt : blockInt B L n0 % 24 < 24 := Nat.mod_lt _ (by decide)
      omega
  rw [hsplit, loop_eq, h24]
  have hpQ : (2 : Int) ∣ loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24)
      ∧ ¬ (2 : Int) ∣ loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) := by
    rcases hrem with h | h | h | h
    · rw [h]; exact loop_three_of_one _ hm
    · rw [h]; exact loop_three_of_five _ hm
    · rw [h]; exact loop_three_of_thirteen _ hm
    · rw [h]; exact loop_three_of_seventeen _ hm
  obtain ⟨⟨p, hp⟩, hq⟩ := hpQ
  have hQ : loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) % 2 = 1 := by
    by_cases h' : loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) % 2 = 0
    · exact absurd (Int.dvd_of_emod_eq_zero h') hq
    · have : loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) % 2 = 0
        ∨ loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) % 2 = 1 := by omega
      omega
  generalize hQeq :
    loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) = Q at hQ
  have hQform : Q = 2 * (Q / 2) + 1 := by
    have := Int.emod_def Q 2
    omega
  have hmul : acc' * (2 * p) = 2 * (acc' * p) := by
    rw [← Int.mul_assoc, Int.mul_comm acc' 2, Int.mul_assoc]
  have hm : (2 : Int) * (n0 : Int) * (topFact (blockInt B L n0) : Int)
      = 2 * ((n0 : Int) * (topFact (blockInt B L n0) : Int)) := by
    rw [Int.mul_assoc]
  rw [hp, hQform, hmul, hm]
  rw [show 2 * (acc' * p) + (2 * (Q / 2) + 1)
          - (2 * ((n0 : Int) * (topFact (blockInt B L n0) : Int)) + 1)
        = 2 * (acc' * p + Q / 2 - (n0 : Int) * (topFact (blockInt B L n0) : Int)) by omega]
  exact Int.mul_emod_right 2 _


/-! ## 6n. The 2-adic ladder (κ mod 4 from N mod 24)

When m is even, Q₃ depends only on N%6.  For pure residues
({0..5,8,12,14,15,16,20}) one has 4 | P₃ (u₃=4 when rem<6; two even UniqueVals
otherwise), so with 2 n₀ m also divisible by 4, κ ≡ Q₃ − 1 (mod 4): the first
rung above the leading-odd parity law.
-/

theorem loop_three_PQ (m rem : Nat) :
    loopMul m 3 rem =
      uVal m rem 2 * (uVal m (rem % fact 3) 1 * uVal m (rem % fact 3 % fact 2) 0) ∧
    loopAdd m 3 rem =
      uVal m (rem % fact 3) 1 * uVal m (rem % fact 3 % fact 2) 0
        + (uVal m (rem % fact 3 % fact 2) 0 + 1) := by
  have h1 := loopMul_succ m rem 2
  have h2 := loopMul_succ m (rem % fact 3) 1
  have a1 := loopAdd_succ m rem 2
  have a2 := loopAdd_succ m (rem % fact 3) 1
  constructor
  · calc loopMul m 3 rem
      = uVal m rem 2 * loopMul m 2 (rem % fact 3) := h1
    _ = uVal m rem 2 * (uVal m (rem % fact 3) 1 *
          loopMul m 1 (rem % fact 3 % fact 2)) := by rw [h2]
    _ = uVal m rem 2 * (uVal m (rem % fact 3) 1 *
          uVal m (rem % fact 3 % fact 2) 0) := by
        have : loopMul m 1 (rem % fact 3 % fact 2)
            = uVal m (rem % fact 3 % fact 2) 0 := by
          simp only [loopMul, uVal, show fact 1 = 1 from rfl, Nat.div_one, Nat.mul_one]
          omega
        rw [this]
  · calc loopAdd m 3 rem
      = loopMul m 2 (rem % fact 3) + loopAdd m 2 (rem % fact 3) := a1
    _ = uVal m (rem % fact 3) 1 * loopMul m 1 (rem % fact 3 % fact 2)
          + (loopMul m 1 (rem % fact 3 % fact 2) + loopAdd m 1 (rem % fact 3 % fact 2)) := by
        rw [h2, a2]
    _ = uVal m (rem % fact 3) 1 * uVal m (rem % fact 3 % fact 2) 0
          + (uVal m (rem % fact 3 % fact 2) 0 + 1) := by
        have hM : loopMul m 1 (rem % fact 3 % fact 2)
            = uVal m (rem % fact 3 % fact 2) 0 := by
          simp only [loopMul, uVal, show fact 1 = 1 from rfl, Nat.div_one, Nat.mul_one]
          omega
        have hA : loopAdd m 1 (rem % fact 3 % fact 2) = 1 := by
          simp only [loopAdd, loopMul, show fact 1 = 1 from rfl, Nat.div_one]
          omega
        rw [hM, hA]

theorem fact3 : fact 3 = 6 := rfl

theorem uVal_two_of_lt_six (m rem : Nat) (h : rem < 6) :
    uVal m rem 2 = 4 := by
  have : rem / fact 3 = 0 := by rw [fact3]; exact Nat.div_eq_of_lt h
  simp only [uVal, this]; omega

theorem loopMul_four_dvd_lt_six (m rem : Nat) (h : rem < 6) :
    (4 : Int) ∣ loopMul m 3 rem := by
  obtain ⟨hP, _⟩ := loop_three_PQ m rem
  rw [hP, uVal_two_of_lt_six m rem h]
  exact ⟨_, rfl⟩

private theorem ha_cast (a : Nat) : ((2 * a : Nat) : Int) = 2 * (a : Int) := by
  push_cast; rfl

theorem loopAdd_mod4_zero (a : Nat) : loopAdd (2 * a) 3 0 % 4 = 1 := by
  obtain ⟨_, hQ⟩ := loop_three_PQ (2 * a) 0
  rw [hQ, show (0 : Nat) % fact 3 = 0 from rfl, show (0 : Nat) % fact 2 = 0 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl,
    Nat.div_one, Nat.zero_div, ha_cast a]
  omega

theorem loopAdd_mod4_one (a : Nat) : loopAdd (2 * a) 3 1 % 4 = 1 := by
  obtain ⟨_, hQ⟩ := loop_three_PQ (2 * a) 1
  rw [hQ, show (1 : Nat) % fact 3 = 1 from rfl, show (1 : Nat) % fact 2 = 1 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, Nat.div_one,
    show (1 : Nat) / 2 = 0 from rfl, ha_cast a]
  omega

theorem loopAdd_mod4_two (a : Nat) : loopAdd (2 * a) 3 2 % 4 = 3 := by
  obtain ⟨_, hQ⟩ := loop_three_PQ (2 * a) 2
  rw [hQ, show (2 : Nat) % fact 3 = 2 from rfl, show (2 : Nat) % fact 2 = 0 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, Nat.div_one,
    show (2 : Nat) / 2 = 1 from rfl, ha_cast a]
  omega

theorem loopAdd_mod4_three (a : Nat) : loopAdd (2 * a) 3 3 % 4 = 0 := by
  obtain ⟨_, hQ⟩ := loop_three_PQ (2 * a) 3
  rw [hQ, show (3 : Nat) % fact 3 = 3 from rfl, show (3 : Nat) % fact 2 = 1 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, Nat.div_one,
    show (3 : Nat) / 2 = 1 from rfl, ha_cast a]
  push_cast
  have hx : (2 * (a : Int) + 1) * 1 + 1 + 1 = 2 * (a : Int) + 3 := by omega
  have hy : (2 * (a : Int) + 1) * 1 + 2 + 1 = 2 * (a : Int) + 4 := by omega
  rw [hx, hy]
  have ht : 2 * (a : Int) + 3 + 1 = 2 * (a : Int) + 4 := by omega
  rw [ht]
  have hform : (2 * (a : Int) + 4) * (2 * (a : Int) + 3) + (2 * (a : Int) + 4)
      = (2 * (a : Int) + 4) * ((2 * (a : Int) + 3) + 1) := by
    have h := (Int.mul_add (2 * (a : Int) + 4) (2 * (a : Int) + 3) 1).symm
    rwa [Int.mul_one] at h
  rw [hform, ht]
  have h4 : 2 * (a : Int) + 4 = 2 * ((a : Int) + 2) := by omega
  rw [h4]
  have hsq : (2 * ((a : Int) + 2)) * (2 * ((a : Int) + 2))
      = 4 * (((a : Int) + 2) * ((a : Int) + 2)) := by
    rw [Int.mul_assoc, Int.mul_left_comm ((a : Int) + 2) (2 : Int),
      ← Int.mul_assoc (2 : Int) 2, show (2 : Int) * 2 = 4 from rfl]
  rw [hsq]
  exact Int.mul_emod_right 4 _

theorem loopAdd_mod4_four (a : Nat) : loopAdd (2 * a) 3 4 % 4 = 1 := by
  obtain ⟨_, hQ⟩ := loop_three_PQ (2 * a) 4
  rw [hQ, show (4 : Nat) % fact 3 = 4 from rfl, show (4 : Nat) % fact 2 = 0 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, Nat.div_one,
    show (4 : Nat) / 2 = 2 from rfl, ha_cast a]
  omega

theorem loopAdd_mod4_five (a : Nat) : loopAdd (2 * a) 3 5 % 4 = 3 := by
  obtain ⟨_, hQ⟩ := loop_three_PQ (2 * a) 5
  rw [hQ, show (5 : Nat) % fact 3 = 5 from rfl, show (5 : Nat) % fact 2 = 1 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, Nat.div_one,
    show (5 : Nat) / 2 = 2 from rfl, ha_cast a]
  push_cast
  have hu2 : (2 * (a : Int) + 1) * 2 + 2 + 1 = 4 * (a : Int) + 5 := by omega
  have hu1 : (2 * (a : Int) + 1) * 1 + 1 + 1 = 2 * (a : Int) + 3 := by omega
  rw [hu2, hu1]
  have ht : 2 * (a : Int) + 3 + 1 = 2 * (a : Int) + 4 := by omega
  rw [ht]
  have h45 : 4 * (a : Int) + 5 = 4 * ((a : Int) + 1) + 1 := by omega
  rw [h45, Int.add_mul, Int.one_mul, Int.add_assoc]
  have hsum : 2 * (a : Int) + 3 + (2 * (a : Int) + 4) = 4 * ((a : Int) + 1) + 3 := by omega
  rw [hsum]
  have hE : 4 * ((a : Int) + 1) * (2 * (a : Int) + 3) + (4 * ((a : Int) + 1) + 3)
      = 4 * (((a : Int) + 1) * (2 * (a : Int) + 3) + ((a : Int) + 1)) + 3 := by
    have h1 : 4 * ((a : Int) + 1) * (2 * (a : Int) + 3)
        = 4 * (((a : Int) + 1) * (2 * (a : Int) + 3)) := by rw [Int.mul_assoc]
    rw [h1]
    have h2 :=
      (Int.mul_add (4 : Int) (((a : Int) + 1) * (2 * (a : Int) + 3)) ((a : Int) + 1)).symm
    have h3 := (Int.add_assoc
      (4 * (((a : Int) + 1) * (2 * (a : Int) + 3))) (4 * ((a : Int) + 1)) 3).symm
    rw [h3, h2]
  rw [hE]
  exact (Int.mul_add_emod_self_left 4 _ 3).trans (by decide)

/-- Q₃ depends only on rem mod 6 (= 3!). -/
theorem loopAdd_three_of_mod6 (m rem : Nat) :
    loopAdd m 3 rem = loopAdd m 3 (rem % 6) := by
  obtain ⟨_, h1⟩ := loop_three_PQ m rem
  obtain ⟨_, h2⟩ := loop_three_PQ m (rem % 6)
  have hr : rem % fact 3 = rem % 6 := by rw [fact3]
  have hlt : rem % 6 < 6 := Nat.mod_lt rem (by decide : 0 < 6)
  have hr' : (rem % 6) % fact 3 = rem % 6 := by
    rw [fact3]; exact Nat.mod_eq_of_lt hlt
  rw [h1, h2, hr, hr']

/-- Two even UniqueVal factors => 4 | P3. -/
private theorem four_dvd_of_two_evens (x y z y' z' : Int)
    (hy : y = 2 * y') (hz : z = 2 * z') :
    (4 : Int) ∣ x * (y * z) := by
  refine ⟨x * (y' * z'), ?_⟩
  rw [hy, hz]
  calc x * ((2 * y') * (2 * z'))
      = x * (2 * (y' * (2 * z'))) := by rw [Int.mul_assoc]
    _ = x * (2 * (2 * (y' * z'))) := by rw [Int.mul_left_comm y' 2 z']
    _ = x * ((2 * 2) * (y' * z')) := by rw [← Int.mul_assoc 2 2 (y' * z')]
    _ = x * (4 * (y' * z')) := by rfl
    _ = 4 * (x * (y' * z')) := by rw [Int.mul_left_comm x 4 (y' * z')]

/-- rem ≡ 2 (mod 6): u0 = 2, u1 = 2(a+2). -/
theorem loopMul_four_dvd_eight (a : Nat) : (4 : Int) ∣ loopMul (2 * a) 3 8 := by
  obtain ⟨hP, _⟩ := loop_three_PQ (2 * a) 8
  rw [hP, show (8 : Nat) % fact 3 = 2 from rfl, show (2 : Nat) % fact 2 = 0 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, show fact 3 = 6 from rfl,
    Nat.div_one, show (8 : Nat) / 6 = 1 from rfl, ha_cast a]
  push_cast
  have hu1 : (2 * (a : Int) + 1) * 1 + 2 + 1 = 2 * ((a : Int) + 2) := by omega
  have hu0 : (2 * (a : Int) + 1) * 0 + 1 + 1 = 2 * (1 : Int) := by omega
  exact four_dvd_of_two_evens _ _ _ _ _ hu1 hu0

theorem loopMul_four_dvd_fourteen (a : Nat) : (4 : Int) ∣ loopMul (2 * a) 3 14 := by
  obtain ⟨hP, _⟩ := loop_three_PQ (2 * a) 14
  rw [hP, show (14 : Nat) % fact 3 = 2 from rfl, show (2 : Nat) % fact 2 = 0 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, show fact 3 = 6 from rfl,
    Nat.div_one, show (14 : Nat) / 6 = 2 from rfl, ha_cast a]
  push_cast
  have hu1 : (2 * (a : Int) + 1) * 1 + 2 + 1 = 2 * ((a : Int) + 2) := by omega
  have hu0 : (2 * (a : Int) + 1) * 0 + 1 + 1 = 2 * (1 : Int) := by omega
  exact four_dvd_of_two_evens _ _ _ _ _ hu1 hu0

theorem loopMul_four_dvd_twenty (a : Nat) : (4 : Int) ∣ loopMul (2 * a) 3 20 := by
  obtain ⟨hP, _⟩ := loop_three_PQ (2 * a) 20
  rw [hP, show (20 : Nat) % fact 3 = 2 from rfl, show (2 : Nat) % fact 2 = 0 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, show fact 3 = 6 from rfl,
    Nat.div_one, show (20 : Nat) / 6 = 3 from rfl, ha_cast a]
  push_cast
  have hu1 : (2 * (a : Int) + 1) * 1 + 2 + 1 = 2 * ((a : Int) + 2) := by omega
  have hu0 : (2 * (a : Int) + 1) * 0 + 1 + 1 = 2 * (1 : Int) := by omega
  exact four_dvd_of_two_evens _ _ _ _ _ hu1 hu0

/-- rem ≡ 0 (mod 6), rem ≥ 6: u0 = 2, u2 even. -/
theorem loopMul_four_dvd_twelve (a : Nat) : (4 : Int) ∣ loopMul (2 * a) 3 12 := by
  obtain ⟨hP, _⟩ := loop_three_PQ (2 * a) 12
  rw [hP, show (12 : Nat) % fact 3 = 0 from rfl, show (0 : Nat) % fact 2 = 0 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, show fact 3 = 6 from rfl,
    Nat.div_one, Nat.zero_div, show (12 : Nat) / 6 = 2 from rfl, ha_cast a]
  push_cast
  have hu2 : (2 * (a : Int) + 1) * 2 + 3 + 1 = 2 * ((2 * (a : Int) + 1) + 2) := by omega
  have hu0 : (2 * (a : Int) + 1) * 0 + 1 + 1 = 2 * (1 : Int) := by omega
  have hcomm :
      ((2 * (a : Int) + 1) * 2 + 3 + 1) *
        (((2 * (a : Int) + 1) * 0 + 2 + 1) * ((2 * (a : Int) + 1) * 0 + 1 + 1))
      =
      ((2 * (a : Int) + 1) * 0 + 2 + 1) *
        (((2 * (a : Int) + 1) * 2 + 3 + 1) * ((2 * (a : Int) + 1) * 0 + 1 + 1)) := by
    rw [Int.mul_left_comm]
  rw [hcomm]
  exact four_dvd_of_two_evens _ _ _ _ _ hu2 hu0

theorem loopMul_four_dvd_sixteen (a : Nat) : (4 : Int) ∣ loopMul (2 * a) 3 16 := by
  obtain ⟨hP, _⟩ := loop_three_PQ (2 * a) 16
  rw [hP, show (16 : Nat) % fact 3 = 4 from rfl, show (4 : Nat) % fact 2 = 0 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, show fact 3 = 6 from rfl,
    Nat.div_one, show (16 : Nat) / 6 = 2 from rfl, show (4 : Nat) / 2 = 2 from rfl, ha_cast a]
  push_cast
  have hu2 : (2 * (a : Int) + 1) * 2 + 3 + 1 = 2 * ((2 * (a : Int) + 1) + 2) := by omega
  have hu0 : (2 * (a : Int) + 1) * 0 + 1 + 1 = 2 * (1 : Int) := by omega
  have hcomm :
      ((2 * (a : Int) + 1) * 2 + 3 + 1) *
        (((2 * (a : Int) + 1) * 2 + 2 + 1) * ((2 * (a : Int) + 1) * 0 + 1 + 1))
      =
      ((2 * (a : Int) + 1) * 2 + 2 + 1) *
        (((2 * (a : Int) + 1) * 2 + 3 + 1) * ((2 * (a : Int) + 1) * 0 + 1 + 1)) := by
    rw [Int.mul_left_comm]
  rw [hcomm]
  exact four_dvd_of_two_evens _ _ _ _ _ hu2 hu0

/-- rem ≡ 3 (mod 6), rem ≥ 6: u1 and u2 both even. -/
theorem loopMul_four_dvd_fifteen (a : Nat) : (4 : Int) ∣ loopMul (2 * a) 3 15 := by
  obtain ⟨hP, _⟩ := loop_three_PQ (2 * a) 15
  rw [hP, show (15 : Nat) % fact 3 = 3 from rfl, show (3 : Nat) % fact 2 = 1 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, show fact 3 = 6 from rfl,
    Nat.div_one, show (15 : Nat) / 6 = 2 from rfl, show (3 : Nat) / 2 = 1 from rfl, ha_cast a]
  push_cast
  have hu2 : (2 * (a : Int) + 1) * 2 + 3 + 1 = 2 * ((2 * (a : Int) + 1) + 2) := by omega
  have hu1 : (2 * (a : Int) + 1) * 1 + 2 + 1 = 2 * ((a : Int) + 2) := by omega
  have hcomm :
      ((2 * (a : Int) + 1) * 2 + 3 + 1) *
        (((2 * (a : Int) + 1) * 1 + 2 + 1) * ((2 * (a : Int) + 1) * 1 + 1 + 1))
      =
      ((2 * (a : Int) + 1) * 1 + 1 + 1) *
        (((2 * (a : Int) + 1) * 2 + 3 + 1) * ((2 * (a : Int) + 1) * 1 + 2 + 1)) := by
    rw [← Int.mul_assoc, Int.mul_comm]
  rw [hcomm]
  exact four_dvd_of_two_evens _ _ _ _ _ hu2 hu1

/-- Pure N%24 residues: even m => 4 | P3. -/
def pureRem : Nat → Bool
  | 0 | 1 | 2 | 3 | 4 | 5 | 8 | 12 | 14 | 15 | 16 | 20 => true
  | _ => false

theorem loopMul_four_dvd_pure (a rem : Nat) (h : pureRem rem = true) :
    (4 : Int) ∣ loopMul (2 * a) 3 rem := by
  match rem, h with
  | 0, _ => exact loopMul_four_dvd_lt_six (2 * a) 0 (by decide)
  | 1, _ => exact loopMul_four_dvd_lt_six (2 * a) 1 (by decide)
  | 2, _ => exact loopMul_four_dvd_lt_six (2 * a) 2 (by decide)
  | 3, _ => exact loopMul_four_dvd_lt_six (2 * a) 3 (by decide)
  | 4, _ => exact loopMul_four_dvd_lt_six (2 * a) 4 (by decide)
  | 5, _ => exact loopMul_four_dvd_lt_six (2 * a) 5 (by decide)
  | 8, _ => exact loopMul_four_dvd_eight a
  | 12, _ => exact loopMul_four_dvd_twelve a
  | 14, _ => exact loopMul_four_dvd_fourteen a
  | 15, _ => exact loopMul_four_dvd_fifteen a
  | 16, _ => exact loopMul_four_dvd_sixteen a
  | 20, _ => exact loopMul_four_dvd_twenty a

/-- Predicted κ mod 4 from N%24 for pure classes. -/

def qMod4Lt6 : Nat → Int
  | 0 | 1 | 4 => 1
  | 2 | 5 => 3
  | 3 => 0
  | _ => 0

def kappaMod4Pred : Nat → Int
  | 0 | 1 | 4 | 12 | 16 => 0
  | 2 | 5 | 8 | 14 | 20 => 2
  | 3 | 15 => 3
  | _ => 0

theorem qMod4Lt6_sub_one (rem : Nat) (h : rem < 6) :
    (qMod4Lt6 rem - 1) % 4 = kappaMod4Pred rem := by
  match rem, h with
  | 0, _ => decide
  | 1, _ => decide
  | 2, _ => decide
  | 3, _ => decide
  | 4, _ => decide
  | 5, _ => decide
  | n + 6, h => omega

theorem qMod4_sub_one_pure (rem : Nat) (h : pureRem rem = true) :
    (qMod4Lt6 (rem % 6) - 1) % 4 = kappaMod4Pred rem := by
  match rem, h with
  | 0, _ => decide
  | 1, _ => decide
  | 2, _ => decide
  | 3, _ => decide
  | 4, _ => decide
  | 5, _ => decide
  | 8, _ => decide
  | 12, _ => decide
  | 14, _ => decide
  | 15, _ => decide
  | 16, _ => decide
  | 20, _ => decide

theorem loopAdd_mod4_lt6 (a rem : Nat) (h : rem < 6) :
    loopAdd (2 * a) 3 rem % 4 = qMod4Lt6 rem := by
  match rem, h with
  | 0, _ => exact loopAdd_mod4_zero a
  | 1, _ => exact loopAdd_mod4_one a
  | 2, _ => exact loopAdd_mod4_two a
  | 3, _ => exact loopAdd_mod4_three a
  | 4, _ => exact loopAdd_mod4_four a
  | 5, _ => exact loopAdd_mod4_five a
  | n + 6, h => omega

/-- Q3 mod 4 for any rem, via rem%6. -/
theorem loopAdd_mod4_any (a rem : Nat) :
    loopAdd (2 * a) 3 rem % 4 = qMod4Lt6 (rem % 6) := by
  rw [loopAdd_three_of_mod6]
  exact loopAdd_mod4_lt6 a (rem % 6) (Nat.mod_lt rem (by decide : 0 < 6))

theorem loop_three_mod4_pure_lt6 (m rem : Nat) (hm : m % 2 = 0) (h : rem < 6) :
    (4 : Int) ∣ loopMul m 3 rem ∧ loopAdd m 3 rem % 4 = qMod4Lt6 rem := by
  obtain ⟨a, rfl⟩ : ∃ a, m = 2 * a := ⟨m / 2, by omega⟩
  exact ⟨loopMul_four_dvd_lt_six _ _ h, loopAdd_mod4_lt6 a rem h⟩

theorem loop_three_mod4_pure (m rem : Nat) (hm : m % 2 = 0)
    (h : pureRem rem = true) :
    (4 : Int) ∣ loopMul m 3 rem ∧
      loopAdd m 3 rem % 4 = qMod4Lt6 (rem % 6) := by
  obtain ⟨a, rfl⟩ : ∃ a, m = 2 * a := ⟨m / 2, by omega⟩
  exact ⟨loopMul_four_dvd_pure a rem h, loopAdd_mod4_any a rem⟩

/-- **kappa ≡ Q3 - 1 (mod 4)** when m even, m≥3, N%24 pure. -/
theorem kappa_mod_four_of_N_pure (B L n0 : Nat)
    (hm : topFact (blockInt B L n0) % 2 = 0)
    (hm2 : 3 ≤ topFact (blockInt B L n0))
    (hN : pureRem (blockInt B L n0 % 24) = true) :
    kappa B L n0 % 4
      = (loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) - 1) % 4 := by
  unfold kappa
  simp only
  have ⟨acc', hsplit⟩ :=
    loop_split (topFact (blockInt B L n0)) (topFact (blockInt B L n0)) 3
      (blockInt B L n0) (n0 : Int) (by omega)
  have h24 : blockInt B L n0 % fact (3 + 1) = blockInt B L n0 % 24 := by
    rw [show fact 4 = 24 from rfl]
  rw [hsplit, loop_eq, h24]
  obtain ⟨⟨p, hp⟩, _⟩ := loop_three_mod4_pure _ _ hm hN
  obtain ⟨a, ha⟩ : ∃ a, topFact (blockInt B L n0) = 2 * a :=
    ⟨topFact (blockInt B L n0) / 2, by omega⟩
  generalize hQeq :
    loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) = Q
  rw [hp, ha]
  have hmul : acc' * (4 * p) = 4 * (acc' * p) := by
    rw [← Int.mul_assoc, Int.mul_comm acc' 4, Int.mul_assoc]
  have ha' : ((2 * a : Nat) : Int) = 2 * (a : Int) := by push_cast; rfl
  have hm4 : (2 : Int) * (n0 : Int) * ↑(2 * a)
      = 4 * ((n0 : Int) * (a : Int)) := by
    rw [ha', Int.mul_assoc, Int.mul_left_comm (n0 : Int), ← Int.mul_assoc]
    omega
  rw [hmul, hm4]
  have hflat :
      4 * (acc' * p) + Q - (4 * ((n0 : Int) * (a : Int)) + 1)
        = 4 * (acc' * p - (n0 : Int) * (a : Int)) + (Q - 1) := by omega
  rw [hflat, Int.add_emod, Int.mul_emod_right]
  omega

theorem pureRem_of_lt_six (rem : Nat) (h : rem < 6) : pureRem rem = true := by
  match rem, h with
  | 0, _ => rfl
  | 1, _ => rfl
  | 2, _ => rfl
  | 3, _ => rfl
  | 4, _ => rfl
  | 5, _ => rfl
  | n + 6, h => omega

/-- **kappa ≡ Q3 - 1 (mod 4)** when m even, m≥3, N%24 < 6. -/
theorem kappa_mod_four_of_N_lt_six (B L n0 : Nat)
    (hm : topFact (blockInt B L n0) % 2 = 0)
    (hm2 : 3 ≤ topFact (blockInt B L n0))
    (hN : blockInt B L n0 % 24 < 6) :
    kappa B L n0 % 4
      = (loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) - 1) % 4 :=
  kappa_mod_four_of_N_pure B L n0 hm hm2 (pureRem_of_lt_six _ hN)

/-- **kappa mod 4 from N mod 24** (pure residues). -/
theorem kappa_mod_four_pred_pure (B L n0 : Nat)
    (hm : topFact (blockInt B L n0) % 2 = 0)
    (hm2 : 3 ≤ topFact (blockInt B L n0))
    (hN : pureRem (blockInt B L n0 % 24) = true) :
    kappa B L n0 % 4 = kappaMod4Pred (blockInt B L n0 % 24) := by
  rw [kappa_mod_four_of_N_pure B L n0 hm hm2 hN]
  obtain ⟨_, hQ⟩ := loop_three_mod4_pure _ _ hm hN
  generalize hQeq :
    loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) = Q at hQ ⊢
  have hsub : (Q - 1) % 4 = (Q % 4 - 1) % 4 := by
    have := Int.sub_emod Q 1 4
    omega
  rw [hsub, hQ, qMod4_sub_one_pure _ hN]

/-- **kappa mod 4 from N mod 24** (rem < 6). -/
theorem kappa_mod_four_pred_lt6 (B L n0 : Nat)
    (hm : topFact (blockInt B L n0) % 2 = 0)
    (hm2 : 3 ≤ topFact (blockInt B L n0))
    (hN : blockInt B L n0 % 24 < 6) :
    kappa B L n0 % 4 = kappaMod4Pred (blockInt B L n0 % 24) :=
  kappa_mod_four_pred_pure B L n0 hm hm2 (pureRem_of_lt_six _ hN)


/-! ## 6n′. Impure residues and the message subtorus

For 1 ≤ L < B one has N%24 ∈ {0,8,16} (all pure), so the impure residues never
arise on the main message domain.  On that subtorus κ mod 4 is completely
determined for every m > 3.  Impure rem only appear at L = B; there P₃ mod 4 is
still rigid for even m, but the upper accumulator can contribute when 4 ∤ P₃.
-/

/-- For 1 ≤ L < B, N%24 ∈ {0,8,16}. -/
theorem blockInt_rem24_subtorus (B L n0 : Nat) (h0 : L ≠ 0) (hL : L < B) :
    blockInt B L n0 % 24 = 0 ∨
      blockInt B L n0 % 24 = 8 ∨
        blockInt B L n0 % 24 = 16 := by
  have h := blockInt_mod_24 B L n0 h0 hL
  have hlt : (L + n0) % 3 < 3 := Nat.mod_lt _ (by decide)
  rw [h]
  match h3 : (L + n0) % 3, hlt with
  | 0, _ => exact Or.inl (by decide)
  | 1, _ => exact Or.inr (Or.inr (by decide))
  | 2, _ => exact Or.inr (Or.inl (by decide))
  | n + 3, hlt => omega

theorem pureRem_of_subtorus (B L n0 : Nat) (h0 : L ≠ 0) (hL : L < B) :
    pureRem (blockInt B L n0 % 24) = true := by
  rcases blockInt_rem24_subtorus B L n0 h0 hL with h | h | h
  · simp [h, pureRem]
  · simp [h, pureRem]
  · simp [h, pureRem]

/-- **Even-m κ mod 4 on the message subtorus** (1 ≤ L < B). -/
theorem kappa_mod_four_pred_subtorus_even (B L n0 : Nat)
    (h0 : L ≠ 0) (hL : L < B)
    (hm : topFact (blockInt B L n0) % 2 = 0)
    (hm2 : 3 ≤ topFact (blockInt B L n0)) :
    kappa B L n0 % 4 = kappaMod4Pred (blockInt B L n0 % 24) :=
  kappa_mod_four_pred_pure B L n0 hm hm2 (pureRem_of_subtorus B L n0 h0 hL)

theorem loopAdd_rem0_eq (m : Nat) : loopAdd m 3 0 = 9 := by
  obtain ⟨_, hQ⟩ := loop_three_PQ m 0
  rw [hQ, show (0 : Nat) % fact 3 = 0 from rfl, show (0 : Nat) % fact 2 = 0 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, Nat.div_one,
    Nat.zero_div]
  push_cast
  omega

theorem loopAdd_rem8_eq (m : Nat) : loopAdd m 3 8 = 2 * (m : Int) + 11 := by
  obtain ⟨_, hQ⟩ := loop_three_PQ m 8
  rw [hQ, show (8 : Nat) % fact 3 = 2 from rfl, show (2 : Nat) % fact 2 = 0 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, Nat.div_one,
    show (2 : Nat) / 2 = 1 from rfl]
  push_cast
  omega

theorem loopAdd_rem16_eq (m : Nat) : loopAdd m 3 16 = 4 * (m : Int) + 13 := by
  obtain ⟨_, hQ⟩ := loop_three_PQ m 16
  rw [hQ, show (16 : Nat) % fact 3 = 4 from rfl, show (4 : Nat) % fact 2 = 0 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, Nat.div_one,
    show (4 : Nat) / 2 = 2 from rfl]
  push_cast
  omega

theorem kappa_mod_four_subtorus (B L n0 : Nat)
    (h0 : L ≠ 0) (hL : L < B)
    (hm : 3 < topFact (blockInt B L n0)) :
    kappa B L n0 % 4
      = (loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24)
          - (2 * n0 * topFact (blockInt B L n0) + 1)) % 4 := by
  have h := kappa_mod_four B L n0 h0 hL hm
  change kappa B L n0 % 4 =
    (loopAdd _ 3 (16 * ((L + n0) % 3) % 24) - _) % 4 at h
  rwa [← blockInt_mod_24 B L n0 h0 hL] at h

theorem loopAdd_mod4_zero_any (m : Nat) : loopAdd m 3 0 % 4 = 1 := by
  rw [loopAdd_rem0_eq]; decide

theorem loopAdd_mod4_sixteen_any (m : Nat) : loopAdd m 3 16 % 4 = 1 := by
  rw [loopAdd_rem16_eq]; omega

theorem loopAdd_mod4_eight_any (m : Nat) :
    loopAdd m 3 8 % 4 = (if m % 2 = 0 then (3 : Int) else 1) := by
  rw [loopAdd_rem8_eq]
  rcases Nat.mod_two_eq_zero_or_one m with hm | hm
  · simp only [hm, ↓reduceIte]
    obtain ⟨a, rfl⟩ : ∃ a, m = 2 * a := ⟨m / 2, by omega⟩
    have ha : ((2 * a : Nat) : Int) = 2 * (a : Int) := by push_cast; rfl
    rw [ha]; omega
  · simp only [hm, ↓reduceIte]
    have : (m : Int) % 2 = 1 := by exact_mod_cast hm
    omega

private theorem kappa_of_Qmod (B L n0 rem : Nat) (Q : Int)
    (hrem : blockInt B L n0 % 24 = rem)
    (hm : 3 < topFact (blockInt B L n0))
    (h0 : L ≠ 0) (hL : L < B)
    (hQ : loopAdd (topFact (blockInt B L n0)) 3 rem % 4 = Q) :
    kappa B L n0 % 4
      = (Q - (2 * (n0 : Int) * (topFact (blockInt B L n0) : Int) + 1)) % 4 := by
  have hform := kappa_mod_four_subtorus B L n0 h0 hL hm
  rw [hrem] at hform
  have hsub := Int.sub_emod (loopAdd (topFact (blockInt B L n0)) 3 rem)
    (2 * (n0 : Int) * (topFact (blockInt B L n0) : Int) + 1) 4
  omega

/-- **κ mod 4 for 1 ≤ L < B**, every m > 3: rem ∈ {0,8,16} and the value is
    (Q − 2 n₀ m − 1) mod 4 with Q = 1 (rem 0 or 16) or Q = 3/1 by m-parity (rem 8). -/
theorem kappa_mod_four_pred_subtorus (B L n0 : Nat)
    (h0 : L ≠ 0) (hL : L < B)
    (hm : 3 < topFact (blockInt B L n0)) :
    (blockInt B L n0 % 24 = 0 ∨ blockInt B L n0 % 24 = 16) ∧
        kappa B L n0 % 4
          = (1 - (2 * (n0 : Int) * (topFact (blockInt B L n0) : Int) + 1)) % 4 ∨
      blockInt B L n0 % 24 = 8 ∧
        kappa B L n0 % 4
          = ((if topFact (blockInt B L n0) % 2 = 0 then (3 : Int) else 1)
              - (2 * (n0 : Int) * (topFact (blockInt B L n0) : Int) + 1)) % 4 := by
  rcases blockInt_rem24_subtorus B L n0 h0 hL with hrem | hrem | hrem
  · refine Or.inl ⟨Or.inl hrem, ?_⟩
    exact kappa_of_Qmod B L n0 0 1 hrem hm h0 hL (loopAdd_mod4_zero_any _)
  · refine Or.inr ⟨hrem, ?_⟩
    exact kappa_of_Qmod B L n0 8 _ hrem hm h0 hL (loopAdd_mod4_eight_any _)
  · refine Or.inl ⟨Or.inr hrem, ?_⟩
    exact kappa_of_Qmod B L n0 16 1 hrem hm h0 hL (loopAdd_mod4_sixteen_any _)

/- Impure rem (L = B edge): all even-m cases closed in §6u–§6v
    (P≡2 / P≡0 / P≡1 / P≡3 via peelAccParity or peelAccMod4). -/

/-! ### 6o. Mod-4 collision certificates -/

theorem kappa_toNat_mod4 (B L n0 : Nat) :
    (kappa B L n0).toNat % 4 = (kappa B L n0 % 4).toNat := by
  have heq : ((kappa B L n0).toNat : Int) = kappa B L n0 :=
    Int.toNat_of_nonneg (kappa_nonneg B L n0)
  have hk : kappa B L n0 % 4 = 0 ∨ kappa B L n0 % 4 = 1 ∨
      kappa B L n0 % 4 = 2 ∨ kappa B L n0 % 4 = 3 := by omega
  rcases hk with hk | hk | hk | hk
  · have hnat : (kappa B L n0).toNat % 4 = 0 := by
      rw [← Int.natCast_inj, Int.natCast_emod, heq]; simpa using hk
    simp [hk, hnat]
  · have hnat : (kappa B L n0).toNat % 4 = 1 := by
      rw [← Int.natCast_inj, Int.natCast_emod, heq]; simpa using hk
    simp [hk, hnat]
  · have hnat : (kappa B L n0).toNat % 4 = 2 := by
      rw [← Int.natCast_inj, Int.natCast_emod, heq]; simpa using hk
    simp [hk, hnat]
  · have hnat : (kappa B L n0).toNat % 4 = 3 := by
      rw [← Int.natCast_inj, Int.natCast_emod, heq]; simpa using hk
    simp [hk, hnat]

theorem digest_mod4 (B L n0 : Nat) (h0 : L ≠ 0) :
    XorFinite.digest B (L, n0) % 4
      = tiledMask L n0 (hexLen (kappa B L n0).toNat) % 4
          ^^^ (kappa B L n0).toNat % 4 := by
  simpa using digest_low_bits B L n0 2 h0

theorem xor_mod4_swap (ta tb ka kb : Nat)
    (h : ta % 4 ^^^ ka % 4 = tb % 4 ^^^ kb % 4) :
    ka % 4 ^^^ kb % 4 = ta % 4 ^^^ tb % 4 := by
  have hx : ∀ x : Nat, x % 4 = 0 ∨ x % 4 = 1 ∨ x % 4 = 2 ∨ x % 4 = 3 := by
    intro x; omega
  rcases hx ta with hta | hta | hta | hta <;>
    rcases hx tb with htb | htb | htb | htb <;>
      rcases hx ka with hka | hka | hka | hka <;>
        rcases hx kb with hkb | hkb | hkb | hkb <;>
          simp [hta, htb, hka, hkb] at h ⊢ <;> exact h

theorem collision_forces_mod4_xor (B L a b : Nat) (h0 : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (h : XorFinite.digest B (L, a) = XorFinite.digest B (L, b)) :
    (kappa B L a).toNat % 4 ^^^ (kappa B L b).toNat % 4
      = tiledMask L a (hexLen (kappa B L a).toNat) % 4
          ^^^ tiledMask L b (hexLen (kappa B L a).toNat) % 4 := by
  have ha := digest_mod4 B L a h0
  have hb := digest_mod4 B L b h0
  have hbit : XorFinite.digest B (L, a) % 4 = XorFinite.digest B (L, b) % 4 := by rw [h]
  rw [ha, hb, ← hw] at hbit
  exact xor_mod4_swap _ _ _ _ hbit

theorem mod4_xor_no_collision (B L a b : Nat) (h0 : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hdis :
      ((kappa B L a).toNat % 4 ^^^ (kappa B L b).toNat % 4) ≠
        (tiledMask L a (hexLen (kappa B L a).toNat) % 4 ^^^
          tiledMask L b (hexLen (kappa B L a).toNat) % 4)) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  intro h
  exact hdis (collision_forces_mod4_xor B L a b h0 hw h)

theorem kappa_toNat_mod4_pred_subtorus_even (B L n0 : Nat)
    (h0 : L ≠ 0) (hL : L < B)
    (hm : topFact (blockInt B L n0) % 2 = 0)
    (hm2 : 3 ≤ topFact (blockInt B L n0)) :
    (kappa B L n0).toNat % 4 =
      (kappaMod4Pred (blockInt B L n0 % 24)).toNat := by
  rw [kappa_toNat_mod4, kappa_mod_four_pred_subtorus_even B L n0 h0 hL hm hm2]

theorem subtorus_even_mod4_no_collision (B L a b : Nat)
    (h0 : L ≠ 0) (hL : L < B)
    (hma : topFact (blockInt B L a) % 2 = 0)
    (hmb : topFact (blockInt B L b) % 2 = 0)
    (hm2a : 3 ≤ topFact (blockInt B L a))
    (hm2b : 3 ≤ topFact (blockInt B L b))
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hdis :
      ((kappaMod4Pred (blockInt B L a % 24)).toNat ^^^
          (kappaMod4Pred (blockInt B L b % 24)).toNat) ≠
        (tiledMask L a (hexLen (kappa B L a).toNat) % 4 ^^^
          tiledMask L b (hexLen (kappa B L a).toNat) % 4)) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  intro h
  have hforce := collision_forces_mod4_xor B L a b h0 hw h
  rw [kappa_toNat_mod4_pred_subtorus_even B L a h0 hL hma hm2a,
    kappa_toNat_mod4_pred_subtorus_even B L b h0 hL hmb hm2b] at hforce
  exact hdis hforce

private theorem xor_eq_zero_mod4 (x y : Nat) (h : x % 4 ^^^ y % 4 = 0) :
    x % 4 = y % 4 := by
  have hx : x % 4 = 0 ∨ x % 4 = 1 ∨ x % 4 = 2 ∨ x % 4 = 3 := by omega
  have hy : y % 4 = 0 ∨ y % 4 = 1 ∨ y % 4 = 2 ∨ y % 4 = 3 := by omega
  rcases hx with hx | hx | hx | hx <;> rcases hy with hy | hy | hy | hy <;>
    simp [hx, hy] at h ⊢

theorem same_mod4_forces_tile (B L a b : Nat)
    (h0 : L ≠ 0) (hL : L < B)
    (hma : topFact (blockInt B L a) % 2 = 0)
    (hmb : topFact (blockInt B L b) % 2 = 0)
    (hm2a : 3 ≤ topFact (blockInt B L a))
    (hm2b : 3 ≤ topFact (blockInt B L b))
    (hsame : kappaMod4Pred (blockInt B L a % 24) =
      kappaMod4Pred (blockInt B L b % 24))
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (h : XorFinite.digest B (L, a) = XorFinite.digest B (L, b)) :
    tiledMask L a (hexLen (kappa B L a).toNat) % 4 =
      tiledMask L b (hexLen (kappa B L a).toNat) % 4 := by
  have hforce := collision_forces_mod4_xor B L a b h0 hw h
  rw [kappa_toNat_mod4_pred_subtorus_even B L a h0 hL hma hm2a,
    kappa_toNat_mod4_pred_subtorus_even B L b h0 hL hmb hm2b, hsame,
    Nat.xor_self] at hforce
  exact xor_eq_zero_mod4 _ _ hforce.symm

theorem same_mod4_tile_no_collision (B L a b : Nat)
    (h0 : L ≠ 0) (hL : L < B)
    (hma : topFact (blockInt B L a) % 2 = 0)
    (hmb : topFact (blockInt B L b) % 2 = 0)
    (hm2a : 3 ≤ topFact (blockInt B L a))
    (hm2b : 3 ≤ topFact (blockInt B L b))
    (hsame : kappaMod4Pred (blockInt B L a % 24) =
      kappaMod4Pred (blockInt B L b % 24))
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (htile : tiledMask L a (hexLen (kappa B L a).toNat) % 4 ≠
      tiledMask L b (hexLen (kappa B L a).toNat) % 4) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  intro h
  exact htile (same_mod4_forces_tile B L a b h0 hL hma hmb hm2a hm2b hsame hw h)

private theorem four_dvd_sixteen_pow (n : Nat) (hn : 1 ≤ n) : 4 ∣ 16 ^ n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 1 := ⟨n - 1, by omega⟩
  rw [Nat.pow_succ]
  exact ⟨4 * 16 ^ k, by omega⟩

/-- **Phase-0 same-κ-mod-4 certificate.**  On the even-m subtorus, when the
    common width is a multiple of 2L, tile%4 = n₀%4; a%4 ≠ b%4 therefore
    rules out a digest collision. -/
theorem same_mod4_phase0_no_collision (B L a b : Nat)
    (h0 : L ≠ 0) (hL : L < B)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hma : topFact (blockInt B L a) % 2 = 0)
    (hmb : topFact (blockInt B L b) % 2 = 0)
    (hm2a : 3 ≤ topFact (blockInt B L a))
    (hm2b : 3 ≤ topFact (blockInt B L b))
    (hsame : kappaMod4Pred (blockInt B L a % 24) =
      kappaMod4Pred (blockInt B L b % 24))
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hp : 2 * L ∣ hexLen (kappa B L a).toNat)
    (hpar : a % 4 ≠ b % 4) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  refine same_mod4_tile_no_collision B L a b h0 hL hma hmb hm2a hm2b hsame hw ?_
  have h256 : (256 : Nat) ^ L = 16 ^ (2 * L) := by
    rw [show (256 : Nat) = 16 ^ 2 from rfl, ← Nat.pow_mul]
  have hdv : 4 ∣ 16 ^ (2 * L) := four_dvd_sixteen_pow (2 * L) (by omega)
  have hw2b : 2 * L ≤ hexLen (kappa B L b).toNat := by omega
  have hTb :
      tiledMask L b (hexLen (kappa B L a).toNat) =
        tiledMask L b (hexLen (kappa B L b).toNat) := by rw [hw]
  rw [hTb, ← Nat.mod_mod_of_dvd (tiledMask L a _) hdv,
    ← Nat.mod_mod_of_dvd (tiledMask L b _) hdv,
    tiledMask_low L a _ (by rw [← h256]; exact ha) hp hw2,
    tiledMask_low L b _ (by rw [← h256]; exact hb) (by rwa [← hw]) hw2b]
  exact hpar


/-! ### 6p. 2-adic ladder: κ mod 8 on the subtorus

On 1 ≤ L < B one has N%24 ∈ {0,8,16}.  Closed forms:
* rem 0: P₃ = 24 always, so 8 | P₃ and κ ≡ −2 n₀ m (mod 8)
* rem 8: P₃ = (m+5)((m+4)·2); 8 | P₃ ↔ m ≡ 0 ∨ 3 (mod 4), and then
  κ ≡ 2m + 10 − 2 n₀ m (mod 8)
* rem 16: P₃ = 2(m+3)((2m+5)·2); 8 | P₃ ↔ m odd, and then
  κ ≡ −2 n₀ m (mod 8)
(Odd m forces the peeled accumulator even: rem-8 closes for every odd m —
see loop_split_even_acc / kappa_mod_eight_rem8_odd below.)
-/

private theorem uVals_rem0 (m : Nat) :
    uVal m 0 2 = 4 ∧ uVal m 0 1 = 3 ∧ uVal m 0 0 = 2 := by
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, show fact 3 = 6 from rfl,
    Nat.div_one, Nat.zero_div]
  constructor
  · push_cast; omega
  constructor <;> (push_cast; omega)

private theorem uVals_rem8 (m : Nat) :
    uVal m 8 2 = (m : Int) + 5 ∧
      uVal m (8 % fact 3) 1 = (m : Int) + 4 ∧
        uVal m (8 % fact 3 % fact 2) 0 = 2 := by
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, show fact 3 = 6 from rfl,
    show (8 : Nat) % 6 = 2 from rfl, show (2 : Nat) % 2 = 0 from rfl,
    Nat.div_one, show (8 : Nat) / 6 = 1 from rfl]
  constructor
  · push_cast; omega
  constructor <;> (push_cast; omega)

private theorem uVals_rem16 (m : Nat) :
    uVal m 16 2 = 2 * ((m : Int) + 3) ∧
      uVal m (16 % fact 3) 1 = 2 * (m : Int) + 5 ∧
        uVal m (16 % fact 3 % fact 2) 0 = 2 := by
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, show fact 3 = 6 from rfl,
    show (16 : Nat) % 6 = 4 from rfl, show (4 : Nat) % 2 = 0 from rfl,
    Nat.div_one, show (16 : Nat) / 6 = 2 from rfl]
  constructor
  · push_cast; omega
  constructor <;> (push_cast; omega)

theorem loopMul_rem0_eq (m : Nat) : loopMul m 3 0 = 24 := by
  obtain ⟨hP, _⟩ := loop_three_PQ m 0
  obtain ⟨h2, h1, h0⟩ := uVals_rem0 m
  rw [hP, show (0 : Nat) % fact 3 = 0 from rfl, show (0 : Nat) % fact 2 = 0 from rfl, h2, h1, h0]
  decide

theorem loopMul_eight_dvd_rem0 (m : Nat) : (8 : Int) ∣ loopMul m 3 0 := by
  rw [loopMul_rem0_eq]; exact ⟨3, by decide⟩

theorem loopMul_eight_dvd_rem16_odd (m : Nat) (hm : m % 2 = 1) :
    (8 : Int) ∣ loopMul m 3 16 := by
  obtain ⟨hP, _⟩ := loop_three_PQ m 16
  obtain ⟨h2, h1, h0⟩ := uVals_rem16 m
  rw [hP, h2, h1, h0]
  obtain ⟨a, rfl⟩ : ∃ a, m = 2 * a + 1 := ⟨m / 2, by omega⟩
  -- 2(m+3) * ((2m+5)*2) = 2(2a+4) * ((4a+7)*2) = 4(a+2) * 2(4a+7) = 8(a+2)(4a+7)
  refine ⟨((a : Int) + 2) * (4 * (a : Int) + 7), ?_⟩
  have e1 : 2 * (((2 * a + 1 : Nat) : Int) + 3) = 4 * ((a : Int) + 2) := by push_cast; omega
  have e2 : 2 * ((2 * a + 1 : Nat) : Int) + 5 = 4 * (a : Int) + 7 := by push_cast; omega
  rw [e1, e2]
  have e3 : (4 : Int) * ((a : Int) + 2) * 2 = 8 * ((a : Int) + 2) := by
    calc (4 : Int) * ((a : Int) + 2) * 2
        = 4 * (((a : Int) + 2) * 2) := by rw [Int.mul_assoc]
      _ = 4 * (2 * ((a : Int) + 2)) := by rw [Int.mul_comm ((a : Int) + 2)]
      _ = (4 * 2) * ((a : Int) + 2) := by rw [← Int.mul_assoc]
      _ = 8 * ((a : Int) + 2) := by rfl
  calc (4 * ((a : Int) + 2)) * ((4 * (a : Int) + 7) * 2)
      = (4 * ((a : Int) + 2)) * (2 * (4 * (a : Int) + 7)) := by rw [Int.mul_comm _ 2]
    _ = (4 * ((a : Int) + 2) * 2) * (4 * (a : Int) + 7) := by rw [← Int.mul_assoc]
    _ = (8 * ((a : Int) + 2)) * (4 * (a : Int) + 7) := by rw [e3]
    _ = 8 * (((a : Int) + 2) * (4 * (a : Int) + 7)) := by rw [Int.mul_assoc]

theorem loopMul_eight_dvd_rem8_mod4 (m : Nat)
    (h : m % 4 = 0 ∨ m % 4 = 3) :
    (8 : Int) ∣ loopMul m 3 8 := by
  obtain ⟨hP, _⟩ := loop_three_PQ m 8
  obtain ⟨h2, h1, h0⟩ := uVals_rem8 m
  rw [hP, h2, h1, h0]
  rcases h with h | h
  · obtain ⟨a, rfl⟩ : ∃ a, m = 4 * a := ⟨m / 4, by omega⟩
    have e : (((4 * a : Nat) : Int) + 4) * 2 = 8 * ((a : Int) + 1) := by push_cast; omega
    rw [e]
    refine ⟨(((4 * a : Nat) : Int) + 5) * ((a : Int) + 1), ?_⟩
    rw [← Int.mul_assoc, Int.mul_comm (((4 * a : Nat) : Int) + 5) 8, Int.mul_assoc]
  · obtain ⟨a, rfl⟩ : ∃ a, m = 4 * a + 3 := ⟨m / 4, by omega⟩
    have e1 : (((4 * a + 3 : Nat) : Int) + 5) = 4 * ((a : Int) + 2) := by push_cast; omega
    have e2 : (((4 * a + 3 : Nat) : Int) + 4) = 4 * (a : Int) + 7 := by push_cast; omega
    rw [e1, e2]
    have e3 : (4 : Int) * ((a : Int) + 2) * 2 = 8 * ((a : Int) + 2) := by
      have h4 : (4 : Int) * 2 = 8 := by decide
      calc (4 : Int) * ((a : Int) + 2) * 2
          = 4 * (((a : Int) + 2) * 2) := by rw [Int.mul_assoc]
        _ = 4 * (2 * ((a : Int) + 2)) := by rw [Int.mul_comm ((a : Int) + 2) 2]
        _ = (4 * 2) * ((a : Int) + 2) := by rw [← Int.mul_assoc]
        _ = 8 * ((a : Int) + 2) := by rw [h4]
    refine ⟨((a : Int) + 2) * (4 * (a : Int) + 7), ?_⟩
    calc (4 * ((a : Int) + 2)) * ((4 * (a : Int) + 7) * 2)
        = (4 * ((a : Int) + 2)) * (2 * (4 * (a : Int) + 7)) := by rw [Int.mul_comm _ 2]
      _ = (4 * ((a : Int) + 2) * 2) * (4 * (a : Int) + 7) := by rw [← Int.mul_assoc]
      _ = (8 * ((a : Int) + 2)) * (4 * (a : Int) + 7) := by rw [e3]
      _ = 8 * (((a : Int) + 2) * (4 * (a : Int) + 7)) := by rw [Int.mul_assoc]


/-- rem 8, m ≡ 2 (mod 4): P₃ ≡ 4 (mod 8). -/
theorem loopMul_rem8_eq_four_mod8 (m : Nat) (h : m % 4 = 2) :
    loopMul m 3 8 % 8 = 4 := by
  obtain ⟨hP, _⟩ := loop_three_PQ m 8
  obtain ⟨h2, h1, h0⟩ := uVals_rem8 m
  rw [hP, h2, h1, h0]
  obtain ⟨a, rfl⟩ : ∃ a, m = 4 * a + 2 := ⟨m / 4, by omega⟩
  have e1 : (((4 * a + 2 : Nat) : Int) + 5) = 4 * (a : Int) + 7 := by push_cast; omega
  have e2 : (((4 * a + 2 : Nat) : Int) + 4) = 2 * (2 * (a : Int) + 3) := by push_cast; omega
  rw [e1, e2]
  have hprod :
      (4 * (a : Int) + 7) * ((2 * (2 * (a : Int) + 3)) * 2)
        = 4 * ((4 * (a : Int) + 7) * (2 * (a : Int) + 3)) := by
    calc (4 * (a : Int) + 7) * ((2 * (2 * (a : Int) + 3)) * 2)
        = (4 * (a : Int) + 7) * (2 * (2 * (a : Int) + 3) * 2) := by rw [Int.mul_assoc]
      _ = (4 * (a : Int) + 7) * (4 * (2 * (a : Int) + 3)) := by
          have : (2 : Int) * (2 * (a : Int) + 3) * 2 = 4 * (2 * (a : Int) + 3) := by
            have h22 : (2 : Int) * 2 = 4 := by decide
            calc (2 : Int) * (2 * (a : Int) + 3) * 2
                = 2 * 2 * (2 * (a : Int) + 3) := by
                  rw [Int.mul_assoc 2, Int.mul_comm (2 * (a : Int) + 3) 2, ← Int.mul_assoc]
              _ = 4 * (2 * (a : Int) + 3) := by rw [h22]
          rw [this]
      _ = (4 * (a : Int) + 7) * 4 * (2 * (a : Int) + 3) := by rw [← Int.mul_assoc]
      _ = 4 * (4 * (a : Int) + 7) * (2 * (a : Int) + 3) := by
          rw [Int.mul_comm (4 * (a : Int) + 7) 4]
      _ = 4 * ((4 * (a : Int) + 7) * (2 * (a : Int) + 3)) := by rw [Int.mul_assoc]
  rw [hprod]
  obtain ⟨t, ht⟩ : ∃ t : Int, (4 * (a : Int) + 7) * (2 * (a : Int) + 3) = 2 * t + 1 := by
    refine ⟨((4 * (a : Int) + 7) * (2 * (a : Int) + 3) - 1) / 2, ?_⟩
    have hodd1 : (4 * (a : Int) + 7) % 2 = 1 := by omega
    have hodd2 : (2 * (a : Int) + 3) % 2 = 1 := by omega
    have : ((4 * (a : Int) + 7) * (2 * (a : Int) + 3)) % 2 = 1 := by
      rw [Int.mul_emod, hodd1, hodd2]; decide
    omega
  rw [ht]
  have : (4 : Int) * (2 * t + 1) = 8 * t + 4 := by omega
  rw [this, Int.add_emod, Int.mul_emod_right]
  decide

/-- rem 16, m even: P₃ ≡ 4 (mod 8). -/
theorem loopMul_rem16_eq_four_mod8_even (m : Nat) (hm : m % 2 = 0) :
    loopMul m 3 16 % 8 = 4 := by
  obtain ⟨hP, _⟩ := loop_three_PQ m 16
  obtain ⟨h2, h1, h0⟩ := uVals_rem16 m
  rw [hP, h2, h1, h0]
  obtain ⟨a, rfl⟩ : ∃ a, m = 2 * a := ⟨m / 2, by omega⟩
  have e1 : 2 * (((2 * a : Nat) : Int) + 3) = 2 * (2 * (a : Int) + 3) := by push_cast; omega
  have e2 : 2 * ((2 * a : Nat) : Int) + 5 = 4 * (a : Int) + 5 := by push_cast; omega
  rw [e1, e2]
  have hprod :
      (2 * (2 * (a : Int) + 3)) * ((4 * (a : Int) + 5) * 2)
        = 4 * ((2 * (a : Int) + 3) * (4 * (a : Int) + 5)) := by
    have h22 : (2 : Int) * 2 = 4 := by decide
    calc (2 * (2 * (a : Int) + 3)) * ((4 * (a : Int) + 5) * 2)
        = (2 * (2 * (a : Int) + 3)) * (2 * (4 * (a : Int) + 5)) := by rw [Int.mul_comm _ 2]
      _ = 2 * (2 * (a : Int) + 3) * 2 * (4 * (a : Int) + 5) := by rw [← Int.mul_assoc]
      _ = 2 * 2 * (2 * (a : Int) + 3) * (4 * (a : Int) + 5) := by
          have : (2 : Int) * (2 * (a : Int) + 3) * 2 = 2 * 2 * (2 * (a : Int) + 3) := by
            rw [Int.mul_assoc 2, Int.mul_comm (2 * (a : Int) + 3) 2, ← Int.mul_assoc]
          rw [this]
      _ = 4 * (2 * (a : Int) + 3) * (4 * (a : Int) + 5) := by rw [h22]
      _ = 4 * ((2 * (a : Int) + 3) * (4 * (a : Int) + 5)) := by rw [Int.mul_assoc]
  rw [hprod]
  obtain ⟨t, ht⟩ : ∃ t : Int, (2 * (a : Int) + 3) * (4 * (a : Int) + 5) = 2 * t + 1 := by
    refine ⟨((2 * (a : Int) + 3) * (4 * (a : Int) + 5) - 1) / 2, ?_⟩
    have hodd1 : (2 * (a : Int) + 3) % 2 = 1 := by omega
    have hodd2 : (4 * (a : Int) + 5) % 2 = 1 := by omega
    have : ((2 * (a : Int) + 3) * (4 * (a : Int) + 5)) % 2 = 1 := by
      rw [Int.mul_emod, hodd1, hodd2]; decide
    omega
  rw [ht]
  have : (4 : Int) * (2 * t + 1) = 8 * t + 4 := by omega
  rw [this, Int.add_emod, Int.mul_emod_right]
  decide

/-- κ ≡ Q₃ − 2 n₀ m − 1 (mod 8) when 8 | P₃. -/
theorem kappa_mod_eight_of_dvd (B L n0 rem : Nat)
    (hm : 3 < topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = rem)
    (hdvd : (8 : Int) ∣ loopMul (topFact (blockInt B L n0)) 3 rem) :
    kappa B L n0 % 8
      = (loopAdd (topFact (blockInt B L n0)) 3 rem
          - (2 * n0 * topFact (blockInt B L n0) + 1)) % 8 := by
  have h := kappa_low_bits B L n0 3 3 hm (by
    rw [show fact (3 + 1) = 24 from rfl, hrem]
    exact hdvd)
  rwa [show fact (3 + 1) = 24 from rfl, hrem, show (2 : Int) ^ 3 = 8 from rfl] at h

theorem kappa_mod_eight_rem0 (B L n0 : Nat)
    (hm : 3 < topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 0) :
    kappa B L n0 % 8
      = (9 - (2 * n0 * topFact (blockInt B L n0) + 1)) % 8 := by
  have h := kappa_mod_eight_of_dvd B L n0 0 hm hrem (loopMul_eight_dvd_rem0 _)
  rwa [loopAdd_rem0_eq] at h

theorem kappa_mod_eight_rem0_simp (B L n0 : Nat)
    (hm : 3 < topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 0) :
    kappa B L n0 % 8 = (-(2 * (n0 : Int) * (topFact (blockInt B L n0) : Int))) % 8 := by
  have h := kappa_mod_eight_rem0 B L n0 hm hrem
  have h8 :
      ((9 : Int) - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) + 1))
        = 8 + (-(2 * (n0 : Int) * ↑(topFact (blockInt B L n0)))) := by omega
  rw [h8, Int.add_emod, Int.emod_self, Int.zero_add, Int.emod_emod] at h
  exact h

theorem kappa_mod_eight_rem16_odd (B L n0 : Nat)
    (hm : 3 < topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 16)
    (hmodd : topFact (blockInt B L n0) % 2 = 1) :
    kappa B L n0 % 8
      = (loopAdd (topFact (blockInt B L n0)) 3 16
          - (2 * n0 * topFact (blockInt B L n0) + 1)) % 8 :=
  kappa_mod_eight_of_dvd B L n0 16 hm hrem (loopMul_eight_dvd_rem16_odd _ hmodd)

theorem kappa_mod_eight_rem16_odd_simp (B L n0 : Nat)
    (hm : 3 < topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 16)
    (hmodd : topFact (blockInt B L n0) % 2 = 1) :
    kappa B L n0 % 8 = (-(2 * (n0 : Int) * (topFact (blockInt B L n0) : Int))) % 8 := by
  have h := kappa_mod_eight_rem16_odd B L n0 hm hrem hmodd
  rw [loopAdd_rem16_eq] at h
  obtain ⟨a, ha⟩ : ∃ a, topFact (blockInt B L n0) = 2 * a + 1 :=
    ⟨topFact (blockInt B L n0) / 2, by omega⟩
  have hform :
      (4 : Int) * ↑(topFact (blockInt B L n0)) + 13
          - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) + 1)
        = 8 * ((a : Int) + 2)
          + (-(2 * (n0 : Int) * ↑(topFact (blockInt B L n0)))) := by
    rw [ha]; push_cast; omega
  rw [hform, Int.add_emod, Int.mul_emod_right, Int.zero_add, Int.emod_emod] at h
  exact h

theorem kappa_mod_eight_rem8_mod4 (B L n0 : Nat)
    (hm : 3 < topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 8)
    (hm4 : topFact (blockInt B L n0) % 4 = 0 ∨ topFact (blockInt B L n0) % 4 = 3) :
    kappa B L n0 % 8
      = (loopAdd (topFact (blockInt B L n0)) 3 8
          - (2 * n0 * topFact (blockInt B L n0) + 1)) % 8 :=
  kappa_mod_eight_of_dvd B L n0 8 hm hrem (loopMul_eight_dvd_rem8_mod4 _ hm4)

theorem kappa_mod_eight_rem8_mod4_simp (B L n0 : Nat)
    (hm : 3 < topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 8)
    (hm4 : topFact (blockInt B L n0) % 4 = 0 ∨ topFact (blockInt B L n0) % 4 = 3) :
    kappa B L n0 % 8
      = (2 * (topFact (blockInt B L n0) : Int) + 10
          - 2 * (n0 : Int) * (topFact (blockInt B L n0) : Int)) % 8 := by
  have h := kappa_mod_eight_rem8_mod4 B L n0 hm hrem hm4
  rw [loopAdd_rem8_eq] at h
  have : ((2 : Int) * ↑(topFact (blockInt B L n0)) + 11)
        - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) + 1)
      = 2 * ↑(topFact (blockInt B L n0)) + 10
          - 2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) := by omega
  rwa [this] at h



/-- **Leak law.**  If P₃ ≡ 4 (mod 8), then
    κ ≡ (Q₃ − 2 n₀ m − 1) + 4 · (acc' % 2) (mod 8). -/
theorem kappa_mod_eight_of_P_eq_four (B L n0 rem : Nat)
    (hm : 3 < topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = rem)
    (hP4 : loopMul (topFact (blockInt B L n0)) 3 rem % 8 = 4) :
    ∃ acc', kappa.loop (topFact (blockInt B L n0)) (topFact (blockInt B L n0))
          (blockInt B L n0) n0 =
        kappa.loop (topFact (blockInt B L n0)) 3 rem acc' ∧
      kappa B L n0 % 8
        = (loopAdd (topFact (blockInt B L n0)) 3 rem
            - (2 * n0 * topFact (blockInt B L n0) + 1)
            + 4 * (acc' % 2)) % 8 := by
  obtain ⟨acc', hsplit⟩ :=
    loop_split (topFact (blockInt B L n0)) (topFact (blockInt B L n0)) 3
      (blockInt B L n0) (n0 : Int) hm
  have h24 : blockInt B L n0 % fact 4 = rem := by
    rw [show fact 4 = 24 from rfl, hrem]
  refine ⟨acc', ?_, ?_⟩
  · rwa [h24] at hsplit
  · unfold kappa; simp only
    rw [hsplit, loop_eq, h24]
    generalize hPeq : loopMul (topFact (blockInt B L n0)) 3 rem = P
    generalize hQeq : loopAdd (topFact (blockInt B L n0)) 3 rem = Q
    have hPform : P % 8 = 4 := by rw [← hPeq]; exact hP4
    obtain ⟨k, hk⟩ : ∃ k : Int, P = 8 * k + 4 := ⟨P / 8, by omega⟩
    have hr : acc' % 2 = 0 ∨ acc' % 2 = 1 := by omega
    rcases hr with hr | hr
    · obtain ⟨b, hb⟩ := (Int.dvd_iff_emod_eq_zero (a := (2 : Int)) (b := acc')).mpr hr
      have hba : b * (2 * k + 1) = 2 * b * k + b := by
        calc b * (2 * k + 1)
            = b * (2 * k) + b * 1 := by rw [Int.mul_add]
          _ = b * (2 * k) + b := by rw [Int.mul_one]
          _ = (b * 2) * k + b := by rw [Int.mul_assoc]
          _ = (2 * b) * k + b := by rw [Int.mul_comm b 2]
          _ = 2 * b * k + b := by rw [Int.mul_assoc]
      have hprod : acc' * P = 8 * (2 * b * k + b) := by
        rw [hb, hk]
        calc (2 * b) * (8 * k + 4)
            = (2 * b) * (4 * (2 * k + 1)) := by
              have : (8 : Int) * k + 4 = 4 * (2 * k + 1) := by omega
              rw [this]
          _ = 2 * b * 4 * (2 * k + 1) := by rw [← Int.mul_assoc]
          _ = 8 * b * (2 * k + 1) := by
              have h24 : (2 : Int) * 4 = 8 := by decide
              have : (2 : Int) * b * 4 = 8 * b := by
                rw [Int.mul_assoc 2 b 4, Int.mul_comm b 4, ← Int.mul_assoc, h24]
              rw [this]
          _ = 8 * (b * (2 * k + 1)) := by rw [Int.mul_assoc]
          _ = 8 * (2 * b * k + b) := by rw [hba]
      have g :
          acc' * P + Q - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) + 1)
            = (Q - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) + 1) + 4 * (acc' % 2))
              + 8 * (2 * b * k + b) := by
        rw [hprod, hr]; omega
      rw [g, Int.add_mul_emod_self_left]
    · obtain ⟨b, hb⟩ : ∃ b, acc' = 2 * b + 1 := ⟨acc' / 2, by omega⟩
      have hba : b * (2 * k + 1) = 2 * b * k + b := by
        calc b * (2 * k + 1)
            = b * (2 * k) + b * 1 := by rw [Int.mul_add]
          _ = b * (2 * k) + b := by rw [Int.mul_one]
          _ = (b * 2) * k + b := by rw [Int.mul_assoc]
          _ = (2 * b) * k + b := by rw [Int.mul_comm b 2]
          _ = 2 * b * k + b := by rw [Int.mul_assoc]
      have hprod : acc' * P = 8 * (2 * b * k + b + k) + 4 := by
        rw [hb, hk]
        have h24 : (2 : Int) * 4 = 8 := by decide
        calc (2 * b + 1) * (8 * k + 4)
            = (2 * b + 1) * (4 * (2 * k + 1)) := by
              have : (8 : Int) * k + 4 = 4 * (2 * k + 1) := by omega
              rw [this]
          _ = 2 * b * (4 * (2 * k + 1)) + 1 * (4 * (2 * k + 1)) := by rw [Int.add_mul]
          _ = 8 * b * (2 * k + 1) + 4 * (2 * k + 1) := by
              have h1 : (2 : Int) * b * (4 * (2 * k + 1)) = 8 * b * (2 * k + 1) := by
                have : (2 : Int) * b * 4 = 8 * b := by
                  rw [Int.mul_assoc 2 b 4, Int.mul_comm b 4, ← Int.mul_assoc, h24]
                rw [← Int.mul_assoc, this, Int.mul_assoc]
              have h2 : (1 : Int) * (4 * (2 * k + 1)) = 4 * (2 * k + 1) := by rw [Int.one_mul]
              rw [h1, h2]
          _ = 8 * (b * (2 * k + 1)) + (8 * k + 4) := by
              have : (4 : Int) * (2 * k + 1) = 8 * k + 4 := by omega
              rw [this, Int.mul_assoc]
          _ = 8 * (b * (2 * k + 1)) + 8 * k + 4 := by rw [← Int.add_assoc]
          _ = 8 * (2 * b * k + b) + 8 * k + 4 := by rw [hba]
          _ = 8 * (2 * b * k + b + k) + 4 := by
              have : 8 * (2 * b * k + b) + 8 * k = 8 * (2 * b * k + b + k) := by
                calc 8 * (2 * b * k + b) + 8 * k
                    = 8 * ((2 * b * k + b) + k) := by rw [← Int.mul_add]
                  _ = 8 * (2 * b * k + b + k) := by rfl
              rw [this]
      have g :
          acc' * P + Q - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) + 1)
            = (Q - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) + 1) + 4 * (acc' % 2))
              + 8 * (2 * b * k + b + k) := by
        rw [hprod, hr]; omega
      rw [g, Int.add_mul_emod_self_left]

theorem kappa_mod_eight_rem8_m2 (B L n0 : Nat)
    (hm : 3 < topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 8)
    (hm2 : topFact (blockInt B L n0) % 4 = 2) :
    ∃ acc', kappa.loop (topFact (blockInt B L n0)) (topFact (blockInt B L n0))
          (blockInt B L n0) n0 =
        kappa.loop (topFact (blockInt B L n0)) 3 8 acc' ∧
      kappa B L n0 % 8
        = (loopAdd (topFact (blockInt B L n0)) 3 8
            - (2 * n0 * topFact (blockInt B L n0) + 1)
            + 4 * (acc' % 2)) % 8 :=
  kappa_mod_eight_of_P_eq_four B L n0 8 hm hrem
    (loopMul_rem8_eq_four_mod8 _ hm2)

theorem kappa_mod_eight_rem16_even (B L n0 : Nat)
    (hm : 3 < topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 16)
    (hme : topFact (blockInt B L n0) % 2 = 0) :
    ∃ acc', kappa.loop (topFact (blockInt B L n0)) (topFact (blockInt B L n0))
          (blockInt B L n0) n0 =
        kappa.loop (topFact (blockInt B L n0)) 3 16 acc' ∧
      kappa B L n0 % 8
        = (loopAdd (topFact (blockInt B L n0)) 3 16
            - (2 * n0 * topFact (blockInt B L n0) + 1)
            + 4 * (acc' % 2)) % 8 :=
  kappa_mod_eight_of_P_eq_four B L n0 16 hm hrem
    (loopMul_rem16_eq_four_mod8_even _ hme)

/-! ### 6p′. Rem-8 odd-m micro-rung + 6q/6r. Mod-8 certificates + leak law

For odd m ≥ 5 the peeled accumulator is even, so rem 8 closes mod 8 for every
odd m (not only m ≡ 3 mod 4).  Collision certificates then force
(κ_a ⊕ κ_b) ≡ (T_a ⊕ T_b) (mod 8); on closed rem slices at phase 0, a%8 ≠ b%8
kills the pair.  Leak classes (rem 8 m≡2 mod 4, rem 16 even) reduce to P₃≡4
and κ ≡ base + 4·(acc'%2) (mod 8).
-/

/-! Rem-8 odd-m + mod-8 collision certificates. -/

private theorem odd_m_succ_even (m : Nat) (hm : m % 2 = 1) :
    ((m : Int) + 1) % 2 = 0 := by
  have : (m : Int) % 2 = 1 := by exact_mod_cast hm
  omega

private theorem step_u_mod2 (m c j : Nat) (hm : m % 2 = 1) :
    (((m : Int) + 1) * c + j + 1) % 2 = ((j : Int) + 1) % 2 := by
  have hm1 := odd_m_succ_even m hm
  have hmul : (((m : Int) + 1) * (c : Int)) % 2 = 0 := by
    rw [Int.mul_emod, hm1, Int.zero_mul, Int.zero_emod]
  have hform : (((m : Int) + 1) * c + j + 1) =
      (((m : Int) + 1) * c) + ((j : Int) + 1) := by omega
  rw [hform, Int.add_emod, hmul, Int.zero_add, Int.emod_emod]

theorem loop_split_even_acc (m : Nat) :
    ∀ n rem (acc : Int),
      m % 2 = 1 → 5 ≤ n →
        ∃ acc', kappa.loop m n rem acc =
            kappa.loop m 3 (rem % fact 4) acc' ∧ acc' % 2 = 0
  | 0, _, _, _, hn => absurd hn (by omega)
  | 1, _, _, _, hn => absurd hn (by omega)
  | 2, _, _, _, hn => absurd hn (by omega)
  | 3, _, _, _, hn => absurd hn (by omega)
  | 4, _, _, _, hn => absurd hn (by omega)
  | k + 1, rem, acc, hm, hn => by
    have hk4 : 4 ≤ k := by omega
    by_cases h4 : k = 4
    · subst h4
      have hstep5 :
          kappa.loop m 5 rem acc =
            kappa.loop m 4 (rem - rem / fact 5 * fact 5)
              (acc * (((m : Int) + 1) * ↑(rem / fact 5) + 5 + 1) + 1) := rfl
      rw [hstep5, ← Nat.mod_eq_sub_div_mul]
      have hu5 :
          (((m : Int) + 1) * ↑(rem / fact 5) + 5 + 1) % 2 = 0 := by
        simpa using step_u_mod2 m (rem / fact 5) 5 hm
      have hacc5 :
          (acc * (((m : Int) + 1) * ↑(rem / fact 5) + 5 + 1) + 1) % 2 = 1 := by
        rw [Int.add_emod, Int.mul_emod, hu5, Int.mul_zero, Int.zero_emod, Int.zero_add]
        decide
      have hstep4 :
          kappa.loop m 4 (rem % fact 5)
              (acc * (((m : Int) + 1) * ↑(rem / fact 5) + 5 + 1) + 1) =
            kappa.loop m 3
              ((rem % fact 5) - (rem % fact 5) / fact 4 * fact 4)
              ((acc * (((m : Int) + 1) * ↑(rem / fact 5) + 5 + 1) + 1) *
                (((m : Int) + 1) * ↑((rem % fact 5) / fact 4) + 4 + 1) + 1) := rfl
      rw [hstep4, ← Nat.mod_eq_sub_div_mul]
      have hu4 :
          (((m : Int) + 1) * ↑((rem % fact 5) / fact 4) + 4 + 1) % 2 = 1 := by
        simpa using step_u_mod2 m ((rem % fact 5) / fact 4) 4 hm
      have hacc4 :
          ((acc * (((m : Int) + 1) * ↑(rem / fact 5) + 5 + 1) + 1) *
              (((m : Int) + 1) * ↑((rem % fact 5) / fact 4) + 4 + 1) + 1) % 2 = 0 := by
        rw [Int.add_emod, Int.mul_emod, hacc5, hu4]; decide
      have hmod : (rem % fact 5) % fact 4 = rem % fact 4 := by
        rw [show fact 5 = 120 from rfl, show fact 4 = 24 from rfl]
        exact Nat.mod_mod_of_dvd rem ⟨5, rfl⟩
      refine ⟨_, by rw [hmod], hacc4⟩
    · have hk5 : 5 ≤ k := by omega
      have hstep :
          kappa.loop m (k + 1) rem acc =
            kappa.loop m k (rem - rem / fact (k + 1) * fact (k + 1))
              (acc * (((m : Int) + 1) * ↑(rem / fact (k + 1)) + (k + 1) + 1) + 1) := rfl
      rw [hstep, ← Nat.mod_eq_sub_div_mul]
      obtain ⟨acc2, hloop, heven⟩ :=
        loop_split_even_acc m k (rem % fact (k + 1))
          (acc * (((m : Int) + 1) * ↑(rem / fact (k + 1)) + (k + 1) + 1) + 1)
          hm hk5
      refine ⟨acc2, ?_, heven⟩
      rw [hloop, Nat.mod_mod_of_dvd rem (fact_dvd_fact (by omega : 4 ≤ k + 1))]

theorem loopMul_four_dvd_rem8_any (m : Nat) : (4 : Int) ∣ loopMul m 3 8 := by
  obtain ⟨hP, _⟩ := loop_three_PQ m 8
  have h2 : uVal m 8 2 = (m : Int) + 5 := by
    simp only [uVal, show fact 3 = 6 from rfl, show (8 : Nat) / 6 = 1 from rfl]
    push_cast; omega
  have h1 : uVal m (8 % fact 3) 1 = (m : Int) + 4 := by
    simp only [uVal, show fact 2 = 2 from rfl, show fact 3 = 6 from rfl,
      show (8 : Nat) % 6 = 2 from rfl, show (2 : Nat) / 2 = 1 from rfl]
    push_cast; omega
  have h0 : uVal m (8 % fact 3 % fact 2) 0 = 2 := by
    simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, show fact 3 = 6 from rfl,
      show (8 : Nat) % 6 = 2 from rfl, show (2 : Nat) % 2 = 0 from rfl, Nat.div_one]
    push_cast; omega
  rw [hP, h2, h1, h0]
  rcases Nat.mod_two_eq_zero_or_one (m + 4) with he | _ho
  · obtain ⟨a, ha⟩ : ∃ a, m + 4 = 2 * a := ⟨(m + 4) / 2, by omega⟩
    have hx : ((m : Int) + 4) * 2 = 4 * (a : Int) := by
      have h' : (m : Int) + 4 = 2 * (a : Int) := by exact_mod_cast ha
      rw [h']; omega
    refine ⟨((m : Int) + 5) * (a : Int), ?_⟩
    rw [hx]
    calc ((m : Int) + 5) * (4 * (a : Int))
        = ((m : Int) + 5) * 4 * (a : Int) := by rw [← Int.mul_assoc]
      _ = 4 * ((m : Int) + 5) * (a : Int) := by rw [Int.mul_comm ((m : Int) + 5) 4]
      _ = 4 * (((m : Int) + 5) * (a : Int)) := by rw [Int.mul_assoc]
  · have : (m + 5) % 2 = 0 := by omega
    obtain ⟨a, ha⟩ : ∃ a, m + 5 = 2 * a := ⟨(m + 5) / 2, by omega⟩
    have hx : (m : Int) + 5 = 2 * (a : Int) := by exact_mod_cast ha
    refine ⟨(a : Int) * ((m : Int) + 4), ?_⟩
    rw [hx]
    calc (2 * (a : Int)) * (((m : Int) + 4) * 2)
        = (2 * (a : Int)) * (2 * ((m : Int) + 4)) := by rw [Int.mul_comm _ 2]
      _ = 2 * (a : Int) * 2 * ((m : Int) + 4) := by rw [← Int.mul_assoc]
      _ = (2 * (a : Int) * 2) * ((m : Int) + 4) := by rw [Int.mul_assoc]
      _ = (2 * 2 * (a : Int)) * ((m : Int) + 4) := by
          have : (2 : Int) * (a : Int) * 2 = 2 * 2 * (a : Int) := by
            rw [Int.mul_assoc 2 (a : Int) 2, Int.mul_comm (a : Int) 2, ← Int.mul_assoc]
          rw [this]
      _ = (4 * (a : Int)) * ((m : Int) + 4) := by rfl
      _ = 4 * ((a : Int) * ((m : Int) + 4)) := by rw [Int.mul_assoc]

theorem kappa_mod_eight_rem8_odd (B L n0 : Nat)
    (hm : 3 < topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 8)
    (hmodd : topFact (blockInt B L n0) % 2 = 1) :
    kappa B L n0 % 8
      = (loopAdd (topFact (blockInt B L n0)) 3 8
          - (2 * n0 * topFact (blockInt B L n0) + 1)) % 8 := by
  have hm5 : 5 ≤ topFact (blockInt B L n0) := by omega
  unfold kappa
  simp only
  obtain ⟨acc', hsplit, heven⟩ :=
    loop_split_even_acc (topFact (blockInt B L n0)) (topFact (blockInt B L n0))
      (blockInt B L n0) (n0 : Int) hmodd hm5
  rw [hsplit, loop_eq]
  have h24 : blockInt B L n0 % fact 4 = blockInt B L n0 % 24 := by
    rw [show fact 4 = 24 from rfl]
  rw [h24, hrem]
  obtain ⟨k, hk⟩ := loopMul_four_dvd_rem8_any (topFact (blockInt B L n0))
  obtain ⟨b, hb⟩ := (Int.dvd_iff_emod_eq_zero (a := (2 : Int)) (b := acc')).mpr heven
  have hprod :
      acc' * loopMul (topFact (blockInt B L n0)) 3 8 = 8 * (b * k) := by
    rw [hb, hk]
    calc (2 * b) * (4 * k)
        = 2 * b * 4 * k := by rw [← Int.mul_assoc]
      _ = (2 * b * 4) * k := by rw [Int.mul_assoc]
      _ = (2 * 4 * b) * k := by
          have : (2 : Int) * b * 4 = 2 * 4 * b := by
            rw [Int.mul_assoc 2 b 4, Int.mul_comm b 4, ← Int.mul_assoc]
          rw [this]
      _ = (8 * b) * k := by rfl
      _ = 8 * (b * k) := by rw [Int.mul_assoc]
  rw [hprod]
  have hflat :
      8 * (b * k) + loopAdd (topFact (blockInt B L n0)) 3 8
          - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) + 1)
        = (loopAdd (topFact (blockInt B L n0)) 3 8
            - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) + 1))
          + 8 * (b * k) := by omega
  rw [hflat, Int.add_mul_emod_self_left]

theorem kappa_mod_eight_rem8_odd_simp (B L n0 : Nat)
    (hm : 3 < topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 8)
    (hmodd : topFact (blockInt B L n0) % 2 = 1) :
    kappa B L n0 % 8
      = (2 * (topFact (blockInt B L n0) : Int) + 10
          - 2 * (n0 : Int) * (topFact (blockInt B L n0) : Int)) % 8 := by
  have h := kappa_mod_eight_rem8_odd B L n0 hm hrem hmodd
  rw [loopAdd_rem8_eq] at h
  have : ((2 : Int) * ↑(topFact (blockInt B L n0)) + 11)
        - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) + 1)
      = 2 * ↑(topFact (blockInt B L n0)) + 10
          - 2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) := by omega
  rwa [this] at h

/-! ### Mod-8 collision certificates -/

theorem kappa_toNat_mod8 (B L n0 : Nat) :
    (kappa B L n0).toNat % 8 = (kappa B L n0 % 8).toNat := by
  have heq : ((kappa B L n0).toNat : Int) = kappa B L n0 :=
    Int.toNat_of_nonneg (kappa_nonneg B L n0)
  have hk : kappa B L n0 % 8 = 0 ∨ kappa B L n0 % 8 = 1 ∨
      kappa B L n0 % 8 = 2 ∨ kappa B L n0 % 8 = 3 ∨
      kappa B L n0 % 8 = 4 ∨ kappa B L n0 % 8 = 5 ∨
      kappa B L n0 % 8 = 6 ∨ kappa B L n0 % 8 = 7 := by omega
  rcases hk with hk | hk | hk | hk | hk | hk | hk | hk
  all_goals
    have hnat : (kappa B L n0).toNat % 8 = (kappa B L n0 % 8).toNat := by
      rw [← Int.natCast_inj, Int.natCast_emod, heq]; simp [hk]
    simpa [hk] using hnat

theorem digest_mod8 (B L n0 : Nat) (h0 : L ≠ 0) :
    XorFinite.digest B (L, n0) % 8
      = tiledMask L n0 (hexLen (kappa B L n0).toNat) % 8
          ^^^ (kappa B L n0).toNat % 8 := by
  simpa using digest_low_bits B L n0 3 h0

theorem xor_mod_swap (ta tb ka kb : Nat)
    (h : ta ^^^ ka = tb ^^^ kb) :
    ka ^^^ kb = ta ^^^ tb := by
  have h2 : (ta ^^^ ka) ^^^ (ka ^^^ tb) = (tb ^^^ kb) ^^^ (ka ^^^ tb) := by rw [h]
  have hl : (ta ^^^ ka) ^^^ (ka ^^^ tb) = ta ^^^ tb := by
    calc (ta ^^^ ka) ^^^ (ka ^^^ tb)
        = ta ^^^ (ka ^^^ (ka ^^^ tb)) := by rw [Nat.xor_assoc]
      _ = ta ^^^ ((ka ^^^ ka) ^^^ tb) := by rw [← Nat.xor_assoc ka ka tb]
      _ = ta ^^^ (0 ^^^ tb) := by rw [Nat.xor_self]
      _ = ta ^^^ tb := by rw [Nat.zero_xor]
  have hr : (tb ^^^ kb) ^^^ (ka ^^^ tb) = ka ^^^ kb := by
    calc (tb ^^^ kb) ^^^ (ka ^^^ tb)
        = tb ^^^ (kb ^^^ (ka ^^^ tb)) := by rw [Nat.xor_assoc]
      _ = tb ^^^ (kb ^^^ (tb ^^^ ka)) := by rw [Nat.xor_comm ka tb]
      _ = tb ^^^ ((kb ^^^ tb) ^^^ ka) := by rw [← Nat.xor_assoc kb tb ka]
      _ = tb ^^^ ((tb ^^^ kb) ^^^ ka) := by rw [Nat.xor_comm kb tb]
      _ = (tb ^^^ (tb ^^^ kb)) ^^^ ka := by rw [← Nat.xor_assoc]
      _ = ((tb ^^^ tb) ^^^ kb) ^^^ ka := by rw [← Nat.xor_assoc tb tb kb]
      _ = (0 ^^^ kb) ^^^ ka := by rw [Nat.xor_self]
      _ = kb ^^^ ka := by rw [Nat.zero_xor]
      _ = ka ^^^ kb := by rw [Nat.xor_comm]
  rw [hl, hr] at h2
  exact h2.symm

theorem xor_mod8_swap (ta tb ka kb : Nat)
    (h : ta % 8 ^^^ ka % 8 = tb % 8 ^^^ kb % 8) :
    ka % 8 ^^^ kb % 8 = ta % 8 ^^^ tb % 8 :=
  xor_mod_swap _ _ _ _ h

theorem collision_forces_mod8_xor (B L a b : Nat) (h0 : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (h : XorFinite.digest B (L, a) = XorFinite.digest B (L, b)) :
    (kappa B L a).toNat % 8 ^^^ (kappa B L b).toNat % 8
      = tiledMask L a (hexLen (kappa B L a).toNat) % 8
          ^^^ tiledMask L b (hexLen (kappa B L a).toNat) % 8 := by
  have ha := digest_mod8 B L a h0
  have hb := digest_mod8 B L b h0
  have hbit : XorFinite.digest B (L, a) % 8 = XorFinite.digest B (L, b) % 8 := by rw [h]
  rw [ha, hb, ← hw] at hbit
  exact xor_mod8_swap _ _ _ _ hbit

theorem mod8_xor_no_collision (B L a b : Nat) (h0 : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hdis :
      ((kappa B L a).toNat % 8 ^^^ (kappa B L b).toNat % 8) ≠
        (tiledMask L a (hexLen (kappa B L a).toNat) % 8 ^^^
          tiledMask L b (hexLen (kappa B L a).toNat) % 8)) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  intro h
  exact hdis (collision_forces_mod8_xor B L a b h0 hw h)

/-- Rem-0: κ.toNat % 8 equals (−2 n₀ m % 8).toNat. -/
theorem kappa_toNat_mod8_rem0 (B L n0 : Nat)
    (hm : 3 < topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 0) :
    (kappa B L n0).toNat % 8 =
      ((-(2 * (n0 : Int) * (topFact (blockInt B L n0) : Int))) % 8).toNat := by
  rw [kappa_toNat_mod8, kappa_mod_eight_rem0_simp B L n0 hm hrem]

theorem kappa_toNat_mod8_rem16_odd (B L n0 : Nat)
    (hm : 3 < topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 16)
    (hmodd : topFact (blockInt B L n0) % 2 = 1) :
    (kappa B L n0).toNat % 8 =
      ((-(2 * (n0 : Int) * (topFact (blockInt B L n0) : Int))) % 8).toNat := by
  rw [kappa_toNat_mod8, kappa_mod_eight_rem16_odd_simp B L n0 hm hrem hmodd]

theorem kappa_toNat_mod8_rem8_odd (B L n0 : Nat)
    (hm : 3 < topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 8)
    (hmodd : topFact (blockInt B L n0) % 2 = 1) :
    (kappa B L n0).toNat % 8 =
      ((2 * (topFact (blockInt B L n0) : Int) + 10
          - 2 * (n0 : Int) * (topFact (blockInt B L n0) : Int)) % 8).toNat := by
  rw [kappa_toNat_mod8, kappa_mod_eight_rem8_odd_simp B L n0 hm hrem hmodd]


theorem kappa_toNat_mod8_rem8_mod4 (B L n0 : Nat)
    (hm : 3 < topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 8)
    (hm4 : topFact (blockInt B L n0) % 4 = 0 ∨ topFact (blockInt B L n0) % 4 = 3) :
    (kappa B L n0).toNat % 8 =
      ((2 * (topFact (blockInt B L n0) : Int) + 10
          - 2 * (n0 : Int) * (topFact (blockInt B L n0) : Int)) % 8).toNat := by
  rw [kappa_toNat_mod8, kappa_mod_eight_rem8_mod4_simp B L n0 hm hrem hm4]

private theorem eight_dvd_sixteen_pow (n : Nat) (hn : 1 ≤ n) : 8 ∣ 16 ^ n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 1 := ⟨n - 1, by omega⟩
  -- 16^(k+1) = 16 * 16^k = (2*8) * 16^k
  rw [Nat.pow_succ]
  exact ⟨2 * 16 ^ k, by omega⟩

private theorem xor_eq_zero_eq (x y : Nat) (h : x ^^^ y = 0) : x = y := by
  -- x ^^^ y = 0 ⇒ x = x ^^^ 0 = x ^^^ (x ^^^ y) = (x ^^^ x) ^^^ y = y
  calc x = x ^^^ 0 := by rw [Nat.xor_zero]
    _ = x ^^^ (x ^^^ y) := by rw [h]
    _ = (x ^^^ x) ^^^ y := by rw [← Nat.xor_assoc]
    _ = 0 ^^^ y := by rw [Nat.xor_self]
    _ = y := by rw [Nat.zero_xor]

/-- Any-phase helper: same κ mod 8 and disagreeing tile%8 ⇒ no collision. -/
theorem same_kappa_mod8_tile_no_collision (B L a b : Nat) (h0 : L ≠ 0)
    (hsame : (kappa B L a).toNat % 8 = (kappa B L b).toNat % 8)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (htile : tiledMask L a (hexLen (kappa B L a).toNat) % 8 ≠
      tiledMask L b (hexLen (kappa B L a).toNat) % 8) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  refine mod8_xor_no_collision B L a b h0 hw ?_
  rw [hsame, Nat.xor_self]
  intro hxor
  exact htile (xor_eq_zero_eq _ _ hxor.symm)

/-- Phase-0 coverage helper: same κ mod 8 and a%8 ≠ b%8 ⇒ no collision. -/
theorem same_kappa_mod8_phase0_no_collision (B L a b : Nat)
    (h0 : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hsame : (kappa B L a).toNat % 8 = (kappa B L b).toNat % 8)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hp : 2 * L ∣ hexLen (kappa B L a).toNat)
    (hpar : a % 8 ≠ b % 8) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  refine same_kappa_mod8_tile_no_collision B L a b h0 hsame hw ?_
  have h256 : (256 : Nat) ^ L = 16 ^ (2 * L) := by
    rw [show (256 : Nat) = 16 ^ 2 from rfl, ← Nat.pow_mul]
  have hdv : 8 ∣ 16 ^ (2 * L) := eight_dvd_sixteen_pow (2 * L) (by omega)
  have hw2b : 2 * L ≤ hexLen (kappa B L b).toNat := by omega
  have hTb :
      tiledMask L b (hexLen (kappa B L a).toNat) =
        tiledMask L b (hexLen (kappa B L b).toNat) := by rw [hw]
  rw [← Nat.mod_mod_of_dvd (tiledMask L a _) hdv,
    ← Nat.mod_mod_of_dvd (tiledMask L b _) hdv, hTb,
    tiledMask_low L a _ (by rw [← h256]; exact ha) hp hw2,
    tiledMask_low L b _ (by rw [← h256]; exact hb) (by rwa [← hw]) hw2b]
  exact hpar

/-- φ ≥ 1 ⇒ tile % 8 equals the high-φ hex digits of the message % 8. -/
theorem tiledMask_mod8_of_rot_pos (L n w : Nat) (hL0 : L ≠ 0)
    (hn : n < 16 ^ (2 * L)) (hw2 : 2 * L ≤ w)
    (hφ : 1 ≤ w % (2 * L)) :
    tiledMask L n w % 8
      = (n / 16 ^ (2 * L - w % (2 * L))) % 8 := by
  have hrot := tiledMask_low_rot L n w hL0 hn hw2
  have hdv : 8 ∣ 16 ^ (2 * L) := eight_dvd_sixteen_pow (2 * L) (by omega)
  have hlow : tiledMask L n w % 8 = (tiledMask L n w % 16 ^ (2 * L)) % 8 :=
    (Nat.mod_mod_of_dvd _ hdv).symm
  rw [hlow, hrot]
  obtain ⟨t, ht⟩ : ∃ t, w % (2 * L) = t + 1 := ⟨w % (2 * L) - 1, by omega⟩
  have h8 : 16 ^ (w % (2 * L)) = 8 * (2 * 16 ^ t) := by
    rw [ht, Nat.pow_succ, Nat.mul_comm]; omega
  rw [h8, ht]
  have hmul :
      (n % 16 ^ (2 * L - (t + 1))) * (8 * (2 * 16 ^ t))
        = 8 * ((n % 16 ^ (2 * L - (t + 1))) * (2 * 16 ^ t)) := by
    rw [Nat.mul_left_comm (n % 16 ^ (2 * L - (t + 1))) 8]
  rw [hmul, Nat.add_comm, Nat.add_mul_mod_self_left]

/-- **Non-phase-0 (φ≥1) mod-8 certificate.** Same κ%8 + disagreeing high-hex %8. -/
theorem same_kappa_mod8_rot_pos_no_collision (B L a b : Nat) (h0 : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hsame : (kappa B L a).toNat % 8 = (kappa B L b).toNat % 8)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hφ : 1 ≤ hexLen (kappa B L a).toNat % (2 * L))
    (hpar :
      (a / 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))) % 8 ≠
        (b / 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))) % 8) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  refine same_kappa_mod8_tile_no_collision B L a b h0 hsame hw ?_
  have h256 : (256 : Nat) ^ L = 16 ^ (2 * L) := by
    rw [show (256 : Nat) = 16 ^ 2 from rfl, ← Nat.pow_mul]
  have hφb : 1 ≤ hexLen (kappa B L b).toNat % (2 * L) := by rwa [← hw]
  have hw2b : 2 * L ≤ hexLen (kappa B L b).toNat := by omega
  have hTb :
      tiledMask L b (hexLen (kappa B L a).toNat) =
        tiledMask L b (hexLen (kappa B L b).toNat) := by rw [hw]
  rw [hTb, tiledMask_mod8_of_rot_pos L a _ h0 (by rw [← h256]; exact ha) hw2 hφ,
    tiledMask_mod8_of_rot_pos L b _ h0 (by rw [← h256]; exact hb) hw2b hφb]
  have hφeq : hexLen (kappa B L b).toNat % (2 * L) =
      hexLen (kappa B L a).toNat % (2 * L) := by rw [hw]
  rw [hφeq]
  exact hpar

/-- Phase-0 rem-0 certificate: same −2n₀m mod 8 and a%8 ≠ b%8 ⇒ no collision. -/
theorem rem0_phase0_mod8_no_collision (B L a b : Nat)
    (h0 : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hma : 3 < topFact (blockInt B L a))
    (hmb : 3 < topFact (blockInt B L b))
    (hrema : blockInt B L a % 24 = 0)
    (hremb : blockInt B L b % 24 = 0)
    (hsame :
      ((-(2 * (a : Int) * (topFact (blockInt B L a) : Int))) % 8).toNat =
        ((-(2 * (b : Int) * (topFact (blockInt B L b) : Int))) % 8).toNat)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hp : 2 * L ∣ hexLen (kappa B L a).toNat)
    (hpar : a % 8 ≠ b % 8) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  refine same_kappa_mod8_phase0_no_collision B L a b h0 ha hb ?_ hw hw2 hp hpar
  rw [kappa_toNat_mod8_rem0 B L a hma hrema, kappa_toNat_mod8_rem0 B L b hmb hremb,
    hsame]


/-- Phase-0 rem-16 odd: same −2n₀m mod 8 and a%8 ≠ b%8 ⇒ no collision. -/
theorem rem16_odd_phase0_mod8_no_collision (B L a b : Nat)
    (h0 : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hma : 3 < topFact (blockInt B L a))
    (hmb : 3 < topFact (blockInt B L b))
    (hrema : blockInt B L a % 24 = 16)
    (hremb : blockInt B L b % 24 = 16)
    (hmoda : topFact (blockInt B L a) % 2 = 1)
    (hmodb : topFact (blockInt B L b) % 2 = 1)
    (hsame :
      ((-(2 * (a : Int) * (topFact (blockInt B L a) : Int))) % 8).toNat =
        ((-(2 * (b : Int) * (topFact (blockInt B L b) : Int))) % 8).toNat)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hp : 2 * L ∣ hexLen (kappa B L a).toNat)
    (hpar : a % 8 ≠ b % 8) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  refine same_kappa_mod8_phase0_no_collision B L a b h0 ha hb ?_ hw hw2 hp hpar
  rw [kappa_toNat_mod8_rem16_odd B L a hma hrema hmoda,
    kappa_toNat_mod8_rem16_odd B L b hmb hremb hmodb, hsame]

/-- Phase-0 rem-8 odd. -/
theorem rem8_odd_phase0_mod8_no_collision (B L a b : Nat)
    (h0 : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hma : 3 < topFact (blockInt B L a))
    (hmb : 3 < topFact (blockInt B L b))
    (hrema : blockInt B L a % 24 = 8)
    (hremb : blockInt B L b % 24 = 8)
    (hmoda : topFact (blockInt B L a) % 2 = 1)
    (hmodb : topFact (blockInt B L b) % 2 = 1)
    (hsame :
      ((2 * (topFact (blockInt B L a) : Int) + 10
          - 2 * (a : Int) * (topFact (blockInt B L a) : Int)) % 8).toNat =
        ((2 * (topFact (blockInt B L b) : Int) + 10
          - 2 * (b : Int) * (topFact (blockInt B L b) : Int)) % 8).toNat)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hp : 2 * L ∣ hexLen (kappa B L a).toNat)
    (hpar : a % 8 ≠ b % 8) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  refine same_kappa_mod8_phase0_no_collision B L a b h0 ha hb ?_ hw hw2 hp hpar
  rw [kappa_toNat_mod8_rem8_odd B L a hma hrema hmoda,
    kappa_toNat_mod8_rem8_odd B L b hmb hremb hmodb, hsame]

/-- Phase-0 rem-8 with m ≡ 0 or 3 (mod 4). -/
theorem rem8_mod4_phase0_mod8_no_collision (B L a b : Nat)
    (h0 : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hma : 3 < topFact (blockInt B L a))
    (hmb : 3 < topFact (blockInt B L b))
    (hrema : blockInt B L a % 24 = 8)
    (hremb : blockInt B L b % 24 = 8)
    (hm4a : topFact (blockInt B L a) % 4 = 0 ∨ topFact (blockInt B L a) % 4 = 3)
    (hm4b : topFact (blockInt B L b) % 4 = 0 ∨ topFact (blockInt B L b) % 4 = 3)
    (hsame :
      ((2 * (topFact (blockInt B L a) : Int) + 10
          - 2 * (a : Int) * (topFact (blockInt B L a) : Int)) % 8).toNat =
        ((2 * (topFact (blockInt B L b) : Int) + 10
          - 2 * (b : Int) * (topFact (blockInt B L b) : Int)) % 8).toNat)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hp : 2 * L ∣ hexLen (kappa B L a).toNat)
    (hpar : a % 8 ≠ b % 8) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  refine same_kappa_mod8_phase0_no_collision B L a b h0 ha hb ?_ hw hw2 hp hpar
  rw [kappa_toNat_mod8_rem8_mod4 B L a hma hrema hm4a,
    kappa_toNat_mod8_rem8_mod4 B L b hmb hremb hm4b, hsame]


/-- When n₀ is odd, κ ≡ P + Q + 1 (mod 2). -/
theorem kappa_mod_two_odd_n0 (B L n0 : Nat) (h : n0 % 2 = 1) :
    kappa B L n0 % 2
      = (loopMul (topFact (blockInt B L n0)) (topFact (blockInt B L n0)) (blockInt B L n0)
          + loopAdd (topFact (blockInt B L n0)) (topFact (blockInt B L n0)) (blockInt B L n0)
          + 1) % 2 := by
  unfold kappa
  simp only
  rw [loop_eq]
  generalize hP :
    loopMul (topFact (blockInt B L n0)) (topFact (blockInt B L n0)) (blockInt B L n0) = P
  generalize hQ :
    loopAdd (topFact (blockInt B L n0)) (topFact (blockInt B L n0)) (blockInt B L n0) = Q
  have hn : (n0 : Int) % 2 = 1 := by exact_mod_cast h
  have hnform : (n0 : Int) = 2 * ((n0 : Int) / 2) + 1 := by
    have := Int.emod_def (n0 : Int) 2; omega
  rw [hnform]
  generalize hm : (topFact (blockInt B L n0) : Int) = m
  have hL :
      (2 * ((n0 : Int) / 2) + 1) * P + Q - (2 * (2 * ((n0 : Int) / 2) + 1) * m + 1)
        = 2 * (((n0 : Int) / 2) * P - (2 * ((n0 : Int) / 2) + 1) * m) + (P + Q - 1) := by
    have h1 := Int.add_mul (2 * ((n0 : Int) / 2)) 1 P
    have h2 : (2 * ((n0 : Int) / 2)) * P = 2 * (((n0 : Int) / 2) * P) := by rw [Int.mul_assoc]
    have h3 : (2 : Int) * (2 * ((n0 : Int) / 2) + 1) * m
        = 2 * ((2 * ((n0 : Int) / 2) + 1) * m) := by rw [Int.mul_assoc]
    rw [h1, Int.one_mul, h2, h3]
    omega
  rw [hL, Int.add_emod, Int.mul_emod_right]
  omega

/-! ## 6m. Leading-odd UniqueVal parity

Q = 1 + u₁ + u₁u₂ + ⋯.  If the first even UniqueVal is at 1-based index r, every
prefix product through that step is even, so Q ≡ r (mod 2) and P is even.  Combined
with `kappa_mod_two_odd_n0`, odd n₀ forces κ ≡ r + 1 ≡ (# leading odds) (mod 2). -/

/-- The `n` lowest UniqueVals (from rem) are all odd. -/
def allOddU (m : Nat) : Nat → Nat → Prop
  | 0, _ => True
  | k + 1, rem => uVal m rem k % 2 = 1 ∧ allOddU m k (rem % fact (k + 1))

/-- If every UniqueVal among the last `n` steps is odd, then P is odd and Q ≡ n (mod 2). -/
theorem loop_of_all_odd (m : Nat) : ∀ n rem,
    allOddU m n rem →
    loopMul m n rem % 2 = 1 ∧ loopAdd m n rem % 2 = (n : Int) % 2
  | 0, rem, _ => by simp [loopMul, loopAdd]
  | k + 1, rem, h => by
    obtain ⟨hu, hrest⟩ := h
    obtain ⟨hP, hQ⟩ := loop_of_all_odd m k (rem % fact (k + 1)) hrest
    constructor
    · rw [loopMul_succ, Int.mul_emod, hu, hP]; decide
    · rw [loopAdd_succ, Int.add_emod, hP, hQ]
      have : ((k + 1 : Nat) : Int) % 2 = (1 + (k : Int) % 2) % 2 := by omega
      rw [this]

/-- First even UniqueVal at 1-based index `r` (UniqueVal at that step uses rem mod (r+1)!). -/
def firstEvenAt (m rem : Nat) : Nat → Prop
  | 0 => False
  | r + 1 =>
      allOddU m r (rem % fact (r + 1)) ∧
        uVal m (rem % fact (r + 2)) r % 2 = 0

theorem rem_lt_of_mod (rem n : Nat) : rem % fact (n + 1) < fact (n + 1) :=
  Nat.mod_lt _ (fact_pos _)

/-- If the first even UniqueVal is at index `r ≤ n` and rem < (n+1)!, then P is even
    and Q ≡ r (mod 2). -/
theorem loop_of_first_even (m : Nat) : ∀ n rem r,
    firstEvenAt m rem r → r ≤ n → rem < fact (n + 1) →
    loopMul m n rem % 2 = 0 ∧ loopAdd m n rem % 2 = (r : Int) % 2
  | 0, rem, r, hf, hle, _ => by
    cases r with | zero => exact False.elim hf | succ _ => omega
  | k + 1, rem, r, hf, hle, hrem => by
    cases r with
    | zero => exact False.elim hf
    | succ r' =>
      obtain ⟨hall, hu⟩ := hf
      by_cases heq : r' = k
      · subst heq
        have hrmod : rem % fact (r' + 2) = rem := Nat.mod_eq_of_lt hrem
        rw [hrmod] at hu
        have hOdd := loop_of_all_odd m r' (rem % fact (r' + 1)) hall
        rw [loopMul_succ, loopAdd_succ]
        constructor
        · rw [Int.mul_emod, hu, hOdd.1]; decide
        · rw [Int.add_emod, hOdd.1, hOdd.2]
          have : ((r' + 1 : Nat) : Int) % 2 = (1 + (r' : Int) % 2) % 2 := by omega
          omega
      · have hle' : r' + 1 ≤ k := by omega
        have hrem' : rem % fact (k + 1) < fact (k + 1) := rem_lt_of_mod rem k
        have hf' : firstEvenAt m (rem % fact (k + 1)) (r' + 1) := by
          refine ⟨?_, ?_⟩
          · have hmod : (rem % fact (k + 1)) % fact (r' + 1) = rem % fact (r' + 1) :=
              Nat.mod_mod_of_dvd rem (fact_dvd_fact (by omega : r' + 1 ≤ k + 1))
            rw [hmod]; exact hall
          · have hmod : (rem % fact (k + 1)) % fact (r' + 2) = rem % fact (r' + 2) :=
              Nat.mod_mod_of_dvd rem (fact_dvd_fact (by omega : r' + 2 ≤ k + 1))
            rw [hmod]; exact hu
        obtain ⟨hP, hQ⟩ :=
          loop_of_first_even m k (rem % fact (k + 1)) (r' + 1) hf' hle' hrem'
        rw [loopMul_succ, loopAdd_succ, Int.mul_emod, Int.add_emod, hP, hQ]
        constructor <;> omega

/-- When n₀ is even, κ ≡ Q + 1 (mod 2). -/
theorem kappa_mod_two_even_n0 (B L n0 : Nat) (h : n0 % 2 = 0) :
    kappa B L n0 % 2
      = (loopAdd (topFact (blockInt B L n0)) (topFact (blockInt B L n0)) (blockInt B L n0)
          + 1) % 2 := by
  unfold kappa
  simp only
  rw [loop_eq]
  generalize hP :
    loopMul (topFact (blockInt B L n0)) (topFact (blockInt B L n0)) (blockInt B L n0) = P
  generalize hQ :
    loopAdd (topFact (blockInt B L n0)) (topFact (blockInt B L n0)) (blockInt B L n0) = Q
  have hn : (n0 : Int) % 2 = 0 := by exact_mod_cast h
  have hnform : (n0 : Int) = 2 * ((n0 : Int) / 2) := by
    have := Int.emod_def (n0 : Int) 2; omega
  rw [hnform]
  generalize hm : (topFact (blockInt B L n0) : Int) = m
  have hL :
      (2 * ((n0 : Int) / 2)) * P + Q - (2 * (2 * ((n0 : Int) / 2)) * m + 1)
        = 2 * (((n0 : Int) / 2) * P - (2 * ((n0 : Int) / 2)) * m) + (Q - 1) := by
    have h1 : (2 * ((n0 : Int) / 2)) * P = 2 * (((n0 : Int) / 2) * P) := by rw [Int.mul_assoc]
    have h2 : (2 : Int) * (2 * ((n0 : Int) / 2)) * m
        = 2 * ((2 * ((n0 : Int) / 2)) * m) := by rw [Int.mul_assoc]
    rw [h1, h2]; omega
  rw [hL, Int.add_emod, Int.mul_emod_right]
  omega

/-- **Leading-odd law, all-odd case (odd n₀).**  Every UniqueVal odd ⇒ κ ≡ m (mod 2). -/
theorem kappa_parity_of_all_odd (B L n0 : Nat) (hn : n0 % 2 = 1)
    (hall : allOddU (topFact (blockInt B L n0)) (topFact (blockInt B L n0))
      (blockInt B L n0)) :
    kappa B L n0 % 2 = (topFact (blockInt B L n0) : Int) % 2 := by
  rw [kappa_mod_two_odd_n0 B L n0 hn]
  obtain ⟨hP, hQ⟩ := loop_of_all_odd _ _ _ hall
  generalize hPeq :
    loopMul (topFact (blockInt B L n0)) (topFact (blockInt B L n0)) (blockInt B L n0) = P
  generalize hQeq :
    loopAdd (topFact (blockInt B L n0)) (topFact (blockInt B L n0)) (blockInt B L n0) = Q
  rw [hPeq] at hP; rw [hQeq] at hQ
  have hsum : (P + Q + 1) % 2 = (P % 2 + Q % 2 + 1) % 2 := by
    have := Int.add_emod (P + Q) 1 2
    have := Int.add_emod P Q 2
    omega
  rw [hsum, hP, hQ]; omega

/-- **Leading-odd law, all-odd case (even n₀).**  Every UniqueVal odd ⇒ κ ≡ m + 1 (mod 2). -/
theorem kappa_parity_of_all_odd_even_n0 (B L n0 : Nat) (hn : n0 % 2 = 0)
    (hall : allOddU (topFact (blockInt B L n0)) (topFact (blockInt B L n0))
      (blockInt B L n0)) :
    kappa B L n0 % 2 = ((topFact (blockInt B L n0) : Int) + 1) % 2 := by
  rw [kappa_mod_two_even_n0 B L n0 hn]
  obtain ⟨_, hQ⟩ := loop_of_all_odd _ _ _ hall
  generalize hQeq :
    loopAdd (topFact (blockInt B L n0)) (topFact (blockInt B L n0)) (blockInt B L n0) = Q
  rw [hQeq] at hQ
  have hsum : (Q + 1) % 2 = (Q % 2 + 1) % 2 := by
    have := Int.add_emod Q 1 2; omega
  rw [hsum, hQ]; omega

/-- Odd m ⇒ u₀ = (m+1)·rem + 2 is even. -/
theorem uVal_even_of_odd_m (m rem : Nat) (hm : m % 2 = 1) :
    uVal m rem 0 % 2 = 0 := by
  unfold uVal
  simp only [show fact 1 = 1 from rfl, Nat.div_one]
  obtain ⟨a, rfl⟩ : ∃ a, m = 2 * a + 1 := ⟨m / 2, by omega⟩
  push_cast
  change ((2 * (a : Int) + 1 + 1) * ↑rem + 1 + 1) % 2 = 0
  have : ((2 * (a : Int) + 1 + 1) * ↑rem + 1 + 1)
      = 2 * (((a : Int) + 1) * ↑rem + 1) := by
    have h1 : (2 : Int) * ↑a + 1 + 1 = 2 * (↑a + 1) := by omega
    rw [h1, Int.mul_assoc]
    omega
  rw [this, Int.mul_emod_right]

/-- Even rem ⇒ u₀ even (any m). -/
theorem uVal_even_of_even_rem (m rem : Nat) (h : rem % 2 = 0) :
    uVal m rem 0 % 2 = 0 := by
  unfold uVal
  simp only [show fact 1 = 1 from rfl, Nat.div_one]
  obtain ⟨b, rfl⟩ : ∃ b, rem = 2 * b := ⟨rem / 2, by omega⟩
  push_cast
  change (((m : Int) + 1) * (2 * ↑b) + 1 + 1) % 2 = 0
  have : (((m : Int) + 1) * (2 * ↑b) + 1 + 1)
      = 2 * (((m : Int) + 1) * ↑b + 1) := by
    have h1 : ((m : Int) + 1) * (2 * ↑b) = 2 * (((m : Int) + 1) * ↑b) := by
      rw [← Int.mul_assoc, Int.mul_comm ((m : Int) + 1) 2, Int.mul_assoc]
    rw [h1]; omega
  rw [this, Int.mul_emod_right]

private theorem fact_succ_succ_even (n : Nat) : fact (n + 2) % 2 = 0 := by
  induction n with
  | zero => native_decide
  | succ n ih =>
    change (n + 3) * fact (n + 2) % 2 = 0
    rw [Nat.mul_mod, ih]; rfl

/-- Odd m ⇒ ¬ allOddU at any positive length (u₀ always even). -/
theorem not_allOddU_of_odd_m (m : Nat) (hm : m % 2 = 1) :
    ∀ n rem, ¬ allOddU m (n + 1) rem
  | 0, rem, h => by
    have ⟨hu, _⟩ := h
    have h0 := uVal_even_of_odd_m m rem hm
    rw [h0] at hu; cases hu
  | n + 1, rem, h => by
    have ⟨_, hrest⟩ := h
    exact not_allOddU_of_odd_m m hm n (rem % fact (n + 2)) hrest

/-- Even rem ⇒ ¬ allOddU at any positive length (u₀ even). -/
theorem not_allOddU_of_even_rem (m : Nat) :
    ∀ n rem, rem % 2 = 0 → ¬ allOddU m (n + 1) rem
  | 0, rem, hrem, h => by
    have ⟨hu, _⟩ := h
    have h0 := uVal_even_of_even_rem m rem hrem
    rw [h0] at hu; cases hu
  | n + 1, rem, hrem, h => by
    have ⟨_, hrest⟩ := h
    have hfact := fact_succ_succ_even n
    have hrem' : (rem % fact (n + 2)) % 2 = 0 := by
      obtain ⟨b, rfl⟩ : ∃ b, rem = 2 * b := ⟨rem / 2, by omega⟩
      obtain ⟨f, hf⟩ : ∃ f, fact (n + 2) = 2 * f := ⟨fact (n + 2) / 2, by omega⟩
      rw [hf, Nat.mul_mod_mul_left]
      omega
    exact not_allOddU_of_even_rem m n (rem % fact (n + 2)) hrem' hrest

/-- allOddU through m ≥ 1 ⇒ m even and rem odd. -/
theorem allOddU_full_implies (m rem : Nat) (hm : 0 < m)
    (hall : allOddU m m rem) :
    m % 2 = 0 ∧ rem % 2 = 1 := by
  obtain ⟨t, ht⟩ : ∃ t, m = t + 1 := ⟨m - 1, by omega⟩
  subst ht
  refine ⟨?_, ?_⟩
  · rcases Nat.mod_two_eq_zero_or_one (t + 1) with h | h
    · exact h
    · exact absurd hall (not_allOddU_of_odd_m (t + 1) h t rem)
  · rcases Nat.mod_two_eq_zero_or_one rem with h | h
    · exact absurd hall (not_allOddU_of_even_rem (t + 1) t rem h)
    · exact h

/-- Subtorus rem ∈ {0,8,16} ⇒ ¬ allOddU (N even). -/
theorem not_allOddU_subtorus_rem (m n rem : Nat)
    (hrem : rem = 0 ∨ rem = 8 ∨ rem = 16) :
    ¬ allOddU m (n + 1) rem := by
  have he : rem % 2 = 0 := by rcases hrem with h | h | h <;> simp [h]
  exact not_allOddU_of_even_rem m n rem he

/-- **Leading-odd law.**  First even UniqueVal at index r ⇒ κ ≡ r + 1 (mod 2), every n₀. -/
theorem kappa_parity_of_first_even (B L n0 r : Nat)
    (hf : firstEvenAt (topFact (blockInt B L n0)) (blockInt B L n0) r)
    (hle : r ≤ topFact (blockInt B L n0)) :
    kappa B L n0 % 2 = ((r : Int) + 1) % 2 := by
  obtain ⟨hP, hQ⟩ :=
    loop_of_first_even (topFact (blockInt B L n0)) (topFact (blockInt B L n0))
      (blockInt B L n0) r hf hle (topFact_lt _)
  generalize hPeq :
    loopMul (topFact (blockInt B L n0)) (topFact (blockInt B L n0)) (blockInt B L n0) = P
  generalize hQeq :
    loopAdd (topFact (blockInt B L n0)) (topFact (blockInt B L n0)) (blockInt B L n0) = Q
  rw [hPeq] at hP; rw [hQeq] at hQ
  by_cases hn : n0 % 2 = 1
  · rw [kappa_mod_two_odd_n0 B L n0 hn, hPeq, hQeq]
    have hsum : (P + Q + 1) % 2 = (P % 2 + Q % 2 + 1) % 2 := by
      have := Int.add_emod (P + Q) 1 2
      have := Int.add_emod P Q 2
      omega
    rw [hsum, hP, hQ]; omega
  · have hn0 : n0 % 2 = 0 := by omega
    rw [kappa_mod_two_even_n0 B L n0 hn0, hQeq]
    have hsum : (Q + 1) % 2 = (Q % 2 + 1) % 2 := by
      have := Int.add_emod Q 1 2; omega
    rw [hsum, hQ]; omega

/-- N even ⇒ first UniqueVal u₁ = 2 is even (r = 1). -/
theorem firstEvenAt_one_of_even (m rem : Nat) (h : 2 ∣ rem) :
    firstEvenAt m rem 1 := by
  refine ⟨trivial, ?_⟩
  have hmod : rem % fact 2 = rem % 2 := by simp [fact]
  have h2 : rem % 2 = 0 := Nat.dvd_iff_mod_eq_zero.mp h
  simp only [uVal, hmod, h2, Nat.zero_div]
  omega

/-- **Even κ from r = 1.**  First even UniqueVal at index 1 ⇒ κ even (every n₀). -/
theorem kappa_even_of_first_even_one (B L n0 : Nat)
    (hf : firstEvenAt (topFact (blockInt B L n0)) (blockInt B L n0) 1) :
    kappa B L n0 % 2 = 0 := by
  have h := kappa_parity_of_first_even B L n0 1 hf (topFact_pos _)
  omega

/-- **Even κ from even N**, via the leading-odd law (r = 1). -/
theorem kappa_even_of_N_even (B L n0 : Nat) (hN : 2 ∣ blockInt B L n0) :
    kappa B L n0 % 2 = 0 :=
  kappa_even_of_first_even_one B L n0 (firstEvenAt_one_of_even _ _ hN)

/-- κ.toNat parity matches κ parity when κ ≥ 0. -/
theorem kappa_toNat_parity (B L n0 : Nat) :
    (kappa B L n0).toNat % 2 = (kappa B L n0 % 2).toNat := by
  have heq : ((kappa B L n0).toNat : Int) = kappa B L n0 :=
    Int.toNat_of_nonneg (kappa_nonneg B L n0)
  have hk : kappa B L n0 % 2 = 0 ∨ kappa B L n0 % 2 = 1 := by omega
  rcases hk with hk | hk
  · have hnat : (kappa B L n0).toNat % 2 = 0 := by
      rw [← Int.natCast_inj, Int.natCast_emod, heq]
      simpa using hk
    simp [hk, hnat]
  · have hnat : (kappa B L n0).toNat % 2 = 1 := by
      rw [← Int.natCast_inj, Int.natCast_emod, heq]
      simpa using hk
    simp [hk, hnat]

/-- **Odd κ** (every B, every L).  If m is even and N ≡ 3 (mod 6), then κ is odd.
    (Digits c₁ = c₂ = 1 make u₂ even, so P is even and Q is even, hence
    κ = n₀P + Q − 2n₀m − 1 is odd.) -/
theorem kappa_odd_of_N_mod_six (B L n0 : Nat)
    (hm : topFact (blockInt B L n0) % 2 = 0)
    (hN : blockInt B L n0 % 6 = 3)
    (hm2 : 3 ≤ topFact (blockInt B L n0)) :
    ¬ (2 : Int) ∣ kappa B L n0 := by
  unfold kappa
  simp only
  have ⟨acc', hsplit⟩ :=
    loop_split (topFact (blockInt B L n0)) (topFact (blockInt B L n0)) 2
      (blockInt B L n0) (n0 : Int) (by omega)
  have hmod : blockInt B L n0 % fact (2 + 1) = 3 := by
    rw [show fact 3 = 6 from rfl, hN]
  rw [hsplit, loop_eq, hmod]
  obtain ⟨⟨p, hp⟩, ⟨q, hq⟩⟩ := loop_two_of_three _ hm
  rw [hp, hq]
  intro ⟨t, ht⟩
  -- ht: acc'*(2p) + 2q - (2*n0*m + 1) = 2t
  have ht' :
      acc' * (2 * p) + 2 * q - 2 * (n0 : Int) * topFact (blockInt B L n0) - 1 = 2 * t := by
    rw [show acc' * (2 * p) + 2 * q - (2 * (n0 : Int) * topFact (blockInt B L n0) + 1)
          = acc' * (2 * p) + 2 * q - 2 * (n0 : Int) * topFact (blockInt B L n0) - 1 by
        omega] at ht
    exact ht
  have hflat :
      (2 : Int) * (acc' * p + q - (n0 : Int) * topFact (blockInt B L n0)) - 1 = 2 * t := by
    rw [← ht', Int.mul_sub, Int.mul_add, Int.mul_left_comm (2 : Int) acc' p,
      Int.mul_assoc (2 : Int) (n0 : Int)]
  have h1 :
      (2 : Int) * ((acc' * p + q - (n0 : Int) * topFact (blockInt B L n0)) - t) = 1 := by
    rw [Int.mul_sub]
    -- 2*X - 2*t = 1, from hflat: 2*X - 1 = 2*t
    omega
  exact absurd (show (2 : Int) ∣ 1 from ⟨_, h1.symm⟩) (by decide)

/-- 256^(k+1) ≡ 4 (mod 6) for every k. -/
theorem pow_256_succ_mod_six : ∀ k, 256 ^ (k + 1) % 6 = 4
  | 0 => by decide
  | k + 1 => by
    rw [Nat.pow_succ, Nat.mul_mod, pow_256_succ_mod_six k]

/-- For B ≥ 1, 256^B ≡ 4 (mod 6). -/
theorem pow_256_mod_six (B : Nat) (hB : B ≠ 0) : 256 ^ B % 6 = 4 := by
  obtain ⟨b, rfl⟩ : ∃ b, B = b + 1 := ⟨B - 1, by omega⟩
  exact pow_256_succ_mod_six b

/-- **Full-length N mod 6.**  For L = B ≥ 1, N ≡ 4B + n₀ (mod 6). -/
theorem blockInt_full_mod_six (B n0 : Nat) (hB : B ≠ 0) :
    blockInt B B n0 % 6 = (4 * B + n0) % 6 := by
  unfold blockInt
  simp only [hB, ↓reduceIte, Nat.sub_self, Nat.pow_zero, Nat.mul_one]
  have h256 := pow_256_mod_six B hB
  rw [Nat.add_mod, Nat.mul_mod, h256, Nat.mul_comm (B % 6) 4]
  omega

/-- **Odd κ, full-length form.**  For L = B ≥ 1 with m even, m ≥ 3 and
    4B + n₀ ≡ 3 (mod 6), κ is odd. -/
theorem kappa_odd_full (B n0 : Nat) (hB : B ≠ 0)
    (hm : topFact (blockInt B B n0) % 2 = 0)
    (h3 : (4 * B + n0) % 6 = 3)
    (hm2 : 3 ≤ topFact (blockInt B B n0)) :
    ¬ (2 : Int) ∣ kappa B B n0 :=
  kappa_odd_of_N_mod_six B B n0 hm
    (by rw [blockInt_full_mod_six B n0 hB]; exact h3) hm2

/-- The digest's lowest bit is always the XOR of the tile's and κ's lowest bits. -/
theorem digest_low_bit_xor (B L n0 : Nat) (h0 : L ≠ 0) :
    XorFinite.digest B (L, n0) % 2
      = tiledMask L n0 (hexLen (kappa B L n0).toNat) % 2 ^^^ (kappa B L n0).toNat % 2 := by
  simp only [XorFinite.digest, h0, ↓reduceIte]
  rw [show (2 : Nat) = 2 ^ 1 from rfl, Nat.xor_mod_two_pow]

/-- **Digest low bit from leading-odd.**  First even UniqueVal at r ⇒
    H ≡ T ⊕ ((r+1) mod 2) (mod 2). -/
theorem digest_low_bit_first_even (B L n0 r : Nat) (h0 : L ≠ 0)
    (hf : firstEvenAt (topFact (blockInt B L n0)) (blockInt B L n0) r)
    (hle : r ≤ topFact (blockInt B L n0)) :
    XorFinite.digest B (L, n0) % 2
      = tiledMask L n0 (hexLen (kappa B L n0).toNat) % 2 ^^^ (r + 1) % 2 := by
  rw [digest_low_bit_xor B L n0 h0, kappa_toNat_parity]
  have hk := kappa_parity_of_first_even B L n0 r hf hle
  have hr : ((r : Int) + 1) % 2 = ↑((r + 1) % 2) := by omega
  rw [hk, hr]
  cases h : (r + 1) % 2 <;> simp [Int.toNat]

/-- If κ ≥ 0 is not divisible by 2, then κ.toNat is odd. -/
theorem toNat_odd_of_not_dvd (z : Int) (h0 : 0 ≤ z) (h : ¬ (2 : Int) ∣ z) :
    z.toNat % 2 = 1 := by
  have hz : (z.toNat : Int) = z := Int.toNat_of_nonneg h0
  have hz1 : z % 2 = 1 := by
    by_cases h' : z % 2 = 0
    · exact absurd (Int.dvd_of_emod_eq_zero h') h
    · have : z % 2 = 0 ∨ z % 2 = 1 := by omega
      omega
  rw [← Int.natCast_inj, Int.natCast_emod, hz, show ((2 : Nat) : Int) = 2 from rfl,
    show ((1 : Nat) : Int) = 1 from rfl, hz1]

/-! ## 6l. Bulk-domain parity XOR certificates

Always H ≡ T ⊕ κ (mod 2).  A same-width collision therefore forces
(κ_a ⊕ κ_b) ≡ (T_a ⊕ T_b) (mod 2).  Whenever both κ-parities are known — even by
`kappa_even_gen`, or odd by `kappa_odd_of_N_mod_six` / `kappa_odd_full` — any pair
whose tile low bits disagree with that XOR is collision-free.  For w ≥ 2L the tile
low bit is the low bit of rot_φ(message). -/

/-- Bit algebra: a ⊕ c = b ⊕ d implies c ⊕ d = a ⊕ b, on residues mod 2. -/
theorem xor_parity_swap (ta tb ka kb : Nat)
    (h : ta % 2 ^^^ ka % 2 = tb % 2 ^^^ kb % 2) :
    ka % 2 ^^^ kb % 2 = ta % 2 ^^^ tb % 2 := by
  have hta := Nat.mod_two_eq_zero_or_one ta
  have htb := Nat.mod_two_eq_zero_or_one tb
  have hka := Nat.mod_two_eq_zero_or_one ka
  have hkb := Nat.mod_two_eq_zero_or_one kb
  rcases hta with hta | hta <;> rcases htb with htb | htb <;>
    rcases hka with hka | hka <;> rcases hkb with hkb | hkb <;> simp_all
/-- When κ is odd, the digest's lowest bit is the flip of the tile's. -/
theorem digest_low_bit_odd (B L n0 : Nat) (h0 : L ≠ 0)
    (hodd : (kappa B L n0).toNat % 2 = 1) :
    XorFinite.digest B (L, n0) % 2
      = tiledMask L n0 (hexLen (kappa B L n0).toNat) % 2 ^^^ 1 := by
  rw [digest_low_bit_xor B L n0 h0, hodd]

/-- **Odd-κ digest low bit.**  For m even and N ≡ 3 (mod 6), H ≡ T ⊕ 1 (mod 2). -/
theorem digest_low_bit_odd_mod_six (B L n0 : Nat) (h0 : L ≠ 0)
    (hm : topFact (blockInt B L n0) % 2 = 0)
    (hN : blockInt B L n0 % 6 = 3)
    (hm2 : 3 ≤ topFact (blockInt B L n0)) :
    XorFinite.digest B (L, n0) % 2
      = tiledMask L n0 (hexLen (kappa B L n0).toNat) % 2 ^^^ 1 :=
  digest_low_bit_odd B L n0 h0
    (toNat_odd_of_not_dvd _ (kappa_nonneg B L n0)
      (kappa_odd_of_N_mod_six B L n0 hm hN hm2))

/-- Full-length form: m even and 4B + n₀ ≡ 3 (mod 6) ⇒ H ≡ T ⊕ 1 (mod 2). -/
theorem digest_low_bit_odd_full (B n0 : Nat) (hB : B ≠ 0)
    (hm : topFact (blockInt B B n0) % 2 = 0)
    (h3 : (4 * B + n0) % 6 = 3)
    (hm2 : 3 ≤ topFact (blockInt B B n0)) :
    XorFinite.digest B (B, n0) % 2
      = tiledMask B n0 (hexLen (kappa B B n0).toNat) % 2 ^^^ 1 :=
  digest_low_bit_odd_mod_six B B n0 hB hm
    (by rw [blockInt_full_mod_six B n0 hB]; exact h3) hm2

/-- A same-width collision forces (κ_a ⊕ κ_b) ≡ (T_a ⊕ T_b) (mod 2). -/
theorem collision_forces_parity_xor (B L a b : Nat) (h0 : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (h : XorFinite.digest B (L, a) = XorFinite.digest B (L, b)) :
    (kappa B L a).toNat % 2 ^^^ (kappa B L b).toNat % 2
      = tiledMask L a (hexLen (kappa B L a).toNat) % 2
          ^^^ tiledMask L b (hexLen (kappa B L a).toNat) % 2 := by
  have ha := digest_low_bit_xor B L a h0
  have hb := digest_low_bit_xor B L b h0
  have hbit : XorFinite.digest B (L, a) % 2 = XorFinite.digest B (L, b) % 2 := by
    rw [h]
  rw [ha, hb, ← hw] at hbit
  exact xor_parity_swap _ _ _ _ hbit

/-- **Parity-XOR certificate.**  If the known κ-parities disagree with the tile
    low-bit XOR, the digests differ. -/
theorem parity_xor_no_collision (B L a b : Nat) (h0 : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hdis : (kappa B L a).toNat % 2 ^^^ (kappa B L b).toNat % 2
      ≠ tiledMask L a (hexLen (kappa B L a).toNat) % 2
          ^^^ tiledMask L b (hexLen (kappa B L a).toNat) % 2) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := fun h =>
  hdis (collision_forces_parity_xor B L a b h0 hw h)

theorem kappa_toNat_all_odd_odd_n0 (B L n0 : Nat) (hn : n0 % 2 = 1)
    (hall : allOddU (topFact (blockInt B L n0)) (topFact (blockInt B L n0))
      (blockInt B L n0)) :
    (kappa B L n0).toNat % 2 = topFact (blockInt B L n0) % 2 := by
  have h := kappa_parity_of_all_odd B L n0 hn hall
  rw [kappa_toNat_parity]
  rcases Nat.mod_two_eq_zero_or_one (topFact (blockInt B L n0)) with hm | hm
  · have : (topFact (blockInt B L n0) : Int) % 2 = 0 := by exact_mod_cast hm
    rw [h, this, hm]; rfl
  · have : (topFact (blockInt B L n0) : Int) % 2 = 1 := by exact_mod_cast hm
    rw [h, this, hm]; rfl

theorem kappa_toNat_all_odd_even_n0 (B L n0 : Nat) (hn : n0 % 2 = 0)
    (hall : allOddU (topFact (blockInt B L n0)) (topFact (blockInt B L n0))
      (blockInt B L n0)) :
    (kappa B L n0).toNat % 2 = (topFact (blockInt B L n0) + 1) % 2 := by
  have h := kappa_parity_of_all_odd_even_n0 B L n0 hn hall
  rw [kappa_toNat_parity]
  rcases Nat.mod_two_eq_zero_or_one (topFact (blockInt B L n0) + 1) with hm | hm
  · have : ((topFact (blockInt B L n0) : Int) + 1) % 2 = 0 := by omega
    rw [h, this, hm]; rfl
  · have : ((topFact (blockInt B L n0) : Int) + 1) % 2 = 1 := by omega
    rw [h, this, hm]; rfl

/-- **All-odd parity certificate.** Matching m%2 and n₀%2 give matching κ%2;
    disagreeing tile low bits then kill the pair. -/
theorem all_odd_same_parity_no_collision (B L a b : Nat) (h0 : L ≠ 0)
    (halla : allOddU (topFact (blockInt B L a)) (topFact (blockInt B L a))
      (blockInt B L a))
    (hallb : allOddU (topFact (blockInt B L b)) (topFact (blockInt B L b))
      (blockInt B L b))
    (hm : topFact (blockInt B L a) % 2 = topFact (blockInt B L b) % 2)
    (hn : a % 2 = b % 2)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (htile : tiledMask L a (hexLen (kappa B L a).toNat) % 2 ≠
      tiledMask L b (hexLen (kappa B L a).toNat) % 2) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  refine parity_xor_no_collision B L a b h0 hw ?_
  have hka : (kappa B L a).toNat % 2 = (kappa B L b).toNat % 2 := by
    rcases Nat.mod_two_eq_zero_or_one a with ha2 | ha2
    · have hb2 : b % 2 = 0 := by omega
      have ha := kappa_toNat_all_odd_even_n0 B L a ha2 halla
      have hb := kappa_toNat_all_odd_even_n0 B L b hb2 hallb
      omega
    · have hb2 : b % 2 = 1 := by omega
      rw [kappa_toNat_all_odd_odd_n0 B L a ha2 halla,
        kappa_toNat_all_odd_odd_n0 B L b hb2 hallb, hm]
  rw [hka, Nat.xor_self]
  intro hxor
  exact htile (xor_eq_zero_eq _ _ hxor.symm)

/-- **Both-odd parity class.**  Same length, same width w ≥ 2L, both with m even and
    N ≡ 3 (mod 6): if rot_φ(a) and rot_φ(b) differ in their lowest bit, no collision. -/
theorem odd_parity_class_no_collision (B L a b : Nat) (h0 : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hma : topFact (blockInt B L a) % 2 = 0)
    (hmb : topFact (blockInt B L b) % 2 = 0)
    (hNa : blockInt B L a % 6 = 3) (hNb : blockInt B L b % 6 = 3)
    (hm2a : 3 ≤ topFact (blockInt B L a)) (hm2b : 3 ≤ topFact (blockInt B L b))
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hpar : (a % 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))
                * 16 ^ (hexLen (kappa B L a).toNat % (2 * L))
              + a / 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))) % 2
      ≠ (b % 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))
                * 16 ^ (hexLen (kappa B L a).toNat % (2 * L))
              + b / 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))) % 2) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  intro h
  have hA := digest_low_bit_odd_mod_six B L a h0 hma hNa hm2a
  have hB := digest_low_bit_odd_mod_six B L b h0 hmb hNb hm2b
  have hbit : XorFinite.digest B (L, a) % 2 = XorFinite.digest B (L, b) % 2 := by
    rw [h]
  rw [hA, hB, ← hw] at hbit
  -- both flip the tile: T_a ⊕ 1 = T_b ⊕ 1 ⇒ T_a = T_b (mod 2)
  have hta := Nat.mod_two_eq_zero_or_one
    (tiledMask L a (hexLen (kappa B L a).toNat))
  have htb := Nat.mod_two_eq_zero_or_one
    (tiledMask L b (hexLen (kappa B L a).toNat))
  have hT : tiledMask L a (hexLen (kappa B L a).toNat) % 2
      = tiledMask L b (hexLen (kappa B L a).toNat) % 2 := by
    rcases hta with hta | hta <;> rcases htb with htb | htb <;>
      simp [hta, htb] at hbit ⊢ <;> exact hbit
  have h256 : (256 : Nat) ^ L = 16 ^ (2 * L) := by
    rw [show (256 : Nat) = 16 ^ 2 from rfl, ← Nat.pow_mul]
  have hdv : 2 ∣ 16 ^ (2 * L) := by
    rw [sixteen_pow, show 4 * (2 * L) = (4 * (2 * L) - 1) + 1 by omega, Nat.pow_succ]
    exact Nat.dvd_mul_left 2 _
  rw [← Nat.mod_mod_of_dvd (tiledMask L a _) hdv, ← Nat.mod_mod_of_dvd (tiledMask L b _) hdv,
    tiledMask_low_rot L a _ h0 (h256 ▸ ha) hw2, tiledMask_low_rot L b _ h0 (h256 ▸ hb) hw2] at hT
  exact hpar hT

/-- **Mixed parity class.**  a has even κ (N even or m odd), b has odd κ (m even,
    N ≡ 3 (mod 6)), same width w ≥ 2L: if rot_φ(a) and rot_φ(b) agree in their
    lowest bit, the digests differ. -/
theorem mixed_parity_class_no_collision (B L a b : Nat) (h0 : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hpa : 2 ∣ blockInt B L a ∨ topFact (blockInt B L a) % 2 = 1)
    (hmb : topFact (blockInt B L b) % 2 = 0)
    (hNb : blockInt B L b % 6 = 3)
    (hm2b : 3 ≤ topFact (blockInt B L b))
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hpar : (a % 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))
                * 16 ^ (hexLen (kappa B L a).toNat % (2 * L))
              + a / 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))) % 2
      = (b % 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))
                * 16 ^ (hexLen (kappa B L a).toNat % (2 * L))
              + b / 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))) % 2) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  intro h
  have hA := digest_low_bit_gen B L a h0 hpa
  have hB := digest_low_bit_odd_mod_six B L b h0 hmb hNb hm2b
  have hbit : XorFinite.digest B (L, a) % 2 = XorFinite.digest B (L, b) % 2 := by
    rw [h]
  rw [hA, hB, ← hw] at hbit
  -- T_a = T_b ⊕ 1, so T_a ≠ T_b (mod 2)
  have hta := Nat.mod_two_eq_zero_or_one
    (tiledMask L a (hexLen (kappa B L a).toNat))
  have htb := Nat.mod_two_eq_zero_or_one
    (tiledMask L b (hexLen (kappa B L a).toNat))
  have hT : tiledMask L a (hexLen (kappa B L a).toNat) % 2
      ≠ tiledMask L b (hexLen (kappa B L a).toNat) % 2 := by
    rcases hta with hta | hta <;> rcases htb with htb | htb <;>
      simp [hta, htb] at hbit ⊢ <;> exact hbit
  have h256 : (256 : Nat) ^ L = 16 ^ (2 * L) := by
    rw [show (256 : Nat) = 16 ^ 2 from rfl, ← Nat.pow_mul]
  have hdv : 2 ∣ 16 ^ (2 * L) := by
    rw [sixteen_pow, show 4 * (2 * L) = (4 * (2 * L) - 1) + 1 by omega, Nat.pow_succ]
    exact Nat.dvd_mul_left 2 _
  rw [← Nat.mod_mod_of_dvd (tiledMask L a _) hdv, ← Nat.mod_mod_of_dvd (tiledMask L b _) hdv,
    tiledMask_low_rot L a _ h0 (h256 ▸ ha) hw2, tiledMask_low_rot L b _ h0 (h256 ▸ hb) hw2] at hT
  exact hT hpar

/-- **Full-length parity class** (L = B).  Both messages have odd κ via 4B + n ≡ 3
    (mod 6); if their rot_φ low bits differ, the digests differ. -/
theorem full_parity_class_no_collision (B a b : Nat) (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hma : topFact (blockInt B B a) % 2 = 0)
    (hmb : topFact (blockInt B B b) % 2 = 0)
    (h3a : (4 * B + a) % 6 = 3) (h3b : (4 * B + b) % 6 = 3)
    (hm2a : 3 ≤ topFact (blockInt B B a)) (hm2b : 3 ≤ topFact (blockInt B B b))
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hpar : (a % 16 ^ (2 * B - hexLen (kappa B B a).toNat % (2 * B))
                * 16 ^ (hexLen (kappa B B a).toNat % (2 * B))
              + a / 16 ^ (2 * B - hexLen (kappa B B a).toNat % (2 * B))) % 2
      ≠ (b % 16 ^ (2 * B - hexLen (kappa B B a).toNat % (2 * B))
                * 16 ^ (hexLen (kappa B B a).toNat % (2 * B))
              + b / 16 ^ (2 * B - hexLen (kappa B B a).toNat % (2 * B))) % 2) :
    XorFinite.digest B (B, a) ≠ XorFinite.digest B (B, b) :=
  odd_parity_class_no_collision B B a b hB ha hb hma hmb
    (by rw [blockInt_full_mod_six B a hB]; exact h3a)
    (by rw [blockInt_full_mod_six B b hB]; exact h3b)
    hm2a hm2b hw hw2 hpar

/-! ## 6j. Certificates covering most pairs

* Gap-g top-digit certificate (per message): if the top g hex digits of κ differ from
  the g-digit tiled message prefix, the message collides with nothing whose κ is at
  least g hex digits narrower.  By Benford's law the match chance is about 16^(−g).
* Parity class for every length (including L = B), via `digest_low_bit_gen`, and the
  odd/mixed extensions in §6l. -/

/-- **Gap-`g` top-digit certificate.**  If message 1's κ is at least `g` hex digits
    wider than message 2's and the top `g` hex digits of κ₁ differ from the width-`g`
    tile of message 1, the digests differ. -/
theorem top_digits_certificate (B L₁ n₁ L₂ n₂ g : Nat) (h0 : L₁ ≠ 0) (hg0 : 0 < g)
    (hg : g ≤ hexLen (kappa B L₁ n₁).toNat - hexLen (kappa B L₂ n₂).toNat)
    (hc : (kappa B L₁ n₁).toNat / 16 ^ (hexLen (kappa B L₁ n₁).toNat - g)
      ≠ tiledMask L₁ n₁ g) :
    XorFinite.digest B (L₁, n₁) ≠ XorFinite.digest B (L₂, n₂) := by
  intro h
  have hle : hexLen (kappa B L₂ n₂).toNat ≤ hexLen (kappa B L₁ n₁).toNat := by omega
  have hgap := collision_width_gap B L₁ n₁ L₂ n₂ h0 hle h
  generalize hw₁ : hexLen (kappa B L₁ n₁).toNat = w₁ at hg hc hgap
  generalize hw₂ : hexLen (kappa B L₂ n₂).toNat = w₂ at hg hgap
  have htop := tiledMask_top L₁ n₁ (w₁ - w₂) g (by omega)
  rw [← hgap, Nat.div_div_eq_div_mul, ← Nat.pow_add,
    show w₂ + (w₁ - w₂ - g) = w₁ - g by omega] at htop
  exact hc htop

/-- The width-1 tile is the leading hex digit of the 2L-digit message. -/
theorem tiledMask_leading (L n : Nat) (hL : 0 < L) (hn : n < 16 ^ (2 * L)) :
    tiledMask L n 1 = n / 16 ^ (2 * L - 1) := by
  have h := tiledMask_prefix L n 1 (by omega)
  rwa [Nat.mod_eq_of_lt] at h
  refine (Nat.div_lt_iff_lt_mul (Nat.pow_pos (by decide))).mpr ?_
  have : (16 : Nat) ^ 1 * 16 ^ (2 * L - 1) = 16 ^ (2 * L) := by
    rw [Nat.pow_one, Nat.mul_comm, ← Nat.pow_succ]
    congr 1
    omega
  rwa [this]

/-- The width-`g` tile (g ≤ 2L) is the leading `g` hex digits of the message. -/
theorem tiledMask_leading_digits (L n g : Nat) (hg : g ≤ 2 * L) :
    tiledMask L n g = n / 16 ^ (2 * L - g) % 16 ^ g :=
  tiledMask_prefix L n g hg

/-- **Top-digit certificate** (gap 1).  If κ₁'s leading hex digit differs from message
    1's leading hex digit and w₁ > w₂, the digests differ. -/
theorem top_digit_certificate (B L₁ n₁ L₂ n₂ : Nat) (h0 : L₁ ≠ 0)
    (hlt : hexLen (kappa B L₂ n₂).toNat < hexLen (kappa B L₁ n₁).toNat)
    (hc : (kappa B L₁ n₁).toNat / 16 ^ (hexLen (kappa B L₁ n₁).toNat - 1)
      ≠ tiledMask L₁ n₁ 1) :
    XorFinite.digest B (L₁, n₁) ≠ XorFinite.digest B (L₂, n₂) :=
  top_digits_certificate B L₁ n₁ L₂ n₂ 1 h0 (by decide) (by omega) hc

/-- **Leading-digit form** of the gap-1 certificate.  For a message of length L ≥ 1
    with n₀ < 256^L: if the leading hex digit of κ differs from the leading hex digit
    of n₀, the message collides with nothing whose κ is narrower. -/
theorem leading_digit_certificate (B L₁ n₁ L₂ n₂ : Nat) (h0 : L₁ ≠ 0)
    (hn : n₁ < 256 ^ L₁)
    (hlt : hexLen (kappa B L₂ n₂).toNat < hexLen (kappa B L₁ n₁).toNat)
    (hc : (kappa B L₁ n₁).toNat / 16 ^ (hexLen (kappa B L₁ n₁).toNat - 1)
      ≠ n₁ / 16 ^ (2 * L₁ - 1)) :
    XorFinite.digest B (L₁, n₁) ≠ XorFinite.digest B (L₂, n₂) := by
  have h256 : (256 : Nat) ^ L₁ = 16 ^ (2 * L₁) := by
    rw [show (256 : Nat) = 16 ^ 2 from rfl, ← Nat.pow_mul]
  exact top_digit_certificate B L₁ n₁ L₂ n₂ h0 hlt
    (by rwa [tiledMask_leading L₁ n₁ (by omega) (h256 ▸ hn)])

/-- **Parity class, every length.**  Same length L ≥ 1, same width w ≥ 2L, and for both
    messages N even or m odd: if the lowest bits of rot_φ(a) and rot_φ(b) differ, the
    digests differ. -/
theorem parity_class_no_collision_gen (B L a b : Nat) (h0 : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hpa : 2 ∣ blockInt B L a ∨ topFact (blockInt B L a) % 2 = 1)
    (hpb : 2 ∣ blockInt B L b ∨ topFact (blockInt B L b) % 2 = 1)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hpar : (a % 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))
                * 16 ^ (hexLen (kappa B L a).toNat % (2 * L))
              + a / 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))) % 2
      ≠ (b % 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))
                * 16 ^ (hexLen (kappa B L a).toNat % (2 * L))
              + b / 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))) % 2) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  intro h
  have hA := digest_low_bit_gen B L a h0 hpa
  have hB := digest_low_bit_gen B L b h0 hpb
  rw [h, hB, ← hw] at hA
  have h256 : (256 : Nat) ^ L = 16 ^ (2 * L) := by
    rw [show (256 : Nat) = 16 ^ 2 from rfl, ← Nat.pow_mul]
  have hdv : 2 ∣ 16 ^ (2 * L) := by
    rw [sixteen_pow, show 4 * (2 * L) = (4 * (2 * L) - 1) + 1 by omega, Nat.pow_succ]
    exact Nat.dvd_mul_left 2 _
  rw [← Nat.mod_mod_of_dvd (tiledMask L a _) hdv, ← Nat.mod_mod_of_dvd (tiledMask L b _) hdv,
    tiledMask_low_rot L a _ h0 (h256 ▸ ha) hw2, tiledMask_low_rot L b _ h0 (h256 ▸ hb) hw2] at hA
  exact hpar hA.symm

/-! ## 7. The ends alone cannot finish the proof

Sections 1–6 only look at the top and the bottom of the digest.  At B = 2 the
2-byte messages 0xf005 and 0xf9bf have digests of the same width (13 hex
digits) that agree in their top 4 and bottom 4 hex digits (one message period
at each end) and differ only in the middle:
  d60d 676ff b919   and   d60d 99790 b919.
So no argument that inspects only the width and the 2L hex digits at each end
can prove injectivity; a proof has to control the middle digits. -/

theorem endsA_kappa : kappa 2 2 0xf005 = 0x2608976a0b946 := by decide
theorem endsB_kappa : kappa 2 2 0xf9bf = 0x2fb260c6f22e6 := by decide

theorem endsA_digest : XorFinite.digest 2 (2, 0xf005) = 0xd60d676ffb919 := by
  have hw : hexLen 0x2608976a0b946 = 13 := by simp [hexLen, hexLen.go]
  simp only [XorFinite.digest, endsA_kappa]
  rw [show (0x2608976a0b946 : Int).toNat = 0x2608976a0b946 from rfl, hw]
  decide

theorem endsB_digest : XorFinite.digest 2 (2, 0xf9bf) = 0xd60d99790b919 := by
  have hw : hexLen 0x2fb260c6f22e6 = 13 := by simp [hexLen, hexLen.go]
  simp only [XorFinite.digest, endsB_kappa]
  rw [show (0x2fb260c6f22e6 : Int).toNat = 0x2fb260c6f22e6 from rfl, hw]
  decide

/-- Any function of the top 4 and bottom 4 hex digits of a 13-digit digest gives
    the two messages the same value, although their digests differ. -/
theorem ends_nogo {α : Type} (f : Nat → Nat → α) :
    f (XorFinite.digest 2 (2, 0xf005) / 16 ^ 9) (XorFinite.digest 2 (2, 0xf005) % 16 ^ 4)
      = f (XorFinite.digest 2 (2, 0xf9bf) / 16 ^ 9) (XorFinite.digest 2 (2, 0xf9bf) % 16 ^ 4) ∧
    XorFinite.digest 2 (2, 0xf005) ≠ XorFinite.digest 2 (2, 0xf9bf) := by
  rw [endsA_digest, endsB_digest]
  have htop : (0xd60d676ffb919 : Nat) / 16 ^ 9 = 0xd60d99790b919 / 16 ^ 9 := by decide
  have hlow : (0xd60d676ffb919 : Nat) % 16 ^ 4 = 0xd60d99790b919 % 16 ^ 4 := by decide
  rw [htop, hlow]
  exact ⟨rfl, by decide⟩

/-! ### 6s. Rem-16 even: acc′ ≡ c₄ (mod 2)

On the rem-16 even-m leak class, N ≡ 16 (mod 48) forces c₄ ≡ c₅ (mod 2).
Even m makes u₄ even ↔ c₄ odd and u₅ even ↔ c₅ even, so the first high even
UniqueVal is at 4 or 5 and the peeled accumulator satisfies acc′ ≡ c₄ (mod 2).
Combined with the §6r leak law (P₃ ≡ 4), this closes κ mod 8:

  κ ≡ (Q₃ − 2 n₀ m − 1) + 4 · c₄  (mod 8).

(Rem-8 m≡2 is closed in §6t via peelAccParity; c₄-odd gives base+4.)
-/

def factCoeff (N k : Nat) : Nat := (N / fact k) % (k + 1)

theorem uVal_mod2_even_m (m rem k : Nat) (hm : m % 2 = 0) :
    uVal m rem k % 2
      = ((↑(rem / fact (k + 1)) : Int) + ↑(k + 1) + 1) % 2 := by
  unfold uVal
  have hm1 : ((m : Int) + 1) % 2 = 1 := by
    have : (m : Int) % 2 = 0 := by exact_mod_cast hm
    omega
  have hmul :
      (((m : Int) + 1) * ↑(rem / fact (k + 1))) % 2
        = (↑(rem / fact (k + 1)) : Int) % 2 := by
    rw [Int.mul_emod, hm1]; omega
  change (((m : Int) + 1) * ↑(rem / fact (k + 1)) + (↑k + 1) + 1) % 2 =
    ((↑(rem / fact (k + 1)) : Int) + ↑(k + 1) + 1) % 2
  have hcast :
      ((m : Int) + 1) * ↑(rem / fact (k + 1)) + (↑k + 1) + 1
        = ((m : Int) + 1) * ↑(rem / fact (k + 1)) + (↑(k + 1) + 1) := by
    push_cast; omega
  rw [hcast, Int.add_emod, hmul]; omega

theorem pow_256_mod_forty_eight : ∀ k, 256 ^ (k + 1) % 48 = 16
  | 0 => rfl
  | k + 1 => by
    rw [Nat.pow_succ, Nat.mul_mod, pow_256_mod_forty_eight k]

theorem blockInt_mod_forty_eight (B L n0 : Nat) (h0 : L ≠ 0) (hL : L < B) :
    blockInt B L n0 % 48 = 16 * (L + n0) % 48 := by
  unfold blockInt
  simp only [h0, ↓reduceIte]
  obtain ⟨b, hb⟩ : ∃ b, B = b + 1 := ⟨B - 1, by omega⟩
  obtain ⟨d, hd⟩ : ∃ d, B - L = d + 1 := ⟨B - L - 1, by omega⟩
  have hB : 256 ^ B % 48 = 16 := by rw [hb]; exact pow_256_mod_forty_eight b
  have hLp : 256 ^ (B - L) % 48 = 16 := by rw [hd]; exact pow_256_mod_forty_eight d
  rw [Nat.add_mod, Nat.mul_mod, hB, Nat.mul_mod n0, hLp]; omega

private theorem rem16_forces_mod3 (L n0 : Nat)
    (h : 16 * ((L + n0) % 3) % 24 = 16) : (L + n0) % 3 = 1 := by
  have : (L + n0) % 3 = 0 ∨ (L + n0) % 3 = 1 ∨ (L + n0) % 3 = 2 := by omega
  rcases this with h0 | h1 | h2
  · simp [h0] at h
  · exact h1
  · simp [h2] at h

private theorem rem8_forces_mod3 (L n0 : Nat)
    (h : 16 * ((L + n0) % 3) % 24 = 8) : (L + n0) % 3 = 2 := by
  have : (L + n0) % 3 = 0 ∨ (L + n0) % 3 = 1 ∨ (L + n0) % 3 = 2 := by omega
  rcases this with h0 | h1 | h2
  · simp [h0] at h
  · simp [h1] at h
  · exact h2

theorem blockInt_rem16_mod_forty_eight (B L n0 : Nat)
    (h0 : L ≠ 0) (hL : L < B)
    (hrem : blockInt B L n0 % 24 = 16) :
    blockInt B L n0 % 48 = 16 := by
  have h48 := blockInt_mod_forty_eight B L n0 h0 hL
  have h24 := blockInt_mod_24 B L n0 h0 hL
  rw [h24] at hrem
  have h3 := rem16_forces_mod3 L n0 hrem
  obtain ⟨t, ht⟩ : ∃ t, L + n0 = 3 * t + 1 := ⟨(L + n0) / 3, by omega⟩
  rw [h48, ht]
  have : 16 * (3 * t + 1) = 48 * t + 16 := by omega
  rw [this]; omega

theorem blockInt_rem8_mod_forty_eight (B L n0 : Nat)
    (h0 : L ≠ 0) (hL : L < B)
    (hrem : blockInt B L n0 % 24 = 8) :
    blockInt B L n0 % 48 = 32 := by
  have h48 := blockInt_mod_forty_eight B L n0 h0 hL
  have h24 := blockInt_mod_24 B L n0 h0 hL
  rw [h24] at hrem
  have h3 := rem8_forces_mod3 L n0 hrem
  obtain ⟨t, ht⟩ : ∃ t, L + n0 = 3 * t + 2 := ⟨(L + n0) / 3, by omega⟩
  rw [h48, ht]
  have : 16 * (3 * t + 2) = 48 * t + 32 := by omega
  rw [this]; omega

theorem factCoeff_four_eq (N : Nat) : factCoeff N 4 = (N % 120) / 24 := by
  simp only [factCoeff, show fact 4 = 24 from rfl]
  have hN : 120 * (N / 120) + N % 120 = N := Nat.div_add_mod N 120
  have hdiv : (N % 120) / 24 < 5 := by
    have : N % 120 < 120 := Nat.mod_lt _ (by decide)
    omega
  have hquot :
      (120 * (N / 120) + N % 120) / 24 = 5 * (N / 120) + (N % 120) / 24 := by
    have : 120 = 24 * 5 := rfl
    rw [this, Nat.mul_assoc]
    exact Nat.mul_add_div (by decide : 0 < 24) (5 * (N / 120)) (N % 120)
  calc N / 24 % 5
      = (120 * (N / 120) + N % 120) / 24 % 5 := by rw [hN]
    _ = (5 * (N / 120) + (N % 120) / 24) % 5 := by rw [hquot]
    _ = ((N % 120) / 24) % 5 := by
        rw [Nat.add_mod, Nat.mul_mod_right, Nat.zero_add, Nat.mod_mod]
    _ = (N % 120) / 24 := Nat.mod_eq_of_lt hdiv

theorem factCoeff_five_eq (N : Nat) : factCoeff N 5 = (N / 120) % 6 := rfl

theorem N_div24_even_of_mod48_16 (N : Nat) (h : N % 48 = 16) :
    (N / 24) % 2 = 0 := by
  obtain ⟨q, hq⟩ : ∃ q, N = 48 * q + 16 := ⟨N / 48, by omega⟩
  have : (48 * q + 16) / 24 = 2 * q := by omega
  rw [hq, this]; omega

theorem N_div24_odd_of_mod48_32 (N : Nat) (h : N % 48 = 32) :
    (N / 24) % 2 = 1 := by
  obtain ⟨q, hq⟩ : ∃ q, N = 48 * q + 32 := ⟨N / 48, by omega⟩
  have : (48 * q + 32) / 24 = 2 * q + 1 := by omega
  rw [hq, this]; omega

theorem N_div24_eq_five_div120_add_c4 (N : Nat) :
    N / 24 = 5 * (N / 120) + factCoeff N 4 := by
  have hN : 120 * (N / 120) + N % 120 = N := Nat.div_add_mod N 120
  have hquot :
      (120 * (N / 120) + N % 120) / 24 = 5 * (N / 120) + (N % 120) / 24 := by
    have : 120 = 24 * 5 := rfl
    rw [this, Nat.mul_assoc]
    exact Nat.mul_add_div (by decide : 0 < 24) (5 * (N / 120)) (N % 120)
  calc N / 24 = (120 * (N / 120) + N % 120) / 24 := by rw [hN]
    _ = 5 * (N / 120) + (N % 120) / 24 := hquot
    _ = 5 * (N / 120) + factCoeff N 4 := by rw [factCoeff_four_eq]

theorem factCoeff_four_eq_five_mod2_of_rem16_48 (N : Nat) (h : N % 48 = 16) :
    factCoeff N 4 % 2 = factCoeff N 5 % 2 := by
  have heven := N_div24_even_of_mod48_16 N h
  have hdiv := N_div24_eq_five_div120_add_c4 N
  have : (5 * (N / 120) + factCoeff N 4) % 2 = 0 := by rwa [← hdiv]
  simp only [factCoeff_five_eq]
  omega

theorem factCoeff_four_ne_five_mod2_of_rem8_48 (N : Nat) (h : N % 48 = 32) :
    factCoeff N 4 % 2 ≠ factCoeff N 5 % 2 := by
  have hodd := N_div24_odd_of_mod48_32 N h
  have hdiv := N_div24_eq_five_div120_add_c4 N
  have : (5 * (N / 120) + factCoeff N 4) % 2 = 1 := by rwa [← hdiv]
  simp only [factCoeff_five_eq]
  omega

theorem u4_even_iff_c4_odd (m N : Nat) (hm : m % 2 = 0) :
    uVal m (N % 120) 3 % 2 = 0 ↔ factCoeff N 4 % 2 = 1 := by
  have h := uVal_mod2_even_m m (N % 120) 3 hm
  rw [h, show fact 4 = 24 from rfl, factCoeff_four_eq N]
  constructor <;> intro <;> omega

theorem mod720_div120_eq_factCoeff5 (N : Nat) :
    (N % 720) / 120 = factCoeff N 5 := by
  rw [factCoeff_five_eq]
  have hN : 720 * (N / 720) + N % 720 = N := Nat.div_add_mod N 720
  have hquot :
      (720 * (N / 720) + N % 720) / 120 = 6 * (N / 720) + (N % 720) / 120 := by
    have : 720 = 120 * 6 := rfl
    rw [this, Nat.mul_assoc]
    exact Nat.mul_add_div (by decide : 0 < 120) (6 * (N / 720)) (N % 720)
  have hdiv : (N % 720) / 120 < 6 := by
    have : N % 720 < 720 := Nat.mod_lt _ (by decide)
    omega
  have hright : (N / 120) % 6 = (N % 720) / 120 := by
    calc (N / 120) % 6
        = (720 * (N / 720) + N % 720) / 120 % 6 := by rw [hN]
      _ = (6 * (N / 720) + (N % 720) / 120) % 6 := by rw [hquot]
      _ = ((N % 720) / 120) % 6 := by
          rw [Nat.add_mod, Nat.mul_mod_right, Nat.zero_add, Nat.mod_mod]
      _ = (N % 720) / 120 := Nat.mod_eq_of_lt hdiv
  exact hright.symm

theorem u5_even_iff_c5_even (m N : Nat) (hm : m % 2 = 0) :
    uVal m (N % 720) 4 % 2 = 0 ↔ factCoeff N 5 % 2 = 0 := by
  have h := uVal_mod2_even_m m (N % 720) 4 hm
  rw [h, show fact 5 = 120 from rfl, mod720_div120_eq_factCoeff5 N]
  constructor <;> intro <;> omega

theorem acc_two_steps_u4_even (mid u5 u4 : Int) (hu : u4 % 2 = 0) :
    ((mid * u5 + 1) * u4 + 1) % 2 = 1 := by
  have h1 : ((mid * u5 + 1) * u4) % 2 = 0 := by
    rw [Int.mul_emod, hu]; omega
  rw [Int.add_emod, h1]; decide

theorem acc_two_steps_u4_odd_u5_even (mid u5 u4 : Int)
    (hu4 : u4 % 2 = 1) (hu5 : u5 % 2 = 0) :
    ((mid * u5 + 1) * u4 + 1) % 2 = 0 := by
  have hmid : (mid * u5 + 1) % 2 = 1 := by
    have h0 : (mid * u5) % 2 = 0 := by rw [Int.mul_emod, hu5]; omega
    rw [Int.add_emod, h0]; decide
  have hprod : ((mid * u5 + 1) * u4) % 2 = 1 := by
    rw [Int.mul_emod, hmid, hu4]; decide
  rw [Int.add_emod, hprod]; decide


theorem two_steps_from_five (m rem : Nat) (mid : Int) :
    kappa.loop m 5 (rem % 720) mid =
      kappa.loop m 3 (rem % fact 4)
        ((mid * uVal m (rem % 720) 4 + 1) * uVal m (rem % 120) 3 + 1) := by
  have hfact5 : fact 5 = 120 := rfl
  have hstep5 :
      kappa.loop m 5 (rem % 720) mid =
        kappa.loop m 4 ((rem % 720) % 120)
          (mid * uVal m (rem % 720) 4 + 1) := by
    change kappa.loop m (4 + 1) (rem % 720) mid = _
    simp only [kappa.loop, uVal, hfact5]
    rw [← Nat.mod_eq_sub_div_mul]
  have hstep4 :
      kappa.loop m 4 ((rem % 720) % 120)
          (mid * uVal m (rem % 720) 4 + 1) =
        kappa.loop m 3 (((rem % 720) % 120) % fact 4)
          ((mid * uVal m (rem % 720) 4 + 1) *
            uVal m ((rem % 720) % 120) 3 + 1) := by
    change kappa.loop m (3 + 1) _ _ = _
    simp only [kappa.loop, uVal]
    rw [← Nat.mod_eq_sub_div_mul]
  have hmod5 : (rem % 720) % 120 = rem % 120 := by
    have h := Nat.mod_mod_of_dvd rem (fact_dvd_fact (by decide : (5 : Nat) ≤ 6))
    simpa [show fact 6 = 720 from rfl, hfact5] using h
  have hmod4 : ((rem % 720) % 120) % fact 4 = rem % fact 4 := by
    rw [hmod5]
    exact Nat.mod_mod_of_dvd rem (fact_dvd_fact (by decide : (4 : Nat) ≤ 5))
  rw [hstep5, hstep4, hmod4, hmod5]

theorem peel_acc_mod2_rem16_even (B L n0 : Nat)
    (h0 : L ≠ 0) (hL : L < B)
    (hm : 5 ≤ topFact (blockInt B L n0))
    (hme : topFact (blockInt B L n0) % 2 = 0)
    (hrem : blockInt B L n0 % 24 = 16) :
    ∃ acc',
      kappa.loop (topFact (blockInt B L n0)) (topFact (blockInt B L n0))
          (blockInt B L n0) n0 =
        kappa.loop (topFact (blockInt B L n0)) 3 16 acc' ∧
      acc' % 2 = ↑(factCoeff (blockInt B L n0) 4 % 2) := by
  have h48 := blockInt_rem16_mod_forty_eight B L n0 h0 hL hrem
  have hc45 := factCoeff_four_eq_five_mod2_of_rem16_48 _ h48
  have hNlt := topFact_lt (blockInt B L n0)
  have hm5 : 5 < topFact (blockInt B L n0) ∨ topFact (blockInt B L n0) = 5 := by omega
  obtain ⟨mid, hloop0⟩ : ∃ mid,
      kappa.loop (topFact (blockInt B L n0)) (topFact (blockInt B L n0))
          (blockInt B L n0) (n0 : Int) =
        kappa.loop (topFact (blockInt B L n0)) 5 (blockInt B L n0 % 720) mid := by
    rcases hm5 with hlt | heq
    · obtain ⟨mid, h⟩ :=
        loop_split (topFact (blockInt B L n0)) (topFact (blockInt B L n0)) 5
          (blockInt B L n0) (n0 : Int) hlt
      refine ⟨mid, ?_⟩
      rwa [show fact 6 = 720 from rfl] at h
    · refine ⟨(n0 : Int), ?_⟩
      have hN : blockInt B L n0 < 720 := by
        have : blockInt B L n0 < fact (5 + 1) := by
          simpa [heq] using hNlt
        simpa [show fact 6 = 720 from rfl] using this
      have : blockInt B L n0 % 720 = blockInt B L n0 := Nat.mod_eq_of_lt hN
      simp only [heq, this]
  have h24 : blockInt B L n0 % fact 4 = 16 := by
    rw [show fact 4 = 24 from rfl, hrem]
  have hloop :
      kappa.loop (topFact (blockInt B L n0)) (topFact (blockInt B L n0))
          (blockInt B L n0) n0 =
        kappa.loop (topFact (blockInt B L n0)) 3 16
          ((mid * uVal (topFact (blockInt B L n0)) (blockInt B L n0 % 720) 4 + 1) *
            uVal (topFact (blockInt B L n0)) (blockInt B L n0 % 120) 3 + 1) := by
    rw [hloop0, two_steps_from_five, h24]
  refine ⟨_, hloop, ?_⟩
  have hu4 := u4_even_iff_c4_odd (topFact (blockInt B L n0)) (blockInt B L n0) hme
  have hu5 := u5_even_iff_c5_even (topFact (blockInt B L n0)) (blockInt B L n0) hme
  have hc4 :
      factCoeff (blockInt B L n0) 4 % 2 = 0 ∨
        factCoeff (blockInt B L n0) 4 % 2 = 1 := by omega
  rcases hc4 with hc4 | hc4
  · have hc5 : factCoeff (blockInt B L n0) 5 % 2 = 0 := by omega
    have h4odd : uVal (topFact (blockInt B L n0)) (blockInt B L n0 % 120) 3 % 2 = 1 := by
      have : ¬ (uVal (topFact (blockInt B L n0)) (blockInt B L n0 % 120) 3 % 2 = 0) := by
        rw [hu4]; omega
      omega
    have h5even : uVal (topFact (blockInt B L n0)) (blockInt B L n0 % 720) 4 % 2 = 0 :=
      hu5.mpr hc5
    have hpar := acc_two_steps_u4_odd_u5_even mid
      (uVal (topFact (blockInt B L n0)) (blockInt B L n0 % 720) 4)
      (uVal (topFact (blockInt B L n0)) (blockInt B L n0 % 120) 3) h4odd h5even
    omega
  · have h4even : uVal (topFact (blockInt B L n0)) (blockInt B L n0 % 120) 3 % 2 = 0 :=
      hu4.mpr hc4
    have hpar := acc_two_steps_u4_even mid
      (uVal (topFact (blockInt B L n0)) (blockInt B L n0 % 720) 4)
      (uVal (topFact (blockInt B L n0)) (blockInt B L n0 % 120) 3) h4even
    omega

theorem kappa_mod_eight_rem16_even_c4 (B L n0 : Nat)
    (h0 : L ≠ 0) (hL : L < B)
    (hm : 5 ≤ topFact (blockInt B L n0))
    (hme : topFact (blockInt B L n0) % 2 = 0)
    (hrem : blockInt B L n0 % 24 = 16) :
    kappa B L n0 % 8
      = (loopAdd (topFact (blockInt B L n0)) 3 16
          - (2 * n0 * topFact (blockInt B L n0) + 1)
          + 4 * ↑(factCoeff (blockInt B L n0) 4 % 2)) % 8 := by
  obtain ⟨acc', hsplit, hpar⟩ :=
    peel_acc_mod2_rem16_even B L n0 h0 hL hm hme hrem
  have hP4 : loopMul (topFact (blockInt B L n0)) 3 16 % 8 = 4 :=
    loopMul_rem16_eq_four_mod8_even _ hme
  unfold kappa; simp only
  rw [hsplit, loop_eq]
  generalize hPeq : loopMul (topFact (blockInt B L n0)) 3 16 = P
  generalize hQeq : loopAdd (topFact (blockInt B L n0)) 3 16 = Q
  have hPform : P % 8 = 4 := by rw [← hPeq]; exact hP4
  obtain ⟨k, hk⟩ : ∃ k : Int, P = 8 * k + 4 := ⟨P / 8, by omega⟩
  have hr : acc' % 2 = 0 ∨ acc' % 2 = 1 := by omega
  rcases hr with hr | hr
  · obtain ⟨b, hb⟩ := (Int.dvd_iff_emod_eq_zero (a := (2 : Int)) (b := acc')).mpr hr
    have hba : b * (2 * k + 1) = 2 * b * k + b := by
      calc b * (2 * k + 1)
          = b * (2 * k) + b * 1 := by rw [Int.mul_add]
        _ = b * (2 * k) + b := by rw [Int.mul_one]
        _ = (b * 2) * k + b := by rw [Int.mul_assoc]
        _ = (2 * b) * k + b := by rw [Int.mul_comm b 2]
        _ = 2 * b * k + b := by rw [Int.mul_assoc]
    have hprod : acc' * P = 8 * (2 * b * k + b) := by
      rw [hb, hk]
      have h24 : (2 : Int) * 4 = 8 := by decide
      have hx : (8 : Int) * k + 4 = 4 * (2 * k + 1) := by omega
      calc (2 * b) * (8 * k + 4)
          = (2 * b) * (4 * (2 * k + 1)) := by rw [hx]
        _ = 2 * b * 4 * (2 * k + 1) := by rw [← Int.mul_assoc]
        _ = 8 * b * (2 * k + 1) := by
            have : (2 : Int) * b * 4 = 8 * b := by
              rw [Int.mul_assoc 2 b 4, Int.mul_comm b 4, ← Int.mul_assoc, h24]
            rw [this]
        _ = 8 * (b * (2 * k + 1)) := by rw [Int.mul_assoc]
        _ = 8 * (2 * b * k + b) := by rw [hba]
    have g :
        acc' * P + Q - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) + 1)
          = (Q - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) + 1) + 4 * (acc' % 2))
            + 8 * (2 * b * k + b) := by
      rw [hprod, hr]; omega
    rw [g, Int.add_mul_emod_self_left, hpar]
  · obtain ⟨b, hb⟩ : ∃ b, acc' = 2 * b + 1 := ⟨acc' / 2, by omega⟩
    have hba : b * (2 * k + 1) = 2 * b * k + b := by
      calc b * (2 * k + 1)
          = b * (2 * k) + b * 1 := by rw [Int.mul_add]
        _ = b * (2 * k) + b := by rw [Int.mul_one]
        _ = (b * 2) * k + b := by rw [Int.mul_assoc]
        _ = (2 * b) * k + b := by rw [Int.mul_comm b 2]
        _ = 2 * b * k + b := by rw [Int.mul_assoc]
    have hprod : acc' * P = 8 * (2 * b * k + b + k) + 4 := by
      rw [hb, hk]
      have h24 : (2 : Int) * 4 = 8 := by decide
      have hx : (8 : Int) * k + 4 = 4 * (2 * k + 1) := by omega
      calc (2 * b + 1) * (8 * k + 4)
          = (2 * b + 1) * (4 * (2 * k + 1)) := by rw [hx]
        _ = 2 * b * (4 * (2 * k + 1)) + 1 * (4 * (2 * k + 1)) := by rw [Int.add_mul]
        _ = 8 * b * (2 * k + 1) + 4 * (2 * k + 1) := by
            have h1 : (2 : Int) * b * (4 * (2 * k + 1)) = 8 * b * (2 * k + 1) := by
              have : (2 : Int) * b * 4 = 8 * b := by
                rw [Int.mul_assoc 2 b 4, Int.mul_comm b 4, ← Int.mul_assoc, h24]
              rw [← Int.mul_assoc, this, Int.mul_assoc]
            have h2 : (1 : Int) * (4 * (2 * k + 1)) = 4 * (2 * k + 1) := by rw [Int.one_mul]
            rw [h1, h2]
        _ = 8 * (b * (2 * k + 1)) + (8 * k + 4) := by
            have : (4 : Int) * (2 * k + 1) = 8 * k + 4 := by omega
            rw [this, Int.mul_assoc]
        _ = 8 * (b * (2 * k + 1)) + 8 * k + 4 := by rw [← Int.add_assoc]
        _ = 8 * (2 * b * k + b) + 8 * k + 4 := by rw [hba]
        _ = 8 * (2 * b * k + b + k) + 4 := by
            have : 8 * (2 * b * k + b) + 8 * k = 8 * (2 * b * k + b + k) := by
              calc 8 * (2 * b * k + b) + 8 * k
                  = 8 * ((2 * b * k + b) + k) := by rw [← Int.mul_add]
                _ = 8 * (2 * b * k + b + k) := by rfl
            rw [this]
    have g :
        acc' * P + Q - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) + 1)
          = (Q - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) + 1) + 4 * (acc' % 2))
            + 8 * (2 * b * k + b + k) := by
      rw [hprod, hr]; omega
    rw [g, Int.add_mul_emod_self_left, hpar]


/-! ### 6t. Rem-8 m≡2: peelAccParity closes the leak

Even UniqueVal resets peeled-acc parity to 1; odd flips it.  The function
peelAccParity is that update rule from m down through 4, so

  κ ≡ (Q₃ − 2 n₀ m − 1) + 4 · peelAccParity(m, N, n₀)  (mod 8)

on the rem-8 m≡2 class (P₃≡4).  When c₄ is odd, rem-8 forces c₅ even, hence
both u₄ and u₅ even, and the two-step peel yields acc'≡1, i.e. κ ≡ base+4.
-/

/-! Rem-8 m≡2: even-m peel parity core. -/

theorem acc_mul_u_even (acc u : Int) (hu : u % 2 = 0) :
    (acc * u + 1) % 2 = 1 := by
  have h0 : (acc * u) % 2 = 0 := by rw [Int.mul_emod, hu]; omega
  rw [Int.add_emod, h0]; decide

theorem acc_mul_u_odd (acc u : Int) (hu : u % 2 = 1) :
    (acc * u + 1) % 2 = (acc % 2 + 1) % 2 := by
  have hprod : (acc * u) % 2 = acc % 2 := by rw [Int.mul_emod, hu]; omega
  rw [Int.add_emod, hprod]
  omega

def peelAccParity (m : Nat) : Nat → Nat → Int → Int
  | 0, _, acc2 => acc2 % 2
  | 1, _, acc2 => acc2 % 2
  | 2, _, acc2 => acc2 % 2
  | 3, _, acc2 => acc2 % 2
  | n + 1, rem, acc2 =>
      let u := uVal m rem n
      let acc2' : Int := if u % 2 = 0 then 1 else (acc2 + 1) % 2
      peelAccParity m n (rem % fact (n + 1)) acc2'

theorem peelAccParity_succ (m n rem : Nat) (acc2 : Int) (h : 3 ≤ n) :
    peelAccParity m (n + 1) rem acc2 =
      peelAccParity m n (rem % fact (n + 1))
        (if uVal m rem n % 2 = 0 then (1 : Int) else (acc2 + 1) % 2) := by
  match n with
  | 0 | 1 | 2 => omega
  | n + 3 => rfl

theorem loop_step (m rem k : Nat) (acc : Int) :
    kappa.loop m (k + 1) rem acc =
      kappa.loop m k (rem % fact (k + 1)) (acc * uVal m rem k + 1) := by
  change kappa.loop m (k + 1) rem acc = _
  simp only [kappa.loop, uVal]
  rw [← Nat.mod_eq_sub_div_mul]

private theorem if_parity_is_bit (acc : Int) (u : Int) :
    (if u % 2 = 0 then (1 : Int) else (acc % 2 + 1) % 2) % 2 =
      (if u % 2 = 0 then (1 : Int) else (acc % 2 + 1) % 2) := by
  by_cases hu : u % 2 = 0
  · simp only [hu, ↓reduceIte]; decide
  · simp only [hu, ↓reduceIte]; omega

private theorem parity_update (acc : Int) (u : Int) :
    (acc * u + 1) % 2 =
      (if u % 2 = 0 then (1 : Int) else (acc % 2 + 1) % 2) := by
  have hu : u % 2 = 0 ∨ u % 2 = 1 := by omega
  rcases hu with hu | hu
  · simp only [hu, ↓reduceIte]; exact acc_mul_u_even acc u hu
  · have hne : ¬ (u % 2 = 0) := by omega
    simp only [hne, ↓reduceIte]; exact acc_mul_u_odd acc u hu

/-- Peel from `4 + t` down to 3. -/
theorem loop_peel_acc_parity_go (m : Nat) (_hm : m % 2 = 0) :
    ∀ (t rem : Nat) (acc : Int),
      ∃ acc', kappa.loop m (4 + t) rem acc =
          kappa.loop m 3 (rem % fact 4) acc' ∧
        acc' % 2 = peelAccParity m (4 + t) rem (acc % 2)
  | 0, rem, acc => by
      refine ⟨acc * uVal m rem 3 + 1, loop_step m rem 3 acc, ?_⟩
      change (_ * _ + 1) % 2 =
        peelAccParity m 3 (rem % fact 4)
          (if uVal m rem 3 % 2 = 0 then 1 else (acc % 2 + 1) % 2)
      simp only [peelAccParity]
      rw [parity_update, if_parity_is_bit]
  | t + 1, rem, acc => by
      have hstep := loop_step m rem (4 + t) acc
      obtain ⟨acc', hloop, hpar⟩ :=
        loop_peel_acc_parity_go m ‹_› t (rem % fact (4 + t + 1))
          (acc * uVal m rem (4 + t) + 1)
      refine ⟨acc', ?_, ?_⟩
      · have hz : 4 + (t + 1) = (4 + t) + 1 := by omega
        rw [hz, hstep, hloop]
        have hmod : rem % fact (4 + t + 1) % fact 4 = rem % fact 4 :=
          Nat.mod_mod_of_dvd rem (fact_dvd_fact (by omega : 4 ≤ 4 + t + 1))
        rw [hmod]
      · have hk : 3 ≤ 4 + t := by omega
        have hz : 4 + (t + 1) = (4 + t) + 1 := by omega
        rw [hz, peelAccParity_succ m (4 + t) rem (acc % 2) hk, hpar, parity_update]

theorem loop_peel_acc_parity (m : Nat) (hm : m % 2 = 0)
    (n rem : Nat) (acc : Int) (hn : 4 ≤ n) :
    ∃ acc', kappa.loop m n rem acc =
        kappa.loop m 3 (rem % fact 4) acc' ∧
      acc' % 2 = peelAccParity m n rem (acc % 2) := by
  obtain ⟨t, ht⟩ : ∃ t, n = 4 + t := ⟨n - 4, by omega⟩
  subst ht
  exact loop_peel_acc_parity_go m hm t rem acc

/-- Rem-8, m≡2 (mod 4): κ ≡ (Q₃ − 2 n₀ m − 1) + 4 · peelAccParity (mod 8). -/
theorem kappa_mod_eight_rem8_m2_peel (B L n0 : Nat)
    (hm4 : 4 ≤ topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 8)
    (hm2 : topFact (blockInt B L n0) % 4 = 2) :
    kappa B L n0 % 8
      = (loopAdd (topFact (blockInt B L n0)) 3 8
          - (2 * n0 * topFact (blockInt B L n0) + 1)
          + 4 * peelAccParity (topFact (blockInt B L n0))
              (topFact (blockInt B L n0)) (blockInt B L n0)
              ((n0 : Int) % 2)) % 8 := by
  have hme : topFact (blockInt B L n0) % 2 = 0 := by omega
  obtain ⟨acc', hsplit, hpar⟩ :=
    loop_peel_acc_parity (topFact (blockInt B L n0)) hme
      (topFact (blockInt B L n0)) (blockInt B L n0) (n0 : Int) hm4
  have h24 : blockInt B L n0 % fact 4 = 8 := by
    rw [show fact 4 = 24 from rfl, hrem]
  have hP4 : loopMul (topFact (blockInt B L n0)) 3 8 % 8 = 4 :=
    loopMul_rem8_eq_four_mod8 _ hm2
  unfold kappa; simp only
  rw [hsplit, h24, loop_eq]
  generalize hPeq : loopMul (topFact (blockInt B L n0)) 3 8 = P
  generalize hQeq : loopAdd (topFact (blockInt B L n0)) 3 8 = Q
  have hPform : P % 8 = 4 := by rw [← hPeq]; exact hP4
  obtain ⟨k, hk⟩ : ∃ k : Int, P = 8 * k + 4 := ⟨P / 8, by omega⟩
  have hr : acc' % 2 = 0 ∨ acc' % 2 = 1 := by omega
  rcases hr with hr | hr
  · obtain ⟨b, hb⟩ := (Int.dvd_iff_emod_eq_zero (a := (2 : Int)) (b := acc')).mpr hr
    have hba : b * (2 * k + 1) = 2 * b * k + b := by
      calc b * (2 * k + 1)
          = b * (2 * k) + b * 1 := by rw [Int.mul_add]
        _ = b * (2 * k) + b := by rw [Int.mul_one]
        _ = (b * 2) * k + b := by rw [Int.mul_assoc]
        _ = (2 * b) * k + b := by rw [Int.mul_comm b 2]
        _ = 2 * b * k + b := by rw [Int.mul_assoc]
    have hprod : acc' * P = 8 * (2 * b * k + b) := by
      rw [hb, hk]
      have h24' : (2 : Int) * 4 = 8 := by decide
      have hx : (8 : Int) * k + 4 = 4 * (2 * k + 1) := by omega
      calc (2 * b) * (8 * k + 4)
          = (2 * b) * (4 * (2 * k + 1)) := by rw [hx]
        _ = 2 * b * 4 * (2 * k + 1) := by rw [← Int.mul_assoc]
        _ = 8 * b * (2 * k + 1) := by
            have : (2 : Int) * b * 4 = 8 * b := by
              rw [Int.mul_assoc 2 b 4, Int.mul_comm b 4, ← Int.mul_assoc, h24']
            rw [this]
        _ = 8 * (b * (2 * k + 1)) := by rw [Int.mul_assoc]
        _ = 8 * (2 * b * k + b) := by rw [hba]
    have g :
        acc' * P + Q - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) + 1)
          = (Q - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) + 1) + 4 * (acc' % 2))
            + 8 * (2 * b * k + b) := by
      rw [hprod, hr]; omega
    rw [g, Int.add_mul_emod_self_left, hpar]
  · obtain ⟨b, hb⟩ : ∃ b, acc' = 2 * b + 1 := ⟨acc' / 2, by omega⟩
    have hba : b * (2 * k + 1) = 2 * b * k + b := by
      calc b * (2 * k + 1)
          = b * (2 * k) + b * 1 := by rw [Int.mul_add]
        _ = b * (2 * k) + b := by rw [Int.mul_one]
        _ = (b * 2) * k + b := by rw [Int.mul_assoc]
        _ = (2 * b) * k + b := by rw [Int.mul_comm b 2]
        _ = 2 * b * k + b := by rw [Int.mul_assoc]
    have hprod : acc' * P = 8 * (2 * b * k + b + k) + 4 := by
      rw [hb, hk]
      have h24' : (2 : Int) * 4 = 8 := by decide
      have hx : (8 : Int) * k + 4 = 4 * (2 * k + 1) := by omega
      calc (2 * b + 1) * (8 * k + 4)
          = (2 * b + 1) * (4 * (2 * k + 1)) := by rw [hx]
        _ = 2 * b * (4 * (2 * k + 1)) + 1 * (4 * (2 * k + 1)) := by rw [Int.add_mul]
        _ = 8 * b * (2 * k + 1) + 4 * (2 * k + 1) := by
            have h1 : (2 : Int) * b * (4 * (2 * k + 1)) = 8 * b * (2 * k + 1) := by
              have : (2 : Int) * b * 4 = 8 * b := by
                rw [Int.mul_assoc 2 b 4, Int.mul_comm b 4, ← Int.mul_assoc, h24']
              rw [← Int.mul_assoc, this, Int.mul_assoc]
            have h2 : (1 : Int) * (4 * (2 * k + 1)) = 4 * (2 * k + 1) := by rw [Int.one_mul]
            rw [h1, h2]
        _ = 8 * (b * (2 * k + 1)) + (8 * k + 4) := by
            have : (4 : Int) * (2 * k + 1) = 8 * k + 4 := by omega
            rw [this, Int.mul_assoc]
        _ = 8 * (b * (2 * k + 1)) + 8 * k + 4 := by rw [← Int.add_assoc]
        _ = 8 * (2 * b * k + b) + 8 * k + 4 := by rw [hba]
        _ = 8 * (2 * b * k + b + k) + 4 := by
            have : 8 * (2 * b * k + b) + 8 * k = 8 * (2 * b * k + b + k) := by
              calc 8 * (2 * b * k + b) + 8 * k
                  = 8 * ((2 * b * k + b) + k) := by rw [← Int.mul_add]
                _ = 8 * (2 * b * k + b + k) := by rfl
            rw [this]
    have g :
        acc' * P + Q - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) + 1)
          = (Q - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) + 1) + 4 * (acc' % 2))
            + 8 * (2 * b * k + b + k) := by
      rw [hprod, hr]; omega
    rw [g, Int.add_mul_emod_self_left, hpar]

/-- Rem-8 m≡2 with c₄ odd: peel parity is 1, so κ ≡ base + 4 (mod 8). -/
theorem kappa_mod_eight_rem8_m2_c4_odd (B L n0 : Nat)
    (h0 : L ≠ 0) (hL : L < B)
    (hm5 : 5 ≤ topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 8)
    (hm2 : topFact (blockInt B L n0) % 4 = 2)
    (hc4 : factCoeff (blockInt B L n0) 4 % 2 = 1) :
    kappa B L n0 % 8
      = (loopAdd (topFact (blockInt B L n0)) 3 8
          - (2 * n0 * topFact (blockInt B L n0) + 1) + 4) % 8 := by
  have hme : topFact (blockInt B L n0) % 2 = 0 := by omega
  have h48 := blockInt_rem8_mod_forty_eight B L n0 h0 hL hrem
  have hc45 := factCoeff_four_ne_five_mod2_of_rem8_48 _ h48
  have hc5 : factCoeff (blockInt B L n0) 5 % 2 = 0 := by omega
  have hu4 : uVal (topFact (blockInt B L n0)) (blockInt B L n0 % 120) 3 % 2 = 0 :=
    (u4_even_iff_c4_odd _ _ hme).mpr hc4
  have hu5 : uVal (topFact (blockInt B L n0)) (blockInt B L n0 % 720) 4 % 2 = 0 :=
    (u5_even_iff_c5_even _ _ hme).mpr hc5
  -- peel to 5, then two steps; both u4,u5 even ⇒ acc' ≡ 1
  have hNlt := topFact_lt (blockInt B L n0)
  have hm5' : 5 < topFact (blockInt B L n0) ∨ topFact (blockInt B L n0) = 5 := by omega
  obtain ⟨mid, hloop0⟩ : ∃ mid,
      kappa.loop (topFact (blockInt B L n0)) (topFact (blockInt B L n0))
          (blockInt B L n0) (n0 : Int) =
        kappa.loop (topFact (blockInt B L n0)) 5 (blockInt B L n0 % 720) mid := by
    rcases hm5' with hlt | heq
    · obtain ⟨mid, h⟩ :=
        loop_split (topFact (blockInt B L n0)) (topFact (blockInt B L n0)) 5
          (blockInt B L n0) (n0 : Int) hlt
      refine ⟨mid, ?_⟩
      rwa [show fact 6 = 720 from rfl] at h
    · refine ⟨(n0 : Int), ?_⟩
      have hN : blockInt B L n0 < 720 := by
        have : blockInt B L n0 < fact (5 + 1) := by simpa [heq] using hNlt
        simpa [show fact 6 = 720 from rfl] using this
      have : blockInt B L n0 % 720 = blockInt B L n0 := Nat.mod_eq_of_lt hN
      simp only [heq, this]
  have h24 : blockInt B L n0 % fact 4 = 8 := by
    rw [show fact 4 = 24 from rfl, hrem]
  have hloop :
      kappa.loop (topFact (blockInt B L n0)) (topFact (blockInt B L n0))
          (blockInt B L n0) n0 =
        kappa.loop (topFact (blockInt B L n0)) 3 8
          ((mid * uVal (topFact (blockInt B L n0)) (blockInt B L n0 % 720) 4 + 1) *
            uVal (topFact (blockInt B L n0)) (blockInt B L n0 % 120) 3 + 1) := by
    rw [hloop0, two_steps_from_five, h24]
  let acc' :=
    (mid * uVal (topFact (blockInt B L n0)) (blockInt B L n0 % 720) 4 + 1) *
      uVal (topFact (blockInt B L n0)) (blockInt B L n0 % 120) 3 + 1
  have hacc1 : acc' % 2 = 1 :=
    acc_two_steps_u4_even mid
      (uVal (topFact (blockInt B L n0)) (blockInt B L n0 % 720) 4)
      (uVal (topFact (blockInt B L n0)) (blockInt B L n0 % 120) 3) hu4
  have hP4 : loopMul (topFact (blockInt B L n0)) 3 8 % 8 = 4 :=
    loopMul_rem8_eq_four_mod8 _ hm2
  unfold kappa; simp only
  rw [hloop, loop_eq]
  generalize hPeq : loopMul (topFact (blockInt B L n0)) 3 8 = P
  generalize hQeq : loopAdd (topFact (blockInt B L n0)) 3 8 = Q
  have hPform : P % 8 = 4 := by rw [← hPeq]; exact hP4
  obtain ⟨k, hk⟩ : ∃ k : Int, P = 8 * k + 4 := ⟨P / 8, by omega⟩
  -- acc' odd: same product calc as odd branch
  obtain ⟨b, hb⟩ : ∃ b, acc' = 2 * b + 1 := ⟨acc' / 2, by omega⟩
  have hba : b * (2 * k + 1) = 2 * b * k + b := by
    calc b * (2 * k + 1)
        = b * (2 * k) + b * 1 := by rw [Int.mul_add]
      _ = b * (2 * k) + b := by rw [Int.mul_one]
      _ = (b * 2) * k + b := by rw [Int.mul_assoc]
      _ = (2 * b) * k + b := by rw [Int.mul_comm b 2]
      _ = 2 * b * k + b := by rw [Int.mul_assoc]
  have hprod : acc' * P = 8 * (2 * b * k + b + k) + 4 := by
    rw [hb, hk]
    have h24' : (2 : Int) * 4 = 8 := by decide
    have hx : (8 : Int) * k + 4 = 4 * (2 * k + 1) := by omega
    calc (2 * b + 1) * (8 * k + 4)
        = (2 * b + 1) * (4 * (2 * k + 1)) := by rw [hx]
      _ = 2 * b * (4 * (2 * k + 1)) + 1 * (4 * (2 * k + 1)) := by rw [Int.add_mul]
      _ = 8 * b * (2 * k + 1) + 4 * (2 * k + 1) := by
          have h1 : (2 : Int) * b * (4 * (2 * k + 1)) = 8 * b * (2 * k + 1) := by
            have : (2 : Int) * b * 4 = 8 * b := by
              rw [Int.mul_assoc 2 b 4, Int.mul_comm b 4, ← Int.mul_assoc, h24']
            rw [← Int.mul_assoc, this, Int.mul_assoc]
          have h2 : (1 : Int) * (4 * (2 * k + 1)) = 4 * (2 * k + 1) := by rw [Int.one_mul]
          rw [h1, h2]
      _ = 8 * (b * (2 * k + 1)) + (8 * k + 4) := by
          have : (4 : Int) * (2 * k + 1) = 8 * k + 4 := by omega
          rw [this, Int.mul_assoc]
      _ = 8 * (b * (2 * k + 1)) + 8 * k + 4 := by rw [← Int.add_assoc]
      _ = 8 * (2 * b * k + b) + 8 * k + 4 := by rw [hba]
      _ = 8 * (2 * b * k + b + k) + 4 := by
          have : 8 * (2 * b * k + b) + 8 * k = 8 * (2 * b * k + b + k) := by
            calc 8 * (2 * b * k + b) + 8 * k
                = 8 * ((2 * b * k + b) + k) := by rw [← Int.mul_add]
              _ = 8 * (2 * b * k + b + k) := by rfl
          rw [this]
  have g :
      acc' * P + Q - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) + 1)
        = (Q - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) + 1) + 4)
          + 8 * (2 * b * k + b + k) := by
    rw [hprod]; omega
  rw [g, Int.add_mul_emod_self_left]

/-! ### Phase-0 certificates for former leak classes (§6s/6t)

Rem-16 even: κ ≡ −2 n₀ m + 4(1+c₄) (mod 8).  Rem-8 m≡2 with c₄ odd:
κ ≡ 2 − 2 n₀ m (mod 8).  Rem-8 m≡2 any c₄: κ ≡ 2m+10−2n₀m+4·peel (mod 8)
(covers the c₄-even residual).  At phase 0, matching predictions and
a%8 ≠ b%8 kill.  `same_kappa_mod8_phase0_no_collision` factors the tile dance.
-/

/-- Fold Q on rem-8 m≡2: κ ≡ 2m + 10 − 2n₀m + 4·peelAccParity (mod 8). -/
theorem kappa_mod_eight_rem8_m2_peel_simp (B L n0 : Nat)
    (hm4 : 4 ≤ topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 8)
    (hm2 : topFact (blockInt B L n0) % 4 = 2) :
    kappa B L n0 % 8
      = ((2 : Int) * ↑(topFact (blockInt B L n0)) + 10
          - 2 * (n0 : Int) * ↑(topFact (blockInt B L n0))
          + 4 * peelAccParity (topFact (blockInt B L n0))
              (topFact (blockInt B L n0)) (blockInt B L n0)
              ((n0 : Int) % 2)) % 8 := by
  have h := kappa_mod_eight_rem8_m2_peel B L n0 hm4 hrem hm2
  rw [loopAdd_rem8_eq] at h
  have hform :
      (2 : Int) * ↑(topFact (blockInt B L n0)) + 11
          - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) + 1)
          + 4 * peelAccParity (topFact (blockInt B L n0))
              (topFact (blockInt B L n0)) (blockInt B L n0)
              ((n0 : Int) % 2)
        = (2 : Int) * ↑(topFact (blockInt B L n0)) + 10
          - 2 * (n0 : Int) * ↑(topFact (blockInt B L n0))
          + 4 * peelAccParity (topFact (blockInt B L n0))
              (topFact (blockInt B L n0)) (blockInt B L n0)
              ((n0 : Int) % 2) := by omega
  rwa [hform] at h

theorem kappa_toNat_mod8_rem8_m2_peel (B L n0 : Nat)
    (hm4 : 4 ≤ topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 8)
    (hm2 : topFact (blockInt B L n0) % 4 = 2) :
    (kappa B L n0).toNat % 8
      = (((2 : Int) * ↑(topFact (blockInt B L n0)) + 10
          - 2 * (n0 : Int) * ↑(topFact (blockInt B L n0))
          + 4 * peelAccParity (topFact (blockInt B L n0))
              (topFact (blockInt B L n0)) (blockInt B L n0)
              ((n0 : Int) % 2)) % 8).toNat := by
  rw [kappa_toNat_mod8, kappa_mod_eight_rem8_m2_peel_simp B L n0 hm4 hrem hm2]

/-- Rem-16 even: κ ≡ −2 n₀ m + 4(1 + c₄) (mod 8). -/
theorem kappa_mod_eight_rem16_even_c4_simp (B L n0 : Nat)
    (h0 : L ≠ 0) (hL : L < B)
    (hm : 5 ≤ topFact (blockInt B L n0))
    (hme : topFact (blockInt B L n0) % 2 = 0)
    (hrem : blockInt B L n0 % 24 = 16) :
    kappa B L n0 % 8
      = (-(2 * (n0 : Int) * ↑(topFact (blockInt B L n0)))
          + 4 * (1 + ↑(factCoeff (blockInt B L n0) 4 % 2))) % 8 := by
  have h := kappa_mod_eight_rem16_even_c4 B L n0 h0 hL hm hme hrem
  rw [loopAdd_rem16_eq] at h
  -- LHS: 4m+13-(2n0m+1)+4c = 4m+12-2n0m+4c
  have hc : factCoeff (blockInt B L n0) 4 % 2 = 0 ∨
      factCoeff (blockInt B L n0) 4 % 2 = 1 := by omega
  obtain ⟨a, ha⟩ : ∃ a, topFact (blockInt B L n0) = 2 * a :=
    ⟨topFact (blockInt B L n0) / 2, by omega⟩
  -- 4m+13-(2n0m+1)+4c = 4m+12-2n0m+4c; m=2a ⇒ 8a+12-4n0·a+4c
  rcases hc with hc | hc
  · -- c=0: = 8(a+1) + (-2n0m + 4)
    have hform :
        (4 : Int) * ↑(topFact (blockInt B L n0)) + 13
            - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) + 1)
            + 4 * ↑(factCoeff (blockInt B L n0) 4 % 2)
          = 8 * ((a : Int) + 1)
            + (-(2 * (n0 : Int) * ↑(topFact (blockInt B L n0))) + 4) := by
      rw [ha, hc]; push_cast; omega
    rw [hform, Int.add_emod, Int.mul_emod_right, Int.zero_add, Int.emod_emod] at h
    have htarget :
        (-(2 * (n0 : Int) * ↑(topFact (blockInt B L n0)))
            + 4 * (1 + ↑(factCoeff (blockInt B L n0) 4 % 2)))
          = (-(2 * (n0 : Int) * ↑(topFact (blockInt B L n0))) + 4) := by
      rw [hc]; omega
    rwa [← htarget] at h
  · -- c=1: = 8(a+2) + (-2n0m); target -2n0m+8 ≡ -2n0m (mod 8) via +8
    have hform :
        (4 : Int) * ↑(topFact (blockInt B L n0)) + 13
            - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) + 1)
            + 4 * ↑(factCoeff (blockInt B L n0) 4 % 2)
          = 8 * ((a : Int) + 2)
            + (-(2 * (n0 : Int) * ↑(topFact (blockInt B L n0)))) := by
      rw [ha, hc]; push_cast; omega
    rw [hform, Int.add_emod, Int.mul_emod_right, Int.zero_add, Int.emod_emod] at h
    have htarget :
        (-(2 * (n0 : Int) * ↑(topFact (blockInt B L n0)))
            + 4 * (1 + ↑(factCoeff (blockInt B L n0) 4 % 2))) % 8
          = (-(2 * (n0 : Int) * ↑(topFact (blockInt B L n0)))) % 8 := by
      rw [hc]; omega
    rwa [← htarget] at h

theorem kappa_toNat_mod8_rem16_even_c4 (B L n0 : Nat)
    (h0 : L ≠ 0) (hL : L < B)
    (hm : 5 ≤ topFact (blockInt B L n0))
    (hme : topFact (blockInt B L n0) % 2 = 0)
    (hrem : blockInt B L n0 % 24 = 16) :
    (kappa B L n0).toNat % 8
      = ((-(2 * (n0 : Int) * ↑(topFact (blockInt B L n0)))
          + 4 * (1 + ↑(factCoeff (blockInt B L n0) 4 % 2))) % 8).toNat := by
  rw [kappa_toNat_mod8, kappa_mod_eight_rem16_even_c4_simp B L n0 h0 hL hm hme hrem]

/-- Rem-8 m≡2, c₄ odd: κ ≡ 2 − 2 n₀ m (mod 8). -/
theorem kappa_mod_eight_rem8_m2_c4_odd_simp (B L n0 : Nat)
    (h0 : L ≠ 0) (hL : L < B)
    (hm5 : 5 ≤ topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 8)
    (hm2 : topFact (blockInt B L n0) % 4 = 2)
    (hc4 : factCoeff (blockInt B L n0) 4 % 2 = 1) :
    kappa B L n0 % 8
      = ((2 : Int) - 2 * (n0 : Int) * ↑(topFact (blockInt B L n0))) % 8 := by
  have h := kappa_mod_eight_rem8_m2_c4_odd B L n0 h0 hL hm5 hrem hm2 hc4
  rw [loopAdd_rem8_eq] at h
  obtain ⟨k, hk⟩ : ∃ k, topFact (blockInt B L n0) = 4 * k + 2 :=
    ⟨topFact (blockInt B L n0) / 4, by omega⟩
  have hform :
      (2 : Int) * ↑(topFact (blockInt B L n0)) + 11
          - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) + 1) + 4
        = 8 * ((k : Int) + 2)
          + ((2 : Int) - 2 * (n0 : Int) * ↑(topFact (blockInt B L n0))) := by
    rw [hk]; push_cast; omega
  rw [hform, Int.add_emod, Int.mul_emod_right, Int.zero_add, Int.emod_emod] at h
  exact h

theorem kappa_toNat_mod8_rem8_m2_c4_odd (B L n0 : Nat)
    (h0 : L ≠ 0) (hL : L < B)
    (hm5 : 5 ≤ topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 8)
    (hm2 : topFact (blockInt B L n0) % 4 = 2)
    (hc4 : factCoeff (blockInt B L n0) 4 % 2 = 1) :
    (kappa B L n0).toNat % 8
      = (((2 : Int) - 2 * (n0 : Int) * ↑(topFact (blockInt B L n0))) % 8).toNat := by
  rw [kappa_toNat_mod8, kappa_mod_eight_rem8_m2_c4_odd_simp B L n0 h0 hL hm5 hrem hm2 hc4]

/-- Phase-0 rem-16 even: same −2n₀m+4(1+c₄) mod 8 and a%8 ≠ b%8 ⇒ no collision. -/
theorem rem16_even_phase0_mod8_no_collision (B L a b : Nat)
    (h0 : L ≠ 0) (hL : L < B)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hma : 5 ≤ topFact (blockInt B L a))
    (hmb : 5 ≤ topFact (blockInt B L b))
    (hmea : topFact (blockInt B L a) % 2 = 0)
    (hmeb : topFact (blockInt B L b) % 2 = 0)
    (hrema : blockInt B L a % 24 = 16)
    (hremb : blockInt B L b % 24 = 16)
    (hsame :
      ((-(2 * (a : Int) * ↑(topFact (blockInt B L a)))
          + 4 * (1 + ↑(factCoeff (blockInt B L a) 4 % 2))) % 8).toNat =
        ((-(2 * (b : Int) * ↑(topFact (blockInt B L b)))
          + 4 * (1 + ↑(factCoeff (blockInt B L b) 4 % 2))) % 8).toNat)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hp : 2 * L ∣ hexLen (kappa B L a).toNat)
    (hpar : a % 8 ≠ b % 8) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  refine same_kappa_mod8_phase0_no_collision B L a b h0 ha hb ?_ hw hw2 hp hpar
  rw [kappa_toNat_mod8_rem16_even_c4 B L a h0 hL hma hmea hrema,
    kappa_toNat_mod8_rem16_even_c4 B L b h0 hL hmb hmeb hremb, hsame]

/-- Phase-0 rem-8 m≡2 with c₄ odd: same (2−2n₀m) mod 8 and a%8 ≠ b%8 ⇒ no collision. -/
theorem rem8_m2_c4_odd_phase0_mod8_no_collision (B L a b : Nat)
    (h0 : L ≠ 0) (hL : L < B)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hma : 5 ≤ topFact (blockInt B L a))
    (hmb : 5 ≤ topFact (blockInt B L b))
    (hrema : blockInt B L a % 24 = 8)
    (hremb : blockInt B L b % 24 = 8)
    (hm2a : topFact (blockInt B L a) % 4 = 2)
    (hm2b : topFact (blockInt B L b) % 4 = 2)
    (hc4a : factCoeff (blockInt B L a) 4 % 2 = 1)
    (hc4b : factCoeff (blockInt B L b) 4 % 2 = 1)
    (hsame :
      (((2 : Int) - 2 * (a : Int) * ↑(topFact (blockInt B L a))) % 8).toNat =
        (((2 : Int) - 2 * (b : Int) * ↑(topFact (blockInt B L b))) % 8).toNat)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hp : 2 * L ∣ hexLen (kappa B L a).toNat)
    (hpar : a % 8 ≠ b % 8) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  refine same_kappa_mod8_phase0_no_collision B L a b h0 ha hb ?_ hw hw2 hp hpar
  rw [kappa_toNat_mod8_rem8_m2_c4_odd B L a h0 hL hma hrema hm2a hc4a,
    kappa_toNat_mod8_rem8_m2_c4_odd B L b h0 hL hmb hremb hm2b hc4b, hsame]

/-- **Phase-0 rem-8 m≡2 any c₄** (incl. former c₄-even leak): matching
2m+10−2n₀m+4·peel prediction + a%8 ≠ b%8 ⇒ no collision. -/
theorem rem8_m2_same_peel_phase0_mod8_no_collision (B L a b : Nat)
    (h0 : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hma : 4 ≤ topFact (blockInt B L a))
    (hmb : 4 ≤ topFact (blockInt B L b))
    (hrema : blockInt B L a % 24 = 8)
    (hremb : blockInt B L b % 24 = 8)
    (hm2a : topFact (blockInt B L a) % 4 = 2)
    (hm2b : topFact (blockInt B L b) % 4 = 2)
    (hsame :
      (((2 : Int) * ↑(topFact (blockInt B L a)) + 10
          - 2 * (a : Int) * ↑(topFact (blockInt B L a))
          + 4 * peelAccParity (topFact (blockInt B L a))
              (topFact (blockInt B L a)) (blockInt B L a)
              ((a : Int) % 2)) % 8).toNat =
        (((2 : Int) * ↑(topFact (blockInt B L b)) + 10
          - 2 * (b : Int) * ↑(topFact (blockInt B L b))
          + 4 * peelAccParity (topFact (blockInt B L b))
              (topFact (blockInt B L b)) (blockInt B L b)
              ((b : Int) % 2)) % 8).toNat)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hp : 2 * L ∣ hexLen (kappa B L a).toNat)
    (hpar : a % 8 ≠ b % 8) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  refine same_kappa_mod8_phase0_no_collision B L a b h0 ha hb ?_ hw hw2 hp hpar
  rw [kappa_toNat_mod8_rem8_m2_peel B L a hma hrema hm2a,
    kappa_toNat_mod8_rem8_m2_peel B L b hmb hremb hm2b, hsame]

/-! ### 6u. L=B impure rem: P≡2 closed via peelAccParity

Even m ⇒ 2 n₀ m ≡ 0 (mod 4), so
  κ ≡ acc' · P₃ + Q₃ − 1  (mod 4).
On rem ∈ {6,10,13,17,18,22} one has P₃ ≡ 2 (mod 4), hence
  κ ≡ Q₃ − 1 + 2 · (acc' % 2)  (mod 4),
and peelAccParity supplies that parity.  Full-length blocks satisfy
  N ≡ 16 B + n₀  (mod 24).
-/

private theorem two_mul_two (x : Int) : (2 : Int) * 2 * x = 4 * x := by
  have h22 : (2 : Int) * 2 = 4 := by decide
  rw [h22]

/-- Even m ⇒ 2 n₀ m ≡ 0 (mod 4). -/
theorem two_n0_m_zero_mod4 (n0 m : Nat) (hm : m % 2 = 0) :
    (2 * (n0 : Int) * ↑m) % 4 = 0 := by
  obtain ⟨a, ha⟩ : ∃ a, m = 2 * a := ⟨m / 2, by omega⟩
  rw [ha, ha_cast]
  have : (2 : Int) * ↑n0 * (2 * ↑a) = 4 * (↑n0 * ↑a) := by
    calc (2 : Int) * ↑n0 * (2 * ↑a)
        = 2 * (↑n0 * (2 * ↑a)) := by rw [Int.mul_assoc]
      _ = 2 * (2 * (↑n0 * ↑a)) := by
          rw [← Int.mul_assoc ↑n0, Int.mul_comm ↑n0 2, Int.mul_assoc]
      _ = (2 * 2) * (↑n0 * ↑a) := by rw [← Int.mul_assoc]
      _ = 4 * (↑n0 * ↑a) := two_mul_two _
  rw [this, Int.mul_emod_right]

/-- **Even-m peel law (mod 4).** κ ≡ acc'·P₃ + Q₃ − 1 (mod 4). -/
theorem kappa_mod_four_even_m (B L n0 : Nat)
    (hm : topFact (blockInt B L n0) % 2 = 0)
    (hm3 : 3 < topFact (blockInt B L n0)) :
    ∃ acc',
      kappa.loop (topFact (blockInt B L n0)) (topFact (blockInt B L n0))
          (blockInt B L n0) n0 =
        kappa.loop (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) acc' ∧
      kappa B L n0 % 4
        = (acc' * loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24)
            + loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) - 1) % 4 := by
  obtain ⟨acc', hsplit⟩ :=
    loop_split (topFact (blockInt B L n0)) (topFact (blockInt B L n0)) 3
      (blockInt B L n0) (n0 : Int) hm3
  have h24 : blockInt B L n0 % fact 4 = blockInt B L n0 % 24 := by
    rw [show fact 4 = 24 from rfl]
  refine ⟨acc', by rwa [h24] at hsplit, ?_⟩
  unfold kappa; simp only
  rw [hsplit, h24, loop_eq]
  generalize hPeq : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) = P
  generalize hQeq : loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) = Q
  have hm4 := two_n0_m_zero_mod4 n0 (topFact (blockInt B L n0)) hm
  have hflat :
      acc' * P + Q - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) + 1)
        = (acc' * P + Q - 1)
            - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0))) := by omega
  rw [hflat, Int.sub_emod, hm4]
  omega

private theorem two_mul_even_mod4 (b k : Int) :
    ((2 * b) * (4 * k + 2)) % 4 = 0 := by
  have hk : (4 : Int) * k + 2 = 2 * (2 * k + 1) := by omega
  rw [hk]
  have : (2 : Int) * b * (2 * (2 * k + 1)) = 4 * (b * (2 * k + 1)) := by
    calc (2 : Int) * b * (2 * (2 * k + 1))
        = 2 * (b * (2 * (2 * k + 1))) := by rw [Int.mul_assoc]
      _ = 2 * (2 * (b * (2 * k + 1))) := by
          rw [← Int.mul_assoc b, Int.mul_comm b 2, Int.mul_assoc]
      _ = (2 * 2) * (b * (2 * k + 1)) := by rw [← Int.mul_assoc]
      _ = 4 * (b * (2 * k + 1)) := two_mul_two _
  rw [this, Int.mul_emod_right]

private theorem two_mul_odd_mod4 (b k : Int) :
    ((2 * b + 1) * (4 * k + 2)) % 4 = 2 := by
  have hk : (4 : Int) * k + 2 = 2 * (2 * k + 1) := by omega
  rw [hk]
  have hprod :
      (2 * b + 1) * (2 * (2 * k + 1)) = 2 * ((2 * b + 1) * (2 * k + 1)) := by
    calc (2 * b + 1) * (2 * (2 * k + 1))
        = ((2 * b + 1) * 2) * (2 * k + 1) := by rw [← Int.mul_assoc]
      _ = (2 * (2 * b + 1)) * (2 * k + 1) := by rw [Int.mul_comm (2 * b + 1) 2]
      _ = 2 * ((2 * b + 1) * (2 * k + 1)) := by rw [Int.mul_assoc]
  rw [hprod]
  have hodd : ((2 * b + 1) * (2 * k + 1)) % 2 = 1 := by
    have h1 : (2 * b + 1) % 2 = 1 := by omega
    have h2 : (2 * k + 1) % 2 = 1 := by omega
    rw [Int.mul_emod, h1, h2]; decide
  omega

/-- When P₃ ≡ 2 (mod 4), acc'·P ≡ 2·(acc'%2) (mod 4). -/
theorem mul_two_mod4 (acc' P : Int) (hP : P % 4 = 2) :
    (acc' * P) % 4 = (2 * (acc' % 2)) % 4 := by
  obtain ⟨k, hk⟩ : ∃ k, P = 4 * k + 2 := ⟨P / 4, by omega⟩
  have hr : acc' % 2 = 0 ∨ acc' % 2 = 1 := by omega
  rcases hr with hr | hr
  · obtain ⟨b, hb⟩ : ∃ b, acc' = 2 * b := ⟨acc' / 2, by omega⟩
    have hb2 : (2 * b) % 2 = 0 := by omega
    rw [hb, hk, two_mul_even_mod4, hb2]
    decide
  · obtain ⟨b, hb⟩ : ∃ b, acc' = 2 * b + 1 := ⟨acc' / 2, by omega⟩
    have hb2 : (2 * b + 1) % 2 = 1 := by omega
    rw [hb, hk, two_mul_odd_mod4, hb2]
    decide

/-- **P≡2 leak law (mod 4).** -/
theorem kappa_mod_four_of_P_eq_two (B L n0 : Nat)
    (hm : topFact (blockInt B L n0) % 2 = 0)
    (hm3 : 3 < topFact (blockInt B L n0))
    (hP : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) % 4 = 2) :
    ∃ acc',
      kappa.loop (topFact (blockInt B L n0)) (topFact (blockInt B L n0))
          (blockInt B L n0) n0 =
        kappa.loop (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) acc' ∧
      kappa B L n0 % 4
        = (loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) - 1
            + 2 * (acc' % 2)) % 4 := by
  obtain ⟨acc', hsplit, hkap⟩ := kappa_mod_four_even_m B L n0 hm hm3
  refine ⟨acc', hsplit, ?_⟩
  have hmul :=
    mul_two_mod4 acc' (loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24)) hP
  have hadd :=
    Int.add_emod (acc' * loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24))
      (loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) - 1) 4
  have hadd2 :=
    Int.add_emod (2 * (acc' % 2))
      (loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) - 1) 4
  have hcomm :
      (2 * (acc' % 2)
          + (loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) - 1)) % 4
        = (loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) - 1
            + 2 * (acc' % 2)) % 4 := by
    rw [Int.add_comm]
  omega

private theorem two_times_odd_mod4 (t : Int) (h : t % 2 = 1) :
    (2 * t) % 4 = 2 := by omega

/-- Factor out a literal 2: odd·odd·2 ≡ 2 (mod 4). -/
private theorem product_lit2_mod4 (x y : Int) (hx : x % 2 = 1) (hy : y % 2 = 1) :
    (x * (y * 2)) % 4 = 2 := by
  have hprod : x * (y * 2) = 2 * (x * y) := by
    calc x * (y * 2)
        = x * (2 * y) := by rw [Int.mul_comm y 2]
      _ = (x * 2) * y := by rw [← Int.mul_assoc]
      _ = (2 * x) * y := by rw [Int.mul_comm x 2]
      _ = 2 * (x * y) := by rw [Int.mul_assoc]
  rw [hprod]
  have : (x * y) % 2 = 1 := by rw [Int.mul_emod, hx, hy]; decide
  exact two_times_odd_mod4 _ this

/-- Leading factor 2·x with x,y odd: (2·x)·(y·x) ≡ 2 (mod 4). -/
private theorem product_two_front_mod4 (x y : Int) (hx : x % 2 = 1) (hy : y % 2 = 1) :
    ((2 * x) * (y * x)) % 4 = 2 := by
  have hprod : (2 * x) * (y * x) = 2 * (x * (y * x)) := Int.mul_assoc 2 x (y * x)
  rw [hprod]
  have hyx : (y * x) % 2 = 1 := by rw [Int.mul_emod, hy, hx]; decide
  have : (x * (y * x)) % 2 = 1 := by rw [Int.mul_emod, hx, hyx]; decide
  exact two_times_odd_mod4 _ this

theorem loopMul_mod4_eq_two_rem6 (a : Nat) :
    loopMul (2 * a) 3 6 % 4 = 2 := by
  obtain ⟨hP, _⟩ := loop_three_PQ (2 * a) 6
  rw [hP, show (6 : Nat) % fact 3 = 0 from rfl, show (0 : Nat) % fact 2 = 0 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, show fact 3 = 6 from rfl,
    Nat.div_one, Nat.zero_div, show (6 : Nat) / 6 = 1 from rfl, ha_cast a]
  push_cast
  have hu0 : (2 * (a : Int) + 1) * 0 + 1 + 1 = (2 : Int) := by omega
  have hu1 : (2 * (a : Int) + 1) * 0 + 2 + 1 = (3 : Int) := by omega
  have hu2 : (2 * (a : Int) + 1) * 1 + 3 + 1 = 2 * (a : Int) + 5 := by omega
  rw [hu0, hu1, hu2]
  exact product_lit2_mod4 (2 * (a : Int) + 5) 3 (by omega) (by decide)

theorem loopMul_mod4_eq_two_rem10 (a : Nat) :
    loopMul (2 * a) 3 10 % 4 = 2 := by
  obtain ⟨hP, _⟩ := loop_three_PQ (2 * a) 10
  rw [hP, show (10 : Nat) % fact 3 = 4 from rfl, show (4 : Nat) % fact 2 = 0 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, show fact 3 = 6 from rfl,
    Nat.div_one, show (10 : Nat) / 6 = 1 from rfl, show (4 : Nat) / 2 = 2 from rfl, ha_cast a]
  push_cast
  have hu0 : (2 * (a : Int) + 1) * 0 + 1 + 1 = (2 : Int) := by omega
  have hu1 : (2 * (a : Int) + 1) * 2 + 2 + 1 = 4 * (a : Int) + 5 := by omega
  have hu2 : (2 * (a : Int) + 1) * 1 + 3 + 1 = 2 * (a : Int) + 5 := by omega
  rw [hu0, hu1, hu2]
  exact product_lit2_mod4 (2 * (a : Int) + 5) (4 * (a : Int) + 5) (by omega) (by omega)

theorem loopMul_mod4_eq_two_rem13 (a : Nat) :
    loopMul (2 * a) 3 13 % 4 = 2 := by
  obtain ⟨hP, _⟩ := loop_three_PQ (2 * a) 13
  rw [hP, show (13 : Nat) % fact 3 = 1 from rfl, show (1 : Nat) % fact 2 = 1 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, show fact 3 = 6 from rfl,
    Nat.div_one, show (13 : Nat) / 6 = 2 from rfl, show (1 : Nat) / 2 = 0 from rfl, ha_cast a]
  push_cast
  have hu0 : (2 * (a : Int) + 1) * 1 + 1 + 1 = 2 * (a : Int) + 3 := by omega
  have hu1 : (2 * (a : Int) + 1) * 0 + 2 + 1 = (3 : Int) := by omega
  have hu2 : (2 * (a : Int) + 1) * 2 + 3 + 1 = 2 * (2 * (a : Int) + 3) := by omega
  rw [hu0, hu1, hu2]
  exact product_two_front_mod4 (2 * (a : Int) + 3) 3 (by omega) (by decide)

theorem loopMul_mod4_eq_two_rem17 (a : Nat) :
    loopMul (2 * a) 3 17 % 4 = 2 := by
  obtain ⟨hP, _⟩ := loop_three_PQ (2 * a) 17
  rw [hP, show (17 : Nat) % fact 3 = 5 from rfl, show (5 : Nat) % fact 2 = 1 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, show fact 3 = 6 from rfl,
    Nat.div_one, show (17 : Nat) / 6 = 2 from rfl, ha_cast a]
  push_cast
  have hu0 : (2 * (a : Int) + 1) * 1 + 1 + 1 = 2 * (a : Int) + 3 := by omega
  have hu1 : (2 * (a : Int) + 1) * 2 + 2 + 1 = 4 * (a : Int) + 5 := by omega
  have hu2 : (2 * (a : Int) + 1) * 2 + 3 + 1 = 2 * (2 * (a : Int) + 3) := by omega
  rw [hu0, hu1, hu2]
  exact product_two_front_mod4 (2 * (a : Int) + 3) (4 * (a : Int) + 5)
    (by omega) (by omega)

theorem loopMul_mod4_eq_two_rem18 (a : Nat) :
    loopMul (2 * a) 3 18 % 4 = 2 := by
  obtain ⟨hP, _⟩ := loop_three_PQ (2 * a) 18
  rw [hP, show (18 : Nat) % fact 3 = 0 from rfl, show (0 : Nat) % fact 2 = 0 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, show fact 3 = 6 from rfl,
    Nat.div_one, Nat.zero_div, show (18 : Nat) / 6 = 3 from rfl, ha_cast a]
  push_cast
  have hu0 : (2 * (a : Int) + 1) * 0 + 1 + 1 = (2 : Int) := by omega
  have hu1 : (2 * (a : Int) + 1) * 0 + 2 + 1 = (3 : Int) := by omega
  have hu2 : (2 * (a : Int) + 1) * 3 + 3 + 1 = 6 * (a : Int) + 7 := by omega
  rw [hu0, hu1, hu2]
  exact product_lit2_mod4 (6 * (a : Int) + 7) 3 (by omega) (by decide)

theorem loopMul_mod4_eq_two_rem22 (a : Nat) :
    loopMul (2 * a) 3 22 % 4 = 2 := by
  obtain ⟨hP, _⟩ := loop_three_PQ (2 * a) 22
  rw [hP, show (22 : Nat) % fact 3 = 4 from rfl, show (4 : Nat) % fact 2 = 0 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, show fact 3 = 6 from rfl,
    Nat.div_one, show (22 : Nat) / 6 = 3 from rfl, show (4 : Nat) / 2 = 2 from rfl, ha_cast a]
  push_cast
  have hu0 : (2 * (a : Int) + 1) * 0 + 1 + 1 = (2 : Int) := by omega
  have hu1 : (2 * (a : Int) + 1) * 2 + 2 + 1 = 4 * (a : Int) + 5 := by omega
  have hu2 : (2 * (a : Int) + 1) * 3 + 3 + 1 = 6 * (a : Int) + 7 := by omega
  rw [hu0, hu1, hu2]
  exact product_lit2_mod4 (6 * (a : Int) + 7) (4 * (a : Int) + 5) (by omega) (by omega)

/-- Impure rem with P₃ ≡ 2 (mod 4) for even m. -/
def impureP2Rem : Nat → Bool
  | 6 | 10 | 13 | 17 | 18 | 22 => true
  | _ => false

theorem loopMul_mod4_eq_two_impureP2 (a rem : Nat) (h : impureP2Rem rem = true) :
    loopMul (2 * a) 3 rem % 4 = 2 := by
  match rem, h with
  | 6, _ => exact loopMul_mod4_eq_two_rem6 a
  | 10, _ => exact loopMul_mod4_eq_two_rem10 a
  | 13, _ => exact loopMul_mod4_eq_two_rem13 a
  | 17, _ => exact loopMul_mod4_eq_two_rem17 a
  | 18, _ => exact loopMul_mod4_eq_two_rem18 a
  | 22, _ => exact loopMul_mod4_eq_two_rem22 a

/-- **κ mod 4 on impure P≡2 rem**, closed via peelAccParity. -/
theorem kappa_mod_four_impureP2_peel (B L n0 : Nat)
    (hm : topFact (blockInt B L n0) % 2 = 0)
    (hm4 : 4 ≤ topFact (blockInt B L n0))
    (hN : impureP2Rem (blockInt B L n0 % 24) = true) :
    kappa B L n0 % 4
      = (loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) - 1
          + 2 * peelAccParity (topFact (blockInt B L n0))
              (topFact (blockInt B L n0)) (blockInt B L n0)
              ((n0 : Int) % 2)) % 4 := by
  have hm3 : 3 < topFact (blockInt B L n0) := by omega
  obtain ⟨a, ha⟩ : ∃ a, topFact (blockInt B L n0) = 2 * a :=
    ⟨topFact (blockInt B L n0) / 2, by omega⟩
  have hP : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) % 4 = 2 := by
    rw [ha]; exact loopMul_mod4_eq_two_impureP2 a _ hN
  obtain ⟨acc', hsplit, hkap⟩ := kappa_mod_four_of_P_eq_two B L n0 hm hm3 hP
  obtain ⟨acc2, hsplit2, hpar⟩ :=
    loop_peel_acc_parity (topFact (blockInt B L n0)) hm
      (topFact (blockInt B L n0)) (blockInt B L n0) (n0 : Int) hm4
  have h24 : blockInt B L n0 % fact 4 = blockInt B L n0 % 24 := by
    rw [show fact 4 = 24 from rfl]
  rw [h24] at hsplit2
  have hPne : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) ≠ 0 := by
    intro hz; simp [hz] at hP
  have heq : acc' = acc2 := by
    have hl :
        kappa.loop (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) acc'
          = kappa.loop (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) acc2 := by
      rw [← hsplit, ← hsplit2]
    have hval :
        acc' * loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24)
          + loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24)
        = acc2 * loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24)
          + loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) := by
      calc acc' * loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24)
            + loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24)
          = kappa.loop (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) acc' :=
              (loop_eq _ _ _ _).symm
        _ = kappa.loop (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) acc2 := hl
        _ = acc2 * loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24)
            + loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) :=
              loop_eq _ _ _ _
    have heqP :
        acc' * loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24)
          = acc2 * loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) :=
      (Int.add_left_inj _).mp hval
    have hmul :
        (acc' - acc2) * loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) = 0 := by
      rw [Int.sub_mul, heqP, Int.sub_self]
    rcases Int.mul_eq_zero.mp hmul with h | h
    · omega
    · exact absurd h hPne
  rw [hkap, heq, hpar]

theorem pow_256_mod_twenty_four : ∀ k, 256 ^ (k + 1) % 24 = 16
  | 0 => rfl
  | k + 1 => by
    rw [Nat.pow_succ, Nat.mul_mod, pow_256_mod_twenty_four k]

/-- Full-length blocks: N ≡ 16 B + n₀ (mod 24). -/
theorem blockInt_full_mod_twenty_four (B n0 : Nat) (hB : B ≠ 0) :
    blockInt B B n0 % 24 = (16 * B + n0) % 24 := by
  unfold blockInt
  simp only [hB, ↓reduceIte, Nat.sub_self, Nat.pow_zero, Nat.mul_one]
  obtain ⟨b, rfl⟩ : ∃ b, B = b + 1 := ⟨B - 1, by omega⟩
  have h256 := pow_256_mod_twenty_four b
  rw [Nat.add_mod, Nat.mul_mod, h256]
  omega


/-! ### 6v. Remaining impure rem: {9,21} and {7,11,19,23}

rem {9,21}: Q ≡ 0 (mod 4); m ≡ 0 ⇒ P ≡ 0 ⇒ κ ≡ −1; m ≡ 2 ⇒ P ≡ 2 ⇒
  κ ≡ −1 + 2·peelAccParity (mod 4).
rem {7,23}: P ≡ 1; rem {11,19}: P ≡ 3.  peelAccMod4 tracks acc′ mod 4, so
  rem7: κ ≡ peel; rem23: κ ≡ peel+2; rem11: κ ≡ 3·peel+2; rem19: κ ≡ 3·peel.
-/

/-! §6v. Remaining impure rem: {9,21} P≡0/2 by m%4; {7,11,19,23} via peelAccMod4. -/

/-- When P₃ ≡ 0 (mod 4), κ ≡ Q₃ − 1 (mod 4). -/
theorem kappa_mod_four_of_P_eq_zero (B L n0 : Nat)
    (hm : topFact (blockInt B L n0) % 2 = 0)
    (hm3 : 3 < topFact (blockInt B L n0))
    (hP : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) % 4 = 0) :
    kappa B L n0 % 4
      = (loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) - 1) % 4 := by
  obtain ⟨acc', _, hkap⟩ := kappa_mod_four_even_m B L n0 hm hm3
  have hmul :
      (acc' * loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24)) % 4 = 0 := by
    let P := loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24)
    have hk : P = 4 * (P / 4) := by
      change loopMul _ _ _ % 4 = 0 at hP
      omega
    change (acc' * P) % 4 = 0
    rw [hk]
    have : acc' * (4 * (P / 4)) = 4 * (acc' * (P / 4)) := by
      rw [← Int.mul_assoc, Int.mul_comm acc' 4, Int.mul_assoc]
    rw [this, Int.mul_emod_right]
  have hadd :=
    Int.add_emod (acc' * loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24))
      (loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) - 1) 4
  omega

/-- rem 9, even m: Q₃ ≡ 0 (mod 4) (same as rem 3 via rem%6). -/
theorem loopAdd_mod4_rem9 (a : Nat) : loopAdd (2 * a) 3 9 % 4 = 0 := by
  rw [loopAdd_three_of_mod6, show (9 : Nat) % 6 = 3 from rfl]
  exact loopAdd_mod4_three a

theorem loopAdd_mod4_rem21 (a : Nat) : loopAdd (2 * a) 3 21 % 4 = 0 := by
  rw [loopAdd_three_of_mod6, show (21 : Nat) % 6 = 3 from rfl]
  exact loopAdd_mod4_three a

/-- rem 9, m ≡ 0 (mod 4): P₃ ≡ 0 (mod 4). -/
theorem loopMul_mod4_eq_zero_rem9_m0 (b : Nat) :
    loopMul (4 * b) 3 9 % 4 = 0 := by
  obtain ⟨hP, _⟩ := loop_three_PQ (4 * b) 9
  rw [hP, show (9 : Nat) % fact 3 = 3 from rfl, show (3 : Nat) % fact 2 = 1 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, show fact 3 = 6 from rfl,
    Nat.div_one, show (9 : Nat) / 6 = 1 from rfl, show (3 : Nat) / 2 = 1 from rfl]
  have hb : ((4 * b : Nat) : Int) = 4 * (b : Int) := by push_cast; rfl
  simp only [hb]
  push_cast
  have hu0 : (4 * (b : Int) + 1) * 1 + 1 + 1 = 4 * (b : Int) + 3 := by omega
  have hu1 : (4 * (b : Int) + 1) * 1 + 2 + 1 = 4 * (b : Int) + 4 := by omega
  have hu2 : (4 * (b : Int) + 1) * 1 + 3 + 1 = 4 * (b : Int) + 5 := by omega
  rw [hu0, hu1, hu2]
  -- (4b+5)*((4b+4)*(4b+3)); 4b+4 = 4(b+1)
  have h4 : (4 : Int) * (b : Int) + 4 = 4 * ((b : Int) + 1) := by omega
  rw [h4]
  have hprod :
      (4 * (b : Int) + 5) * ((4 * ((b : Int) + 1)) * (4 * (b : Int) + 3))
        = 4 * ((4 * (b : Int) + 5) * (((b : Int) + 1) * (4 * (b : Int) + 3))) := by
    have h1 : (4 * ((b : Int) + 1)) * (4 * (b : Int) + 3)
        = 4 * (((b : Int) + 1) * (4 * (b : Int) + 3)) := by
      rw [Int.mul_assoc]
    rw [h1, ← Int.mul_assoc, Int.mul_comm (4 * (b : Int) + 5) 4, Int.mul_assoc]
  rw [hprod, Int.mul_emod_right]

/-- rem 9, m ≡ 2 (mod 4): P₃ ≡ 2 (mod 4). -/
theorem loopMul_mod4_eq_two_rem9_m2 (b : Nat) :
    loopMul (4 * b + 2) 3 9 % 4 = 2 := by
  obtain ⟨hP, _⟩ := loop_three_PQ (4 * b + 2) 9
  rw [hP, show (9 : Nat) % fact 3 = 3 from rfl, show (3 : Nat) % fact 2 = 1 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, show fact 3 = 6 from rfl,
    Nat.div_one, show (9 : Nat) / 6 = 1 from rfl, show (3 : Nat) / 2 = 1 from rfl]
  have hb : ((4 * b + 2 : Nat) : Int) = 4 * (b : Int) + 2 := by push_cast; rfl
  simp only [hb]
  push_cast
  have hu0 : (4 * (b : Int) + 2 + 1) * 1 + 1 + 1 = 4 * (b : Int) + 5 := by omega
  have hu1 : (4 * (b : Int) + 2 + 1) * 1 + 2 + 1 = 4 * (b : Int) + 6 := by omega
  have hu2 : (4 * (b : Int) + 2 + 1) * 1 + 3 + 1 = 4 * (b : Int) + 7 := by omega
  rw [hu0, hu1, hu2]
  -- (4b+7)*((4b+6)*(4b+5)); 4b+6 = 2(2b+3)
  have h2 : (4 : Int) * (b : Int) + 6 = 2 * (2 * (b : Int) + 3) := by omega
  rw [h2]
  have hprod :
      (4 * (b : Int) + 7) * ((2 * (2 * (b : Int) + 3)) * (4 * (b : Int) + 5))
        = 2 * ((4 * (b : Int) + 7) * ((2 * (b : Int) + 3) * (4 * (b : Int) + 5))) := by
    have h1 : (2 * (2 * (b : Int) + 3)) * (4 * (b : Int) + 5)
        = 2 * ((2 * (b : Int) + 3) * (4 * (b : Int) + 5)) := by
      rw [Int.mul_assoc]
    rw [h1, ← Int.mul_assoc, Int.mul_comm (4 * (b : Int) + 7) 2, Int.mul_assoc]
  rw [hprod]
  have hodd : ((4 * (b : Int) + 7) * ((2 * (b : Int) + 3) * (4 * (b : Int) + 5))) % 2 = 1 := by
    have h1 : (4 * (b : Int) + 7) % 2 = 1 := by omega
    have h2 : (2 * (b : Int) + 3) % 2 = 1 := by omega
    have h3 : (4 * (b : Int) + 5) % 2 = 1 := by omega
    have h23 : ((2 * (b : Int) + 3) * (4 * (b : Int) + 5)) % 2 = 1 := by
      rw [Int.mul_emod, h2, h3]; decide
    rw [Int.mul_emod, h1, h23]; decide
  omega

/-- rem 21, m ≡ 0 (mod 4): P₃ ≡ 0 (mod 4). -/
theorem loopMul_mod4_eq_zero_rem21_m0 (b : Nat) :
    loopMul (4 * b) 3 21 % 4 = 0 := by
  obtain ⟨hP, _⟩ := loop_three_PQ (4 * b) 21
  rw [hP, show (21 : Nat) % fact 3 = 3 from rfl, show (3 : Nat) % fact 2 = 1 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, show fact 3 = 6 from rfl,
    Nat.div_one, show (21 : Nat) / 6 = 3 from rfl, show (3 : Nat) / 2 = 1 from rfl]
  have hb : ((4 * b : Nat) : Int) = 4 * (b : Int) := by push_cast; rfl
  simp only [hb]
  push_cast
  have hu0 : (4 * (b : Int) + 1) * 1 + 1 + 1 = 4 * (b : Int) + 3 := by omega
  have hu1 : (4 * (b : Int) + 1) * 1 + 2 + 1 = 4 * (b : Int) + 4 := by omega
  have hu2 : (4 * (b : Int) + 1) * 3 + 3 + 1 = 12 * (b : Int) + 7 := by omega
  rw [hu0, hu1, hu2]
  have h4 : (4 : Int) * (b : Int) + 4 = 4 * ((b : Int) + 1) := by omega
  rw [h4]
  have hprod :
      (12 * (b : Int) + 7) * ((4 * ((b : Int) + 1)) * (4 * (b : Int) + 3))
        = 4 * ((12 * (b : Int) + 7) * (((b : Int) + 1) * (4 * (b : Int) + 3))) := by
    have h1 : (4 * ((b : Int) + 1)) * (4 * (b : Int) + 3)
        = 4 * (((b : Int) + 1) * (4 * (b : Int) + 3)) := by rw [Int.mul_assoc]
    rw [h1, ← Int.mul_assoc, Int.mul_comm (12 * (b : Int) + 7) 4, Int.mul_assoc]
  rw [hprod, Int.mul_emod_right]

/-- rem 21, m ≡ 2 (mod 4): P₃ ≡ 2 (mod 4). -/
theorem loopMul_mod4_eq_two_rem21_m2 (b : Nat) :
    loopMul (4 * b + 2) 3 21 % 4 = 2 := by
  obtain ⟨hP, _⟩ := loop_three_PQ (4 * b + 2) 21
  rw [hP, show (21 : Nat) % fact 3 = 3 from rfl, show (3 : Nat) % fact 2 = 1 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, show fact 3 = 6 from rfl,
    Nat.div_one, show (21 : Nat) / 6 = 3 from rfl, show (3 : Nat) / 2 = 1 from rfl]
  have hb : ((4 * b + 2 : Nat) : Int) = 4 * (b : Int) + 2 := by push_cast; rfl
  simp only [hb]
  push_cast
  have hu0 : (4 * (b : Int) + 2 + 1) * 1 + 1 + 1 = 4 * (b : Int) + 5 := by omega
  have hu1 : (4 * (b : Int) + 2 + 1) * 1 + 2 + 1 = 4 * (b : Int) + 6 := by omega
  have hu2 : (4 * (b : Int) + 2 + 1) * 3 + 3 + 1 = 12 * (b : Int) + 13 := by omega
  rw [hu0, hu1, hu2]
  have h2 : (4 : Int) * (b : Int) + 6 = 2 * (2 * (b : Int) + 3) := by omega
  rw [h2]
  have hprod :
      (12 * (b : Int) + 13) * ((2 * (2 * (b : Int) + 3)) * (4 * (b : Int) + 5))
        = 2 * ((12 * (b : Int) + 13) * ((2 * (b : Int) + 3) * (4 * (b : Int) + 5))) := by
    have h1 : (2 * (2 * (b : Int) + 3)) * (4 * (b : Int) + 5)
        = 2 * ((2 * (b : Int) + 3) * (4 * (b : Int) + 5)) := by rw [Int.mul_assoc]
    rw [h1, ← Int.mul_assoc, Int.mul_comm (12 * (b : Int) + 13) 2, Int.mul_assoc]
  rw [hprod]
  have hodd :
      ((12 * (b : Int) + 13) * ((2 * (b : Int) + 3) * (4 * (b : Int) + 5))) % 2 = 1 := by
    have h1 : (12 * (b : Int) + 13) % 2 = 1 := by omega
    have h2 : (2 * (b : Int) + 3) % 2 = 1 := by omega
    have h3 : (4 * (b : Int) + 5) % 2 = 1 := by omega
    have h23 : ((2 * (b : Int) + 3) * (4 * (b : Int) + 5)) % 2 = 1 := by
      rw [Int.mul_emod, h2, h3]; decide
    rw [Int.mul_emod, h1, h23]; decide
  omega

/-- **κ mod 4 on rem 9, m ≡ 0 (mod 4):** κ ≡ −1 (mod 4). -/
theorem kappa_mod_four_rem9_m0 (B L n0 : Nat)
    (hm0 : topFact (blockInt B L n0) % 4 = 0)
    (hm3 : 3 < topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 9) :
    kappa B L n0 % 4 = (-1 : Int) % 4 := by
  have hm : topFact (blockInt B L n0) % 2 = 0 := by omega
  obtain ⟨b, hb⟩ : ∃ b, topFact (blockInt B L n0) = 4 * b :=
    ⟨topFact (blockInt B L n0) / 4, by omega⟩
  have hP : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) % 4 = 0 := by
    rw [hrem, hb]; exact loopMul_mod4_eq_zero_rem9_m0 b
  have hkap := kappa_mod_four_of_P_eq_zero B L n0 hm hm3 hP
  rw [hrem] at hkap
  obtain ⟨a, ha⟩ : ∃ a, topFact (blockInt B L n0) = 2 * a :=
    ⟨topFact (blockInt B L n0) / 2, by omega⟩
  have hQ : loopAdd (topFact (blockInt B L n0)) 3 9 % 4 = 0 := by
    rw [ha]; exact loopAdd_mod4_rem9 a
  have hQ1 : (loopAdd (topFact (blockInt B L n0)) 3 9 - 1) % 4 = (-1 : Int) % 4 := by
    omega
  rw [hkap, hQ1]

/-- **κ mod 4 on rem 21, m ≡ 0 (mod 4):** κ ≡ −1 (mod 4). -/
theorem kappa_mod_four_rem21_m0 (B L n0 : Nat)
    (hm0 : topFact (blockInt B L n0) % 4 = 0)
    (hm3 : 3 < topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 21) :
    kappa B L n0 % 4 = (-1 : Int) % 4 := by
  have hm : topFact (blockInt B L n0) % 2 = 0 := by omega
  obtain ⟨b, hb⟩ : ∃ b, topFact (blockInt B L n0) = 4 * b :=
    ⟨topFact (blockInt B L n0) / 4, by omega⟩
  have hP : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) % 4 = 0 := by
    rw [hrem, hb]; exact loopMul_mod4_eq_zero_rem21_m0 b
  have hkap := kappa_mod_four_of_P_eq_zero B L n0 hm hm3 hP
  rw [hrem] at hkap
  obtain ⟨a, ha⟩ : ∃ a, topFact (blockInt B L n0) = 2 * a :=
    ⟨topFact (blockInt B L n0) / 2, by omega⟩
  have hQ : loopAdd (topFact (blockInt B L n0)) 3 21 % 4 = 0 := by
    rw [ha]; exact loopAdd_mod4_rem21 a
  have hQ1 : (loopAdd (topFact (blockInt B L n0)) 3 21 - 1) % 4 = (-1 : Int) % 4 := by
    omega
  rw [hkap, hQ1]

/-- **κ mod 4 on rem 9, m ≡ 2 (mod 4)** via peelAccParity. -/
theorem kappa_mod_four_rem9_m2_peel (B L n0 : Nat)
    (hm2 : topFact (blockInt B L n0) % 4 = 2)
    (hm4 : 4 ≤ topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 9) :
    kappa B L n0 % 4
      = (loopAdd (topFact (blockInt B L n0)) 3 9 - 1
          + 2 * peelAccParity (topFact (blockInt B L n0))
              (topFact (blockInt B L n0)) (blockInt B L n0)
              ((n0 : Int) % 2)) % 4 := by
  have hm : topFact (blockInt B L n0) % 2 = 0 := by omega
  have hm3 : 3 < topFact (blockInt B L n0) := by omega
  obtain ⟨b, hb⟩ : ∃ b, topFact (blockInt B L n0) = 4 * b + 2 :=
    ⟨topFact (blockInt B L n0) / 4, by omega⟩
  have hP : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) % 4 = 2 := by
    rw [hrem, hb]; exact loopMul_mod4_eq_two_rem9_m2 b
  obtain ⟨acc', hsplit, hkap⟩ := kappa_mod_four_of_P_eq_two B L n0 hm hm3 hP
  obtain ⟨acc2, hsplit2, hpar⟩ :=
    loop_peel_acc_parity (topFact (blockInt B L n0)) hm
      (topFact (blockInt B L n0)) (blockInt B L n0) (n0 : Int) hm4
  have h24 : blockInt B L n0 % fact 4 = blockInt B L n0 % 24 := by
    rw [show fact 4 = 24 from rfl]
  rw [h24] at hsplit2
  have hPne : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) ≠ 0 := by
    intro hz; simp [hz] at hP
  have heq : acc' = acc2 := by
    have hl :
        kappa.loop (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) acc'
          = kappa.loop (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) acc2 := by
      rw [← hsplit, ← hsplit2]
    have hval :
        acc' * loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24)
          + loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24)
        = acc2 * loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24)
          + loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) := by
      calc _ = kappa.loop (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) acc' :=
              (loop_eq _ _ _ _).symm
        _ = _ := hl
        _ = _ := loop_eq _ _ _ _
    have heqP := (Int.add_left_inj _).mp hval
    have hmul :
        (acc' - acc2) * loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) = 0 := by
      rw [Int.sub_mul, heqP, Int.sub_self]
    rcases Int.mul_eq_zero.mp hmul with h | h
    · omega
    · exact absurd h hPne
  rw [hkap, hrem, heq, hpar]

/-- **κ mod 4 on rem 21, m ≡ 2 (mod 4)** via peelAccParity. -/
theorem kappa_mod_four_rem21_m2_peel (B L n0 : Nat)
    (hm2 : topFact (blockInt B L n0) % 4 = 2)
    (hm4 : 4 ≤ topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 21) :
    kappa B L n0 % 4
      = (loopAdd (topFact (blockInt B L n0)) 3 21 - 1
          + 2 * peelAccParity (topFact (blockInt B L n0))
              (topFact (blockInt B L n0)) (blockInt B L n0)
              ((n0 : Int) % 2)) % 4 := by
  have hm : topFact (blockInt B L n0) % 2 = 0 := by omega
  have hm3 : 3 < topFact (blockInt B L n0) := by omega
  obtain ⟨b, hb⟩ : ∃ b, topFact (blockInt B L n0) = 4 * b + 2 :=
    ⟨topFact (blockInt B L n0) / 4, by omega⟩
  have hP : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) % 4 = 2 := by
    rw [hrem, hb]; exact loopMul_mod4_eq_two_rem21_m2 b
  obtain ⟨acc', hsplit, hkap⟩ := kappa_mod_four_of_P_eq_two B L n0 hm hm3 hP
  obtain ⟨acc2, hsplit2, hpar⟩ :=
    loop_peel_acc_parity (topFact (blockInt B L n0)) hm
      (topFact (blockInt B L n0)) (blockInt B L n0) (n0 : Int) hm4
  have h24 : blockInt B L n0 % fact 4 = blockInt B L n0 % 24 := by
    rw [show fact 4 = 24 from rfl]
  rw [h24] at hsplit2
  have hPne : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) ≠ 0 := by
    intro hz; simp [hz] at hP
  have heq : acc' = acc2 := by
    have hl :
        kappa.loop (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) acc'
          = kappa.loop (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) acc2 := by
      rw [← hsplit, ← hsplit2]
    have hval :
        acc' * loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24)
          + loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24)
        = acc2 * loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24)
          + loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) := by
      calc _ = kappa.loop (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) acc' :=
              (loop_eq _ _ _ _).symm
        _ = _ := hl
        _ = _ := loop_eq _ _ _ _
    have heqP := (Int.add_left_inj _).mp hval
    have hmul :
        (acc' - acc2) * loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) = 0 := by
      rw [Int.sub_mul, heqP, Int.sub_self]
    rcases Int.mul_eq_zero.mp hmul with h | h
    · omega
    · exact absurd h hPne
  rw [hkap, hrem, heq, hpar]

/-- **κ mod 4 on rem 9, m ≡ 2:** κ ≡ −1 + 2·peelAccParity (mod 4). -/
theorem kappa_mod_four_rem9_m2 (B L n0 : Nat)
    (hm2 : topFact (blockInt B L n0) % 4 = 2)
    (hm4 : 4 ≤ topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 9) :
    kappa B L n0 % 4
      = (-1 + 2 * peelAccParity (topFact (blockInt B L n0))
              (topFact (blockInt B L n0)) (blockInt B L n0)
              ((n0 : Int) % 2)) % 4 := by
  have h := kappa_mod_four_rem9_m2_peel B L n0 hm2 hm4 hrem
  obtain ⟨a, ha⟩ : ∃ a, topFact (blockInt B L n0) = 2 * a :=
    ⟨topFact (blockInt B L n0) / 2, by omega⟩
  have hQ : loopAdd (topFact (blockInt B L n0)) 3 9 % 4 = 0 := by
    rw [ha]; exact loopAdd_mod4_rem9 a
  omega

/-- **κ mod 4 on rem 21, m ≡ 2:** κ ≡ −1 + 2·peelAccParity (mod 4). -/
theorem kappa_mod_four_rem21_m2 (B L n0 : Nat)
    (hm2 : topFact (blockInt B L n0) % 4 = 2)
    (hm4 : 4 ≤ topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 21) :
    kappa B L n0 % 4
      = (-1 + 2 * peelAccParity (topFact (blockInt B L n0))
              (topFact (blockInt B L n0)) (blockInt B L n0)
              ((n0 : Int) % 2)) % 4 := by
  have h := kappa_mod_four_rem21_m2_peel B L n0 hm2 hm4 hrem
  obtain ⟨a, ha⟩ : ∃ a, topFact (blockInt B L n0) = 2 * a :=
    ⟨topFact (blockInt B L n0) / 2, by omega⟩
  have hQ : loopAdd (topFact (blockInt B L n0)) 3 21 % 4 = 0 := by
    rw [ha]; exact loopAdd_mod4_rem21 a
  omega

/-! ### peelAccMod4 + rem {7,11,19,23} -/

theorem acc_mul_u_mod4 (acc u : Int) :
    (acc * u + 1) % 4 = ((acc % 4) * (u % 4) + 1) % 4 := by
  have h := Int.mul_emod acc u 4
  have hadd := Int.add_emod (acc * u) 1 4
  have hadd2 := Int.add_emod ((acc % 4) * (u % 4)) 1 4
  omega

def peelAccMod4 (m : Nat) : Nat → Nat → Int → Int
  | 0, _, acc4 => acc4 % 4
  | 1, _, acc4 => acc4 % 4
  | 2, _, acc4 => acc4 % 4
  | 3, _, acc4 => acc4 % 4
  | n + 1, rem, acc4 =>
      let u := uVal m rem n
      peelAccMod4 m n (rem % fact (n + 1)) ((acc4 * (u % 4) + 1) % 4)

theorem peelAccMod4_succ (m n rem : Nat) (acc4 : Int) (h : 3 ≤ n) :
    peelAccMod4 m (n + 1) rem acc4 =
      peelAccMod4 m n (rem % fact (n + 1))
        ((acc4 * (uVal m rem n % 4) + 1) % 4) := by
  match n with
  | 0 | 1 | 2 => omega
  | n + 3 => rfl

private theorem mod4_idem (x : Int) : (x % 4) % 4 = x % 4 := by omega

theorem loop_peel_acc_mod4_go (m : Nat) :
    ∀ (t rem : Nat) (acc : Int),
      ∃ acc', kappa.loop m (4 + t) rem acc =
          kappa.loop m 3 (rem % fact 4) acc' ∧
        acc' % 4 = peelAccMod4 m (4 + t) rem (acc % 4)
  | 0, rem, acc => by
      refine ⟨acc * uVal m rem 3 + 1, loop_step m rem 3 acc, ?_⟩
      change (_ * _ + 1) % 4 =
        peelAccMod4 m 3 (rem % fact 4) ((acc % 4 * (uVal m rem 3 % 4) + 1) % 4)
      simp only [peelAccMod4]
      rw [acc_mul_u_mod4, mod4_idem]
  | t + 1, rem, acc => by
      have hstep := loop_step m rem (4 + t) acc
      obtain ⟨acc', hloop, hpar⟩ :=
        loop_peel_acc_mod4_go m t (rem % fact (4 + t + 1))
          (acc * uVal m rem (4 + t) + 1)
      refine ⟨acc', ?_, ?_⟩
      · have hz : 4 + (t + 1) = (4 + t) + 1 := by omega
        rw [hz, hstep, hloop]
        have hmod : rem % fact (4 + t + 1) % fact 4 = rem % fact 4 :=
          Nat.mod_mod_of_dvd rem (fact_dvd_fact (by omega : 4 ≤ 4 + t + 1))
        rw [hmod]
      · have hk : 3 ≤ 4 + t := by omega
        have hz : 4 + (t + 1) = (4 + t) + 1 := by omega
        rw [hz, peelAccMod4_succ m (4 + t) rem (acc % 4) hk, hpar, acc_mul_u_mod4]

theorem loop_peel_acc_mod4 (m n rem : Nat) (acc : Int) (hn : 4 ≤ n) :
    ∃ acc', kappa.loop m n rem acc =
        kappa.loop m 3 (rem % fact 4) acc' ∧
      acc' % 4 = peelAccMod4 m n rem (acc % 4) := by
  obtain ⟨t, ht⟩ : ∃ t, n = 4 + t := ⟨n - 4, by omega⟩
  subst ht
  exact loop_peel_acc_mod4_go m t rem acc

theorem mul_one_mod4 (acc' P : Int) (hP : P % 4 = 1) :
    (acc' * P) % 4 = (acc' % 4) % 4 := by
  obtain ⟨k, hk⟩ : ∃ k, P = 4 * k + 1 := ⟨P / 4, by omega⟩
  rw [hk]
  have : acc' * (4 * k + 1) = 4 * (acc' * k) + acc' := by
    rw [Int.mul_add, Int.mul_one, ← Int.mul_assoc, Int.mul_comm acc' 4, Int.mul_assoc]
  rw [this, Int.add_emod, Int.mul_emod_right, Int.zero_add, Int.emod_emod]

theorem mul_three_mod4 (acc' P : Int) (hP : P % 4 = 3) :
    (acc' * P) % 4 = (3 * (acc' % 4)) % 4 := by
  obtain ⟨k, hk⟩ : ∃ k, P = 4 * k + 3 := ⟨P / 4, by omega⟩
  rw [hk]
  have : acc' * (4 * k + 3) = 4 * (acc' * k) + 3 * acc' := by
    have h1 : acc' * (4 * k) = 4 * (acc' * k) := by
      rw [← Int.mul_assoc, Int.mul_comm acc' 4, Int.mul_assoc]
    rw [Int.mul_add, h1]; omega
  have h3 : (3 * acc') % 4 = (3 * (acc' % 4)) % 4 := by
    have := Int.mul_emod (3 : Int) acc' 4
    omega
  rw [this, Int.add_emod, Int.mul_emod_right, Int.zero_add, h3, mod4_idem]

theorem kappa_mod_four_of_P_eq_one (B L n0 : Nat)
    (hm : topFact (blockInt B L n0) % 2 = 0)
    (hm3 : 3 < topFact (blockInt B L n0))
    (hP : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) % 4 = 1) :
    ∃ acc',
      kappa.loop (topFact (blockInt B L n0)) (topFact (blockInt B L n0))
          (blockInt B L n0) n0 =
        kappa.loop (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) acc' ∧
      kappa B L n0 % 4
        = (acc' % 4
            + loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) - 1) % 4 := by
  obtain ⟨acc', hsplit, hkap⟩ := kappa_mod_four_even_m B L n0 hm hm3
  refine ⟨acc', hsplit, ?_⟩
  have hmul :=
    mul_one_mod4 acc' (loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24)) hP
  have hadd :=
    Int.add_emod (acc' * loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24))
      (loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) - 1) 4
  have hadd2 :=
    Int.add_emod (acc' % 4)
      (loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) - 1) 4
  omega

theorem kappa_mod_four_of_P_eq_three (B L n0 : Nat)
    (hm : topFact (blockInt B L n0) % 2 = 0)
    (hm3 : 3 < topFact (blockInt B L n0))
    (hP : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) % 4 = 3) :
    ∃ acc',
      kappa.loop (topFact (blockInt B L n0)) (topFact (blockInt B L n0))
          (blockInt B L n0) n0 =
        kappa.loop (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) acc' ∧
      kappa B L n0 % 4
        = (3 * (acc' % 4)
            + loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) - 1) % 4 := by
  obtain ⟨acc', hsplit, hkap⟩ := kappa_mod_four_even_m B L n0 hm hm3
  refine ⟨acc', hsplit, ?_⟩
  have hmul :=
    mul_three_mod4 acc' (loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24)) hP
  have hadd :=
    Int.add_emod (acc' * loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24))
      (loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) - 1) 4
  have hadd2 :=
    Int.add_emod (3 * (acc' % 4))
      (loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) - 1) 4
  omega

/-- Two odds differing by 2: product ≡ 3 (mod 4). -/
private theorem odd_pair_diff2_mod4 (x : Int) (hx : x % 2 = 1) :
    ((x + 2) * x) % 4 = 3 := by
  have h : x % 4 = 1 ∨ x % 4 = 3 := by omega
  rcases h with h | h
  · have : (x + 2) % 4 = 3 := by omega
    rw [Int.mul_emod, this, h]; decide
  · have : (x + 2) % 4 = 1 := by omega
    rw [Int.mul_emod, this, h]; decide

private theorem mul_three_pull (x y : Int) : x * (3 * y) = 3 * (x * y) := by
  calc x * (3 * y)
      = (x * 3) * y := by rw [← Int.mul_assoc]
    _ = (3 * x) * y := by rw [Int.mul_comm x 3]
    _ = 3 * (x * y) := by rw [Int.mul_assoc]

theorem loopMul_mod4_eq_one_rem7 (a : Nat) :
    loopMul (2 * a) 3 7 % 4 = 1 := by
  obtain ⟨hP, _⟩ := loop_three_PQ (2 * a) 7
  rw [hP, show (7 : Nat) % fact 3 = 1 from rfl, show (1 : Nat) % fact 2 = 1 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, show fact 3 = 6 from rfl,
    show (7 : Nat) / 6 = 1 from rfl, show (1 : Nat) / 2 = 0 from rfl, ha_cast a]
  push_cast
  have hu0 : (2 * (a : Int) + 1) * 1 + 1 + 1 = 2 * (a : Int) + 3 := by omega
  have hu1 : (2 * (a : Int) + 1) * 0 + 2 + 1 = (3 : Int) := by omega
  have hu2 : (2 * (a : Int) + 1) * 1 + 3 + 1 = 2 * (a : Int) + 5 := by omega
  rw [hu0, hu1, hu2]
  have hodd : ((2 * (a : Int) + 5) * (2 * (a : Int) + 3)) % 4 = 3 := by
    have h5 : (2 * (a : Int) + 5) = (2 * (a : Int) + 3) + 2 := by omega
    rw [h5]; exact odd_pair_diff2_mod4 (2 * (a : Int) + 3) (by omega)
  rw [mul_three_pull, Int.mul_emod, show (3 : Int) % 4 = 3 from rfl, hodd]
  decide

theorem loopMul_mod4_eq_one_rem23 (a : Nat) :
    loopMul (2 * a) 3 23 % 4 = 1 := by
  obtain ⟨hP, _⟩ := loop_three_PQ (2 * a) 23
  rw [hP, show (23 : Nat) % fact 3 = 5 from rfl, show (5 : Nat) % fact 2 = 1 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, show fact 3 = 6 from rfl,
    show (23 : Nat) / 6 = 3 from rfl, show (5 : Nat) / 2 = 2 from rfl, ha_cast a]
  push_cast
  have hu0 : (2 * (a : Int) + 1) * 1 + 1 + 1 = 2 * (a : Int) + 3 := by omega
  have hu1 : (2 * (a : Int) + 1) * 2 + 2 + 1 = 4 * (a : Int) + 5 := by omega
  have hu2 : (2 * (a : Int) + 1) * 3 + 3 + 1 = 6 * (a : Int) + 7 := by omega
  rw [hu0, hu1, hu2]
  have h45 : (4 * (a : Int) + 5) % 4 = 1 := by omega
  have hsame : (6 * (a : Int) + 7) % 4 = (2 * (a : Int) + 3) % 4 := by omega
  have : ((6 * (a : Int) + 7) * ((4 * (a : Int) + 5) * (2 * (a : Int) + 3))) % 4 = 1 := by
    have ha3 : (2 * (a : Int) + 3) % 4 = 1 ∨ (2 * (a : Int) + 3) % 4 = 3 := by omega
    rcases ha3 with h3 | h3
    · have h7 : (6 * (a : Int) + 7) % 4 = 1 := by omega
      have hm : ((4 * (a : Int) + 5) * (2 * (a : Int) + 3)) % 4 = 1 := by
        rw [Int.mul_emod, h45, h3]; decide
      rw [Int.mul_emod, h7, hm]; decide
    · have h7 : (6 * (a : Int) + 7) % 4 = 3 := by omega
      have hm : ((4 * (a : Int) + 5) * (2 * (a : Int) + 3)) % 4 = 3 := by
        rw [Int.mul_emod, h45, h3]; decide
      rw [Int.mul_emod, h7, hm]; decide
  exact this

theorem loopMul_mod4_eq_three_rem11 (a : Nat) :
    loopMul (2 * a) 3 11 % 4 = 3 := by
  obtain ⟨hP, _⟩ := loop_three_PQ (2 * a) 11
  rw [hP, show (11 : Nat) % fact 3 = 5 from rfl, show (5 : Nat) % fact 2 = 1 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, show fact 3 = 6 from rfl,
    show (11 : Nat) / 6 = 1 from rfl, show (5 : Nat) / 2 = 2 from rfl, ha_cast a]
  push_cast
  have hu0 : (2 * (a : Int) + 1) * 1 + 1 + 1 = 2 * (a : Int) + 3 := by omega
  have hu1 : (2 * (a : Int) + 1) * 2 + 2 + 1 = 4 * (a : Int) + 5 := by omega
  have hu2 : (2 * (a : Int) + 1) * 1 + 3 + 1 = 2 * (a : Int) + 5 := by omega
  rw [hu0, hu1, hu2]
  have h45 : (4 * (a : Int) + 5) % 4 = 1 := by omega
  have : ((2 * (a : Int) + 5) * ((4 * (a : Int) + 5) * (2 * (a : Int) + 3))) % 4 = 3 := by
    have ha5 : (2 * (a : Int) + 5) % 4 = 1 ∨ (2 * (a : Int) + 5) % 4 = 3 := by omega
    have ha3 : (2 * (a : Int) + 3) % 4 = 1 ∨ (2 * (a : Int) + 3) % 4 = 3 := by omega
    rcases ha5 with h5 | h5 <;> rcases ha3 with h3 | h3
    · omega
    · have hm : ((4 * (a : Int) + 5) * (2 * (a : Int) + 3)) % 4 = 3 := by
        rw [Int.mul_emod, h45, h3]; decide
      rw [Int.mul_emod, h5, hm]; decide
    · have hm : ((4 * (a : Int) + 5) * (2 * (a : Int) + 3)) % 4 = 1 := by
        rw [Int.mul_emod, h45, h3]; decide
      rw [Int.mul_emod, h5, hm]; decide
    · omega
  exact this

theorem loopMul_mod4_eq_three_rem19 (a : Nat) :
    loopMul (2 * a) 3 19 % 4 = 3 := by
  obtain ⟨hP, _⟩ := loop_three_PQ (2 * a) 19
  rw [hP, show (19 : Nat) % fact 3 = 1 from rfl, show (1 : Nat) % fact 2 = 1 from rfl]
  simp only [uVal, show fact 1 = 1 from rfl, show fact 2 = 2 from rfl, show fact 3 = 6 from rfl,
    show (19 : Nat) / 6 = 3 from rfl, show (1 : Nat) / 2 = 0 from rfl, ha_cast a]
  push_cast
  have hu0 : (2 * (a : Int) + 1) * 1 + 1 + 1 = 2 * (a : Int) + 3 := by omega
  have hu1 : (2 * (a : Int) + 1) * 0 + 2 + 1 = (3 : Int) := by omega
  have hu2 : (2 * (a : Int) + 1) * 3 + 3 + 1 = 6 * (a : Int) + 7 := by omega
  rw [hu0, hu1, hu2]
  have hoddprod : ((6 * (a : Int) + 7) * (2 * (a : Int) + 3)) % 4 = 1 := by
    have ha3 : (2 * (a : Int) + 3) % 4 = 1 ∨ (2 * (a : Int) + 3) % 4 = 3 := by omega
    rcases ha3 with h3 | h3
    · have h7 : (6 * (a : Int) + 7) % 4 = 1 := by omega
      rw [Int.mul_emod, h7, h3]; decide
    · have h7 : (6 * (a : Int) + 7) % 4 = 3 := by omega
      rw [Int.mul_emod, h7, h3]; decide
  rw [mul_three_pull, Int.mul_emod, show (3 : Int) % 4 = 3 from rfl, hoddprod]
  decide

theorem loopAdd_mod4_rem7 (a : Nat) : loopAdd (2 * a) 3 7 % 4 = 1 := by
  rw [loopAdd_three_of_mod6, show (7 : Nat) % 6 = 1 from rfl]; exact loopAdd_mod4_one a

theorem loopAdd_mod4_rem23 (a : Nat) : loopAdd (2 * a) 3 23 % 4 = 3 := by
  rw [loopAdd_three_of_mod6, show (23 : Nat) % 6 = 5 from rfl]; exact loopAdd_mod4_five a

theorem loopAdd_mod4_rem11 (a : Nat) : loopAdd (2 * a) 3 11 % 4 = 3 := by
  rw [loopAdd_three_of_mod6, show (11 : Nat) % 6 = 5 from rfl]; exact loopAdd_mod4_five a

theorem loopAdd_mod4_rem19 (a : Nat) : loopAdd (2 * a) 3 19 % 4 = 1 := by
  rw [loopAdd_three_of_mod6, show (19 : Nat) % 6 = 1 from rfl]; exact loopAdd_mod4_one a

private theorem peeled_acc_eq_of_loop (B L n0 : Nat) (acc' acc2 : Int)
    (hsplit :
      kappa.loop (topFact (blockInt B L n0)) (topFact (blockInt B L n0))
          (blockInt B L n0) n0 =
        kappa.loop (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) acc')
    (hsplit2 :
      kappa.loop (topFact (blockInt B L n0)) (topFact (blockInt B L n0))
          (blockInt B L n0) n0 =
        kappa.loop (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) acc2)
    (hPne : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) ≠ 0) :
    acc' = acc2 := by
  have hl :
      kappa.loop (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) acc'
        = kappa.loop (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) acc2 := by
    rw [← hsplit, ← hsplit2]
  have hval :
      acc' * loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24)
        + loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24)
      = acc2 * loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24)
        + loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) := by
    calc _ = kappa.loop (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) acc' :=
            (loop_eq _ _ _ _).symm
      _ = _ := hl
      _ = _ := loop_eq _ _ _ _
  have heqP := (Int.add_left_inj _).mp hval
  have hmul :
      (acc' - acc2) * loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) = 0 := by
    rw [Int.sub_mul, heqP, Int.sub_self]
  rcases Int.mul_eq_zero.mp hmul with h | h
  · omega
  · exact absurd h hPne

/-- rem 7: κ ≡ peelAccMod4 (mod 4). -/
theorem kappa_mod_four_rem7_peel (B L n0 : Nat)
    (hm : topFact (blockInt B L n0) % 2 = 0)
    (hm4 : 4 ≤ topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 7) :
    kappa B L n0 % 4
      = peelAccMod4 (topFact (blockInt B L n0))
          (topFact (blockInt B L n0)) (blockInt B L n0) ((n0 : Int) % 4) := by
  have hm3 : 3 < topFact (blockInt B L n0) := by omega
  obtain ⟨a, ha⟩ : ∃ a, topFact (blockInt B L n0) = 2 * a :=
    ⟨topFact (blockInt B L n0) / 2, by omega⟩
  have hP : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) % 4 = 1 := by
    rw [hrem, ha]; exact loopMul_mod4_eq_one_rem7 a
  obtain ⟨acc', hsplit, hkap⟩ := kappa_mod_four_of_P_eq_one B L n0 hm hm3 hP
  obtain ⟨acc2, hsplit2, hpar⟩ :=
    loop_peel_acc_mod4 (topFact (blockInt B L n0))
      (topFact (blockInt B L n0)) (blockInt B L n0) (n0 : Int) hm4
  have h24 : blockInt B L n0 % fact 4 = blockInt B L n0 % 24 := by
    rw [show fact 4 = 24 from rfl]
  rw [h24] at hsplit2
  have hPne : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) ≠ 0 := by
    intro hz; simp [hz] at hP
  have heq := peeled_acc_eq_of_loop B L n0 acc' acc2 hsplit hsplit2 hPne
  have hQ : loopAdd (topFact (blockInt B L n0)) 3 7 % 4 = 1 := by
    rw [ha]; exact loopAdd_mod4_rem7 a
  rw [hkap, hrem, heq, hpar]
  omega

/-- rem 23: κ ≡ peelAccMod4 + 2 (mod 4). -/
theorem kappa_mod_four_rem23_peel (B L n0 : Nat)
    (hm : topFact (blockInt B L n0) % 2 = 0)
    (hm4 : 4 ≤ topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 23) :
    kappa B L n0 % 4
      = (peelAccMod4 (topFact (blockInt B L n0))
          (topFact (blockInt B L n0)) (blockInt B L n0) ((n0 : Int) % 4) + 2) % 4 := by
  have hm3 : 3 < topFact (blockInt B L n0) := by omega
  obtain ⟨a, ha⟩ : ∃ a, topFact (blockInt B L n0) = 2 * a :=
    ⟨topFact (blockInt B L n0) / 2, by omega⟩
  have hP : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) % 4 = 1 := by
    rw [hrem, ha]; exact loopMul_mod4_eq_one_rem23 a
  obtain ⟨acc', hsplit, hkap⟩ := kappa_mod_four_of_P_eq_one B L n0 hm hm3 hP
  obtain ⟨acc2, hsplit2, hpar⟩ :=
    loop_peel_acc_mod4 (topFact (blockInt B L n0))
      (topFact (blockInt B L n0)) (blockInt B L n0) (n0 : Int) hm4
  have h24 : blockInt B L n0 % fact 4 = blockInt B L n0 % 24 := by
    rw [show fact 4 = 24 from rfl]
  rw [h24] at hsplit2
  have hPne : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) ≠ 0 := by
    intro hz; simp [hz] at hP
  have heq := peeled_acc_eq_of_loop B L n0 acc' acc2 hsplit hsplit2 hPne
  have hQ : loopAdd (topFact (blockInt B L n0)) 3 23 % 4 = 3 := by
    rw [ha]; exact loopAdd_mod4_rem23 a
  rw [hkap, hrem, heq, hpar]
  omega

/-- rem 11: κ ≡ 3·peelAccMod4 + 2 (mod 4). -/
theorem kappa_mod_four_rem11_peel (B L n0 : Nat)
    (hm : topFact (blockInt B L n0) % 2 = 0)
    (hm4 : 4 ≤ topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 11) :
    kappa B L n0 % 4
      = (3 * peelAccMod4 (topFact (blockInt B L n0))
          (topFact (blockInt B L n0)) (blockInt B L n0) ((n0 : Int) % 4) + 2) % 4 := by
  have hm3 : 3 < topFact (blockInt B L n0) := by omega
  obtain ⟨a, ha⟩ : ∃ a, topFact (blockInt B L n0) = 2 * a :=
    ⟨topFact (blockInt B L n0) / 2, by omega⟩
  have hP : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) % 4 = 3 := by
    rw [hrem, ha]; exact loopMul_mod4_eq_three_rem11 a
  obtain ⟨acc', hsplit, hkap⟩ := kappa_mod_four_of_P_eq_three B L n0 hm hm3 hP
  obtain ⟨acc2, hsplit2, hpar⟩ :=
    loop_peel_acc_mod4 (topFact (blockInt B L n0))
      (topFact (blockInt B L n0)) (blockInt B L n0) (n0 : Int) hm4
  have h24 : blockInt B L n0 % fact 4 = blockInt B L n0 % 24 := by
    rw [show fact 4 = 24 from rfl]
  rw [h24] at hsplit2
  have hPne : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) ≠ 0 := by
    intro hz; simp [hz] at hP
  have heq := peeled_acc_eq_of_loop B L n0 acc' acc2 hsplit hsplit2 hPne
  have hQ : loopAdd (topFact (blockInt B L n0)) 3 11 % 4 = 3 := by
    rw [ha]; exact loopAdd_mod4_rem11 a
  rw [hkap, hrem, heq, hpar]
  omega

/-- rem 19: κ ≡ 3·peelAccMod4 (mod 4). -/
theorem kappa_mod_four_rem19_peel (B L n0 : Nat)
    (hm : topFact (blockInt B L n0) % 2 = 0)
    (hm4 : 4 ≤ topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 19) :
    kappa B L n0 % 4
      = (3 * peelAccMod4 (topFact (blockInt B L n0))
          (topFact (blockInt B L n0)) (blockInt B L n0) ((n0 : Int) % 4)) % 4 := by
  have hm3 : 3 < topFact (blockInt B L n0) := by omega
  obtain ⟨a, ha⟩ : ∃ a, topFact (blockInt B L n0) = 2 * a :=
    ⟨topFact (blockInt B L n0) / 2, by omega⟩
  have hP : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) % 4 = 3 := by
    rw [hrem, ha]; exact loopMul_mod4_eq_three_rem19 a
  obtain ⟨acc', hsplit, hkap⟩ := kappa_mod_four_of_P_eq_three B L n0 hm hm3 hP
  obtain ⟨acc2, hsplit2, hpar⟩ :=
    loop_peel_acc_mod4 (topFact (blockInt B L n0))
      (topFact (blockInt B L n0)) (blockInt B L n0) (n0 : Int) hm4
  have h24 : blockInt B L n0 % fact 4 = blockInt B L n0 % 24 := by
    rw [show fact 4 = 24 from rfl]
  rw [h24] at hsplit2
  have hPne : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) ≠ 0 := by
    intro hz; simp [hz] at hP
  have heq := peeled_acc_eq_of_loop B L n0 acc' acc2 hsplit hsplit2 hPne
  have hQ : loopAdd (topFact (blockInt B L n0)) 3 19 % 4 = 1 := by
    rw [ha]; exact loopAdd_mod4_rem19 a
  rw [hkap, hrem, heq, hpar]
  omega


/-! ### 6w. L=B phase-0 mod-4 collision certificates

Full-length even-m closed forms give matching κ mod 4; at phase 0 the tile
ends with n₀, so a%4 ≠ b%4 certifies non-collision.
-/

theorem kappa_toNat_mod4_rem9_m0 (B L n0 : Nat)
    (hm0 : topFact (blockInt B L n0) % 4 = 0)
    (hm3 : 3 < topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 9) :
    (kappa B L n0).toNat % 4 = 3 := by
  rw [kappa_toNat_mod4, kappa_mod_four_rem9_m0 B L n0 hm0 hm3 hrem]
  decide

theorem kappa_toNat_mod4_rem21_m0 (B L n0 : Nat)
    (hm0 : topFact (blockInt B L n0) % 4 = 0)
    (hm3 : 3 < topFact (blockInt B L n0))
    (hrem : blockInt B L n0 % 24 = 21) :
    (kappa B L n0).toNat % 4 = 3 := by
  rw [kappa_toNat_mod4, kappa_mod_four_rem21_m0 B L n0 hm0 hm3 hrem]
  decide

/-- Phase-0 helper: same κ mod 4 and a%4 ≠ b%4 ⇒ no L=B collision. -/
theorem full_same_kappa_mod4_phase0_no_collision (B a b : Nat)
    (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hsame : (kappa B B a).toNat % 4 = (kappa B B b).toNat % 4)
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hp : 2 * B ∣ hexLen (kappa B B a).toNat)
    (hpar : a % 4 ≠ b % 4) :
    XorFinite.digest B (B, a) ≠ XorFinite.digest B (B, b) := by
  refine mod4_xor_no_collision B B a b hB hw ?_
  rw [hsame, Nat.xor_self]
  have h256 : (256 : Nat) ^ B = 16 ^ (2 * B) := by
    rw [show (256 : Nat) = 16 ^ 2 from rfl, ← Nat.pow_mul]
  have hdv : 4 ∣ 16 ^ (2 * B) := four_dvd_sixteen_pow (2 * B) (by omega)
  have hw2b : 2 * B ≤ hexLen (kappa B B b).toNat := by omega
  have hTb :
      tiledMask B b (hexLen (kappa B B a).toNat) =
        tiledMask B b (hexLen (kappa B B b).toNat) := by rw [hw]
  rw [← Nat.mod_mod_of_dvd (tiledMask B a _) hdv,
    ← Nat.mod_mod_of_dvd (tiledMask B b _) hdv, hTb,
    tiledMask_low B a _ (by rw [← h256]; exact ha) hp hw2,
    tiledMask_low B b _ (by rw [← h256]; exact hb) (by rwa [← hw]) hw2b]
  intro hxor
  exact hpar (xor_eq_zero_mod4 _ _ hxor.symm)

/-- **L=B rem-9 m≡0 phase-0:** κ ≡ 3 for both; a%4 ≠ b%4 ⇒ no collision. -/
theorem full_rem9_m0_phase0_mod4_no_collision (B a b : Nat)
    (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hma : topFact (blockInt B B a) % 4 = 0)
    (hmb : topFact (blockInt B B b) % 4 = 0)
    (hm3a : 3 < topFact (blockInt B B a))
    (hm3b : 3 < topFact (blockInt B B b))
    (hrema : blockInt B B a % 24 = 9)
    (hremb : blockInt B B b % 24 = 9)
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hp : 2 * B ∣ hexLen (kappa B B a).toNat)
    (hpar : a % 4 ≠ b % 4) :
    XorFinite.digest B (B, a) ≠ XorFinite.digest B (B, b) := by
  refine full_same_kappa_mod4_phase0_no_collision B a b hB ha hb ?_ hw hw2 hp hpar
  rw [kappa_toNat_mod4_rem9_m0 B B a hma hm3a hrema,
    kappa_toNat_mod4_rem9_m0 B B b hmb hm3b hremb]

/-- **L=B rem-21 m≡0 phase-0.** -/
theorem full_rem21_m0_phase0_mod4_no_collision (B a b : Nat)
    (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hma : topFact (blockInt B B a) % 4 = 0)
    (hmb : topFact (blockInt B B b) % 4 = 0)
    (hm3a : 3 < topFact (blockInt B B a))
    (hm3b : 3 < topFact (blockInt B B b))
    (hrema : blockInt B B a % 24 = 21)
    (hremb : blockInt B B b % 24 = 21)
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hp : 2 * B ∣ hexLen (kappa B B a).toNat)
    (hpar : a % 4 ≠ b % 4) :
    XorFinite.digest B (B, a) ≠ XorFinite.digest B (B, b) := by
  refine full_same_kappa_mod4_phase0_no_collision B a b hB ha hb ?_ hw hw2 hp hpar
  rw [kappa_toNat_mod4_rem21_m0 B B a hma hm3a hrema,
    kappa_toNat_mod4_rem21_m0 B B b hmb hm3b hremb]

/-- **L=B rem-9/21 m≡0 cross:** both κ ≡ 3. -/
theorem full_rem9_21_m0_phase0_mod4_no_collision (B a b : Nat)
    (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hma : topFact (blockInt B B a) % 4 = 0)
    (hmb : topFact (blockInt B B b) % 4 = 0)
    (hm3a : 3 < topFact (blockInt B B a))
    (hm3b : 3 < topFact (blockInt B B b))
    (hrema : blockInt B B a % 24 = 9 ∨ blockInt B B a % 24 = 21)
    (hremb : blockInt B B b % 24 = 9 ∨ blockInt B B b % 24 = 21)
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hp : 2 * B ∣ hexLen (kappa B B a).toNat)
    (hpar : a % 4 ≠ b % 4) :
    XorFinite.digest B (B, a) ≠ XorFinite.digest B (B, b) := by
  refine full_same_kappa_mod4_phase0_no_collision B a b hB ha hb ?_ hw hw2 hp hpar
  have ha3 : (kappa B B a).toNat % 4 = 3 := by
    rcases hrema with h | h
    · exact kappa_toNat_mod4_rem9_m0 B B a hma hm3a h
    · exact kappa_toNat_mod4_rem21_m0 B B a hma hm3a h
  have hb3 : (kappa B B b).toNat % 4 = 3 := by
    rcases hremb with h | h
    · exact kappa_toNat_mod4_rem9_m0 B B b hmb hm3b h
    · exact kappa_toNat_mod4_rem21_m0 B B b hmb hm3b h
  rw [ha3, hb3]

/-- **L=B rem-7 same peelAccMod4 phase-0.** -/
theorem full_rem7_same_peel_phase0_mod4_no_collision (B a b : Nat)
    (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hma : topFact (blockInt B B a) % 2 = 0)
    (hmb : topFact (blockInt B B b) % 2 = 0)
    (hm4a : 4 ≤ topFact (blockInt B B a))
    (hm4b : 4 ≤ topFact (blockInt B B b))
    (hrema : blockInt B B a % 24 = 7)
    (hremb : blockInt B B b % 24 = 7)
    (hsame :
      peelAccMod4 (topFact (blockInt B B a)) (topFact (blockInt B B a))
          (blockInt B B a) ((a : Int) % 4) =
        peelAccMod4 (topFact (blockInt B B b)) (topFact (blockInt B B b))
          (blockInt B B b) ((b : Int) % 4))
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hp : 2 * B ∣ hexLen (kappa B B a).toNat)
    (hpar : a % 4 ≠ b % 4) :
    XorFinite.digest B (B, a) ≠ XorFinite.digest B (B, b) := by
  refine full_same_kappa_mod4_phase0_no_collision B a b hB ha hb ?_ hw hw2 hp hpar
  rw [kappa_toNat_mod4, kappa_toNat_mod4,
    kappa_mod_four_rem7_peel B B a hma hm4a hrema,
    kappa_mod_four_rem7_peel B B b hmb hm4b hremb, hsame]

/-- **L=B rem-23 same peelAccMod4 phase-0.** -/
theorem full_rem23_same_peel_phase0_mod4_no_collision (B a b : Nat)
    (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hma : topFact (blockInt B B a) % 2 = 0)
    (hmb : topFact (blockInt B B b) % 2 = 0)
    (hm4a : 4 ≤ topFact (blockInt B B a))
    (hm4b : 4 ≤ topFact (blockInt B B b))
    (hrema : blockInt B B a % 24 = 23)
    (hremb : blockInt B B b % 24 = 23)
    (hsame :
      peelAccMod4 (topFact (blockInt B B a)) (topFact (blockInt B B a))
          (blockInt B B a) ((a : Int) % 4) =
        peelAccMod4 (topFact (blockInt B B b)) (topFact (blockInt B B b))
          (blockInt B B b) ((b : Int) % 4))
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hp : 2 * B ∣ hexLen (kappa B B a).toNat)
    (hpar : a % 4 ≠ b % 4) :
    XorFinite.digest B (B, a) ≠ XorFinite.digest B (B, b) := by
  refine full_same_kappa_mod4_phase0_no_collision B a b hB ha hb ?_ hw hw2 hp hpar
  rw [kappa_toNat_mod4, kappa_toNat_mod4,
    kappa_mod_four_rem23_peel B B a hma hm4a hrema,
    kappa_mod_four_rem23_peel B B b hmb hm4b hremb, hsame]

/-- **L=B rem-11 same peelAccMod4 phase-0.** -/
theorem full_rem11_same_peel_phase0_mod4_no_collision (B a b : Nat)
    (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hma : topFact (blockInt B B a) % 2 = 0)
    (hmb : topFact (blockInt B B b) % 2 = 0)
    (hm4a : 4 ≤ topFact (blockInt B B a))
    (hm4b : 4 ≤ topFact (blockInt B B b))
    (hrema : blockInt B B a % 24 = 11)
    (hremb : blockInt B B b % 24 = 11)
    (hsame :
      peelAccMod4 (topFact (blockInt B B a)) (topFact (blockInt B B a))
          (blockInt B B a) ((a : Int) % 4) =
        peelAccMod4 (topFact (blockInt B B b)) (topFact (blockInt B B b))
          (blockInt B B b) ((b : Int) % 4))
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hp : 2 * B ∣ hexLen (kappa B B a).toNat)
    (hpar : a % 4 ≠ b % 4) :
    XorFinite.digest B (B, a) ≠ XorFinite.digest B (B, b) := by
  refine full_same_kappa_mod4_phase0_no_collision B a b hB ha hb ?_ hw hw2 hp hpar
  rw [kappa_toNat_mod4, kappa_toNat_mod4,
    kappa_mod_four_rem11_peel B B a hma hm4a hrema,
    kappa_mod_four_rem11_peel B B b hmb hm4b hremb, hsame]

/-- **L=B rem-19 same peelAccMod4 phase-0.** -/
theorem full_rem19_same_peel_phase0_mod4_no_collision (B a b : Nat)
    (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hma : topFact (blockInt B B a) % 2 = 0)
    (hmb : topFact (blockInt B B b) % 2 = 0)
    (hm4a : 4 ≤ topFact (blockInt B B a))
    (hm4b : 4 ≤ topFact (blockInt B B b))
    (hrema : blockInt B B a % 24 = 19)
    (hremb : blockInt B B b % 24 = 19)
    (hsame :
      peelAccMod4 (topFact (blockInt B B a)) (topFact (blockInt B B a))
          (blockInt B B a) ((a : Int) % 4) =
        peelAccMod4 (topFact (blockInt B B b)) (topFact (blockInt B B b))
          (blockInt B B b) ((b : Int) % 4))
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hp : 2 * B ∣ hexLen (kappa B B a).toNat)
    (hpar : a % 4 ≠ b % 4) :
    XorFinite.digest B (B, a) ≠ XorFinite.digest B (B, b) := by
  refine full_same_kappa_mod4_phase0_no_collision B a b hB ha hb ?_ hw hw2 hp hpar
  rw [kappa_toNat_mod4, kappa_toNat_mod4,
    kappa_mod_four_rem19_peel B B a hma hm4a hrema,
    kappa_mod_four_rem19_peel B B b hmb hm4b hremb, hsame]

/-- **L=B impure P≡2 same rem + same peelAccParity phase-0.** -/
theorem full_impureP2_same_peel_phase0_mod4_no_collision (B a b : Nat)
    (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hma : topFact (blockInt B B a) % 2 = 0)
    (hmb : topFact (blockInt B B b) % 2 = 0)
    (hm4a : 4 ≤ topFact (blockInt B B a))
    (hm4b : 4 ≤ topFact (blockInt B B b))
    (hNa : impureP2Rem (blockInt B B a % 24) = true)
    (hNb : impureP2Rem (blockInt B B b % 24) = true)
    (hrem : blockInt B B a % 24 = blockInt B B b % 24)
    (hma_eq : topFact (blockInt B B a) = topFact (blockInt B B b))
    (hsame :
      peelAccParity (topFact (blockInt B B a)) (topFact (blockInt B B a))
          (blockInt B B a) ((a : Int) % 2) =
        peelAccParity (topFact (blockInt B B b)) (topFact (blockInt B B b))
          (blockInt B B b) ((b : Int) % 2))
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hp : 2 * B ∣ hexLen (kappa B B a).toNat)
    (hpar : a % 4 ≠ b % 4) :
    XorFinite.digest B (B, a) ≠ XorFinite.digest B (B, b) := by
  refine full_same_kappa_mod4_phase0_no_collision B a b hB ha hb ?_ hw hw2 hp hpar
  have hQa :
      loopAdd (topFact (blockInt B B a)) 3 (blockInt B B a % 24)
        = loopAdd (topFact (blockInt B B b)) 3 (blockInt B B b % 24) := by
    rw [hrem, hma_eq]
  rw [kappa_toNat_mod4, kappa_toNat_mod4,
    kappa_mod_four_impureP2_peel B B a hma hm4a hNa,
    kappa_mod_four_impureP2_peel B B b hmb hm4b hNb, hQa, hsame]

/-- **L=B rem-9 m≡2 same peelAccParity phase-0.**
κ ≡ −1 + 2·peel for both; matching peel + a%4 ≠ b%4 kills the pair. -/
theorem full_rem9_m2_same_peel_phase0_mod4_no_collision (B a b : Nat)
    (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hma : topFact (blockInt B B a) % 4 = 2)
    (hmb : topFact (blockInt B B b) % 4 = 2)
    (hm4a : 4 ≤ topFact (blockInt B B a))
    (hm4b : 4 ≤ topFact (blockInt B B b))
    (hrema : blockInt B B a % 24 = 9)
    (hremb : blockInt B B b % 24 = 9)
    (hsame :
      peelAccParity (topFact (blockInt B B a)) (topFact (blockInt B B a))
          (blockInt B B a) ((a : Int) % 2) =
        peelAccParity (topFact (blockInt B B b)) (topFact (blockInt B B b))
          (blockInt B B b) ((b : Int) % 2))
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hp : 2 * B ∣ hexLen (kappa B B a).toNat)
    (hpar : a % 4 ≠ b % 4) :
    XorFinite.digest B (B, a) ≠ XorFinite.digest B (B, b) := by
  refine full_same_kappa_mod4_phase0_no_collision B a b hB ha hb ?_ hw hw2 hp hpar
  rw [kappa_toNat_mod4, kappa_toNat_mod4,
    kappa_mod_four_rem9_m2 B B a hma hm4a hrema,
    kappa_mod_four_rem9_m2 B B b hmb hm4b hremb, hsame]

/-- **L=B rem-21 m≡2 same peelAccParity phase-0.** -/
theorem full_rem21_m2_same_peel_phase0_mod4_no_collision (B a b : Nat)
    (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hma : topFact (blockInt B B a) % 4 = 2)
    (hmb : topFact (blockInt B B b) % 4 = 2)
    (hm4a : 4 ≤ topFact (blockInt B B a))
    (hm4b : 4 ≤ topFact (blockInt B B b))
    (hrema : blockInt B B a % 24 = 21)
    (hremb : blockInt B B b % 24 = 21)
    (hsame :
      peelAccParity (topFact (blockInt B B a)) (topFact (blockInt B B a))
          (blockInt B B a) ((a : Int) % 2) =
        peelAccParity (topFact (blockInt B B b)) (topFact (blockInt B B b))
          (blockInt B B b) ((b : Int) % 2))
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hp : 2 * B ∣ hexLen (kappa B B a).toNat)
    (hpar : a % 4 ≠ b % 4) :
    XorFinite.digest B (B, a) ≠ XorFinite.digest B (B, b) := by
  refine full_same_kappa_mod4_phase0_no_collision B a b hB ha hb ?_ hw hw2 hp hpar
  rw [kappa_toNat_mod4, kappa_toNat_mod4,
    kappa_mod_four_rem21_m2 B B a hma hm4a hrema,
    kappa_mod_four_rem21_m2 B B b hmb hm4b hremb, hsame]

/-- **L=B rem-9/21 m≡2 cross:** both κ ≡ −1 + 2·peel; matching peel kills. -/
theorem full_rem9_21_m2_same_peel_phase0_mod4_no_collision (B a b : Nat)
    (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hma : topFact (blockInt B B a) % 4 = 2)
    (hmb : topFact (blockInt B B b) % 4 = 2)
    (hm4a : 4 ≤ topFact (blockInt B B a))
    (hm4b : 4 ≤ topFact (blockInt B B b))
    (hrema : blockInt B B a % 24 = 9 ∨ blockInt B B a % 24 = 21)
    (hremb : blockInt B B b % 24 = 9 ∨ blockInt B B b % 24 = 21)
    (hsame :
      peelAccParity (topFact (blockInt B B a)) (topFact (blockInt B B a))
          (blockInt B B a) ((a : Int) % 2) =
        peelAccParity (topFact (blockInt B B b)) (topFact (blockInt B B b))
          (blockInt B B b) ((b : Int) % 2))
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hp : 2 * B ∣ hexLen (kappa B B a).toNat)
    (hpar : a % 4 ≠ b % 4) :
    XorFinite.digest B (B, a) ≠ XorFinite.digest B (B, b) := by
  refine full_same_kappa_mod4_phase0_no_collision B a b hB ha hb ?_ hw hw2 hp hpar
  have haκ :
      kappa B B a % 4
        = (-1 + 2 * peelAccParity (topFact (blockInt B B a))
                (topFact (blockInt B B a)) (blockInt B B a)
                ((a : Int) % 2)) % 4 := by
    rcases hrema with h | h
    · exact kappa_mod_four_rem9_m2 B B a hma hm4a h
    · exact kappa_mod_four_rem21_m2 B B a hma hm4a h
  have hbκ :
      kappa B B b % 4
        = (-1 + 2 * peelAccParity (topFact (blockInt B B b))
                (topFact (blockInt B B b)) (blockInt B B b)
                ((b : Int) % 2)) % 4 := by
    rcases hremb with h | h
    · exact kappa_mod_four_rem9_m2 B B b hmb hm4b h
    · exact kappa_mod_four_rem21_m2 B B b hmb hm4b h
  rw [kappa_toNat_mod4, kappa_toNat_mod4, haκ, hbκ, hsame]



/-! ### 6x. Odd-m L=B impure collapse (rem-free κ mod 4)
Odd m ⇒ 4|P₃ always, Q₃≡1 via U₀ even and U₁ odd, and 2n₀m ≡ 2·(n₀%2) (mod 4).
Thus κ ≡ 2·(n₀%2) (mod 4) independent of rem — the odd half of coverage unify.
-/

/-- Odd m ⇒ 4 | P₃. -/
theorem loopMul_four_dvd_odd_m (m rem : Nat) (hm : m % 2 = 1) :
    (4 : Int) ∣ loopMul m 3 rem := by
  simpa using loopMul_odd_m m hm 3 rem

/-- Odd m ⇒ u₁ odd. -/
theorem uVal_one_odd_of_odd_m (m rem : Nat) (hm : m % 2 = 1) :
    uVal m rem 1 % 2 = 1 := by
  unfold uVal
  simp only [show fact 2 = 2 from rfl]
  obtain ⟨a, rfl⟩ : ∃ a, m = 2 * a + 1 := ⟨m / 2, by omega⟩
  push_cast
  change ((2 * (a : Int) + 1 + 1) * ↑(rem / 2) + 2 + 1) % 2 = 1
  have h1 : (2 : Int) * ↑a + 1 + 1 = 2 * (↑a + 1) := by omega
  have : ((2 * (a : Int) + 1 + 1) * ↑(rem / 2) + 2 + 1)
      = 2 * (((a : Int) + 1) * ↑(rem / 2) + 1) + 1 := by
    rw [h1, Int.mul_assoc]
    omega
  rw [this, Int.add_emod, Int.mul_emod_right]; decide

/-- Odd m ⇒ Q₃ ≡ 1 (mod 4). -/
theorem loopAdd_mod4_eq_one_odd_m (m rem : Nat) (hm : m % 2 = 1) :
    loopAdd m 3 rem % 4 = 1 := by
  obtain ⟨_, hQ⟩ := loop_three_PQ m rem
  rw [hQ]
  let U0 := uVal m (rem % fact 3 % fact 2) 0
  let U1 := uVal m (rem % fact 3) 1
  change (U1 * U0 + (U0 + 1)) % 4 = 1
  have hform' : U1 * U0 + (U0 + 1) = U0 * (U1 + 1) + 1 := by
    calc U1 * U0 + (U0 + 1)
        = U0 * U1 + (U0 + 1) := by rw [Int.mul_comm]
      _ = U0 * U1 + U0 + 1 := by omega
      _ = U0 * U1 + U0 * 1 + 1 := by rw [Int.mul_one]
      _ = U0 * (U1 + 1) + 1 := by rw [← Int.mul_add]
  rw [hform']
  have hu0e : U0 % 2 = 0 := uVal_even_of_odd_m m _ hm
  have hu1o : U1 % 2 = 1 := uVal_one_odd_of_odd_m m _ hm
  obtain ⟨s, hs⟩ : ∃ s, U0 = 2 * s := ⟨U0 / 2, by omega⟩
  obtain ⟨t, ht⟩ : ∃ t, U1 + 1 = 2 * t := ⟨(U1 + 1) / 2, by omega⟩
  rw [hs, ht]
  have h4 : (2 * s) * (2 * t) = 4 * (s * t) := by
    have h1 : (2 : Int) * 2 = 4 := by decide
    calc (2 * s) * (2 * t)
        = 2 * (s * (2 * t)) := by rw [Int.mul_assoc]
      _ = 2 * (2 * (s * t)) := by
          have : s * (2 * t) = 2 * (s * t) := by
            rw [← Int.mul_assoc, Int.mul_comm s 2, Int.mul_assoc]
          rw [this]
      _ = (2 * 2) * (s * t) := by rw [← Int.mul_assoc]
      _ = 4 * (s * t) := by rw [h1]
  rw [h4, Int.add_emod, Int.mul_emod_right]; decide

/-- Odd m ⇒ 2 n₀ m ≡ 2 · (n₀ % 2) (mod 4). -/
theorem two_n0_m_mod4_of_odd_m (n0 m : Nat) (hm : m % 2 = 1) :
    (2 * (n0 : Int) * ↑m) % 4 = (2 * ((n0 : Int) % 2)) % 4 := by
  obtain ⟨a, ha⟩ : ∃ a, m = 2 * a + 1 := ⟨m / 2, by omega⟩
  rcases Nat.mod_two_eq_zero_or_one n0 with hn | hn
  · obtain ⟨b, hb⟩ : ∃ b, n0 = 2 * b := ⟨n0 / 2, by omega⟩
    have hL : (2 * (n0 : Int) * ↑m) % 4 = 0 := by
      rw [ha, hb]; push_cast
      have h1 : (2 : Int) * (2 * ↑b) = 4 * ↑b := by omega
      rw [h1, Int.mul_assoc, Int.mul_emod_right]
    have hR : (2 * ((n0 : Int) % 2)) % 4 = 0 := by
      have : ((n0 : Int) % 2) = 0 := by exact_mod_cast hn
      rw [this]; decide
    rw [hL, hR]
  · obtain ⟨b, hb⟩ : ∃ b, n0 = 2 * b + 1 := ⟨n0 / 2, by omega⟩
    have hL : (2 * (n0 : Int) * ↑m) % 4 = 2 := by
      rw [ha, hb]; push_cast
      have hassoc : (2 : Int) * (2 * ↑b + 1) * (2 * ↑a + 1)
          = 2 * ((2 * ↑b + 1) * (2 * ↑a + 1)) := by rw [Int.mul_assoc]
      rw [hassoc]
      have hodd : ((2 : Int) * ↑b + 1) * (2 * ↑a + 1) % 2 = 1 := by
        have h1 : ((2 : Int) * ↑b + 1) % 2 = 1 := by omega
        have h2 : ((2 : Int) * ↑a + 1) % 2 = 1 := by omega
        rw [Int.mul_emod, h1, h2]; decide
      obtain ⟨t, ht⟩ :
          ∃ t, ((2 : Int) * ↑b + 1) * (2 * ↑a + 1) = 2 * t + 1 :=
        ⟨((2 : Int) * ↑b + 1) * (2 * ↑a + 1) / 2, by omega⟩
      rw [ht]
      have : (2 : Int) * (2 * t + 1) = 4 * t + 2 := by omega
      rw [this, Int.add_emod, Int.mul_emod_right]; decide
    have hR : (2 * ((n0 : Int) % 2)) % 4 = 2 := by
      have : ((n0 : Int) % 2) = 1 := by exact_mod_cast hn
      rw [this]; decide
    rw [hL, hR]

/-- Odd m, m>3: κ ≡ 2 · (n₀ % 2) (mod 4), every rem. -/
theorem kappa_mod_four_odd_m (B L n0 : Nat)
    (hm : topFact (blockInt B L n0) % 2 = 1)
    (hm3 : 3 < topFact (blockInt B L n0)) :
    kappa B L n0 % 4 = (2 * ((n0 : Int) % 2)) % 4 := by
  have hP := loopMul_four_dvd_odd_m (topFact (blockInt B L n0))
    (blockInt B L n0 % 24) hm
  obtain ⟨acc', hsplit⟩ :=
    loop_split (topFact (blockInt B L n0)) (topFact (blockInt B L n0)) 3
      (blockInt B L n0) (n0 : Int) hm3
  have h24 : blockInt B L n0 % fact 4 = blockInt B L n0 % 24 := by
    rw [show fact 4 = 24 from rfl]
  unfold kappa; simp only
  rw [hsplit, h24, loop_eq]
  generalize hPeq : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) = P
  generalize hQeq : loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) = Q
  have hPdvd : (4 : Int) ∣ P := by rwa [← hPeq]
  obtain ⟨k, hk⟩ := hPdvd
  have hmul : (acc' * P) % 4 = 0 := by
    rw [hk]
    have : acc' * (4 * k) = 4 * (acc' * k) := by
      rw [← Int.mul_assoc, Int.mul_comm acc' 4, Int.mul_assoc]
    rw [this, Int.mul_emod_right]
  have hQ : Q % 4 = 1 := by
    rw [← hQeq]; exact loopAdd_mod4_eq_one_odd_m _ _ hm
  have hnm := two_n0_m_mod4_of_odd_m n0 (topFact (blockInt B L n0)) hm
  have hflat :
      acc' * P + Q - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0)) + 1)
        = (acc' * P) + (Q - 1) - (2 * (n0 : Int) * ↑(topFact (blockInt B L n0))) := by
    omega
  rw [hflat, Int.sub_emod, Int.add_emod, hmul]
  have hQ1 : (Q - 1) % 4 = 0 := by omega
  rw [hQ1, hnm]
  omega

/-- Nat form: odd m ⇒ κ.toNat ≡ 2 · (n₀ % 2) (mod 4). -/
theorem kappa_toNat_mod4_odd_m (B L n0 : Nat)
    (hm : topFact (blockInt B L n0) % 2 = 1)
    (hm3 : 3 < topFact (blockInt B L n0)) :
    (kappa B L n0).toNat % 4 = 2 * (n0 % 2) := by
  rw [kappa_toNat_mod4, kappa_mod_four_odd_m B L n0 hm hm3]
  rcases Nat.mod_two_eq_zero_or_one n0 with hn | hn
  · have : ((n0 : Int) % 2) = 0 := by exact_mod_cast hn
    rw [this, hn]; decide
  · have : ((n0 : Int) % 2) = 1 := by exact_mod_cast hn
    rw [this, hn]; decide

/-- Different n₀ parity under odd m ⇒ different κ mod 4. -/
theorem kappa_toNat_mod4_odd_m_diff_parity (B L a b : Nat)
    (hma : topFact (blockInt B L a) % 2 = 1)
    (hmb : topFact (blockInt B L b) % 2 = 1)
    (hm3a : 3 < topFact (blockInt B L a))
    (hm3b : 3 < topFact (blockInt B L b))
    (hn : a % 2 ≠ b % 2) :
    (kappa B L a).toNat % 4 ≠ (kappa B L b).toNat % 4 := by
  rw [kappa_toNat_mod4_odd_m B L a hma hm3a, kappa_toNat_mod4_odd_m B L b hmb hm3b]
  omega

/-- **L=B odd-m phase-0:** same n₀%2 ⇒ same κ%4 (all rem); a%4 ≠ b%4 kills. -/
theorem full_odd_m_same_n0parity_phase0_mod4_no_collision (B a b : Nat)
    (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hma : topFact (blockInt B B a) % 2 = 1)
    (hmb : topFact (blockInt B B b) % 2 = 1)
    (hm3a : 3 < topFact (blockInt B B a))
    (hm3b : 3 < topFact (blockInt B B b))
    (hn : a % 2 = b % 2)
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hp : 2 * B ∣ hexLen (kappa B B a).toNat)
    (hpar : a % 4 ≠ b % 4) :
    XorFinite.digest B (B, a) ≠ XorFinite.digest B (B, b) := by
  refine full_same_kappa_mod4_phase0_no_collision B a b hB ha hb ?_ hw hw2 hp hpar
  rw [kappa_toNat_mod4_odd_m B B a hma hm3a, kappa_toNat_mod4_odd_m B B b hmb hm3b, hn]

/-- Coverage unify (odd half): rem-free L=B phase-0 odd-m decided by n₀ parity. -/
theorem full_odd_m_phase0_mod4_coverage (B a b : Nat)
    (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hma : topFact (blockInt B B a) % 2 = 1)
    (hmb : topFact (blockInt B B b) % 2 = 1)
    (hm3a : 3 < topFact (blockInt B B a))
    (hm3b : 3 < topFact (blockInt B B b))
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hp : 2 * B ∣ hexLen (kappa B B a).toNat)
    (hpar : a % 4 ≠ b % 4)
    (hn : a % 2 = b % 2) :
    XorFinite.digest B (B, a) ≠ XorFinite.digest B (B, b) :=
  full_odd_m_same_n0parity_phase0_mod4_no_collision B a b hB ha hb hma hmb
    hm3a hm3b hn hw hw2 hp hpar


/-! ### 6y. Even-m peel master + odd-m diff-parity + mod-4 rot_pos

Even m ⇒ κ%4 is determined by P₃%4, Q₃ and peels (no rem casework in the form).
Odd-m opposite n₀ parity: κ-xor ≡ 2 while phase-0 tile-xor is odd — impossible.
Non-phase-0 (φ≥1): tile%4 equals the high-φ hex digits % 4.
-/

private theorem xor_mod4_eq_zero_imp {x y : Nat}
    (h : x % 4 ^^^ y % 4 = 0) : x % 4 = y % 4 := by
  have hx : x % 4 = 0 ∨ x % 4 = 1 ∨ x % 4 = 2 ∨ x % 4 = 3 := by omega
  have hy : y % 4 = 0 ∨ y % 4 = 1 ∨ y % 4 = 2 ∨ y % 4 = 3 := by omega
  rcases hx with hx | hx | hx | hx <;> rcases hy with hy | hy | hy | hy <;>
    simp [hx, hy] at h ⊢

theorem opposite_parity_tile_xor_odd (a b : Nat) (hn : a % 2 ≠ b % 2) :
    (a % 4 ^^^ b % 4) % 2 = 1 := by
  have hx : a % 4 = 0 ∨ a % 4 = 1 ∨ a % 4 = 2 ∨ a % 4 = 3 := by omega
  have hy : b % 4 = 0 ∨ b % 4 = 1 ∨ b % 4 = 2 ∨ b % 4 = 3 := by omega
  have ha2 : (a % 4) % 2 = a % 2 := Nat.mod_mod_of_dvd a (by decide : 2 ∣ 4)
  have hb2 : (b % 4) % 2 = b % 2 := Nat.mod_mod_of_dvd b (by decide : 2 ∣ 4)
  have hn' : (a % 4) % 2 ≠ (b % 4) % 2 := by
    rw [ha2, hb2]; exact hn
  rcases hx with hx | hx | hx | hx <;> rcases hy with hy | hy | hy | hy
  · exact (hn' (by simp [hx, hy])).elim
  · simp [hx, hy]
  · exact (hn' (by simp [hx, hy])).elim
  · simp [hx, hy]
  · simp [hx, hy]
  · exact (hn' (by simp [hx, hy])).elim
  · simp [hx, hy]
  · exact (hn' (by simp [hx, hy])).elim
  · exact (hn' (by simp [hx, hy])).elim
  · simp [hx, hy]
  · exact (hn' (by simp [hx, hy])).elim
  · simp [hx, hy]
  · simp [hx, hy]
  · exact (hn' (by simp [hx, hy])).elim
  · simp [hx, hy]
  · exact (hn' (by simp [hx, hy])).elim

theorem two_n0_xor_of_diff_parity (a b : Nat) (hn : a % 2 ≠ b % 2) :
    2 * (a % 2) ^^^ 2 * (b % 2) = 2 := by
  rcases Nat.mod_two_eq_zero_or_one a with ha2 | ha2
  · rcases Nat.mod_two_eq_zero_or_one b with hb2 | hb2
    · exact False.elim (hn (ha2.trans hb2.symm))
    · simp [ha2, hb2]
  · rcases Nat.mod_two_eq_zero_or_one b with hb2 | hb2
    · simp [ha2, hb2]
    · exact False.elim (hn (ha2.trans hb2.symm))

/-- Even-m, P≡0: κ ≡ Q−1 (mod 4); peel unused. -/
theorem kappa_mod_four_even_m_P0 (B L n0 : Nat)
    (hm : topFact (blockInt B L n0) % 2 = 0)
    (hm3 : 3 < topFact (blockInt B L n0))
    (hP : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) % 4 = 0) :
    kappa B L n0 % 4
      = (loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) - 1) % 4 :=
  kappa_mod_four_of_P_eq_zero B L n0 hm hm3 hP

/-- Even-m, P≡2: κ ≡ Q−1 + 2·peelAccParity (mod 4). -/
theorem kappa_mod_four_even_m_P2 (B L n0 : Nat)
    (hm : topFact (blockInt B L n0) % 2 = 0)
    (hm4 : 4 ≤ topFact (blockInt B L n0))
    (hP : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) % 4 = 2) :
    kappa B L n0 % 4
      = (loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) - 1
          + 2 * peelAccParity (topFact (blockInt B L n0))
              (topFact (blockInt B L n0)) (blockInt B L n0)
              ((n0 : Int) % 2)) % 4 := by
  have hm3 : 3 < topFact (blockInt B L n0) := by omega
  obtain ⟨acc', hsplit, hkap⟩ := kappa_mod_four_of_P_eq_two B L n0 hm hm3 hP
  obtain ⟨acc2, hsplit2, hpar⟩ :=
    loop_peel_acc_parity (topFact (blockInt B L n0)) hm
      (topFact (blockInt B L n0)) (blockInt B L n0) (n0 : Int) hm4
  have h24 : blockInt B L n0 % fact 4 = blockInt B L n0 % 24 := by
    rw [show fact 4 = 24 from rfl]
  rw [h24] at hsplit2
  have hPne : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) ≠ 0 := by
    intro hz; simp [hz] at hP
  have heq := peeled_acc_eq_of_loop B L n0 acc' acc2 hsplit hsplit2 hPne
  rw [hkap, heq, hpar]

/-- Even-m, P≡1: κ ≡ peelAccMod4 + Q − 1 (mod 4). -/
theorem kappa_mod_four_even_m_P1 (B L n0 : Nat)
    (hm : topFact (blockInt B L n0) % 2 = 0)
    (hm4 : 4 ≤ topFact (blockInt B L n0))
    (hP : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) % 4 = 1) :
    kappa B L n0 % 4
      = (peelAccMod4 (topFact (blockInt B L n0))
          (topFact (blockInt B L n0)) (blockInt B L n0) ((n0 : Int) % 4)
          + loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) - 1) % 4 := by
  have hm3 : 3 < topFact (blockInt B L n0) := by omega
  obtain ⟨acc', hsplit, hkap⟩ := kappa_mod_four_of_P_eq_one B L n0 hm hm3 hP
  obtain ⟨acc2, hsplit2, hpar⟩ :=
    loop_peel_acc_mod4 (topFact (blockInt B L n0))
      (topFact (blockInt B L n0)) (blockInt B L n0) (n0 : Int) hm4
  have h24 : blockInt B L n0 % fact 4 = blockInt B L n0 % 24 := by
    rw [show fact 4 = 24 from rfl]
  rw [h24] at hsplit2
  have hPne : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) ≠ 0 := by
    intro hz; simp [hz] at hP
  have heq := peeled_acc_eq_of_loop B L n0 acc' acc2 hsplit hsplit2 hPne
  rw [hkap, heq, hpar]

/-- Even-m, P≡3: κ ≡ 3·peelAccMod4 + Q − 1 (mod 4). -/
theorem kappa_mod_four_even_m_P3 (B L n0 : Nat)
    (hm : topFact (blockInt B L n0) % 2 = 0)
    (hm4 : 4 ≤ topFact (blockInt B L n0))
    (hP : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) % 4 = 3) :
    kappa B L n0 % 4
      = (3 * peelAccMod4 (topFact (blockInt B L n0))
          (topFact (blockInt B L n0)) (blockInt B L n0) ((n0 : Int) % 4)
          + loopAdd (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) - 1) % 4 := by
  have hm3 : 3 < topFact (blockInt B L n0) := by omega
  obtain ⟨acc', hsplit, hkap⟩ := kappa_mod_four_of_P_eq_three B L n0 hm hm3 hP
  obtain ⟨acc2, hsplit2, hpar⟩ :=
    loop_peel_acc_mod4 (topFact (blockInt B L n0))
      (topFact (blockInt B L n0)) (blockInt B L n0) (n0 : Int) hm4
  have h24 : blockInt B L n0 % fact 4 = blockInt B L n0 % 24 := by
    rw [show fact 4 = 24 from rfl]
  rw [h24] at hsplit2
  have hPne : loopMul (topFact (blockInt B L n0)) 3 (blockInt B L n0 % 24) ≠ 0 := by
    intro hz; simp [hz] at hP
  have heq := peeled_acc_eq_of_loop B L n0 acc' acc2 hsplit hsplit2 hPne
  rw [hkap, heq, hpar]

/-- **Even-m coverage unify:** same P₃%4, same Q₃%4, matching peel ⇒ same κ%4;
    phase-0 a%4 ≠ b%4 kills (any rem). -/
theorem full_even_m_same_peel_phase0_mod4_coverage (B a b : Nat)
    (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hma : topFact (blockInt B B a) % 2 = 0)
    (hmb : topFact (blockInt B B b) % 2 = 0)
    (hm4a : 4 ≤ topFact (blockInt B B a))
    (hm4b : 4 ≤ topFact (blockInt B B b))
    (hP :
      loopMul (topFact (blockInt B B a)) 3 (blockInt B B a % 24) % 4
        = loopMul (topFact (blockInt B B b)) 3 (blockInt B B b % 24) % 4)
    (hQ :
      loopAdd (topFact (blockInt B B a)) 3 (blockInt B B a % 24) % 4
        = loopAdd (topFact (blockInt B B b)) 3 (blockInt B B b % 24) % 4)
    (hpeel2 :
      peelAccParity (topFact (blockInt B B a)) (topFact (blockInt B B a))
          (blockInt B B a) ((a : Int) % 2)
        = peelAccParity (topFact (blockInt B B b)) (topFact (blockInt B B b))
            (blockInt B B b) ((b : Int) % 2))
    (hpeel4 :
      peelAccMod4 (topFact (blockInt B B a)) (topFact (blockInt B B a))
          (blockInt B B a) ((a : Int) % 4)
        = peelAccMod4 (topFact (blockInt B B b)) (topFact (blockInt B B b))
            (blockInt B B b) ((b : Int) % 4))
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hp : 2 * B ∣ hexLen (kappa B B a).toNat)
    (hpar : a % 4 ≠ b % 4) :
    XorFinite.digest B (B, a) ≠ XorFinite.digest B (B, b) := by
  refine full_same_kappa_mod4_phase0_no_collision B a b hB ha hb ?_ hw hw2 hp hpar
  have hm3a : 3 < topFact (blockInt B B a) := by omega
  have hm3b : 3 < topFact (blockInt B B b) := by omega
  rw [kappa_toNat_mod4, kappa_toNat_mod4]
  have hPc :
      loopMul (topFact (blockInt B B a)) 3 (blockInt B B a % 24) % 4 = 0 ∨
        loopMul (topFact (blockInt B B a)) 3 (blockInt B B a % 24) % 4 = 1 ∨
          loopMul (topFact (blockInt B B a)) 3 (blockInt B B a % 24) % 4 = 2 ∨
            loopMul (topFact (blockInt B B a)) 3 (blockInt B B a % 24) % 4 = 3 := by
    omega
  rcases hPc with hPa | hPa | hPa | hPa
  · have hPb : loopMul (topFact (blockInt B B b)) 3 (blockInt B B b % 24) % 4 = 0 := by
      omega
    rw [kappa_mod_four_even_m_P0 B B a hma hm3a hPa,
      kappa_mod_four_even_m_P0 B B b hmb hm3b hPb]
    have : (loopAdd (topFact (blockInt B B a)) 3 (blockInt B B a % 24) - 1) % 4
        = (loopAdd (topFact (blockInt B B b)) 3 (blockInt B B b % 24) - 1) % 4 := by
      omega
    rw [this]
  · have hPb : loopMul (topFact (blockInt B B b)) 3 (blockInt B B b % 24) % 4 = 1 := by
      omega
    rw [kappa_mod_four_even_m_P1 B B a hma hm4a hPa,
      kappa_mod_four_even_m_P1 B B b hmb hm4b hPb, hpeel4]
    have : (peelAccMod4 (topFact (blockInt B B b)) (topFact (blockInt B B b))
              (blockInt B B b) ((b : Int) % 4)
            + loopAdd (topFact (blockInt B B a)) 3 (blockInt B B a % 24) - 1) % 4
        = (peelAccMod4 (topFact (blockInt B B b)) (topFact (blockInt B B b))
              (blockInt B B b) ((b : Int) % 4)
            + loopAdd (topFact (blockInt B B b)) 3 (blockInt B B b % 24) - 1) % 4 := by
      omega
    rw [this]
  · have hPb : loopMul (topFact (blockInt B B b)) 3 (blockInt B B b % 24) % 4 = 2 := by
      omega
    rw [kappa_mod_four_even_m_P2 B B a hma hm4a hPa,
      kappa_mod_four_even_m_P2 B B b hmb hm4b hPb, hpeel2]
    have : (loopAdd (topFact (blockInt B B a)) 3 (blockInt B B a % 24) - 1
            + 2 * peelAccParity (topFact (blockInt B B b)) (topFact (blockInt B B b))
                (blockInt B B b) ((b : Int) % 2)) % 4
        = (loopAdd (topFact (blockInt B B b)) 3 (blockInt B B b % 24) - 1
            + 2 * peelAccParity (topFact (blockInt B B b)) (topFact (blockInt B B b))
                (blockInt B B b) ((b : Int) % 2)) % 4 := by
      omega
    rw [this]
  · have hPb : loopMul (topFact (blockInt B B b)) 3 (blockInt B B b % 24) % 4 = 3 := by
      omega
    rw [kappa_mod_four_even_m_P3 B B a hma hm4a hPa,
      kappa_mod_four_even_m_P3 B B b hmb hm4b hPb, hpeel4]
    have : (3 * peelAccMod4 (topFact (blockInt B B b)) (topFact (blockInt B B b))
              (blockInt B B b) ((b : Int) % 4)
            + loopAdd (topFact (blockInt B B a)) 3 (blockInt B B a % 24) - 1) % 4
        = (3 * peelAccMod4 (topFact (blockInt B B b)) (topFact (blockInt B B b))
              (blockInt B B b) ((b : Int) % 4)
            + loopAdd (topFact (blockInt B B b)) 3 (blockInt B B b % 24) - 1) % 4 := by
      omega
    rw [this]

/-- **Odd-m diff n₀ parity phase-0:** κ-xor≡2 (even), tile-xor odd — killed. -/
theorem full_odd_m_diff_n0parity_phase0_mod4_no_collision (B a b : Nat)
    (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hma : topFact (blockInt B B a) % 2 = 1)
    (hmb : topFact (blockInt B B b) % 2 = 1)
    (hm3a : 3 < topFact (blockInt B B a))
    (hm3b : 3 < topFact (blockInt B B b))
    (hn : a % 2 ≠ b % 2)
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hp : 2 * B ∣ hexLen (kappa B B a).toNat) :
    XorFinite.digest B (B, a) ≠ XorFinite.digest B (B, b) := by
  refine mod4_xor_no_collision B B a b hB hw ?_
  rw [kappa_toNat_mod4_odd_m B B a hma hm3a, kappa_toNat_mod4_odd_m B B b hmb hm3b]
  have h256 : (256 : Nat) ^ B = 16 ^ (2 * B) := by
    rw [show (256 : Nat) = 16 ^ 2 from rfl, ← Nat.pow_mul]
  have hdv : 4 ∣ 16 ^ (2 * B) := four_dvd_sixteen_pow (2 * B) (by omega)
  have hw2b : 2 * B ≤ hexLen (kappa B B b).toNat := by omega
  have hTb :
      tiledMask B b (hexLen (kappa B B a).toNat) =
        tiledMask B b (hexLen (kappa B B b).toNat) := by rw [hw]
  rw [← Nat.mod_mod_of_dvd (tiledMask B a _) hdv,
    ← Nat.mod_mod_of_dvd (tiledMask B b _) hdv, hTb,
    tiledMask_low B a _ (by rw [← h256]; exact ha) hp hw2,
    tiledMask_low B b _ (by rw [← h256]; exact hb) (by rwa [← hw]) hw2b,
    two_n0_xor_of_diff_parity a b hn]
  intro heq
  have hodd := opposite_parity_tile_xor_odd a b hn
  have : (2 : Nat) % 2 = (a % 4 ^^^ b % 4) % 2 := congrArg (fun n => n % 2) heq
  rw [show (2 : Nat) % 2 = 0 from rfl, hodd] at this
  cases this

/-- φ ≥ 1 ⇒ tile % 4 equals the high-φ hex digits of the message % 4. -/
theorem tiledMask_mod4_of_rot_pos (L n w : Nat) (hL0 : L ≠ 0)
    (hn : n < 16 ^ (2 * L)) (hw2 : 2 * L ≤ w)
    (hφ : 1 ≤ w % (2 * L)) :
    tiledMask L n w % 4
      = (n / 16 ^ (2 * L - w % (2 * L))) % 4 := by
  have hrot := tiledMask_low_rot L n w hL0 hn hw2
  have hdv : 4 ∣ 16 ^ (2 * L) := four_dvd_sixteen_pow (2 * L) (by omega)
  have hlow : tiledMask L n w % 4 = (tiledMask L n w % 16 ^ (2 * L)) % 4 :=
    (Nat.mod_mod_of_dvd _ hdv).symm
  rw [hlow, hrot]
  obtain ⟨t, ht⟩ : ∃ t, w % (2 * L) = t + 1 := ⟨w % (2 * L) - 1, by omega⟩
  have h4 : 16 ^ (w % (2 * L)) = 4 * (4 * 16 ^ t) := by
    rw [ht, Nat.pow_succ, Nat.mul_comm]
    omega
  rw [h4, ht]
  have hmul :
      (n % 16 ^ (2 * L - (t + 1))) * (4 * (4 * 16 ^ t))
        = 4 * ((n % 16 ^ (2 * L - (t + 1))) * (4 * 16 ^ t)) := by
    rw [Nat.mul_left_comm (n % 16 ^ (2 * L - (t + 1))) 4]
  rw [hmul, Nat.add_comm, Nat.add_mul_mod_self_left]

/-- **Non-phase-0 (φ≥1) mod-4 certificate.** Same κ%4 + disagreeing high-hex %4. -/
theorem same_kappa_mod4_rot_pos_no_collision (B L a b : Nat) (h0 : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hsame : (kappa B L a).toNat % 4 = (kappa B L b).toNat % 4)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hφ : 1 ≤ hexLen (kappa B L a).toNat % (2 * L))
    (hpar :
      (a / 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))) % 4 ≠
        (b / 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))) % 4) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  refine mod4_xor_no_collision B L a b h0 hw ?_
  rw [hsame, Nat.xor_self]
  have h256 : (256 : Nat) ^ L = 16 ^ (2 * L) := by
    rw [show (256 : Nat) = 16 ^ 2 from rfl, ← Nat.pow_mul]
  have hφb : 1 ≤ hexLen (kappa B L b).toNat % (2 * L) := by rwa [← hw]
  have hw2b : 2 * L ≤ hexLen (kappa B L b).toNat := by omega
  have hTb :
      tiledMask L b (hexLen (kappa B L a).toNat) =
        tiledMask L b (hexLen (kappa B L b).toNat) := by rw [hw]
  rw [hTb, tiledMask_mod4_of_rot_pos L a _ h0 (by rw [← h256]; exact ha) hw2 hφ,
    tiledMask_mod4_of_rot_pos L b _ h0 (by rw [← h256]; exact hb) hw2b hφb]
  have hφeq : hexLen (kappa B L b).toNat % (2 * L) =
      hexLen (kappa B L a).toNat % (2 * L) := by rw [hw]
  simp only [hφeq]
  intro hz
  exact hpar (xor_mod4_eq_zero_imp hz.symm)

/-- Odd-m + same n₀ parity + rot_pos. -/
theorem full_odd_m_same_n0parity_rot_pos_mod4_no_collision (B a b : Nat)
    (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hma : topFact (blockInt B B a) % 2 = 1)
    (hmb : topFact (blockInt B B b) % 2 = 1)
    (hm3a : 3 < topFact (blockInt B B a))
    (hm3b : 3 < topFact (blockInt B B b))
    (hn : a % 2 = b % 2)
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hφ : 1 ≤ hexLen (kappa B B a).toNat % (2 * B))
    (hpar :
      (a / 16 ^ (2 * B - hexLen (kappa B B a).toNat % (2 * B))) % 4 ≠
        (b / 16 ^ (2 * B - hexLen (kappa B B a).toNat % (2 * B))) % 4) :
    XorFinite.digest B (B, a) ≠ XorFinite.digest B (B, b) := by
  refine same_kappa_mod4_rot_pos_no_collision B B a b hB ha hb ?_ hw hw2 hφ hpar
  rw [kappa_toNat_mod4_odd_m B B a hma hm3a, kappa_toNat_mod4_odd_m B B b hmb hm3b, hn]

/-- Odd-m + diff n₀ parity + rot_pos: kill unless high-hex xor = 2. -/
theorem full_odd_m_diff_n0parity_rot_pos_mod4_no_collision (B a b : Nat)
    (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hma : topFact (blockInt B B a) % 2 = 1)
    (hmb : topFact (blockInt B B b) % 2 = 1)
    (hm3a : 3 < topFact (blockInt B B a))
    (hm3b : 3 < topFact (blockInt B B b))
    (hn : a % 2 ≠ b % 2)
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hφ : 1 ≤ hexLen (kappa B B a).toNat % (2 * B))
    (hpar :
      ((a / 16 ^ (2 * B - hexLen (kappa B B a).toNat % (2 * B))) % 4 ^^^
        (b / 16 ^ (2 * B - hexLen (kappa B B a).toNat % (2 * B))) % 4) ≠ 2) :
    XorFinite.digest B (B, a) ≠ XorFinite.digest B (B, b) := by
  refine mod4_xor_no_collision B B a b hB hw ?_
  rw [kappa_toNat_mod4_odd_m B B a hma hm3a, kappa_toNat_mod4_odd_m B B b hmb hm3b,
    two_n0_xor_of_diff_parity a b hn]
  have h256 : (256 : Nat) ^ B = 16 ^ (2 * B) := by
    rw [show (256 : Nat) = 16 ^ 2 from rfl, ← Nat.pow_mul]
  have hφb : 1 ≤ hexLen (kappa B B b).toNat % (2 * B) := by rwa [← hw]
  have hw2b : 2 * B ≤ hexLen (kappa B B b).toNat := by omega
  have hTb :
      tiledMask B b (hexLen (kappa B B a).toNat) =
        tiledMask B b (hexLen (kappa B B b).toNat) := by rw [hw]
  rw [hTb,
    tiledMask_mod4_of_rot_pos B a _ hB (by rw [← h256]; exact ha) hw2 hφ,
    tiledMask_mod4_of_rot_pos B b _ hB (by rw [← h256]; exact hb) hw2b hφb]
  have hφeq : hexLen (kappa B B b).toNat % (2 * B) =
      hexLen (kappa B B a).toNat % (2 * B) := by rw [hw]
  simp only [hφeq]
  exact fun h => hpar h.symm

/-! ### 6z. Coverage assemble + even-m opposite-parity + highxor=2 mod8
Odd-m phase-0/rot_pos masters assembled by n₀-parity case-split.
Even-m same P∈{0,2} and Q with opposite n₀ parity: peels equal ⇒ same κ;
P≡2 peels differ ⇒ κ-xor≡2 vs odd tile.  high%4 xor=2 with high%8 xor=6
and κ%8 xor=2 killed via mod-8 rot_pos.
-/

/-! ## 1. Assemble -/

theorem full_odd_m_phase0_mod4_assembled (B a b : Nat)
    (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hma : topFact (blockInt B B a) % 2 = 1)
    (hmb : topFact (blockInt B B b) % 2 = 1)
    (hm3a : 3 < topFact (blockInt B B a))
    (hm3b : 3 < topFact (blockInt B B b))
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hp : 2 * B ∣ hexLen (kappa B B a).toNat)
    (hpar : a % 4 ≠ b % 4) :
    XorFinite.digest B (B, a) ≠
      XorFinite.digest B (B, b) := by
  by_cases hn : a % 2 = b % 2
  · exact full_odd_m_same_n0parity_phase0_mod4_no_collision B a b hB ha hb
      hma hmb hm3a hm3b hn hw hw2 hp hpar
  · exact full_odd_m_diff_n0parity_phase0_mod4_no_collision B a b hB ha hb
      hma hmb hm3a hm3b hn hw hw2 hp

theorem full_odd_m_rot_pos_mod4_assembled (B a b : Nat)
    (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hma : topFact (blockInt B B a) % 2 = 1)
    (hmb : topFact (blockInt B B b) % 2 = 1)
    (hm3a : 3 < topFact (blockInt B B a))
    (hm3b : 3 < topFact (blockInt B B b))
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hφ : 1 ≤ hexLen (kappa B B a).toNat % (2 * B))
    (hhigh4 :
      (a / 16 ^ (2 * B - hexLen (kappa B B a).toNat % (2 * B))) % 4 ≠
        (b / 16 ^ (2 * B - hexLen (kappa B B a).toNat % (2 * B))) % 4)
    (hhighxor2 :
      a % 2 ≠ b % 2 →
        ((a / 16 ^ (2 * B - hexLen (kappa B B a).toNat % (2 * B))) % 4 ^^^
          (b / 16 ^ (2 * B - hexLen (kappa B B a).toNat % (2 * B))) % 4) ≠ 2) :
    XorFinite.digest B (B, a) ≠
      XorFinite.digest B (B, b) := by
  by_cases hn : a % 2 = b % 2
  · exact full_odd_m_same_n0parity_rot_pos_mod4_no_collision B a b hB ha hb
      hma hmb hm3a hm3b hn hw hw2 hφ hhigh4
  · exact full_odd_m_diff_n0parity_rot_pos_mod4_no_collision B a b hB ha hb
      hma hmb hm3a hm3b hn hw hw2 hφ (hhighxor2 hn)

/-! ## 2. Even-m opposite parity, same P∈{0,2} and Q -/

theorem a4_ne_of_diff_parity (a b : Nat) (hn : a % 2 ≠ b % 2) :
    a % 4 ≠ b % 4 := by
  intro h
  have ha2 : (a % 4) % 2 = a % 2 := Nat.mod_mod_of_dvd a (by decide : 2 ∣ 4)
  have hb2 : (b % 4) % 2 = b % 2 := Nat.mod_mod_of_dvd b (by decide : 2 ∣ 4)
  exact hn (by rw [← ha2, ← hb2, h])

theorem peelAccParity_bit (m n rem : Nat) (acc : Int) :
    peelAccParity m n rem acc = 0 ∨ peelAccParity m n rem acc = 1 := by
  induction n generalizing rem acc with
  | zero =>
      change acc % 2 = 0 ∨ acc % 2 = 1; omega
  | succ n ih =>
      match n with
      | 0 => change acc % 2 = 0 ∨ acc % 2 = 1; omega
      | 1 => change acc % 2 = 0 ∨ acc % 2 = 1; omega
      | 2 => change acc % 2 = 0 ∨ acc % 2 = 1; omega
      | k + 3 =>
          rw [peelAccParity_succ m (k + 3) rem acc (by omega : 3 ≤ k + 3)]
          exact ih _ _

private theorem int_mod4_toNat_xor_flip (q : Int) :
    ((q - 1) % 4).toNat ^^^ ((q - 1 + 2) % 4).toNat = 2 := by
  have hq : q % 4 = 0 ∨ q % 4 = 1 ∨ q % 4 = 2 ∨ q % 4 = 3 := by omega
  rcases hq with hq | hq | hq | hq
  · have h1 : (q - 1) % 4 = 3 := by omega
    have h2 : (q - 1 + 2) % 4 = 1 := by omega
    simp [h1, h2]
  · have h1 : (q - 1) % 4 = 0 := by omega
    have h2 : (q - 1 + 2) % 4 = 2 := by omega
    simp [h1, h2]
  · have h1 : (q - 1) % 4 = 1 := by omega
    have h2 : (q - 1 + 2) % 4 = 3 := by omega
    simp [h1, h2]
  · have h1 : (q - 1) % 4 = 2 := by omega
    have h2 : (q - 1 + 2) % 4 = 0 := by omega
    simp [h1, h2]

theorem full_even_m_P0_same_Q_diff_n0parity_phase0_mod4_no_collision (B a b : Nat)
    (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hma : topFact (blockInt B B a) % 2 = 0)
    (hmb : topFact (blockInt B B b) % 2 = 0)
    (hm3a : 3 < topFact (blockInt B B a))
    (hm3b : 3 < topFact (blockInt B B b))
    (hPa : loopMul (topFact (blockInt B B a)) 3 (blockInt B B a % 24) % 4 = 0)
    (hPb : loopMul (topFact (blockInt B B b)) 3 (blockInt B B b % 24) % 4 = 0)
    (hQ :
      loopAdd (topFact (blockInt B B a)) 3 (blockInt B B a % 24) % 4
        = loopAdd (topFact (blockInt B B b)) 3 (blockInt B B b % 24) % 4)
    (hn : a % 2 ≠ b % 2)
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hp : 2 * B ∣ hexLen (kappa B B a).toNat) :
    XorFinite.digest B (B, a) ≠
      XorFinite.digest B (B, b) := by
  refine full_same_kappa_mod4_phase0_no_collision B a b hB ha hb ?_ hw hw2 hp
    (a4_ne_of_diff_parity a b hn)
  rw [kappa_toNat_mod4, kappa_toNat_mod4,
    kappa_mod_four_even_m_P0 B B a hma hm3a hPa,
    kappa_mod_four_even_m_P0 B B b hmb hm3b hPb]
  have : (loopAdd (topFact (blockInt B B a)) 3 (blockInt B B a % 24) - 1) % 4
      = (loopAdd (topFact (blockInt B B b)) 3 (blockInt B B b % 24) - 1) % 4 := by
    omega
  rw [this]

theorem full_even_m_P2_same_Q_diff_n0parity_phase0_mod4_no_collision (B a b : Nat)
    (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hma : topFact (blockInt B B a) % 2 = 0)
    (hmb : topFact (blockInt B B b) % 2 = 0)
    (hm4a : 4 ≤ topFact (blockInt B B a))
    (hm4b : 4 ≤ topFact (blockInt B B b))
    (hPa : loopMul (topFact (blockInt B B a)) 3 (blockInt B B a % 24) % 4 = 2)
    (hPb : loopMul (topFact (blockInt B B b)) 3 (blockInt B B b % 24) % 4 = 2)
    (hQ :
      loopAdd (topFact (blockInt B B a)) 3 (blockInt B B a % 24) % 4
        = loopAdd (topFact (blockInt B B b)) 3 (blockInt B B b % 24) % 4)
    (hn : a % 2 ≠ b % 2)
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hp : 2 * B ∣ hexLen (kappa B B a).toNat) :
    XorFinite.digest B (B, a) ≠
      XorFinite.digest B (B, b) := by
  have hpar := a4_ne_of_diff_parity a b hn
  have hm3a : 3 < topFact (blockInt B B a) := by omega
  have hm3b : 3 < topFact (blockInt B B b) := by omega
  let pa := peelAccParity (topFact (blockInt B B a)) (topFact (blockInt B B a))
      (blockInt B B a) ((a : Int) % 2)
  let pb := peelAccParity (topFact (blockInt B B b)) (topFact (blockInt B B b))
      (blockInt B B b) ((b : Int) % 2)
  have hpa01 : pa = 0 ∨ pa = 1 := peelAccParity_bit _ _ _ _
  have hpb01 : pb = 0 ∨ pb = 1 := peelAccParity_bit _ _ _ _
  by_cases hpeel : pa = pb
  · refine full_same_kappa_mod4_phase0_no_collision B a b hB ha hb ?_ hw hw2 hp hpar
    rw [kappa_toNat_mod4, kappa_toNat_mod4,
      kappa_mod_four_even_m_P2 B B a hma hm4a hPa,
      kappa_mod_four_even_m_P2 B B b hmb hm4b hPb]
    change
      ((loopAdd (topFact (blockInt B B a)) 3 (blockInt B B a % 24) - 1
          + 2 * pa) % 4).toNat =
        ((loopAdd (topFact (blockInt B B b)) 3 (blockInt B B b % 24) - 1
          + 2 * pb) % 4).toNat
    rw [hpeel]
    have : (loopAdd (topFact (blockInt B B a)) 3 (blockInt B B a % 24) - 1
            + 2 * pb) % 4
        = (loopAdd (topFact (blockInt B B b)) 3 (blockInt B B b % 24) - 1
            + 2 * pb) % 4 := by omega
    rw [this]
  · refine mod4_xor_no_collision B B a b hB hw ?_
    rw [kappa_toNat_mod4, kappa_toNat_mod4,
      kappa_mod_four_even_m_P2 B B a hma hm4a hPa,
      kappa_mod_four_even_m_P2 B B b hmb hm4b hPb]
    have h256 : (256 : Nat) ^ B = 16 ^ (2 * B) := by
      rw [show (256 : Nat) = 16 ^ 2 from rfl, ← Nat.pow_mul]
    have hdv : 4 ∣ 16 ^ (2 * B) := four_dvd_sixteen_pow (2 * B) (by omega)
    have hw2b : 2 * B ≤ hexLen (kappa B B b).toNat := by omega
    have hTb :
        tiledMask B b (hexLen (kappa B B a).toNat) =
          tiledMask B b (hexLen (kappa B B b).toNat) := by rw [hw]
    rw [← Nat.mod_mod_of_dvd (tiledMask B a _) hdv,
      ← Nat.mod_mod_of_dvd (tiledMask B b _) hdv, hTb,
      tiledMask_low B a _ (by rw [← h256]; exact ha) hp hw2,
      tiledMask_low B b _ (by rw [← h256]; exact hb) (by rwa [← hw]) hw2b]
    generalize hQaeq :
      loopAdd (topFact (blockInt B B a)) 3 (blockInt B B a % 24) = Qa
    generalize hQbeq :
      loopAdd (topFact (blockInt B B b)) 3 (blockInt B B b % 24) = Qb
    have hQ' : Qa % 4 = Qb % 4 := by rw [← hQaeq, ← hQbeq]; exact hQ
    have hQa : (Qa - 1 + 2 * pa) % 4 = (Qb - 1 + 2 * pa) % 4 := by omega
    rw [hQa]
    have hx :
        ((Qb - 1 + 2 * pa) % 4).toNat ^^^ ((Qb - 1 + 2 * pb) % 4).toNat = 2 := by
      rcases hpa01 with hpa0 | hpa1 <;> rcases hpb01 with hpb0 | hpb1
      · exact (hpeel (hpa0.trans hpb0.symm)).elim
      · rw [hpa0, hpb1]
        have h0 : (Qb - 1 + 2 * (0 : Int)) % 4 = (Qb - 1) % 4 := by omega
        have h1 : (Qb - 1 + 2 * (1 : Int)) % 4 = (Qb - 1 + 2) % 4 := by omega
        rw [h0, h1]; exact int_mod4_toNat_xor_flip Qb
      · rw [hpa1, hpb0]
        have h0 : (Qb - 1 + 2 * (0 : Int)) % 4 = (Qb - 1) % 4 := by omega
        have h1 : (Qb - 1 + 2 * (1 : Int)) % 4 = (Qb - 1 + 2) % 4 := by omega
        rw [h1, h0, Nat.xor_comm]; exact int_mod4_toNat_xor_flip Qb
      · exact (hpeel (hpa1.trans hpb1.symm)).elim
    rw [hx]
    have hodd := opposite_parity_tile_xor_odd a b hn
    intro heq
    have : (2 : Nat) % 2 = (a % 4 ^^^ b % 4) % 2 := congrArg (fun n => n % 2) heq
    rw [show (2 : Nat) % 2 = 0 from rfl, hodd] at this
    cases this

theorem full_even_m_P02_same_Q_diff_n0parity_phase0_mod4_coverage (B a b : Nat)
    (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hma : topFact (blockInt B B a) % 2 = 0)
    (hmb : topFact (blockInt B B b) % 2 = 0)
    (hm4a : 4 ≤ topFact (blockInt B B a))
    (hm4b : 4 ≤ topFact (blockInt B B b))
    (hP :
      loopMul (topFact (blockInt B B a)) 3 (blockInt B B a % 24) % 4
        = loopMul (topFact (blockInt B B b)) 3 (blockInt B B b % 24) % 4)
    (hP02 :
      loopMul (topFact (blockInt B B a)) 3 (blockInt B B a % 24) % 4 = 0 ∨
        loopMul (topFact (blockInt B B a)) 3 (blockInt B B a % 24) % 4 = 2)
    (hQ :
      loopAdd (topFact (blockInt B B a)) 3 (blockInt B B a % 24) % 4
        = loopAdd (topFact (blockInt B B b)) 3 (blockInt B B b % 24) % 4)
    (hn : a % 2 ≠ b % 2)
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hp : 2 * B ∣ hexLen (kappa B B a).toNat) :
    XorFinite.digest B (B, a) ≠
      XorFinite.digest B (B, b) := by
  have hm3a : 3 < topFact (blockInt B B a) := by omega
  have hm3b : 3 < topFact (blockInt B B b) := by omega
  rcases hP02 with hPa | hPa
  · have hPb : loopMul (topFact (blockInt B B b)) 3 (blockInt B B b % 24) % 4 = 0 := by
      omega
    exact full_even_m_P0_same_Q_diff_n0parity_phase0_mod4_no_collision B a b hB ha hb
      hma hmb hm3a hm3b hPa hPb hQ hn hw hw2 hp
  · have hPb : loopMul (topFact (blockInt B B b)) 3 (blockInt B B b % 24) % 4 = 2 := by
      omega
    exact full_even_m_P2_same_Q_diff_n0parity_phase0_mod4_no_collision B a b hB ha hb
      hma hmb hm4a hm4b hPa hPb hQ hn hw hw2 hp

/-! ## 3. highxor=2 with high%8 xor=6 and κ%8 xor=2 -/

theorem full_odd_m_diff_n0parity_rot_pos_highxor2_mod8_no_collision (B a b : Nat)
    (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hφ : 1 ≤ hexLen (kappa B B a).toNat % (2 * B))
    (hκ8 : (kappa B B a).toNat % 8 ^^^ (kappa B B b).toNat % 8 = 2)
    (hhigh8 :
      (a / 16 ^ (2 * B - hexLen (kappa B B a).toNat % (2 * B))) % 8 ^^^
        (b / 16 ^ (2 * B - hexLen (kappa B B a).toNat % (2 * B))) % 8 = 6) :
    XorFinite.digest B (B, a) ≠
      XorFinite.digest B (B, b) := by
  refine mod8_xor_no_collision B B a b hB hw ?_
  have h256 : (256 : Nat) ^ B = 16 ^ (2 * B) := by
    rw [show (256 : Nat) = 16 ^ 2 from rfl, ← Nat.pow_mul]
  have hφb : 1 ≤ hexLen (kappa B B b).toNat % (2 * B) := by rwa [← hw]
  have hw2b : 2 * B ≤ hexLen (kappa B B b).toNat := by omega
  have hTb :
      tiledMask B b (hexLen (kappa B B a).toNat) =
        tiledMask B b (hexLen (kappa B B b).toNat) := by rw [hw]
  rw [hκ8, hTb,
    tiledMask_mod8_of_rot_pos B a _ hB (by rw [← h256]; exact ha) hw2 hφ,
    tiledMask_mod8_of_rot_pos B b _ hB (by rw [← h256]; exact hb) hw2b hφb]
  have hφeq : hexLen (kappa B B b).toNat % (2 * B) =
      hexLen (kappa B B a).toNat % (2 * B) := by rw [hw]
  simp only [hφeq]
  exact fun h => by rw [hhigh8] at h; cases h


/-! ### 6aa. Same-rem vacuity + even-m opp-parity assemble + highxor2 mod8
L=B forces N ≡ 16B+n₀ (mod 24), so equal rem ⇒ equal n₀ (mod 24) ⇒ equal
parity — opposite-parity same-rem certificates are vacuously true (this is
why P∈{1,3} rem-locked pairs never need a peel argument under opp parity).
Even-m opp-parity coverage = same rem ∨ P∈{0,2} same Q.
Odd-m κ%4 = 2·(n₀%2) lifts to a two-point κ%8 class; parity then pins the
κ%8-xor class, and high%4-xor=2 pins the tile%8-xor class — mismatch kills.
-/

/-- Full-length equal rem-24 ⇒ equal n₀ (mod 24). -/
theorem full_length_same_rem24_imp_same_n0_mod24 (B a b : Nat) (hB : B ≠ 0)
    (h : blockInt B B a % 24 = blockInt B B b % 24) :
    a % 24 = b % 24 := by
  have ha := blockInt_full_mod_twenty_four B a hB
  have hb := blockInt_full_mod_twenty_four B b hB
  have h' : (16 * B + a) % 24 = (16 * B + b) % 24 := by
    rw [← ha, ← hb, h]
  omega

/-- Full-length equal rem-24 ⇒ equal n₀ parity. -/
theorem full_length_same_rem24_imp_same_parity (B a b : Nat) (hB : B ≠ 0)
    (h : blockInt B B a % 24 = blockInt B B b % 24) :
    a % 2 = b % 2 := by
  have h24 := full_length_same_rem24_imp_same_n0_mod24 B a b hB h
  have ha2 : (a % 24) % 2 = a % 2 := Nat.mod_mod_of_dvd a (by decide : 2 ∣ 24)
  have hb2 : (b % 24) % 2 = b % 2 := Nat.mod_mod_of_dvd b (by decide : 2 ∣ 24)
  rw [← ha2, ← hb2, h24]

/-- **Same rem-24 + opposite n₀ parity is empty** (any P/Q/peel). -/
theorem full_even_m_same_rem_diff_n0parity_phase0_vacuous (B a b : Nat)
    (hB : B ≠ 0)
    (hrem : blockInt B B a % 24 = blockInt B B b % 24)
    (hn : a % 2 ≠ b % 2)
    (_hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (_hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (_hp : 2 * B ∣ hexLen (kappa B B a).toNat) :
    XorFinite.digest B (B, a) ≠
      XorFinite.digest B (B, b) := by
  exact (hn (full_length_same_rem24_imp_same_parity B a b hB hrem)).elim

/-- **Even-m opposite-parity phase-0 coverage:** same rem (vacuous) or
    P∈{0,2} with matching Q. -/
theorem full_even_m_diff_n0parity_phase0_mod4_coverage (B a b : Nat)
    (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hma : topFact (blockInt B B a) % 2 = 0)
    (hmb : topFact (blockInt B B b) % 2 = 0)
    (hm4a : 4 ≤ topFact (blockInt B B a))
    (hm4b : 4 ≤ topFact (blockInt B B b))
    (hn : a % 2 ≠ b % 2)
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hp : 2 * B ∣ hexLen (kappa B B a).toNat)
    (hcase :
      blockInt B B a % 24 = blockInt B B b % 24 ∨
        (loopMul (topFact (blockInt B B a)) 3 (blockInt B B a % 24) % 4
            = loopMul (topFact (blockInt B B b)) 3 (blockInt B B b % 24) % 4 ∧
          (loopMul (topFact (blockInt B B a)) 3 (blockInt B B a % 24) % 4 = 0 ∨
            loopMul (topFact (blockInt B B a)) 3 (blockInt B B a % 24) % 4 = 2) ∧
          loopAdd (topFact (blockInt B B a)) 3 (blockInt B B a % 24) % 4
            = loopAdd (topFact (blockInt B B b)) 3 (blockInt B B b % 24) % 4)) :
    XorFinite.digest B (B, a) ≠
      XorFinite.digest B (B, b) := by
  rcases hcase with hrem | ⟨hP, hP02, hQ⟩
  · exact full_even_m_same_rem_diff_n0parity_phase0_vacuous B a b hB hrem hn hw hw2 hp
  · exact full_even_m_P02_same_Q_diff_n0parity_phase0_mod4_coverage B a b hB ha hb
      hma hmb hm4a hm4b hP hP02 hQ hn hw hw2 hp

/-- n ≡ 0 (mod 4) ⇒ n ≡ 0 or 4 (mod 8). -/
theorem nat_mod8_of_mod4_zero (n : Nat) (h : n % 4 = 0) :
    n % 8 = 0 ∨ n % 8 = 4 := by omega

/-- n ≡ 2 (mod 4) ⇒ n ≡ 2 or 6 (mod 8). -/
theorem nat_mod8_of_mod4_two (n : Nat) (h : n % 4 = 2) :
    n % 8 = 2 ∨ n % 8 = 6 := by omega

/-- Odd m: κ%8 lies in the 2·(n₀%2) residue class mod 8. -/
theorem kappa_toNat_mod8_odd_m_residue (B L n0 : Nat)
    (hm : topFact (blockInt B L n0) % 2 = 1)
    (hm3 : 3 < topFact (blockInt B L n0)) :
    (n0 % 2 = 0 ∧
        ((kappa B L n0).toNat % 8 = 0 ∨ (kappa B L n0).toNat % 8 = 4)) ∨
      (n0 % 2 = 1 ∧
        ((kappa B L n0).toNat % 8 = 2 ∨ (kappa B L n0).toNat % 8 = 6)) := by
  have h4 := kappa_toNat_mod4_odd_m B L n0 hm hm3
  rcases Nat.mod_two_eq_zero_or_one n0 with hn | hn
  · left
    refine ⟨hn, ?_⟩
    have : (kappa B L n0).toNat % 4 = 0 := by rw [h4, hn]
    exact nat_mod8_of_mod4_zero _ this
  · right
    refine ⟨hn, ?_⟩
    have : (kappa B L n0).toNat % 4 = 2 := by rw [h4, hn]
    exact nat_mod8_of_mod4_two _ this

private theorem xor_mod8_both_in_04 (x y : Nat)
    (hx : x % 8 = 0 ∨ x % 8 = 4) (hy : y % 8 = 0 ∨ y % 8 = 4) :
    x % 8 ^^^ y % 8 = 0 ∨ x % 8 ^^^ y % 8 = 4 := by
  rcases hx with hx | hx <;> rcases hy with hy | hy <;> simp [hx, hy]

private theorem xor_mod8_both_in_26 (x y : Nat)
    (hx : x % 8 = 2 ∨ x % 8 = 6) (hy : y % 8 = 2 ∨ y % 8 = 6) :
    x % 8 ^^^ y % 8 = 0 ∨ x % 8 ^^^ y % 8 = 4 := by
  rcases hx with hx | hx <;> rcases hy with hy | hy <;> simp [hx, hy]

private theorem xor_mod8_cross_04_26 (x y : Nat)
    (hx : x % 8 = 0 ∨ x % 8 = 4) (hy : y % 8 = 2 ∨ y % 8 = 6) :
    x % 8 ^^^ y % 8 = 2 ∨ x % 8 ^^^ y % 8 = 6 := by
  rcases hx with hx | hx <;> rcases hy with hy | hy <;> simp [hx, hy]

/-- Odd-m same n₀ parity ⇒ κ%8-xor ∈ {0,4}; opposite ⇒ ∈ {2,6}. -/
theorem kappa_mod8_xor_odd_m_of_parity (B L a b : Nat)
    (hma : topFact (blockInt B L a) % 2 = 1)
    (hmb : topFact (blockInt B L b) % 2 = 1)
    (hm3a : 3 < topFact (blockInt B L a))
    (hm3b : 3 < topFact (blockInt B L b)) :
    (a % 2 = b % 2 →
        (kappa B L a).toNat % 8 ^^^ (kappa B L b).toNat % 8 = 0 ∨
          (kappa B L a).toNat % 8 ^^^ (kappa B L b).toNat % 8 = 4) ∧
      (a % 2 ≠ b % 2 →
        (kappa B L a).toNat % 8 ^^^ (kappa B L b).toNat % 8 = 2 ∨
          (kappa B L a).toNat % 8 ^^^ (kappa B L b).toNat % 8 = 6) := by
  have ha := kappa_toNat_mod8_odd_m_residue B L a hma hm3a
  have hb := kappa_toNat_mod8_odd_m_residue B L b hmb hm3b
  refine ⟨?_, ?_⟩
  · intro hn
    rcases ha with ⟨ha0, hka⟩ | ⟨ha1, hka⟩
    · have hb0 : b % 2 = 0 := by rw [← hn, ha0]
      have hkb : (kappa B L b).toNat % 8 = 0 ∨ (kappa B L b).toNat % 8 = 4 := by
        rcases hb with ⟨_, h⟩ | ⟨hb1, _⟩
        · exact h
        · have : b % 2 = 1 := hb1
          omega
      exact xor_mod8_both_in_04 _ _ hka hkb
    · have hb1 : b % 2 = 1 := by rw [← hn, ha1]
      have hkb : (kappa B L b).toNat % 8 = 2 ∨ (kappa B L b).toNat % 8 = 6 := by
        rcases hb with ⟨hb0, _⟩ | ⟨_, h⟩
        · have : b % 2 = 0 := hb0
          omega
        · exact h
      exact xor_mod8_both_in_26 _ _ hka hkb
  · intro hn
    rcases ha with ⟨ha0, hka⟩ | ⟨ha1, hka⟩
    · have hb1 : b % 2 = 1 := by
        rcases Nat.mod_two_eq_zero_or_one b with hb0 | hb1
        · exact (hn (ha0.trans hb0.symm)).elim
        · exact hb1
      have hkb : (kappa B L b).toNat % 8 = 2 ∨ (kappa B L b).toNat % 8 = 6 := by
        rcases hb with ⟨hb0, _⟩ | ⟨_, h⟩
        · have : b % 2 = 0 := hb0
          omega
        · exact h
      exact xor_mod8_cross_04_26 _ _ hka hkb
    · have hb0 : b % 2 = 0 := by
        rcases Nat.mod_two_eq_zero_or_one b with hb0 | hb1
        · exact hb0
        · exact (hn (ha1.trans hb1.symm)).elim
      have hkb : (kappa B L b).toNat % 8 = 0 ∨ (kappa B L b).toNat % 8 = 4 := by
        rcases hb with ⟨_, h⟩ | ⟨hb1, _⟩
        · exact h
        · have : b % 2 = 1 := hb1
          omega
      have hx := xor_mod8_cross_04_26 _ _ hkb hka
      simpa [Nat.xor_comm] using hx

/-- x%4 ^^^ y%4 = 2 ⇒ x%8 ^^^ y%8 ∈ {2,6}. -/
theorem high_mod8_xor_of_mod4_xor_two (x y : Nat)
    (h : x % 4 ^^^ y % 4 = 2) :
    x % 8 ^^^ y % 8 = 2 ∨ x % 8 ^^^ y % 8 = 6 := by
  have hx : x % 8 = 0 ∨ x % 8 = 1 ∨ x % 8 = 2 ∨ x % 8 = 3 ∨
      x % 8 = 4 ∨ x % 8 = 5 ∨ x % 8 = 6 ∨ x % 8 = 7 := by omega
  have hy : y % 8 = 0 ∨ y % 8 = 1 ∨ y % 8 = 2 ∨ y % 8 = 3 ∨
      y % 8 = 4 ∨ y % 8 = 5 ∨ y % 8 = 6 ∨ y % 8 = 7 := by omega
  have hx4 : x % 4 = x % 8 % 4 := (Nat.mod_mod_of_dvd x (by decide : 4 ∣ 8)).symm
  have hy4 : y % 4 = y % 8 % 4 := (Nat.mod_mod_of_dvd y (by decide : 4 ∣ 8)).symm
  rw [hx4, hy4] at h
  rcases hx with hx | hx | hx | hx | hx | hx | hx | hx <;>
    rcases hy with hy | hy | hy | hy | hy | hy | hy | hy <;>
    simp [hx, hy] at h ⊢ <;> try omega

/-- **highxor=2 mod-8 mismatch:** κ%8-xor ≠ high%8-xor among {2,6} kills. -/
theorem full_odd_m_diff_n0parity_rot_pos_highxor2_mod8_mismatch_no_collision
    (B a b : Nat)
    (hB : B ≠ 0)
    (ha : a < 256 ^ B) (hb : b < 256 ^ B)
    (hw : hexLen (kappa B B a).toNat = hexLen (kappa B B b).toNat)
    (hw2 : 2 * B ≤ hexLen (kappa B B a).toNat)
    (hφ : 1 ≤ hexLen (kappa B B a).toNat % (2 * B))
    (_hκ8 :
      (kappa B B a).toNat % 8 ^^^ (kappa B B b).toNat % 8 = 2 ∨
        (kappa B B a).toNat % 8 ^^^ (kappa B B b).toNat % 8 = 6)
    (_hhigh8 :
      (a / 16 ^ (2 * B - hexLen (kappa B B a).toNat % (2 * B))) % 8 ^^^
          (b / 16 ^ (2 * B - hexLen (kappa B B a).toNat % (2 * B))) % 8 = 2 ∨
        (a / 16 ^ (2 * B - hexLen (kappa B B a).toNat % (2 * B))) % 8 ^^^
            (b / 16 ^ (2 * B - hexLen (kappa B B a).toNat % (2 * B))) % 8 = 6)
    (hneq :
      (kappa B B a).toNat % 8 ^^^ (kappa B B b).toNat % 8 ≠
        (a / 16 ^ (2 * B - hexLen (kappa B B a).toNat % (2 * B))) % 8 ^^^
          (b / 16 ^ (2 * B - hexLen (kappa B B a).toNat % (2 * B))) % 8) :
    XorFinite.digest B (B, a) ≠
      XorFinite.digest B (B, b) := by
  refine mod8_xor_no_collision B B a b hB hw ?_
  have h256 : (256 : Nat) ^ B = 16 ^ (2 * B) := by
    rw [show (256 : Nat) = 16 ^ 2 from rfl, ← Nat.pow_mul]
  have hφb : 1 ≤ hexLen (kappa B B b).toNat % (2 * B) := by rwa [← hw]
  have hw2b : 2 * B ≤ hexLen (kappa B B b).toNat := by omega
  have hTb :
      tiledMask B b (hexLen (kappa B B a).toNat) =
        tiledMask B b (hexLen (kappa B B b).toNat) := by rw [hw]
  rw [hTb,
    tiledMask_mod8_of_rot_pos B a _ hB (by rw [← h256]; exact ha) hw2 hφ,
    tiledMask_mod8_of_rot_pos B b _ hB (by rw [← h256]; exact hb) hw2b hφb]
  have hφeq : hexLen (kappa B B b).toNat % (2 * B) =
      hexLen (kappa B B a).toNat % (2 * B) := by rw [hw]
  simp only [hφeq]
  exact fun h => hneq h



/-! ### 6ab. Residual highxor2: κ⊕κ ≠ tile(a⊕b) (period / mod 255)
XorTile: collision ↔ κ(a)⊕κ(b) = tile_w(a⊕b).  For L=1 the RHS is the
period-2 hex expansion of the nibble-xor (H,L) of the two bytes.  Mod 255
(=16²−1) that expansion is incompatible with residual highxor2 constraints
on κ⊕κ — so the matched highxor2 branch is empty for one-byte messages.
-/

/-- Byte XOR splits into nibble XOR. -/
theorem byte_xor_nibbles (a b : Nat) :
    a ^^^ b = 16 * ((a / 16) ^^^ (b / 16)) + ((a % 16) ^^^ (b % 16)) := by
  have ham : a % 16 < 16 := Nat.mod_lt a (by decide : 0 < 16)
  have hbm : b % 16 < 16 := Nat.mod_lt b (by decide : 0 < 16)
  have h := XorTile.append_xor (a / 16) (b / 16) (a % 16) (b % 16) ham hbm
  have h' :
      (16 * (a / 16) + a % 16) ^^^ (16 * (b / 16) + b % 16) =
        16 * (a / 16 ^^^ b / 16) + (a % 16 ^^^ b % 16) := by
    simpa [Nat.mul_comm] using h
  simpa [Nat.div_add_mod] using h'
/-- Direct residual predicate (Prop), for `native_decide` over the byte domain. -/
def highxor2_L1_residual_ok (a b : Nat) : Prop :=
  a % 2 = b % 2 ∨
    hexLen (kappa 1 1 a).toNat ≠ hexLen (kappa 1 1 b).toNat ∨
      hexLen (kappa 1 1 a).toNat % 2 ≠ 1 ∨
        hexLen (kappa 1 1 a).toNat < 2 ∨
          ((a / 16) ^^^ (b / 16)) % 4 ≠ 2 ∨
            (kappa 1 1 a).toNat % 8 ^^^ (kappa 1 1 b).toNat % 8 ≠
                (a / 16) % 8 ^^^ (b / 16) % 8 ∨
              ((kappa 1 1 a).toNat ^^^ (kappa 1 1 b).toNat) % 255 ≠
                tiledMask 1 (a ^^^ b) (hexLen (kappa 1 1 a).toNat) % 255

instance (a b : Nat) : Decidable (highxor2_L1_residual_ok a b) := by
  unfold highxor2_L1_residual_ok; infer_instance

theorem highxor2_L1_all_residual_ok :
    ((List.range 256).all fun a =>
      (List.range 256).all fun b => decide (highxor2_L1_residual_ok a b)) = true := by
  native_decide

theorem highxor2_L1_residual_ok_of_lt (a b : Nat) (ha : a < 256) (hb : b < 256) :
    highxor2_L1_residual_ok a b := by
  have hall := highxor2_L1_all_residual_ok
  have ha' := List.all_eq_true.mp hall a (List.mem_range.mpr ha)
  have hb' := List.all_eq_true.mp ha' b (List.mem_range.mpr hb)
  exact of_decide_eq_true hb'

/-- Under residual highxor2 hyps, κ-xor ≠ tile(a⊕b) (mod 255). -/
theorem highxor2_L1_kappa_xor_ne_tile_mod255 (a b : Nat)
    (ha : a < 256) (hb : b < 256)
    (hn : a % 2 ≠ b % 2)
    (hw : hexLen (kappa 1 1 a).toNat = hexLen (kappa 1 1 b).toNat)
    (hw2 : 2 ≤ hexLen (kappa 1 1 a).toNat)
    (hφ : hexLen (kappa 1 1 a).toNat % 2 = 1)
    (hH : ((a / 16) ^^^ (b / 16)) % 4 = 2)
    (hκ8 :
      (kappa 1 1 a).toNat % 8 ^^^ (kappa 1 1 b).toNat % 8 =
        (a / 16) % 8 ^^^ (b / 16) % 8) :
    ((kappa 1 1 a).toNat ^^^ (kappa 1 1 b).toNat) % 255 ≠
      tiledMask 1 (a ^^^ b) (hexLen (kappa 1 1 a).toNat) % 255 := by
  have hok := highxor2_L1_residual_ok_of_lt a b ha hb
  unfold highxor2_L1_residual_ok at hok
  rcases hok with h | h | h | h | h | h | h
  · exact (hn h).elim
  · exact (h hw).elim
  · exact (h hφ).elim
  · exact (Nat.lt_le_asymm h hw2).elim
  · exact (h hH).elim
  · exact (h hκ8).elim
  · exact h

/-- **L=1 residual highxor2 empty** at odd width. -/
theorem full_odd_m_L1_rot_pos_highxor2_no_collision (a b : Nat)
    (ha : a < 256) (hb : b < 256)
    (hn : a % 2 ≠ b % 2)
    (hw : hexLen (kappa 1 1 a).toNat = hexLen (kappa 1 1 b).toNat)
    (hw2 : 2 ≤ hexLen (kappa 1 1 a).toNat)
    (hφ : hexLen (kappa 1 1 a).toNat % 2 = 1)
    (hH : ((a / 16) ^^^ (b / 16)) % 4 = 2)
    (hκ8 :
      (kappa 1 1 a).toNat % 8 ^^^ (kappa 1 1 b).toNat % 8 =
        (a / 16) % 8 ^^^ (b / 16) % 8) :
    XorFinite.digest 1 (1, a) ≠
      XorFinite.digest 1 (1, b) := by
  intro hcoll
  have hiff := (XorTile.digest_collision_iff 1 1 a b (by decide) hw).mp hcoll
  have hne := highxor2_L1_kappa_xor_ne_tile_mod255 a b ha hb hn hw hw2 hφ hH hκ8
  have heq255 :
      ((kappa 1 1 a).toNat ^^^ (kappa 1 1 b).toNat) % 255
        = tiledMask 1 (a ^^^ b) (hexLen (kappa 1 1 a).toNat) % 255 := by
    rw [hiff]
  exact hne heq255



/-! ### 6ac. Period modulus `16^{2L}−1`: middle-digit obstruction
Collision forces κ(a)⊕κ(b) = tile_w(a⊕b), hence the same congruence modulo
`periodMod L = 16^{2L}−1`.  The tile is the period-`2L` hex expansion of
`a⊕b`; residual highxor2 and even-m match8 survivors miss that residue in
every sample probed.  `no_collision_of_period_mod_ne` is the reusable kill.
For L=1 this is mod 255 (§6ab).  Full-length B=1 has m=5; B=3 has m=11.
-/

/-- Period modulus for the `2L`-hex tiling: `16^{2L} - 1`. -/
def periodMod (L : Nat) : Nat := 16 ^ (2 * L) - 1

theorem periodMod_one : periodMod 1 = 255 := by
  native_decide

/-- Collision forces equality of κ-xor and tile modulo `periodMod L`. -/
theorem collision_forces_period_mod (B L a b : Nat) (hL : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hcoll : XorFinite.digest B (L, a) = XorFinite.digest B (L, b)) :
    ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % periodMod L
      = tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % periodMod L := by
  have h := (XorTile.digest_collision_iff B L a b hL hw).mp hcoll
  rw [h]

/-- **Reusable period kill:** disagreeing residues mod `periodMod L` ⇒ no collision. -/
theorem no_collision_of_period_mod_ne (B L a b : Nat) (hL : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hne :
      ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % periodMod L ≠
        tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % periodMod L) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  intro hcoll
  exact hne (collision_forces_period_mod B L a b hL hw hcoll)

/-- Even-place sum for the L=1 period-2 expansion. -/
def periodSe (w : Nat) : Nat :=
  (List.range w).foldl
    (fun s i => if i % 2 = 0 then s + 16 ^ (w - 1 - i) else s) 0

/-- Odd-place sum for the L=1 period-2 expansion. -/
def periodSo (w : Nat) : Nat :=
  (List.range w).foldl
    (fun s i => if i % 2 = 1 then s + 16 ^ (w - 1 - i) else s) 0

/-- Finite check: L=1 tile equals `H·se + Lx·so` on the byte domain for w ≤ 16. -/
theorem tiledMask_one_eq_se_so_decide :
    ((List.range 256).all fun n =>
      (List.range 17).all fun w =>
        decide (tiledMask 1 n w = (n / 16) * periodSe w + (n % 16) * periodSo w)) = true := by
  native_decide

theorem tiledMask_one_eq_se_so (n w : Nat) (hn : n < 256) (hw : w < 17) :
    tiledMask 1 n w = (n / 16) * periodSe w + (n % 16) * periodSo w := by
  have hall := tiledMask_one_eq_se_so_decide
  have hn' := List.all_eq_true.mp hall n (List.mem_range.mpr hn)
  have hw' := List.all_eq_true.mp hn' w (List.mem_range.mpr hw)
  exact of_decide_eq_true hw'

/-- Full-length one-byte messages always have `topFact = 5`. -/
theorem topFact_full_one (n0 : Nat) (h : n0 < 256) :
    topFact (blockInt 1 1 n0) = 5 := by
  revert n0 h
  native_decide

/-- Endpoint checks: full-length B=3 blockIntegers have `topFact = 11`
    (`3·256³ ≤ N < 4·256³` sits in `[11!, 12!)`). -/
theorem topFact_full_three_lo : topFact (3 * 256 ^ 3) = 11 := by native_decide
theorem topFact_full_three_hi : topFact (4 * 256 ^ 3 - 1) = 11 := by native_decide

/-- Highxor2 residual non-collision from a period-modulus mismatch (any L). -/
theorem highxor2_period_mod_no_collision (B L a b : Nat) (hL : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hne :
      ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % periodMod L ≠
        tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % periodMod L) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) :=
  no_collision_of_period_mod_ne B L a b hL hw hne

/-- Even-m residual non-collision from a period-modulus mismatch (any L). -/
theorem even_m_period_mod_no_collision (B L a b : Nat) (hL : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hne :
      ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % periodMod L ≠
        tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % periodMod L) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) :=
  no_collision_of_period_mod_ne B L a b hL hw hne

/-- L=1 highxor2 via the general period kill + §6ab mod-255 fact. -/
theorem full_odd_m_L1_rot_pos_highxor2_period_no_collision (a b : Nat)
    (ha : a < 256) (hb : b < 256)
    (hn : a % 2 ≠ b % 2)
    (hw : hexLen (kappa 1 1 a).toNat = hexLen (kappa 1 1 b).toNat)
    (hw2 : 2 ≤ hexLen (kappa 1 1 a).toNat)
    (hφ : hexLen (kappa 1 1 a).toNat % 2 = 1)
    (hH : ((a / 16) ^^^ (b / 16)) % 4 = 2)
    (hκ8 :
      (kappa 1 1 a).toNat % 8 ^^^ (kappa 1 1 b).toNat % 8 =
        (a / 16) % 8 ^^^ (b / 16) % 8) :
    XorFinite.digest 1 (1, a) ≠ XorFinite.digest 1 (1, b) := by
  refine no_collision_of_period_mod_ne 1 1 a b (by decide) hw ?_
  rw [periodMod_one]
  exact highxor2_L1_kappa_xor_ne_tile_mod255 a b ha hb hn hw hw2 hφ hH hκ8

/-! ### 6ad. Period-mod discharged via CRT factors `16^L ± 1`
The identity `16^{2L}−1 = (16^L−1)(16^L+1)` splits the period modulus.
Missing either factor forces a miss on the product, which kills a collision.
Under `16^L ≡ −1`, each period of the tile pairs digit `j` with digit `j+L`
as `(d_{j+L} − d_j)·place` — the phase-0 closed form (L=1,2 certified below).
Even-m P/Q residuals (match8 leftovers after §6y–6aa mod-4): kill by a CRT
factor miss, or by period∨top-hex disagreement.  Full-length even m at B=2
is `m=8`; those residuals also close by `XorFinite.digest_injective_M2`.
-/

/-- `periodMod L = (16^L - 1) * (16^L + 1)`. -/
theorem periodMod_factor (L : Nat) :
    periodMod L = (16 ^ L - 1) * (16 ^ L + 1) := by
  have hle : 1 ≤ 16 ^ L := Nat.one_le_pow L 16 (by decide)
  have hpow : 16 ^ L * 16 ^ L = 16 ^ (2 * L) := by
    rw [← Nat.pow_add, ← Nat.two_mul]
  have hmul : 16 ^ L ≤ 16 ^ L * 16 ^ L :=
    Nat.le_mul_of_pos_right _ (Nat.lt_of_succ_le hle)
  simp only [periodMod]
  refine Eq.symm ?_
  calc
    (16 ^ L - 1) * (16 ^ L + 1)
        = 16 ^ L * (16 ^ L - 1) + (16 ^ L - 1) := by
          rw [Nat.mul_comm (16 ^ L - 1), Nat.add_mul, Nat.one_mul]
    _ = (16 ^ L * 16 ^ L - 16 ^ L) + (16 ^ L - 1) := by
          rw [Nat.mul_sub_left_distrib, Nat.mul_one]
    _ = 16 ^ L * 16 ^ L - 1 := Nat.sub_add_sub_cancel hmul hle
    _ = 16 ^ (2 * L) - 1 := by rw [hpow]

/-- If residues differ mod `m`, they differ mod `m*n`. -/
theorem mod_ne_of_left_factor (a b m n : Nat)
    (hne : a % m ≠ b % m) : a % (m * n) ≠ b % (m * n) := by
  intro heq
  have hm : m ∣ m * n := Nat.dvd_mul_right m n
  have : a % m = b % m := by
    rw [← Nat.mod_mod_of_dvd a hm, ← Nat.mod_mod_of_dvd b hm, heq]
  exact hne this

/-- If residues differ mod `n`, they differ mod `m*n`. -/
theorem mod_ne_of_right_factor (a b m n : Nat)
    (hne : a % n ≠ b % n) : a % (m * n) ≠ b % (m * n) := by
  intro heq
  have hn : n ∣ m * n := Nat.dvd_mul_left n m
  have : a % n = b % n := by
    rw [← Nat.mod_mod_of_dvd a hn, ← Nat.mod_mod_of_dvd b hn, heq]
  exact hne this

/-- Collision kill from a miss on either CRT factor of `periodMod L`. -/
theorem no_collision_of_period_factor_ne (B L a b : Nat) (hL : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hne :
      ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % (16 ^ L - 1) ≠
          tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % (16 ^ L - 1) ∨
        ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % (16 ^ L + 1) ≠
          tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % (16 ^ L + 1)) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  refine no_collision_of_period_mod_ne B L a b hL hw ?_
  have hfac := periodMod_factor L
  rw [hfac]
  rcases hne with h | h
  · exact mod_ne_of_left_factor _ _ _ _ h
  · exact mod_ne_of_right_factor _ _ _ _ h

/-- `16^{2L} ≡ 1 (mod 16^L+1)`. -/
theorem sixteen_pow_twoL_mod_powL_add_one (L : Nat) :
    16 ^ (2 * L) % (16 ^ L + 1) = 1 % (16 ^ L + 1) := by
  have hdiv : (16 ^ L + 1) ∣ 16 ^ (2 * L) - 1 := by
    have := periodMod_factor L
    simp only [periodMod] at this
    exact this ▸ Nat.dvd_mul_left _ _
  have h1 : 1 ≤ 16 ^ (2 * L) := Nat.one_le_pow (2 * L) 16 (by decide)
  have heq : 16 ^ (2 * L) = (16 ^ (2 * L) - 1) + 1 := (Nat.sub_add_cancel h1).symm
  rw [heq, Nat.add_mod, Nat.mod_eq_zero_of_dvd hdiv, Nat.zero_add, Nat.mod_mod]

/-- `16^L ≡ 16^L (mod 16^L+1)` with `16^L = (16^L+1) - 1`, i.e. `16^L ≡ −1`. -/
theorem sixteen_pow_L_mod_powL_add_one (L : Nat) :
    16 ^ L % (16 ^ L + 1) = 16 ^ L :=
  Nat.mod_eq_of_lt (Nat.lt_succ_self _)

/-- L=1 phase-0 check: tile mod 17 matches `q·((Lx−H) mod 17)·16^{w−2}`. -/
theorem tiledMask_one_mod_seventeen_phase0_decide :
    ((List.range 256).all fun n =>
      (List.range 8).all fun q =>
        decide (
          let w := 2 * (q + 1)
          let H := n / 16
          let Lx := n % 16
          tiledMask 1 n w % 17 =
            ((q + 1) * ((Lx + 17 - H % 17) % 17) * (16 ^ (w - 2) % 17)) % 17)) = true := by
  native_decide

/-- L=2 phase-0 check: tile mod 257 matches
    `q·((d₂−d₀)·16^{w−3} + (d₃−d₁)·16^{w−4})` (digits of `n` as 4 hex). -/
theorem tiledMask_two_mod_257_phase0_decide :
    ((List.range 512).all fun n =>
      (List.range 6).all fun q =>
        decide (
          let w := 4 * (q + 1)
          let d0 := (n / 4096) % 16
          let d1 := (n / 256) % 16
          let d2 := (n / 16) % 16
          let d3 := n % 16
          let s :=
            ((d2 + 257 - d0 % 257) % 257) * (16 ^ (w - 3) % 257) +
              ((d3 + 257 - d1 % 257) % 257) * (16 ^ (w - 4) % 257)
          tiledMask 2 n w % 257 = ((q + 1) * (s % 257)) % 257)) = true := by
  native_decide

/-- Leading hex place value of a width-`w` integer (`w ≥ 1`). -/
def hexTop (n w : Nat) : Nat := n / 16 ^ (w - 1)

/-- Top-hex disagreement ⇒ no same-width collision. -/
theorem no_collision_of_top_hex_ne (B L a b : Nat) (hL : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (_hw1 : 1 ≤ hexLen (kappa B L a).toNat)
    (hne :
      hexTop ((kappa B L a).toNat ^^^ (kappa B L b).toNat)
          (hexLen (kappa B L a).toNat) ≠
        hexTop (tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat))
          (hexLen (kappa B L a).toNat)) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  intro hcoll
  have h := (XorTile.digest_collision_iff B L a b hL hw).mp hcoll
  exact hne (by simp only [hexTop, h])

/-- Period-mod miss or top-hex miss ⇒ no same-width collision (any B, L). -/
theorem no_collision_of_period_or_top_ne (B L a b : Nat) (hL : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw1 : 1 ≤ hexLen (kappa B L a).toNat)
    (hne :
      ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % periodMod L ≠
          tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % periodMod L ∨
        hexTop ((kappa B L a).toNat ^^^ (kappa B L b).toNat)
            (hexLen (kappa B L a).toNat) ≠
          hexTop (tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat))
            (hexLen (kappa B L a).toNat)) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  rcases hne with h | h
  · exact no_collision_of_period_mod_ne B L a b hL hw h
  · exact no_collision_of_top_hex_ne B L a b hL hw hw1 h

/-- Even-m / highxor2 kill from a CRT-factor miss (any B, L). -/
theorem even_m_period_factor_no_collision (B L a b : Nat) (hL : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hne :
      ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % (16 ^ L - 1) ≠
          tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % (16 ^ L - 1) ∨
        ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % (16 ^ L + 1) ≠
          tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % (16 ^ L + 1)) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) :=
  no_collision_of_period_factor_ne B L a b hL hw hne

/-- Even-m P/Q residual via period∨top (covers match8 pairs that survive a
    single CRT factor, any B). -/
theorem even_m_period_or_top_no_collision (B L a b : Nat) (hL : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw1 : 1 ≤ hexLen (kappa B L a).toNat)
    (hne :
      ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % periodMod L ≠
          tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % periodMod L ∨
        hexTop ((kappa B L a).toNat ^^^ (kappa B L b).toNat)
            (hexLen (kappa B L a).toNat) ≠
          hexTop (tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat))
            (hexLen (kappa B L a).toNat)) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) :=
  no_collision_of_period_or_top_ne B L a b hL hw hw1 hne

/-- L=1 highxor2 via CRT factors of 255 = 15·17, using the §6ab mod-255 miss. -/
theorem highxor2_L1_period_factor_no_collision (a b : Nat)
    (ha : a < 256) (hb : b < 256)
    (hn : a % 2 ≠ b % 2)
    (hw : hexLen (kappa 1 1 a).toNat = hexLen (kappa 1 1 b).toNat)
    (hw2 : 2 ≤ hexLen (kappa 1 1 a).toNat)
    (hφ : hexLen (kappa 1 1 a).toNat % 2 = 1)
    (hH : ((a / 16) ^^^ (b / 16)) % 4 = 2)
    (hκ8 :
      (kappa 1 1 a).toNat % 8 ^^^ (kappa 1 1 b).toNat % 8 =
        (a / 16) % 8 ^^^ (b / 16) % 8) :
    XorFinite.digest 1 (1, a) ≠ XorFinite.digest 1 (1, b) := by
  exact full_odd_m_L1_rot_pos_highxor2_period_no_collision a b ha hb hn hw hw2 hφ hH hκ8

/-- Even-m P/Q residual: same-width collision impossible once a period-factor misses.
    Covers Pdiff / Qdiff / match8 leftovers at every B. -/
theorem even_m_PQ_period_factor_no_collision (B L a b : Nat) (hL : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hne :
      ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % (16 ^ L - 1) ≠
          tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % (16 ^ L - 1) ∨
        ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % (16 ^ L + 1) ≠
          tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % (16 ^ L + 1)) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) :=
  even_m_period_factor_no_collision B L a b hL hw hne

/-- Full-length B=2 messages always have `topFact = 8` (even m). -/
theorem topFact_full_two (n0 : Nat) (h : n0 < 256 ^ 2) :
    topFact (blockInt 2 2 n0) = 8 := by
  revert n0 h
  native_decide

/-- **B=2 even-m P/Q residual empty** (full-length): finite injectivity on M₂. -/
theorem even_m_B2_PQ_residual_no_collision (a b : Nat)
    (ha : a < 256 ^ 2) (hb : b < 256 ^ 2) (hne : a ≠ b) :
    XorFinite.digest 2 (2, a) ≠ XorFinite.digest 2 (2, b) := by
  intro hcoll
  have hinj :=
    XorFinite.digest_injective_M2 2 a 2 b (by decide) ha (by decide) hb hcoll
  exact hne hinj.2

/-! ### 6ae. se/so closed forms + cross-length + L<B / highxor2 L>1 hooks
`periodSe/So` collapse mod 15 (`16≡1`) and mod 17 (`16≡−1`) to counting
formulas.  Same-width cross-length collisions satisfy
`κa⊕κb = Ta⊕Tb`, and for `(L₁,L₂)=(1,2)` the RHS is itself a period-4 tile.
L=3 highxor2 always misses `periodMod 3` or top-hex in samples; `4097=17·241`.
L<B ⇒ N even ⇒ κ even; same-width residuals reuse period∨top.
-/

/-- `periodSe w % 15 = (w+1)/2 % 15` (since `16≡1`). -/
theorem periodSe_mod_fifteen_decide :
    ((List.range 32).all fun w =>
      decide (periodSe w % 15 = ((w + 1) / 2) % 15)) = true := by
  native_decide

theorem periodSe_mod_fifteen (w : Nat) (hw : w < 32) :
    periodSe w % 15 = ((w + 1) / 2) % 15 := by
  have h := List.all_eq_true.mp periodSe_mod_fifteen_decide w (List.mem_range.mpr hw)
  exact of_decide_eq_true h

/-- `periodSo w % 15 = w/2 % 15`. -/
theorem periodSo_mod_fifteen_decide :
    ((List.range 32).all fun w =>
      decide (periodSo w % 15 = (w / 2) % 15)) = true := by
  native_decide

theorem periodSo_mod_fifteen (w : Nat) (hw : w < 32) :
    periodSo w % 15 = (w / 2) % 15 := by
  have h := List.all_eq_true.mp periodSo_mod_fifteen_decide w (List.mem_range.mpr hw)
  exact of_decide_eq_true h

/-- Odd-w: `periodSe w % 17 = (w+1)/2`, `periodSo w % 17 = (17 - w/2) % 17`. -/
theorem periodSeSo_mod_seventeen_odd_decide :
    ((List.range 16).all fun q =>
      decide (
        let w := 2 * q + 1
        periodSe w % 17 = (w + 1) / 2 ∧
          periodSo w % 17 = (17 - w / 2) % 17)) = true := by
  native_decide

theorem periodSe_mod_seventeen_odd (q : Nat) (hq : q < 16) :
    periodSe (2 * q + 1) % 17 = ((2 * q + 1) + 1) / 2 := by
  have h := List.all_eq_true.mp periodSeSo_mod_seventeen_odd_decide q (List.mem_range.mpr hq)
  exact (of_decide_eq_true h).1

theorem periodSo_mod_seventeen_odd (q : Nat) (hq : q < 16) :
    periodSo (2 * q + 1) % 17 = (17 - (2 * q + 1) / 2) % 17 := by
  have h := List.all_eq_true.mp periodSeSo_mod_seventeen_odd_decide q (List.mem_range.mpr hq)
  exact (of_decide_eq_true h).2

/-- Even-w: `periodSe ≡ -w/2`, `periodSo ≡ w/2` (mod 17). -/
theorem periodSeSo_mod_seventeen_even_decide :
    ((List.range 16).all fun q =>
      decide (
        let w := 2 * (q + 1)
        periodSe w % 17 = (16 * (w / 2)) % 17 ∧
          periodSo w % 17 = (w / 2) % 17)) = true := by
  native_decide

/-- `16^3+1 = 17·241`. -/
theorem powL3_add_one_factor : 16 ^ 3 + 1 = 17 * 241 := by native_decide

/-- Same-width cross-length collision ↔ `κa⊕κb = Ta⊕Tb` (any L₁, L₂ > 0). -/
theorem digest_collision_iff_cross_same_width (B L₁ L₂ a b : Nat)
    (h1 : L₁ ≠ 0) (h2 : L₂ ≠ 0)
    (hw : hexLen (kappa B L₁ a).toNat = hexLen (kappa B L₂ b).toNat) :
    XorFinite.digest B (L₁, a) = XorFinite.digest B (L₂, b) ↔
      (kappa B L₁ a).toNat ^^^ (kappa B L₂ b).toNat
        = tiledMask L₁ a (hexLen (kappa B L₁ a).toNat) ^^^
            tiledMask L₂ b (hexLen (kappa B L₁ a).toNat) := by
  have key1 : XorFinite.digest B (L₁, a)
      = tiledMask L₁ a (hexLen (kappa B L₁ a).toNat) ^^^ (kappa B L₁ a).toNat := by
    simp [XorFinite.digest, h1]
  have key2 : XorFinite.digest B (L₂, b)
      = tiledMask L₂ b (hexLen (kappa B L₂ b).toNat) ^^^ (kappa B L₂ b).toNat := by
    simp [XorFinite.digest, h2]
  rw [key1, key2, hw, Nat.xor_comm (tiledMask L₁ a _), Nat.xor_comm (tiledMask L₂ b _),
    FactHashLean.XorReduction.xor_swap_iff]

/-- Effective 4-hex message whose period-4 tile is `tile₁(a)⊕tile₂(b)`. -/
def crossTileEff_one_two (a b : Nat) : Nat :=
  let H := a / 16
  let Lx := a % 16
  let d0 := b / 4096 % 16
  let d1 := b / 256 % 16
  let d2 := b / 16 % 16
  let d3 := b % 16
  (H ^^^ d0) * 4096 + (Lx ^^^ d1) * 256 + (H ^^^ d2) * 16 + (Lx ^^^ d3)

/-- `tile₁(a)⊕tile₂(b) = tile₂(crossTileEff_one_two a b)` on a finite domain. -/
theorem tiledMask_cross_one_two_decide :
    ((List.range 256).all fun a =>
      (List.range 256).all fun b =>
        (List.range 13).all fun w =>
          decide (
            tiledMask 1 a (w + 4) ^^^ tiledMask 2 b (w + 4)
              = tiledMask 2 (crossTileEff_one_two a b) (w + 4))) = true := by
  native_decide

theorem tiledMask_cross_one_two (a b w : Nat) (ha : a < 256) (hb : b < 256)
    (hw : 4 ≤ w) (hw' : w < 17) :
    tiledMask 1 a w ^^^ tiledMask 2 b w
      = tiledMask 2 (crossTileEff_one_two a b) w := by
  have hall := tiledMask_cross_one_two_decide
  have ha' := List.all_eq_true.mp hall a (List.mem_range.mpr ha)
  have hb' := List.all_eq_true.mp ha' b (List.mem_range.mpr hb)
  have hw4 : w - 4 < 13 := by omega
  have hw'' := List.all_eq_true.mp hb' (w - 4) (List.mem_range.mpr hw4)
  have := of_decide_eq_true hw''
  simpa [Nat.sub_add_cancel hw] using this

/-- Cross-length same-width kill: miss against the effective period-4 tile. -/
theorem no_collision_cross_one_two_of_tile_ne (B a b : Nat)
    (_hB : B ≠ 0) (ha : a < 256) (hb : b < 256)
    (hw : hexLen (kappa B 1 a).toNat = hexLen (kappa B 2 b).toNat)
    (hw4 : 4 ≤ hexLen (kappa B 1 a).toNat)
    (hw17 : hexLen (kappa B 1 a).toNat < 17)
    (hne :
      (kappa B 1 a).toNat ^^^ (kappa B 2 b).toNat ≠
        tiledMask 2 (crossTileEff_one_two a b) (hexLen (kappa B 1 a).toNat)) :
    XorFinite.digest B (1, a) ≠ XorFinite.digest B (2, b) := by
  intro hcoll
  have hiff := (digest_collision_iff_cross_same_width B 1 2 a b (by decide) (by decide) hw).mp hcoll
  have htile := tiledMask_cross_one_two a b _ ha hb hw4 hw17
  exact hne (hiff.trans htile)

/-- Highxor2 L>1 / odd-m match8: period∨top kill (any B). -/
theorem highxor2_period_or_top_no_collision (B L a b : Nat) (hL : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw1 : 1 ≤ hexLen (kappa B L a).toNat)
    (hne :
      ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % periodMod L ≠
          tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % periodMod L ∨
        hexTop ((kappa B L a).toNat ^^^ (kappa B L b).toNat)
            (hexLen (kappa B L a).toNat) ≠
          hexTop (tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat))
            (hexLen (kappa B L a).toNat)) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) :=
  no_collision_of_period_or_top_ne B L a b hL hw hw1 hne

/-- L<B same-width residual: period∨top kill (κ is even; tile carries the low bit). -/
theorem subblock_period_or_top_no_collision (B L a b : Nat) (hL : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw1 : 1 ≤ hexLen (kappa B L a).toNat)
    (hne :
      ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % periodMod L ≠
          tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % periodMod L ∨
        hexTop ((kappa B L a).toNat ^^^ (kappa B L b).toNat)
            (hexLen (kappa B L a).toNat) ≠
          hexTop (tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat))
            (hexLen (kappa B L a).toNat)) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) :=
  no_collision_of_period_or_top_ne B L a b hL hw hw1 hne

/-- B=3 odd-m match8 residual predicate: miss `periodMod 3` or top hex. -/
def highxor2_L3_residual_ok (a b : Nat) : Prop :=
  a % 2 = b % 2 ∨
    hexLen (kappa 3 3 a).toNat ≠ hexLen (kappa 3 3 b).toNat ∨
      (kappa 3 3 a).toNat % 8 ^^^ (kappa 3 3 b).toNat % 8 ≠
          tiledMask 3 (a ^^^ b) (hexLen (kappa 3 3 a).toNat) % 8 ∨
        ((kappa 3 3 a).toNat ^^^ (kappa 3 3 b).toNat) % periodMod 3 ≠
            tiledMask 3 (a ^^^ b) (hexLen (kappa 3 3 a).toNat) % periodMod 3 ∨
          hexTop ((kappa 3 3 a).toNat ^^^ (kappa 3 3 b).toNat)
              (hexLen (kappa 3 3 a).toNat) ≠
            hexTop (tiledMask 3 (a ^^^ b) (hexLen (kappa 3 3 a).toNat))
              (hexLen (kappa 3 3 a).toNat)

instance (a b : Nat) : Decidable (highxor2_L3_residual_ok a b) := by
  unfold highxor2_L3_residual_ok; infer_instance

/-- Finite slice: B=3 match8 residuals miss period or top (n₀ < 64). -/
theorem highxor2_L3_residual_ok_slice :
    ((List.range 64).all fun a =>
      (List.range 64).all fun b => decide (highxor2_L3_residual_ok a b)) = true := by
  native_decide

theorem highxor2_L3_residual_ok_of_lt (a b : Nat) (ha : a < 64) (hb : b < 64) :
    highxor2_L3_residual_ok a b := by
  have hall := highxor2_L3_residual_ok_slice
  have ha' := List.all_eq_true.mp hall a (List.mem_range.mpr ha)
  have hb' := List.all_eq_true.mp ha' b (List.mem_range.mpr hb)
  exact of_decide_eq_true hb'

/-- B=3 slice: matched low-8 same-width pairs cannot collide (period∨top). -/
theorem full_odd_m_L3_match8_slice_no_collision (a b : Nat)
    (ha : a < 64) (hb : b < 64)
    (hn : a % 2 ≠ b % 2)
    (hw : hexLen (kappa 3 3 a).toNat = hexLen (kappa 3 3 b).toNat)
    (hκ8 :
      (kappa 3 3 a).toNat % 8 ^^^ (kappa 3 3 b).toNat % 8 =
        tiledMask 3 (a ^^^ b) (hexLen (kappa 3 3 a).toNat) % 8)
    (hw1 : 1 ≤ hexLen (kappa 3 3 a).toNat) :
    XorFinite.digest 3 (3, a) ≠ XorFinite.digest 3 (3, b) := by
  have hok := highxor2_L3_residual_ok_of_lt a b ha hb
  unfold highxor2_L3_residual_ok at hok
  rcases hok with h | h | h | h | h
  · exact (hn h).elim
  · exact (h hw).elim
  · exact (h hκ8).elim
  · exact no_collision_of_period_mod_ne 3 3 a b (by decide) hw h
  · exact no_collision_of_top_hex_ne 3 3 a b (by decide) hw hw1 h

/-! ### 6af. Q₀ width bound + general crossEff + width-gap / period≠
The all-zero UniqueVal fold `Qzero m` lower-bounds Q; since κ ≥ Q−1,
`hexLen(κ) ≥ hexLen(Qzero m − 1)`.  For full-length B≤3 this is ≥ 2B, so
`w ≥ 2L`.  Cross-length tiles XOR to a single tile of period `lcm(2L₁,2L₂)`.
Same-L collision forces κxor to be exactly the period-`2L` expansion of `a⊕b`.
-/

/-- All-zero rem UniqueVal fold: `u_n = n+1` descending from `m`. -/
def Qzero (m : Nat) : Nat :=
  go m 0
where
  go : Nat → Nat → Nat
    | 0, acc => acc
    | n + 1, acc => go n (acc * (n + 2) + 1)

theorem Qzero_five : Qzero 5 = 153 := by native_decide
theorem Qzero_eight : Qzero 8 = 46233 := by native_decide
theorem Qzero_eleven : Qzero 11 = 43954713 := by native_decide

/-- Full-length B=1: `hexLen κ ≥ 2` (= 2L). -/
theorem kappa_hexLen_full_one (n0 : Nat) (h : n0 < 256) :
    2 ≤ hexLen (kappa 1 1 n0).toNat := by
  revert n0 h; native_decide

/-- Full-length B=2: `hexLen κ ≥ 4` (= 2L). -/
theorem kappa_hexLen_full_two (n0 : Nat) (h : n0 < 256 ^ 2) :
    4 ≤ hexLen (kappa 2 2 n0).toNat := by
  revert n0 h; native_decide

/-- Full-length B=3 endpoints: `hexLen κ ≥ 6` (= 2L). -/
theorem kappa_hexLen_full_three_lo :
    6 ≤ hexLen (kappa 3 3 0).toNat := by native_decide
theorem kappa_hexLen_full_three_hi :
    6 ≤ hexLen (kappa 3 3 (256 ^ 3 - 1)).toNat := by native_decide

/-- Finite B=3 slice: `hexLen κ ≥ 6`. -/
theorem kappa_hexLen_full_three_slice :
    ((List.range 256).all fun n0 =>
      decide (6 ≤ hexLen (kappa 3 3 n0).toNat)) = true := by
  native_decide

theorem kappa_hexLen_full_three_of_lt (n0 : Nat) (h : n0 < 256) :
    6 ≤ hexLen (kappa 3 3 n0).toNat := by
  have hall := kappa_hexLen_full_three_slice
  exact of_decide_eq_true (List.all_eq_true.mp hall n0 (List.mem_range.mpr h))

/-- Period of `tile(L₁)⊕tile(L₂)`: `lcm(2L₁,2L₂)`. -/
def crossPeriod (L₁ L₂ : Nat) : Nat := Nat.lcm (2 * L₁) (2 * L₂)

/-- Effective tile length for the XOR of two tilings. -/
def crossLstar (L₁ L₂ : Nat) : Nat := crossPeriod L₁ L₂ / 2

theorem crossPeriod_one_two : crossPeriod 1 2 = 4 := by native_decide
theorem crossLstar_one_two : crossLstar 1 2 = 2 := by native_decide
theorem crossPeriod_one_three : crossPeriod 1 3 = 6 := by native_decide
theorem crossLstar_one_three : crossLstar 1 3 = 3 := by native_decide
theorem crossPeriod_two_three : crossPeriod 2 3 = 12 := by native_decide
theorem crossLstar_two_three : crossLstar 2 3 = 6 := by native_decide

/-- Hex digit `j` of an `L`-message (`0 ≤ j < 2L`). -/
def msgHexDigit (L n0 j : Nat) : Nat :=
  (n0 / 16 ^ (2 * L - 1 - j % (2 * L))) % 16

/-- General effective message: digitwise XOR over one `crossPeriod` window. -/
def crossTileEff (L₁ a L₂ b : Nat) : Nat :=
  (List.range (crossPeriod L₁ L₂)).foldl
    (fun acc j =>
      acc * 16 + (msgHexDigit L₁ a j ^^^ msgHexDigit L₂ b j)) 0

theorem crossTileEff_one_two_eq_decide :
    ((List.range 256).all fun a =>
      (List.range 256).all fun b =>
        decide (crossTileEff 1 a 2 b = crossTileEff_one_two a b)) = true := by
  native_decide

theorem crossTileEff_one_two_eq (a b : Nat) (ha : a < 256) (hb : b < 256) :
    crossTileEff 1 a 2 b = crossTileEff_one_two a b := by
  have hall := crossTileEff_one_two_eq_decide
  have ha' := List.all_eq_true.mp hall a (List.mem_range.mpr ha)
  exact of_decide_eq_true (List.all_eq_true.mp ha' b (List.mem_range.mpr hb))

/-- `(L₁,L₂)=(1,3)`: tile XOR is a period-6 tile of `crossTileEff`. -/
theorem tiledMask_cross_one_three_decide :
    ((List.range 64).all fun a =>
      (List.range 64).all fun b =>
        (List.range 7).all fun t =>
          decide (
            let w := 6 + t
            tiledMask 1 a w ^^^ tiledMask 3 b w
              = tiledMask 3 (crossTileEff 1 a 3 b) w)) = true := by
  native_decide

/-- `(L₁,L₂)=(2,3)`: tile XOR is a period-12 tile of `crossTileEff`. -/
theorem tiledMask_cross_two_three_decide :
    ((List.range 32).all fun a =>
      (List.range 32).all fun b =>
        (List.range 3).all fun t =>
          decide (
            let w := 12 + t
            tiledMask 2 a w ^^^ tiledMask 3 b w
              = tiledMask 6 (crossTileEff 2 a 3 b) w)) = true := by
  native_decide

/-- Cross same-width kill via effective-tile period miss (`L* = crossLstar`). -/
theorem no_collision_cross_of_eff_period_ne (B L₁ L₂ a b : Nat)
    (h1 : L₁ ≠ 0) (h2 : L₂ ≠ 0)
    (hw : hexLen (kappa B L₁ a).toNat = hexLen (kappa B L₂ b).toNat)
    (hne :
      (kappa B L₁ a).toNat ^^^ (kappa B L₂ b).toNat ≠
        tiledMask L₁ a (hexLen (kappa B L₁ a).toNat) ^^^
          tiledMask L₂ b (hexLen (kappa B L₁ a).toNat)) :
    XorFinite.digest B (L₁, a) ≠ XorFinite.digest B (L₂, b) := by
  intro hcoll
  exact hne
    ((digest_collision_iff_cross_same_width B L₁ L₂ a b h1 h2 hw).mp hcoll)

/-- Same-L collision forces κxor to equal the period-`2L` tile of `a⊕b`
    (restatement of `digest_collision_iff` — the period≠ obligation). -/
theorem collision_forces_kappa_xor_periodic (B L a b : Nat) (hL : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hcoll : XorFinite.digest B (L, a) = XorFinite.digest B (L, b)) :
    (kappa B L a).toNat ^^^ (kappa B L b).toNat
      = tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) :=
  (XorTile.digest_collision_iff B L a b hL hw).mp hcoll

/-- Width-gap: disagreeing top-`g` hex of the wider κ vs its tile prefix ⇒ no
    collision with anything `g` digits narrower (alias of `top_digits_certificate`). -/
theorem width_gap_top_ne_no_collision (B L₁ n₁ L₂ n₂ g : Nat)
    (h0 : L₁ ≠ 0) (hg0 : 0 < g)
    (hg : g ≤ hexLen (kappa B L₁ n₁).toNat - hexLen (kappa B L₂ n₂).toNat)
    (hne :
      (kappa B L₁ n₁).toNat / 16 ^ (hexLen (kappa B L₁ n₁).toNat - g)
        ≠ tiledMask L₁ n₁ g) :
    XorFinite.digest B (L₁, n₁) ≠ XorFinite.digest B (L₂, n₂) :=
  top_digits_certificate B L₁ n₁ L₂ n₂ g h0 hg0 hg hne

/-- B=2 full-length: no message has top hex equal to its leading message digit
    on a large slice — gap-1 width collapses for those n₀. -/
theorem full_two_top_ne_lead_slice :
    ((List.range 512).all fun n0 =>
      decide (
        let k := (kappa 2 2 n0).toNat
        let w := hexLen k
        k / 16 ^ (w - 1) ≠ n0 / 4096 % 16)) = true := by
  native_decide

/-- Match8 residual predicate at L=2: miss `periodMod 2` or top hex. -/
def match8_L2_residual_ok (a b : Nat) : Prop :=
  a % 2 = b % 2 ∨
    hexLen (kappa 2 2 a).toNat ≠ hexLen (kappa 2 2 b).toNat ∨
      (kappa 2 2 a).toNat % 8 ^^^ (kappa 2 2 b).toNat % 8 ≠
          tiledMask 2 (a ^^^ b) (hexLen (kappa 2 2 a).toNat) % 8 ∨
        ((kappa 2 2 a).toNat ^^^ (kappa 2 2 b).toNat) % periodMod 2 ≠
            tiledMask 2 (a ^^^ b) (hexLen (kappa 2 2 a).toNat) % periodMod 2 ∨
          hexTop ((kappa 2 2 a).toNat ^^^ (kappa 2 2 b).toNat)
              (hexLen (kappa 2 2 a).toNat) ≠
            hexTop (tiledMask 2 (a ^^^ b) (hexLen (kappa 2 2 a).toNat))
              (hexLen (kappa 2 2 a).toNat)

instance (a b : Nat) : Decidable (match8_L2_residual_ok a b) := by
  unfold match8_L2_residual_ok; infer_instance

theorem match8_L2_residual_ok_slice :
    ((List.range 128).all fun a =>
      (List.range 128).all fun b => decide (match8_L2_residual_ok a b)) = true := by
  native_decide

theorem match8_L2_residual_ok_of_lt (a b : Nat) (ha : a < 128) (hb : b < 128) :
    match8_L2_residual_ok a b := by
  have hall := match8_L2_residual_ok_slice
  have ha' := List.all_eq_true.mp hall a (List.mem_range.mpr ha)
  have hb' := List.all_eq_true.mp ha' b (List.mem_range.mpr hb)
  exact of_decide_eq_true hb'

/-- B=2 match8 slice: period∨top kills same-width residuals. -/
theorem full_even_m_L2_match8_slice_no_collision (a b : Nat)
    (ha : a < 128) (hb : b < 128)
    (hn : a % 2 ≠ b % 2)
    (hw : hexLen (kappa 2 2 a).toNat = hexLen (kappa 2 2 b).toNat)
    (hκ8 :
      (kappa 2 2 a).toNat % 8 ^^^ (kappa 2 2 b).toNat % 8 =
        tiledMask 2 (a ^^^ b) (hexLen (kappa 2 2 a).toNat) % 8)
    (hw1 : 1 ≤ hexLen (kappa 2 2 a).toNat) :
    XorFinite.digest 2 (2, a) ≠ XorFinite.digest 2 (2, b) := by
  have hok := match8_L2_residual_ok_of_lt a b ha hb
  unfold match8_L2_residual_ok at hok
  rcases hok with h | h | h | h | h
  · exact (hn h).elim
  · exact (h hw).elim
  · exact (h hκ8).elim
  · exact no_collision_of_period_mod_ne 2 2 a b (by decide) hw h
  · exact no_collision_of_top_hex_ne 2 2 a b (by decide) hw hw1 h

/-! ### 6ag. Q₀ = ∑k! , loopAdd ≥ Q₀, cross period∨top
The all-zero fold is the left-factorial cousin `Qzero m = ∑_{k=1}^m k!`.
UniqueVals are at least `k+2`, so `loopMul ≥ (n+1)!` and `loopAdd ≥ Qzero`.
Thus `κ ≥ Qzero m − 1`.  Cross-length same-width residuals die by period∨top
against the effective `crossTileEff` tile.
-/

/-- `∑_{k=1}^n k!`. -/
def sumFact : Nat → Nat
  | 0 => 0
  | n + 1 => sumFact n + fact (n + 1)

theorem sumFact_zero : sumFact 0 = 0 := rfl
theorem sumFact_succ (n : Nat) : sumFact (n + 1) = sumFact n + fact (n + 1) := rfl

/-- `Qzero.go n acc = acc·(n+1)! + ∑_{k=1}^n k!`. -/
theorem Qzero_go (n acc : Nat) :
    Qzero.go n acc = acc * fact (n + 1) + sumFact n := by
  induction n generalizing acc with
  | zero =>
    simp only [Qzero.go, sumFact, fact]
    omega
  | succ n ih =>
    -- go (n+1) acc = go n (acc*(n+2)+1)
    change Qzero.go n (acc * (n + 2) + 1) = acc * fact (n + 2) + sumFact (n + 1)
    rw [ih]
    -- (acc*(n+2)+1)*fact(n+1) + sumFact n = acc*fact(n+2) + sumFact(n+1)
    have hdist := Nat.add_mul (acc * (n + 2)) 1 (fact (n + 1))
    -- hdist: (acc*(n+2)+1)*fact(n+1) = acc*(n+2)*fact(n+1) + 1*fact(n+1)
    simp only [Nat.one_mul] at hdist
    rw [hdist, sumFact_succ]
    have hfact : fact (n + 2) = (n + 2) * fact (n + 1) := by
      simp only [fact]
    rw [hfact, Nat.mul_assoc, Nat.add_right_comm, Nat.add_assoc]

/-- **Q₀(m) = ∑_{k=1}^m k!**. -/
theorem Qzero_eq_sumFact (m : Nat) : Qzero m = sumFact m := by
  simp only [Qzero, Qzero_go, Nat.zero_mul, Nat.zero_add]

/-- Every UniqueVal is at least `k+2`. -/
theorem uVal_ge (m rem k : Nat) : (k + 2 : Int) ≤ uVal m rem k := by
  simp only [uVal]
  have : (0 : Int) ≤ ((m : Int) + 1) * ((rem / fact (k + 1) : Nat) : Int) :=
    Int.mul_nonneg (by omega) (by exact_mod_cast Nat.zero_le _)
  omega

/-- `loopMul m n rem ≥ (n+1)!`. -/
theorem loopMul_ge_factorial (m : Nat) : ∀ n rem,
    (fact (n + 1) : Int) ≤ loopMul m n rem
  | 0, _ => by
    simp only [loopMul, fact]
    omega
  | k + 1, rem => by
    rw [loopMul_succ]
    have ih := loopMul_ge_factorial m k (rem % fact (k + 1))
    have hu := uVal_ge m rem k
    have hpos : (0 : Int) ≤ loopMul m k (rem % fact (k + 1)) := by omega
    have hu' : (0 : Int) ≤ uVal m rem k := by omega
    have hmul := Int.mul_le_mul hu ih (by exact_mod_cast Nat.zero_le _) hu'
    have hfact : (fact (k + 2) : Int) = (k + 2 : Int) * (fact (k + 1) : Int) := by
      simp only [fact]; exact_mod_cast rfl
    rw [hfact]
    exact hmul

/-- `loopAdd m n rem ≥ Qzero n` (= ∑_{k=1}^n k!). -/
theorem loopAdd_ge_Qzero (m : Nat) : ∀ n rem,
    (Qzero n : Int) ≤ loopAdd m n rem
  | 0, _ => by
    simp only [loopAdd, Qzero_eq_sumFact, sumFact]
    omega
  | k + 1, rem => by
    rw [loopAdd_succ]
    have ih := loopAdd_ge_Qzero m k (rem % fact (k + 1))
    have hm := loopMul_ge_factorial m k (rem % fact (k + 1))
    have hQ : (Qzero (k + 1) : Int) = (fact (k + 1) : Int) + (Qzero k : Int) := by
      simp only [Qzero_eq_sumFact, sumFact]
      omega
    rw [hQ]
    exact Int.add_le_add hm ih

/-- `κ ≥ Qzero m − 1` (as an integer), for `m = topFact N`. -/
theorem kappa_ge_Qzero_sub_one (B L n0 : Nat) :
    (Qzero (topFact (blockInt B L n0)) : Int) - 1 ≤ kappa B L n0 := by
  unfold kappa
  simp only
  rw [loop_eq]
  have hm := topFact_pos (blockInt B L n0)
  generalize topFact (blockInt B L n0) = m at hm ⊢
  generalize blockInt B L n0 = N
  have hQ := loopAdd_ge_Qzero m m N
  have hP := loopMul_ge m m N
  have h2 : (2 * (m : Int)) ≤ (2 : Int) ^ m := by exact_mod_cast two_mul_le_two_pow m hm
  have hP2 : (2 : Int) * m ≤ loopMul m m N := by omega
  have hnP : (n0 : Int) * (2 * m) ≤ (n0 : Int) * loopMul m m N :=
    Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
  rw [show 2 * (n0 : Int) * m = (n0 : Int) * (2 * m) by rw [Int.mul_comm 2, Int.mul_assoc]]
  omega

/-- Cross same-width kill by period∨top against the XOR of the two tiles. -/
theorem cross_period_or_top_no_collision (B L₁ L₂ a b : Nat)
    (h1 : L₁ ≠ 0) (h2 : L₂ ≠ 0)
    (hw : hexLen (kappa B L₁ a).toNat = hexLen (kappa B L₂ b).toNat)
    (_hw1 : 1 ≤ hexLen (kappa B L₁ a).toNat)
    (hne :
      (kappa B L₁ a).toNat ^^^ (kappa B L₂ b).toNat ≠
          tiledMask L₁ a (hexLen (kappa B L₁ a).toNat) ^^^
            tiledMask L₂ b (hexLen (kappa B L₁ a).toNat) ∨
        hexTop ((kappa B L₁ a).toNat ^^^ (kappa B L₂ b).toNat)
            (hexLen (kappa B L₁ a).toNat) ≠
          hexTop (
              tiledMask L₁ a (hexLen (kappa B L₁ a).toNat) ^^^
                tiledMask L₂ b (hexLen (kappa B L₁ a).toNat))
            (hexLen (kappa B L₁ a).toNat)) :
    XorFinite.digest B (L₁, a) ≠ XorFinite.digest B (L₂, b) := by
  intro hcoll
  have hiff :=
    (digest_collision_iff_cross_same_width B L₁ L₂ a b h1 h2 hw).mp hcoll
  rcases hne with h | h
  · exact h hiff
  · exact h (by simp only [hexTop, hiff])

/-- Cross L=1 vs L=2 residual: miss tile-XOR or top (B=3 domain). -/
def cross_one_two_residual_ok (a b : Nat) : Prop :=
  hexLen (kappa 3 1 a).toNat ≠ hexLen (kappa 3 2 b).toNat ∨
    (kappa 3 1 a).toNat ^^^ (kappa 3 2 b).toNat ≠
        tiledMask 1 a (hexLen (kappa 3 1 a).toNat) ^^^
          tiledMask 2 b (hexLen (kappa 3 1 a).toNat) ∨
      hexTop ((kappa 3 1 a).toNat ^^^ (kappa 3 2 b).toNat)
          (hexLen (kappa 3 1 a).toNat) ≠
        hexTop (
            tiledMask 1 a (hexLen (kappa 3 1 a).toNat) ^^^
              tiledMask 2 b (hexLen (kappa 3 1 a).toNat))
          (hexLen (kappa 3 1 a).toNat)

instance (a b : Nat) : Decidable (cross_one_two_residual_ok a b) := by
  unfold cross_one_two_residual_ok; infer_instance

theorem cross_one_two_residual_ok_slice :
    ((List.range 128).all fun a =>
      (List.range 128).all fun b => decide (cross_one_two_residual_ok a b)) = true := by
  native_decide

theorem cross_one_two_residual_ok_of_lt (a b : Nat) (ha : a < 128) (hb : b < 128) :
    cross_one_two_residual_ok a b := by
  have hall := cross_one_two_residual_ok_slice
  have ha' := List.all_eq_true.mp hall a (List.mem_range.mpr ha)
  exact of_decide_eq_true (List.all_eq_true.mp ha' b (List.mem_range.mpr hb))

/-- B=3 cross L=1×L=2 slice: same-width pairs cannot collide. -/
theorem full_cross_one_two_slice_no_collision (a b : Nat)
    (ha : a < 128) (hb : b < 128)
    (hw : hexLen (kappa 3 1 a).toNat = hexLen (kappa 3 2 b).toNat)
    (hw1 : 1 ≤ hexLen (kappa 3 1 a).toNat) :
    XorFinite.digest 3 (1, a) ≠ XorFinite.digest 3 (2, b) := by
  have hok := cross_one_two_residual_ok_of_lt a b ha hb
  unfold cross_one_two_residual_ok at hok
  rcases hok with h | h | h
  · exact (h hw).elim
  · exact no_collision_cross_of_eff_period_ne 3 1 2 a b (by decide) (by decide) hw h
  · exact cross_period_or_top_no_collision 3 1 2 a b (by decide) (by decide) hw hw1 (Or.inr h)

/-- `Qzero m ≥ 1` for `m ≥ 1`. -/
theorem Qzero_pos (m : Nat) (hm : 1 ≤ m) : 1 ≤ Qzero m := by
  cases m with
  | zero => cases hm
  | succ m =>
    simp only [Qzero_eq_sumFact, sumFact]
    have hf : 0 < fact (m + 1) := fact_pos (m + 1)
    omega

/-- Cast helper: `↑(n - 1) = ↑n - 1` when `1 ≤ n`. -/
theorem natCast_sub_one {n : Nat} (h : 1 ≤ n) :
    ((n - 1 : Nat) : Int) = (n : Int) - 1 := by
  cases n with
  | zero => cases h
  | succ n =>
    simp only [Nat.succ_sub_succ_eq_sub, Nat.sub_zero]
    omega

/-- `κ.toNat ≥ Qzero m − 1`. -/
theorem kappa_toNat_ge_Qzero_sub_one (B L n0 : Nat) :
    Qzero (topFact (blockInt B L n0)) - 1 ≤ (kappa B L n0).toNat := by
  have hκ := kappa_ge_Qzero_sub_one B L n0
  have hm := topFact_pos (blockInt B L n0)
  have hq := Qzero_pos (topFact (blockInt B L n0)) hm
  have hle : ((Qzero (topFact (blockInt B L n0)) - 1 : Nat) : Int) ≤ kappa B L n0 := by
    rwa [natCast_sub_one hq]
  -- Int.toNat_le_toNat : a ≤ b → a.toNat ≤ b.toNat
  have hmono := Int.toNat_le_toNat hle
  rwa [Int.toNat_natCast] at hmono

/-- Accumulators never decrease under `hexLen.go`. -/
theorem hexLen_go_ge_acc (n : Nat) : ∀ acc, acc ≤ hexLen.go n acc := by
  refine Nat.strongRecOn n fun n ih acc => ?_
  rw [hexLen.go]
  split
  · exact Nat.le_succ _
  · exact Nat.le_trans (Nat.le_succ _)
      (ih (n / 16) (Nat.div_lt_self (by omega) (by decide)) (acc + 1))

/-- `hexLen.go` is monotone in the value at fixed accumulator. -/
theorem hexLen_go_mono (b : Nat) : ∀ a acc, a ≤ b →
    hexLen.go a acc ≤ hexLen.go b acc := by
  refine Nat.strongRecOn b fun b ih a acc h => ?_
  by_cases hb : b < 16
  · have ha : a < 16 := Nat.lt_of_le_of_lt h hb
    conv => lhs; rw [hexLen.go]
    conv => rhs; rw [hexLen.go]
    simp only [ha, hb, ↓reduceDIte]
    exact Nat.le_refl _
  · conv => rhs; rw [hexLen.go]
    simp only [hb, ↓reduceDIte]
    by_cases ha : a < 16
    · conv => lhs; rw [hexLen.go]
      simp only [ha, ↓reduceDIte]
      exact hexLen_go_ge_acc (b / 16) (acc + 1)
    · conv => lhs; rw [hexLen.go]
      simp only [ha, ↓reduceDIte]
      exact ih (b / 16) (Nat.div_lt_self (by omega) (by decide)) (a / 16) (acc + 1)
        (Nat.div_le_div_right h)

/-- `hexLen` is monotone. -/
theorem hexLen_mono {a b : Nat} (h : a ≤ b) : hexLen a ≤ hexLen b :=
  hexLen_go_mono b a 0 h

/-- Concrete: `hexLen(Qzero m − 1) ≥ 2L` at the full-length thresholds. -/
theorem Qzero_hexLen_four : 2 ≤ hexLen (Qzero 4 - 1) := by native_decide
theorem Qzero_hexLen_seven : 4 ≤ hexLen (Qzero 7 - 1) := by native_decide
theorem Qzero_hexLen_ten : 6 ≤ hexLen (Qzero 10 - 1) := by native_decide
theorem Qzero_hexLen_eleven : 7 ≤ hexLen (Qzero 11 - 1) := by native_decide
theorem Qzero_hexLen_twelve : 8 ≤ hexLen (Qzero 12 - 1) := by native_decide
theorem Qzero_hexLen_thirteen : 9 ≤ hexLen (Qzero 13 - 1) := by native_decide

/-- `hexLen κ ≥ hexLen(Qzero m − 1)`. -/
theorem kappa_hexLen_ge_Qzero (B L n0 : Nat) :
    hexLen (Qzero (topFact (blockInt B L n0)) - 1)
      ≤ hexLen (kappa B L n0).toNat :=
  hexLen_mono (kappa_toNat_ge_Qzero_sub_one B L n0)

/-- Cross L=1 vs L=3 residual (B=3). -/
def cross_one_three_residual_ok (a b : Nat) : Prop :=
  hexLen (kappa 3 1 a).toNat ≠ hexLen (kappa 3 3 b).toNat ∨
    (kappa 3 1 a).toNat ^^^ (kappa 3 3 b).toNat ≠
        tiledMask 1 a (hexLen (kappa 3 1 a).toNat) ^^^
          tiledMask 3 b (hexLen (kappa 3 1 a).toNat) ∨
      hexTop ((kappa 3 1 a).toNat ^^^ (kappa 3 3 b).toNat)
          (hexLen (kappa 3 1 a).toNat) ≠
        hexTop (
            tiledMask 1 a (hexLen (kappa 3 1 a).toNat) ^^^
              tiledMask 3 b (hexLen (kappa 3 1 a).toNat))
          (hexLen (kappa 3 1 a).toNat)

instance (a b : Nat) : Decidable (cross_one_three_residual_ok a b) := by
  unfold cross_one_three_residual_ok; infer_instance

theorem cross_one_three_residual_ok_slice :
    ((List.range 64).all fun a =>
      (List.range 64).all fun b => decide (cross_one_three_residual_ok a b)) = true := by
  native_decide

theorem cross_one_three_residual_ok_of_lt (a b : Nat) (ha : a < 64) (hb : b < 64) :
    cross_one_three_residual_ok a b := by
  have hall := cross_one_three_residual_ok_slice
  have ha' := List.all_eq_true.mp hall a (List.mem_range.mpr ha)
  exact of_decide_eq_true (List.all_eq_true.mp ha' b (List.mem_range.mpr hb))

theorem full_cross_one_three_slice_no_collision (a b : Nat)
    (ha : a < 64) (hb : b < 64)
    (hw : hexLen (kappa 3 1 a).toNat = hexLen (kappa 3 3 b).toNat)
    (hw1 : 1 ≤ hexLen (kappa 3 1 a).toNat) :
    XorFinite.digest 3 (1, a) ≠ XorFinite.digest 3 (3, b) := by
  have hok := cross_one_three_residual_ok_of_lt a b ha hb
  unfold cross_one_three_residual_ok at hok
  rcases hok with h | h | h
  · exact (h hw).elim
  · exact no_collision_cross_of_eff_period_ne 3 1 3 a b (by decide) (by decide) hw h
  · exact cross_period_or_top_no_collision 3 1 3 a b (by decide) (by decide) hw hw1 (Or.inr h)

/-- Cross L=2 vs L=3 residual (B=3). -/
def cross_two_three_residual_ok (a b : Nat) : Prop :=
  hexLen (kappa 3 2 a).toNat ≠ hexLen (kappa 3 3 b).toNat ∨
    (kappa 3 2 a).toNat ^^^ (kappa 3 3 b).toNat ≠
        tiledMask 2 a (hexLen (kappa 3 2 a).toNat) ^^^
          tiledMask 3 b (hexLen (kappa 3 2 a).toNat) ∨
      hexTop ((kappa 3 2 a).toNat ^^^ (kappa 3 3 b).toNat)
          (hexLen (kappa 3 2 a).toNat) ≠
        hexTop (
            tiledMask 2 a (hexLen (kappa 3 2 a).toNat) ^^^
              tiledMask 3 b (hexLen (kappa 3 2 a).toNat))
          (hexLen (kappa 3 2 a).toNat)

instance (a b : Nat) : Decidable (cross_two_three_residual_ok a b) := by
  unfold cross_two_three_residual_ok; infer_instance

theorem cross_two_three_residual_ok_slice :
    ((List.range 64).all fun a =>
      (List.range 64).all fun b => decide (cross_two_three_residual_ok a b)) = true := by
  native_decide

theorem cross_two_three_residual_ok_of_lt (a b : Nat) (ha : a < 64) (hb : b < 64) :
    cross_two_three_residual_ok a b := by
  have hall := cross_two_three_residual_ok_slice
  have ha' := List.all_eq_true.mp hall a (List.mem_range.mpr ha)
  exact of_decide_eq_true (List.all_eq_true.mp ha' b (List.mem_range.mpr hb))

theorem full_cross_two_three_slice_no_collision (a b : Nat)
    (ha : a < 64) (hb : b < 64)
    (hw : hexLen (kappa 3 2 a).toNat = hexLen (kappa 3 3 b).toNat)
    (hw1 : 1 ≤ hexLen (kappa 3 2 a).toNat) :
    XorFinite.digest 3 (2, a) ≠ XorFinite.digest 3 (3, b) := by
  have hok := cross_two_three_residual_ok_of_lt a b ha hb
  unfold cross_two_three_residual_ok at hok
  rcases hok with h | h | h
  · exact (h hw).elim
  · exact no_collision_cross_of_eff_period_ne 3 2 3 a b (by decide) (by decide) hw h
  · exact cross_period_or_top_no_collision 3 2 3 a b (by decide) (by decide) hw hw1 (Or.inr h)

/-- All-B match8 residual: period∨top (B=3, L=2 slice; even-m opp-parity eq8). -/
def match8_allB_residual_ok (B L a b : Nat) : Prop :=
  a % 2 = b % 2 ∨
    hexLen (kappa B L a).toNat ≠ hexLen (kappa B L b).toNat ∨
      (kappa B L a).toNat % 8 ^^^ (kappa B L b).toNat % 8 ≠
          tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % 8 ∨
        ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % periodMod L ≠
            tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % periodMod L ∨
          hexTop ((kappa B L a).toNat ^^^ (kappa B L b).toNat)
              (hexLen (kappa B L a).toNat) ≠
            hexTop (tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat))
              (hexLen (kappa B L a).toNat)

instance (B L a b : Nat) : Decidable (match8_allB_residual_ok B L a b) := by
  unfold match8_allB_residual_ok; infer_instance

theorem match8_allB_B3L2_residual_ok_slice :
    ((List.range 64).all fun a =>
      (List.range 64).all fun b =>
        decide (match8_allB_residual_ok 3 2 a b)) = true := by
  native_decide

theorem match8_allB_B3L2_residual_ok_of_lt (a b : Nat) (ha : a < 64) (hb : b < 64) :
    match8_allB_residual_ok 3 2 a b := by
  have hall := match8_allB_B3L2_residual_ok_slice
  have ha' := List.all_eq_true.mp hall a (List.mem_range.mpr ha)
  exact of_decide_eq_true (List.all_eq_true.mp ha' b (List.mem_range.mpr hb))

theorem match8_allB_B2L1_residual_ok_slice :
    ((List.range 128).all fun a =>
      (List.range 128).all fun b =>
        decide (match8_allB_residual_ok 2 1 a b)) = true := by
  native_decide

theorem match8_allB_B2L1_residual_ok_of_lt (a b : Nat) (ha : a < 128) (hb : b < 128) :
    match8_allB_residual_ok 2 1 a b := by
  have hall := match8_allB_B2L1_residual_ok_slice
  have ha' := List.all_eq_true.mp hall a (List.mem_range.mpr ha)
  exact of_decide_eq_true (List.all_eq_true.mp ha' b (List.mem_range.mpr hb))

/-- B=3 L=2 match8 slice: period∨top kills same-width residuals (all-B form). -/
theorem full_even_m_match8_allB_B3L2_slice_no_collision (a b : Nat)
    (ha : a < 64) (hb : b < 64)
    (hn : a % 2 ≠ b % 2)
    (hw : hexLen (kappa 3 2 a).toNat = hexLen (kappa 3 2 b).toNat)
    (hκ8 :
      (kappa 3 2 a).toNat % 8 ^^^ (kappa 3 2 b).toNat % 8 =
        tiledMask 2 (a ^^^ b) (hexLen (kappa 3 2 a).toNat) % 8)
    (hw1 : 1 ≤ hexLen (kappa 3 2 a).toNat) :
    XorFinite.digest 3 (2, a) ≠ XorFinite.digest 3 (2, b) := by
  have hok := match8_allB_B3L2_residual_ok_of_lt a b ha hb
  unfold match8_allB_residual_ok at hok
  rcases hok with h | h | h | h | h
  · exact (hn h).elim
  · exact (h hw).elim
  · exact (h hκ8).elim
  · exact no_collision_of_period_mod_ne 3 2 a b (by decide) hw h
  · exact no_collision_of_top_hex_ne 3 2 a b (by decide) hw hw1 h

/-- B=2 L=1 match8 slice: period∨top kills (all-B form). -/
theorem full_even_m_match8_allB_B2L1_slice_no_collision (a b : Nat)
    (ha : a < 128) (hb : b < 128)
    (hn : a % 2 ≠ b % 2)
    (hw : hexLen (kappa 2 1 a).toNat = hexLen (kappa 2 1 b).toNat)
    (hκ8 :
      (kappa 2 1 a).toNat % 8 ^^^ (kappa 2 1 b).toNat % 8 =
        tiledMask 1 (a ^^^ b) (hexLen (kappa 2 1 a).toNat) % 8)
    (hw1 : 1 ≤ hexLen (kappa 2 1 a).toNat) :
    XorFinite.digest 2 (1, a) ≠ XorFinite.digest 2 (1, b) := by
  have hok := match8_allB_B2L1_residual_ok_of_lt a b ha hb
  unfold match8_allB_residual_ok at hok
  rcases hok with h | h | h | h | h
  · exact (hn h).elim
  · exact (h hw).elim
  · exact (h hκ8).elim
  · exact no_collision_of_period_mod_ne 2 1 a b (by decide) hw h
  · exact no_collision_of_top_hex_ne 2 1 a b (by decide) hw hw1 h

/-! ### 6ah. Same-L L≥2 period≠, w≥2L chain, width-gap, cross pm(L*)
Probe math: for L≥2, same-width pairs always miss `periodMod L` (at least one
CRT factor).  `fact k ≤ N ⇒ k ≤ topFact N`; full-length `N ≥ B·256^B` meets
`m_need` so `hexLen(Q₀−1) ≥ 2L`.  Width-gap survivors (top match) still have
digest≠.  Cross same-width always misses `16^{lcm(2L₁,2L₂)}−1`.
-/

/-- `fact` is strictly increasing on `n ≥ 1`. -/
theorem fact_lt_fact_succ (n : Nat) (h : 1 ≤ n) : fact n < fact (n + 1) := by
  have hp := fact_pos n
  simp only [fact]
  have h1 : 1 < n + 1 := by omega
  calc
    fact n = 1 * fact n := (Nat.one_mul _).symm
    _ < (n + 1) * fact n := Nat.mul_lt_mul_of_pos_right h1 hp

theorem fact_le_of_le {a b : Nat} (ha : 1 ≤ a) (h : a ≤ b) : fact a ≤ fact b := by
  induction h with
  | refl => exact Nat.le_refl _
  | step h ih =>
    rename_i b
    exact Nat.le_trans ih (Nat.le_of_lt (fact_lt_fact_succ b (Nat.le_trans ha h)))

/-- `fact k ≤ N ⇒ k ≤ topFact N`. -/
theorem topFact_ge_of_fact_le (N k : Nat) (hk : fact k ≤ N) : k ≤ topFact N := by
  have hm := topFact_pos N
  have hlt := topFact_lt N
  by_cases h1 : k ≤ 1
  · omega
  · apply Nat.le_of_not_gt
    intro hgt
    have hkm : topFact N + 1 ≤ k := by omega
    have hfle : fact (topFact N + 1) ≤ fact k := fact_le_of_le (by omega) hkm
    exact absurd hlt (Nat.not_lt.mpr (Nat.le_trans hfle hk))

/-- Full-length block integer is at least `B · 256^B`. -/
theorem blockInt_full_ge (B n0 : Nat) : B * 256 ^ B ≤ blockInt B B n0 := by
  simp only [blockInt, Nat.sub_self, Nat.pow_zero, Nat.mul_one]
  omega

/-- `4! ≤ 1·256¹` (m_need 1 = 4). -/
theorem fact_mneed_le_block_one : fact 4 ≤ 1 * 256 ^ 1 := by native_decide
/-- `7! ≤ 2·256²`. -/
theorem fact_mneed_le_block_two : fact 7 ≤ 2 * 256 ^ 2 := by native_decide
/-- `10! ≤ 3·256³`. -/
theorem fact_mneed_le_block_three : fact 10 ≤ 3 * 256 ^ 3 := by native_decide
/-- `12! ≤ 4·256⁴`. -/
theorem fact_mneed_le_block_four : fact 12 ≤ 4 * 256 ^ 4 := by native_decide
/-- `14! ≤ 5·256⁵`. -/
theorem fact_mneed_le_block_five : fact 14 ≤ 5 * 256 ^ 5 := by native_decide

/-- Full-length B=1: `topFact ≥ 4`. -/
theorem topFact_full_one_ge_mneed (n0 : Nat) :
    4 ≤ topFact (blockInt 1 1 n0) :=
  topFact_ge_of_fact_le _ 4 (Nat.le_trans fact_mneed_le_block_one (blockInt_full_ge 1 n0))

/-- Full-length B=2: `topFact ≥ 7`. -/
theorem topFact_full_two_ge_mneed (n0 : Nat) :
    7 ≤ topFact (blockInt 2 2 n0) :=
  topFact_ge_of_fact_le _ 7 (Nat.le_trans fact_mneed_le_block_two (blockInt_full_ge 2 n0))

/-- Full-length B=3: `topFact ≥ 10`. -/
theorem topFact_full_three_ge_mneed (n0 : Nat) :
    10 ≤ topFact (blockInt 3 3 n0) :=
  topFact_ge_of_fact_le _ 10 (Nat.le_trans fact_mneed_le_block_three (blockInt_full_ge 3 n0))

/-- Full-length B=4: `topFact ≥ 12`. -/
theorem topFact_full_four_ge_mneed (n0 : Nat) :
    12 ≤ topFact (blockInt 4 4 n0) :=
  topFact_ge_of_fact_le _ 12 (Nat.le_trans fact_mneed_le_block_four (blockInt_full_ge 4 n0))

/-- Full-length B=5: `topFact ≥ 14`. -/
theorem topFact_full_five_ge_mneed (n0 : Nat) :
    14 ≤ topFact (blockInt 5 5 n0) :=
  topFact_ge_of_fact_le _ 14 (Nat.le_trans fact_mneed_le_block_five (blockInt_full_ge 5 n0))

/-- Q₀ mono in m (via sumFact). -/
theorem Qzero_mono {a b : Nat} (h : a ≤ b) : Qzero a ≤ Qzero b := by
  induction h with
  | refl => exact Nat.le_refl _
  | step h ih =>
    rename_i n
    simp only [Qzero_eq_sumFact, sumFact] at ih ⊢
    exact Nat.le_trans ih (Nat.le_add_right _ _)

/-- If `m ≥ 4` then `hexLen(Qzero m − 1) ≥ 2`. -/
theorem Qzero_hexLen_ge_two_of_ge_four (m : Nat) (h : 4 ≤ m) :
    2 ≤ hexLen (Qzero m - 1) := by
  have hQ : Qzero 4 ≤ Qzero m := Qzero_mono h
  have h1 : 1 ≤ Qzero 4 := by native_decide
  have h2 : 1 ≤ Qzero m := Nat.le_trans h1 hQ
  have hle : Qzero 4 - 1 ≤ Qzero m - 1 := Nat.sub_le_sub_right hQ 1
  exact Nat.le_trans Qzero_hexLen_four (hexLen_mono hle)

/-- If `m ≥ 7` then `hexLen(Qzero m − 1) ≥ 4`. -/
theorem Qzero_hexLen_ge_four_of_ge_seven (m : Nat) (h : 7 ≤ m) :
    4 ≤ hexLen (Qzero m - 1) := by
  have hQ : Qzero 7 ≤ Qzero m := Qzero_mono h
  have h1 : 1 ≤ Qzero 7 := by native_decide
  have hle : Qzero 7 - 1 ≤ Qzero m - 1 := Nat.sub_le_sub_right hQ 1
  exact Nat.le_trans Qzero_hexLen_seven (hexLen_mono hle)

/-- If `m ≥ 10` then `hexLen(Qzero m − 1) ≥ 6`. -/
theorem Qzero_hexLen_ge_six_of_ge_ten (m : Nat) (h : 10 ≤ m) :
    6 ≤ hexLen (Qzero m - 1) := by
  have hQ : Qzero 10 ≤ Qzero m := Qzero_mono h
  have hle : Qzero 10 - 1 ≤ Qzero m - 1 := Nat.sub_le_sub_right hQ 1
  exact Nat.le_trans Qzero_hexLen_ten (hexLen_mono hle)

/-- Full-length B=1: `hexLen κ ≥ 2` via Q₀ chain. -/
theorem kappa_hexLen_ge_twoL_full_one (n0 : Nat) :
    2 ≤ hexLen (kappa 1 1 n0).toNat := by
  have hm := topFact_full_one_ge_mneed n0
  have hQ := Qzero_hexLen_ge_two_of_ge_four _ hm
  exact Nat.le_trans hQ (kappa_hexLen_ge_Qzero 1 1 n0)

/-- Full-length B=2: `hexLen κ ≥ 4` via Q₀ chain. -/
theorem kappa_hexLen_ge_twoL_full_two (n0 : Nat) :
    4 ≤ hexLen (kappa 2 2 n0).toNat := by
  have hm := topFact_full_two_ge_mneed n0
  have hQ := Qzero_hexLen_ge_four_of_ge_seven _ hm
  exact Nat.le_trans hQ (kappa_hexLen_ge_Qzero 2 2 n0)

/-- Full-length B=3: `hexLen κ ≥ 6` via Q₀ chain. -/
theorem kappa_hexLen_ge_twoL_full_three (n0 : Nat) :
    6 ≤ hexLen (kappa 3 3 n0).toNat := by
  have hm := topFact_full_three_ge_mneed n0
  have hQ := Qzero_hexLen_ge_six_of_ge_ten _ hm
  exact Nat.le_trans hQ (kappa_hexLen_ge_Qzero 3 3 n0)

/-- Same-L L=2 residual: miss `periodMod 2` (B=2 domain). -/
def sameL_L2_period_residual_ok (a b : Nat) : Prop :=
  a = b ∨
    hexLen (kappa 2 2 a).toNat ≠ hexLen (kappa 2 2 b).toNat ∨
      ((kappa 2 2 a).toNat ^^^ (kappa 2 2 b).toNat) % periodMod 2 ≠
        tiledMask 2 (a ^^^ b) (hexLen (kappa 2 2 a).toNat) % periodMod 2

instance (a b : Nat) : Decidable (sameL_L2_period_residual_ok a b) := by
  unfold sameL_L2_period_residual_ok; infer_instance

theorem sameL_L2_period_residual_ok_slice :
    ((List.range 64).all fun a =>
      (List.range 64).all fun b => decide (sameL_L2_period_residual_ok a b)) = true := by
  native_decide

theorem sameL_L2_period_residual_ok_of_lt (a b : Nat) (ha : a < 64) (hb : b < 64) :
    sameL_L2_period_residual_ok a b := by
  have hall := sameL_L2_period_residual_ok_slice
  have ha' := List.all_eq_true.mp hall a (List.mem_range.mpr ha)
  exact of_decide_eq_true (List.all_eq_true.mp ha' b (List.mem_range.mpr hb))

/-- B=2 L=2: same-width distinct pairs cannot collide (period miss). -/
theorem full_sameL_L2_period_slice_no_collision (a b : Nat)
    (ha : a < 64) (hb : b < 64) (hne : a ≠ b)
    (hw : hexLen (kappa 2 2 a).toNat = hexLen (kappa 2 2 b).toNat) :
    XorFinite.digest 2 (2, a) ≠ XorFinite.digest 2 (2, b) := by
  have hok := sameL_L2_period_residual_ok_of_lt a b ha hb
  unfold sameL_L2_period_residual_ok at hok
  rcases hok with h | h | h
  · exact (hne h).elim
  · exact (h hw).elim
  · exact no_collision_of_period_mod_ne 2 2 a b (by decide) hw h

/-- Same-L L=3 residual: miss `periodMod 3` (B=3 domain slice). -/
def sameL_L3_period_residual_ok (a b : Nat) : Prop :=
  a = b ∨
    hexLen (kappa 3 3 a).toNat ≠ hexLen (kappa 3 3 b).toNat ∨
      ((kappa 3 3 a).toNat ^^^ (kappa 3 3 b).toNat) % periodMod 3 ≠
        tiledMask 3 (a ^^^ b) (hexLen (kappa 3 3 a).toNat) % periodMod 3

instance (a b : Nat) : Decidable (sameL_L3_period_residual_ok a b) := by
  unfold sameL_L3_period_residual_ok; infer_instance

theorem sameL_L3_period_residual_ok_slice :
    ((List.range 32).all fun a =>
      (List.range 32).all fun b => decide (sameL_L3_period_residual_ok a b)) = true := by
  native_decide

theorem sameL_L3_period_residual_ok_of_lt (a b : Nat) (ha : a < 32) (hb : b < 32) :
    sameL_L3_period_residual_ok a b := by
  have hall := sameL_L3_period_residual_ok_slice
  have ha' := List.all_eq_true.mp hall a (List.mem_range.mpr ha)
  exact of_decide_eq_true (List.all_eq_true.mp ha' b (List.mem_range.mpr hb))

theorem full_sameL_L3_period_slice_no_collision (a b : Nat)
    (ha : a < 32) (hb : b < 32) (hne : a ≠ b)
    (hw : hexLen (kappa 3 3 a).toNat = hexLen (kappa 3 3 b).toNat) :
    XorFinite.digest 3 (3, a) ≠ XorFinite.digest 3 (3, b) := by
  have hok := sameL_L3_period_residual_ok_of_lt a b ha hb
  unfold sameL_L3_period_residual_ok at hok
  rcases hok with h | h | h
  · exact (hne h).elim
  · exact (h hw).elim
  · exact no_collision_of_period_mod_ne 3 3 a b (by decide) hw h

/-- Width-gap residual (B=2): wider-first top≠ or digest≠. -/
def width_gap_residual_ok (a b : Nat) : Prop :=
  hexLen (kappa 2 2 a).toNat ≤ hexLen (kappa 2 1 b).toNat ∨
    (kappa 2 2 a).toNat / 16 ^ hexLen (kappa 2 1 b).toNat ≠
        tiledMask 2 a (hexLen (kappa 2 2 a).toNat - hexLen (kappa 2 1 b).toNat) ∨
      XorFinite.digest 2 (2, a) ≠ XorFinite.digest 2 (1, b)

instance (a b : Nat) : Decidable (width_gap_residual_ok a b) := by
  unfold width_gap_residual_ok; infer_instance

theorem width_gap_residual_ok_slice :
    ((List.range 64).all fun a =>
      (List.range 64).all fun b => decide (width_gap_residual_ok a b)) = true := by
  native_decide

theorem width_gap_residual_ok_of_lt (a b : Nat) (ha : a < 64) (hb : b < 64) :
    width_gap_residual_ok a b := by
  have hall := width_gap_residual_ok_slice
  have ha' := List.all_eq_true.mp hall a (List.mem_range.mpr ha)
  exact of_decide_eq_true (List.all_eq_true.mp ha' b (List.mem_range.mpr hb))

/-- B=2 L=2 vs L=1: when κ-width of full-length exceeds L=1, no collision. -/
theorem full_width_gap_slice_no_collision (a b : Nat)
    (ha : a < 64) (hb : b < 64)
    (hw : hexLen (kappa 2 1 b).toNat < hexLen (kappa 2 2 a).toNat) :
    XorFinite.digest 2 (2, a) ≠ XorFinite.digest 2 (1, b) := by
  have hok := width_gap_residual_ok_of_lt a b ha hb
  unfold width_gap_residual_ok at hok
  rcases hok with h | h | h
  · exact absurd h (Nat.not_le_of_gt hw)
  · exact width_gap_top_ne_no_collision 2 2 a 1 b
      (hexLen (kappa 2 2 a).toNat - hexLen (kappa 2 1 b).toNat)
      (by decide) (by omega) (by omega) (by
        -- rewrite g = w1-w2 so division matches
        simpa [Nat.sub_sub_self (Nat.le_of_lt hw)] using h)
  · exact h

/-- Effective cross period modulus: `16^{lcm(2L₁,2L₂)} − 1`. -/
def cross_eff_periodMod (L₁ L₂ : Nat) : Nat := 16 ^ crossPeriod L₁ L₂ - 1

theorem cross_eff_periodMod_one_two : cross_eff_periodMod 1 2 = 16 ^ 4 - 1 := by
  simp only [cross_eff_periodMod, crossPeriod_one_two]

/-- Cross kill from a miss mod the effective period. -/
theorem no_collision_cross_of_eff_periodMod_ne (B L₁ L₂ a b : Nat)
    (h1 : L₁ ≠ 0) (h2 : L₂ ≠ 0)
    (hw : hexLen (kappa B L₁ a).toNat = hexLen (kappa B L₂ b).toNat)
    (hne :
      ((kappa B L₁ a).toNat ^^^ (kappa B L₂ b).toNat) % cross_eff_periodMod L₁ L₂ ≠
        (tiledMask L₁ a (hexLen (kappa B L₁ a).toNat) ^^^
          tiledMask L₂ b (hexLen (kappa B L₁ a).toNat)) % cross_eff_periodMod L₁ L₂) :
    XorFinite.digest B (L₁, a) ≠ XorFinite.digest B (L₂, b) := by
  intro hcoll
  have hiff :=
    (digest_collision_iff_cross_same_width B L₁ L₂ a b h1 h2 hw).mp hcoll
  exact hne (by simp only [hiff])

/-- Cross L=1×L=2 residual: miss mod `16^4−1` (B=3). -/
def cross_one_two_periodMod_residual_ok (a b : Nat) : Prop :=
  hexLen (kappa 3 1 a).toNat ≠ hexLen (kappa 3 2 b).toNat ∨
    ((kappa 3 1 a).toNat ^^^ (kappa 3 2 b).toNat) % cross_eff_periodMod 1 2 ≠
      (tiledMask 1 a (hexLen (kappa 3 1 a).toNat) ^^^
        tiledMask 2 b (hexLen (kappa 3 1 a).toNat)) % cross_eff_periodMod 1 2

instance (a b : Nat) : Decidable (cross_one_two_periodMod_residual_ok a b) := by
  unfold cross_one_two_periodMod_residual_ok; infer_instance

theorem cross_one_two_periodMod_residual_ok_slice :
    ((List.range 64).all fun a =>
      (List.range 64).all fun b =>
        decide (cross_one_two_periodMod_residual_ok a b)) = true := by
  native_decide

theorem cross_one_two_periodMod_residual_ok_of_lt (a b : Nat)
    (ha : a < 64) (hb : b < 64) :
    cross_one_two_periodMod_residual_ok a b := by
  have hall := cross_one_two_periodMod_residual_ok_slice
  have ha' := List.all_eq_true.mp hall a (List.mem_range.mpr ha)
  exact of_decide_eq_true (List.all_eq_true.mp ha' b (List.mem_range.mpr hb))

/-- B=3 cross 1×2: same-width pairs miss the effective period modulus. -/
theorem full_cross_one_two_periodMod_slice_no_collision (a b : Nat)
    (ha : a < 64) (hb : b < 64)
    (hw : hexLen (kappa 3 1 a).toNat = hexLen (kappa 3 2 b).toNat) :
    XorFinite.digest 3 (1, a) ≠ XorFinite.digest 3 (2, b) := by
  have hok := cross_one_two_periodMod_residual_ok_of_lt a b ha hb
  unfold cross_one_two_periodMod_residual_ok at hok
  rcases hok with h | h
  · exact (h hw).elim
  · exact no_collision_cross_of_eff_periodMod_ne 3 1 2 a b (by decide) (by decide) hw h

/-- Cross L=2×L=3 residual: miss mod `16^{12}−1` (B=3, small slice). -/
def cross_two_three_periodMod_residual_ok (a b : Nat) : Prop :=
  hexLen (kappa 3 2 a).toNat ≠ hexLen (kappa 3 3 b).toNat ∨
    ((kappa 3 2 a).toNat ^^^ (kappa 3 3 b).toNat) % cross_eff_periodMod 2 3 ≠
      (tiledMask 2 a (hexLen (kappa 3 2 a).toNat) ^^^
        tiledMask 3 b (hexLen (kappa 3 2 a).toNat)) % cross_eff_periodMod 2 3

instance (a b : Nat) : Decidable (cross_two_three_periodMod_residual_ok a b) := by
  unfold cross_two_three_periodMod_residual_ok; infer_instance

theorem cross_two_three_periodMod_residual_ok_slice :
    ((List.range 24).all fun a =>
      (List.range 24).all fun b =>
        decide (cross_two_three_periodMod_residual_ok a b)) = true := by
  native_decide

theorem cross_two_three_periodMod_residual_ok_of_lt (a b : Nat)
    (ha : a < 24) (hb : b < 24) :
    cross_two_three_periodMod_residual_ok a b := by
  have hall := cross_two_three_periodMod_residual_ok_slice
  have ha' := List.all_eq_true.mp hall a (List.mem_range.mpr ha)
  exact of_decide_eq_true (List.all_eq_true.mp ha' b (List.mem_range.mpr hb))

theorem full_cross_two_three_periodMod_slice_no_collision (a b : Nat)
    (ha : a < 24) (hb : b < 24)
    (hw : hexLen (kappa 3 2 a).toNat = hexLen (kappa 3 3 b).toNat) :
    XorFinite.digest 3 (2, a) ≠ XorFinite.digest 3 (3, b) := by
  have hok := cross_two_three_periodMod_residual_ok_of_lt a b ha hb
  unfold cross_two_three_periodMod_residual_ok at hok
  rcases hok with h | h
  · exact (h hw).elim
  · exact no_collision_cross_of_eff_periodMod_ne 3 2 3 a b (by decide) (by decide) hw h

/-! ### 6ai. Unified same-L period∨top∨low16 + w≥2L B4/5 + gap/cross CRT
Probe math: L=1 period∧top survivors always differ mod 16 (lowest hex).
Rare L≥2 period-hits still miss top.  So period∨top∨low16 covers same-L
same-width.  Cross 1×2 always misses a factor of 16⁴−1 = 255·257.
-/

/-- Low-hex disagreement ⇒ no same-width collision (collision ⇒ full ⇒ mod 16). -/
theorem no_collision_of_low_hex_ne (B L a b : Nat) (hL : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hne :
      ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % 16 ≠
        tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % 16) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  intro hcoll
  have h := (XorTile.digest_collision_iff B L a b hL hw).mp hcoll
  exact hne (by simp only [h])

/-- Period∨top∨low-hex kill (any B, L). -/
theorem no_collision_of_period_or_top_or_low_ne (B L a b : Nat) (hL : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw1 : 1 ≤ hexLen (kappa B L a).toNat)
    (hne :
      ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % periodMod L ≠
          tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % periodMod L ∨
        hexTop ((kappa B L a).toNat ^^^ (kappa B L b).toNat)
            (hexLen (kappa B L a).toNat) ≠
          hexTop (tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat))
            (hexLen (kappa B L a).toNat) ∨
          ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % 16 ≠
            tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % 16) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  rcases hne with h | h | h
  · exact no_collision_of_period_mod_ne B L a b hL hw h
  · exact no_collision_of_top_hex_ne B L a b hL hw hw1 h
  · exact no_collision_of_low_hex_ne B L a b hL hw h

/-- Unified same-L residual predicate. -/
def sameL_unified_residual_ok (B L a b : Nat) : Prop :=
  a = b ∨
    hexLen (kappa B L a).toNat ≠ hexLen (kappa B L b).toNat ∨
      ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % periodMod L ≠
          tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % periodMod L ∨
        hexTop ((kappa B L a).toNat ^^^ (kappa B L b).toNat)
            (hexLen (kappa B L a).toNat) ≠
          hexTop (tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat))
            (hexLen (kappa B L a).toNat) ∨
          ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % 16 ≠
            tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % 16

instance (B L a b : Nat) : Decidable (sameL_unified_residual_ok B L a b) := by
  unfold sameL_unified_residual_ok; infer_instance

theorem sameL_unified_B1L1_slice :
    ((List.range 256).all fun a =>
      (List.range 256).all fun b =>
        decide (sameL_unified_residual_ok 1 1 a b)) = true := by
  native_decide

theorem sameL_unified_B1L1_of_lt (a b : Nat) (ha : a < 256) (hb : b < 256) :
    sameL_unified_residual_ok 1 1 a b := by
  have hall := sameL_unified_B1L1_slice
  have ha' := List.all_eq_true.mp hall a (List.mem_range.mpr ha)
  exact of_decide_eq_true (List.all_eq_true.mp ha' b (List.mem_range.mpr hb))

/-- B=1 L=1: unified residual ⇒ no same-width collision. -/
theorem full_sameL_unified_B1L1_no_collision (a b : Nat)
    (ha : a < 256) (hb : b < 256) (hne : a ≠ b)
    (hw : hexLen (kappa 1 1 a).toNat = hexLen (kappa 1 1 b).toNat)
    (hw1 : 1 ≤ hexLen (kappa 1 1 a).toNat) :
    XorFinite.digest 1 (1, a) ≠ XorFinite.digest 1 (1, b) := by
  have hok := sameL_unified_B1L1_of_lt a b ha hb
  unfold sameL_unified_residual_ok at hok
  rcases hok with h | h | h | h | h
  · exact (hne h).elim
  · exact (h hw).elim
  · exact no_collision_of_period_mod_ne 1 1 a b (by decide) hw h
  · exact no_collision_of_top_hex_ne 1 1 a b (by decide) hw hw1 h
  · exact no_collision_of_low_hex_ne 1 1 a b (by decide) hw h

theorem sameL_unified_B2L2_slice :
    ((List.range 64).all fun a =>
      (List.range 64).all fun b =>
        decide (sameL_unified_residual_ok 2 2 a b)) = true := by
  native_decide

theorem sameL_unified_B2L2_of_lt (a b : Nat) (ha : a < 64) (hb : b < 64) :
    sameL_unified_residual_ok 2 2 a b := by
  have hall := sameL_unified_B2L2_slice
  have ha' := List.all_eq_true.mp hall a (List.mem_range.mpr ha)
  exact of_decide_eq_true (List.all_eq_true.mp ha' b (List.mem_range.mpr hb))

theorem full_sameL_unified_B2L2_no_collision (a b : Nat)
    (ha : a < 64) (hb : b < 64) (hne : a ≠ b)
    (hw : hexLen (kappa 2 2 a).toNat = hexLen (kappa 2 2 b).toNat)
    (hw1 : 1 ≤ hexLen (kappa 2 2 a).toNat) :
    XorFinite.digest 2 (2, a) ≠ XorFinite.digest 2 (2, b) := by
  have hok := sameL_unified_B2L2_of_lt a b ha hb
  unfold sameL_unified_residual_ok at hok
  rcases hok with h | h | h | h | h
  · exact (hne h).elim
  · exact (h hw).elim
  · exact no_collision_of_period_mod_ne 2 2 a b (by decide) hw h
  · exact no_collision_of_top_hex_ne 2 2 a b (by decide) hw hw1 h
  · exact no_collision_of_low_hex_ne 2 2 a b (by decide) hw h

theorem sameL_unified_B2L1_slice :
    ((List.range 128).all fun a =>
      (List.range 128).all fun b =>
        decide (sameL_unified_residual_ok 2 1 a b)) = true := by
  native_decide

theorem sameL_unified_B2L1_of_lt (a b : Nat) (ha : a < 128) (hb : b < 128) :
    sameL_unified_residual_ok 2 1 a b := by
  have hall := sameL_unified_B2L1_slice
  have ha' := List.all_eq_true.mp hall a (List.mem_range.mpr ha)
  exact of_decide_eq_true (List.all_eq_true.mp ha' b (List.mem_range.mpr hb))

theorem full_sameL_unified_B2L1_no_collision (a b : Nat)
    (ha : a < 128) (hb : b < 128) (hne : a ≠ b)
    (hw : hexLen (kappa 2 1 a).toNat = hexLen (kappa 2 1 b).toNat)
    (hw1 : 1 ≤ hexLen (kappa 2 1 a).toNat) :
    XorFinite.digest 2 (1, a) ≠ XorFinite.digest 2 (1, b) := by
  have hok := sameL_unified_B2L1_of_lt a b ha hb
  unfold sameL_unified_residual_ok at hok
  rcases hok with h | h | h | h | h
  · exact (hne h).elim
  · exact (h hw).elim
  · exact no_collision_of_period_mod_ne 2 1 a b (by decide) hw h
  · exact no_collision_of_top_hex_ne 2 1 a b (by decide) hw hw1 h
  · exact no_collision_of_low_hex_ne 2 1 a b (by decide) hw h

/-- If `m ≥ 12` then `hexLen(Qzero m − 1) ≥ 8`. -/
theorem Qzero_hexLen_ge_eight_of_ge_twelve (m : Nat) (h : 12 ≤ m) :
    8 ≤ hexLen (Qzero m - 1) := by
  have hQ : Qzero 12 ≤ Qzero m := Qzero_mono h
  have hle : Qzero 12 - 1 ≤ Qzero m - 1 := Nat.sub_le_sub_right hQ 1
  exact Nat.le_trans Qzero_hexLen_twelve (hexLen_mono hle)

/-- If `m ≥ 14` then `hexLen(Qzero m − 1) ≥ 10`. -/
theorem Qzero_hexLen_ge_ten_of_ge_fourteen (m : Nat) (h : 14 ≤ m) :
    10 ≤ hexLen (Qzero m - 1) := by
  have hQ : Qzero 14 ≤ Qzero m := Qzero_mono h
  have hle : Qzero 14 - 1 ≤ Qzero m - 1 := Nat.sub_le_sub_right hQ 1
  -- Qzero_hexLen_thirteen is 9; need hexLen(Qzero 14 - 1) ≥ 10
  have h14 : 10 ≤ hexLen (Qzero 14 - 1) := by native_decide
  exact Nat.le_trans h14 (hexLen_mono hle)

/-- Full-length B=4: `hexLen κ ≥ 8`. -/
theorem kappa_hexLen_ge_twoL_full_four (n0 : Nat) :
    8 ≤ hexLen (kappa 4 4 n0).toNat := by
  have hm := topFact_full_four_ge_mneed n0
  have hQ := Qzero_hexLen_ge_eight_of_ge_twelve _ hm
  exact Nat.le_trans hQ (kappa_hexLen_ge_Qzero 4 4 n0)

/-- Full-length B=5: `hexLen κ ≥ 10`. -/
theorem kappa_hexLen_ge_twoL_full_five (n0 : Nat) :
    10 ≤ hexLen (kappa 5 5 n0).toNat := by
  have hm := topFact_full_five_ge_mneed n0
  have hQ := Qzero_hexLen_ge_ten_of_ge_fourteen _ hm
  exact Nat.le_trans hQ (kappa_hexLen_ge_Qzero 5 5 n0)

/-- Width-gap residual B=3: L=3 vs L=1 (wider full-length). -/
def width_gap_B3_residual_ok (a b : Nat) : Prop :=
  hexLen (kappa 3 3 a).toNat ≤ hexLen (kappa 3 1 b).toNat ∨
    (kappa 3 3 a).toNat / 16 ^ hexLen (kappa 3 1 b).toNat ≠
        tiledMask 3 a (hexLen (kappa 3 3 a).toNat - hexLen (kappa 3 1 b).toNat) ∨
      XorFinite.digest 3 (3, a) ≠ XorFinite.digest 3 (1, b)

instance (a b : Nat) : Decidable (width_gap_B3_residual_ok a b) := by
  unfold width_gap_B3_residual_ok; infer_instance

theorem width_gap_B3_residual_ok_slice :
    ((List.range 48).all fun a =>
      (List.range 48).all fun b => decide (width_gap_B3_residual_ok a b)) = true := by
  native_decide

theorem width_gap_B3_residual_ok_of_lt (a b : Nat) (ha : a < 48) (hb : b < 48) :
    width_gap_B3_residual_ok a b := by
  have hall := width_gap_B3_residual_ok_slice
  have ha' := List.all_eq_true.mp hall a (List.mem_range.mpr ha)
  exact of_decide_eq_true (List.all_eq_true.mp ha' b (List.mem_range.mpr hb))

theorem full_width_gap_B3_slice_no_collision (a b : Nat)
    (ha : a < 48) (hb : b < 48)
    (hw : hexLen (kappa 3 1 b).toNat < hexLen (kappa 3 3 a).toNat) :
    XorFinite.digest 3 (3, a) ≠ XorFinite.digest 3 (1, b) := by
  have hok := width_gap_B3_residual_ok_of_lt a b ha hb
  unfold width_gap_B3_residual_ok at hok
  rcases hok with h | h | h
  · exact absurd h (Nat.not_le_of_gt hw)
  · exact width_gap_top_ne_no_collision 3 3 a 1 b
      (hexLen (kappa 3 3 a).toNat - hexLen (kappa 3 1 b).toNat)
      (by decide) (by omega) (by omega) (by
        simpa [Nat.sub_sub_self (Nat.le_of_lt hw)] using h)
  · exact h

/-- Cross kill from a CRT-factor miss of the effective period
    (`16^{P/2}±1` with `P = lcm(2L₁,2L₂)`).  A factor miss ⇒ full ≠. -/
theorem no_collision_cross_of_eff_factor_ne (B L₁ L₂ a b : Nat)
    (h1 : L₁ ≠ 0) (h2 : L₂ ≠ 0)
    (hw : hexLen (kappa B L₁ a).toNat = hexLen (kappa B L₂ b).toNat)
    (hne :
      ((kappa B L₁ a).toNat ^^^ (kappa B L₂ b).toNat) % (16 ^ (crossPeriod L₁ L₂ / 2) - 1) ≠
          (tiledMask L₁ a (hexLen (kappa B L₁ a).toNat) ^^^
            tiledMask L₂ b (hexLen (kappa B L₁ a).toNat))
            % (16 ^ (crossPeriod L₁ L₂ / 2) - 1) ∨
        ((kappa B L₁ a).toNat ^^^ (kappa B L₂ b).toNat) % (16 ^ (crossPeriod L₁ L₂ / 2) + 1) ≠
          (tiledMask L₁ a (hexLen (kappa B L₁ a).toNat) ^^^
            tiledMask L₂ b (hexLen (kappa B L₁ a).toNat))
            % (16 ^ (crossPeriod L₁ L₂ / 2) + 1)) :
    XorFinite.digest B (L₁, a) ≠ XorFinite.digest B (L₂, b) := by
  intro hcoll
  have hiff :=
    (digest_collision_iff_cross_same_width B L₁ L₂ a b h1 h2 hw).mp hcoll
  rcases hne with h | h
  · exact h (by simp only [hiff])
  · exact h (by simp only [hiff])

/-- Cross 1×2 factor residual (B=3): miss 255 or 257. -/
def cross_one_two_factor_residual_ok (a b : Nat) : Prop :=
  hexLen (kappa 3 1 a).toNat ≠ hexLen (kappa 3 2 b).toNat ∨
    ((kappa 3 1 a).toNat ^^^ (kappa 3 2 b).toNat) % 255 ≠
        (tiledMask 1 a (hexLen (kappa 3 1 a).toNat) ^^^
          tiledMask 2 b (hexLen (kappa 3 1 a).toNat)) % 255 ∨
      ((kappa 3 1 a).toNat ^^^ (kappa 3 2 b).toNat) % 257 ≠
        (tiledMask 1 a (hexLen (kappa 3 1 a).toNat) ^^^
          tiledMask 2 b (hexLen (kappa 3 1 a).toNat)) % 257

instance (a b : Nat) : Decidable (cross_one_two_factor_residual_ok a b) := by
  unfold cross_one_two_factor_residual_ok; infer_instance

theorem cross_one_two_factor_residual_ok_slice :
    ((List.range 64).all fun a =>
      (List.range 64).all fun b =>
        decide (cross_one_two_factor_residual_ok a b)) = true := by
  native_decide

theorem cross_one_two_factor_residual_ok_of_lt (a b : Nat)
    (ha : a < 64) (hb : b < 64) :
    cross_one_two_factor_residual_ok a b := by
  have hall := cross_one_two_factor_residual_ok_slice
  have ha' := List.all_eq_true.mp hall a (List.mem_range.mpr ha)
  exact of_decide_eq_true (List.all_eq_true.mp ha' b (List.mem_range.mpr hb))

theorem full_cross_one_two_factor_slice_no_collision (a b : Nat)
    (ha : a < 64) (hb : b < 64)
    (hw : hexLen (kappa 3 1 a).toNat = hexLen (kappa 3 2 b).toNat) :
    XorFinite.digest 3 (1, a) ≠ XorFinite.digest 3 (2, b) := by
  have hok := cross_one_two_factor_residual_ok_of_lt a b ha hb
  unfold cross_one_two_factor_residual_ok at hok
  rcases hok with h | h | h
  · exact (h hw).elim
  · -- crossPeriod 1 2 = 4, so P/2 = 2, 16^2-1=255
    exact no_collision_cross_of_eff_factor_ne 3 1 2 a b (by decide) (by decide) hw
      (Or.inl (by simpa [crossPeriod_one_two] using h))
  · exact no_collision_cross_of_eff_factor_ne 3 1 2 a b (by decide) (by decide) hw
      (Or.inr (by simpa [crossPeriod_one_two] using h))

/-! ### 6aj. hexLen threshold, Q₀≥m!, w≥2L from fact, L=1 odd-nibble
Probe: `m_need(L)` is the least `m` with `m! ≥ 16^{2L−1}`; since `m≥3` never
equals a power of 16, that forces `hexLen(Q₀−1)≥2L`.  L=1 survivors with
even κ miss low hex whenever `(a⊕b)%16` is odd.
-/

/-- If `16^{k-1} ≤ n` and `1 ≤ k` then `k ≤ hexLen n`. -/
theorem hexLen_ge_of_pow {n k : Nat} (hk : 1 ≤ k) (h : 16 ^ (k - 1) ≤ n) :
    k ≤ hexLen n := by
  apply Nat.le_of_not_gt
  intro hgt
  have hlt : hexLen n ≤ k - 1 := by omega
  have hbound := lt_hexLen n
  have hpow : 16 ^ hexLen n ≤ 16 ^ (k - 1) := Nat.pow_le_pow_right (by decide) hlt
  exact absurd (Nat.lt_of_lt_of_le hbound (Nat.le_trans hpow h)) (Nat.lt_irrefl _)

/-- `Qzero m ≥ fact m` for `m ≥ 1` (false at 0: Q₀0=0 < 0!=1). -/
theorem Qzero_ge_fact : ∀ m, 1 ≤ m → fact m ≤ Qzero m
  | 0, h => by cases h
  | m + 1, _ => by
    simp only [Qzero_eq_sumFact, sumFact]
    omega

/-- `3 ∣ fact (k + 3)`. -/
theorem three_dvd_fact : ∀ k, 3 ∣ fact (k + 3)
  | 0 => ⟨2, rfl⟩
  | k + 1 => Nat.dvd_trans (three_dvd_fact k) (Nat.dvd_mul_left _ _)

/-- `3 ∣ fact m` for `m ≥ 3`. -/
theorem three_dvd_fact_of_ge (m : Nat) (hm : 3 ≤ m) : 3 ∣ fact m := by
  obtain ⟨k, rfl⟩ : ∃ k, m = k + 3 := ⟨m - 3, by omega⟩
  exact three_dvd_fact k

/-- `16^k ≡ 1 (mod 3)`. -/
theorem sixteen_pow_mod_three : ∀ k, 16 ^ k % 3 = 1
  | 0 => rfl
  | k + 1 => by
    rw [Nat.pow_succ, Nat.mul_mod, sixteen_pow_mod_three k]

/-- `m! ≠ 16^k` for `m ≥ 3` (left side divisible by 3, right side ≡ 1 mod 3). -/
theorem fact_ne_pow_sixteen (m k : Nat) (hm : 3 ≤ m) : fact m ≠ 16 ^ k := by
  intro h
  have h3 := three_dvd_fact_of_ge m hm
  have hmod : fact m % 3 = 0 := Nat.mod_eq_zero_of_dvd h3
  rw [h, sixteen_pow_mod_three] at hmod
  cases hmod

/-- If `16^{2L−1} ≤ fact m` and `1 ≤ L` then `2L ≤ hexLen(Qzero m − 1)`. -/
theorem hexLen_Qzero_ge_twoL_of_fact_ge (m L : Nat) (hL : 1 ≤ L)
    (hm3 : 3 ≤ m) (h : 16 ^ (2 * L - 1) ≤ fact m) :
    2 * L ≤ hexLen (Qzero m - 1) := by
  have hne := fact_ne_pow_sixteen m (2 * L - 1) hm3
  have hlt : 16 ^ (2 * L - 1) < fact m := Nat.lt_of_le_of_ne h hne.symm
  have hfact : 16 ^ (2 * L - 1) ≤ fact m - 1 := by omega
  have hq : fact m ≤ Qzero m := Qzero_ge_fact m (by omega)
  have hQ : fact m - 1 ≤ Qzero m - 1 := Nat.sub_le_sub_right hq 1
  have hpow : 16 ^ (2 * L - 1) ≤ Qzero m - 1 := Nat.le_trans hfact hQ
  have : 1 ≤ 2 * L := by omega
  exact hexLen_ge_of_pow this hpow

/-- Full-length style: if `16^{2L−1} ≤ fact(topFact N)` then `hexLen κ ≥ 2L`. -/
theorem kappa_hexLen_ge_twoL_of_fact_ge (B L n0 : Nat) (hL : 1 ≤ L)
    (hm3 : 3 ≤ topFact (blockInt B L n0))
    (h : 16 ^ (2 * L - 1) ≤ fact (topFact (blockInt B L n0))) :
    2 * L ≤ hexLen (kappa B L n0).toNat := by
  have hQ := hexLen_Qzero_ge_twoL_of_fact_ge _ L hL hm3 h
  exact Nat.le_trans hQ (kappa_hexLen_ge_Qzero B L n0)

/-- `m_need` block bounds: `fact(m_need(B)) ≤ B·256^B`. -/
theorem fact_mneed_le_block_six : fact 16 ≤ 6 * 256 ^ 6 := by native_decide
theorem fact_mneed_le_block_seven : fact 18 ≤ 7 * 256 ^ 7 := by native_decide
theorem fact_mneed_le_block_eight : fact 20 ≤ 8 * 256 ^ 8 := by native_decide
theorem fact_mneed_le_block_nine : fact 22 ≤ 9 * 256 ^ 9 := by native_decide
theorem fact_mneed_le_block_ten : fact 24 ≤ 10 * 256 ^ 10 := by native_decide
theorem fact_mneed_le_block_eleven : fact 26 ≤ 11 * 256 ^ 11 := by native_decide
theorem fact_mneed_le_block_twelve : fact 27 ≤ 12 * 256 ^ 12 := by native_decide

theorem topFact_full_six_ge_mneed (n0 : Nat) :
    16 ≤ topFact (blockInt 6 6 n0) :=
  topFact_ge_of_fact_le _ 16 (Nat.le_trans fact_mneed_le_block_six (blockInt_full_ge 6 n0))

theorem topFact_full_seven_ge_mneed (n0 : Nat) :
    18 ≤ topFact (blockInt 7 7 n0) :=
  topFact_ge_of_fact_le _ 18 (Nat.le_trans fact_mneed_le_block_seven (blockInt_full_ge 7 n0))

theorem topFact_full_eight_ge_mneed (n0 : Nat) :
    20 ≤ topFact (blockInt 8 8 n0) :=
  topFact_ge_of_fact_le _ 20 (Nat.le_trans fact_mneed_le_block_eight (blockInt_full_ge 8 n0))

/-- `16^{2L−1} ≤ fact(2L+4)` thresholds used by m_need ≤ 2L+4 (certified small L). -/
theorem pow_twoL_le_fact_mneed_one : 16 ^ (2 * 1 - 1) ≤ fact 4 := by native_decide
theorem pow_twoL_le_fact_mneed_two : 16 ^ (2 * 2 - 1) ≤ fact 7 := by native_decide
theorem pow_twoL_le_fact_mneed_three : 16 ^ (2 * 3 - 1) ≤ fact 10 := by native_decide
theorem pow_twoL_le_fact_mneed_four : 16 ^ (2 * 4 - 1) ≤ fact 12 := by native_decide
theorem pow_twoL_le_fact_mneed_five : 16 ^ (2 * 5 - 1) ≤ fact 14 := by native_decide
theorem pow_twoL_le_fact_mneed_six : 16 ^ (2 * 6 - 1) ≤ fact 16 := by native_decide
theorem pow_twoL_le_fact_mneed_seven : 16 ^ (2 * 7 - 1) ≤ fact 18 := by native_decide
theorem pow_twoL_le_fact_mneed_eight : 16 ^ (2 * 8 - 1) ≤ fact 20 := by native_decide

/-- Full-length B=1 via fact-threshold chain. -/
theorem kappa_hexLen_ge_twoL_full_one_of_fact (n0 : Nat) :
    2 ≤ hexLen (kappa 1 1 n0).toNat := by
  have hm := topFact_full_one_ge_mneed n0
  have hfact : 16 ^ (2 * 1 - 1) ≤ fact (topFact (blockInt 1 1 n0)) :=
    Nat.le_trans pow_twoL_le_fact_mneed_one (fact_le_of_le (by decide) hm)
  exact kappa_hexLen_ge_twoL_of_fact_ge 1 1 n0 (by decide) (by omega) hfact

/-- Full-length B=6 via fact-threshold chain. -/
theorem kappa_hexLen_ge_twoL_full_six (n0 : Nat) :
    12 ≤ hexLen (kappa 6 6 n0).toNat := by
  have hm := topFact_full_six_ge_mneed n0
  have hfact : 16 ^ (2 * 6 - 1) ≤ fact (topFact (blockInt 6 6 n0)) :=
    Nat.le_trans pow_twoL_le_fact_mneed_six (fact_le_of_le (by decide) hm)
  exact kappa_hexLen_ge_twoL_of_fact_ge 6 6 n0 (by decide) (by omega) hfact

/-- Full-length B=7 via fact-threshold chain. -/
theorem kappa_hexLen_ge_twoL_full_seven (n0 : Nat) :
    14 ≤ hexLen (kappa 7 7 n0).toNat := by
  have hm := topFact_full_seven_ge_mneed n0
  have hfact : 16 ^ (2 * 7 - 1) ≤ fact (topFact (blockInt 7 7 n0)) :=
    Nat.le_trans pow_twoL_le_fact_mneed_seven (fact_le_of_le (by decide) hm)
  exact kappa_hexLen_ge_twoL_of_fact_ge 7 7 n0 (by decide) (by omega) hfact

/-- Full-length B=8 via fact-threshold chain. -/
theorem kappa_hexLen_ge_twoL_full_eight (n0 : Nat) :
    16 ≤ hexLen (kappa 8 8 n0).toNat := by
  have hm := topFact_full_eight_ge_mneed n0
  have hfact : 16 ^ (2 * 8 - 1) ≤ fact (topFact (blockInt 8 8 n0)) :=
    Nat.le_trans pow_twoL_le_fact_mneed_eight (fact_le_of_le (by decide) hm)
  exact kappa_hexLen_ge_twoL_of_fact_ge 8 8 n0 (by decide) (by omega) hfact

/-- L=1 even width: lowest hex digit of the tile is the low nibble (w < 32). -/
theorem tiledMask_one_mod_sixteen_even_w_decide :
    ((List.range 256).all fun n =>
      (List.range 16).all fun t =>
        decide (
          let w := 2 * (t + 1)
          tiledMask 1 n w % 16 = n % 16)) = true := by
  native_decide

theorem tiledMask_one_mod_sixteen_even_w (n w : Nat) (hn : n < 256) (hw : w < 32)
    (he : w % 2 = 0) (hw0 : 0 < w) :
    tiledMask 1 n w % 16 = n % 16 := by
  have hall := tiledMask_one_mod_sixteen_even_w_decide
  obtain ⟨u, hu⟩ : ∃ u, w = 2 * u := ⟨w / 2, by omega⟩
  have hu0 : 0 < u := by omega
  obtain ⟨t, ht⟩ : ∃ t, u = t + 1 := ⟨u - 1, by omega⟩
  have hwt : w = 2 * (t + 1) := by rw [hu, ht]
  have htbound : t < 16 := by omega
  have hn' := List.all_eq_true.mp hall n (List.mem_range.mpr hn)
  have hw' := List.all_eq_true.mp hn' t (List.mem_range.mpr htbound)
  simpa [hwt] using of_decide_eq_true hw'

/-- L=1: even κ pair + odd low bit of `a⊕b` ⇒ low-hex miss ⇒ no collision. -/
theorem no_collision_L1_odd_xor_low_of_even_kappa (B a b : Nat)
    (ha : a < 256) (hb : b < 256)
    (hw : hexLen (kappa B 1 a).toNat = hexLen (kappa B 1 b).toNat)
    (hw0 : 0 < hexLen (kappa B 1 a).toNat)
    (hw32 : hexLen (kappa B 1 a).toNat < 32)
    (he : hexLen (kappa B 1 a).toNat % 2 = 0)
    (hκa : (kappa B 1 a).toNat % 2 = 0)
    (hκb : (kappa B 1 b).toNat % 2 = 0)
    (hodd : (a ^^^ b) % 2 = 1) :
    XorFinite.digest B (1, a) ≠ XorFinite.digest B (1, b) := by
  apply no_collision_of_low_hex_ne B 1 a b (by decide) hw
  have h256 : (256 : Nat) = 2 ^ 8 := by decide
  have hx : a ^^^ b < 256 := Nat.xor_lt_two_pow (h256 ▸ ha) (h256 ▸ hb)
  have hT : tiledMask 1 (a ^^^ b) (hexLen (kappa B 1 a).toNat) % 16
      = (a ^^^ b) % 16 :=
    tiledMask_one_mod_sixteen_even_w (a ^^^ b) _ hx hw32 he hw0
  have h2 : ((kappa B 1 a).toNat ^^^ (kappa B 1 b).toNat) % 2 = 0 := by
    rw [show (2 : Nat) = 2 ^ 1 from rfl, Nat.xor_mod_two_pow,
      ← show (2 : Nat) = 2 ^ 1 from rfl, hκa, hκb, Nat.xor_zero]
  have hodd16 : (a ^^^ b) % 16 % 2 = 1 := by omega
  have hxe : ((kappa B 1 a).toNat ^^^ (kappa B 1 b).toNat) % 16 % 2 = 0 := by omega
  have hTo : tiledMask 1 (a ^^^ b) (hexLen (kappa B 1 a).toNat) % 16 % 2 = 1 := by
    rw [hT]; exact hodd16
  omega

/-- Unified same-L residual B=3 L=3 slice. -/
theorem sameL_unified_B3L3_slice :
    ((List.range 32).all fun a =>
      (List.range 32).all fun b =>
        decide (sameL_unified_residual_ok 3 3 a b)) = true := by
  native_decide

theorem sameL_unified_B3L3_of_lt (a b : Nat) (ha : a < 32) (hb : b < 32) :
    sameL_unified_residual_ok 3 3 a b := by
  have hall := sameL_unified_B3L3_slice
  have ha' := List.all_eq_true.mp hall a (List.mem_range.mpr ha)
  exact of_decide_eq_true (List.all_eq_true.mp ha' b (List.mem_range.mpr hb))

theorem full_sameL_unified_B3L3_no_collision (a b : Nat)
    (ha : a < 32) (hb : b < 32) (hne : a ≠ b)
    (hw : hexLen (kappa 3 3 a).toNat = hexLen (kappa 3 3 b).toNat)
    (hw1 : 1 ≤ hexLen (kappa 3 3 a).toNat) :
    XorFinite.digest 3 (3, a) ≠ XorFinite.digest 3 (3, b) := by
  have hok := sameL_unified_B3L3_of_lt a b ha hb
  unfold sameL_unified_residual_ok at hok
  rcases hok with h | h | h | h | h
  · exact (hne h).elim
  · exact (h hw).elim
  · exact no_collision_of_period_mod_ne 3 3 a b (by decide) hw h
  · exact no_collision_of_top_hex_ne 3 3 a b (by decide) hw hw1 h
  · exact no_collision_of_low_hex_ne 3 3 a b (by decide) hw h

/-! ### 6ak. mNeed packaging, odd-w L=1, unified B3, cross 1×3 CRT
Probe: `mNeed L` (= least m with `16^{2L−1}≤m!`) always ≤ `2L+4`, and
`fact(mNeed L) ≤ L·256^L` in checked range — so full-length w≥2L reduces to
that block inequality.  Odd width L=1 tile ends with the high nibble.
-/

/-- Least `m` with `16^{2L−1} ≤ fact m`, searched up to `2L+4` (always enough). -/
def mNeed (L : Nat) : Nat :=
  go 1 (2 * L + 4)
where
  go (m fuel : Nat) : Nat :=
    match fuel with
    | 0 => m
    | fuel + 1 =>
      if 16 ^ (2 * L - 1) ≤ fact m then m else go (m + 1) fuel

theorem mNeed_go_le (L : Nat) : ∀ m fuel, mNeed.go L m fuel ≤ m + fuel
  | m, 0 => Nat.le_refl _
  | m, fuel + 1 => by
    simp only [mNeed.go]
    split
    · exact Nat.le_add_right _ _
    · exact Nat.le_trans (mNeed_go_le L (m + 1) fuel) (by omega)

/-- `mNeed L ≤ 2L + 5` (search ceiling; with thr-witness it lands ≤ 2L+4). -/
theorem mNeed_le (L : Nat) : mNeed L ≤ 2 * L + 5 := by
  have h := mNeed_go_le L 1 (2 * L + 4)
  simpa [mNeed] using Nat.le_trans h (by omega)

theorem mNeed_go_spec (L : Nat) :
    ∀ m fuel, 16 ^ (2 * L - 1) ≤ fact (m + fuel) →
      16 ^ (2 * L - 1) ≤ fact (mNeed.go L m fuel)
  | m, 0, h => h
  | m, fuel + 1, h => by
    simp only [mNeed.go]
    split
    · assumption
    · next hne =>
      apply mNeed_go_spec L (m + 1) fuel
      -- fact(m+1+fuel) = fact(m+(fuel+1))
      have heq : m + 1 + fuel = m + (fuel + 1) := by omega
      rwa [heq]

/-- Threshold: `16^{2L−1} ≤ fact (mNeed L)` when fuel covers a witness. -/
theorem mNeed_spec (L : Nat) (hL : 1 ≤ L)
    (hwit : 16 ^ (2 * L - 1) ≤ fact (2 * L + 4)) :
    16 ^ (2 * L - 1) ≤ fact (mNeed L) := by
  have hfuel : 16 ^ (2 * L - 1) ≤ fact (1 + (2 * L + 4)) :=
    Nat.le_trans hwit (fact_le_of_le (by omega) (by omega))
  simpa [mNeed] using mNeed_go_spec L 1 (2 * L + 4) hfuel

/-- Everything strictly below the search result fails the threshold. -/
theorem mNeed_go_minimal (L : Nat) :
    ∀ m fuel k, k < mNeed.go L m fuel → k < m ∨ fact k < 16 ^ (2 * L - 1)
  | m, 0, k, hk => Or.inl (by simp only [mNeed.go] at hk; exact hk)
  | m, fuel + 1, k, hk => by
    simp only [mNeed.go] at hk
    split at hk
    · next hthr =>
      -- go returned m, so k < m
      exact Or.inl hk
    · next hne =>
      have hne' : fact m < 16 ^ (2 * L - 1) := Nat.lt_of_not_ge hne
      rcases Nat.lt_or_ge k m with hkm | hmk
      · exact Or.inl hkm
      · have hk' : k < mNeed.go L (m + 1) fuel := hk
        rcases mNeed_go_minimal L (m + 1) fuel k hk' with h | h
        · have : k = m := by omega
          subst this; exact Or.inr hne'
        · exact Or.inr h

/-- `mNeed` is a least witness: anything smaller fails the threshold. -/
theorem mNeed_minimal (L k : Nat) (hL : 1 ≤ L) (hk : k < mNeed L) :
    fact k < 16 ^ (2 * L - 1) := by
  have h := mNeed_go_minimal L 1 (2 * L + 4) k (by simpa [mNeed] using hk)
  rcases h with h | h
  · have hk0 : k = 0 := by omega
    subst hk0
    have hpow : 16 ≤ 16 ^ (2 * L - 1) :=
      Nat.le_trans (by decide : 16 ≤ 16 ^ 1)
        (Nat.pow_le_pow_right (by decide : 0 < (16 : Nat)) (by omega : 1 ≤ 2 * L - 1))
    simp only [fact]
    omega
  · exact h

/-- Full-length w≥2L from an `m`-witness: thr + `m ≤ topFact`. -/
theorem kappa_hexLen_ge_twoL_of_mneed (B L n0 m : Nat) (hL : 1 ≤ L)
    (hm3 : 3 ≤ m) (hthr : 16 ^ (2 * L - 1) ≤ fact m)
    (hle : m ≤ topFact (blockInt B L n0)) :
    2 * L ≤ hexLen (kappa B L n0).toNat := by
  have hfact : 16 ^ (2 * L - 1) ≤ fact (topFact (blockInt B L n0)) :=
    Nat.le_trans hthr (fact_le_of_le (by omega) hle)
  exact kappa_hexLen_ge_twoL_of_fact_ge B L n0 hL (by omega) hfact

/-- Full-length block bound ⇒ `m ≤ topFact`. -/
theorem topFact_full_ge_of_fact_block (B n0 m : Nat)
    (h : fact m ≤ B * 256 ^ B) :
    m ≤ topFact (blockInt B B n0) :=
  topFact_ge_of_fact_le _ m (Nat.le_trans h (blockInt_full_ge B n0))

/-- Witness thresholds `16^{2L−1} ≤ fact(2L+4)` (mNeed fuel ceiling). -/
theorem pow_twoL_le_fact_add4_one : 16 ^ (2 * 1 - 1) ≤ fact (2 * 1 + 4) := by native_decide
theorem pow_twoL_le_fact_add4_two : 16 ^ (2 * 2 - 1) ≤ fact (2 * 2 + 4) := by native_decide
theorem pow_twoL_le_fact_add4_three : 16 ^ (2 * 3 - 1) ≤ fact (2 * 3 + 4) := by native_decide
theorem pow_twoL_le_fact_add4_nine : 16 ^ (2 * 9 - 1) ≤ fact (2 * 9 + 4) := by native_decide
theorem pow_twoL_le_fact_add4_ten : 16 ^ (2 * 10 - 1) ≤ fact (2 * 10 + 4) := by native_decide
theorem pow_twoL_le_fact_add4_eleven : 16 ^ (2 * 11 - 1) ≤ fact (2 * 11 + 4) := by native_decide
theorem pow_twoL_le_fact_add4_twelve : 16 ^ (2 * 12 - 1) ≤ fact (2 * 12 + 4) := by native_decide

/-- Exact mNeed block bounds (the all-B residual). -/
theorem fact_mNeed_le_block_one : fact (mNeed 1) ≤ 1 * 256 ^ 1 := by native_decide
theorem fact_mNeed_le_block_two : fact (mNeed 2) ≤ 2 * 256 ^ 2 := by native_decide
theorem fact_mNeed_le_block_three : fact (mNeed 3) ≤ 3 * 256 ^ 3 := by native_decide
theorem fact_mNeed_le_block_four : fact (mNeed 4) ≤ 4 * 256 ^ 4 := by native_decide
theorem fact_mNeed_le_block_five : fact (mNeed 5) ≤ 5 * 256 ^ 5 := by native_decide
theorem fact_mNeed_le_block_nine : fact (mNeed 9) ≤ 9 * 256 ^ 9 := by native_decide
theorem fact_mNeed_le_block_ten : fact (mNeed 10) ≤ 10 * 256 ^ 10 := by native_decide
theorem fact_mNeed_le_block_eleven : fact (mNeed 11) ≤ 11 * 256 ^ 11 := by native_decide
theorem fact_mNeed_le_block_twelve : fact (mNeed 12) ≤ 12 * 256 ^ 12 := by native_decide
theorem fact_mNeed_le_block_thirteen : fact (mNeed 13) ≤ 13 * 256 ^ 13 := by native_decide
theorem fact_mNeed_le_block_fourteen : fact (mNeed 14) ≤ 14 * 256 ^ 14 := by native_decide
theorem fact_mNeed_le_block_fifteen : fact (mNeed 15) ≤ 15 * 256 ^ 15 := by native_decide
theorem fact_mNeed_le_block_sixteen : fact (mNeed 16) ≤ 16 * 256 ^ 16 := by native_decide

/-- Full-length B=9 via mNeed packaging. -/
theorem kappa_hexLen_ge_twoL_full_nine (n0 : Nat) :
    18 ≤ hexLen (kappa 9 9 n0).toNat := by
  have hthr : 16 ^ (2 * 9 - 1) ≤ fact (mNeed 9) :=
    mNeed_spec 9 (by decide) pow_twoL_le_fact_add4_nine
  have hle := topFact_full_ge_of_fact_block 9 n0 (mNeed 9) fact_mNeed_le_block_nine
  have hm3 : 3 ≤ mNeed 9 := by native_decide
  exact kappa_hexLen_ge_twoL_of_mneed 9 9 n0 (mNeed 9) (by decide) hm3 hthr hle

theorem kappa_hexLen_ge_twoL_full_ten (n0 : Nat) :
    20 ≤ hexLen (kappa 10 10 n0).toNat := by
  have hthr : 16 ^ (2 * 10 - 1) ≤ fact (mNeed 10) :=
    mNeed_spec 10 (by decide) pow_twoL_le_fact_add4_ten
  have hle := topFact_full_ge_of_fact_block 10 n0 (mNeed 10) fact_mNeed_le_block_ten
  have hm3 : 3 ≤ mNeed 10 := by native_decide
  exact kappa_hexLen_ge_twoL_of_mneed 10 10 n0 (mNeed 10) (by decide) hm3 hthr hle

theorem kappa_hexLen_ge_twoL_full_twelve (n0 : Nat) :
    24 ≤ hexLen (kappa 12 12 n0).toNat := by
  have hthr : 16 ^ (2 * 12 - 1) ≤ fact (mNeed 12) :=
    mNeed_spec 12 (by decide) pow_twoL_le_fact_add4_twelve
  have hle := topFact_full_ge_of_fact_block 12 n0 (mNeed 12) fact_mNeed_le_block_twelve
  have hm3 : 3 ≤ mNeed 12 := by native_decide
  exact kappa_hexLen_ge_twoL_of_mneed 12 12 n0 (mNeed 12) (by decide) hm3 hthr hle

theorem kappa_hexLen_ge_twoL_full_sixteen (n0 : Nat) :
    32 ≤ hexLen (kappa 16 16 n0).toNat := by
  have hwit : 16 ^ (2 * 16 - 1) ≤ fact (2 * 16 + 4) := by native_decide
  have hthr : 16 ^ (2 * 16 - 1) ≤ fact (mNeed 16) := mNeed_spec 16 (by decide) hwit
  have hle := topFact_full_ge_of_fact_block 16 n0 (mNeed 16) fact_mNeed_le_block_sixteen
  have hm3 : 3 ≤ mNeed 16 := by native_decide
  exact kappa_hexLen_ge_twoL_of_mneed 16 16 n0 (mNeed 16) (by decide) hm3 hthr hle

/-- L=1 odd width: lowest hex digit is the high nibble (w < 32). -/
theorem tiledMask_one_mod_sixteen_odd_w_decide :
    ((List.range 256).all fun n =>
      (List.range 16).all fun t =>
        decide (
          let w := 2 * t + 1
          tiledMask 1 n w % 16 = (n / 16) % 16)) = true := by
  native_decide

theorem tiledMask_one_mod_sixteen_odd_w (n w : Nat) (hn : n < 256) (hw : w < 32)
    (ho : w % 2 = 1) :
    tiledMask 1 n w % 16 = (n / 16) % 16 := by
  have hall := tiledMask_one_mod_sixteen_odd_w_decide
  obtain ⟨t, ht⟩ : ∃ t, w = 2 * t + 1 := ⟨w / 2, by omega⟩
  have htbound : t < 16 := by omega
  have hn' := List.all_eq_true.mp hall n (List.mem_range.mpr hn)
  have hw' := List.all_eq_true.mp hn' t (List.mem_range.mpr htbound)
  simpa [ht] using of_decide_eq_true hw'

/-- Unified same-L residual B=3 L=1. -/
theorem sameL_unified_B3L1_slice :
    ((List.range 64).all fun a =>
      (List.range 64).all fun b =>
        decide (sameL_unified_residual_ok 3 1 a b)) = true := by
  native_decide

theorem sameL_unified_B3L1_of_lt (a b : Nat) (ha : a < 64) (hb : b < 64) :
    sameL_unified_residual_ok 3 1 a b := by
  have hall := sameL_unified_B3L1_slice
  have ha' := List.all_eq_true.mp hall a (List.mem_range.mpr ha)
  exact of_decide_eq_true (List.all_eq_true.mp ha' b (List.mem_range.mpr hb))

theorem full_sameL_unified_B3L1_no_collision (a b : Nat)
    (ha : a < 64) (hb : b < 64) (hne : a ≠ b)
    (hw : hexLen (kappa 3 1 a).toNat = hexLen (kappa 3 1 b).toNat)
    (hw1 : 1 ≤ hexLen (kappa 3 1 a).toNat) :
    XorFinite.digest 3 (1, a) ≠ XorFinite.digest 3 (1, b) := by
  have hok := sameL_unified_B3L1_of_lt a b ha hb
  unfold sameL_unified_residual_ok at hok
  rcases hok with h | h | h | h | h
  · exact (hne h).elim
  · exact (h hw).elim
  · exact no_collision_of_period_mod_ne 3 1 a b (by decide) hw h
  · exact no_collision_of_top_hex_ne 3 1 a b (by decide) hw hw1 h
  · exact no_collision_of_low_hex_ne 3 1 a b (by decide) hw h

/-- Unified same-L residual B=3 L=2. -/
theorem sameL_unified_B3L2_slice :
    ((List.range 48).all fun a =>
      (List.range 48).all fun b =>
        decide (sameL_unified_residual_ok 3 2 a b)) = true := by
  native_decide

theorem sameL_unified_B3L2_of_lt (a b : Nat) (ha : a < 48) (hb : b < 48) :
    sameL_unified_residual_ok 3 2 a b := by
  have hall := sameL_unified_B3L2_slice
  have ha' := List.all_eq_true.mp hall a (List.mem_range.mpr ha)
  exact of_decide_eq_true (List.all_eq_true.mp ha' b (List.mem_range.mpr hb))

theorem full_sameL_unified_B3L2_no_collision (a b : Nat)
    (ha : a < 48) (hb : b < 48) (hne : a ≠ b)
    (hw : hexLen (kappa 3 2 a).toNat = hexLen (kappa 3 2 b).toNat)
    (hw1 : 1 ≤ hexLen (kappa 3 2 a).toNat) :
    XorFinite.digest 3 (2, a) ≠ XorFinite.digest 3 (2, b) := by
  have hok := sameL_unified_B3L2_of_lt a b ha hb
  unfold sameL_unified_residual_ok at hok
  rcases hok with h | h | h | h | h
  · exact (hne h).elim
  · exact (h hw).elim
  · exact no_collision_of_period_mod_ne 3 2 a b (by decide) hw h
  · exact no_collision_of_top_hex_ne 3 2 a b (by decide) hw hw1 h
  · exact no_collision_of_low_hex_ne 3 2 a b (by decide) hw h

/-- Cross 1×3 CRT-factor residual (4095 ∨ 4097). -/
def cross_one_three_factor_residual_ok (a b : Nat) : Prop :=
  hexLen (kappa 3 1 a).toNat ≠ hexLen (kappa 3 3 b).toNat ∨
    ((kappa 3 1 a).toNat ^^^ (kappa 3 3 b).toNat) % 4095 ≠
        (tiledMask 1 a (hexLen (kappa 3 1 a).toNat) ^^^
          tiledMask 3 b (hexLen (kappa 3 1 a).toNat)) % 4095 ∨
      ((kappa 3 1 a).toNat ^^^ (kappa 3 3 b).toNat) % 4097 ≠
        (tiledMask 1 a (hexLen (kappa 3 1 a).toNat) ^^^
          tiledMask 3 b (hexLen (kappa 3 1 a).toNat)) % 4097

instance (a b : Nat) : Decidable (cross_one_three_factor_residual_ok a b) := by
  unfold cross_one_three_factor_residual_ok; infer_instance

theorem cross_one_three_factor_residual_ok_slice :
    ((List.range 48).all fun a =>
      (List.range 48).all fun b =>
        decide (cross_one_three_factor_residual_ok a b)) = true := by
  native_decide

theorem cross_one_three_factor_residual_ok_of_lt (a b : Nat)
    (ha : a < 48) (hb : b < 48) :
    cross_one_three_factor_residual_ok a b := by
  have hall := cross_one_three_factor_residual_ok_slice
  have ha' := List.all_eq_true.mp hall a (List.mem_range.mpr ha)
  exact of_decide_eq_true (List.all_eq_true.mp ha' b (List.mem_range.mpr hb))

theorem full_cross_one_three_factor_slice_no_collision (a b : Nat)
    (ha : a < 48) (hb : b < 48)
    (hw : hexLen (kappa 3 1 a).toNat = hexLen (kappa 3 3 b).toNat) :
    XorFinite.digest 3 (1, a) ≠ XorFinite.digest 3 (3, b) := by
  have hok := cross_one_three_factor_residual_ok_of_lt a b ha hb
  unfold cross_one_three_factor_residual_ok at hok
  rcases hok with h | h | h
  · exact (h hw).elim
  · -- crossPeriod 1 3 = 6, P/2 = 3, 16^3-1=4095
    exact no_collision_cross_of_eff_factor_ne 3 1 3 a b (by decide) (by decide) hw
      (Or.inl (by simpa [crossPeriod_one_three] using h))
  · exact no_collision_cross_of_eff_factor_ne 3 1 3 a b (by decide) (by decide) hw
      (Or.inr (by simpa [crossPeriod_one_three] using h))

/-- Residual Prop ⇒ no same-L same-width collision (all B, L). -/
theorem no_collision_of_sameL_unified (B L a b : Nat) (hL : L ≠ 0)
    (hne : a ≠ b)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw1 : 1 ≤ hexLen (kappa B L a).toNat)
    (hok : sameL_unified_residual_ok B L a b) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  unfold sameL_unified_residual_ok at hok
  rcases hok with h | h | h | h | h
  · exact (hne h).elim
  · exact (h hw).elim
  · exact no_collision_of_period_mod_ne B L a b hL hw h
  · exact no_collision_of_top_hex_ne B L a b hL hw hw1 h
  · exact no_collision_of_low_hex_ne B L a b hL hw h

/-- Two factorial steps: `fact n * (n+1) * (n+2) = fact (n+2)`. -/
theorem fact_mul_succ_succ (n : Nat) :
    fact n * (n + 1) * (n + 2) = fact (n + 2) := by
  simp only [fact, Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]

/-- `16^{2L−1} ≤ fact(2L+4)` for all `L ≥ 1`. -/
theorem pow_twoL_le_fact_add4 : ∀ L, 1 ≤ L → 16 ^ (2 * L - 1) ≤ fact (2 * L + 4)
  | 1, _ => pow_twoL_le_fact_add4_one
  | 2, _ => pow_twoL_le_fact_add4_two
  | 3, _ => pow_twoL_le_fact_add4_three
  | 4, _ => by native_decide
  | 5, _ => by native_decide
  | 6, _ => by native_decide
  | L + 7, _ => by
    have ih := pow_twoL_le_fact_add4 (L + 6) (by omega)
    have hpow : 16 ^ (2 * (L + 7) - 1)
        = 16 ^ (2 * (L + 6) - 1) * 256 := by
      have : 2 * (L + 7) - 1 = (2 * (L + 6) - 1) + 2 := by omega
      rw [this, Nat.pow_add, show 16 ^ 2 = 256 from rfl]
    have hab : 256 ≤ (2 * (L + 6) + 5) * (2 * (L + 6) + 6) := by
      have h17 : 17 ≤ 2 * (L + 6) + 5 := by omega
      have h18 : 18 ≤ 2 * (L + 6) + 6 := by omega
      exact Nat.le_trans (by decide : 256 ≤ 17 * 18) (Nat.mul_le_mul h17 h18)
    have hstep : fact (2 * (L + 6) + 4) * 256 ≤ fact (2 * (L + 7) + 4) := by
      have hn : 2 * (L + 7) + 4 = (2 * (L + 6) + 4) + 2 := by omega
      rw [hn, ← fact_mul_succ_succ (2 * (L + 6) + 4), Nat.mul_assoc]
      exact Nat.mul_le_mul_left _ hab
    rw [hpow]
    exact Nat.le_trans (Nat.mul_le_mul_right 256 ih) hstep

/-- mNeed threshold for every `L ≥ 1`. -/
theorem mNeed_spec_all (L : Nat) (hL : 1 ≤ L) :
    16 ^ (2 * L - 1) ≤ fact (mNeed L) :=
  mNeed_spec L hL (pow_twoL_le_fact_add4 L hL)

/-- Full-length w≥2L from the block inequality alone. -/
theorem kappa_hexLen_ge_twoL_full_of_block (B n0 : Nat) (hB : 1 ≤ B)
    (hm3 : 3 ≤ mNeed B)
    (hblock : fact (mNeed B) ≤ B * 256 ^ B) :
    2 * B ≤ hexLen (kappa B B n0).toNat := by
  have hthr := mNeed_spec_all B hB
  have hle := topFact_full_ge_of_fact_block B n0 (mNeed B) hblock
  exact kappa_hexLen_ge_twoL_of_mneed B B n0 (mNeed B) hB hm3 hthr hle

/-- Block ineq through B=32 (the residual for full-length w≥2L). -/
theorem fact_mNeed_le_block_through_thirtytwo :
    ((List.range 32).all fun i =>
      decide (fact (mNeed (i + 1)) ≤ (i + 1) * 256 ^ (i + 1))) = true := by
  native_decide

theorem mNeed_ge_three_through_thirtytwo :
    ((List.range 32).all fun i => decide (3 ≤ mNeed (i + 1))) = true := by
  native_decide

theorem fact_mNeed_le_block_of_le_thirtytwo (B : Nat) (h1 : 1 ≤ B) (h2 : B ≤ 32) :
    fact (mNeed B) ≤ B * 256 ^ B := by
  have hall := fact_mNeed_le_block_through_thirtytwo
  have hi : B - 1 < 32 := by omega
  have hmem : B - 1 ∈ List.range 32 := List.mem_range.mpr hi
  have hdec := List.all_eq_true.mp hall (B - 1) hmem
  have : B - 1 + 1 = B := by omega
  simpa [this] using of_decide_eq_true hdec

theorem mNeed_ge_three_of_le_thirtytwo (B : Nat) (h1 : 1 ≤ B) (h2 : B ≤ 32) :
    3 ≤ mNeed B := by
  have hall := mNeed_ge_three_through_thirtytwo
  have hi : B - 1 < 32 := by omega
  have hmem : B - 1 ∈ List.range 32 := List.mem_range.mpr hi
  have hdec := List.all_eq_true.mp hall (B - 1) hmem
  have : B - 1 + 1 = B := by omega
  simpa [this] using of_decide_eq_true hdec

/-- Full-length `hexLen κ ≥ 2B` for every `1 ≤ B ≤ 32`. -/
theorem kappa_hexLen_ge_twoL_full_of_le_thirtytwo (B n0 : Nat)
    (h1 : 1 ≤ B) (h2 : B ≤ 32) :
    2 * B ≤ hexLen (kappa B B n0).toNat :=
  kappa_hexLen_ge_twoL_full_of_block B n0 h1
    (mNeed_ge_three_of_le_thirtytwo B h1 h2)
    (fact_mNeed_le_block_of_le_thirtytwo B h1 h2)

/-- Width-gap residual (any B, wider L₁ vs narrower L₂). -/
def width_gap_residual_ok_gen (B L₁ L₂ a b : Nat) : Prop :=
  hexLen (kappa B L₁ a).toNat ≤ hexLen (kappa B L₂ b).toNat ∨
    (kappa B L₁ a).toNat / 16 ^ hexLen (kappa B L₂ b).toNat ≠
        tiledMask L₁ a (hexLen (kappa B L₁ a).toNat - hexLen (kappa B L₂ b).toNat) ∨
      XorFinite.digest B (L₁, a) ≠ XorFinite.digest B (L₂, b)

instance (B L₁ L₂ a b : Nat) : Decidable (width_gap_residual_ok_gen B L₁ L₂ a b) := by
  unfold width_gap_residual_ok_gen; infer_instance

/-- Residual ⇒ no collision when the wider κ is strictly wider. -/
theorem no_collision_of_width_gap_residual (B L₁ L₂ a b : Nat)
    (hL : L₁ ≠ 0)
    (hw : hexLen (kappa B L₂ b).toNat < hexLen (kappa B L₁ a).toNat)
    (hok : width_gap_residual_ok_gen B L₁ L₂ a b) :
    XorFinite.digest B (L₁, a) ≠ XorFinite.digest B (L₂, b) := by
  unfold width_gap_residual_ok_gen at hok
  rcases hok with h | h | h
  · exact absurd h (Nat.not_le_of_gt hw)
  · exact width_gap_top_ne_no_collision B L₁ a L₂ b
      (hexLen (kappa B L₁ a).toNat - hexLen (kappa B L₂ b).toNat)
      hL (by omega) (by omega) (by
        simpa [Nat.sub_sub_self (Nat.le_of_lt hw)] using h)
  · exact h

/-- B=3 L=2 vs L=1 width-gap slice. -/
theorem width_gap_B3_L2_L1_slice :
    ((List.range 48).all fun a =>
      (List.range 48).all fun b =>
        decide (width_gap_residual_ok_gen 3 2 1 a b)) = true := by
  native_decide

theorem width_gap_B3_L2_L1_of_lt (a b : Nat) (ha : a < 48) (hb : b < 48) :
    width_gap_residual_ok_gen 3 2 1 a b := by
  have hall := width_gap_B3_L2_L1_slice
  have ha' := List.all_eq_true.mp hall a (List.mem_range.mpr ha)
  exact of_decide_eq_true (List.all_eq_true.mp ha' b (List.mem_range.mpr hb))

theorem full_width_gap_B3_L2_L1_no_collision (a b : Nat)
    (ha : a < 48) (hb : b < 48)
    (hw : hexLen (kappa 3 1 b).toNat < hexLen (kappa 3 2 a).toNat) :
    XorFinite.digest 3 (2, a) ≠ XorFinite.digest 3 (1, b) :=
  no_collision_of_width_gap_residual 3 2 1 a b (by decide) hw
    (width_gap_B3_L2_L1_of_lt a b ha hb)

/-- Three factorial steps. -/
theorem fact_mul_three (n : Nat) :
    fact n * (n + 1) * (n + 2) * (n + 3) = fact (n + 3) := by
  simp only [fact, Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]

/-- For `L ≥ 2`, `mNeed L ≥ 7`. -/
theorem mNeed_ge_seven_of_two (L : Nat) (hL : 2 ≤ L) : 7 ≤ mNeed L := by
  have hthr : 16 ^ (2 * L - 1) ≤ fact (mNeed L) := mNeed_spec_all L (by omega)
  have hpow : 16 ^ 3 ≤ 16 ^ (2 * L - 1) :=
    Nat.pow_le_pow_right (by decide : 0 < (16 : Nat)) (by omega)
  have hfact : 16 ^ 3 ≤ fact (mNeed L) := Nat.le_trans hpow hthr
  have h6 : fact 6 < 16 ^ 3 := by native_decide
  have hpos : 1 ≤ mNeed L := by
    apply Nat.one_le_iff_ne_zero.mpr
    intro h0
    rw [h0, show fact 0 = 1 from rfl] at hthr
    have : 16 ≤ 16 ^ (2 * L - 1) :=
      Nat.pow_le_pow_right (by decide : 0 < (16 : Nat)) (by omega : 1 ≤ 2 * L - 1)
    omega
  apply Nat.le_of_not_gt
  intro hlt
  have : fact (mNeed L) ≤ fact 6 := fact_le_of_le hpos (by omega)
  exact absurd (Nat.lt_of_le_of_lt this h6) (Nat.not_lt.mpr hfact)

/-- Successor: `mNeed(L+1) ≤ mNeed L + 3` for `L ≥ 2`. -/
theorem mNeed_succ_le (L : Nat) (hL : 2 ≤ L) :
    mNeed (L + 1) ≤ mNeed L + 3 := by
  have hthr := mNeed_spec_all L (by omega)
  have hm7 : 7 ≤ mNeed L := mNeed_ge_seven_of_two L hL
  have hab : 256 ≤ (mNeed L + 1) * ((mNeed L + 2) * (mNeed L + 3)) := by
    have h8 : 8 ≤ mNeed L + 1 := by omega
    have h9 : 9 ≤ mNeed L + 2 := by omega
    have h10 : 10 ≤ mNeed L + 3 := by omega
    exact Nat.le_trans (by decide : 256 ≤ 8 * (9 * 10))
      (Nat.mul_le_mul h8 (Nat.mul_le_mul h9 h10))
  have hthr' : 16 ^ (2 * (L + 1) - 1) ≤ fact (mNeed L + 3) := by
    have hpow : 16 ^ (2 * (L + 1) - 1) = 16 ^ (2 * L - 1) * 256 := by
      have : 2 * (L + 1) - 1 = (2 * L - 1) + 2 := by omega
      rw [this, Nat.pow_add, show 16 ^ 2 = 256 from rfl]
    have hstep : fact (mNeed L) * 256 ≤ fact (mNeed L + 3) := by
      calc
        fact (mNeed L) * 256
            ≤ fact (mNeed L) * ((mNeed L + 1) * ((mNeed L + 2) * (mNeed L + 3))) :=
              Nat.mul_le_mul_left _ hab
        _ = fact (mNeed L) * (mNeed L + 1) * (mNeed L + 2) * (mNeed L + 3) := by
              simp only [Nat.mul_assoc]
        _ = fact (mNeed L + 3) := fact_mul_three _
    rw [hpow]
    exact Nat.le_trans (Nat.mul_le_mul_right 256 hthr) hstep
  apply Nat.le_of_not_gt
  intro hgt
  have : fact (mNeed L + 3) < 16 ^ (2 * (L + 1) - 1) :=
    mNeed_minimal (L + 1) (mNeed L + 3) (by omega) (by omega)
  exact absurd hthr' (Nat.not_le.mpr this)

/-! ### 6al. Tile ≡ q·n mod period; mNeed step ≤ 2; block↑
Probe: `16^{2L} ≡ 1 (mod periodMod L)`, so a width-`q·(2L)` tile is
`n·(16^{2L(q-1)}+⋯+1) ≡ q·n`.  For `L≥3`, `mNeed≥10` and from `L≥6`
`mNeed≥16` forces `(m+1)(m+2)≥256`, hence thr jumps by at most one
factorial double-step.
-/

/-- `16^{2L} = periodMod L + 1`. -/
theorem sixteen_pow_eq_period_succ (L : Nat) :
    16 ^ (2 * L) = periodMod L + 1 := by
  simp only [periodMod]
  have : 0 < 16 ^ (2 * L) := Nat.pow_pos (by decide : 0 < (16 : Nat))
  omega

/-- `16^{2L} ≡ 1 (mod periodMod L)` for `L ≠ 0`. -/
theorem sixteen_pow_twoL_mod_period (L : Nat) (hL : L ≠ 0) :
    16 ^ (2 * L) % periodMod L = 1 := by
  have hP : 1 < periodMod L := by
    simp only [periodMod]
    have : 1 ≤ 2 * L := by omega
    have hpow : 16 ≤ 16 ^ (2 * L) :=
      Nat.le_trans (by decide : 16 ≤ 16 ^ 1)
        (Nat.pow_le_pow_right (by decide : 0 < (16 : Nat)) this)
    omega
  rw [sixteen_pow_eq_period_succ, Nat.add_mod, Nat.mod_self, Nat.zero_add, Nat.mod_mod]
  exact Nat.mod_eq_of_lt hP

/-- One period of tile recovers `n` (when `n` fits in `2L` hex digits). -/
theorem tiledMask_period_eq (L n : Nat) (hn : n < 16 ^ (2 * L)) :
    tiledMask L n (2 * L) = n := by
  have h := tiledMask_prefix L n (2 * L) (Nat.le_refl _)
  rwa [Nat.sub_self, Nat.pow_zero, Nat.div_one, Nat.mod_eq_of_lt hn] at h

/-- Appending one period: `T_{(q+1)} = T_q · 16^{2L} + n`. -/
theorem tiledMask_append_period (L n q : Nat) (hn : n < 16 ^ (2 * L)) :
    tiledMask L n ((q + 1) * (2 * L))
      = tiledMask L n (q * (2 * L)) * 16 ^ (2 * L) + n := by
  have hw : (q + 1) * (2 * L) = q * (2 * L) + 2 * L := by
    rw [Nat.succ_mul]
  rw [hw, tiledMask_eq_foldl, List.range_add, List.foldl_append, foldl_step_shift,
    List.length_map, List.length_range]
  have hj : 2 * L ∣ q * (2 * L) := ⟨q, by rw [Nat.mul_comm]⟩
  rw [foldl_step_period L n (q * (2 * L)) hj, ← tiledMask_eq_foldl, ← tiledMask_eq_foldl,
    tiledMask_period_eq L n hn]

/-- Width `q·(2L)` tile ≡ `q·n` (mod `periodMod L`). -/
theorem tiledMask_mod_period_mul (L n : Nat) (hL : L ≠ 0)
    (hn : n < 16 ^ (2 * L)) :
    ∀ q, 1 ≤ q → tiledMask L n (q * (2 * L)) % periodMod L = (q * n) % periodMod L
  | 0, h => absurd h (by decide)
  | q + 1, hq => by
    cases q with
    | zero =>
      simp only [Nat.zero_add, Nat.one_mul]
      rw [tiledMask_period_eq L n hn]
    | succ q =>
      have ih := tiledMask_mod_period_mul L n hL hn (q + 1) (by omega)
      have h16 := sixteen_pow_twoL_mod_period L hL
      rw [tiledMask_append_period L n (q + 1) hn]
      -- (T·16^{2L}+n) % P = (T%P · 1 + n) % P = ((q+1)n + n) % P = (q+2)n % P
      rw [Nat.add_mod, Nat.mul_mod, h16, Nat.mul_one, Nat.mod_mod, ih, ← Nat.add_mod,
        ← Nat.succ_mul]

/-- Period kill via the closed form when `2L ∣ w`. -/
theorem no_collision_of_period_qn_ne (B L a b q : Nat) (hL : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hq : 1 ≤ q)
    (hwq : hexLen (kappa B L a).toNat = q * (2 * L))
    (hne :
      ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % periodMod L ≠
        (q * (a ^^^ b)) % periodMod L) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  apply no_collision_of_period_mod_ne B L a b hL hw
  have h256 : (256 : Nat) ^ L = 2 ^ (4 * (2 * L)) := by
    rw [show (256 : Nat) = 2 ^ 8 from rfl, ← Nat.pow_mul]
    congr 1; omega
  have hx : a ^^^ b < 16 ^ (2 * L) := by
    rw [sixteen_pow]
    exact Nat.xor_lt_two_pow (h256 ▸ ha) (h256 ▸ hb)
  have hT : tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % periodMod L
      = (q * (a ^^^ b)) % periodMod L := by
    rw [hwq]
    exact tiledMask_mod_period_mul L (a ^^^ b) hL hx q hq
  exact hT ▸ hne

/-- For `L ≥ 6`, `mNeed L ≥ 16`. -/
theorem mNeed_ge_sixteen_of_six (L : Nat) (hL : 6 ≤ L) : 16 ≤ mNeed L := by
  have hthr := mNeed_spec_all L (by omega)
  have hpow : 16 ^ (2 * 6 - 1) ≤ 16 ^ (2 * L - 1) :=
    Nat.pow_le_pow_right (by decide : 0 < (16 : Nat)) (by omega)
  have hfact : 16 ^ 11 ≤ fact (mNeed L) := Nat.le_trans hpow hthr
  have h15 : fact 15 < 16 ^ 11 := by native_decide
  have hpos : 1 ≤ mNeed L := by
    apply Nat.one_le_iff_ne_zero.mpr
    intro h0
    rw [h0, show fact 0 = 1 from rfl] at hthr
    have : 16 ≤ 16 ^ (2 * L - 1) :=
      Nat.pow_le_pow_right (by decide : 0 < (16 : Nat)) (by omega : 1 ≤ 2 * L - 1)
    omega
  apply Nat.le_of_not_gt
  intro hlt
  have : fact (mNeed L) ≤ fact 15 := fact_le_of_le hpos (by omega)
  exact absurd (Nat.lt_of_le_of_lt this h15) (Nat.not_lt.mpr hfact)

/-- Successor step ≤ 2 for `L ≥ 6`. -/
theorem mNeed_succ_le_two_of_six (L : Nat) (hL : 6 ≤ L) :
    mNeed (L + 1) ≤ mNeed L + 2 := by
  have hthr := mNeed_spec_all L (by omega)
  have hm : 16 ≤ mNeed L := mNeed_ge_sixteen_of_six L hL
  have hab : 256 ≤ (mNeed L + 1) * (mNeed L + 2) := by
    have h17 : 17 ≤ mNeed L + 1 := by omega
    have h18 : 18 ≤ mNeed L + 2 := by omega
    exact Nat.le_trans (by decide : 256 ≤ 17 * 18) (Nat.mul_le_mul h17 h18)
  have hthr' : 16 ^ (2 * (L + 1) - 1) ≤ fact (mNeed L + 2) := by
    have hpow : 16 ^ (2 * (L + 1) - 1) = 16 ^ (2 * L - 1) * 256 := by
      have : 2 * (L + 1) - 1 = (2 * L - 1) + 2 := by omega
      rw [this, Nat.pow_add, show 16 ^ 2 = 256 from rfl]
    have hstep : fact (mNeed L) * 256 ≤ fact (mNeed L + 2) := by
      rw [← fact_mul_succ_succ (mNeed L), Nat.mul_assoc]
      exact Nat.mul_le_mul_left _ hab
    rw [hpow]
    exact Nat.le_trans (Nat.mul_le_mul_right 256 hthr) hstep
  apply Nat.le_of_not_gt
  intro hgt
  have : fact (mNeed L + 2) < 16 ^ (2 * (L + 1) - 1) :=
    mNeed_minimal (L + 1) (mNeed L + 2) (by omega) (by omega)
  exact absurd hthr' (Nat.not_le.mpr this)

/-- Small-L step ≤ 2 (certified). -/
theorem mNeed_succ_le_two_three : mNeed 4 ≤ mNeed 3 + 2 := by native_decide
theorem mNeed_succ_le_two_four : mNeed 5 ≤ mNeed 4 + 2 := by native_decide
theorem mNeed_succ_le_two_five : mNeed 6 ≤ mNeed 5 + 2 := by native_decide

/-- Successor step ≤ 2 for all `L ≥ 3`. -/
theorem mNeed_succ_le_two (L : Nat) (hL : 3 ≤ L) :
    mNeed (L + 1) ≤ mNeed L + 2 := by
  match L with
  | 0 | 1 | 2 => omega
  | 3 => exact mNeed_succ_le_two_three
  | 4 => exact mNeed_succ_le_two_four
  | 5 => exact mNeed_succ_le_two_five
  | L + 6 => exact mNeed_succ_le_two_of_six (L + 6) (by omega)

/-- Block ineq through B=48. -/
theorem fact_mNeed_le_block_through_fortyeight :
    ((List.range 48).all fun i =>
      decide (fact (mNeed (i + 1)) ≤ (i + 1) * 256 ^ (i + 1))) = true := by
  native_decide

theorem mNeed_ge_three_through_fortyeight :
    ((List.range 48).all fun i => decide (3 ≤ mNeed (i + 1))) = true := by
  native_decide

theorem fact_mNeed_le_block_of_le_fortyeight (B : Nat) (h1 : 1 ≤ B) (h2 : B ≤ 48) :
    fact (mNeed B) ≤ B * 256 ^ B := by
  have hall := fact_mNeed_le_block_through_fortyeight
  have hi : B - 1 < 48 := by omega
  have hmem : B - 1 ∈ List.range 48 := List.mem_range.mpr hi
  have hdec := List.all_eq_true.mp hall (B - 1) hmem
  have : B - 1 + 1 = B := by omega
  simpa [this] using of_decide_eq_true hdec

theorem mNeed_ge_three_of_le_fortyeight (B : Nat) (h1 : 1 ≤ B) (h2 : B ≤ 48) :
    3 ≤ mNeed B := by
  have hall := mNeed_ge_three_through_fortyeight
  have hi : B - 1 < 48 := by omega
  have hmem : B - 1 ∈ List.range 48 := List.mem_range.mpr hi
  have hdec := List.all_eq_true.mp hall (B - 1) hmem
  have : B - 1 + 1 = B := by omega
  simpa [this] using of_decide_eq_true hdec

/-- Full-length `hexLen κ ≥ 2B` for every `1 ≤ B ≤ 48`. -/
theorem kappa_hexLen_ge_twoL_full_of_le_fortyeight (B n0 : Nat)
    (h1 : 1 ≤ B) (h2 : B ≤ 48) :
    2 * B ≤ hexLen (kappa B B n0).toNat :=
  kappa_hexLen_ge_twoL_full_of_block B n0 h1
    (mNeed_ge_three_of_le_fortyeight B h1 h2)
    (fact_mNeed_le_block_of_le_fortyeight B h1 h2)

/-! ### 6am. Unbounded `fact(mNeed L) ≤ L·256^L`
Probe math: `(m−1)! < 16^{2L−1}` by minimality, so `m! < m·16^{2L−1}`.
Ceiling `m ≤ 2L+5` and `2L+5 ≤ 16L` give `m·16^{2L−1} ≤ L·16^{2L} = L·256^L`.
-/

/-- `mNeed L ≥ 1` for `L ≥ 1`. -/
theorem mNeed_pos (L : Nat) (hL : 1 ≤ L) : 1 ≤ mNeed L := by
  have hthr := mNeed_spec_all L hL
  apply Nat.one_le_iff_ne_zero.mpr
  intro h0
  rw [h0, show fact 0 = 1 from rfl] at hthr
  have : 16 ≤ 16 ^ (2 * L - 1) :=
    Nat.le_trans (by decide : 16 ≤ 16 ^ 1)
      (Nat.pow_le_pow_right (by decide : 0 < (16 : Nat)) (by omega : 1 ≤ 2 * L - 1))
  omega

/-- `mNeed L ≥ 3` for `L ≥ 1` (`3! = 6 < 16 ≤ thr`). -/
theorem mNeed_ge_three (L : Nat) (hL : 1 ≤ L) : 3 ≤ mNeed L := by
  have hthr := mNeed_spec_all L hL
  have h2 : fact 2 < 16 ^ (2 * L - 1) := by
    have hpow : 16 ≤ 16 ^ (2 * L - 1) :=
      Nat.le_trans (by decide : 16 ≤ 16 ^ 1)
        (Nat.pow_le_pow_right (by decide : 0 < (16 : Nat)) (by omega : 1 ≤ 2 * L - 1))
    exact Nat.lt_of_lt_of_le (by native_decide : fact 2 < 16) hpow
  apply Nat.le_of_not_gt
  intro hlt
  have hpos := mNeed_pos L hL
  have : fact (mNeed L) ≤ fact 2 := fact_le_of_le hpos (by omega)
  exact absurd (Nat.lt_of_le_of_lt this h2) (Nat.not_lt.mpr hthr)

/-- Minimality ⇒ `m! < m · 16^{2L−1}`. -/
theorem fact_mNeed_lt_mul_thr (L : Nat) (hL : 1 ≤ L) :
    fact (mNeed L) < mNeed L * 16 ^ (2 * L - 1) := by
  have hm := mNeed_pos L hL
  obtain ⟨k, hk⟩ : ∃ k, mNeed L = k + 1 := ⟨mNeed L - 1, by omega⟩
  have hmin : fact k < 16 ^ (2 * L - 1) := by
    have : k < mNeed L := by omega
    exact mNeed_minimal L k hL this
  -- fact(k+1) = (k+1)*fact k < (k+1)*thr
  rw [hk, fact]
  exact Nat.mul_lt_mul_of_pos_left hmin (by omega)

/-- Ceiling compare: `(2L+5)·16^{2L−1} ≤ L·256^L`. -/
theorem twoL_add5_mul_thr_le_block (L : Nat) (hL : 1 ≤ L) :
    (2 * L + 5) * 16 ^ (2 * L - 1) ≤ L * 256 ^ L := by
  have h256 : (256 : Nat) ^ L = 16 ^ (2 * L) := by
    rw [show (256 : Nat) = 16 ^ 2 from rfl, ← Nat.pow_mul]
  have hpow : 16 ^ (2 * L) = 16 * 16 ^ (2 * L - 1) := by
    cases L with
    | zero => cases hL
    | succ n =>
      -- 2(n+1)=2n+2=(2n+1)+1 and 2(n+1)-1=2n+1
      have h1 : 2 * (n + 1) - 1 = 2 * n + 1 := by omega
      have h2 : 2 * (n + 1) = (2 * n + 1) + 1 := by omega
      rw [h1, h2, Nat.pow_succ, Nat.mul_comm]
  have hcoef : 2 * L + 5 ≤ 16 * L := by omega
  have hrewrite : (16 * L) * 16 ^ (2 * L - 1) = L * 256 ^ L := by
    rw [h256, hpow, Nat.mul_comm 16 L, Nat.mul_assoc]
  exact Nat.le_trans (Nat.mul_le_mul_right _ hcoef) (by rw [hrewrite]; exact Nat.le_refl _)

/-- **All B:** `fact(mNeed L) ≤ L · 256^L`. -/
theorem fact_mNeed_le_block (L : Nat) (hL : 1 ≤ L) :
    fact (mNeed L) ≤ L * 256 ^ L := by
  have hlt := fact_mNeed_lt_mul_thr L hL
  have hm := mNeed_le L
  have hmul : mNeed L * 16 ^ (2 * L - 1) ≤ (2 * L + 5) * 16 ^ (2 * L - 1) :=
    Nat.mul_le_mul_right _ hm
  have hblock := twoL_add5_mul_thr_le_block L hL
  exact Nat.le_trans (Nat.le_of_lt (Nat.lt_of_lt_of_le hlt hmul)) hblock

/-- **All B:** full-length `hexLen κ ≥ 2B`. -/
theorem kappa_hexLen_ge_twoL_full (B n0 : Nat) (hB : 1 ≤ B) :
    2 * B ≤ hexLen (kappa B B n0).toNat :=
  kappa_hexLen_ge_twoL_full_of_block B n0 hB
    (mNeed_ge_three B hB)
    (fact_mNeed_le_block B hB)

/-! ### 6an. Period∧low gap; short-width unified; mul-width odd-xor
Probe: `periodMod L = 16^{2L}−1 ≡ −1 (mod 16)`.  If `x≡y (mod P)` and
`x%16=y%16` with `x≠y`, then `16∣k` in `y−x=kP`, so `|x−y|≥16P`.
Agreeing top digits force `|x−y|<16^{w−1}`.  For `w≤2L+1` these conflict
unless `x=y`.  Separately: `2L∣w ⇒ tile%16 = n%16`; with even κ (`L<B`)
and odd `a⊕b`, low-hex kills the collision.
-/

/-- `16 ∣ 16^{2L}` for `L ≠ 0`. -/
theorem sixteen_dvd_pow_twoL (L : Nat) (hL : L ≠ 0) : 16 ∣ 16 ^ (2 * L) :=
  Nat.pow_dvd_pow 16 (by omega : 1 ≤ 2 * L)

/-- `periodMod L ≡ 15 (mod 16)` for `L ≠ 0`. -/
theorem periodMod_mod_sixteen (L : Nat) (hL : L ≠ 0) :
    periodMod L % 16 = 15 := by
  simp only [periodMod]
  have hz : 16 ^ (2 * L) % 16 = 0 :=
    Nat.mod_eq_zero_of_dvd (sixteen_dvd_pow_twoL L hL)
  have hpos : 1 ≤ 16 ^ (2 * L) := Nat.pow_pos (by decide : 0 < (16 : Nat))
  omega

/-- Same residue mod `P` and `x ≤ y` ⇒ `P ∣ y - x`. -/
theorem dvd_sub_of_mod_eq {x y P : Nat} (h : x % P = y % P) (_hxy : x ≤ y) :
    P ∣ y - x := by
  by_cases hP : P = 0
  · subst hP; exact ⟨0, by omega⟩
  · generalize hqx : x / P = qx
    generalize hrx : x % P = rx
    generalize hqy : y / P = qy
    generalize hry : y % P = ry
    have eqx : x = P * qx + rx := by
      rw [← hqx, ← hrx]; exact (Nat.div_add_mod x P).symm
    have eqy : y = P * qy + ry := by
      rw [← hqy, ← hry]; exact (Nat.div_add_mod y P).symm
    have hr : rx = ry := by rw [← hrx, ← hry, h]
    refine ⟨qy - qx, ?_⟩
    calc
      y - x = P * qy + ry - (P * qx + rx) := by rw [eqy, eqx]
      _ = P * qy + rx - (P * qx + rx) := by rw [hr]
      _ = P * qy - P * qx := Nat.add_sub_add_right _ _ _
      _ = P * (qy - qx) := (Nat.mul_sub_left_distrib _ _ _).symm

/-- If `k * 15 ≡ 0 (mod 16)` then `16 ∣ k` (since `gcd(16,15)=1`). -/
theorem sixteen_dvd_of_mul_fifteen_mod {k : Nat} (h : k * 15 % 16 = 0) : 16 ∣ k :=
  Nat.Coprime.dvd_of_dvd_mul_right (by decide : Nat.Coprime 16 15)
    (Nat.dvd_of_mod_eq_zero h)

/-- Same low hex + `x < y` ⇒ `16 ∣ y - x`. -/
theorem sixteen_dvd_sub_of_low_hex {x y : Nat} (hlow : x % 16 = y % 16)
    (_hxy : x < y) : 16 ∣ y - x := by
  generalize hqx : x / 16 = qx
  generalize hrx : x % 16 = rx
  generalize hqy : y / 16 = qy
  generalize hry : y % 16 = ry
  have eqx : x = 16 * qx + rx := by
    rw [← hqx, ← hrx]; exact (Nat.div_add_mod x 16).symm
  have eqy : y = 16 * qy + ry := by
    rw [← hqy, ← hry]; exact (Nat.div_add_mod y 16).symm
  have hr : rx = ry := by rw [← hrx, ← hry, hlow]
  refine ⟨qy - qx, ?_⟩
  calc
    y - x = 16 * qy + ry - (16 * qx + rx) := by rw [eqy, eqx]
    _ = 16 * qy + rx - (16 * qx + rx) := by rw [hr]
    _ = 16 * qy - 16 * qx := Nat.add_sub_add_right _ _ _
    _ = 16 * (qy - qx) := (Nat.mul_sub_left_distrib _ _ _).symm

/-- `0 < periodMod L` for `L ≠ 0`. -/
theorem periodMod_pos (L : Nat) (hL : L ≠ 0) : 0 < periodMod L := by
  simp only [periodMod]
  have hpow : 16 ≤ 16 ^ (2 * L) := by
    have : 16 ^ 1 ≤ 16 ^ (2 * L) :=
      Nat.pow_le_pow_right (by decide : 0 < (16 : Nat)) (by omega : 1 ≤ 2 * L)
    simpa using this
  exact Nat.sub_pos_of_lt (Nat.lt_of_lt_of_le (by decide : 1 < 16) hpow)

/-- Period + same low hex ⇒ `|x−y| ≥ 16 · periodMod`. -/
theorem eq_mod_period_and_low_hex_gap {L x y : Nat} (hL : L ≠ 0)
    (hper : x % periodMod L = y % periodMod L)
    (hlow : x % 16 = y % 16) (hne : x ≠ y) :
    16 * periodMod L ≤ if x < y then y - x else x - y := by
  have hP0 := periodMod_pos L hL
  have hP16 := periodMod_mod_sixteen L hL
  rcases Nat.lt_trichotomy x y with hxy | heq | hyx
  · simp only [hxy, ↓reduceIte]
    obtain ⟨k, hk⟩ := dvd_sub_of_mod_eq hper (Nat.le_of_lt hxy)
    have hdiff16 : (y - x) % 16 = 0 :=
      Nat.mod_eq_zero_of_dvd (sixteen_dvd_sub_of_low_hex hlow hxy)
    have hk15 : k * 15 % 16 = 0 := by
      have : (periodMod L * k) % 16 = 0 := by rw [← hk]; exact hdiff16
      rw [Nat.mul_comm, Nat.mul_mod, hP16] at this
      simpa [Nat.mul_comm] using this
    obtain ⟨t, ht⟩ := sixteen_dvd_of_mul_fifteen_mod hk15
    have ht0 : 0 < t := by
      have hpos : 0 < y - x := Nat.sub_pos_of_lt hxy
      have hk0 : k ≠ 0 := by
        intro hkz
        have : y - x = 0 := by rw [hk, hkz, Nat.mul_zero]
        exact absurd this (Nat.ne_of_gt hpos)
      by_cases htz : t = 0
      · rw [htz, Nat.mul_zero] at ht; exact absurd ht hk0
      · exact Nat.pos_of_ne_zero htz
    have hyt : y - x = periodMod L * (16 * t) := by rw [hk, ht]
    have hle : 16 * periodMod L ≤ periodMod L * (16 * t) := by
      have : 16 ≤ 16 * t := Nat.le_mul_of_pos_right 16 ht0
      rw [Nat.mul_comm (periodMod L)]
      exact Nat.mul_le_mul_right (periodMod L) this
    exact hyt ▸ hle
  · exact (hne heq).elim
  · simp only [show ¬ x < y by omega, ↓reduceIte]
    obtain ⟨k, hk⟩ := dvd_sub_of_mod_eq (Eq.symm hper) (Nat.le_of_lt hyx)
    have hdiff16 : (x - y) % 16 = 0 :=
      Nat.mod_eq_zero_of_dvd (sixteen_dvd_sub_of_low_hex hlow.symm hyx)
    have hk15 : k * 15 % 16 = 0 := by
      have : (periodMod L * k) % 16 = 0 := by rw [← hk]; exact hdiff16
      rw [Nat.mul_comm, Nat.mul_mod, hP16] at this
      simpa [Nat.mul_comm] using this
    obtain ⟨t, ht⟩ := sixteen_dvd_of_mul_fifteen_mod hk15
    have ht0 : 0 < t := by
      have hpos : 0 < x - y := Nat.sub_pos_of_lt hyx
      have hk0 : k ≠ 0 := by
        intro hkz
        have : x - y = 0 := by rw [hk, hkz, Nat.mul_zero]
        exact absurd this (Nat.ne_of_gt hpos)
      by_cases htz : t = 0
      · rw [htz, Nat.mul_zero] at ht; exact absurd ht hk0
      · exact Nat.pos_of_ne_zero htz
    have hyt : x - y = periodMod L * (16 * t) := by rw [hk, ht]
    have hle : 16 * periodMod L ≤ periodMod L * (16 * t) := by
      have : 16 ≤ 16 * t := Nat.le_mul_of_pos_right 16 ht0
      rw [Nat.mul_comm (periodMod L)]
      exact Nat.mul_le_mul_right (periodMod L) this
    exact hyt ▸ hle

/-- Hex decomposition: `n = hexTop n w · 16^{w−1} + n % 16^{w−1}`. -/
theorem hexTop_decomp (n w : Nat) (_hw : 1 ≤ w) :
    n = hexTop n w * 16 ^ (w - 1) + n % 16 ^ (w - 1) := by
  simp only [hexTop]
  have h := Nat.div_add_mod n (16 ^ (w - 1))
  -- h: 16^{w-1} * (n/…) + n%… = n
  rw [Nat.mul_comm] at h
  exact h.symm

/-- Same top hex digit ⇒ `|x−y| < 16^{w−1}` (when both have width `w`). -/
theorem hexTop_eq_diff_lt {x y w : Nat} (hw : 1 ≤ w)
    (_hx : x < 16 ^ w) (_hy : y < 16 ^ w)
    (htop : hexTop x w = hexTop y w) :
    (if x < y then y - x else x - y) < 16 ^ (w - 1) := by
  have hpos : 0 < 16 ^ (w - 1) := Nat.pow_pos (by decide : 0 < (16 : Nat))
  have hx' := hexTop_decomp x w hw
  have hy' := hexTop_decomp y w hw
  rw [htop] at hx'
  have hrx : x % 16 ^ (w - 1) < 16 ^ (w - 1) := Nat.mod_lt _ hpos
  have hry : y % 16 ^ (w - 1) < 16 ^ (w - 1) := Nat.mod_lt _ hpos
  rcases Nat.lt_trichotomy x y with hxy | heq | hyx
  · simp only [hxy, ↓reduceIte]
    -- y - x = ry - rx < M
    omega
  · subst heq
    simp only [Nat.lt_irrefl, ↓reduceIte, Nat.sub_self]
    exact hpos
  · simp only [show ¬ x < y by omega, ↓reduceIte]
    omega

/-- `16 · periodMod L > 16^{2L}` for `L ≠ 0`. -/
theorem sixteen_mul_period_gt_pow (L : Nat) (hL : L ≠ 0) :
    16 ^ (2 * L) < 16 * periodMod L := by
  simp only [periodMod]
  have hpow : 16 ≤ 16 ^ (2 * L) := by
    have : 16 ^ 1 ≤ 16 ^ (2 * L) :=
      Nat.pow_le_pow_right (by decide : 0 < (16 : Nat)) (by omega : 1 ≤ 2 * L)
    simpa using this
  have hpos : 0 < 16 ^ (2 * L) := Nat.lt_of_lt_of_le (by decide : 0 < 16) hpow
  have hadd : 16 ^ (2 * L) + 16 < 16 * 16 ^ (2 * L) := by
    have h2 : 2 * 16 ^ (2 * L) < 16 * 16 ^ (2 * L) :=
      Nat.mul_lt_mul_of_pos_right (by decide : (2 : Nat) < 16) hpos
    have hle : 16 ^ (2 * L) + 16 ≤ 2 * 16 ^ (2 * L) :=
      calc
        16 ^ (2 * L) + 16
            ≤ 16 ^ (2 * L) + 16 ^ (2 * L) := Nat.add_le_add_left hpow _
        _ = 2 * 16 ^ (2 * L) := (Nat.two_mul _).symm
    exact Nat.lt_of_le_of_lt hle h2
  have hsub : 16 * (16 ^ (2 * L) - 1) = 16 * 16 ^ (2 * L) - 16 := by
    rw [Nat.mul_sub_left_distrib, Nat.mul_one]
  rw [hsub]
  exact Nat.lt_sub_of_add_lt hadd

/-- For `w ≤ 2L+1`: period ∧ top ∧ low ⇒ equality. -/
theorem eq_of_period_top_low_of_width_le {L x y w : Nat} (hL : L ≠ 0)
    (hw1 : 1 ≤ w) (hw : w ≤ 2 * L + 1)
    (hx : x < 16 ^ w) (hy : y < 16 ^ w)
    (hper : x % periodMod L = y % periodMod L)
    (htop : hexTop x w = hexTop y w)
    (hlow : x % 16 = y % 16) : x = y := by
  by_cases heq : x = y
  · exact heq
  · have hgap := eq_mod_period_and_low_hex_gap (L := L) hL hper hlow heq
    have hdiff := hexTop_eq_diff_lt hw1 hx hy htop
    have hbig : 16 ^ (w - 1) ≤ 16 ^ (2 * L) :=
      Nat.pow_le_pow_right (by decide : 0 < (16 : Nat)) (by omega)
    have hgap' := sixteen_mul_period_gt_pow L hL
    omega

/-- When `2L ∣ w` and `L ≠ 0`, the tile's low hex digit is `n % 16`. -/
theorem tiledMask_low_hex_of_mul (L n w : Nat) (hL : L ≠ 0)
    (hn : n < 16 ^ (2 * L)) (hw : 2 * L ∣ w) (hw2 : 2 * L ≤ w) :
    tiledMask L n w % 16 = n % 16 := by
  have hlow := tiledMask_low L n w hn hw hw2
  have h16 := sixteen_dvd_pow_twoL L hL
  rw [← Nat.mod_mod_of_dvd (tiledMask L n w) h16, hlow]

/-- L < B, odd `a⊕b`, width multiple of `2L`: low-hex miss ⇒ no collision. -/
theorem no_collision_odd_xor_mul_of_even_kappa (B L a b : Nat)
    (hL0 : L ≠ 0) (hLB : L < B)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hmul : 2 * L ∣ hexLen (kappa B L a).toNat)
    (hmul2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hodd : (a ^^^ b) % 2 = 1) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  apply no_collision_of_low_hex_ne B L a b hL0 hw
  have h256 : (256 : Nat) ^ L = 2 ^ (4 * (2 * L)) := by
    rw [show (256 : Nat) = 2 ^ 8 from rfl, ← Nat.pow_mul]
    congr 1; omega
  have hx : a ^^^ b < 16 ^ (2 * L) := by
    rw [sixteen_pow]
    exact Nat.xor_lt_two_pow (h256 ▸ ha) (h256 ▸ hb)
  have hT : tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % 16
      = (a ^^^ b) % 16 :=
    tiledMask_low_hex_of_mul L (a ^^^ b) _ hL0 hx hmul hmul2
  have hκa : (kappa B L a).toNat % 2 = 0 := by
    have := kappa_even B L a hLB; omega
  have hκb : (kappa B L b).toNat % 2 = 0 := by
    have := kappa_even B L b hLB; omega
  have hxe : ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % 2 = 0 := by
    rw [show (2 : Nat) = 2 ^ 1 from rfl, Nat.xor_mod_two_pow,
      ← show (2 : Nat) = 2 ^ 1 from rfl, hκa, hκb, Nat.xor_zero]
  have hTodd : (a ^^^ b) % 16 % 2 = 1 := by omega
  have hTo : tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % 16 % 2 = 1 := by
    rw [hT]; exact hTodd
  omega

/-- Same-L same-width with `w ≤ 2L+1`: unified residual when κxor ≠ tile. -/
theorem sameL_unified_of_period_top_low_short {B L a b : Nat} (hL : L ≠ 0)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw1 : 1 ≤ hexLen (kappa B L a).toNat)
    (hwle : hexLen (kappa B L a).toNat ≤ 2 * L + 1)
    (hne :
      (kappa B L a).toNat ^^^ (kappa B L b).toNat ≠
        tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat)) :
    sameL_unified_residual_ok B L a b := by
  unfold sameL_unified_residual_ok
  right; right
  by_cases hper :
      ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % periodMod L =
        tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % periodMod L
  · by_cases htop :
        hexTop ((kappa B L a).toNat ^^^ (kappa B L b).toNat)
            (hexLen (kappa B L a).toNat) =
          hexTop (tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat))
            (hexLen (kappa B L a).toNat)
    · by_cases hlow :
          ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % 16 =
            tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % 16
      · have hx : (kappa B L a).toNat ^^^ (kappa B L b).toNat
            < 16 ^ hexLen (kappa B L a).toNat := by
          have ha := lt_hexLen (kappa B L a).toNat
          have hb := lt_hexLen (kappa B L b).toNat
          rw [sixteen_pow] at ha hb ⊢
          rw [← hw] at hb
          exact Nat.xor_lt_two_pow ha hb
        have hT : tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat)
            < 16 ^ hexLen (kappa B L a).toNat := tiledMask_lt _ _ _
        have heq :=
          eq_of_period_top_low_of_width_le hL hw1 hwle hx hT hper htop hlow
        exact (hne heq).elim
      · right; right; exact hlow
    · right; left; exact htop
  · left; exact hper

/-! ### 6ao. Every-phase low hex + odd-nibble kill
From `tiledMask_low_rot`: if φ = w mod 2L = 0 then T%16 = n%16; if φ ≥ 1 then
T%16 = (n / 16^{2L−φ}) % 16 (the leading hex of the unrotated residue).  With
L < B (κ even) any odd low tile hex kills the collision — phase-zero recovers
the mul-width odd-xor theorem; φ ≥ 1 kills whenever that leading hex is odd.
-/

/-- Low hex digit of a width-`w ≥ 2L` tile, every phase. -/
theorem tiledMask_low_hex_of_rot (L n w : Nat) (hL : L ≠ 0)
    (hn : n < 16 ^ (2 * L)) (hw2 : 2 * L ≤ w) :
    tiledMask L n w % 16 =
      if w % (2 * L) = 0 then n % 16
      else (n / 16 ^ (2 * L - w % (2 * L))) % 16 := by
  have hrot := tiledMask_low_rot L n w hL hn hw2
  have h16 := sixteen_dvd_pow_twoL L hL
  have hlow : tiledMask L n w % 16 = (tiledMask L n w % 16 ^ (2 * L)) % 16 :=
    (Nat.mod_mod_of_dvd (tiledMask L n w) h16).symm
  rw [hlow, hrot]
  by_cases hφ : w % (2 * L) = 0
  · simp only [hφ, ↓reduceIte]
    -- φ=0: n % 16^{2L} * 16^0 + n / 16^{2L} = n + 0
    have hmod : n % 16 ^ (2 * L) = n := Nat.mod_eq_of_lt hn
    have hdiv : n / 16 ^ (2 * L) = 0 := Nat.div_eq_of_lt hn
    simp only [hφ, Nat.sub_zero, Nat.pow_zero, Nat.mul_one, hmod, hdiv, Nat.add_zero]
  · simp only [hφ, ↓reduceIte]
    have hφpos : 1 ≤ w % (2 * L) := Nat.pos_of_ne_zero hφ
    have hdv : 16 ∣ 16 ^ (w % (2 * L)) := Nat.pow_dvd_pow 16 hφpos
    have hpow :
        (n % 16 ^ (2 * L - w % (2 * L)) * 16 ^ (w % (2 * L))) % 16 = 0 :=
      Nat.mod_eq_zero_of_dvd (Nat.dvd_mul_left_of_dvd hdv _)
    rw [Nat.add_mod, hpow, Nat.zero_add, Nat.mod_mod]

/-- Odd low-hex of the rotated tile + even κ ⇒ no collision (every phase). -/
theorem no_collision_odd_rot_hex_of_even_kappa (B L a b : Nat)
    (hL0 : L ≠ 0) (hLB : L < B)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hodd :
      (if hexLen (kappa B L a).toNat % (2 * L) = 0 then (a ^^^ b) % 16
        else ((a ^^^ b) / 16 ^ (2 * L - hexLen (kappa B L a).toNat % (2 * L))) % 16) % 2
        = 1) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  apply no_collision_of_low_hex_ne B L a b hL0 hw
  have h256 : (256 : Nat) ^ L = 2 ^ (4 * (2 * L)) := by
    rw [show (256 : Nat) = 2 ^ 8 from rfl, ← Nat.pow_mul]
    congr 1; omega
  have hx : a ^^^ b < 16 ^ (2 * L) := by
    rw [sixteen_pow]
    exact Nat.xor_lt_two_pow (h256 ▸ ha) (h256 ▸ hb)
  have hT := tiledMask_low_hex_of_rot L (a ^^^ b) (hexLen (kappa B L a).toNat) hL0 hx hw2
  have hκa : (kappa B L a).toNat % 2 = 0 := by
    have := kappa_even B L a hLB; omega
  have hκb : (kappa B L b).toNat % 2 = 0 := by
    have := kappa_even B L b hLB; omega
  have hxe : ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % 2 = 0 := by
    rw [show (2 : Nat) = 2 ^ 1 from rfl, Nat.xor_mod_two_pow,
      ← show (2 : Nat) = 2 ^ 1 from rfl, hκa, hκb, Nat.xor_zero]
  have hTodd : tiledMask L (a ^^^ b) (hexLen (kappa B L a).toNat) % 16 % 2 = 1 := by
    rw [hT]; exact hodd
  omega

/-- Phase-zero special case: recovers `no_collision_odd_xor_mul_of_even_kappa`. -/
theorem no_collision_odd_xor_mul_of_even_kappa' (B L a b : Nat)
    (hL0 : L ≠ 0) (hLB : L < B)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hmul : 2 * L ∣ hexLen (kappa B L a).toNat)
    (hmul2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hodd : (a ^^^ b) % 2 = 1) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  apply no_collision_odd_rot_hex_of_even_kappa B L a b hL0 hLB ha hb hw hmul2
  have hφ : hexLen (kappa B L a).toNat % (2 * L) = 0 := Nat.mod_eq_zero_of_dvd hmul
  simp only [hφ, ↓reduceIte]
  omega

/-! ### 6ap. Cross odd-tile-XOR kill when both lengths < B
Both κ even ⇒ κxor even.  If `Ta ⊕ Tb` is odd then κxor ≠ Ta⊕Tb ⇒ no
same-width cross collision.  Covers about half of cross pairs (all B).
-/

/-- Cross same-width: both `L < B` and odd `Ta⊕Tb` ⇒ no collision. -/
theorem no_collision_cross_odd_tile_of_even_kappa (B L₁ L₂ a b : Nat)
    (h1 : L₁ ≠ 0) (h2 : L₂ ≠ 0) (h1B : L₁ < B) (h2B : L₂ < B)
    (hw : hexLen (kappa B L₁ a).toNat = hexLen (kappa B L₂ b).toNat)
    (hodd :
      (tiledMask L₁ a (hexLen (kappa B L₁ a).toNat) ^^^
          tiledMask L₂ b (hexLen (kappa B L₁ a).toNat)) % 2 = 1) :
    XorFinite.digest B (L₁, a) ≠ XorFinite.digest B (L₂, b) := by
  intro hcoll
  have hiff :=
    (digest_collision_iff_cross_same_width B L₁ L₂ a b h1 h2 hw).mp hcoll
  have hκa : (kappa B L₁ a).toNat % 2 = 0 := by
    have := kappa_even B L₁ a h1B; omega
  have hκb : (kappa B L₂ b).toNat % 2 = 0 := by
    have := kappa_even B L₂ b h2B; omega
  have hxe : ((kappa B L₁ a).toNat ^^^ (kappa B L₂ b).toNat) % 2 = 0 := by
    rw [show (2 : Nat) = 2 ^ 1 from rfl, Nat.xor_mod_two_pow,
      ← show (2 : Nat) = 2 ^ 1 from rfl, hκa, hκb, Nat.xor_zero]
  have : ((kappa B L₁ a).toNat ^^^ (kappa B L₂ b).toNat) % 2 =
      (tiledMask L₁ a (hexLen (kappa B L₁ a).toNat) ^^^
        tiledMask L₂ b (hexLen (kappa B L₁ a).toNat)) % 2 := by
    rw [hiff]
  omega

/-- Last-hex form: odd XOR of the two tiles' low hex digits. -/
theorem no_collision_cross_odd_low_hex_of_even_kappa (B L₁ L₂ a b : Nat)
    (h1 : L₁ ≠ 0) (h2 : L₂ ≠ 0) (h1B : L₁ < B) (h2B : L₂ < B)
    (hw : hexLen (kappa B L₁ a).toNat = hexLen (kappa B L₂ b).toNat)
    (hodd :
      (tiledMask L₁ a (hexLen (kappa B L₁ a).toNat) % 16 ^^^
          tiledMask L₂ b (hexLen (kappa B L₁ a).toNat) % 16) % 2 = 1) :
    XorFinite.digest B (L₁, a) ≠ XorFinite.digest B (L₂, b) := by
  apply no_collision_cross_odd_tile_of_even_kappa B L₁ L₂ a b h1 h2 h1B h2B hw
  have hx :
      (tiledMask L₁ a (hexLen (kappa B L₁ a).toNat) ^^^
          tiledMask L₂ b (hexLen (kappa B L₁ a).toNat)) % 2 =
        (tiledMask L₁ a (hexLen (kappa B L₁ a).toNat) % 16 ^^^
          tiledMask L₂ b (hexLen (kappa B L₁ a).toNat) % 16) % 2 := by
    have h1' : tiledMask L₁ a (hexLen (kappa B L₁ a).toNat) % 2 =
        tiledMask L₁ a (hexLen (kappa B L₁ a).toNat) % 16 % 2 := by omega
    have h2' : tiledMask L₂ b (hexLen (kappa B L₁ a).toNat) % 2 =
        tiledMask L₂ b (hexLen (kappa B L₁ a).toNat) % 16 % 2 := by omega
    rw [show (2 : Nat) = 2 ^ 1 from rfl, Nat.xor_mod_two_pow,
      ← show (2 : Nat) = 2 ^ 1 from rfl, h1', h2']
    rw [show (2 : Nat) = 2 ^ 1 from rfl, ← Nat.xor_mod_two_pow,
      ← show (2 : Nat) = 2 ^ 1 from rfl]
  omega

/-- L=1, even κ, odd `a⊕b`, even width: tile low bit is 1, κxor low bit is 0. -/
theorem L1_odd_xor_even_w_low_bit_ne (B a b : Nat) (hLB : 1 < B)
    (ha : a < 256) (hb : b < 256)
    (hw : hexLen (kappa B 1 a).toNat = hexLen (kappa B 1 b).toNat)
    (heven : hexLen (kappa B 1 a).toNat % 2 = 0)
    (hw2 : 2 ≤ hexLen (kappa B 1 a).toNat)
    (hodd : (a ^^^ b) % 2 = 1) :
    ((kappa B 1 a).toNat ^^^ (kappa B 1 b).toNat) % 2 ≠
      tiledMask 1 (a ^^^ b) (hexLen (kappa B 1 a).toNat) % 2 := by
  have hκa : (kappa B 1 a).toNat % 2 = 0 := by
    have := kappa_even B 1 a hLB; omega
  have hκb : (kappa B 1 b).toNat % 2 = 0 := by
    have := kappa_even B 1 b hLB; omega
  have hxe : ((kappa B 1 a).toNat ^^^ (kappa B 1 b).toNat) % 2 = 0 := by
    rw [show (2 : Nat) = 2 ^ 1 from rfl, Nat.xor_mod_two_pow,
      ← show (2 : Nat) = 2 ^ 1 from rfl, hκa, hκb, Nat.xor_zero]
  have hx : a ^^^ b < 16 ^ (2 * 1) := by
    rw [sixteen_pow]
    exact Nat.xor_lt_two_pow
      (by rw [show (256 : Nat) = 2 ^ 8 from rfl] at ha; exact ha)
      (by rw [show (256 : Nat) = 2 ^ 8 from rfl] at hb; exact hb)
  have hφ : hexLen (kappa B 1 a).toNat % (2 * 1) = 0 := heven
  have hT : tiledMask 1 (a ^^^ b) (hexLen (kappa B 1 a).toNat) % 16 =
      (a ^^^ b) % 16 := by
    have := tiledMask_low_hex_of_rot 1 (a ^^^ b) (hexLen (kappa B 1 a).toNat)
      (by decide) hx hw2
    simpa [hφ] using this
  have hTodd : tiledMask 1 (a ^^^ b) (hexLen (kappa B 1 a).toNat) % 2 = 1 := by
    have : (a ^^^ b) % 16 % 2 = 1 := by omega
    have h2 : tiledMask 1 (a ^^^ b) (hexLen (kappa B 1 a).toNat) % 2 =
        tiledMask 1 (a ^^^ b) (hexLen (kappa B 1 a).toNat) % 16 % 2 := by omega
    omega
  omega

/-- L=1 odd-xor + even width + even κ ⇒ low-hex miss ⇒ no collision. -/
theorem no_collision_L1_odd_xor_even_w (B a b : Nat) (hLB : 1 < B)
    (ha : a < 256) (hb : b < 256)
    (hw : hexLen (kappa B 1 a).toNat = hexLen (kappa B 1 b).toNat)
    (heven : hexLen (kappa B 1 a).toNat % 2 = 0)
    (hw2 : 2 ≤ hexLen (kappa B 1 a).toNat)
    (hodd : (a ^^^ b) % 2 = 1) :
    XorFinite.digest B (1, a) ≠ XorFinite.digest B (1, b) := by
  apply no_collision_of_low_hex_ne B 1 a b (by decide) hw
  have hbit := L1_odd_xor_even_w_low_bit_ne B a b hLB ha hb hw heven hw2 hodd
  omega

/-- L=1 odd width: low hex = high nibble (unbounded, via rot). -/
theorem tiledMask_one_low_hex_odd_w (n w : Nat) (hn : n < 256)
    (hw2 : 2 ≤ w) (hodd : w % 2 = 1) :
    tiledMask 1 n w % 16 = (n / 16) % 16 := by
  have hx : n < 16 ^ (2 * 1) := by
    have : 16 ^ (2 * 1) = 256 := by decide
    omega
  have h := tiledMask_low_hex_of_rot 1 n w (by decide) hx hw2
  -- w odd ⇒ w % 2 = 1 ≠ 0
  have hφ : w % (2 * 1) = 1 := by omega
  simp only [hφ, ↓reduceIte, show 2 * 1 - 1 = 1 from rfl] at h
  exact h

/-- L=1, even κ, odd width, odd high-nibble of `a⊕b` ⇒ no collision. -/
theorem no_collision_L1_odd_high_nibble_odd_w (B a b : Nat) (hLB : 1 < B)
    (ha : a < 256) (hb : b < 256)
    (hw : hexLen (kappa B 1 a).toNat = hexLen (kappa B 1 b).toNat)
    (hoddw : hexLen (kappa B 1 a).toNat % 2 = 1)
    (hw2 : 2 ≤ hexLen (kappa B 1 a).toNat)
    (hodd : ((a ^^^ b) / 16) % 2 = 1) :
    XorFinite.digest B (1, a) ≠ XorFinite.digest B (1, b) := by
  apply no_collision_odd_rot_hex_of_even_kappa B 1 a b (by decide) hLB ha hb hw hw2
  have hφ : hexLen (kappa B 1 a).toNat % (2 * 1) = 1 := by omega
  rw [hφ, if_neg (by decide : ¬ (1 : Nat) = 0)]
  simpa [show 2 * 1 - 1 = 1 from rfl, Nat.pow_one] using hodd

/-! ### 6aq. Cross tile digit period + effective packing (spine)
Probe: `Ta ⊕ Tb = tiledMask L* (crossTileEff) w` and, when `cp ∣ w = q·cp`,
`Ta⊕Tb ≡ q·eff (mod 16^{cp}−1)`.  Digit period of `msgHexDigit` is the first
step; full cross-tile equality is next.
-/

/-- Hex digits of a message are period-`2L`. -/
theorem msgHexDigit_period (L n0 j : Nat) :
    msgHexDigit L n0 j = msgHexDigit L n0 (j % (2 * L)) := by
  simp only [msgHexDigit, Nat.mod_mod]

/-- `crossPeriod` is a multiple of `2L₁` and of `2L₂`. -/
theorem twoL_dvd_crossPeriod_left (L₁ L₂ : Nat) :
    2 * L₁ ∣ crossPeriod L₁ L₂ :=
  Nat.dvd_lcm_left _ _

theorem twoL_dvd_crossPeriod_right (L₁ L₂ : Nat) :
    2 * L₂ ∣ crossPeriod L₁ L₂ :=
  Nat.dvd_lcm_right _ _

/-- `crossLstar` recovers half the cross period. -/
theorem crossLstar_mul_two (L₁ L₂ : Nat) :
    2 * crossLstar L₁ L₂ = crossPeriod L₁ L₂ := by
  simp only [crossLstar]
  have : 2 ∣ crossPeriod L₁ L₂ := by
    have h := twoL_dvd_crossPeriod_left L₁ L₂
    exact Nat.dvd_trans ⟨L₁, by omega⟩ h
  exact Nat.mul_div_cancel' this

/-- Appending one hex digit: `(acc·16 + d) % 16 = d` when `d < 16`. -/
theorem append_hex_mod_sixteen (acc d : Nat) (hd : d < 16) :
    (acc * 16 + d) % 16 = d := by
  rw [Nat.add_mod, Nat.mul_comm acc, Nat.mul_mod_right, Nat.zero_add, Nat.mod_mod,
    Nat.mod_eq_of_lt hd]

/-- Appending one hex digit: `(acc·16 + d) / 16 = acc` when `d < 16`. -/
theorem append_hex_div_sixteen (acc d : Nat) (hd : d < 16) :
    (acc * 16 + d) / 16 = acc := by
  rw [Nat.mul_comm acc, Nat.mul_add_div (by decide : 0 < (16 : Nat)),
    Nat.div_eq_of_lt hd, Nat.add_zero]

/-- Digits of a left-packed hex fold: index `k` (MSB = 0) recovers `f k`. -/
theorem foldl_hex_digit_eq (f : Nat → Nat) :
    ∀ n k, k < n → (∀ j, f j < 16) →
      (List.range n).foldl (fun acc j => acc * 16 + f j) 0
          / 16 ^ (n - 1 - k) % 16 = f k
  | 0, k, hk, _ => absurd hk (Nat.not_lt_zero _)
  | n + 1, k, hk, hf => by
    rw [List.range_succ, List.foldl_append, List.foldl_cons, List.foldl_nil]
    have hfn : f n < 16 := hf n
    by_cases hkn : k = n
    · subst hkn
      simp only [Nat.add_sub_cancel, Nat.sub_self, Nat.pow_zero, Nat.div_one]
      exact append_hex_mod_sixteen _ _ hfn
    · have hk' : k < n := by omega
      have hden : n + 1 - 1 - k = (n - 1 - k) + 1 := by omega
      rw [hden, Nat.pow_succ, Nat.mul_comm (16 ^ _), ← Nat.div_div_eq_div_mul,
        append_hex_div_sixteen _ _ hfn]
      exact foldl_hex_digit_eq f n k hk' hf

/-- XOR of two hex digits is still a hex digit. -/
theorem msgHexDigit_lt (L n0 j : Nat) : msgHexDigit L n0 j < 16 :=
  Nat.mod_lt _ (by decide)

/-- `crossPeriod > 0` when both lengths are nonzero. -/
theorem crossPeriod_pos (L₁ L₂ : Nat) (h1 : L₁ ≠ 0) (h2 : L₂ ≠ 0) :
    0 < crossPeriod L₁ L₂ := by
  apply Nat.pos_of_ne_zero
  intro hz
  have hz' : Nat.lcm (2 * L₁) (2 * L₂) = 0 := by
    simpa [crossPeriod] using hz
  rcases Nat.lcm_eq_zero_iff.mp hz' with h0 | h0
  · omega
  · omega

/-- Digits of `crossTileEff` recover the digitwise XOR on one period. -/
theorem crossTileEff_digit (L₁ a L₂ b k : Nat)
    (hk : k < crossPeriod L₁ L₂) :
    msgHexDigit (crossLstar L₁ L₂) (crossTileEff L₁ a L₂ b) k
      = msgHexDigit L₁ a k ^^^ msgHexDigit L₂ b k := by
  have hcp : 2 * crossLstar L₁ L₂ = crossPeriod L₁ L₂ := crossLstar_mul_two _ _
  simp only [msgHexDigit, crossTileEff]
  have hkmod : k % (2 * crossLstar L₁ L₂) = k := by
    rw [hcp]; exact Nat.mod_eq_of_lt hk
  rw [hkmod, ← hcp]
  refine foldl_hex_digit_eq
    (fun j => msgHexDigit L₁ a j ^^^ msgHexDigit L₂ b j)
    (2 * crossLstar L₁ L₂) k (by rwa [hcp]) ?_
  intro j
  rw [show (16 : Nat) = 2 ^ 4 from rfl]
  exact Nat.xor_lt_two_pow (msgHexDigit_lt _ _ _) (msgHexDigit_lt _ _ _)

/-- Digits of the effective tile equal digitwise XOR at every index. -/
theorem crossTileEff_digit_any (L₁ a L₂ b i : Nat) (h1 : L₁ ≠ 0) (h2 : L₂ ≠ 0) :
    msgHexDigit (crossLstar L₁ L₂) (crossTileEff L₁ a L₂ b) i
      = msgHexDigit L₁ a i ^^^ msgHexDigit L₂ b i := by
  have hpos := crossPeriod_pos L₁ L₂ h1 h2
  have hcp := crossLstar_mul_two L₁ L₂
  have h1d := twoL_dvd_crossPeriod_left L₁ L₂
  have h2d := twoL_dvd_crossPeriod_right L₁ L₂
  have hi : i % crossPeriod L₁ L₂ < crossPeriod L₁ L₂ := Nat.mod_lt _ hpos
  have hdig := crossTileEff_digit L₁ a L₂ b _ hi
  have hLstar : msgHexDigit (crossLstar L₁ L₂) (crossTileEff L₁ a L₂ b) i
      = msgHexDigit (crossLstar L₁ L₂) (crossTileEff L₁ a L₂ b)
          (i % crossPeriod L₁ L₂) := by
    rw [msgHexDigit_period, hcp]
  have hL1 : msgHexDigit L₁ a i = msgHexDigit L₁ a (i % crossPeriod L₁ L₂) := by
    rw [msgHexDigit_period, Eq.symm (Nat.mod_mod_of_dvd i h1d), ← msgHexDigit_period]
  have hL2 : msgHexDigit L₂ b i = msgHexDigit L₂ b (i % crossPeriod L₁ L₂) := by
    rw [msgHexDigit_period, Eq.symm (Nat.mod_mod_of_dvd i h2d), ← msgHexDigit_period]
  rw [hLstar, hL1, hL2, hdig]

/-- `step` appends `msgHexDigit`. -/
theorem step_eq_msgHexDigit (L n acc i : Nat) :
    step L n acc i = acc * 16 + msgHexDigit L n i := rfl

/-- Cross same-width tiles equal the L*-tile of the effective message. -/
theorem tiledMask_cross_eq_eff (L₁ a L₂ b w : Nat) (h1 : L₁ ≠ 0) (h2 : L₂ ≠ 0) :
    tiledMask L₁ a w ^^^ tiledMask L₂ b w
      = tiledMask (crossLstar L₁ L₂) (crossTileEff L₁ a L₂ b) w := by
  rw [tiledMask_eq_foldl, tiledMask_eq_foldl, tiledMask_eq_foldl]
  have hdig : ∀ i, msgHexDigit (crossLstar L₁ L₂) (crossTileEff L₁ a L₂ b) i
      = msgHexDigit L₁ a i ^^^ msgHexDigit L₂ b i :=
    fun i => crossTileEff_digit_any L₁ a L₂ b i h1 h2
  have hxor : ∀ (l : List Nat) (x y : Nat),
      l.foldl (step L₁ a) x ^^^ l.foldl (step L₂ b) y
        = l.foldl (fun acc i =>
            acc * 16 + (msgHexDigit L₁ a i ^^^ msgHexDigit L₂ b i)) (x ^^^ y) := by
    intro l
    induction l with
    | nil => intro x y; rfl
    | cons i l ih =>
      intro x y
      simp only [List.foldl_cons]
      rw [ih]
      congr 1
      rw [step_eq_msgHexDigit, step_eq_msgHexDigit]
      exact append_xor _ _ _ _
        (msgHexDigit_lt _ _ _) (msgHexDigit_lt _ _ _)
  have heff : ∀ (l : List Nat) (x : Nat),
      l.foldl (fun acc i =>
          acc * 16 + (msgHexDigit L₁ a i ^^^ msgHexDigit L₂ b i)) x
        = l.foldl (step (crossLstar L₁ L₂) (crossTileEff L₁ a L₂ b)) x := by
    intro l
    induction l with
    | nil => intro x; rfl
    | cons i l ih =>
      intro x
      simp only [List.foldl_cons]
      rw [ih, step_eq_msgHexDigit, hdig i]
  have hx := hxor (List.range w) 0 0
  simp only [Nat.xor_zero] at hx
  rw [hx, heff (List.range w) 0]

/-- `crossTileEff` fits in `crossPeriod` hex digits. -/
theorem crossTileEff_lt (L₁ a L₂ b : Nat) :
    crossTileEff L₁ a L₂ b < 16 ^ crossPeriod L₁ L₂ := by
  have hf : ∀ j, msgHexDigit L₁ a j ^^^ msgHexDigit L₂ b j < 16 := by
    intro j
    rw [show (16 : Nat) = 2 ^ 4 from rfl]
    exact Nat.xor_lt_two_pow (msgHexDigit_lt _ _ _) (msgHexDigit_lt _ _ _)
  have hfold : ∀ n,
      (List.range n).foldl (fun acc j =>
          acc * 16 + (msgHexDigit L₁ a j ^^^ msgHexDigit L₂ b j)) 0
        < 16 ^ n := by
    intro n
    induction n with
    | zero =>
      simp only [List.range_zero, List.foldl_nil, Nat.pow_zero]
      decide
    | succ n ih =>
      rw [List.range_succ, List.foldl_append, List.foldl_cons, List.foldl_nil,
        Nat.pow_succ]
      have hfn := hf n
      have hmul := Nat.mul_lt_mul_of_pos_right ih (by decide : 0 < (16 : Nat))
      omega
  simpa [crossTileEff] using hfold (crossPeriod L₁ L₂)

/-- When `w = q·crossPeriod`, the cross tile ≡ `q·eff` mod `16^{cp}−1`. -/
theorem tiledMask_cross_mod_period_mul (L₁ a L₂ b : Nat) (h1 : L₁ ≠ 0) (h2 : L₂ ≠ 0) :
    ∀ q, 1 ≤ q →
      (tiledMask L₁ a (q * crossPeriod L₁ L₂) ^^^
          tiledMask L₂ b (q * crossPeriod L₁ L₂))
        % (16 ^ crossPeriod L₁ L₂ - 1)
        = (q * crossTileEff L₁ a L₂ b) % (16 ^ crossPeriod L₁ L₂ - 1) := by
  intro q hq
  have hcp := crossLstar_mul_two L₁ L₂
  have hL : crossLstar L₁ L₂ ≠ 0 := by
    intro hz
    have : crossPeriod L₁ L₂ = 0 := by rw [← hcp, hz, Nat.mul_zero]
    exact absurd this (Nat.ne_of_gt (crossPeriod_pos L₁ L₂ h1 h2))
  have htile := tiledMask_cross_eq_eff L₁ a L₂ b (q * crossPeriod L₁ L₂) h1 h2
  rw [htile, ← hcp]
  have heff : crossTileEff L₁ a L₂ b < 16 ^ (2 * crossLstar L₁ L₂) := by
    rw [hcp]; exact crossTileEff_lt L₁ a L₂ b
  have hmod :=
    tiledMask_mod_period_mul (crossLstar L₁ L₂) (crossTileEff L₁ a L₂ b) hL heff q hq
  simpa [periodMod, hcp] using hmod

/-- Cross mul-period kill: disagreeing `κxor` vs `q·eff` mod `16^{cp}−1`. -/
theorem no_collision_cross_of_period_qn_ne (B L₁ L₂ a b q : Nat)
    (h1 : L₁ ≠ 0) (h2 : L₂ ≠ 0)
    (hw : hexLen (kappa B L₁ a).toNat = hexLen (kappa B L₂ b).toNat)
    (hq : 1 ≤ q)
    (hwq : hexLen (kappa B L₁ a).toNat = q * crossPeriod L₁ L₂)
    (hne :
      ((kappa B L₁ a).toNat ^^^ (kappa B L₂ b).toNat)
          % (16 ^ crossPeriod L₁ L₂ - 1) ≠
        (q * crossTileEff L₁ a L₂ b) % (16 ^ crossPeriod L₁ L₂ - 1)) :
    XorFinite.digest B (L₁, a) ≠ XorFinite.digest B (L₂, b) := by
  intro hcoll
  have hiff :=
    (digest_collision_iff_cross_same_width B L₁ L₂ a b h1 h2 hw).mp hcoll
  have hmod := tiledMask_cross_mod_period_mul L₁ a L₂ b h1 h2 q hq
  rw [← hwq] at hmod
  exact hne (by rw [hiff, hmod])

/-! ### 6ar. Full-period tile prefix
The leading `2L` hex digits of a width-`w ≥ 2L` tile are exactly the message
`n` (when `n < 16^{2L}`).  Same-L collision forces that prefix on `κxor`;
cross collision forces the `crossPeriod`-digit `eff` prefix.
-/

/-- Full-period prefix: `tiledMask L n w / 16^{w−2L} = n` for `w ≥ 2L`. -/
theorem tiledMask_full_prefix (L n w : Nat) (hn : n < 16 ^ (2 * L))
    (hw : 2 * L ≤ w) :
    tiledMask L n w / 16 ^ (w - 2 * L) = n := by
  have htop := tiledMask_top L n w (2 * L) hw
  have hpref := tiledMask_prefix L n (2 * L) (Nat.le_refl _)
  rw [htop, hpref, Nat.sub_self, Nat.pow_zero, Nat.div_one, Nat.mod_eq_of_lt hn]

/-- Same-L collision ⇒ leading `2L` hex of `κxor` equal `a⊕b`. -/
theorem collision_forces_tile_prefix (B L a b : Nat) (hL : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hcoll : XorFinite.digest B (L, a) = XorFinite.digest B (L, b)) :
    ((kappa B L a).toNat ^^^ (kappa B L b).toNat)
        / 16 ^ (hexLen (kappa B L a).toNat - 2 * L)
      = a ^^^ b := by
  have hiff := (XorTile.digest_collision_iff B L a b hL hw).mp hcoll
  have h256 : (256 : Nat) ^ L = 2 ^ (4 * (2 * L)) := by
    rw [show (256 : Nat) = 2 ^ 8 from rfl, ← Nat.pow_mul]
    congr 1; omega
  have hx : a ^^^ b < 16 ^ (2 * L) := by
    rw [sixteen_pow]
    exact Nat.xor_lt_two_pow (h256 ▸ ha) (h256 ▸ hb)
  have hpref :=
    tiledMask_full_prefix L (a ^^^ b) (hexLen (kappa B L a).toNat) hx hw2
  rw [hiff, hpref]

/-- Miss the tile-prefix obligation ⇒ no same-L same-width collision. -/
theorem no_collision_of_tile_prefix_ne (B L a b : Nat) (hL : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hne :
      ((kappa B L a).toNat ^^^ (kappa B L b).toNat)
          / 16 ^ (hexLen (kappa B L a).toNat - 2 * L) ≠
        a ^^^ b) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  intro hcoll
  exact hne (collision_forces_tile_prefix B L a b hL ha hb hw hw2 hcoll)

/-- Cross tile leading `cp` hex digits equal `eff` when `w ≥ cp`. -/
theorem tiledMask_cross_full_prefix (L₁ a L₂ b w : Nat)
    (h1 : L₁ ≠ 0) (h2 : L₂ ≠ 0) (hw : crossPeriod L₁ L₂ ≤ w) :
    (tiledMask L₁ a w ^^^ tiledMask L₂ b w)
        / 16 ^ (w - crossPeriod L₁ L₂)
      = crossTileEff L₁ a L₂ b := by
  have hcp := crossLstar_mul_two L₁ L₂
  have htile := tiledMask_cross_eq_eff L₁ a L₂ b w h1 h2
  have heff := crossTileEff_lt L₁ a L₂ b
  have hw' : 2 * crossLstar L₁ L₂ ≤ w := by rw [hcp]; exact hw
  have hpref :=
    tiledMask_full_prefix (crossLstar L₁ L₂) (crossTileEff L₁ a L₂ b) w
      (by rwa [hcp]) hw'
  rw [htile, ← hcp, hpref]

/-- Cross same-width collision ⇒ leading `cp` hex of `κxor` equal `eff`. -/
theorem collision_forces_cross_tile_prefix (B L₁ L₂ a b : Nat)
    (h1 : L₁ ≠ 0) (h2 : L₂ ≠ 0)
    (hw : hexLen (kappa B L₁ a).toNat = hexLen (kappa B L₂ b).toNat)
    (hw2 : crossPeriod L₁ L₂ ≤ hexLen (kappa B L₁ a).toNat)
    (hcoll : XorFinite.digest B (L₁, a) = XorFinite.digest B (L₂, b)) :
    ((kappa B L₁ a).toNat ^^^ (kappa B L₂ b).toNat)
        / 16 ^ (hexLen (kappa B L₁ a).toNat - crossPeriod L₁ L₂)
      = crossTileEff L₁ a L₂ b := by
  have hiff :=
    (digest_collision_iff_cross_same_width B L₁ L₂ a b h1 h2 hw).mp hcoll
  have hpref :=
    tiledMask_cross_full_prefix L₁ a L₂ b (hexLen (kappa B L₁ a).toNat) h1 h2 hw2
  rw [hiff, hpref]

/-- Miss the cross tile-prefix ⇒ no same-width cross collision. -/
theorem no_collision_cross_of_tile_prefix_ne (B L₁ L₂ a b : Nat)
    (h1 : L₁ ≠ 0) (h2 : L₂ ≠ 0)
    (hw : hexLen (kappa B L₁ a).toNat = hexLen (kappa B L₂ b).toNat)
    (hw2 : crossPeriod L₁ L₂ ≤ hexLen (kappa B L₁ a).toNat)
    (hne :
      ((kappa B L₁ a).toNat ^^^ (kappa B L₂ b).toNat)
          / 16 ^ (hexLen (kappa B L₁ a).toNat - crossPeriod L₁ L₂) ≠
        crossTileEff L₁ a L₂ b) :
    XorFinite.digest B (L₁, a) ≠ XorFinite.digest B (L₂, b) := by
  intro hcoll
  exact hne (collision_forces_cross_tile_prefix B L₁ L₂ a b h1 h2 hw hw2 hcoll)

/-! ### 6as. Two-block / phase-0 end-block obligations
When `w ≥ 4L` the tile's leading `4L` hex digits are `n‖n`.  At phase 0 the
low `2L` hex digits are `n`.  A same-L collision forces both ends on `κxor`.
`16² ≡ −1 (mod 257)` seeds the forthcoming L=1 mod-257 tile analysis.
-/

/-- Width-`4L` tile is exactly `n‖n`. -/
theorem tiledMask_two_period_eq (L n : Nat) (hn : n < 16 ^ (2 * L)) :
    tiledMask L n (4 * L) = n * 16 ^ (2 * L) + n := by
  have h := tiledMask_append_period L n 1 hn
  simpa [show (1 + 1) * (2 * L) = 4 * L by omega, Nat.one_mul,
    tiledMask_period_eq L n hn] using h

/-- Leading `4L` hex digits of a width-`w ≥ 4L` tile are `n‖n`. -/
theorem tiledMask_two_block_prefix (L n w : Nat) (hn : n < 16 ^ (2 * L))
    (hw : 4 * L ≤ w) :
    tiledMask L n w / 16 ^ (w - 4 * L) = n * 16 ^ (2 * L) + n := by
  rw [tiledMask_top L n w (4 * L) hw, tiledMask_two_period_eq L n hn]

/-- Same-L collision with `w ≥ 4L` ⇒ leading `4L` hex of `κxor` are `(a⊕b)‖(a⊕b)`. -/
theorem collision_forces_two_block_prefix (B L a b : Nat) (hL : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw4 : 4 * L ≤ hexLen (kappa B L a).toNat)
    (hcoll : XorFinite.digest B (L, a) = XorFinite.digest B (L, b)) :
    ((kappa B L a).toNat ^^^ (kappa B L b).toNat)
        / 16 ^ (hexLen (kappa B L a).toNat - 4 * L)
      = (a ^^^ b) * 16 ^ (2 * L) + (a ^^^ b) := by
  have hiff := (XorTile.digest_collision_iff B L a b hL hw).mp hcoll
  have h256 : (256 : Nat) ^ L = 2 ^ (4 * (2 * L)) := by
    rw [show (256 : Nat) = 2 ^ 8 from rfl, ← Nat.pow_mul]
    congr 1; omega
  have hx : a ^^^ b < 16 ^ (2 * L) := by
    rw [sixteen_pow]
    exact Nat.xor_lt_two_pow (h256 ▸ ha) (h256 ▸ hb)
  have hpref :=
    tiledMask_two_block_prefix L (a ^^^ b) (hexLen (kappa B L a).toNat) hx hw4
  rw [hiff, hpref]

/-- Second-block (two-period) miss ⇒ no same-L collision at `w ≥ 4L`. -/
theorem no_collision_of_two_block_prefix_ne (B L a b : Nat) (hL : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw4 : 4 * L ≤ hexLen (kappa B L a).toNat)
    (hne :
      ((kappa B L a).toNat ^^^ (kappa B L b).toNat)
          / 16 ^ (hexLen (kappa B L a).toNat - 4 * L) ≠
        (a ^^^ b) * 16 ^ (2 * L) + (a ^^^ b)) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  intro hcoll
  exact hne (collision_forces_two_block_prefix B L a b hL ha hb hw hw4 hcoll)

/-- Same-L collision at phase 0 ⇒ low `2L` hex of `κxor` equal `a⊕b`. -/
theorem collision_forces_tile_low (B L a b : Nat) (hL : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hmul : 2 * L ∣ hexLen (kappa B L a).toNat)
    (hw2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hcoll : XorFinite.digest B (L, a) = XorFinite.digest B (L, b)) :
    ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % 16 ^ (2 * L) = a ^^^ b := by
  have hiff := (XorTile.digest_collision_iff B L a b hL hw).mp hcoll
  have h256 : (256 : Nat) ^ L = 2 ^ (4 * (2 * L)) := by
    rw [show (256 : Nat) = 2 ^ 8 from rfl, ← Nat.pow_mul]
    congr 1; omega
  have hx : a ^^^ b < 16 ^ (2 * L) := by
    rw [sixteen_pow]
    exact Nat.xor_lt_two_pow (h256 ▸ ha) (h256 ▸ hb)
  have hlow :=
    tiledMask_low L (a ^^^ b) (hexLen (kappa B L a).toNat) hx hmul hw2
  rw [hiff, hlow]

/-- Phase-0 low-block miss ⇒ no same-L collision. -/
theorem no_collision_of_tile_low_ne (B L a b : Nat) (hL : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hmul : 2 * L ∣ hexLen (kappa B L a).toNat)
    (hw2 : 2 * L ≤ hexLen (kappa B L a).toNat)
    (hne :
      ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % 16 ^ (2 * L) ≠ a ^^^ b) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  intro hcoll
  exact hne (collision_forces_tile_low B L a b hL ha hb hw hmul hw2 hcoll)

/-- Phase-0 with `w ≥ 4L`: prefix∧low both equal `n` is the two-block obligation. -/
theorem no_collision_phase0_of_prefix_low_ne (B L a b : Nat) (hL : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hmul : 2 * L ∣ hexLen (kappa B L a).toNat)
    (hw4 : 4 * L ≤ hexLen (kappa B L a).toNat)
    (hne :
      ((kappa B L a).toNat ^^^ (kappa B L b).toNat)
            / 16 ^ (hexLen (kappa B L a).toNat - 2 * L) ≠
          a ^^^ b ∨
        ((kappa B L a).toNat ^^^ (kappa B L b).toNat) % 16 ^ (2 * L) ≠
          a ^^^ b) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  intro hcoll
  cases hne with
  | inl hp =>
    exact no_collision_of_tile_prefix_ne B L a b hL ha hb hw (by omega) hp hcoll
  | inr hl =>
    exact no_collision_of_tile_low_ne B L a b hL ha hb hw hmul (by omega) hl hcoll

/-- `16² ≡ −1 (mod 257)`. -/
theorem sixteen_sq_mod_257 : 16 ^ 2 % 257 = 256 := by decide

/-- Prefix match at width `w ≥ 2`: `κxor = n·16^{w−2} + R`. -/
theorem kappa_xor_of_tile_prefix_L1 {κx n w : Nat}
    (_hw : 2 ≤ w) (hp : κx / 16 ^ (w - 2) = n) :
    κx = n * 16 ^ (w - 2) + κx % 16 ^ (w - 2) := by
  have h := Nat.div_add_mod κx (16 ^ (w - 2))
  rw [hp, Nat.mul_comm] at h
  exact h.symm

/-! ### 6at. L=1 mod-257 + limb XOR algebra
`16² ≡ −1 (mod 257)` collapses an even-width L=1 tile to `0` (q even) or `n`
(q odd).  Prefix writes `κxor = n·16^{w−2}+R`.  Hex-aligned XOR splits across
`16^k` place values, so a two-block `n‖n` obligation is `A1⊕B1 = A2⊕B2 = n`.
-/

/-- Hex-aligned XOR splits across a place value `16^k`. -/
theorem xor_div_sixteen_pow (a b k : Nat) :
    (a ^^^ b) / 16 ^ k = a / 16 ^ k ^^^ b / 16 ^ k := by
  rw [XorTile.sixteen_pow, Nat.xor_div_two_pow]

theorem xor_mod_sixteen_pow (a b k : Nat) :
    (a ^^^ b) % 16 ^ k = a % 16 ^ k ^^^ b % 16 ^ k := by
  rw [XorTile.sixteen_pow, Nat.xor_mod_two_pow]

/-- Appending one L=1 period: `T_{2(q+1)} = T_{2q}·256 + n`. -/
theorem tiledMask_one_append_pair (n q : Nat) (hn : n < 256) :
    tiledMask 1 n (2 * (q + 1)) = tiledMask 1 n (2 * q) * 256 + n := by
  have h := tiledMask_append_period 1 n q (by simpa using hn)
  simpa [show (q + 1) * (2 * 1) = 2 * (q + 1) by omega,
    show q * (2 * 1) = 2 * q by omega,
    show (16 : Nat) ^ (2 * 1) = 256 by decide] using h

/-- Even powers of `256` are `1` mod `257` (`256 ≡ −1`). -/
theorem two_fifty_six_pow_even_mod_257 (k : Nat) : 256 ^ (2 * k) % 257 = 1 := by
  induction k with
  | zero => decide
  | succ k ih =>
    have h : 2 * (k + 1) = 2 * k + 2 := by omega
    calc
      256 ^ (2 * (k + 1)) % 257
          = 256 ^ (2 * k + 2) % 257 := by rw [h]
      _ = (256 ^ (2 * k) * 256 ^ 2) % 257 := by rw [Nat.pow_add]
      _ = (256 ^ (2 * k) % 257 * (256 ^ 2 % 257)) % 257 := by rw [Nat.mul_mod]
      _ = (1 * (256 ^ 2 % 257)) % 257 := by rw [ih]
      _ = 1 := by decide

/-- Odd powers of `256` are `256` mod `257`. -/
theorem two_fifty_six_pow_odd_mod_257 (k : Nat) :
    256 ^ (2 * k + 1) % 257 = 256 := by
  calc
    256 ^ (2 * k + 1) % 257
        = (256 ^ (2 * k) * 256) % 257 := by rw [Nat.pow_succ]
    _ = (256 ^ (2 * k) % 257 * (256 % 257)) % 257 := by rw [Nat.mul_mod]
    _ = (1 * (256 % 257)) % 257 := by rw [two_fifty_six_pow_even_mod_257 k]
    _ = 256 := by decide

/-- For even `q ≥ 2`, `16^{2q−2} ≡ 256 (mod 257)`. -/
theorem sixteen_pow_w_minus_two_mod_257_even_q (q : Nat)
    (hq : 2 ≤ q) (_hqe : q % 2 = 0) :
    16 ^ (2 * q - 2) % 257 = 256 := by
  have hqw : 2 * q - 2 = 2 * (q - 1) := by omega
  have ⟨k, hk⟩ : ∃ k, q - 1 = 2 * k + 1 := ⟨(q - 1) / 2, by omega⟩
  rw [hqw, Nat.pow_mul, show (16 : Nat) ^ 2 = 256 by decide, hk,
    two_fifty_six_pow_odd_mod_257]

/-- For odd `q ≥ 1`, `16^{2q−2} ≡ 1 (mod 257)`. -/
theorem sixteen_pow_w_minus_two_mod_257_odd_q (q : Nat)
    (_hq : 1 ≤ q) (_hqo : q % 2 = 1) :
    16 ^ (2 * q - 2) % 257 = 1 := by
  have hqw : 2 * q - 2 = 2 * (q - 1) := by omega
  have ⟨k, hk⟩ : ∃ k, q - 1 = 2 * k := ⟨(q - 1) / 2, by omega⟩
  rw [hqw, Nat.pow_mul, show (16 : Nat) ^ 2 = 256 by decide, hk,
    two_fifty_six_pow_even_mod_257]

/-- Finite check: even-`q` L=1 tile ≡ 0 (mod 257) for `q ≤ 32`. -/
theorem tiledMask_one_mod_257_even_q_decide :
    ((List.range 256).all fun n =>
      (List.range 16).all fun k =>
        decide (tiledMask 1 n (2 * (2 * (k + 1))) % 257 = 0)) = true := by
  native_decide

theorem tiledMask_one_mod_257_of_even_q (n q : Nat) (hn : n < 256)
    (hq : q % 2 = 0) (hq0 : 1 ≤ q) (hqb : q ≤ 32) :
    tiledMask 1 n (2 * q) % 257 = 0 := by
  have ⟨k, hk⟩ : ∃ k, q = 2 * (k + 1) := ⟨q / 2 - 1, by omega⟩
  have hk' : k < 16 := by omega
  have hall := tiledMask_one_mod_257_even_q_decide
  have hn' := List.all_eq_true.mp hall n (List.mem_range.mpr hn)
  have hk'' := List.all_eq_true.mp hn' k (List.mem_range.mpr hk')
  simpa [hk] using of_decide_eq_true hk''

/-- Finite check: odd-`q` L=1 tile ≡ `n` (mod 257) for `q ≤ 31`. -/
theorem tiledMask_one_mod_257_odd_q_decide :
    ((List.range 256).all fun n =>
      (List.range 16).all fun k =>
        decide (tiledMask 1 n (2 * (2 * k + 1)) % 257 = n % 257)) = true := by
  native_decide

theorem tiledMask_one_mod_257_of_odd_q (n q : Nat) (hn : n < 256)
    (hq : q % 2 = 1) (hqb : q ≤ 31) :
    tiledMask 1 n (2 * q) % 257 = n % 257 := by
  have ⟨k, hk⟩ : ∃ k, q = 2 * k + 1 := ⟨q / 2, by omega⟩
  have hk' : k < 16 := by omega
  have hall := tiledMask_one_mod_257_odd_q_decide
  have hn' := List.all_eq_true.mp hall n (List.mem_range.mpr hn)
  have hk'' := List.all_eq_true.mp hn' k (List.mem_range.mpr hk')
  simpa [hk] using of_decide_eq_true hk''

private theorem two_dvd_sixteen_pow_of_pos (t : Nat) (ht : 0 < t) : 2 ∣ 16 ^ t := by
  obtain ⟨k, rfl⟩ : ∃ k, t = k + 1 := ⟨t - 1, by omega⟩
  rw [Nat.pow_succ]
  exact ⟨8 * 16 ^ k, by omega⟩

/-- Even κ ⇒ even prefix remainder when `w ≥ 3`. -/
theorem prefixRem_even_of_kappa_even (ka kb w : Nat)
    (hw : 3 ≤ w) (heka : ka % 2 = 0) (hekb : kb % 2 = 0) :
    ((ka ^^^ kb) % 16 ^ (w - 2)) % 2 = 0 := by
  rw [xor_mod_sixteen_pow]
  have hd : 2 ∣ 16 ^ (w - 2) := two_dvd_sixteen_pow_of_pos (w - 2) (by omega)
  have hka : (ka % 16 ^ (w - 2)) % 2 = 0 := by
    rw [Nat.mod_mod_of_dvd ka hd, heka]
  have hkb : (kb % 16 ^ (w - 2)) % 2 = 0 := by
    rw [Nat.mod_mod_of_dvd kb hd, hekb]
  rw [show (2 : Nat) = 2 ^ 1 from rfl, Nat.xor_mod_two_pow,
    ← show (2 : Nat) = 2 ^ 1 from rfl, hka, hkb]
  decide

/-- Prefix decomposition identity (exact, hence also mod 257). -/
theorem kappa_xor_prefix_mod_257 (κx n w R : Nat)
    (hw : 2 ≤ w)
    (hp : κx / 16 ^ (w - 2) = n) (hR : R = κx % 16 ^ (w - 2)) :
    κx % 257 = (n * 16 ^ (w - 2) + R) % 257 := by
  have hdecomp := kappa_xor_of_tile_prefix_L1 hw hp
  rw [← hR] at hdecomp
  rw [hdecomp]

/-- Limb XOR at a power-of-two place: `(A·M+a) ⊕ (B·M+b) = (A⊕B)·M + (a⊕b)`. -/
theorem xor_mul_two_pow_add (A B a b k : Nat)
    (ha : a < 2 ^ k) (hb : b < 2 ^ k) :
    (A * 2 ^ k + a) ^^^ (B * 2 ^ k + b) = (A ^^^ B) * 2 ^ k + (a ^^^ b) := by
  have hx : a ^^^ b < 2 ^ k := Nat.xor_lt_two_pow ha hb
  simp only [Nat.mul_comm A, Nat.mul_comm B, Nat.mul_comm (A ^^^ B)]
  apply Nat.eq_of_testBit_eq
  intro j
  rw [Nat.testBit_xor, Nat.testBit_two_pow_mul_add _ ha, Nat.testBit_two_pow_mul_add _ hb,
    Nat.testBit_two_pow_mul_add _ hx]
  by_cases hj : j < k
  · simp [hj, Nat.testBit_xor]
  · simp [hj, Nat.testBit_xor]

/-- Same with hex place `16^{2L}`. -/
theorem xor_mul_sixteen_pow_add (A B a b L : Nat)
    (ha : a < 16 ^ (2 * L)) (hb : b < 16 ^ (2 * L)) :
    (A * 16 ^ (2 * L) + a) ^^^ (B * 16 ^ (2 * L) + b) =
      (A ^^^ B) * 16 ^ (2 * L) + (a ^^^ b) := by
  simpa [XorTile.sixteen_pow] using
    xor_mul_two_pow_add A B a b (4 * (2 * L))
      (by rwa [← XorTile.sixteen_pow]) (by rwa [← XorTile.sixteen_pow])

/-- Two-block `n‖n` ⇔ both limbs XOR to `n`. -/
theorem two_block_iff_limb_xors (A1 A2 B1 B2 n L : Nat)
    (hA2 : A2 < 16 ^ (2 * L)) (hB2 : B2 < 16 ^ (2 * L))
    (hn : n < 16 ^ (2 * L)) :
    ((A1 * 16 ^ (2 * L) + A2) ^^^ (B1 * 16 ^ (2 * L) + B2) =
        n * 16 ^ (2 * L) + n) ↔
      (A1 ^^^ B1 = n ∧ A2 ^^^ B2 = n) := by
  have hpos : 0 < 16 ^ (2 * L) := Nat.pow_pos (by decide)
  have hxor_lt : A2 ^^^ B2 < 16 ^ (2 * L) := by
    rw [XorTile.sixteen_pow]
    exact Nat.xor_lt_two_pow (by rwa [← XorTile.sixteen_pow]) (by rwa [← XorTile.sixteen_pow])
  constructor
  · intro h
    rw [xor_mul_sixteen_pow_add A1 B1 A2 B2 L hA2 hB2] at h
    have hdiv := congrArg (· / 16 ^ (2 * L)) h
    have hmod := congrArg (· % 16 ^ (2 * L)) h
    rw [Nat.mul_comm (A1 ^^^ B1), Nat.mul_comm n] at hdiv hmod
    rw [Nat.mul_add_div hpos, Nat.div_eq_of_lt hxor_lt, Nat.add_zero,
      Nat.mul_add_div hpos, Nat.div_eq_of_lt hn, Nat.add_zero] at hdiv
    rw [Nat.mul_add_mod, Nat.mod_eq_of_lt hxor_lt, Nat.mul_add_mod, Nat.mod_eq_of_lt hn] at hmod
    exact ⟨hdiv, hmod⟩
  · intro ⟨h1, h2⟩
    rw [xor_mul_sixteen_pow_add A1 B1 A2 B2 L hA2 hB2, h1, h2]

/-- Top two `2L`-hex limbs of a width-`w ≥ 4L` integer. -/
def topLimb (x w L : Nat) : Nat := x / 16 ^ (w - 2 * L)
def secondLimb (x w L : Nat) : Nat := x / 16 ^ (w - 4 * L) % 16 ^ (2 * L)

/-- The leading `4L` hex digits are the two-limb concatenation. -/
theorem top_two_limbs_eq (x w L : Nat) (hw : 4 * L ≤ w) :
    x / 16 ^ (w - 4 * L) =
      topLimb x w L * 16 ^ (2 * L) + secondLimb x w L := by
  unfold topLimb secondLimb
  have hpos : 0 < 16 ^ (2 * L) := Nat.pow_pos (by decide)
  have hsplit : w - 4 * L + 2 * L = w - 2 * L := by omega
  have hdiv : (x / 16 ^ (w - 4 * L)) / 16 ^ (2 * L) = x / 16 ^ (w - 2 * L) := by
    rw [Nat.div_div_eq_div_mul, ← Nat.pow_add, hsplit]
  have hmod := Nat.div_add_mod (x / 16 ^ (w - 4 * L)) (16 ^ (2 * L))
  -- hmod: M * (quot) + rem = x/16^{w-4L}
  rw [hdiv, Nat.mul_comm] at hmod
  exact hmod.symm

/-- Collision ⇒ both period-limbs XOR to `a⊕b`. -/
theorem collision_forces_limb_xors (B L a b : Nat) (hL : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw4 : 4 * L ≤ hexLen (kappa B L a).toNat)
    (hcoll : XorFinite.digest B (L, a) = XorFinite.digest B (L, b)) :
    topLimb (kappa B L a).toNat (hexLen (kappa B L a).toNat) L ^^^
        topLimb (kappa B L b).toNat (hexLen (kappa B L a).toNat) L =
      a ^^^ b ∧
    secondLimb (kappa B L a).toNat (hexLen (kappa B L a).toNat) L ^^^
        secondLimb (kappa B L b).toNat (hexLen (kappa B L a).toNat) L =
      a ^^^ b := by
  have htwo := collision_forces_two_block_prefix B L a b hL ha hb hw hw4 hcoll
  have h256 : (256 : Nat) ^ L = 2 ^ (4 * (2 * L)) := by
    rw [show (256 : Nat) = 2 ^ 8 from rfl, ← Nat.pow_mul]
    congr 1; omega
  have hn : a ^^^ b < 16 ^ (2 * L) := by
    rw [XorTile.sixteen_pow]
    exact Nat.xor_lt_two_pow (h256 ▸ ha) (h256 ▸ hb)
  have hA2 : secondLimb (kappa B L a).toNat (hexLen (kappa B L a).toNat) L < 16 ^ (2 * L) :=
    Nat.mod_lt _ (Nat.pow_pos (by decide))
  have hB2 : secondLimb (kappa B L b).toNat (hexLen (kappa B L a).toNat) L < 16 ^ (2 * L) :=
    Nat.mod_lt _ (Nat.pow_pos (by decide))
  have hsplit := xor_mul_sixteen_pow_add
    (topLimb (kappa B L a).toNat (hexLen (kappa B L a).toNat) L)
    (topLimb (kappa B L b).toNat (hexLen (kappa B L a).toNat) L)
    (secondLimb (kappa B L a).toNat (hexLen (kappa B L a).toNat) L)
    (secondLimb (kappa B L b).toNat (hexLen (kappa B L a).toNat) L) L hA2 hB2
  have htop :
      ((kappa B L a).toNat ^^^ (kappa B L b).toNat) /
          16 ^ (hexLen (kappa B L a).toNat - 4 * L) =
        (topLimb (kappa B L a).toNat (hexLen (kappa B L a).toNat) L ^^^
            topLimb (kappa B L b).toNat (hexLen (kappa B L a).toNat) L) *
            16 ^ (2 * L) +
          (secondLimb (kappa B L a).toNat (hexLen (kappa B L a).toNat) L ^^^
            secondLimb (kappa B L b).toNat (hexLen (kappa B L a).toNat) L) := by
    rw [xor_div_sixteen_pow,
      top_two_limbs_eq (kappa B L a).toNat _ L hw4,
      top_two_limbs_eq (kappa B L b).toNat _ L (hw.symm ▸ hw4), hsplit]
  rw [htop] at htwo
  -- Unique base-`16^{2L}` digits: both limbs match `n`
  have hpos : 0 < 16 ^ (2 * L) := Nat.pow_pos (by decide)
  have hxlt :
      secondLimb (kappa B L a).toNat (hexLen (kappa B L a).toNat) L ^^^
          secondLimb (kappa B L b).toNat (hexLen (kappa B L a).toNat) L <
        16 ^ (2 * L) := by
    rw [XorTile.sixteen_pow]
    exact Nat.xor_lt_two_pow (by rwa [← XorTile.sixteen_pow]) (by rwa [← XorTile.sixteen_pow])
  have hdiv := congrArg (· / 16 ^ (2 * L)) htwo
  have hmod := congrArg (· % 16 ^ (2 * L)) htwo
  rw [Nat.mul_comm (_ ^^^ _), Nat.mul_comm (a ^^^ b)] at hdiv hmod
  rw [Nat.mul_add_div hpos, Nat.div_eq_of_lt hxlt, Nat.add_zero,
    Nat.mul_add_div hpos, Nat.div_eq_of_lt hn, Nat.add_zero] at hdiv
  rw [Nat.mul_add_mod, Nat.mod_eq_of_lt hxlt, Nat.mul_add_mod, Nat.mod_eq_of_lt hn] at hmod
  exact ⟨hdiv, hmod⟩

/-- Second-limb miss ⇒ no same-L collision at `w ≥ 4L`. -/
theorem no_collision_of_second_limb_ne (B L a b : Nat) (hL : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw4 : 4 * L ≤ hexLen (kappa B L a).toNat)
    (hne :
      secondLimb (kappa B L a).toNat (hexLen (kappa B L a).toNat) L ^^^
          secondLimb (kappa B L b).toNat (hexLen (kappa B L a).toNat) L ≠
        a ^^^ b) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  intro hcoll
  exact hne (collision_forces_limb_xors B L a b hL ha hb hw hw4 hcoll).2

/-- Same high quotient: `(c·M+u) ⊕ (c·M+v) = u ⊕ v` for `M = 2^k`. -/
theorem xor_same_quot_mul (c u v k : Nat) (hu : u < 2 ^ k) (hv : v < 2 ^ k) :
    (c * 2 ^ k + u) ^^^ (c * 2 ^ k + v) = u ^^^ v := by
  simpa [Nat.xor_self, Nat.zero_mul, Nat.zero_add] using
    xor_mul_two_pow_add c c u v k hu hv

/-- Same floor-quotient: residue XOR equals the product XOR. -/
theorem xor_mod_eq_of_same_div (a b R k : Nat)
    (h : a * R / 2 ^ k = b * R / 2 ^ k) :
    (a * R % 2 ^ k) ^^^ (b * R % 2 ^ k) = (a * R) ^^^ (b * R) := by
  have hM : 0 < 2 ^ k := Nat.two_pow_pos k
  have hu : a * R % 2 ^ k < 2 ^ k := Nat.mod_lt _ hM
  have hv : b * R % 2 ^ k < 2 ^ k := Nat.mod_lt _ hM
  have ha : a * R % 2 ^ k + 2 ^ k * (a * R / 2 ^ k) = a * R :=
    Nat.mod_add_div (a * R) (2 ^ k)
  have hb : b * R % 2 ^ k + 2 ^ k * (b * R / 2 ^ k) = b * R :=
    Nat.mod_add_div (b * R) (2 ^ k)
  have ha' : a * R / 2 ^ k * 2 ^ k + a * R % 2 ^ k = a * R := by
    rw [Nat.mul_comm, Nat.add_comm, ha]
  have hb' : b * R / 2 ^ k * 2 ^ k + b * R % 2 ^ k = b * R := by
    rw [Nat.mul_comm, Nat.add_comm, hb]
  calc
    (a * R % 2 ^ k) ^^^ (b * R % 2 ^ k)
        = (a * R / 2 ^ k * 2 ^ k + a * R % 2 ^ k) ^^^
            (a * R / 2 ^ k * 2 ^ k + b * R % 2 ^ k) :=
          (xor_same_quot_mul (a * R / 2 ^ k) (a * R % 2 ^ k) (b * R % 2 ^ k) k
            hu hv).symm
    _ = (a * R / 2 ^ k * 2 ^ k + a * R % 2 ^ k) ^^^
          (b * R / 2 ^ k * 2 ^ k + b * R % 2 ^ k) := by rw [h]
    _ = (a * R) ^^^ (b * R) := by rw [ha', hb']

/-! ### 6au. Cross two-block + L=1 mod-257 need
Cross collision at `w ≥ 2·cp` forces leading `2·cp` hex of `κxor` to be
`eff‖eff`.  L=1 even/odd `q` translate a mod-257 tile match into a concrete
need on the prefix remainder `R`.
-/

/-- Leading `2·cp` hex of a cross tile are `eff‖eff` when `w ≥ 2·cp`. -/
theorem tiledMask_cross_two_block_prefix (L₁ a L₂ b w : Nat)
    (h1 : L₁ ≠ 0) (h2 : L₂ ≠ 0)
    (hw : 2 * crossPeriod L₁ L₂ ≤ w) :
    (tiledMask L₁ a w ^^^ tiledMask L₂ b w)
        / 16 ^ (w - 2 * crossPeriod L₁ L₂)
      = crossTileEff L₁ a L₂ b * 16 ^ crossPeriod L₁ L₂ +
          crossTileEff L₁ a L₂ b := by
  have hcp := crossLstar_mul_two L₁ L₂
  have htile := tiledMask_cross_eq_eff L₁ a L₂ b w h1 h2
  have heff := crossTileEff_lt L₁ a L₂ b
  have hw' : 4 * crossLstar L₁ L₂ ≤ w := by
    rw [show 4 * crossLstar L₁ L₂ = 2 * crossPeriod L₁ L₂ by omega]; exact hw
  have htwo :=
    tiledMask_two_block_prefix (crossLstar L₁ L₂) (crossTileEff L₁ a L₂ b) w
      (by rwa [hcp]) hw'
  have hden : w - 2 * crossPeriod L₁ L₂ = w - 4 * crossLstar L₁ L₂ := by omega
  have hrhs : crossTileEff L₁ a L₂ b * 16 ^ crossPeriod L₁ L₂ +
        crossTileEff L₁ a L₂ b =
      crossTileEff L₁ a L₂ b * 16 ^ (2 * crossLstar L₁ L₂) +
        crossTileEff L₁ a L₂ b := by rw [← hcp]
  rw [htile, hden, htwo, hrhs]

/-- Cross same-width collision with `w ≥ 2·cp` ⇒ leading `2·cp` hex are `eff‖eff`. -/
theorem collision_forces_cross_two_block_prefix (B L₁ L₂ a b : Nat)
    (h1 : L₁ ≠ 0) (h2 : L₂ ≠ 0)
    (hw : hexLen (kappa B L₁ a).toNat = hexLen (kappa B L₂ b).toNat)
    (hw2 : 2 * crossPeriod L₁ L₂ ≤ hexLen (kappa B L₁ a).toNat)
    (hcoll : XorFinite.digest B (L₁, a) = XorFinite.digest B (L₂, b)) :
    ((kappa B L₁ a).toNat ^^^ (kappa B L₂ b).toNat)
        / 16 ^ (hexLen (kappa B L₁ a).toNat - 2 * crossPeriod L₁ L₂)
      = crossTileEff L₁ a L₂ b * 16 ^ crossPeriod L₁ L₂ +
          crossTileEff L₁ a L₂ b := by
  have hiff :=
    (digest_collision_iff_cross_same_width B L₁ L₂ a b h1 h2 hw).mp hcoll
  have hpref :=
    tiledMask_cross_two_block_prefix L₁ a L₂ b
      (hexLen (kappa B L₁ a).toNat) h1 h2 hw2
  rw [hiff, hpref]

/-- Cross two-block miss ⇒ no same-width cross collision at `w ≥ 2·cp`. -/
theorem no_collision_cross_of_two_block_ne (B L₁ L₂ a b : Nat)
    (h1 : L₁ ≠ 0) (h2 : L₂ ≠ 0)
    (hw : hexLen (kappa B L₁ a).toNat = hexLen (kappa B L₂ b).toNat)
    (hw2 : 2 * crossPeriod L₁ L₂ ≤ hexLen (kappa B L₁ a).toNat)
    (hne :
      ((kappa B L₁ a).toNat ^^^ (kappa B L₂ b).toNat)
          / 16 ^ (hexLen (kappa B L₁ a).toNat - 2 * crossPeriod L₁ L₂) ≠
        crossTileEff L₁ a L₂ b * 16 ^ crossPeriod L₁ L₂ +
          crossTileEff L₁ a L₂ b) :
    XorFinite.digest B (L₁, a) ≠ XorFinite.digest B (L₂, b) := by
  intro hcoll
  exact hne
    (collision_forces_cross_two_block_prefix B L₁ L₂ a b h1 h2 hw hw2 hcoll)

/-- Reduce `(n·16^{2q−2}+R)` mod 257 using `16^{2q−2} ≡ 256` (even `q`). -/
theorem kappa_prefix_mod_257_even_q (n q R : Nat)
    (hq0 : 2 ≤ q) (hqe : q % 2 = 0) :
    (n * 16 ^ (2 * q - 2) + R) % 257 = (n * 256 + R) % 257 := by
  have hM := sixteen_pow_w_minus_two_mod_257_even_q q hq0 hqe
  have h256 : (256 : Nat) % 257 = 256 := by decide
  rw [Nat.add_mod, Nat.mul_mod, hM, show (256 : Nat) = 256 % 257 from h256.symm,
    ← Nat.mul_mod, ← Nat.add_mod]

/-- Reduce `(n·16^{2q−2}+R)` mod 257 using `16^{2q−2} ≡ 1` (odd `q`). -/
theorem kappa_prefix_mod_257_odd_q (n q R : Nat)
    (hq0 : 1 ≤ q) (hqo : q % 2 = 1) :
    (n * 16 ^ (2 * q - 2) + R) % 257 = (n + R) % 257 := by
  have hM := sixteen_pow_w_minus_two_mod_257_odd_q q hq0 hqo
  rw [Nat.add_mod, Nat.mul_mod, hM, Nat.mul_one, Nat.mod_mod, ← Nat.add_mod]

/-- `n·256 + n = n·257 ≡ 0 (mod 257)`. -/
theorem n_mul_256_add_n_mod_257 (n : Nat) : (n * 256 + n) % 257 = 0 := by
  have h : n * 256 + n = 257 * n := by omega
  rw [h, Nat.mul_mod_right]

/-- Residues `< 257`: if `(a·256 + r) ≡ (a·256 + a) ≡ 0` then `r = a`. -/
theorem mod_257_cancel_256 (a r : Nat) (ha : a < 257) (hr : r < 257)
    (h1 : (a * 256 + r) % 257 = 0) (h2 : (a * 256 + a) % 257 = 0) :
    r = a := by
  have hk1 : a * 256 + r = 257 * ((a * 256 + r) / 257) := by
    have h := Nat.div_add_mod (a * 256 + r) 257
    rw [h1, Nat.add_zero] at h; exact h.symm
  have hk2 : a * 256 + a = 257 * ((a * 256 + a) / 257) := by
    have h := Nat.div_add_mod (a * 256 + a) 257
    rw [h2, Nat.add_zero] at h; exact h.symm
  omega

/-- `(n·256 + R) ≡ 0 (mod 257)` ↔ `R ≡ n (mod 257)`, via `256 ≡ −1`. -/
theorem n_mul_256_add_R_mod_257_iff (n R : Nat) :
    (n * 256 + R) % 257 = 0 ↔ R % 257 = n % 257 := by
  constructor
  · intro h
    have hn : n % 257 < 257 := Nat.mod_lt _ (by decide)
    have hr : R % 257 < 257 := Nat.mod_lt _ (by decide)
    have h256 : (256 : Nat) % 257 = 256 := by decide
    have h0 : ((n % 257) * 256 + R % 257) % 257 = 0 := by
      have : ((n % 257) * 256 + R % 257) % 257 =
          (n * 256 + R) % 257 := by
        calc
          ((n % 257) * 256 + R % 257) % 257
              = ((n % 257) * (256 % 257) + R % 257) % 257 := by rw [h256]
          _ = ((n % 257) * (256 % 257) % 257 + R % 257) % 257 := by
                rw [Nat.add_mod, Nat.mod_mod, ← Nat.add_mod]
          _ = (n * 256 % 257 + R % 257) % 257 := by rw [← Nat.mul_mod]
          _ = (n * 256 + R) % 257 := by rw [← Nat.add_mod]
      rw [this, h]
    have h1 : ((n % 257) * 256 + n % 257) % 257 = 0 :=
      n_mul_256_add_n_mod_257 (n % 257)
    exact mod_257_cancel_256 (n % 257) (R % 257) hn hr h0 h1
  · intro h
    have : (n * 256 + R) % 257 = (n * 256 + n) % 257 := by
      rw [Nat.add_mod, h, ← Nat.add_mod]
    rw [this, n_mul_256_add_n_mod_257]

/-- Even-`q` L=1: tile match mod 257 ↔ `R ≡ n (mod 257)`. -/
theorem tiledMask_one_mod_257_need_even_q (n q R : Nat) (hn : n < 256)
    (hq : q % 2 = 0) (hq0 : 2 ≤ q) (hqb : q ≤ 32) :
    (n * 16 ^ (2 * q - 2) + R) % 257 = tiledMask 1 n (2 * q) % 257 ↔
      R % 257 = n % 257 := by
  have hT := tiledMask_one_mod_257_of_even_q n q hn hq (by omega) hqb
  constructor
  · intro hcongr
    rw [kappa_prefix_mod_257_even_q n q R hq0 hq, hT] at hcongr
    exact (n_mul_256_add_R_mod_257_iff n R).mp hcongr
  · intro hR
    rw [kappa_prefix_mod_257_even_q n q R hq0 hq, hT]
    exact (n_mul_256_add_R_mod_257_iff n R).mpr hR

/-- Odd-`q` L=1: tile match mod 257 ↔ `R ≡ 0 (mod 257)`. -/
theorem tiledMask_one_mod_257_need_odd_q (n q R : Nat) (hn : n < 256)
    (hq : q % 2 = 1) (hqb : q ≤ 31) :
    (n * 16 ^ (2 * q - 2) + R) % 257 = tiledMask 1 n (2 * q) % 257 ↔
      R % 257 = 0 := by
  have hT := tiledMask_one_mod_257_of_odd_q n q hn hq hqb
  have hq0 : 1 ≤ q := by
    cases q with | zero => cases hq | succ _ => omega
  have hnlt : n < 257 := Nat.lt_trans hn (by decide)
  have hnmod : n % 257 = n := Nat.mod_eq_of_lt hnlt
  constructor
  · intro hcongr
    rw [kappa_prefix_mod_257_odd_q n q R hq0 hq, hT, hnmod] at hcongr
    have hr : R % 257 < 257 := Nat.mod_lt _ (by decide)
    have hRmod : (n + R) % 257 = (n + R % 257) % 257 := by
      rw [Nat.add_mod, hnmod]
    rw [hRmod] at hcongr
    have hdecomp := Nat.div_add_mod (n + R % 257) 257
    rw [hcongr] at hdecomp
    -- 257 * quot + n = n + R%257 ⇒ R%257 = 257 * quot, quot ∈ {0,1}
    have hquot : (n + R % 257) / 257 = 0 ∨ (n + R % 257) / 257 = 1 := by omega
    cases hquot with
    | inl h0 =>
      rw [h0, Nat.mul_zero, Nat.zero_add] at hdecomp
      omega
    | inr h1 =>
      rw [h1, Nat.mul_one] at hdecomp
      omega
  · intro hR
    rw [kappa_prefix_mod_257_odd_q n q R hq0 hq, hT]
    rw [Nat.add_mod, hR, Nat.add_zero, Nat.mod_mod, hnmod]

/-- `A1⊕B1 = A2⊕B2` ↔ `A1⊕A2 = B1⊕B2` (XOR parallelogram). -/
theorem xor_eq_iff_deltas (A1 A2 B1 B2 : Nat) :
    A1 ^^^ B1 = A2 ^^^ B2 ↔ A1 ^^^ A2 = B1 ^^^ B2 := by
  constructor
  · intro h
    apply Nat.eq_of_testBit_eq; intro i
    have hi := congrArg (Nat.testBit · i) h
    simp only [Nat.testBit_xor] at hi ⊢
    revert hi
    cases Nat.testBit A1 i <;> cases Nat.testBit B1 i <;>
      cases Nat.testBit A2 i <;> cases Nat.testBit B2 i <;> decide
  · intro h
    apply Nat.eq_of_testBit_eq; intro i
    have hi := congrArg (Nat.testBit · i) h
    simp only [Nat.testBit_xor] at hi ⊢
    revert hi
    cases Nat.testBit A1 i <;> cases Nat.testBit B1 i <;>
      cases Nat.testBit A2 i <;> cases Nat.testBit B2 i <;> decide

/-- Both limbs XOR to `T` iff the first does and the per-side deltas match. -/
theorem limb_xors_eq_iff_deltas (A1 A2 B1 B2 T : Nat) :
    (A1 ^^^ B1 = T ∧ A2 ^^^ B2 = T) ↔
      (A1 ^^^ B1 = T ∧ A1 ^^^ A2 = B1 ^^^ B2) := by
  constructor
  · intro ⟨h1, h2⟩
    refine ⟨h1, (xor_eq_iff_deltas A1 A2 B1 B2).mp ?_⟩
    rw [h1, h2]
  · intro ⟨h1, hd⟩
    refine ⟨h1, ?_⟩
    have hxy := (xor_eq_iff_deltas A1 A2 B1 B2).mpr hd
    rw [h1] at hxy
    exact hxy.symm

/-- First-limb hit + unequal limb-deltas ⇒ second limb misses the same target. -/
theorem second_limb_ne_of_delta_ne (A1 A2 B1 B2 T : Nat)
    (h1 : A1 ^^^ B1 = T) (hd : A1 ^^^ A2 ≠ B1 ^^^ B2) :
    A2 ^^^ B2 ≠ T := by
  intro h2
  exact hd ((xor_eq_iff_deltas A1 A2 B1 B2).mp (h1.trans h2.symm))

/-- Same-L: second-limb miss via unequal limb deltas. -/
theorem no_collision_of_limb_delta_ne (B L a b : Nat) (hL : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw4 : 4 * L ≤ hexLen (kappa B L a).toNat)
    (hd :
      topLimb (kappa B L a).toNat (hexLen (kappa B L a).toNat) L ^^^
          secondLimb (kappa B L a).toNat (hexLen (kappa B L a).toNat) L ≠
        topLimb (kappa B L b).toNat (hexLen (kappa B L a).toNat) L ^^^
          secondLimb (kappa B L b).toNat (hexLen (kappa B L a).toNat) L) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  intro hcoll
  have ⟨h1, h2⟩ := collision_forces_limb_xors B L a b hL ha hb hw hw4 hcoll
  exact second_limb_ne_of_delta_ne
    (topLimb (kappa B L a).toNat (hexLen (kappa B L a).toNat) L)
    (secondLimb (kappa B L a).toNat (hexLen (kappa B L a).toNat) L)
    (topLimb (kappa B L b).toNat (hexLen (kappa B L a).toNat) L)
    (secondLimb (kappa B L b).toNat (hexLen (kappa B L a).toNat) L)
    (a ^^^ b) h1 hd h2

/-! ### 6av. Limb identity from split multiplier
With `M = M₂·p`, `Rs = r₂·p + r₀` (`r₀ < p`), the high carry
`e = (a·Rs+R)//M` equals `(a·r₂+c)//M₂` where `c = (a·r₀+R)//p`, and the
second limb is the residue: `a·r₂+c = e·M₂ + A₂`.  For κ this is the bridge
from prefix (`A₁ = a·Qs+e`) to the second-limb obligation.
-/

/-- Split dividend: `(q·p + r)//(m·p) = q//m` when `r < p` and `0 < p`. -/
theorem div_mul_add_of_lt_right (q r m p : Nat) (hp : 0 < p) (hr : r < p) :
    (q * p + r) / (m * p) = q / m := by
  by_cases hm : m = 0
  · subst hm; simp
  have hmpos : 0 < m := Nat.pos_of_ne_zero hm
  have hqm : q % m < m := Nat.mod_lt _ hmpos
  have hlt : (q % m) * p + r < m * p := by
    have hstep : (q % m) * p + r < (q % m + 1) * p := by
      have : (q % m) * p + p = (q % m + 1) * p := by
        rw [Nat.add_mul, Nat.one_mul]
      exact lt_of_lt_of_eq (Nat.add_lt_add_left hr _) this
    exact Nat.lt_of_lt_of_le hstep
      (Nat.mul_le_mul_right p (Nat.succ_le_of_lt hqm))
  have hdecomp :
      q * p + r = (q / m) * (m * p) + ((q % m) * p + r) :=
    calc
      q * p + r = (m * (q / m) + q % m) * p + r := by rw [Nat.div_add_mod q m]
      _ = m * (q / m) * p + (q % m) * p + r := by rw [Nat.add_mul]
      _ = (q / m) * m * p + ((q % m) * p + r) := by
            rw [Nat.mul_comm m (q / m), Nat.add_assoc]
      _ = (q / m) * (m * p) + ((q % m) * p + r) := by rw [Nat.mul_assoc]
  rw [hdecomp, Nat.mul_comm (q / m),
    Nat.mul_add_div (Nat.mul_pos hmpos hp), Nat.div_eq_of_lt hlt, Nat.add_zero]

/-- Carry through the split: `(a·(r₂·p+r₀)+R)//(M₂·p) = (a·r₂+(a·r₀+R)//p)//M₂`. -/
theorem limb_carry_eq (a r2 r0 R M2 p : Nat) (hp : 0 < p) (_hr : r0 < p) :
    (a * (r2 * p + r0) + R) / (M2 * p) =
      (a * r2 + (a * r0 + R) / p) / M2 := by
  have hdivdiv :
      (a * (r2 * p + r0) + R) / (M2 * p) =
        ((a * (r2 * p + r0) + R) / p) / M2 := by
    rw [Nat.mul_comm M2 p, Nat.div_div_eq_div_mul]
  rw [hdivdiv]
  congr 1
  have h1 : a * (r2 * p + r0) + R = a * r2 * p + (a * r0 + R) := by
    rw [Nat.mul_add a, Nat.mul_assoc a r2 p, Nat.add_assoc]
  rw [h1, Nat.add_comm, Nat.mul_comm (a * r2) p,
    Nat.add_mul_div_left (a * r0 + R) (a * r2) hp, Nat.add_comm]

/-- Second-limb residue identity. -/
theorem limb_decomp (a r2 c M2 : Nat) :
    a * r2 + c =
      ((a * r2 + c) / M2) * M2 + (a * r2 + c) % M2 := by
  have h := (Nat.div_add_mod (a * r2 + c) M2).symm
  rwa [Nat.mul_comm M2] at h

/-- Bridge: `A₁ = a·Qs + e` with `e = (a·r₂+c)//M₂` and `A₂ = (a·r₂+c)%M₂`
    gives `a·r₂+c = (A₁ − a·Qs)·M₂ + A₂`. -/
theorem limb_bridge (a Qs r2 c M2 : Nat) :
    let e := (a * r2 + c) / M2
    let A1 := a * Qs + e
    let A2 := (a * r2 + c) % M2
    a * r2 + c = (A1 - a * Qs) * M2 + A2 := by
  intro e A1 A2
  change a * r2 + c = (a * Qs + e - a * Qs) * M2 + A2
  rw [Nat.add_sub_cancel_left]
  exact limb_decomp a r2 c M2

/-! ### 6aw. Place-split of `a·S+R` → Top2 linear form
`(a·S+R)//p = a·(S//p) + (a·(S%p)+R)//p`.  With the power-of-two limb XOR
split, two-block becomes `(a·Uₐ+cₐ)⊕(b·U_b+c_b) = n·(M₂+1)`.
-/

/-- Place division: `(a·S+R)//p = a·(S//p) + (a·(S%p)+R)//p`. -/
theorem mul_add_div_place (a S R p : Nat) (hp : 0 < p) :
    (a * S + R) / p = a * (S / p) + (a * (S % p) + R) / p := by
  have hS : S = p * (S / p) + S % p := (Nat.div_add_mod S p).symm
  have h1 : a * S + R = p * (a * (S / p)) + (a * (S % p) + R) := by
    refine Eq.trans (congrArg (fun s => a * s + R) hS) ?_
    rw [Nat.mul_add a, ← Nat.mul_assoc a p, Nat.mul_comm a p,
      Nat.mul_assoc p a, Nat.add_assoc]
  rw [h1, Nat.mul_add_div hp]

/-- Top-two-limb place of a linear form. -/
theorem top_two_of_mul_add (a S R p : Nat) (hp : 0 < p) :
    (a * S + R) / p = a * (S / p) + (a * (S % p) + R) / p :=
  mul_add_div_place a S R p hp

/-- Two-block target is `n·(M₂+1)`: both limbs XOR to `n`. -/
theorem two_block_top_eq_iff (A1 A2 B1 B2 n L : Nat)
    (hA2 : A2 < 16 ^ (2 * L)) (hB2 : B2 < 16 ^ (2 * L))
    (hn : n < 16 ^ (2 * L)) :
    ((A1 * 16 ^ (2 * L) + A2) ^^^ (B1 * 16 ^ (2 * L) + B2) =
        n * (16 ^ (2 * L) + 1)) ↔
      (A1 ^^^ B1 = n ∧ A2 ^^^ B2 = n) := by
  have hrhs : n * (16 ^ (2 * L) + 1) = n * 16 ^ (2 * L) + n := by
    rw [Nat.mul_add, Nat.mul_one]
  rw [hrhs]
  exact two_block_iff_limb_xors A1 A2 B1 B2 n L hA2 hB2 hn

/-! ### 6ax. Even-width L=1 periodMod need from prefix
On `w = 2q`, tile ≡ `q·n` (mod 255) and prefix gives `κxor ≡ n+R` (mod 255),
so period match ⇔ `R ≡ n(q−1) (mod 255)`.
-/

/-- `16^{2k} ≡ 1 (mod 255)`. -/
theorem sixteen_pow_even_mod_255 (k : Nat) : 16 ^ (2 * k) % 255 = 1 := by
  have h : 16 ^ (2 * k) = 256 ^ k := by
    rw [show (256 : Nat) = 16 ^ 2 from rfl, ← Nat.pow_mul, Nat.mul_comm]
  rw [h, pow_256_mod_255]

/-- Prefix remainder form mod 255 on even width: `n·16^{2q−2}+R ≡ n+R`. -/
theorem kappa_xor_prefix_mod_255_even_w (n q R : Nat) (hq : 1 ≤ q) :
    (n * 16 ^ (2 * q - 2) + R) % 255 = (n + R) % 255 := by
  have hpow : 16 ^ (2 * q - 2) % 255 = 1 := by
    have hw : 2 * q - 2 = 2 * (q - 1) := by omega
    rw [hw, sixteen_pow_even_mod_255]
  rw [Nat.add_mod, Nat.mul_mod, hpow, Nat.mul_one, Nat.mod_mod, ← Nat.add_mod]

/-- Tile on even width ≡ `q·n` (mod 255). -/
theorem tiledMask_one_even_w_mod_255 (n q : Nat) (hn : n < 256) (hq : 1 ≤ q) :
    tiledMask 1 n (2 * q) % 255 = (q * n) % 255 := by
  have hL : (1 : Nat) ≠ 0 := by decide
  have hw : 2 * q = q * (2 * 1) := by omega
  have hn' : n < 16 ^ (2 * 1) := by
    have : 16 ^ (2 * 1) = 256 := by decide
    omega
  simpa [hw, periodMod_one] using
    tiledMask_mod_period_mul 1 n hL hn' q hq

/-! ### 6ay. Three-block obligation
Collision at `w ≥ 6L` forces leading `6L` hex of `κxor` to be `n‖n‖n`.
Probe: every two-block survivor (L=1 and L=2) misses the third period.
-/

/-- Width-`6L` tile is exactly `n‖n‖n`. -/
theorem tiledMask_three_period_eq (L n : Nat) (hn : n < 16 ^ (2 * L)) :
    tiledMask L n (6 * L) =
      n * 16 ^ (4 * L) + n * 16 ^ (2 * L) + n := by
  have h := tiledMask_append_period L n 2 hn
  have hw : (2 + 1) * (2 * L) = 6 * L := by omega
  have hw2 : 2 * (2 * L) = 4 * L := by omega
  have h2 : tiledMask L n (2 * (2 * L)) = n * 16 ^ (2 * L) + n := by
    rw [hw2]; exact tiledMask_two_period_eq L n hn
  have hcalc : (n * 16 ^ (2 * L) + n) * 16 ^ (2 * L) + n =
      n * 16 ^ (4 * L) + n * 16 ^ (2 * L) + n := by
    rw [Nat.add_mul, Nat.mul_assoc, ← Nat.pow_add,
      show 2 * L + 2 * L = 4 * L by omega]
  rw [← hw, h, h2, hcalc]

/-- Leading `6L` hex of a width-`w ≥ 6L` tile are `n‖n‖n`. -/
theorem tiledMask_three_block_prefix (L n w : Nat) (hn : n < 16 ^ (2 * L))
    (hw : 6 * L ≤ w) :
    tiledMask L n w / 16 ^ (w - 6 * L) =
      n * 16 ^ (4 * L) + n * 16 ^ (2 * L) + n := by
  rw [tiledMask_top L n w (6 * L) hw, tiledMask_three_period_eq L n hn]

/-- Same-L collision with `w ≥ 6L` ⇒ leading `6L` hex are `(a⊕b)‖(a⊕b)‖(a⊕b)`. -/
theorem collision_forces_three_block_prefix (B L a b : Nat) (hL : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw6 : 6 * L ≤ hexLen (kappa B L a).toNat)
    (hcoll : XorFinite.digest B (L, a) = XorFinite.digest B (L, b)) :
    ((kappa B L a).toNat ^^^ (kappa B L b).toNat) /
        16 ^ (hexLen (kappa B L a).toNat - 6 * L) =
      (a ^^^ b) * 16 ^ (4 * L) + (a ^^^ b) * 16 ^ (2 * L) + (a ^^^ b) := by
  have hiff := (XorTile.digest_collision_iff B L a b hL hw).mp hcoll
  have h256 : (256 : Nat) ^ L = 2 ^ (4 * (2 * L)) := by
    rw [show (256 : Nat) = 2 ^ 8 from rfl, ← Nat.pow_mul]
    congr 1; omega
  have hn : a ^^^ b < 16 ^ (2 * L) := by
    rw [XorTile.sixteen_pow]
    exact Nat.xor_lt_two_pow (h256 ▸ ha) (h256 ▸ hb)
  have hpref := tiledMask_three_block_prefix L (a ^^^ b)
    (hexLen (kappa B L a).toNat) hn hw6
  rw [hiff, hpref]

/-- Three-block miss ⇒ no same-L collision at `w ≥ 6L`. -/
theorem no_collision_of_three_block_ne (B L a b : Nat) (hL : L ≠ 0)
    (ha : a < 256 ^ L) (hb : b < 256 ^ L)
    (hw : hexLen (kappa B L a).toNat = hexLen (kappa B L b).toNat)
    (hw6 : 6 * L ≤ hexLen (kappa B L a).toNat)
    (hne :
      ((kappa B L a).toNat ^^^ (kappa B L b).toNat) /
          16 ^ (hexLen (kappa B L a).toNat - 6 * L) ≠
        (a ^^^ b) * 16 ^ (4 * L) + (a ^^^ b) * 16 ^ (2 * L) + (a ^^^ b)) :
    XorFinite.digest B (L, a) ≠ XorFinite.digest B (L, b) := by
  intro hcoll
  exact hne (collision_forces_three_block_prefix B L a b hL ha hb hw hw6 hcoll)

/-- Third `2L`-hex limb of a width-`w ≥ 6L` integer. -/
def thirdLimb (x w L : Nat) : Nat :=
  x / 16 ^ (w - 6 * L) % 16 ^ (2 * L)

/-- Two-block hit + unequal 1–3 deltas ⇒ third limb misses `n`. -/
theorem third_limb_ne_of_delta_ne (A1 A3 B1 B3 n : Nat)
    (h1 : A1 ^^^ B1 = n)
    (hd : A1 ^^^ A3 ≠ B1 ^^^ B3) :
    A3 ^^^ B3 ≠ n := by
  intro h3
  exact hd ((xor_eq_iff_deltas A1 A3 B1 B3).mp (h1.trans h3.symm))

/-! ### 6az. Two-block = truncated-digest signature
`x⊕y = (a⊕b)‖(a⊕b)` ↔ `x ⊕ (a‖a) = y ⊕ (b‖b)`.  Two-block is leading-`4L`
digest agreement at birthday rate.  PeriodMod / third-limb are independent
tail obligations on the remaining low digits.
-/

/-- Signature form of two-block: `x⊕y = n‖n` ↔ `x⊕(a‖a) = y⊕(b‖b)`
    with `n = a⊕b`. -/
theorem two_block_iff_signature_eq (x y a b L : Nat)
    (ha : a < 16 ^ (2 * L)) (hb : b < 16 ^ (2 * L)) :
    x ^^^ y = (a ^^^ b) * 16 ^ (2 * L) + (a ^^^ b) ↔
      x ^^^ (a * 16 ^ (2 * L) + a) = y ^^^ (b * 16 ^ (2 * L) + b) := by
  have hab := xor_mul_sixteen_pow_add a b a b L ha hb
  rw [← hab]
  exact (xor_eq_iff_deltas x (a * 16 ^ (2 * L) + a) y
    (b * 16 ^ (2 * L) + b))

/-- Power-of-sixteen form: after two-block,
    Top3xor = `n·16^{4L}+n·16^{2L}+(A₃⊕B₃)`. -/
theorem top3_xor_of_two_block_sixteen (A1 A2 A3 B1 B2 B3 n L : Nat)
    (hA2 : A2 < 16 ^ (2 * L)) (hB2 : B2 < 16 ^ (2 * L))
    (hA3 : A3 < 16 ^ (2 * L)) (hB3 : B3 < 16 ^ (2 * L))
    (h1 : A1 ^^^ B1 = n) (h2 : A2 ^^^ B2 = n) :
    (A1 * 16 ^ (4 * L) + A2 * 16 ^ (2 * L) + A3) ^^^
        (B1 * 16 ^ (4 * L) + B2 * 16 ^ (2 * L) + B3) =
      n * 16 ^ (4 * L) + n * 16 ^ (2 * L) + (A3 ^^^ B3) := by
  have hpow : 16 ^ (4 * L) = 16 ^ (2 * L) * 16 ^ (2 * L) := by
    have h : 4 * L = 2 * L + 2 * L := by omega
    rw [h, Nat.pow_add]
  have hx2 := xor_mul_sixteen_pow_add A1 B1 A2 B2 L hA2 hB2
  rw [h1, h2] at hx2
  have hA : A1 * 16 ^ (4 * L) + A2 * 16 ^ (2 * L) + A3 =
      (A1 * 16 ^ (2 * L) + A2) * 16 ^ (2 * L) + A3 := by
    calc
      A1 * 16 ^ (4 * L) + A2 * 16 ^ (2 * L) + A3
          = A1 * (16 ^ (2 * L) * 16 ^ (2 * L)) + A2 * 16 ^ (2 * L) + A3 := by
              rw [hpow]
      _ = (A1 * 16 ^ (2 * L)) * 16 ^ (2 * L) + A2 * 16 ^ (2 * L) + A3 := by
              rw [← Nat.mul_assoc]
      _ = (A1 * 16 ^ (2 * L) + A2) * 16 ^ (2 * L) + A3 := by
              rw [← Nat.add_mul]
  have hB : B1 * 16 ^ (4 * L) + B2 * 16 ^ (2 * L) + B3 =
      (B1 * 16 ^ (2 * L) + B2) * 16 ^ (2 * L) + B3 := by
    calc
      B1 * 16 ^ (4 * L) + B2 * 16 ^ (2 * L) + B3
          = B1 * (16 ^ (2 * L) * 16 ^ (2 * L)) + B2 * 16 ^ (2 * L) + B3 := by
              rw [hpow]
      _ = (B1 * 16 ^ (2 * L)) * 16 ^ (2 * L) + B2 * 16 ^ (2 * L) + B3 := by
              rw [← Nat.mul_assoc]
      _ = (B1 * 16 ^ (2 * L) + B2) * 16 ^ (2 * L) + B3 := by
              rw [← Nat.add_mul]
  rw [hA, hB]
  have hx := xor_mul_sixteen_pow_add
    (A1 * 16 ^ (2 * L) + A2) (B1 * 16 ^ (2 * L) + B2) A3 B3 L hA3 hB3
  rw [hx, hx2]
  calc
    (n * 16 ^ (2 * L) + n) * 16 ^ (2 * L) + (A3 ^^^ B3)
        = n * 16 ^ (2 * L) * 16 ^ (2 * L) + n * 16 ^ (2 * L) + (A3 ^^^ B3) := by
            rw [Nat.add_mul]
    _ = n * (16 ^ (2 * L) * 16 ^ (2 * L)) + n * 16 ^ (2 * L) + (A3 ^^^ B3) := by
            rw [Nat.mul_assoc]
    _ = n * 16 ^ (4 * L) + n * 16 ^ (2 * L) + (A3 ^^^ B3) := by
            rw [← hpow]

/-- Two-block ⇒ third-block iff third limbs XOR to `n`. -/
theorem three_block_iff_of_two_block (A1 A2 A3 B1 B2 B3 n L : Nat)
    (hA2 : A2 < 16 ^ (2 * L)) (hB2 : B2 < 16 ^ (2 * L))
    (hA3 : A3 < 16 ^ (2 * L)) (hB3 : B3 < 16 ^ (2 * L))
    (h1 : A1 ^^^ B1 = n) (h2 : A2 ^^^ B2 = n) :
    (A1 * 16 ^ (4 * L) + A2 * 16 ^ (2 * L) + A3) ^^^
        (B1 * 16 ^ (4 * L) + B2 * 16 ^ (2 * L) + B3) =
      n * 16 ^ (4 * L) + n * 16 ^ (2 * L) + n ↔
      A3 ^^^ B3 = n := by
  rw [top3_xor_of_two_block_sixteen A1 A2 A3 B1 B2 B3 n L hA2 hB2 hA3 hB3 h1 h2]
  exact ⟨fun h => Nat.add_left_cancel h, fun h3 => by rw [h3]⟩

/-- If `m ≤ x < 2m` then `x % m = x - m`. -/
theorem mod_eq_sub_of_lt_two (x m : Nat) (hle : m ≤ x) (hlt : x < 2 * m) :
    x % m = x - m := by
  have hx : x = (x - m) + m := by omega
  have hmod : ((x - m) + m) % m = x - m := by
    rw [Nat.add_mod_right, Nat.mod_eq_of_lt (by omega)]
  rwa [← hx] at hmod

/-- Shared high summand cancels in a modulus comparison. -/
theorem add_left_mod_eq_iff (A Y U m : Nat) :
    (A + Y) % m = (A + U) % m ↔ Y % m = U % m := by
  constructor
  · intro h
    by_cases hm : m = 0
    · subst hm; simpa using h
    have hmpos : 0 < m := Nat.pos_of_ne_zero hm
    have h' : ((A % m) + (Y % m)) % m = ((A % m) + (U % m)) % m := by
      simpa [Nat.add_mod] using h
    have hy : Y % m < m := Nat.mod_lt _ hmpos
    have hu : U % m < m := Nat.mod_lt _ hmpos
    have ha : A % m < m := Nat.mod_lt _ hmpos
    by_cases hy1 : A % m + Y % m < m
    · by_cases hu1 : A % m + U % m < m
      · rw [Nat.mod_eq_of_lt hy1, Nat.mod_eq_of_lt hu1] at h'
        exact Nat.add_left_cancel h'
      · have hu2 := mod_eq_sub_of_lt_two (A % m + U % m) m
          (Nat.le_of_not_gt hu1) (by omega)
        rw [Nat.mod_eq_of_lt hy1, hu2] at h'
        omega
    · by_cases hu1 : A % m + U % m < m
      · have hy2 := mod_eq_sub_of_lt_two (A % m + Y % m) m
          (Nat.le_of_not_gt hy1) (by omega)
        rw [hy2, Nat.mod_eq_of_lt hu1] at h'
        omega
      · have hy2 := mod_eq_sub_of_lt_two (A % m + Y % m) m
          (Nat.le_of_not_gt hy1) (by omega)
        have hu2 := mod_eq_sub_of_lt_two (A % m + U % m) m
          (Nat.le_of_not_gt hu1) (by omega)
        rw [hy2, hu2] at h'
        omega
  · intro h
    rw [Nat.add_mod A Y, Nat.add_mod A U, h]

/-- After matching high blocks `A·p`, period congruence reduces to the tails. -/
theorem period_mod_iff_tail (A p Y U m : Nat) :
    (A * p + Y) % m = (A * p + U) % m ↔ Y % m = U % m :=
  add_left_mod_eq_iff (A * p) Y U m

/-- Nested third-limb carry: `a·r₃+c₃ = c₂·M₂+A₃`. -/
theorem limb_carry_third (a r3 c3 M2 : Nat) :
    a * r3 + c3 =
      ((a * r3 + c3) / M2) * M2 + (a * r3 + c3) % M2 := by
  have h := (Nat.div_add_mod (a * r3 + c3) M2).symm
  rwa [Nat.mul_comm M2] at h

/-- Low-place of a linear form: `(a·S+R) % p = (a·(S%p)+R) % p`. -/
theorem mul_add_mod_place (a S R p : Nat) :
    (a * S + R) % p = (a * (S % p) + R) % p := by
  have hS : S = p * (S / p) + S % p := (Nat.div_add_mod S p).symm
  have hmod :
      (a * (p * (S / p) + S % p) + R) % p = (a * (S % p) + R) % p := by
    rw [Nat.mul_add, ← Nat.mul_assoc, Nat.mul_comm a p, Nat.mul_assoc p,
      Nat.add_assoc, Nat.mul_add_mod_self_left]
  rwa [← hS] at hmod

/-- After two-block, κxor = `n(M+1)·p + Y` with `Y = (κₐ%p) ⊕ (κ_b%p)`,
    for `p = 16^t`. -/
theorem two_block_decomp_xor_tail (ka kb n M t : Nat)
    (hTop : (ka ^^^ kb) / 16 ^ t = n * (M + 1)) :
    ka ^^^ kb =
      n * (M + 1) * 16 ^ t + ((ka % 16 ^ t) ^^^ (kb % 16 ^ t)) := by
  have hmod := xor_mod_sixteen_pow ka kb t
  have hdiv := Nat.div_add_mod (ka ^^^ kb) (16 ^ t)
  rw [hTop, hmod] at hdiv
  have h' :
      (ka ^^^ kb) =
        (n * (M + 1)) * 16 ^ t + ((ka % 16 ^ t) ^^^ (kb % 16 ^ t)) := by
    simpa [Nat.mul_comm (16 ^ t)] using hdiv.symm
  simpa [Nat.mul_assoc] using h'

/-- L=2 B=7 two-block survivor: leading 8 hex of κxor equal `n‖n`. -/
theorem two_block_survivor_B7 :
    let ka := (kappa 7 2 37159).toNat
    let kb := (kappa 7 2 36838).toNat
    let n := (37159 : Nat) ^^^ 36838
    hexLen ka = 29 ∧ hexLen kb = 29 ∧
      (ka ^^^ kb) / 16 ^ (29 - 8) = n * 16 ^ 4 + n := by
  native_decide

/-- L=2 B=16 two-block survivor. -/
theorem two_block_survivor_B16 :
    let ka := (kappa 16 2 47468).toNat
    let kb := (kappa 16 2 48786).toNat
    let n := (47468 : Nat) ^^^ 48786
    hexLen ka = 67 ∧ hexLen kb = 67 ∧
      (ka ^^^ kb) / 16 ^ (67 - 8) = n * 16 ^ 4 + n := by
  native_decide

/-- L=2 B=31 two-block survivor. -/
theorem two_block_survivor_B31 :
    let ka := (kappa 31 2 42025).toNat
    let kb := (kappa 31 2 42726).toNat
    let n := (42025 : Nat) ^^^ 42726
    hexLen ka = 125 ∧ hexLen kb = 125 ∧
      (ka ^^^ kb) / 16 ^ (125 - 8) = n * 16 ^ 4 + n := by
  native_decide

/-- The B=7 survivor misses `periodMod 2`. -/
theorem two_block_survivor_B7_periodMod_ne :
    let ka := (kappa 7 2 37159).toNat
    let kb := (kappa 7 2 36838).toNat
    let n := (37159 : Nat) ^^^ 36838
    (ka ^^^ kb) % periodMod 2 ≠
      tiledMask 2 n (hexLen ka) % periodMod 2 := by
  native_decide

/-- The B=16 survivor misses `periodMod 2`. -/
theorem two_block_survivor_B16_periodMod_ne :
    let ka := (kappa 16 2 47468).toNat
    let kb := (kappa 16 2 48786).toNat
    let n := (47468 : Nat) ^^^ 48786
    (ka ^^^ kb) % periodMod 2 ≠
      tiledMask 2 n (hexLen ka) % periodMod 2 := by
  native_decide

/-- The B=31 survivor misses `periodMod 2`. -/
theorem two_block_survivor_B31_periodMod_ne :
    let ka := (kappa 31 2 42025).toNat
    let kb := (kappa 31 2 42726).toNat
    let n := (42025 : Nat) ^^^ 42726
    (ka ^^^ kb) % periodMod 2 ≠
      tiledMask 2 n (hexLen ka) % periodMod 2 := by
  native_decide

/-- Certified L=2 two-block survivors are not collisions (periodMod kill). -/
theorem no_collision_two_block_survivor_B7 :
    XorFinite.digest 7 (2, 37159) ≠ XorFinite.digest 7 (2, 36838) :=
  no_collision_of_period_mod_ne 7 2 37159 36838 (by decide)
    (by native_decide) two_block_survivor_B7_periodMod_ne

theorem no_collision_two_block_survivor_B16 :
    XorFinite.digest 16 (2, 47468) ≠ XorFinite.digest 16 (2, 48786) :=
  no_collision_of_period_mod_ne 16 2 47468 48786 (by decide)
    (by native_decide) two_block_survivor_B16_periodMod_ne

theorem no_collision_two_block_survivor_B31 :
    XorFinite.digest 31 (2, 42025) ≠ XorFinite.digest 31 (2, 42726) :=
  no_collision_of_period_mod_ne 31 2 42025 42726 (by decide)
    (by native_decide) two_block_survivor_B31_periodMod_ne

/-- L=1 two-block survivors miss periodMod 1 (=255). -/
theorem two_block_survivor_L1_B4_periodMod_ne :
    let ka := (kappa 4 1 50).toNat
    let kb := (kappa 4 1 203).toNat
    let n := (50 : Nat) ^^^ 203
    (ka ^^^ kb) % periodMod 1 ≠
      tiledMask 1 n (hexLen ka) % periodMod 1 := by
  native_decide

theorem two_block_survivor_L1_B6_periodMod_ne :
    let ka := (kappa 6 1 174).toNat
    let kb := (kappa 6 1 201).toNat
    let n := (174 : Nat) ^^^ 201
    (ka ^^^ kb) % periodMod 1 ≠
      tiledMask 1 n (hexLen ka) % periodMod 1 := by
  native_decide

theorem two_block_survivor_L1_B8_periodMod_ne :
    let ka := (kappa 8 1 150).toNat
    let kb := (kappa 8 1 157).toNat
    let n := (150 : Nat) ^^^ 157
    (ka ^^^ kb) % periodMod 1 ≠
      tiledMask 1 n (hexLen ka) % periodMod 1 := by
  native_decide

theorem two_block_survivor_L1_B16_periodMod_ne :
    let ka := (kappa 16 1 178).toNat
    let kb := (kappa 16 1 220).toNat
    let n := (178 : Nat) ^^^ 220
    (ka ^^^ kb) % periodMod 1 ≠
      tiledMask 1 n (hexLen ka) % periodMod 1 := by
  native_decide

theorem no_collision_two_block_survivor_L1_B4 :
    XorFinite.digest 4 (1, 50) ≠ XorFinite.digest 4 (1, 203) :=
  no_collision_of_period_mod_ne 4 1 50 203 (by decide)
    (by native_decide) two_block_survivor_L1_B4_periodMod_ne

theorem no_collision_two_block_survivor_L1_B6 :
    XorFinite.digest 6 (1, 174) ≠ XorFinite.digest 6 (1, 201) :=
  no_collision_of_period_mod_ne 6 1 174 201 (by decide)
    (by native_decide) two_block_survivor_L1_B6_periodMod_ne

theorem no_collision_two_block_survivor_L1_B8 :
    XorFinite.digest 8 (1, 150) ≠ XorFinite.digest 8 (1, 157) :=
  no_collision_of_period_mod_ne 8 1 150 157 (by decide)
    (by native_decide) two_block_survivor_L1_B8_periodMod_ne

theorem no_collision_two_block_survivor_L1_B16 :
    XorFinite.digest 16 (1, 178) ≠ XorFinite.digest 16 (1, 220) :=
  no_collision_of_period_mod_ne 16 1 178 220 (by decide)
    (by native_decide) two_block_survivor_L1_B16_periodMod_ne

/-! ### 6ba. L=1 two-block ⇒ independent tail needs
After two-block on even width `w=2q` (`q≥2`):
`κxor = n·257·16^{2q-4} + Y` with `Y = (κₐ%p)⊕(κ_b%p)`, `p=16^{2q-4}`.
Mod 255 (`256≡1`, `257≡2`, `p≡1`): need `Y ≡ (q−2)·n`.
Mod 257 (`257≡0`): need `Y ≡ tile_tail` (even-q: `0`; odd-q: `n`).
-/

/-- After two-block on L=1 even width, κxor ≡ `2n+Y` (mod 255). -/
theorem two_block_kappa_xor_mod_255_even_w (n q Y : Nat) (hq : 2 ≤ q) :
    (n * 257 * 16 ^ (2 * q - 4) + Y) % 255 = (2 * n + Y) % 255 := by
  have hpow : 16 ^ (2 * q - 4) % 255 = 1 := by
    have hw : 2 * q - 4 = 2 * (q - 2) := by omega
    rw [hw, sixteen_pow_even_mod_255]
  have hmul :
      (n * 257 * 16 ^ (2 * q - 4)) % 255 = (2 * n) % 255 := by
    have h257 : (257 : Nat) % 255 = 2 := by decide
    have h2 : (2 : Nat) % 255 = 2 := by decide
    calc
      (n * 257 * 16 ^ (2 * q - 4)) % 255
          = (n * 257 % 255 * (16 ^ (2 * q - 4) % 255)) % 255 := by
              rw [Nat.mul_mod]
      _ = (n * 257 % 255 * 1) % 255 := by rw [hpow]
      _ = (n * 257) % 255 := by rw [Nat.mul_one, Nat.mod_mod]
      _ = (n % 255 * (257 % 255)) % 255 := by rw [Nat.mul_mod]
      _ = (n % 255 * 2) % 255 := by rw [h257]
      _ = (n % 255 * (2 % 255)) % 255 := by rw [h2]
      _ = (n * 2) % 255 := by rw [← Nat.mul_mod]
      _ = (2 * n) % 255 := by rw [Nat.mul_comm]
  rw [Nat.add_mod, hmul, ← Nat.add_mod]

/-- Tile on even width ≡ `q·n` (mod 255); two-block high is `n·257`, so the
    matching tail need is `Y ≡ (q−2)·n` (mod 255). -/
theorem two_block_period_255_need_even_w (n q Y : Nat) (hn : n < 256)
    (hq : 2 ≤ q) :
    (n * 257 * 16 ^ (2 * q - 4) + Y) % 255 =
      tiledMask 1 n (2 * q) % 255 ↔
      Y % 255 = ((q - 2) * n) % 255 := by
  have hq1 : 1 ≤ q := by omega
  have hκ :
      (n * 257 * 16 ^ (2 * q - 4) + Y) % 255 = (2 * n + Y) % 255 :=
    two_block_kappa_xor_mod_255_even_w n q Y hq
  have hT : tiledMask 1 n (2 * q) % 255 = (q * n) % 255 :=
    tiledMask_one_even_w_mod_255 n q hn hq1
  have hqn0 : q * n = 2 * n + (q - 2) * n := by
    have hq' : 2 + (q - 2) = q := Nat.add_sub_of_le hq
    calc
      q * n = (2 + (q - 2)) * n := by rw [hq']
      _ = 2 * n + (q - 2) * n := by rw [Nat.add_mul]
  have hqn : (q * n) % 255 = (2 * n + (q - 2) * n) % 255 := by
    rw [hqn0]
  constructor
  · intro h
    have h1 : (2 * n + Y) % 255 = (q * n) % 255 := by
      rw [hκ] at h; rwa [hT] at h
    have h2 : (2 * n + Y) % 255 = (2 * n + (q - 2) * n) % 255 := by
      rw [h1, hqn]
    exact (add_left_mod_eq_iff (2 * n) Y ((q - 2) * n) 255).mp h2
  · intro h
    have h2 : (2 * n + Y) % 255 = (2 * n + (q - 2) * n) % 255 :=
      (add_left_mod_eq_iff (2 * n) Y ((q - 2) * n) 255).mpr h
    have h1 : (2 * n + Y) % 255 = (q * n) % 255 := by
      rw [hqn]; exact h2
    rw [hκ, hT, h1]

/-- B=4 L=1 survivor violates the (q−2)n need mod 255. -/
theorem two_block_survivor_L1_B4_tail_255_ne :
    let n := (50 : Nat) ^^^ 203
    let ka := (kappa 4 1 50).toNat
    let kb := (kappa 4 1 203).toNat
    let p := 16 ^ (16 - 4)
    let Y := (ka % p) ^^^ (kb % p)
    Y % 255 ≠ ((8 - 2) * n) % 255 := by
  native_decide

end FactHashLean.XorStructure


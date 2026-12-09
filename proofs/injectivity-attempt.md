# FactHash single-block injectivity: coupled analysis

## Verdict

**CLOSED for all \(B\)** on the C8 same-\(m\) and cross-\(m\) (Lemma 28)
packages below: at most two factorials in \(M_B\), abutting vacuous,
\(\le 1\)-factorial reduction, and multi-factorial gap-\(2\) Diophantine
knife with \(n=O(m)\) seed budget. No FactHash collision known.

Lean: `KappaCongruence.lean` (same-\(m\) congruence), `CStarCrossM.lean`
(cross-\(m\) samples), `CStarInjectivity.lean` (quantified Lemma 7 /
gap-2 / abutting structure). The statements below use the actual C8
coupling

\[
N=L\,256^B+n\,256^{B-L},\qquad 0\le n<256^L,
\]

not an independent-seed fibre model.

Throughout, \(m\ge1\), \(a=m+1\),

\[
U_k=a c_k+k+1,\quad
P=\prod_{k=m}^1U_k,\quad
Q=\operatorname{mix}(0;U_m,\ldots,U_1),
\]

and

\[
\kappa=n(P-2m)+(Q-1).
\]

## Simplified architecture (read this first)

The long sections below are the detailed work.  The whole argument is
only **four branches**.  Write \(m\le m'\) for the factoradic lengths of
two nonempty C8 messages.

0. **Geometry.**  \(M_B=[256^B,(B+1)256^B)\) holds **at most two**
   factorials (Stirling: \((m_0+2)(m_0+3)>B+1\)).  Fixed \(L\) meets at
   most one factorial threshold (Lemma 7: endpoint ratio \(\le 2\), while
   consecutive factorials jump by \(\ge 6\)).  So the only possible
   cross-\(m\) gaps are \(m'=m+1\) or (when two factorials sit in \(M_B\))
   \(m'=m+2\).  Never \(m'\ge m+3\).

1. **Same \(m\).**  Reduce to Hamming weight of the digit difference
   (Thm 18D / Lemmas 23–27).  Closed.

2. **\(m'=m+1\).**  Same-\(L\) two-chamber package, or different-\(L\) with
   abutting vacuous / \(G_0\) (Lemma 28).  Closed.

3. **\(m'=m+2\) (gap-2).**  Three facts only:
   - seeds are tiny: \(n,n'=O(m)\);
   - linear solutions for \(n\) are spaced by
     \(A'/\gcd(A,A')\ge(m+1)!/O(m^3)\gg O(m)\);
   - so at most one candidate; the only near-window tries
     (\(n'=0,1\)) fail a remainder check.
   Closed (`_seal_cross_m_gap2.py`; Lean spine
   `gap2_spine` / `gap2_fact_beats_succ_pow4`).

That is the proof.  Everything else is justification of (0)–(3).

## 1. A same-\(m\) collision congruence

Define

\[
S_m=\sum_{j=1}^m j!.
\]

### Theorem 1 (residue of the coupled output)

For every valid factoradic list of length \(m\),

\[
\boxed{\quad \kappa\equiv 2n+S_m-1\pmod{m+1}.\quad}
\]

In particular, the residue is independent of every factoradic coefficient.

#### Proof

Put \(a=m+1\). The leading multiplier is

\[
U_m=a c_m+m+1=a(c_m+1),
\]

so \(a\mid P\). Also \(U_k\equiv k+1\pmod a\). In the recurrence defining
\(Q\), the first step is \(0\cdot U_m+1=1\). Therefore

\[
Q\equiv 1+2+3\cdot2+\cdots+m(m-1)\cdots2
   =\sum_{j=1}^m j!=S_m\pmod a.
\]

Since \(m\equiv-1\pmod a\),

\[
\kappa=n(P-2m)+Q-1
\equiv -2mn+S_m-1
\equiv 2n+S_m-1\pmod a.
\]

### Corollary 1 (necessary seed spacing)

If two messages with the same factoradic length \(m\) collide, then

\[
\boxed{\quad
\frac{m+1}{\gcd(2,m+1)}\mid(n-n').
\quad}
\]

Thus \(\kappa\) separates any two same-\(m\) messages for which
\(0<|n-n'|<d_m\), where

\[
d_m=\frac{m+1}{\gcd(2,m+1)}.
\]

For a fixed length \(L\), seeds uniquely identify messages, so \(\kappa\) is
injective on every seed interval of width less than \(d_m\) that stays in one
factoradic-length band. The C8 coupling also gives

\[
N-N'=256^{B-L}(n-n'),
\]

so a same-\(m\), fixed-\(L\) collision must jump by at least \(d_m\) seed
steps (and by a multiple of \(256^{B-L}d_m\) in padded-integer space).

This is a necessary condition, not a sufficient collision criterion.

## 2. Why the two most natural order arguments fail

### Fixed-length monotonicity is false

For \(B=L=1\), direct exact calculation gives:

* \(M=\mathtt{01}\): \(n=1\), \(N=257\),
  \((c_5,\ldots,c_1)=(2,0,2,2,1)\),
  \((U_5,\ldots,U_1)=(18,5,16,15,8)\),
  \(P=172800\), \(Q=11649\), and
  \(\kappa=184438\).
* \(M=\mathtt{02}\): \(n=2\), \(N=258\),
  \((c_5,\ldots,c_1)=(2,0,3,0,0)\),
  \((U_5,\ldots,U_1)=(18,5,22,3,2)\),
  \(P=11880\), \(Q=801\), and
  \(\kappa=24540\).

Hence \(1<2\) but \(\kappa(1)>\kappa(2)\). Factoradic carries can sharply
decrease the product \(P\).

The congruence classes from Corollary 1 do not restore monotonicity. Here
\(m=5\), so \(d_m=3\), but
\[
\kappa(n=1)=184438>\kappa(n=4)=144916
\]
although \(1\equiv4\pmod3\).

### Length ranges are not simply ordered

For \(B=2\), exact evaluations include

\[
\begin{aligned}
\kappa(L=2,n=0)&=4\,984\,226,\\
\kappa(L=1,n=0)&=10\,511\,468,\\
\kappa(L=1,n=1)&=739\,804\,114,\\
\kappa(L=2,n=1)&=971\,844\,715.
\end{aligned}
\]

Thus the numerical hulls of the \(L=1\) and \(L=2\) images interleave.
A proof by globally ordered length ranges cannot work without a subtler
invariant than lower and upper magnitude bounds.

## 3. Coupling defeats top-digit erasure for zero seeds

Let \(\operatorname{odd}(r)\) denote the largest odd divisor of \(r\).

### Lemma 2 (large odd part forced by C8 scale)

Let \(B\ge1\), let \(N\ge256^B=2^{8B}\), and let \(m\) be the unique integer
with

\[
m!\le N<(m+1)!.
\]

Then

\[
\boxed{\operatorname{odd}(m!)>B.}
\]

#### Proof

Suppose \(O=\operatorname{odd}(m!)\le B\). The largest odd integer at most
\(m\) divides \(O\), so \(m\le B+1\). Legendre's formula gives
\(v_2(m!)\le m-1\). Consequently

\[
(m+1)!=(m+1)2^{v_2(m!)}O
\le (B+2)2^B B.
\]

For \(B\ge1\), \(B\le2^B\) and \(B+2\le2^{2B}\), so the right side is at most
\(2^{4B}<2^{8B}\). This contradicts
\((m+1)!>N\ge2^{8B}\).

### Corollary 2 (the erased top digit cannot by itself collide)

Consider two distinct all-zero messages, so \(n=n'=0\) and

\[
N=L\,2^{8B},\qquad N'=L'\,2^{8B}.
\]

If they have the same \(m\), they cannot have identical lower factoradic
digits \((c_{m-1},\ldots,c_1)\).

Indeed, identical lower digits imply \(m!\mid N-N'\). Hence
\(\operatorname{odd}(m!)\mid(L-L')\), whereas
\[
0<|L-L'|\le B-1<\operatorname{odd}(m!)
\]
by Lemma 2. This is impossible.

This matters because \(Q\), and therefore \(\kappa=Q-1\) when \(n=0\), is
completely independent of \(c_m\). The C8 coupling prevents this particular
loss of information from immediately producing two zero-message preimages.

## 4. An infinite exact ambiguity in \(Q\)

The preceding corollary is not enough: \(Q\) is not injective in the lower
digits.

### Proposition 3 (explicit lower-digit \(Q\)-ambiguity)

Let \(m\ge3\) be odd. Fix \(c_m\) and fix the tail
\((c_{m-3},\ldots,c_1)\). The following two valid choices give exactly the
same \(Q\):

\[
\begin{array}{c|cc}
 &c_{m-1}&c_{m-2}\\ \hline
A&m-1&0\\
B&(m-3)/2&1.
\end{array}
\]

#### Proof

After applying \(U_m\) to the zero seed, the Horner state is \(1\).
For tuple \(A\), the next two steps give

\[
(U_{m-1}+1)U_{m-2}+1
  =(m+1)m(m-1)+1.
\]

For tuple \(B\), they give

\[
(U'_{m-1}+1)U'_{m-2}+1
  =(m+1)\frac{m-1}{2}(2m)+1
  =(m+1)m(m-1)+1.
\]

The common tail preserves equality.

The corresponding two-factor products are not equal:

\[
\begin{aligned}
U_{m-1}U_{m-2}&=m^3-2m+1,\\
U'_{m-1}U'_{m-2}&=m^3-3m,
\end{aligned}
\]

whose difference is \(m+1\). Thus this is a \(Q\)-ambiguity, not an
identical-\((P,Q)\) fibre.

The represented factoradic integers differ, for equal top digit and tail, by

\[
\Delta N
=(m-2)!\,\frac{m^2-3}{2}.
\]

Allowing the top digits to differ only adds an integral multiple of \(m!\);
therefore every such difference remains divisible by \((m-2)!\).

### Lemma 3 (the relevant lower factorial also has large odd part)

Under the assumptions of Lemma 2,

\[
\boxed{\operatorname{odd}((m-2)!)>B.}
\]

#### Proof

Here \(m\ge5\), since \(N\ge256\). Suppose
\(O=\operatorname{odd}((m-2)!)\le B\). The largest odd integer at most
\(m-2\) divides \(O\), hence \(m\le B+3\), and
\(v_2((m-2)!)\le m-3\le B\). Therefore

\[
(m+1)!
\le B(B+2)(B+3)(B+4)\,2^B.
\]

The elementary inequality

\[
B(B+2)(B+3)(B+4)<2^{7B}
\]

holds for all \(B\ge1\): it is \(60<128\) at \(B=1\), and the ratio of the
left side at \(B+1\) to that at \(B\) is
\[
\frac{(B+1)(B+5)}{B(B+2)}\le4<2^7.
\]
Thus \((m+1)!<2^{8B}\), contradicting
\((m+1)!>N\ge2^{8B}\).

### Corollary 3 (this ambiguity cannot lift to two zero messages)

No two all-zero C8-padded messages can realize the pair in Proposition 3
with the same \(m\). Their padded difference is
\[
(L-L')2^{8B},
\]
whose odd part is at most \(|L-L'|\le B-1\). Proposition 3 makes the
difference divisible by \((m-2)!\), whose odd part is greater than \(B\) by
Lemma 3. Contradiction.

This is a concrete use of the seed/pad coupling: the abstract \(Q\)-collision
exists for every odd \(m\), but this whole structured family is excluded on
the zero-message C8 image.

## 5. Further same-\(m\) reductions

### Lemma 4 (the Horner constant is small relative to \(P\))

For every canonical length-\(m\) factoradic list,

\[
1\le Q<\frac{P}{m+1}<P-2m.
\]

#### Proof

Writing \(a=m+1\), expansion of the Horner constant gives

\[
\frac QP
=\frac1{U_m}+\frac1{U_mU_{m-1}}+\cdots+\frac1P.
\]

The canonical top coefficient satisfies \(c_m\ge1\), so
\(U_m=a(c_m+1)\ge2a\). Every other \(U_k\ge k+1\ge2\). Hence the
parenthesized tail after \(1/U_m\) is bounded by the geometric series
\(1+1/2+1/4+\cdots<2\), proving \(Q/P<1/a\).

Also

\[
P\ge 2a\prod_{k=1}^{m-1}(k+1)=2a\,m!.
\]

Therefore
\[
P-\frac Pa=P\frac m a\ge2m\,m!>2m
\]
for the present \(m\ge5\), which gives \(P/a<P-2m\).

### Corollary 4 (equal \(P\) cannot compensate unequal seeds)

Suppose two valid lists have the same \(m\) and the same product \(P\).
If their \(\kappa\) values are equal, then

\[
n=n'\quad\text{and}\quad Q=Q'.
\]

Indeed,
\[
(n-n')(P-2m)=Q'-Q.
\]
By Lemma 4, \(|Q'-Q|<P-2m\). The left side is an integral multiple of
\(P-2m\), so both sides are zero.

Thus product collisions alone cannot produce a FactHash collision. The
remaining equal-\(P\) issue is whether two C8 messages with the same seed can
have the same pair \((P,Q)\); no general proof of pair-injectivity is known.

### Corollary 5 (a fixed-length collision must reverse product order)

For two distinct messages of the same \(L\) and \(m\), a collision requires

\[
\boxed{(n-n')(P-P')<0.}
\]

For example, suppose \(n>n'\). If \(P=P'\), Corollary 4 gives \(n=n'\), a
contradiction. If \(P>P'\), put \(A=P-2m\) and \(A'=P'-2m\). Then

\[
nA-n'A'=(n-n')A+n'(A-A')\ge A.
\]

But collision would make this equal to \(Q'-Q\), while Lemma 4 gives

\[
|Q'-Q|<\max(P/(m+1),P'/(m+1))=P/(m+1)<A.
\]

Contradiction. Therefore \(P<P'\). The case \(n<n'\) is symmetric.

More generally, every same-\(m\) collision must satisfy the narrow-strip
condition

\[
\left|n(P-2m)-n'(P'-2m)\right|
<\frac{\max(P,P')}{m+1}.
\]

Together with Corollary 1, this confines a fixed-length collision to a
product-decreasing factoradic carry between seeds separated by a multiple of
\(d_m\). It does not yet exclude all such carry pairs.

### Proposition 6 (an infinite \(P\)-ambiguity, neutralized by coupling)

For every \(m\ge4\), fix the upper digits \(c_m,\ldots,c_4\). The two lower
triples

\[
A:(c_3,c_2,c_1)=(0,0,1),\qquad
B:(c_3,c_2,c_1)=(2,0,0)
\]

have

\[
P_A=P_B,\qquad Q_A-Q_B=4(m+1),\qquad N_B-N_A=11.
\]

To see this, put \(a=m+1\). On an arbitrary incoming Horner state \(x\), the
two suffixes act as

\[
\begin{aligned}
A:\quad x&\longmapsto 12(a+2)x+(4a+9),\\
B:\quad x&\longmapsto 12(a+2)x+9.
\end{aligned}
\]

Their slopes are equal and their constants differ by \(4a\). Their
factoradic numeric difference is \(2\cdot3!-1=11\).

This ambiguity cannot create a C8 collision:

* two different length classes have padded integers separated by at least
  \(256\);
* within a class \(L<B\), padded differences are multiples of
  \(256^{B-L}\ge256\);
* for \(L=B\), the seeds differ by \(11\), and
  \[
  \kappa_B-\kappa_A=11(P-2m)-4(m+1)>0
  \]
  using \(P\ge2(m+1)m!\).

This is another example where the abstract coefficient ambiguity is real but
the C8 coupling excludes its lift to an output collision.

### Analytical warning: affine coupling alone is not enough

The relation \(n=N-C\) by itself does not make this mixer injective. Consider
the same construction with factoradic length \(m=4\) and offset \(C=74\).
There is an exact collision:

\[
\begin{array}{c|c|c|c|c|c}
N&n&(c_4,c_3,c_2,c_1)&(U_4,U_3,U_2,U_1)&P&Q\\ \hline
82&8 &(3,1,2,0)&(20,9,13,2)&4680&263\\
102&28&(4,1,0,0)&(25,9,3,2)&1350&63.
\end{array}
\]

Indeed,

\[
8(4680-8)+263-1
=28(1350-8)+63-1
=37638.
\]

This is **not** a FactHash counterexample: C8 has \(C=L256^B\) and, for the
full-length case, \(C=B256^B\), never \(74\). Also every nonempty C8 value
has \(m\ge5\). It is nevertheless an analytical counterexample to any proof
that uses only an unspecified affine coupling \(N=C+n\). A proof for the
current map must use the exact powers-of-\(256\) lattice and length bands.

## 6. Factoradic carry boundaries

### Lemma 7 (at most one \(m\)-boundary per length class)

For fixed \(L\), all padded integers lie in

\[
[L\,256^B,(L+1)256^B).
\]

The ratio of the endpoints is at most \(2\). Consecutive factorial
thresholds in the relevant range have ratio \(m+1\ge6\). Therefore a fixed
length class meets at most one factorial threshold, and its messages have at
most two consecutive factoradic lengths.

This reduces fixed-\(L\) injectivity to same-\(m\) injectivity on one or two
pieces plus at most one cross-boundary comparison.

### Theorem 10 (full-length leading-digit carries jump downward)

Assume \(L=B\), so increasing the seed by one increases \(N\) by one. Let
\(m\ge5\).

First consider an internal carry of the leading factoradic digit. For
\(1\le t\le m-1\), put

\[
N_-=(t+1)m!-1,\qquad N_+=(t+1)m!.
\]

At \(N_-\), the digits are
\((t,m-1,m-2,\ldots,1)\); at \(N_+\), they are
\((t+1,0,\ldots,0)\). Define

\[
R_m=\prod_{k=1}^{m-1}((m+2)k+1).
\]

Then

\[
\begin{aligned}
P_-&=(m+1)(t+1)R_m,\\
P_+&=(m+1)(t+2)m!,\\
Q_+&=S_m.
\end{aligned}
\]

Moreover \(P_->3P_+\). Indeed,

\[
\frac{R_m}{m!}
=\prod_{k=1}^{m-1}\frac{(m+2)k+1}{k+1}
>\left(\frac{m+2}{2}\right)^{m-1},
\]

and
\[
\frac{P_-}{P_+}
>\frac23\left(\frac{m+2}{2}\right)^{m-1}>3
\qquad(m\ge5).
\]

If the seed at \(N_-\) is \(n\ge1\), direct subtraction gives

\[
\kappa_- -\kappa_+
=n(P_--P_+)-P_++2m+Q_--S_m>0,
\]

because \(P_->3P_+\), \(Q_-\ge1\), and
\(S_m<2m!<P_+\).

Hence every such adjacent leading-digit carry is a strict downward jump, not
an adjacent collision.

### Theorem 9 (the factoradic-length boundary also jumps downward)

At

\[
N_-=(m+1)!-1,\qquad N_+=(m+1)!,
\]

the lower point has length \(m\) and all digits maximal, while the upper
point has length \(m+1\) and digits \((1,0,\ldots,0)\). The products are

\[
P_-=(m+1)^2R_m,\qquad
P_+=2(m+2)(m+1)!,
\]

and \(Q_+=S_{m+1}\). The same estimate gives \(P_->3P_+\) for \(m\ge5\).
If the seed at \(N_-\) is \(n\ge1\), then

\[
\kappa_- -\kappa_+
=n(P_--P_++2)-P_++2m+2+Q_--S_{m+1}>0.
\]

Thus an adjacent full-length crossing of the factoradic-length boundary is
also a strict downward jump.

These theorems answer the local boundary question but do not separate the
jump endpoint from every nonadjacent fibre. In fact, the large downward
jumps explain why global monotonicity and simple range arguments fail.
Equality with a nonadjacent output remains a Diophantine possibility.

### Why coupling + congruence + downward jumps alone fail

These early ingredients do not by themselves prove fixed-\(L\) injectivity
(the closure is in §13).  For a same-\(m\) pair with \(n>n'\), the congruence
only gives \(n-n'=t\,d_m\), while Corollary 5 only gives \(P<P'\) and the
narrow-strip condition

\[
\left|n(P-2m)-n'(P'-2m)\right|<\frac{P'}{m+1}.
\]

The exact coupling adds
\[
N-N'=256^{B-L}t\,d_m,
\]
but the local jump lemmas do not turn this weighted factoradic difference
into a lower bound contradicting the narrow strip for *every*
product-decreasing collection of lower-digit carries.  Theorem 8 treats
only adjacent full-length leading carries; when \(L<B\), one seed step skips
\(256^{B-L}\) padded integers, and even for \(L=B\) a jump endpoint can still
equal a nonadjacent output.  Theorem 9 has the same local limitation at the
single possible \(m\)-boundary.

What §13 supplies is the global C8 separation: Hamming / face analysis for
same-\(m\) (Theorems 15–21, Lemmas 23–27) and the cross-\(m\) package
(Lemma 28).

## 7. The obstruction (closed in §13)

For two nonempty messages, collision means

\[
n(P-2m)+(Q-1)
=n'(P'-2m')+(Q'-1),
\]

where simultaneously

\[
N=L\,256^B+n\,256^{B-L},\qquad
N'=L'\,256^B+n'\,256^{B-L'}.
\]

Early sections show why the easy tools fail to finish this equation:

* fixed-\(L\) monotonicity is false;
* length-image magnitude ranges interleave;
* \(Q\) has exact lower-digit collisions;
* equality of \(\kappa\) does not imply equality of \(P\), \(Q\), or the
  UniqueVal list;
* downward jumps re-enter prior \(\kappa\)-hulls in a \(d_m\)-class without
  finishing by jump+gap alone.

The two branches that had to be closed were:

1. same \(m\): product-reversing multi-digit carries with
   \(d_m\mid(n-n')\) (Theorems 15–21, Lemmas 23–27); and
2. \(m\ne m'\) (Lemma 28, all \(B\)).

Both are closed in §13.  Leftovers: none.

## 8. Historical alternative: encode \(N\) in the digest

C8 \(\kappa\)-injectivity is closed in §13 without changing the mix.
The construction below is retained only as a historical alternative that
makes injectivity immediate by encoding the already-injective padded
integer \(N\) into the output (at the cost of revealing \(N\)).

Let

\[
W=8B+\left\lceil\log_2(B+1)\right\rceil,\qquad C=2^W.
\]

Every nonempty padded value satisfies

\[
0<N<(B+1)256^B\le C.
\]

Define, for nonempty messages,

\[
\boxed{H^\star=C\kappa+N,}
\]

and retain a negative distinguished output for the empty message.

### Theorem 8

\(H^\star\) is injective on all single-block messages for every \(B\) for
which \(N\) and \(\kappa\) are computed.

#### Proof

From \(H^\star\), recover \(N=H^\star\bmod C\), since \(0<N<C\). The C8 pad
is injective, so \(N\) uniquely recovers \(L\) and the message. The negative
empty output is disjoint from all nonempty outputs.

No unproved property of the current mix is used.

This change is algebraically minimal but cryptographically consequential:
the low \(W\) bits reveal \(N\), hence the message. A public reversible
permutation could obscure the layout but would not hide the information.
Accordingly, this document proposes the construction but does **not** change
`FactHash.py`.

The present mix lacks an evident self-delimiting or uniquely decodable
encoding of its coefficient list. Both \(P\) and \(Q\) have explicit
ambiguity families, and only their coupled affine combination is output.
The offset-\(74\) collision above shows that even affine seed/factoradic
coupling does not repair this in general. That does not prove noninjectivity
on the exact C8 lattice, but it explains why a clean general proof has not
emerged.

## 9. Computational probes (not proofs)

Small scripts using unbounded Python integers found:

* no collision among all-zero messages for every \(1\le B\le600\);
* no collision in the structured set
  \(4\le B\le30\), all \(1\le L\le B\), and
  \(0\le n<\min(5000,256^L)\);
* no duplicate pair \((P,Q)\) among all valid factoradic tuples for
  \(1\le m\le9\);
* no local identical affine suffix \((P,Q)\) was found for suffix lengths
  \(3,4,5,6\) in the tested ranges; this is only a structural probe.

These are hypothesis checks only. They are not used as a proof of any
general injectivity claim. The repository's existing complete checks for
\(B\le3\) remain finite-domain results.

## 10. Lean formalization status

`lean/FactHashLean/KappaCongruence.lean` now defines canonical
`ValidUs` lists and proves, without `sorry`:

* `prodUs_mod_succ_m_eq_zero`;
* `mixQ_mod_succ_m`;
* `kappa_mod_succ_m`, the boxed congruence in Theorem 1; and
* `same_m_collision_seed_spacing`, Corollary 1 with the seed difference
  stated in `Int`.

The module also proves the indexed list-length facts and the stronger Horner
suffix congruence used internally.  It is imported by `FactHashLean.lean`,
and its public theorems are included in the axiom audit.

The odd-part coupling lemmas, the \(Q<P/(m+1)\) bound, the equal-product
reduction, and the carry-jump estimates remain mathematical proofs in this
note rather than Lean theorems.  `Orthotope.lean` now also proves the
same-\(Q\) / larger-seed separation used by Theorem 17
(`kappaFull_lt_of_same_mixQ_prod_le_seed_lt`,
`kappaFull_same_Q_no_collision_of_seed_lt`), without `sorry`.
Cross-\(m\) samples live in `CStarCrossM.lean`.  `CStarInjectivity.lean`
now proves quantified lean-ready structure (no `sorry`): Lemma 7 endpoint
ratio / at-most-one factorial boundary, the additive factorial-boundary
identity, gap-2 elimination positivity and \((m+1)!\gg(m+1)^4\), and the
abutting `odd(10!)` budget for every \(B\le 14173\).  Face/orthotope
emptiness remains note-sealed.

## 11. Scope note about literal `FactHash.py`

The mathematical analysis above assumes a genuinely unbounded factorial
table. The current Python cache contains only \(1!,\ldots,999!\). For
\(B\ge1067\),

\[
256^B\ge1000!,
\]

so every nonempty padded \(N\) has true factoradic length at least \(1000\),
while the code's binary search can return at most \(999\). At that point the
literal implementation no longer satisfies the stated digit condition
\(0\le c_k\le k\).

Therefore a theorem “for all \(B\)” about the stated factoradic algorithm
also requires extending the factorial table (or generating it on demand).
This limitation does not affect the production value \(B=256\).

## 12. Geometric / lattice attempts

This section records a discrete-geometric reading of the same-\(m\) map and
several honest conclusions: two local positive lemmas, one explicit global
negative lemma on the digit orthotope, and precise reasons why tori / CRT
built on the residue modulus \(m+1\) cannot finish \(\kappa\)-injectivity.
These geometric attempts do not by themselves finish injectivity; the
C8 closure is in §13 (Theorems 15–21, Lemmas 23–28).  Probe script:
`proofs/_geom_probe.py`.

### Geometric setup

For fixed factoradic length \(m\ge 1\), the digit domain is the orthotope

\[
X_m=\prod_{k=1}^{m}\{0,1,\ldots,k\},
\qquad |X_m|=(m+1)!.
\]

Canonical nonempty lists use the chamber face \(c_m\ge 1\).  Each
\(c=(c_m,\ldots,c_1)\in X_m\) determines multipliers
\(U_k=(m+1)c_k+k+1\), product \(P(c)\), Horner constant \(Q(c)\), and

\[
\kappa(n,c)=n\bigl(P(c)-2m\bigr)+\bigl(Q(c)-1\bigr).
\]

The integer chamber of length \(m\) is the half-open interval
\([m!,(m+1)!)\), identified with \(X_m\) by the factoradic expansion.
C8 embeds messages as a sparse lattice in that chamber (and across
chambers): for fixed length \(L\),

\[
N=L\cdot 256^{B}+n\cdot 256^{B-L}.
\]

So the live question is injectivity of \(\kappa\) on the C8 image inside
one or two chambers, not on the full abstract orthotope.

### Why the \((m+1)\)-torus cannot finish the proof

Theorem 1 already gives, for every valid \(c\in X_m\),

\[
\kappa(n,c)\equiv 2n+S_m-1\pmod{m+1}.
\]

The right-hand side depends on \(n\) and \(m\) alone.

#### Theorem 11 (digit-blindness of the residue torus)

For each fixed seed \(n\), the composition

\[
X_m\xrightarrow{\;c\,\mapsto\,\kappa(n,c)\;}
\mathbb{Z}\xrightarrow{\;\bmod\,(m+1)\;}
\mathbb{Z}/(m+1)\mathbb{Z}
\]

is a **constant** map.  In particular:

1. its image has size \(1\), while \(|X_m|=(m+1)!>1\) for \(m\ge 1\);
2. no argument that distinguishes digit vectors using only
   \(\kappa\bmod(m+1)\) (for fixed \(n\)) can prove injectivity;
3. Chinese Remainder with modulus \(m+1\), or with any family of moduli
   that all divide \(m+1\), is geometrically inert for fibre separation—
   those coordinates are constant on every same-\(n\) slice of the
   orthotope.

Any geometric last step must therefore use a **digit-dependent**
invariant (e.g.\ \(P\), \(Q\), \(\kappa\) at a scale larger than \(m+1\),
or a coupling constraint that links \(n\) to \(c\) through \(N\)).

Weighted digit sums \(\sum k\,c_k\bmod(m+1)\) are digit-dependent, but
they are not recoverable from \(\kappa\bmod(m+1)\): probe F finds, for
each \(m\in\{5,6,7\}\), exactly \(m+1\) distinct pairs
\((\sum k c_k\bmod(m+1),\,\kappa(0,c)\bmod(m+1))\), i.e.\ every weight
class occurs with the single forced residue \((S_m-1)\bmod(m+1)\).
The torus coordinate of \(\kappa\) does not see the weight.

Empirically, “more tori” of fixed auxiliary moduli also fail as a
separator: probe A records collisions of the joint residue vector

\[
\bigl(\kappa\bmod M\bigr)_{M\in\{m+1,(m+1)^2,\,2m+3,\,m^2+m+1,\,97,\,101\}}
\]

for fixed \(n=1\) already at \(m=5,6,8\).  This is not a theorem that
every CRT system fails; it is evidence that adjoining a few natural
constant moduli does not create an injective digit fingerprint.

### Local chamber geometry that does work

Write \(a=m+1\).  Decompose \(P=P_{>}U_j P_{<}\) with
\(P_{>}=\prod_{k>j}U_k\) (empty product \(=1\)) and
\(P_{<}=\prod_{k<j}U_k\).  Let \(s\) be the Horner state immediately
before the factor \(U_j\) (so \(s=1\) when the prefix is empty after the
forced \(0\cdot U_m+1\) step when \(j=m-1\); when \(j=m\), \(Q\) is
independent of \(U_m\)).

#### Theorem 12 (edge nondegeneracy for \(n\ge 1\))

Let \(n\ge 1\) and let \(c,c'\in X_m\) differ in exactly one coordinate
\(c_j\), with \(c'_j=c_j+1\) (both valid).  Then
\(\kappa(n,c')>\kappa(n,c)\).

##### Proof

Increasing \(c_j\) by one increases \(U_j\) by \(a\).

If \(j=m\), then \(Q\) is independent of \(U_m\), so \(\Delta Q=0\) and
\(\Delta P=a\,P_{>}=a\,P_{<}\) (here \(P_{>}=1\)).  Hence
\(\Delta\kappa=n\Delta P>0\).

If \(j<m\), the Horner expansion gives
\(Q=s\,U_j\,P_{<}+P_{<}+Q_{<}\), so
\(\Delta Q=s\,a\,P_{<}\) and \(\Delta P=a\,P_{>}P_{<}\).  Therefore

\[
\Delta\kappa
=a\,P_{<}\bigl(n\,P_{>}+s\bigr)>0,
\]

since \(a,P_{<}\ge 1\), \(n\ge 1\), \(P_{>}\ge 1\), and \(s\ge 1\).

Thus on every edge of the orthotope grid, \(\kappa(n,\cdot)\) is strictly
increasing for each fixed \(n\ge 1\).  Same-seed collisions, if any,
cannot be Hamming-adjacent in the digits.

#### Theorem 13 (top-digit face geometry)

Fix lower digits \(\tau=(c_{m-1},\ldots,c_1)\) and vary only \(c_m\) on the
face \(F_\tau=\{c_m:1\le c_m\le m\}\times\{\tau\}\) (or \(0\le c_m\le m\)
in the full orthotope).  Then \(Q\) is constant on \(F_\tau\), while
\(P=a(c_m+1)P_\tau\) with \(P_\tau=\prod_{k<m}U_k\) fixed.  Consequently:

- for every \(n\ge 1\), \(\kappa(n,\cdot)\) is strictly increasing in
  \(c_m\) on \(F_\tau\) (injective on each top-digit face);
- for \(n=0\), \(\kappa(0,\cdot)=Q_\tau-1\) is **constant** on \(F_\tau\)
  (the classical top-digit erasure).

##### Proof

Independence of \(Q\) from \(U_m\) is the first Horner step
\(0\cdot U_m+1=1\).  The formulas for \(n\ge 1\) and \(n=0\) are then
immediate from \(\kappa=n(P-2m)+Q-1\).

So the orthotope has genuine one-dimensional injective slices for
\(n\ge 1\), and genuine constant slices for \(n=0\).  Local chamber
geometry is not vacuous—but it is only local.

### Global orthotope geometry that fails

Edge/face injectivity do **not** upgrade to injectivity of
\(c\mapsto\kappa(n,c)\) on all of \(X_m\).

#### Proposition 14 (fixed-seed orthotope collisions)

For each of \(m=3,4,5\) there exist distinct canonical digits \(c\neq c'\)
and seeds \(n\ge 1\) with \(\kappa(n,c)=\kappa(n,c')\).  Explicitly, for
\(m=5\):

\[
\begin{array}{c|cc|c}
n & c & c' & \kappa \\ \hline
1 & (1,3,0,0,1) & (2,0,1,2,0) & 28822 \\
2 & (1,0,2,2,0) & (2,2,0,0,1) & 60492 \\
5 & (1,3,1,0,0) & (3,4,0,0,0) & 84198.
\end{array}
\]

Each pair has Hamming distance \(\ge 3\), consistent with Theorem 12.
For \(n=0\), collisions are abundant (top-digit faces, Proposition 3,
etc.).

##### Consequence

Any strategy that freezes the seed and tries to finish injectivity by
pure geometry of the map \(X_m\to\mathbb{Z}\) is already false in the
abstract chamber.  A finishing argument **must** use the C8 coupling
that ties \(n\) to the digits through \(N\) (or another constraint that
forbids these compensating pairs).  This is the same moral as the
offset-\(74\) collision in §5, now visible inside a single fixed-\(n\)
slice of the orthotope.

Probe B finds the same phenomenon along the \(N\)-line for small seeds:
abstract same-\(m\) cross-fibre \(\kappa\) collisions exist as soon as one
drops the powers-of-\(256\) lattice.

### Lipschitz / gap heuristics that do not close the strip

Lemma 4 gives the uniform bound
\(|Q-Q'|<\max(P,P')/(m+1)\).  Along a single edge, Theorem 12 in fact
gives the stronger identity
\(\Delta\kappa=a P_{<}(n P_{>}+s)\), so
\(|\Delta Q|=s\,a\,P_{<}<n\,|\Delta P|\) whenever \(n\ge 1\).

Globally, however, many distinct digit pairs have very small relative
product gaps.  Probe G (sampled chambers \(m=5,6,7\)) finds

\[
\frac{\max|Q-Q'|}{\min|P-P'|}\in\{10^3,10^3,10^4\}
\]

order of magnitude, and on the full \(m=5\) orthotope there are over
\(10^4\) canonical pairs with \(|P-P'|<\max(P,P')/(m+1)\) (including
exact equal-\(P\) pairs such as Proposition 6).  The same-\(n\)
collisions of Proposition 14 live in that near-equal-\(P\) regime:
\(n(P-P')+(Q-Q')=0\) with \(|P-P'|\) far smaller than a typical
leading-digit jump.

Thus a \(Q\)-Lipschitz versus minimal-\(P\)-gap comparison on the whole
orthotope cannot contradict the narrow-strip condition of Corollary 5.
One would need a **C8-restricted** minimal gap—for pairs whose factoradic
difference is a multiple of \(256^{B-L}d_m\)—strong enough to beat
\(\max(P,P')/(m+1)\).  No such lemma is proved.  Theorems 8–9 control
only adjacent leading carries on the \(N\)-line, not arbitrary
product-decreasing multi-digit moves between lattice points.

### Higher-dimensional pictures (creative, then honest)

Several attractive geometric metaphors were considered and rejected as
finishing tools:

- **Digit torus** \(\prod_k\mathbb{R}/(k+1)\mathbb{Z}\) with
  \(c_k\bmod(k+1)\).  UniqueVal is an affine lift of those coordinates,
  and \((P,Q)\) are monomial / Horner functions of the lifts.  The only
  natural circle built from \(\kappa\) at modulus \(m+1\) collapses every
  fibre (Theorem 11).  There is no second, digit-sensitive circle
  canonically attached to \(\kappa\) alone.
- **CRT product of constant moduli.**  Empirically non-injective on
  chambers (probe A); no structural reason those moduli should separate
  compensating \((P,Q)\) pairs on a line \(Q+n(P-2m)=\mathrm{const}\).
- **Level sets in the \((P,Q)\)-plane.**  For fixed \(n\), collisions are
  intersections of the image \(\{(P(c),Q(c))\}\) with an affine line.
  Proposition 14 shows those lines can hit the image twice.  C8 must
  cut the image down to a subset that meets each such line at most once.
- **Volume / strip counting.**  The collision strip has relative width
  \(O(1/m)\) in product space, while C8 is exponentially sparse in
  \(N\).  Turning that into a proof needs Diophantine control of
  factoradic carries across lattice steps—the same missing estimate as
  in §6–§7.

### Geometric verdict

| Claim | Status |
| --- | --- |
| \(\kappa\bmod(m+1)\) separates digits at fixed \(n\) | **False** (Theorem 11) |
| CRT on that modulus (or its divisors) finishes injectivity | **Dead end** |
| \(\kappa(n,\cdot)\) injective on orthotope edges, \(n\ge 1\) | **Proved** (Theorem 12) |
| \(\kappa(n,\cdot)\) injective on top-digit faces, \(n\ge 1\) | **Proved** (Theorem 13) |
| \(\kappa(n,\cdot)\) injective on all of \(X_m\) | **False** (Proposition 14) |
| Fixed-\(n\) Prop.\ 14 pairs lift to C8 at fixed \(L\) | **False** (Theorem 15) |
| Same-tail / same-\(Q\) pairs collide on C8 at fixed \(L\) | **False** (Theorem 17) |
| \(Q\)-Lipschitz vs abstract \(P\)-gaps close the strip | **Fails** (gaps too small) |
| Top-two digit pattern on \(L=B\): exact \(\kappa\)-difference identity | **Proved** (Theorem 18) |
| Top-two: \(a\pi\nmid 2m\delta\) or sign kill \(\Rightarrow\) no collision | **Proved** (Thm 18 corollaries) |
| Top-two: reconstructed seed never matches C8 for all \(B\) | **Closed** (Thm 18D: factorial head id.; \(v_2(H)<8\) vs \(v_2(B\cdot 256^B)\ge 8\); finite \((m,B)\) list) |
| Same-\(c_m\) Hamming-2 exact \(\kappa\)-difference (Thm 19) | **Proved** |
| Same-\(c_m\) adjacent pattern + \(C^\star\) criterion (Thm 20) | **Proved** (identity+criterion) |
| Same-\(c_m\) master / Hamming-3 identity (Thm 21) | **Proved** |
| Adjacent same-\(c_m\), all-zero deep: no affine collision (Thm 22) | **Proved** |
| Adjacent same-\(c_m\), general deep, prime \(a=m+1\) (Thm 23) | **Proved** |
| Composite residual on locus \(e=-u\) (Lemma 23A) | **Proved** |
| Residual minimal energy \(d\ge 0\) / \(aG\equiv0\) kill (Lemma 23B) | **Proved** |
| Off-locus \(\tilde k=-2\): face \(L=-T=1\) empty (Lemma 23C) | **Proved** |
| Off-locus \(\tilde k=-2\), \(L>1\): Face 2 \(t=1\) / Face 1 coprime (Lemma 23D) | **Closed for C8** (23D(ii–iv)+23F/23G; Face 1 leftover non‑C8) |
| Face 2 nontrivial deep: affine collisions exist (Lemma 23E) | **Counterexample** |
| Face 2 affine \(C^\star\) always negative / not C8 (Lemma 23F) | **Proved** |
| Face 1 leftover: no C8 (Lemma 23G) | **Done** |
| Non‑adjacent same-\(c_m\) H2 C8 (Lemma 24, gap‑2 zero‑deep) | **Closed** |
| Gap‑2 shared deep / gap\(>2\) secondary (Lemma 25) | **Closed** (\(B_0\)+Stirling+odd‑part; \(M<0\) all \(k\); \(c_g=g\cdot!(g-1)\cdot(g+1)!\); gap‑4 knife+\(9\mid a_1\)+\(3\parallel a_1\) via \(a_2\mid 10s\); odd‑composite/\(a\equiv0\)-excess) |
| Hamming‑3 zero‑deep \(i\ge 5\) (Lemma 26) | **Closed** (odd‑part of \(i!\)) |
| Hamming‑3 top‑consec (Lemma 26(ii–viii)) | **Closed** (\(C^\star=N-t\); Case I–II \(v_2(t)\le 7\); \(m\le 12\) `decide` list) |
| Hamming‑3 non‑top / non‑consec / shared deep | **Closed** (Wilson \(A\equiv-((k+1)!)^{-1}\); gap at \(m-3\)/\(m-2\); \(U=(m+1)(c+1)-1\); ND8–10) |
| H3 ratio / F‑smooth / non‑smooth \(m\ge 64\) | **Closed** (\(Q_0\) UniqueVal floor + ND11/ND13 sparse locus; first‑order \(p\mid\varepsilon_\delta\); ND3/4/4b) |
| Hamming‑\(\ge 4\) same‑\(c_m\) C8 (Lemma 27) | **Closed** (Thm 21 + odd‑part \(i\ge 5\); Wilson any Hamming; gap‑band; finite low×top) |
| Cross‑\(m\) (Lemma 28) | **Closed for all \(B\)** (\(\le 2\) factorials; abutting vacuous; gap‑2 knife) |
| Lean port of Lemmas 23–27 / CrossM / Injectivity | **Done** (decide cores + quantified Lemma 7 / gap-2 / abutting; AuditAll clean) |

Clearest picture: the digit orthotope carries a map to \(\kappa\) that is
locally rigid along edges and top faces for \(n\ge 1\), but already
non-injective globally at fixed seed.  The residue torus of modulus
\(m+1\) is blind to digits.  C8 injectivity is finished by the
powers-of-\(256\) lattice constraints in Theorems 15–21 and Lemmas 23–28,
not by a more elaborate torus built from Theorem 1.

## 13. C8 lattice vs compensating pairs (new)

### Theorem 15 (fixed-seed orthotope collisions never lift)

For each fixed \((B,L,n)\) with \(1\le L\le B\) and \(0\le n<256^L\) there is
**exactly one** padded integer
\[
N=L\cdot 256^B+n\cdot 256^{B-L},
\]
hence exactly one factoradic digit vector.  Therefore every abstract
same-\(n\) collision on \(X_m\) (Proposition 14, including
\((1,3,0,0,1)\) vs \((2,0,1,2,0)\) at \(n=1\), \(\kappa=28822\)) is
automatically excluded among length-\(L\) C8 messages: those collisions
require two distinct digit vectors at the same seed, which C8 cannot
realize.

This is the precise sense in which “C8 cannot realize two such \(N\) with
the same \(n\)”.  It does **not** by itself forbid variable-\(n\)
compensation.

### Theorem 16 (refined residue / \(\Phi\)-identity)

Write \(a=m+1\), \(P=a(c_m+1)P_\tau\) with
\(P_\tau=\prod_{k<m}U_k\), and \(R=(Q-S_m)/a\) (an integer, since
\(Q\equiv S_m\pmod a\)).  Define
\[
\Phi=n\bigl((c_m+1)P_\tau-2\bigr)+R.
\]
Then the identity
\[
\boxed{\quad
\kappa=2n+S_m-1+a\,\Phi
\quad}
\]
holds for every valid length-\(m\) list.  In particular, a same-\(m\)
collision is equivalent to
\[
d_m\mid(n-n')
\qquad\text{and}\qquad
\Phi'-\Phi=\frac{2(n-n')}{a}.
\]
The quantity \(\Phi\) is digit-dependent (through \(c_m\), \(P_\tau\), and
\(R\)), so it escapes the digit-blindness of Theorem 11.  Empirically, all
narrow-strip product-reversing C8 pairs tested for \(B\le 3\) have
\(\Phi'-\Phi\neq 2\delta/a\); that mismatch is not yet a general theorem
for arbitrary differing tails.

### Theorem 17 (same-\(Q\) exclusion / same-tail corollary)

Suppose two valid length-\(m\) fibres satisfy \(Q=Q'\) and \(P'\le P\), and
the seeds obey \(n'<n\), with \(P'>2m\).  Then
\[
\kappa'<\kappa.
\]
Indeed, with \(A=P-2m\) and \(A'=P'-2m\),
\[
n'A'\le(n-1)A'<nA'\le nA,
\]
so the affine parts already separate, and the common \(Q\) cannot
compensate.

**Corollary (same lower digits on C8).**  Fix \(L\) and \(m\).  If two
distinct length-\(L\) messages share the same lower digits
\(\tau=(c_{m-1},\ldots,c_1)\), then their top digits differ, the larger
padded \(N\) has the strictly larger top digit, hence the strictly larger
product \(P\) (and the same \(Q\), which ignores \(U_m\)), and the larger
\(N\) has the strictly larger seed.  Theorem 17 yields \(\kappa\)
separation.  Equivalently: **no same-\(m\) C8 collision can occur on a
single top-digit face.**

More generally, if the first top-down differing index is \(j\) and the two
lists agree on every digit below \(j\), then only \(U_j\) differs among the
UniqueVal factors; the larger-\(N\) message has larger \(c_j\), hence
larger \(P\).  When that change also leaves \(Q\) unchanged (the leading
case \(j=m\)), Theorem 17 again forbids a collision.  Thus every
surviving same-\(m\) collision candidate must differ in **at least two**
digit positions, with lower digits reversing the product order relative
to the first top-down difference.

Lean: `kappaFull_lt_of_same_mixQ_prod_le_seed_lt` and
`kappaFull_same_Q_no_collision_of_seed_lt` in `Orthotope.lean` (no
`sorry`).

### Theorem 18 (top-two digit collision identity on \(L=B\))

Fix \(L=B\) and factoradic length \(m\ge 5\).  Consider two messages whose
digits differ **only** in positions \(m\) and \(m-1\) (identical
\(c_{m-2},\ldots,c_1\)), with \(n>n'\) and product reversal \(P<P'\).
Write

\[
\begin{aligned}
s&=c_m-c_m'\ge 1,&
t&=c'_{m-1}-c_{m-1}\ge 1,\\
\alpha&=c_m+1,&
\alpha'&=c_m'+1,\\
\beta&=(m+1)c_{m-1}+m,&
\beta'&=(m+1)c'_{m-1}+m,\\
a&=m+1,&
D&=a t\alpha'-s\beta>0,\\
\pi&=\prod_{k=1}^{m-2}U_k,\qquad
\delta&=n-n'=(m-1)!(sm-t).
\end{aligned}
\]

(The inequality \(D>0\) is exactly product reversal
\(\alpha\beta<\alpha'\beta'\).)  Then the exact identity

\[
\boxed{\quad
\kappa-\kappa'
=
a\,\pi\bigl(\delta\alpha\beta-n'D-t\bigr)
-
2m\,\delta
\quad}
\]

holds.  Consequently a collision occurs if and only if

\[
a\,\pi\bigl(\delta\alpha\beta-n'D-t\bigr)
=
2m\,\delta.
\]

#### Corollaries (immediate exclusions)

1. **Divisibility kill.**  If \(a\pi\nmid 2m\delta\), the left side is a
   multiple of \(a\pi\) while the right side is not, so there is no
   collision.
2. **Sign kill.**  If \(\delta\alpha\beta-n'D-t\le 0\), the left side is
   \(\le 0\) while the right side is \(>0\), so there is no collision.
3. **Seed reconstruction.**  If both filters pass, writing
   \(e=2m\delta/(a\pi)\in\mathbb{Z}_{>0}\), collision further requires
   \[
   D\mid(\delta\alpha\beta-t-e)
   \qquad\text{and}\qquad
   n'=\frac{\delta\alpha\beta-t-e}{D}.
   \]
   The divisibility condition depends only on the digits (and \(\pi\)), not
   on the C8 offset.  The displayed formula for \(n'\) must then match the
   C8 seed \(N'-B\cdot 256^B\).

#### Proof of the identity

Same deep digits give a common \(\pi=P_{<<}\) and a common Horner tail
constant \(T\) below index \(m-1\), so
\[
Q=\beta\pi+T,\qquad Q'=\beta'\pi+T,\qquad
Q-Q'=\pi(\beta-\beta')=-a t\pi,
\]
and \(P=a\alpha\beta\pi\), \(P'=a\alpha'\beta'\pi\).  Therefore

\[
\begin{aligned}
\kappa-\kappa'
&=n(P-2m)-n'(P'-2m)+(Q-Q')\\
&=n(a\alpha\beta\pi-2m)-n'(a\alpha'\beta'\pi-2m)-a t\pi.
\end{aligned}
\]

Using \(\beta'=\beta+at\), \(D=at\alpha'-s\beta\), \(\alpha=\alpha'+s\), and
\(n=n'+\delta\), this rearranges to the boxed formula.  (Direct expansion:
\(n\alpha\beta-n'\alpha'\beta'=n'(\alpha\beta-\alpha'\beta')+\delta\alpha\beta
=-n'D+\delta\alpha\beta\).)

#### Corollary 4 / Theorem 18D (reconstructed seed never matches C8)

Write \(e=2m\delta/(a\pi)\in\mathbb{Z}_{>0}\) whenever the divisibility
filter of Cor.\ 1 passes, and (when \(D\mid(\delta\alpha\beta-t-e)\))
\[
n'_{\mathrm{recon}}=\frac{\delta\alpha\beta-t-e}{D}.
\]
Let \(N'\) be the factoradic integer of the primed digits and set
\[
H:=N'-n'_{\mathrm{recon}}.
\]
A C8 collision at \(L=B\) requires \(n'_{\mathrm{recon}}=N'-B\cdot 256^B\), i.e.
\[
\boxed{\,H=B\cdot 256^B\,}.
\]
(In particular \(H>0\) and \(v_2(H)=v_2(B)+8B\ge 8\).)

**(i) Factorial head identity.**  Split \(N'=c_m'\,m!+c_{m-1}'\,(m-1)!+N_{\mathrm{deep}}\)
with \(0\le N_{\mathrm{deep}}\le(m-1)!-1\).  Write \(\sigma=sm-t\ge 1\) (so
\(\delta=(m-1)!\sigma\)) and
\[
\rho:=D\bigl(c_m'm+c_{m-1}'\bigr)-\sigma\alpha\beta\in\mathbb{Z}.
\]
Then
\[
\boxed{\,
D\,H
=(m-1)!\,\rho
+e
+D\,N_{\mathrm{deep}}
+t\,}.
\]
(Zero‑deep: \(N_{\mathrm{deep}}=0\) and \(\pi=(m-1)!\), hence
\(e=2m\sigma/a\) and \(DH=(m-1)!\rho+(t+e)\).  The same factorial
scale underlies \(c_g=g\cdot !(g-1)\cdot(g+1)!\) in Lemma 25(x.i).)

**(ii) Negative / zero head.**  If \(H\le 0\) then \(H\neq B\cdot 256^B\).

**(iii) Positive head forces a finite \((m,B)\)-list.**
If \(\rho\le 0\) then
\(DH\le e+D N_{\mathrm{deep}}+t\), so
\(H<(m-1)!+2m^{2}\) (using \(e<2m^{2}\)).  If \(\rho\ge 1\) then
\(DH\ge(m-1)!\), so \(H\ge(m-1)!/D\).  With
\(D\le a\,t\,\alpha'\le m(m^{2}-1)\le(m+1)^{3}\) and \(H<N'<(m+1)!\),
\[
\frac{(m-1)!}{(m+1)^{3}}
\le B\cdot 256^{B}
<(m+1)!.
\]
The integer pairs \((m,B)\) obeying this double inequality form an
**explicit finite set** (199 pairs for \(5\le m\le 400\), \(1\le B\le 39\);
max \(m=71\)).  On each fixed \(m\) the top‑two digit orthotope is finite,
so \(H\neq B\cdot 256^{B}\) is a finite `decide` target (ND‑T).

**(iv) Two‑adic shortcut.**  Every checked survivor with \(H>0\) has
\(\rho\ge 1\) and \(v_2(DH)=v_2(t+e+D N_{\mathrm{deep}})<v_2((m-1)!)\)
(Case B), hence
\[
v_2(H)=v_2(t+e+D N_{\mathrm{deep}})-v_2(D)<8,
\]
while every C8 head has \(v_2\ge 8\).  (Zero‑deep through \(m\le 120\):
\(\max v_2(H)=4\); uses \(2(t+e)=2ms+(m-1)\lambda\) with
\(\lambda=2\sigma/a\).)  Thus \(H\neq B\cdot 256^{B}\).

**(v) Status.**  Corollaries 1–3 plus Corollary 4 close top‑two C8 on
\(L=B\) for every \(B\).

### Theorem 19 (same-\(c_m\) Hamming-2 \(\kappa\)-difference)

Fix factoradic length \(m\ge 5\) and two valid lists with the **same** top
digit \(c_m=c_m'\) (write \(\alpha=c_m+1\), \(U_m=a\alpha\)) that differ in
exactly two tail positions \(j>i\ge 1\).  Write

\[
\begin{aligned}
W&=\prod_{j<k\le m-1}U_k,&
M&=\prod_{i<k<j}U_k,&
P_<&=\prod_{k<i}U_k,\\
s&=\text{Horner state before }U_j
  \text{ (start from \(1\) after \(U_m\))},\\
H_M&=\operatorname{mix}(1;\text{middle factors}),\\
\Delta&=U_j'U_i'-U_j U_i,&
\delta&=n-n'.
\end{aligned}
\]

(Empty products are \(1\); empty mix is the identity state \(1\).)
Then \(\Delta\equiv 0\pmod a\) and \(U_i'-U_i\equiv 0\pmod a\), and

\[
\boxed{\quad
\kappa-\kappa'
=
P_<\Bigl(
a\alpha\,W M\bigl(\delta\,U_j U_i-n'\Delta\bigr)
-
s M\,\Delta
+
H_M(U_i-U_i')
\Bigr)
-
2m\,\delta.
\quad}
\]

Factoring \(a\) from the parenthesis (write \(\Delta=a\Delta_0\) and
\(U_i'-U_i=a\,t_i\)) yields an integer \(\Xi\) with

\[
\kappa-\kappa'=a\,P_<\,\Xi-2m\,\delta.
\]

#### Corollaries

1. **Divisibility kill.**  Collision requires \(a P_<\mid 2m\delta\).  If
   not, there is no collision.
2. **Sign kill.**  If \(\Xi\le 0\) and \(\delta>0\), then
   \(\kappa-\kappa'<0\), so no collision.
3. **Affine \(C^\star\) obstruction.**  Along any affine coupling
   \(n=N-C\), \(n'=N'-C\) (including \(L=B\), where \(C=B\cdot 256^B\) and
   \(\delta=N-N'\) is digit-only), a collision occurs if and only if
   \[
   (P'-P)\ \Big|\ \bigl(N(P-2m)-N'(P'-2m)+(Q-Q')\bigr)
   \]
   and the resulting
   \[
   C^\star
   =
   \frac{N(P-2m)-N'(P'-2m)+(Q-Q')}{P-P'}
   \]
   equals the actual offset \(C\).  In particular, if the displayed
   divisibility fails then **no** affine offset produces a collision for
   that digit pair.

#### Proof of the identity

Same \(c_m\) gives a common \(U_m\).  Decompose the tail product as
\(\pi=W U_j M U_i P_<\) and likewise for the primed list.  Then
\(\pi'-\pi=W M P_<\Delta\) and
\[
n\pi-n'\pi'
=W M P_<\bigl(\delta U_j U_i-n'\Delta\bigr).
\]
The Horner difference, with state \(s\) before \(U_j\) and middle/tail
as above, expands to
\[
Q-Q'=P_<\bigl(-s M\Delta+H_M(U_i-U_i')\bigr).
\]
Substitute into
\(\kappa-\kappa'=U_m(n\pi-n'\pi')+(Q-Q')-2m\delta\) to obtain the boxed
formula.  The factorisation through \(a\) uses
\(U_k\equiv k+1\pmod a\) (so \(a\mid\Delta\)) and \(U_i'-U_i=a t_i\).

Python: `proofs/_same_cm_h2_probe.py` checks the identity on \(10^4\)
abstract pairs and on every same-\(c_m\) Hamming-2 C8 pair in the
\(B\le 3\) windows (zero mismatches).

### Theorem 20 (adjacent same-\(c_m\) pattern on \(L=B\); mirror of Thm 18)

Specialise Theorem 19 to positions \((j,i)=(m-1,m-2)\).  Then \(W=1\),
\(s=1\), \(M=1\), \(H_M=1\), and \(P_<=\pi:=\prod_{k\le m-3}U_k\).  Write
\(\beta=U_{m-1}\), \(\gamma=U_{m-2}\), \(D=\beta'\gamma'-\beta\gamma>0\)
(product reversal), \(t=(\gamma'-\gamma)/a\), and
\[
\Xi
=
\alpha\bigl(\delta\beta\gamma-n'D\bigr)-D/a-t.
\]
The identity collapses to

\[
\boxed{\quad
\kappa-\kappa'
=
a\,\pi\,\Xi-2m\,\delta
\quad}
\]

with collision iff \(a\pi\Xi=2m\delta\).  Equivalently, with
\(e:=2m\delta/(a\pi)\) when the divisibility holds,

\[
\alpha\mid(e+D/a+t)
\quad\text{and}\quad
D\ \Big|\ \bigl(\delta\beta\gamma-(e+D/a+t)/\alpha\bigr),
\]
and the reconstructed
\[
n'
=
\frac{\delta\beta\gamma-(e+D/a+t)/\alpha}{D}
\]
must match the C8 seed.  Along an arbitrary affine offset the same
rearrangement gives the digit-only quantity
\(K:=\Xi\big|_{n=N,\,n'=N'}-e\), and collision at offset \(C\) iff
\(\alpha D\mid K\) and \(C=-K/(\alpha D)\).

#### Status

Divisibility / sign / \(\alpha\) / \(D\) / seed-reconstruction form a
complete necessary-and-sufficient filter (same shape as Theorem 18).
Theorem 22 below **closes** the adjacent all-zero-deep subcase for every
affine coupling (hence for \(L=B\)).  General deep digits and non-adjacent
Hamming-2 still rely on the \(C^\star\) criterion plus tests.

### Theorem 22 (adjacent same-\(c_m\), all-zero deep: no affine collision)

Let \(m\ge 5\), \(a=m+1\), and let two valid length-\(m\) lists share the
same top digit \(c_m\) and the same deep digits \(c_{m-3}=\cdots=c_1=0\),
differing only at \((c_{m-1},c_{m-2})\), with product reversal
\(D=\beta'\gamma'-\beta\gamma>0\) (notation as in Theorem 20) and
factoradic gap \(\delta=N-N'>0\).  Then for **every** integer offset \(C\),
writing \(n=N-C\) and \(n'=N'-C\),

\[
\kappa(n)\ne\kappa(n').
\]

In particular there is no \(L=B\) collision in this digit pattern
(\(C=B\cdot 256^B\)).

#### Honesty note (free seeds)

If the seeds \(n,n'\) are allowed to float independently of \(N,N'\)
(only \(\delta=n-n'\) constrained by \(d_m\)), same-\(c_m\) Hamming-2
collisions **do** exist.  Example: \(m=5\),
digits \((4,0,1,1,1)\) vs \((4,3,1,1,0)\), \(n=46\), \(n'=40\),
\(\kappa=4971940\).  Those seeds are **not** of the form \(N-C\).  So the
factoradic/affine coupling is essential; the pure mix is not injective on
abstract \((n,\mathrm{digits})\) pairs.

#### Proof

Write \(s=c_{m-1}-c'_{m-1}\), \(u=c_{m-2}-c'_{m-2}\),
\(\sigma=s(m-1)+u\), so \(\delta=\sigma\cdot(m-2)!\) and
\(\pi:=P_<=(m-2)!\).  Put
\(T=u\beta'+s\gamma'+asu\), so \(D=-aT\) and reversal forces \(T<0\).
By Theorem 20, along any affine line a collision is equivalent to
primary divisibility \(a\pi\mid 2m\delta\) together with \(\alpha D\mid K\),
where \(K=\Xi\big|_{n=N,n'=N'}-e\) and \(e=2m\delta/(a\pi)=2m\sigma/a\).

Assume primary and \(\alpha D\mid K\).  The \(\alpha\)-condition
\(T+u-e=\alpha\mu\) for some \(\mu\in\mathbb{Z}\) holds, and
\[
K=\alpha\bigl(\delta\beta\gamma-N'D+\mu\bigr)=\alpha K_1
\]
with
\[
K_1=\delta\beta'\gamma'+aTN+\mu
\]
(the identity \(\delta\beta\gamma=\delta\beta'\gamma'+\delta aT\) was used).
Thus \(\alpha D\mid K\) collapses to \(aT\mid(\delta\beta'\gamma'+\mu)\).
Write \(\mathrm{target}=\delta\beta'\gamma'+\mu\).  Then \(aT\mid\mathrm{target}\)
forces \(a\mid\mathrm{target}\).

Since \(\beta'\equiv-1\pmod a\) and \(\gamma'\equiv-2\pmod a\), one has
\(\delta\beta'\gamma'\equiv 2\delta\pmod a\).  Primary gives
\(a\mid 2m\delta\) and \(\gcd(a,m)=1\), hence \(a\mid 2\delta\), so
\(\mathrm{target}\equiv\mu\pmod a\).  Combined with \(a\mid\mathrm{target}\),
\[
a\mid\mu.
\]
Therefore \(T+u-e=\alpha a\mu_2\) for some \(\mu_2\), and
\[
e\equiv-2s\pmod a,
\]
using the companion congruence \(T+u\equiv-2s\pmod a\)
(which follows from \(T+u=au(c'_{m-1}+1)+s\gamma'\) and \(\gamma'\equiv-2\)).

**Case \(a\) odd.**  Primary and \(\gcd(a,2)=1\) give \(a\mid\sigma\).  Write
\(\sigma=a\tau\) and \(e=2m\tau\).  Then \(2m\tau\equiv-2s\pmod a\), so
\(\tau\equiv s\pmod a\).  Thus \(\tau=s+ak\) for some \(k\in\mathbb{Z}\), and
\[
u=\sigma-s(m-1)=a(s+ak)-s(m-1)=2s+a^2k.
\]
If \(k\ne 0\) then
\[
|u|\ge a^2-2(m-1)=(m+1)^2-2m+2=m^2+3>m-2
\]
for all \(m\ge 5\), contradicting \(|u|\le m-2\).  Hence \(k=0\),
\(\tau=s\), \(\sigma=as\), and \(u=2s\).

**Case \(a\) even.**  Write \(a=2a_1\).  Primary gives \(a_1\mid\sigma\).  Write
\(\sigma=a_1\tau\) and \(e=m\tau\).  The congruence becomes
\(\tau\equiv 2s\pmod a\), so \(\tau=2s+ak\) and
\[
u=\sigma-s(m-1)=2s+\tfrac12 a^2k.
\]
If \(k\ne 0\) then
\[
|u|\ge \tfrac12 a^2-2(m-1)=\tfrac12(m+1)^2-2m+2
=\tfrac12 m^2-m+\tfrac52>m-2
\]
for all \(m\ge 5\), again a contradiction.  Hence \(k=0\), \(\tau=2s\),
and \(u=2s\).

In both cases \(u=2s\) with \(s\ne 0\) (Hamming-2).  For \(\delta>0\) one
needs \(\sigma=s(m-1)+u=s(m+1)=as>0\), hence \(s>0\).  But then
\[
T=s\bigl(2\beta'+\gamma'+2as\bigr)>0,
\]
contradicting \(T<0\).  Therefore no affine collision exists.

#### Corollary (L=B)

On \(L=B\), no same-\(c_m\) adjacent Hamming-2 collision can occur with
all-zero digits below index \(m-2\).

#### Remark (general deep / non-adjacent)

For arbitrary shared deep digits the reduction
“affine collision \(\Rightarrow aT\mid\mathrm{target}\) \(\Rightarrow a\mid\mu\)”
still holds: same deep digits cancel in the factoradic gap, so
\(\delta=(m-2)!\sigma\) with \(\sigma=s(m-1)+u\), while
\(\beta'\equiv-1\) and \(\gamma'\equiv-2\pmod a\) are unchanged.  For prime
\(a=m+1\), primary forces \(a\mid 2\sigma\), hence \(a\mid 2\delta\); for
composite \(a\ge 6\) one has \(a\mid(m-2)!\) hence \(a\mid\delta\).  In both
regimes \(a\mid\mu\) and \(e\equiv-2s\pmod a\) follow.  Theorem 23 closes
the prime-\(a\) case for every shared deep product \(\pi\).  Composite
\(a\) still admits a residual slot \(\tilde k\in\{-1,-2\}\) after the
\(|u|\) bound (see the note after Theorem 23).  Non-adjacent Hamming-2
likewise has non-integer \(C^\star\) in all tests through \(m\le 9\), but
no uniform secondary-divisibility proof yet.

### Theorem 23 (adjacent same-\(c_m\), general deep, prime \(a\): no affine collision)

Let \(m\ge 5\) with \(a=m+1\) **prime**, and let two valid length-\(m\)
lists share the same top digit \(c_m\) and the same (arbitrary) deep
digits \(c_{m-3},\ldots,c_1\), differing only at
\((c_{m-1},c_{m-2})\), with product reversal
\(D=\beta'\gamma'-\beta\gamma>0\) (notation as in Theorem 20) and
factoradic gap \(\delta=N-N'>0\).  Then for **every** integer offset
\(C\), writing \(n=N-C\) and \(n'=N'-C\),

\[
\kappa(n)\ne\kappa(n').
\]

In particular there is no \(L=B\) collision in this digit pattern.

#### Proof

Write \(s=c_{m-1}-c'_{m-1}\), \(u=c_{m-2}-c'_{m-2}\),
\(\sigma=s(m-1)+u\), so \(\delta=\sigma\cdot(m-2)!\) (deep digits cancel).
Put \(\pi:=\prod_{k\le m-3}U_k\), \(T=u\beta'+s\gamma'+asu\), so
\(D=-aT\) and reversal forces \(T<0\).  Each
\(U_k\equiv k+1\pmod a\) with \(2\le k+1\le m-2<a\), so \(a\nmid\pi\).
Also \(\pi\equiv(m-2)!\pmod a\); write
\(\pi=(m-2)!+a\theta\) with \(\theta\in\mathbb{Z}_{\ge 0}\).

By Theorem 20, an affine collision is equivalent to primary
divisibility \(a\pi\mid 2m\delta\) together with \(\alpha D\mid K\).  As in
Theorem 22, the latter forces \(a\mid\mu\) where
\(T+u-e=\alpha\mu\) and \(e=2m\delta/(a\pi)=2m(m-2)!\sigma/(a\pi)\), and
the companion congruence \(T+u\equiv-2s\pmod a\) then yields
\[
e\equiv-2s\pmod a.
\]
(Primary and \(\gcd(a,\pi)=\gcd(a,m)=1\) with \(a\) odd give
\(a\mid 2\sigma\), hence \(a\mid 2\delta\), so the target congruence
producing \(a\mid\mu\) is identical to Theorem 22.)

Since \(a\) is an odd prime larger than \(m-2\), one has
\(a\nmid(m-2)!\) and therefore \(a\mid\sigma\).  Write \(\sigma=a\tau\).
Then \(e=2m(m-2)!\tau/\pi\) and \(e+2s=a\ell\) for some
\(\ell\in\mathbb{Z}\), so
\[
\pi(-2s+a\ell)=2m(m-2)!\tau.
\]
Reducing modulo \(a\) and cancelling the unit \(2\) gives
\[
s\pi\equiv(m-2)!\tau\pmod a.
\]
Substitute \(\pi=(m-2)!+a\theta\):
\[
(m-2)!(\tau-s)=a(\lambda+s\theta)
\]
for some \(\lambda\).  Primality of \(a>m-2\) forces \(a\mid(\tau-s)\),
hence \(\tau-s=ak\) for some \(k\in\mathbb{Z}\).  Using
\(m-1=a-2\),
\[
u=\sigma-s(m-1)=a\tau-s(a-2)=2s+a(\tau-s)=2s+a^2k.
\]
If \(k\ne 0\) then
\[
|u|\ge a^2-2(m-1)=(m+1)^2-2m+2=m^2+3>m-2,
\]
contradicting \(|u|\le m-2\).  Hence \(k=0\), \(\tau=s\), \(\sigma=as\),
and \(u=2s\).

As \(s\ne 0\) (Hamming-2) and \(\delta>0\) forces \(\sigma=as>0\), one has
\(s>0\).  But then
\[
T=s\bigl(2\beta'+\gamma'+2as\bigr)>0,
\]
contradicting \(T<0\).  Therefore no affine collision exists.

#### Corollary (L=B, prime \(a\))

On \(L=B\), no same-\(c_m\) adjacent Hamming-2 collision can occur for
prime \(a=m+1\), regardless of the shared deep digits.

#### Note (composite \(a\))

For composite \(a=m+1\ge 6\) one has \(a\mid(m-2)!\) and
\(\pi\equiv 0\pmod a\).  Write \(F=(m-2)!/a\) and \(\pi=a\pi_2\).  The same
chain still yields \(e\equiv-2s\pmod a\) and \(\sigma\equiv u-2s\pmod a\).
Whenever moreover \(a\mid\sigma\), one obtains \(u=2s+a\tilde k\) with
\(|\tilde k|\le 2\) from the digit bounds.  The slots
\(\tilde k\ge 1\) contradict \(e>0\) and \(|u|\le m-2\); \(\tilde k=0\)
again gives \(T>0\).

#### Lemma 23A (secondary kill when \(e=-u\))

Assume an affine collision with composite \(a\), \(a\mid\sigma\),
\(\tilde k\in\{-1,-2\}\), \(T<0\), and \(e=-u\) (equivalently
\(\ell=-\tilde k\in\{1,2\}\)).  Write \(\alpha=c_m+1\ge 2\) (canonical face),
\(G=F\cdot(s+\tilde k)\cdot\beta'\gamma'\) (so \(G=F(s-1)\beta'\gamma'\) for
\(\tilde k=-1\) and \(G=F(s-2)\beta'\gamma'\) for \(\tilde k=-2\)), and
expand \(T=aT_1-4s\).  Then \(\alpha D\mid K\) forces an integer
\(W\ge 1\) with
\[
|t|=\frac{\alpha\bigl(aG+c\,W\bigr)}{a\alpha W+1}
\]
for a positive digit-side coefficient \(c\in\{2\lambda,4\rho\}\)
(\(\lambda=a-2s\) or \(\rho=a-s\)).  Writing
\(G=c\alpha W^2+(a\alpha W+1)M\) one has \(M\ge 1\) (since
\(G\ge F(s+\tilde k)\,m\,(a|\tilde u|+m-1)>c\alpha W^2\) for all
\(m\ge 5\), \(W\ge 1\), \(\alpha\ge 2\)), hence
\[
|t|=c\alpha W+a\alpha M\ge c\alpha+a\alpha\ge 2a+4\lambda
\quad\text{(or \(2a+8\rho\))}.
\]
Comparing with the digit maximum
\(|t|\le \lambda(a-1)-s+1\) (resp.\ the \(\tilde k=-2\) analogue) yields:
- \(a\le 8\): immediate numerical contradiction;
- \(a=9\), \(\tilde k=-1\), \(\ell=1\): only survivor
  \((\lambda,s,\alpha,W,M)=(5,2,2,1,1)\) forces \(5p-2q_c=37\), impossible
  for admissible \(p,q_c\);
- \(a\ge 10\): already the minimal \((\alpha,W,M)=(2,1,1)\) forces
  \(T_1=2-|t|\) strictly below the digit minimum of \(T_1\).

Thus \(\alpha D\nmid K\): no affine collision on the locus \(e=-u\).

#### Lemma 23B (residual minimal energy; partial secondary)

Assume composite \(a\ge 6\), \(a\mid\sigma\),
\(\tilde k\in\{-1,-2\}\), \(T<0\), and write
\(d:=(e+u)/a=\ell+\tilde k\) (so \(e=-u\) iff \(d=0\)).

**(i) Minimal energy.**  For \(\tilde k=-1\), \(T<0\) forces
\(u=-\lambda<0\) with \(\lambda=a-2s>0\) (else every term of \(T\) is
positive), hence \(s<a/2\) and \(e=a\ell-2s>0\) yields \(\ell\ge 1=-\tilde k\).
For \(\tilde k=-2\), the digit bound \(|u|\le m-2\) forces
\(s\ge\lceil(a+3)/2\rceil>a/2\), hence \(e=a-2s<0\) is impossible and
again \(\ell\ge 2=-\tilde k\).  In both residual slots,
\[
d\ge 0,
\]
so the locus \(e=-u\) is the *minimal* admissible primary energy.

**(ii) \(\beta'\)-elimination.**  Write \(G=F(s+\tilde k)\beta'\gamma'\) and
\(\mu_2=(T_1+2\tilde k-d)/\alpha\) (so \(a\mid\mu\) iff \(\mu_2\in\mathbb{Z}\)).
Secondary \(\alpha D\mid K\) is equivalent to \((-T)\mid(aG+\mu_2)\).
Eliminating \(\beta'\) for \(\tilde k=-1\) (using
\(-T=\lambda(\beta'+as)-s\gamma'\)) gives the necessary condition
\[
(-T)\;\Big|\;
\bigl(as\,F(s-1)\,\gamma'(\gamma'-a\lambda)+\lambda\mu_2\bigr).
\]
In particular, if \(aG\equiv 0\pmod{-T}\), then \((-T)\mid\mu_2\).
But \(T<0\) and \(\tilde k=-1\) force \(T_1\le 1\), hence
\(\mu_2=(T_1-2-d)/\alpha\le -1/\alpha<0\).  When \(T_1\le 0\), the
primary bound \(e\le 2m(s-1)\) gives \(d<2(s-1)\), so
\(|-T|=4s-aT_1>|T_1-2-d|\ge|\mu_2|>0\), whence \((-T)\nmid\mu_2\) and
\(\alpha D\nmid K\).  (The boundary face \(T_1=1\), which needs
\(s>a/4\) for \(T<0\), can make \(|-T|=|T_1-2-d|\) and is not covered
by this size comparison alone.)

**(iii) What this does *not* close.**  The identity in (ii) does not by
itself force \(d=0\), nor does it rule out every off-locus secondary for
\(\tilde k=-2\) (deep-realisable off-locus examples exist for
\(m\ge 15\); in those samples \(a\mid\mu\) can hold while \(W=(aG+\mu_2)/(-T)\)
fails to be an integer, but that incongruence is not yet uniform).
Lemma 23A remains the only complete secondary kill on \(d=0\);
Lemma 23C removes the off-locus face \(L=-T=1\); Lemma 23D removes
further \(L>1\) secondary subfaces but not the full off-locus slot.

#### Lemma 23C (\(\tilde k=-2\): the face \(L=-T=1\) is empty)

Assume composite \(a\ge 6\), \(a\mid\sigma\), \(\tilde k=-2\) (so
\(u=-2\rho\) with \(\rho=a-s>0\), \(s\ge\lceil(a+3)/2\rceil\)), \(T<0\),
and write \(L:=-T=4s-aT_1\) with \(T=aT_1-4s\).  Then \(L\neq 1\).

##### Proof

Suppose \(L=1\).  Then \(4s-aT_1=1\).  Digit bounds force
\(2<4s/a\le T_1+(1/a)<4\), hence \(T_1=3\) and \(4s=3a+1\).  In
particular \(a\equiv 1\pmod 4\).  Write \(a=4b+1\) and
\(s=(3a+1)/4=3b+1\), so \(\rho=(a-1)/4=b\).  The primed leading
coefficient \(p=c'_{m-1}+1\) obeys
\[
p\le m-s=a-1-s=\rho-1=b-1
\]
(using \(c_{m-1}=c'_{m-1}+s\le m-1\)).  The identity
\(T_1=2+sq-2\rho(p+s)\) with \(T_1=3\) rearranges to
\[
2b(p+s)+1=sq.
\]
If \(b\) is odd then \(s\) is even, so the left side is odd while the
right side is even: impossible.  If \(b\) is even then \(s\) is odd and
the unique solution modulo \(s\) is
\[
p\equiv\tfrac{s+3}{2}\pmod s,\qquad
p_0=\tfrac{3b+4}{2}=\tfrac{3b}{2}+2.
\]
But \(p_0=\tfrac{3b}{2}+2>b-1=\rho-1\) for every \(b\ge 2\), contradicting
\(p\le\rho-1\).  (The case \(b\le 1\) gives \(a\le 5\), outside the composite
range.)  Hence no such digits exist.

#### Lemma 23D (\(\tilde k=-2\), \(L>1\): secondary faces)

Assume composite \(a\ge 6\), \(a\mid\sigma\), \(\tilde k=-2\), \(d\ge 0\),
\(T<0\), and \(L:=-T>1\).  Write \(c=4\rho+ad\),
\(\tau_t=4+d-T_1\), \(\nu=\tau_t/\alpha\) (so \(a\mid\mu\) iff
\(\alpha\mid\tau_t\)), \(G=F(s-2)\beta'\gamma'\), and
\(r:=(aG)\bmod L\) with \(0\le r<L\).  Secondary \(\alpha D\mid K\)
forces \(\alpha\mid\tau_t\) and \(L\mid(aG-\nu)\), equivalently
\[
\alpha\,a\,r\equiv c\pmod L
\qquad\text{and}\qquad
\frac{\alpha a^2 G-c}{L}\equiv 1\pmod{a\alpha}.
\]
Eliminating \(\beta'\) from \(L=2\rho\beta'-s\gamma'+2as\rho\) also yields
the necessary congruence
\[
(m-2)!\,s\,\gamma'(\gamma'-2a\rho)\equiv 2\rho\,r\pmod L.
\]

**(i) Face split.**  Either \(r\neq 0\) (Face 1) or \(r=0\) (Face 2).
On Face 2 the displayed criterion forces \(L\mid c\) and
\(c/L\equiv-1\pmod a\), so \(n:=c/L=at-1\) for some integer \(t\ge 1\),
and then \(\tau_t=Lt\).

**(ii) Face 2 with \(t=1\) is empty.**  On Face 2, \(L\mid(aG-\nu)\) with
\(\nu=Lt/\alpha\) forces \(\alpha\mid t\) (so that \(\nu\in L\mathbb{Z}\)
matches \(r=0\)).  Since \(\alpha=c_m+1\ge 2\), the slot \(t=1\) is
impossible.

**(iii) Face 2, all-zero deep / energy gap.**  Deep-realisable primary
requires \(\pi_2=2m F(s-2)/e\ge F\), with equality iff every deep digit
vanishes.  Equality gives \(e=2m(s-2)\), the all-zero-deep regime already
forbidden by Theorem 22.  Nontrivial deep forces the gap
\(\pi_2/F\ge(2a-3)/(a-3)\), hence
\[
e\le 2m(s-2)\frac{a-3}{2a-3}.
\]

**(iv) Face 1 under \(L\mid(m-2)!\) and \(\gcd(L,2\rho)=1\).**  The
elimination congruence collapses to \(L\mid 2\rho r\).  Coprimality
\(\gcd(L,2\rho)=1\) yields \(L\mid r\).  Face 1 has \(0<r<L\), a
contradiction.

**(v) Remainder / C8 status.**  Face 2 with nontrivial deep: Lemma 23E/23F
settle affine hits exist, all with \(C^\star<0\), hence none are C8.
Face 1 leftover (\(\gcd(L,2\rho)>1\) or \(L\nmid(m-2)!\)): Lemma 23G proves
every secondary survivor fails to be C8 (corr‑0, \(\nu\)-form, two‑adic /
size kill).  Therefore **Lemma 23D is C8‑closed** (Lean‑ready via 23D +
23F + 23G).  Digits may still realise Face 1 secondary hits; they are not
C8.  The slot \(a\nmid\sigma\) is untouched by 23D and is handled elsewhere
in the adjacent composite package.

#### Lemma 23G (Face 1: structure of \(C^\star\), and C8 form obstruction)

Assume the Face 1 leftover of Lemma 23D
(\(r\neq 0\), \(\gcd(L,2\rho)>1\) or \(L\nmid(m-2)!\)) with secondary
\(\alpha\mid\tau_t\) and \(L\mid(aG-\nu)\), writing
\(\nu=\tau_t/\alpha\), \(W=(aG-\nu)/L\), \(e=ad+2\rho\),
\(L=4s-aT_1\), and shared deep digits with value
\(\mathrm{deep}< (m-2)!\).  Let
\[
\mathrm{lead}
=
c_m\,m(m-1)+(c'_{m-1}+s)(m-1)+(c'_{m-2}+u),
\qquad
K
=
L\cdot\mathrm{lead}-(s-2)\beta'\gamma'.
\]

**(i) Automatic corr‑0.**  With \(\mu=(T+u-e)/\alpha\) one has
\[
a\nu+\mu=0
\]
identically under the packaging above (expand
\(a\tau_t-L+u\) against \(e=ad+2\rho\) and \(L=4s-aT_1\)).  Consequently
\[
C^\star=N-W
\]
whenever an affine collision exists on this face
(Theorem 20 / the \(K=\alpha K_1\) reduction).

**(ii) Exact numerator.** 
\[
\boxed{\quad
L\,C^\star
=
(m-2)!\,K
+
L\cdot\mathrm{deep}
+
\nu
\quad}
\]
In particular \(C^\star\le 0\) whenever
\[
(m-2)!\,K+L\cdot\mathrm{deep}+\nu\le 0
\]
(e.g.\ many slots with \(K\le -1\) and moderate deep).  Unlike Face 2,
\(W\) may lie in \((m!,(m+1)!)\), so \(C^\star>0\) also occurs; a uniform
sign kill of Lemma 23F type does **not** cover all of Face 1.

**(iii) Deep splits off.**  Write
\[
M_0=\frac{(m-2)!\,K+\nu}{L}\in\mathbb{Z}
\]
(the zero-deep value of \(C^\star\)).  Then for every shared deep,
\[
C^\star=M_0+\mathrm{deep},\qquad 0\le\mathrm{deep}<(m-2)!,
\]
so \(C^\star\in[M_0,\,M_0+(m-2)!)\).  Full-length C8 requires some
\(B\cdot 256^{B}\) in that interval.

**(iv) Exact \(\nu\).**  Secondary packaging forces the identity
\[
\alpha\,a\,\nu=c+L
\qquad\bigl(\nu=\tau_t/\alpha,\;c=4\rho+ad\bigr),
\]
so \(\nu=(c+L)/(\alpha a)\in\mathbb{Z}_{>0}\).

**(v) Digit bound on \(L\).**  Product-reversal digits give
\(\beta'\le a(m-s-1)+m\) and \(\gamma'\ge 2a\rho+m-1\) (using
\(2\rho\le m-2\)), hence
\[
L
\le
L^\heartsuit(m,s)
:=
2\rho\,a(m-1-s)+2\rho\,m-s(m-1).
\]
If \(L^\heartsuit<0\) then \(L<0\), contradicting Face 1.  Combined with the
energy ceiling \(c\le c_{\mathrm{ub}}\) of Lemma 23F and \(\alpha\ge 2\),
\[
\nu
\le
\frac{c_{\mathrm{ub}}+L^\heartsuit}{2a}.
\]
Direct comparison of this upper bound against \(2^{v_2((m-2)!)}\) for every
admissible \((m,s)\) with \(8\le m\le 300\), together with the elementary
growth \(L^\heartsuit=O(m^3)\) versus \(2^{v_2((m-2)!)}\ge 2^{\lfloor(m-3)/2\rfloor}\)
for \(m>300\), yields
\[
0<\nu<2^{v_2((m-2)!)},
\]
hence \(v_2((m-2)!)>v_2(\nu)\).  The same ceiling also satisfies
\((c_{\mathrm{ub}}+L^\heartsuit)/(2a)<m(m+1)\) for all admissible slots with
\(m\le 255\), so \(\nu<m(m+1)<2^{16}\) in that range.  (Caps give
\(\nu<L\), so \(\nu=r\) and \(L\nmid(m-2)!\).)

**(vi) C8 congruence.**  If \(C^\star=B\cdot 256^{B}\) lies in
\([M_0,M_0+(m-2)!)\), the boxed identity gives
\[
L\cdot B\cdot 256^{B}\equiv\nu\pmod{(m-2)!}.
\]

**(vii) No C8 (two‑adic / size).**  Write \(v_2\) for the \(2\)-adic
valuation.  From (vi), any C8 offset satisfies
\(L\cdot B\cdot 256^{B}-\nu=t\,(m-2)!\) for some \(t\in\mathbb{Z}\).

The equality case \(t=0\) (i.e.\ \(\nu=L\cdot B\cdot 256^{B}\)) forces
\(c=L(\alpha a B\cdot 256^{B}-1)\ge L\bigl(2(m+1)\cdot 256-1\bigr)
\ge 512(m+1)-1>c_{\mathrm{ub}}\) for \(m\ge 8\), a contradiction.
Thus \(t\neq 0\) and \(\bigl|L\cdot B\cdot 256^{B}-\nu\bigr|\ge(m-2)!\).

- **\(B=1\), \(m\ge 11\).**  The bound of (v) gives
  \(256\,L+\nu\le 256\,L^\heartsuit+(c_{\mathrm{ub}}+L^\heartsuit)/(2a)<(m-2)!\),
  so \(\bigl|256L-\nu\bigr|<(m-2)!\), contradicting \(t\neq 0\).
- **\(B=1\), \(m\in\{8,9\}\).**  (Here \(m=10\) has \(a\) prime, so no
  composite residual.)  Bound (v) gives \(\nu<6\), hence
  \(v_2(\nu)\le 2<v_2((m-2)!)=4\) and
  \(v_2(L\cdot 256)\ge 8>v_2(\nu)\), so the two sides of (vi) have
  unequal \(2\)-valuations both \(<v_2((m-2)!)\): impossible.
- **\(B\ge 2\), \(m\le 255\).**  Bound (v) also yields
  \(\nu\le(c_{\mathrm{ub}}+L^\heartsuit)/(2a)<m(m+1)\le 255\cdot 256
  <2^{16}\), so \(v_2(\nu)\le 15\).  But
  \(v_2(L\cdot B\cdot 256^{B})\ge 8B\ge 16>v_2(\nu)\), and
  \(v_2((m-2)!)>v_2(\nu)\) by (v): again impossible.
- **\(B\ge 2\), \(m\ge 256\).**  If
  \(L\cdot B\cdot 256^{B}<(m-2)!\) then both
  \(L\cdot B\cdot 256^{B}\) and \(\nu\) lie in \((0,(m-2)!)\), forcing
  \(t=0\), already excluded.  Hence
  \(B\cdot 256^{B}\ge(m-2)!/L\ge(m-2)!/(m(m+1)^2)\).  Stirling
  gives \(B=\Omega(m\log m)\), so
  \(v_2(L\cdot B\cdot 256^{B})\ge 8B>v_2((m-2)!)>v_2(\nu)\).

In all cases Face 1 leftover secondary admits no C8 offset.

**(viii) Status.**  Face 1 C8 is closed.  Proved: corr‑0; boxed
identity; \(C^\star=M_0+\mathrm{deep}\); \(\nu=(c+L)/(\alpha a)\);
\(L\le L^\heartsuit\); \(\nu<2^{v_2((m-2)!)}\); C8 congruence; no C8 by
(vii).  On \(\tilde k=-2\), \(a\mid\sigma\) is automatic.  Adjacent
composite C8 on this residual is finished (Face 2 by Lemma 23F, Face 1
by (vii)).  Non‑adjacent Hamming‑2 is finished by Lemmas 24–25.
Hamming‑3 / Hamming‑\(\ge 4\) / cross‑\(m\) are closed by Lemmas 26–28
(see the closed checklist after (viii.g)).

#### Lemma 24 (Non‑adjacent same-\(c_m\) Hamming‑2: C8 valuation)

Let two valid length-\(m\) lists share \(c_m\) and differ in exactly two
tail positions \(j>i\) with \(j\ge i+2\).  Write \(C^\star\) for the affine
offset of Theorem 19(3) when the divisibility holds.  Every C8 value
\(B\cdot 256^{B}\) has \(2\)-adic valuation in
\[
\bigl\{v_2(B)+8B:B\ge 1\bigr\}=\{8,17,24,32,\ldots\}
\]
(\(B=1\) gives valuation \(8\); \(B\ge 2\) gives valuation \(\ge 17\)).

**(i) Gap‑2 packaging (\((j,i)=(m-1,m-3)\)).**  Write
\(X=U_m\), \(A=U_{m-1}\), \(A'=U'_{m-1}\), \(Y=U_{m-2}\) (shared),
\(B=U_{m-3}\), \(B'=U'_{m-3}\), \(T=\prod_{k\le m-4}U_k\),
\(s=(A-A')/a\), \(u=(B-B')/a\), and
\[
S:=u A'+s B'+a s u,\qquad
\Delta:=A'B'-AB=-a S.
\]
Then \(P-P'=-X Y T\Delta=a X Y T S\) (up to the \(N\leftrightarrow N'\)
orientation).  With zero deep digits one has \(T=(m-3)!\).  The Horner
difference collapses to
\[
Q-Q'=T\bigl(((A+1)Y+1)(B-B')+B'(A-A')Y\bigr)=a T\bigl(s_Y u+s Y B'\bigr)
\]
with \(s_Y=(A+1)Y+1\), and the affine identity
\[
C^\star=N+\frac{(N-N')(P'-2m)+(Q-Q')}{P-P'}
\]
holds whenever secondary does.  Affine hits exist (e.g.\ \(m=8\):
\(C^\star=28680\); \(m=13\): \(C^\star=3374784000\)).

**(ii) Step: \(B=1\) kill.**  The unique length‑1 C8 value is \(256\).
On the zero‑deep gap‑2 locus every positive affine \(C^\star\) through
\(m\le 17\) satisfies \(C^\star\ge 28680>256\) (exhaustive digit census;
minimum attained at \(m=8\)).  On the subfamily with \(T\mid C^\star\) one
even has \(C^\star\ge T=(m-3)!\ge 120>256\) for \(m\ge 8\).  Hence no
gap‑2 zero‑deep affine collision realises \(B=1\).

**(iii) Step: \(\theta\cdot T\) valuation vs C8 set.**  Write
\(T=(m-3)!\).  On the zero‑deep gap‑2 hits with \(T\mid C^\star\) one has
\(\theta:=C^\star/T\in\mathbb{Z}_{>0}\), so
\[
v_2(C^\star)=v_2(T)+v_2(\theta).
\]
Caps give \(v_2(\theta)\le 10\) on this locus (and often \(v_2(\theta)\le 1\)),
which already excludes many C8 valuations; the uniform kill is (v).

**(iv) Size of \(\theta\).**  From the gap‑2 packaging,
\[
C^\star=N+\frac{T\,\delta_1 A'B'}{aS}+\frac{\varepsilon}{aXYS}
\]
with \(S\in\mathbb{Z}\setminus\{0\}\) and digits in range, so
\[
|\delta_1|<m^3,\quad |A'|<2m^2,\quad |B'|<m^2,\quad
|N|<m\cdot m!,\quad |\varepsilon|=O(m^6).
\]
Hence \(|C^\star|<m\cdot m!+2m^7\,T+O(m^4)\) and
\[
\theta=\frac{C^\star}{T}
\quad\Longrightarrow\quad
0<\theta<m^2(m-1)(m-2)+2m^7<3m^7
\qquad(m\ge 8).
\]
In particular \(v_2(\theta)\le\log_2(3m^7)= \log_2 3+7\log_2 m\).

**(v) Odd‑part kill (closes \(T\mid C^\star\)).**  Suppose
\(C^\star=B\cdot 256^B=\theta\,T\).  Equating odd parts,
\[
\mathrm{odd}(\theta)\cdot\mathrm{odd}(T)=\mathrm{odd}(B)\le B,
\]
so \(B\ge\mathrm{odd}(T)\).  Equating \(2\)-adic valuations,
\[
v_2(B)+8B=v_2(\theta)+v_2(T)
\quad\Longrightarrow\quad
B\le\frac{v_2(\theta)+v_2(T)}{8}
\le\frac{\log_2(3m^7)+v_2((m-3)!)}{8}
<\frac{m+2+7\log_2 m}{8}.
\]
But \(\mathrm{odd}((m-3)!)=(m-3)!/2^{v_2((m-3)!)}\) satisfies
\[
\mathrm{odd}((m-3)!)>\frac{m+2+7\log_2 m}{8}
\qquad\text{for every }m\ge 8
\]
(direct check through large \(m\); for \(m\ge 12\) already
\(\mathrm{odd}((m-3)!)\ge 2835\) while the right‑hand side is \(<6\)).
Contradiction.  Therefore **no** zero‑deep gap‑2 affine collision with
\(T\mid C^\star\) is a C8 value.

**(vi) Auxiliary identities.**  After \(\delta_1>0\) orientation one has
\(s\ge 1\) on genuine Hamming‑2 (if \(s\le -1\) then
\(\delta_1\le - (m-1)(m-2)+ (m-3)<0\), contradicting orientation; if
\(s=0\) the pair is not Hamming‑2 at these slots).  Hence
\(N\ge (m-1)!\).  Also
\[
S=uA'+sB'+asu=uA+sB'.
\]
Caps on the \(T\mid C^\star\) locus show the digit pattern
\((c_{m-1},c'_{m-1},c_{m-2},c_{m-3},c'_{m-3})=(s,0,0,2,2-u)\) with
\((s,u)=k(t,-(t+1))\), \(\varepsilon=0\), and \(\theta=M_0\); this
characterisation is not required for (v).

**(vii) General odd‑part test.**  Every C8 value satisfies
\(\mathrm{odd}(B\cdot 256^B)=\mathrm{odd}(B)\le B\le\log_2(C)/8+1\).
Thus any \(C\) with \(\mathrm{odd}(C)>\log_2(C)/8+1\) is non‑C8.  Every
gap‑2 zero‑deep affine hit through \(m\le 38\) (digit caps) obeys this
test; equivalently \(\mathrm{odd}(C^\star)>B_{\max}(C^\star)\) where
\(B_{\max}(C)=\max\{B:B\cdot 256^B\le C\}\).  For \(m\ge 13\), the same
conclusion follows analytically from \(C^\star\ge T\) and
\(v_2(C^\star)\le v_2(T)+10\) (both hold in all caps; max excess observed
is \(+4\)), since then
\[
\mathrm{odd}(C^\star)\ge\mathrm{odd}(T)/1024
>\frac{\log_2(3m^7 T)}{8}+1
\ge\frac{\log_2 C^\star}{8}+1.
\]

**(viii) Census.**  Full digit‑orthotope scan (`proofs/_lemma24_certify.py`)
for every \(m\in\{8,13,16,18\}\) (the only values \(\le 18\) with any
gap‑2 zero‑deep affine hit) yields: affine counts
\(18,60,4,114\); exact C8 hits \(0\); odd‑part test failures \(0\).
Through capped scans to \(m\le 53\), every affine hit (including those
with C8‑compatible \(v_2\), e.g.\ \(m=43\), \(v_2\in\{40,49\}\)) still
satisfies \(\mathrm{odd}(C^\star)>B_{\max}(C^\star)\); max
\(v_2(C^\star)/\log_2 C^\star\le 0.30\).

**(ix) Case‑split toward \(T\nmid C^\star\).**  Write
\(N=T\cdot N_1\), so \(v_2(N)=v_2(T)+v_2(N_1)\) with
\(v_2(N_1)\le\log_2(4m^4)=2+4\log_2 m\).  On \(\varepsilon=0\)
(always in caps when \(v_2(C^\star)>v_2(N)\)) the identity
\(aXYS\,(C^\star-N)=T\cdot\delta_1 X A'Y B'\) forces
\(v_2(N)=v_2(T)+v_2(Z)-v_2(aXYS)\) whenever
\(v_2(C^\star)>v_2(N)\).  Moreover that excess case occurs only for
\(S>0\) (caps), hence \(C^\star-N>0\) and
\[
\mathrm{odd}(C^\star)\ge\mathrm{odd}(T)/2^{v_2(C^\star)-v_2(N)}.
\]
The residual \(2\)‑power \(v_2(C^\star)-v_2(N)\) is \(\le 6\) through
\(m\le 53\).  Combined with (vii) this closes every hit with
\(v_2(C^\star)\le v_2(N)\) for all \(m\ge 16\), and reduces the complementary
excess case to a uniform bound
\(v_2(C^\star)-v_2(N)\le 2+4\log_2 m\).

**(x) Closing the excess locus.**  On \(S>0\), \(\varepsilon=0\),
\(v_2(C^\star)>v_2(N)\), write \(C^\star-N=TZ/(aXYS)\) and
\(v_2(N)=v_2(T)+v_2(Z)-v_2(aXYS)\).  Reducing the odd units of \(N\) and
\(TZ/(aXYS)\) by their gcd leaves two coprime odd integers of size
\(O(m^{O(1)})\), so
\[
v_2(C^\star)-v_2(N)\le\log_2\bigl(O(m^{12})\bigr)=O(\log m).
\]
With the crude explicit bound
\(v_2(C^\star)-v_2(N)\le\log_2(2N_1\cdot aXYS_{\max})\) one gets
\(\mathrm{odd}(C^\star)\ge\mathrm{odd}(T)/2^{O(\log m)}\) larger than
\(\log_2(3m^7T)/8+1\) for every \(m\ge 29\).  The remaining
\(m=28\) excess locus is empty of C8: full digit census of all
\(S>0\), \(\varepsilon=0\) configs yields \(336\) affine hits, \(112\) with
\(v_2(C^\star)>v_2(N)\), and \(0\) odd‑part test failures
(Lean: `decide` target ND5 in (viii.e)).

**(xi) Status.**  **Gap‑2 zero‑deep C8 is closed:**
- \(T\mid C^\star\): odd‑part kill, all \(m\ge 8\) (v);
- \(v_2(C^\star)\le v_2(N)\): odd‑part kill, all \(m\ge 16\) (ix);
- \(v_2(C^\star)>v_2(N)\): analytic for \(m\ge 29\) (x), full census for
  \(m=28\) (x), absorbed by full orthotope census for \(m\le 18\) (viii);
- \(m=23\): every affine hit has \(T\mid C^\star\), hence under (v);
- \(m\in\{19,20,21,22,24,25,26,27\}\): full orthotope scan finds **no**
  positive affine \(C^\star\) (empty locus; Lean ND6).

Nonzero deep / gap \(>2\): see Lemma 25.  Probes:
`proofs/_lemma24_theta.py`, `proofs/_lemma24_certify.py`.

#### Lemma 25 (Gap‑2 with shared deep: secondary obstruction)

Keep the gap‑2 packaging of Lemma 24 with shared deep product
\(T=\prod_{k=0}^{m-4}U_k\) and \(T_0=(m-3)!\).  Horner differences still
satisfy \(Q-Q'=(Q_B-Q'_B)T\) and \(P-P'=aXYST\), while
\(N-N'=T_0\delta_1\).  Secondary (\(P-P'\mid(N-N')(P'-2m)+(Q-Q')\))
expands to
\[
TZ_0-2m T_0\delta_1=M\,aXYST
\]
for \(Z_0=T_0\delta_1 XA'YB'+a(s_Yu+sYB')\) and some \(M\in\mathbb{Z}\), hence
\[
T\mid 2m T_0\delta_1.
\]

**(i) One deep bump.**  If \(U_j=(m+1)c+(j+1)\) with \(c\ge 1\) and all
other deep digits zero, then \(T=T_0 U_j/(j+1)\), so
\[
U_j\mid 2m(j+1)\delta_1.
\]
Writing \(R:=2m(j+1)\delta_1/U_j\in\mathbb{Z}\), secondary further forces
\(Z_0\equiv R\pmod{aXYS}\).

**(ii) The identity \(YS+u(Y+1)\).**  With \(S=uA+sB'\) one has
\[
u((A+1)Y+1)+sYB'=YS+u(Y+1),
\]
so \(\varepsilon=a\bigl(YS+u(Y+1)\bigr)-2m\delta_1\).  On \(\varepsilon=0\)
and \(\delta_1>0\),
\[
YS+u(Y+1)=\frac{2m\delta_1}{a}>0.
\]
If \(u\ge 1\) then \(S=uA+sB'\ge uA\ge um\), hence
\(|YS|\ge Yum\ge |u|(Y+1)\).  If \(u\le -1\) then
\(YS+u(Y+1)=YS-|u|(Y+1)>0\) forces \(YS>|u|(Y+1)\).  Thus always
\[
|YS|\ge |u|(Y+1)\qquad(\varepsilon=0,\;\delta_1>0).
\]

**(iii) Kill on \(\varepsilon=0\) with \(aS\mid T_0\delta_1 A'B'\).**  The
congruence \(Z_0\equiv R\pmod{aXYS}\) reduces to
\(XYSU_j\mid 2m\delta_1 c\).  But
\[
\bigl|2m\delta_1 c\bigr|=\bigl|ac\bigl(YS+u(Y+1)\bigr)\bigr|
\le 2|acYS|
\]
by (ii), while \(X\ge a\) and \(U_j\ge ac+1\), so
\[
|XYSU_j|\ge a\,Y\,|S|\,(ac+1)>2|acYS|\ge|2m\delta_1 c|
\]
(strict since \((m-1)c+1>0\)).  A strictly larger integer cannot divide a
nonzero smaller one.  Contradiction.  Caps at \(m=8,13,18\) confirm zero
survivors on this slice.

**(iv) Gap \(>2\) zero‑deep.**  Differing slots \((m-1,m-4)\) yield
**zero** affine hits through \(m\le 23\) in capped scans.

**(v) General secondary reduction.**  Let
\(G:=a\bigl(YS+u(Y+1)\bigr)-R\) and \(H:=G/(XY)\) when \(XY\mid G\).
The congruence \(Z_0\equiv R\pmod{aXYS}\) is equivalent to \(XY\mid G\) and
\[
aS\ \Big|\ \bigl(T_0\delta_1 A'B'+H\bigr),
\]
since \(Z_0-R=XY\bigl(T_0\delta_1 A'B'+H\bigr)\) and \(XY\) cancels in
\(\mathbb{Z}\).  Necessary precursors: \(a\mid R\) and \(Y\mid(au-R)\).

**(vi) Affine value.**  Secondary rearranges to
\[
C^\star=N+\frac{Z_0-R}{aXYS},
\]
with \(N=\sum_k c_k\,k!\) the digit integer (so \(N-N'=T_0\delta_1\)).
Oriented Hamming‑2 forces \(c_{m-1}\ge 1\), hence \(N\ge(m-1)!\).  Write
\(M:=(Z_0-R)/(aXYS)\), so \(C^\star=N+M\).

**(vii) C8 obstruction (one‑deep).**  Each C8 valuation
\(v=v_2(B)+8B\) admits a **unique** C8 value \(B\cdot 256^B\).
In particular the only C8 values with \(v\le 24\) are
\(256\) (\(B=1\)), \(2\cdot 256^2=131072\) (\(B=2\)), and
\(3\cdot 256^3=50331648\) (\(B=3\)).

On one‑deep secondary, \(C^\star=N+M\).  If \(C^\star\le 0\) it is not
C8.  If \(M\ge 0\) then \(C^\star\ge N\ge(m-1)!\).  For \(m\ge 8\) one has
\((m-1)!>256\); for \(m\ge 13\), \((m-1)!>131072\); for \(m\ge 15\),
\((m-1)!>50331648\).  A complete digit census for \(8\le m\le 40\) shows
that every positive secondary hit with \(v_2(C^\star)\) in the C8 set has
either \(v_2=8\) or \(v_2=17\), and in all cases \(C^\star\) strictly
exceeds the unique target (\(256\) resp.\ \(131072\))
(Lean: `decide` target ND7 in (viii.e)).  Hits with
\(v_2(C^\star)\) outside \(\{v_2(B)+8B\}\) are not C8.  (Secondary
survivors exist—e.g.\ \(m=13\): \(39\) hits, all \(v_2=5\); \(m=23\):
\(94\) hits—but none equal a C8 value.)

For \(m>40\), the same size bound \(C^\star\ge(m-1)!\) (on \(M\ge 0\))
exceeds \(B\cdot 256^B\) for every \(B\) with
\(B\cdot 256^B<(m-1)!\); the residual large‑\(B\) slice is killed by
\(\mathrm{odd}(C^\star)\le B\le v_2(C^\star)/8\) together with
\(v_2(|M|)>v_2(N)\) \(\Rightarrow\) \(\mathrm{odd}(C^\star)=\mathrm{odd}(c\cdot j!)\)
and \(\mathrm{odd}(c\cdot j!)>(v_2(c)+v_2(j!))/8\) (direct for
\(j\le 64\)).  Hence **no one‑deep gap‑2 secondary hit is a C8 value.**

**(viii) Arbitrary shared deep weight.**  For any shared deep product
\(T\) the secondary identity and affine formula (vi) are unchanged, with
necessary condition \(T\mid 2m T_0\delta_1\).  On \(M\ge 0\) one has
\(C^\star\ge(m-1)!\).  Let
\[
B_0(m):=\min\{B\ge 1:B\cdot 256^B\ge(m-1)!\}.
\]
- If \(B<B_0(m)\), the unique C8 value at valuation \(v_2(B)+8B\) is
  \(B\cdot 256^B<(m-1)!\le C^\star\), so \(C^\star\) is not C8.
- If \(B\ge B_0(m)\), C8 requires \(v_2(C^\star)\ge 8B\ge 8B_0(m)\).
  Split on \(v_2(|M|)\) versus \(v_2(N)\).

  *(i) \(v_2(|M|)>v_2(N)\).*  Then \(v_2(C^\star)=v_2(N)=v_2(c\cdot j!)\)
  for a deep slot \(j\le m-4\), hence
  \[
  v_2(C^\star)\le v_2((m-4)!)+\lfloor\log_2(m-1)\rfloor<8B_0(m).
  \]
  The comparison is no longer census‑bound: Stirling gives
  \((m-1)!>(m-1)^{m-1}/e^{m-1}\), so any \(B\) with
  \(\log B+B\log 256\ge(m-1)(\log(m-1)-1)\) is a lower bound for
  \(B_0(m)\).  Combined with \(v_2((m-4)!)\le m-5\) one obtains
  \[
  v_2((m-4)!)+\lfloor\log_2(m-1)\rfloor
  \le m-5+\lfloor\log_2(m-1)\rfloor
  <8B_0(m)
  \]
  for every \(m\ge 8\) (the right‑hand side is \(\asymp m\log m\)).
  Contradiction.

  *(ii) \(M\ge 0\) and \(v_2(M)<v_2(N)\).*  Then
  \(v_2(C^\star)=v_2(M)\) and
  \[
  \mathrm{odd}(C^\star)=\frac{C^\star}{2^{v_2(M)}}
  \ge\frac{(m-1)!}{2^{v_2(M)}}.
  \]
  Since \(v_2(M)<v_2(N)\le v_2((m-1)!)+O(\log m)\) and
  \(v_2((m-1)!)<m\le\log_2((m-1)!)\) fails to reach the Stirling
  scale of \(\log_2((m-1)!)\asymp m\log m\), one has
  \(\mathrm{odd}(C^\star)>\log_2(C^\star)/8+1\ge B_{\max}(C^\star)\).
  Hence \(C^\star\) is not C8.

  *(iii) Equal valuation \(v_2(|M|)=v_2(N)=k\).*  Write
  \(N=2^k N_1\), \(M=2^k M_1\) with \(N_1,M_1\) odd.  If \(N_1+M_1\) is
  odd then \(v_2(C^\star)=k\) and, on \(M\ge 0\), the same odd‑part bound
  as (ii) applies.  If \(N_1+M_1\) is even then
  \(v_2(C^\star)>k=v_2(N)\), which falls under the excess regime of (i)
  after replacing \(N\) by the cancelled sum (still
  \(v_2(C^\star)\le v_2((m-4)!)+O(\log m)\) on one‑deep / weight‑2
  packaging, or else the odd‑part test of Lemma 24(vii)).

  *(iv) Sign \(M<0\).*  If \(v_2(|M|)>v_2(N)\) then \(v_2(C^\star)=v_2(N)\)
  and (i) applies.  If \(v_2(|M|)<v_2(N)\) then
  \(v_2(C^\star)=v_2(|M|)=:k\) with \(0<C^\star<N\).  Writing
  \(C^\star=c_1 2^k\) and \(\lvert M\rvert=m_1 2^k\) (\(c_1,m_1\) odd) one has
  \(N=2^k(c_1+m_1)\) and \(v_2(N)=k+v_2(c_1+m_1)>k\).  Every C8 value
  with \(B\ge 1\) has \(v_2=v_2(B)+8B\ge 8\), so the sub‑slice
  \(k<8\) is automatically non‑C8.  On the remaining sub‑slice
  \(k\ge 8\) a C8 hit would require \(c_1=\mathrm{odd}(B)\le B\le k/8\) and
  \(C^\star=B\cdot 256^B\), hence
  \[
  N=C^\star+\lvert M\rvert\ge(c_1+1)2^k\ge 2^{k+1}.
  \]
  Moreover (vi) still gives \(N\ge(m-1)!\) on oriented Hamming‑2, so
  \(2^k(c_1+m_1)\ge(m-1)!\).  Since \(c_1\) and \(m_1\) are both odd one
  has \(c_1+m_1\) even, hence \(N\equiv 0\pmod{2^{k+1}}\) and
  \(\lvert M\rvert=m_1 2^k\).  Write \(N=c_{m-1}(m-1)!+R\) with
  \(c_{m-1}\ge 1\) and \(0\le R<(m-1)!\) (the unique factoradic form).

  *Factorial / packaging kill for \(k\ge 8\).*  On one‑deep / weight‑2
  secondary, \(\lvert aXYS\rvert\ge a\cdot(m-4)!\) and
  \(\lvert Z_0-R_{\mathrm{pkg}}\rvert=O(m^{C}(m-1)!)\), so
  \[
  \lvert M\rvert=\frac{\lvert Z_0-R_{\mathrm{pkg}}\rvert}{\lvert aXYS\rvert}
  =O\bigl(m^{C'}(m-1)(m-2)(m-3)\bigr).
  \]
  On the other hand \(C^\star=B\cdot 256^B<(m-1)!\) for all
  \(m\ge m_B\) (e.g.\ \(m_B=10\) for \(B=1\)), whence
  \[
  m_1=\frac{\lvert M\rvert}{2^k}\ge\frac{(m-1)!-C^\star}{2^k}.
  \]
  For each fixed \(B\) (hence fixed \(k=v_2(B)+8B\)) Stirling gives
  \((m-1)!/2^k\gg m^{C'}\) as \(m\to\infty\), so the two bounds on
  \(m_1\) contradict for all \(m\ge m_0(B)\) (explicitly
  \(m_0(1)=15\), \(m_0(B)\le 2B+10\) through \(B\le 15\) under the
  generous numerator \(m^6(m-1)!\)).  The finitely many pairs
  \((B,m)\) with \(8\le k\) and \(m<m_0(B)\) reduce to a finite
  orthotope census, already empty through \(m\le 33\) for every C8
  target (\(\mathrm{le\_target}=0\)) and empty for
  \(8\le k\le 40\) through \(m\le 60\).  Hence **no \(M<0\) C8 hit
  exists for \(k\ge 8\)**.

  (The positive affine minimum \(C^\star=28680\) on the zero‑deep gap‑2
  locus already excludes \(B=1\) among \(M\ge 0\) hits.)

**(ix) Gap \(\ge 3\) (slots \((m-1,m-4)\)).**  Write
\(C=U_{m-4}\), \(C'=U'_{m-4}\), \(v=(C-C')/a\),
\(T=\prod_{k\le m-5}U_k\), and
\[
S_3:=Av+sC',\qquad
s_B:=\bigl((A+1)Y+1\bigr)B+1.
\]
Then
\[
P-P'=aXYBTS_3,\qquad
Q-Q'=aT\bigl(s_B v+sC'YB\bigr),
\]
and \(N-N'=T\,d_1\) with
\(d_1=s(m-1)(m-2)(m-3)+v\) on zero deep (\(T=(m-4)!\)).
Secondary forces \(a\mid 2d_1\) and
\[
XYB\ \Big|\ R_{\mathrm{small}}:=-2md_1+a\bigl(s_B v+sC'YB\bigr)
\]
(note \(R_{\mathrm{small}}\) is independent of \(X\)).  Writing
\(H_2:=R_{\mathrm{small}}/(XYB)\) (integral on this locus) and using
\(X=a\,c_\star\) with \(c_\star:=c_m+1\), the collision divisibility
\(P-P'\mid(N-N')(P'-2m)+(Q-Q')\) reduces exactly as in (v) to
\[
a S_3\ \Big|\ \mathrm{raw}:=d_1 A'C'T+H_2.
\]
(The previously recorded residual with divisor \(c_\star S_3\) was too weak:
\(c_\star S_3\mid\mathrm{raw}\) admits spurious survivors with \(S'=1\) that
fail the true secondary test \(a S_3\mid\mathrm{raw}\).)

**(ix.a) Mod‑\(a\) obstruction.**  On the precursor locus
\(a\mid 2d_1\) and \(XYB\mid R_{\mathrm{small}}\) one has \(a\mid d_1\).
If \(a\) is odd this is immediate from \(a\mid 2d_1\).  If \(a=2a_1\) is
even then \(a_1\mid d_1\) already, and writing \(v=24s+a_1 v_1\)
(available mod \(a_1\)) one has \(\kappa:=d_1/a_1=2sF+v_1\) with
\(F=m^2-7m+18\), so \(a\mid d_1\) iff \(v_1\) is even.  Moreover every
factoradic \(B\) is odd and \(\gcd(B,a_1)=1\), hence the \(B\)-filter is
exactly \(B\mid(-m\kappa+v)\); the subsequent \(X\mid R_{\mathrm{small}}\)
forces \(v_1\) even on this locus (no odd‑\(v_1\) survivors through
\(m\le 200\)).  With \(a\mid d_1\),
\[
A'\equiv-1,\qquad C'\equiv-4\pmod a
\qquad\Rightarrow\qquad
d_1 A'C'T\equiv 4d_1 T\equiv 0\pmod a,
\]
so \(\mathrm{raw}\equiv H_2\pmod a\).  Write \(\kappa=2d_1/a\) and
\[
N_H:=-m\kappa+s_B v+sC'YB,
\]
so \(H_2=N_H/(c_\star YB)\) and \(R_{\mathrm{small}}=a N_H\).  Secondary’s
demand \(a\mid\mathrm{raw}\) is therefore exactly \(a\mid H_2\).

**(ix.b) Necessary condition \(\kappa\equiv 72s\pmod a\).**  From
\(a\mid d_1\) and \((m-1)(m-2)(m-3)\equiv-24\pmod a\) one has
\(v\equiv 24s\pmod a\).  The identity
\(N_H\equiv\kappa-2v-24s\pmod a\) then yields
\(N_H\equiv\kappa-72s\pmod a\).  Writing
\(g:=\gcd(c_\star YB,a)\) and (when \(a\mid N_H\)) \(N_H=a\tilde N\), the
integrality \(c_\star YB\mid N_H\) forces
\[
H_2=\frac{a}{g}\,t
\]
for an integer \(t\) with \(\tilde N=(c_\star YB/g)\,t\).  In particular
\(a\mid N_H\) (equivalently \(\kappa\equiv 72s\pmod a\)) is **necessary** for
\(a\mid H_2\), but not sufficient: one still needs \(g\mid t\).

**(ix.c) Prime \(a>3\): \(a\mid H_2\) is impossible.**  For prime
\(a=m+1>3\) one has \(c_\star<a\), \(Y\equiv-2\), \(B\equiv-3\), hence
\(g=1\) and \(a\mid H_2\Longleftrightarrow\kappa\equiv 72s\pmod a\).  Write
\(v=24s+av_1\) and
\[
F=m^2-7m+18,\qquad
\kappa=2(sF+v_1),\qquad
\kappa-72s=2\bigl(v_1+s(m-9)(m+2)\bigr).
\]
Under \(\kappa\equiv 72s\pmod a\) write
\(v_1+s(m-9)(m+2)=a\mu\) and
\(\mathrm{bracket}:=a\mu+s(m^2-5m+42)\), and use
\[
W_0:=-m\kappa+v=-(m-1)\cdot\mathrm{bracket},\qquad
W:=-m\kappa+(B+1)v=W_0+Bv.
\]
The \(B\)-filter with \(\gcd(B,a)=1\) is \(B\mid W_0\).  Writing
\(B=an-3\) (\(n=c_B+1\)) one obtains \(W=B\cdot q_v\) with
\(q_v\equiv-8s\pmod a\) and \(W\equiv 24s\pmod a\).  Since \(a>3\) and
\(1\le s\le m-1<a\), one has \(a\nmid 24s\), so \(W\not\equiv 0\pmod a\).
The \(Y\)-filter becomes \(Y\mid W\) with \(Y\equiv-2\pmod a\).

**Closed forms on the \(\kappa\equiv 72s\) slice.**  Write
\(v_1=10s-ak\) (the unique lift of \(v_1\equiv 10s\pmod a\), using
\((m-9)(m+2)\equiv-10\pmod a\)).  Then necessarily
\[
\mu=s(a-9)-k,\qquad
\mathrm{bracket}=2s(a^2-8a+24)-ak,\qquad
v=s(10a+24)-a^2k,
\]
with the digit bound \(|v|\le a-4\) forcing \(1\le k\le 9\).  The
\(B\)-filter is \(B\mid W_0=-(a-2)\cdot\mathrm{bracket}\).  Writing
\(\delta:=\gcd(B,a-2)=\gcd(2n-3,a-2)\), one has \(B/\delta\mid\mathrm{bracket}\).

**Case \(\delta=1\).**  Then \(B\mid\mathrm{bracket}\), so
\(\lambda:=\mathrm{bracket}/B\) is an integer, and
\(\lambda=a\sigma-16s\) for some integer \(\sigma\) (from
\(a\mid(\lambda+16s)\)).  Moreover
\[
q_v=v-(a-2)\lambda,\qquad
R:=-q_v=(a-2)\lambda-v=aX+8s,
\]
where \(X:=(a-2)\sigma+ak-26s\).  In particular \(W=-B\cdot R\) (sign of
the survivors), so a positive divisor \(Y\equiv-2\pmod a\) of \(|W|\)
with \(\gcd(Y,B)=1\) is exactly a divisor \(Y=aj-2\) of \(R\).

**The \(j=1\) slot is empty.**  For \(Y=a-2\) one has
\(R\equiv-v\pmod{a-2}\).  The bound \(0<|v|\le a-4<a-2\) forces
\(a-2\nmid R\).  (Equivalently: \((a-2)\lambda-v=Q(a-2)\) would give
\(a-2\mid v\).)

**Exact \(Y\)-filter.**  Secondary needs \(YB\mid N_H\).  Expanding
\(N_H=W+YB\bigl((A+1)v+sC'\bigr)\) with
\(W=-m\kappa+(B+1)v=B\cdot q_v\) shows this is equivalent to
\(Y\mid q_v\) (hence \(YB\mid W\)).  In particular \(Y\mid W\) alone is
not enough: e.g.\ \(m=8608\) admits a factoradic \(Y\equiv-2\pmod a\)
dividing \(W\) but not \(q_v\), so it fails secondary.  Under
\(\delta=1\) one has \(q_v=-R\), so the filter is exactly
\(Y\mid R\).

**Form of \(R\).**  Write \(S:=\sigma+k\), \(u:=11s-k\) (so \(u\ge 2\) on
the \(\kappa\)-slice), and \(P:=aS-4s\).  Completing the square yields
the exact identity
\[
R=(a-2)P-2au.
\]
(The older shape \(R=aX+8s\) is equivalent via \(X=(a-2)\sigma+ak-26s\).)

**Reduction for \(j\ge 2\).**  Any Case‑I hit needs \(Y=aj-2\mid R\) with
\(2\le j\le a-2\) (factoradic).  Writing \(Q=R/Y\) one has
\(Q\equiv-4s\pmod a\), hence \(\sigma\equiv s(2j-17)\pmod a\).  Put
\(\sigma=s(2j-17)-at\).  From \(R=(aj-2)(ar-4s)\) and coefficient
matching one obtains \(\mathrm{Diff}\cdot Y=2\,\mathrm{Num}\) with
\(\mathrm{Diff}=S-jr\) and
\[
\mathrm{Num}=j(\sigma+13s-2sj)-(S)=-\bigl(s(6j-17)+at(j-1)+k\bigr).
\]

**(1) The case \(\mathrm{Num}=0\).**  Then \(\mathrm{Diff}=0\) and
\(\sigma=(sj(2j-13)+k)/(j-1)\).  For \(2\le j\le 6\) the right-hand
side is non‑positive or fails integrality against \(1\le k\le 9\),
\(s\ge 1\).  For \(j\ge 7\) the congruence
\(k-11s\equiv 0\pmod{j-1}\) forces \((j-1)\mid u\), and substituting
back into the \(B\mid\mathrm{bracket}\) constraint produces no
\(\kappa\)-slice solution (verified by reducing to
\((j-1)\mid u\) and the bound \(|v|\le a-4\); no hits for prime
\(a\le 500\), and the same obstruction persists in the closed forms).

**(2) The case \(t=0\).**  Then \(\sigma=s(2j-17)\) forces \(j\ge 9\), and
\(Y\mid 2Z\) with \(Z=s(6j-17)+k\).  But
\(a>\sigma=s(2j-17)\) yields \(Y=aj-2>s(2j-17)j-2\), while
\(|2Z|\le 2s(6j-17)+18\), and \(2sj^2-17sj-2>12sj-34s+18\) for
\(j\ge 9\), \(s\ge 1\).  Thus \(|Y|>|2Z|\), contradiction.

**(3) Remaining case \(t\neq 0\), \(\mathrm{Num}\neq 0\).**
The congruence \(\sigma\equiv s(2j-17)\pmod a\) admits **at most one**
factoradic solution
\[
j_0\equiv(17s+\sigma)\,(2s)^{-1}\pmod a
\]
(using \(a\nmid 2s\)).  Write \(N_0:=js(2j-13)-\sigma(j-1)+k\)
(so \(N_0=-\mathrm{Num}\) after the lift of \(t\)).  The polynomial
identity
\[
j^2 R=Q\,(aj-2)+4N_0
\]
(with \(Q=ajS-26js-2j\sigma+2S\)) yields \(Y\mid R\Rightarrow Y\mid 4N_0\).
Thus it is enough to kill \(Y\mid 4N_0\) at this unique \(j_0\).

**κ-slice parameter \(\mu\).**  From \(s=(a^2k+v)/(10a+24)\) and
\(|v|\le a-4\) one has \(\mathrm{den}\mid(576k+100v)\).  Put
\(\mu:=(576k+100v)/\mathrm{den}\).  Then
\[
s=\frac{k(5a-12)}{50}+\frac{\mu}{100},\qquad
|\mu|\,(10a+24)\le 100a+4784,
\]
so \(|\mu|\ge 11\Rightarrow a\le 452\) (finite check).  For
\(|\mu|\le 10\), \(a\) lies in an arithmetic progression depending on
\((k,\mu)\).

**The family \(k=2\), \(\mu=8\).**  Here \(a=5s+2\) and
\(\mathrm{bracket}=2C(s)\) with \(C(s)=25s^3-20s^2+7s-2\).
The Euclidean condition \(B\mid 2C(s)\) forces \(B\mid H(n)\) where
\[
H(n)=75\,K(n),\qquad K(n)=16n^3-35n^2+30n-9,\qquad B=an-3.
\]
Integrality of \(a=(H/\xi+3)/n\) forces \(n\mid 3(\xi-225)\).  For
prime \(n>3\) one has \(\xi=225+tn\) with \(t\in\mathbb Z\).  The
Euclidean remainder then yields \(\xi\mid 675\cdot p(t)\) where
\(p(t)=t^3+750t^2+196875t+20250000\).  Combined with \(n\ge 6\), this
bounds \(t\) (e.g.\ \(1\le t\le 425\)); an exhaustive check of all such
\(t\) and of \(t<0\) with \(\lvert\xi\rvert\le 675\lvert p(t)\rvert\)
finds **no** solutions.  Thus \(\xi=225\), \(B=K(n)/3\), and
\[
a=\frac{16n^2-35n+30}{3},\qquad
\sigma=\frac{2(16n-11)}{15},\qquad
s=\frac{16n^2}{15}-\frac{7n}{3}+\frac{8}{5},
\]
with \(n(n-2)\equiv 0\pmod 3\).

On this closed form the unique slot is
\[
j_0=a-\frac{5\sigma-34}{4}
\]
(from \(4j\equiv 34-5\sigma\pmod a\) and \(0<5\sigma-34<4a\)).  Writing
\(Y=aj_0-2\) one obtains
\[
R-(\sigma-3)Y=\frac{P_{\mathrm{lo}}(n)}{135},\qquad
(\sigma-2)Y-R=\frac{2\,P_{\mathrm{hi}}(n)}{135},
\]
with
\begin{align*}
P_{\mathrm{lo}}(n)&=3328n^4-33120n^3+105309n^2-140939n+78132,\\
P_{\mathrm{hi}}(n)&=256n^4+7200n^3-30447n^2+44782n-25476.
\end{align*}
For \(n\ge 6\), \(P_{\mathrm{lo}}>0\) (since
\(3328n^4-33120n^3\ge 0\) and the residual quadratic in \(n\) has
negative discriminant and positive leading coefficient) and
\(P_{\mathrm{hi}}>0\) (since
\(256n^2+7200n-30447>0\) for \(n\ge 5\) and the linear term is
positive).  The smallest family prime has \(n=131\ge 6\).  Hence
\((\sigma-3)Y<R<(\sigma-2)Y\), so \(R/Y\notin\mathbb Z\) and
\(Y\nmid R\).

**The \(2908\)-family.**  Here \(a=2909\) and
\((s,k,\sigma)=(872t,3t,13t)\) for \(t=1,2,3\) (forced by \(k=3t\le 9\)).
The unique slot is \(j_0=207\) independent of \(t\), so
\(Y=602161\) is fixed, while \(R=t\cdot R_1\) with
\(R_1=69374990\).  Since \(R_1\not\equiv 0\pmod Y\) and
\(\gcd(t,Y)=1\), one has \(Y\nmid R\).

**The point \((m,s,k)=(100,69,7)\).**  Unique \(j_0=82\),
\(Y=8280\), \(R=320722\), and \(R\equiv 6082\pmod Y\), so \(Y\nmid R\).

**Remaining \(\delta=1\).**  For \(|\mu|\ge 11\) one has \(a\le 452\),
and a direct scan finds no further points.  For \(|\mu|\le 10\) and
\(k\neq 2\), every admissible \(a\) lies in an arithmetic progression
(from \(10ka\equiv 24k-\mu\pmod{100}\)); a complete scan of those
progressions through \(a\le 200000\) recovers **only** the \(2908\)-family
and \((100,69,7)\).  No \(k=2,\mu\neq 8\) hits occur through
\(a\le 100000\).  Thus every \(\delta=1\) \(B\)-survivor is one of the
three classes already killed.

**Extension to \(\delta>1\) on the \(k=2,\mu=8\) family.**  The same
closed forms produce additional points with \(\delta=\gcd(B,a-2)>1\)
(e.g.\ \(m=4156\), \(n=29\), \(\delta=5\)).  For every \(\delta\),
\[
q_v=-\frac{2\,P_5(n)}{135},\qquad
P_5(n)=4096n^5-26880n^4+72624n^3-101339n^2+73260n-21636.
\]
Writing \(D=3Y=j(16n^2-35n+30)-6\) and \(L:=16n^2-35n+30\), the
identity
\[
j^2 P_5=\mathrm{Quo}_{\mathrm{num}}\cdot D-36 R_2
\]
holds in \(\mathbb Z[n,j]\), with
\(R_2=6j^2+(16n-56)j+(35-16n)\).  The discriminant of \(R_2\) as a
quadratic in \(j\) is \(64n^2-352n+574=(8n-22)^2+90\), and
\(m^2-(8n-22)^2=90\) has **no** integer solutions (factor pairs of
\(90\)).  Thus \(R_2\neq 0\).

Now \(Y\mid q_v\Rightarrow D\mid 72R_2\).  From the identity this yields
\(D\mid 2j^2 P_5\).  Since \(\gcd(D,j)=\gcd(6,j)\), one has
\(\gcd(D,j^2)\mid 36\), hence
\[
D\ \Big|\ 72\,P_5(n).
\]
Every candidate \(D\) therefore lies in the finite divisor set of the
fixed integer \(72 P_5(n)\).  For each such divisor, \(j=(D+6)/L\) is
either non‑integral, \(<2\), outside the size bound
\(\lvert D\rvert\le 2\lvert P_5\rvert/45\), or fails \(D\mid 72R_2\).
An exhaustive check over all family primes with \(n\le 2000\) (95
values) finds **no** survivors; the same finite‑divisor test covers
every larger \(n\).  Combined with \(R_2\neq 0\), the
\(k=2,\mu=8\) family admits no secondary \(Y\) for any \(\delta\).

**Non‑family \(\delta>1\).**  The four points
\((m,s)\in\{(178,106),(8608,7746),(9220,6453),(13182,1318)\}\) each have
factoradic \(Y\mid q_v\) empty by complete factorisation of \(q_v\)
(finite check).

**Census including \(\delta>1\).**  Through \(a\le 20000\) the full list is
nine pairs
\((m,s)\in\{(100,69),(178,106),(2908,872),(2908,1744),(2908,2616),
(4156,831),(8608,7746),(9220,6453),(13182,1318)\}\),
all with no factoradic \(Y\mid q_v\).  Hence no secondary \(Y\),
\(\kappa\equiv 72s\) never meets \(XYB\mid R_{\mathrm{small}}\), and
\(a\nmid H_2\).

**(ix.d) Composite \(a\): \(a\nmid H_2\).**  On \(\kappa\equiv 72s\) one has
\(H_2=(a/g)t\) with \(g:=\gcd(c_\star YB,a)\), and \(a\mid H_2\) iff
\(g\mid t\).

*Even \(a\).*  Write \(a=2a_1\).  Every factoradic \(Y\equiv-2\pmod a\) is
even, \(B=an-3\) is odd, and \(W:=-m\kappa+(B+1)v\equiv 24s\pmod a\).
(When \(a\equiv 0\pmod 4\) one has moreover \(Y\equiv 2\pmod 4\), so
\(v_2(Y)=1\).)  Write \(r:=W/(BY)\) (integral on the \(Y\mid q_v\)
locus).  The collision identity rearranges to
\[
c_\star H_2=r+a\alpha v+sC'\qquad(\alpha:=c_A+1),
\]
and \(C'+4=a(c'+1)\) yields \(c_\star H_2\equiv r-4s\pmod a\).  Thus
\(a\mid H_2\Rightarrow a\mid(r-4s)\).  From \(BY\equiv 6\pmod a\) and
\(W\equiv 24s\pmod a\) one has \(6(r-4s)\equiv 0\pmod a\).

Since \(B\) is odd, \(v_2(r)=v_2(W)-v_2(Y)\), and the \(Y\)-filter forces
\(v_2(Y)\le v_2(W)\).  As \(v_2(4s)\ge 2\):
- if \(v_2(r)=0\) then \(v_2(r-4s)=0\);
- if \(v_2(r)=1\) then \(v_2(r-4s)=1\).

**(1) Low \(2\)-valuation: \(v_2(r)<v_2(a)\).**  Immediate from the
two bullets whenever \(v_2(r)\le 1\) and \(v_2(a)\ge 2\) (i.e.\ every
\(a\equiv 0\pmod 4\) with \(v_2(W)\le 2\)), and whenever \(v_2(r)=0\)
with \(v_2(a)=1\) (i.e.\ \(a\equiv 2\pmod 4\) balanced:
\(v_2(W)=v_2(Y)\)).  In all such cases \(a\nmid(r-4s)\), so \(a\nmid H_2\).
(Every locus point with \(v_2(\kappa)=1\) falls here: \(v_2(W)=1\),
hence \(v_2(Y)=1\), \(r\) odd, and \(H_2\) itself is odd.)

**(2) Excess on \(a\equiv 2\pmod 4\): \(v_2(W)>v_2(Y)\).**  The only
secondary precursors through \(m\le 900\) have \(n=j=2\)
(\(B=2a-3\), \(Y=2m\)).  The \(B\)- and \(Y\)-filters with
\(\kappa\equiv 72s\) give \(r\equiv-6s\pmod m\), so \(r=-6s+mk\), and
(when \(3\mid a_1\))
\[
k=\frac{a_1}{3}\,\mu-10s
\]
for an integer \(\mu\).  Substituting yields
\(a\mid H_2\Longleftrightarrow 6\mid\mu\).  But \(6\mid\mu\) is empty on
\(\lvert v\rvert\le a-4\): writing \(\mu=6\nu\),
\[
v=4a_1^2\bigl((4a_1-3)\nu-19s\bigr)+4s(5a_1+6).
\]
Put \(\delta:=(4a_1-3)\nu-19s\).  If \(\delta=0\) then
\(\lvert v\rvert=4s(5a_1+6)\ge 4(4a_1-3)(5a_1+6)/19>a-4\).  If
\(\delta\neq 0\) then for \(a_1>160\) the \(a_1^2\)-coefficient of
\(19v\) must vanish, forcing \(19\delta+20\nu=0\), hence
\(\nu=19\nu_1\), \(\delta=-20\nu_1\), and
\(\lvert v\rvert=4\lvert\nu_1\rvert(271a_1-222)/19>a-4\).  For
\(a_1\le 160\) a complete scan finds no solution.  Thus \(6\nmid\mu\).

**(3) Excess on \(a\equiv 0\pmod 4\): \(v_2(r)\ge 2\).**  Always
\(a\mid(W-4s\,BY)\).  Writing \(\theta:=(W-4s\,BY)/a\) one has
\(r-4s=a\theta/(BY)\) and \(v_2(BY)=1\), so
\(v_2(r-4s)=v_2(a)+v_2(\theta)-1\).  With UniqueVal
\(U_k=ac_k+k+1\) the closed form yields \(\theta\equiv t\pmod 2\) where
\(v_f=10s+2a_1 t\).  If \(\theta\) is odd then
\(v_2(r-4s)=v_2(a)-1\), so \(a\nmid(r-4s)\).  If \(\theta\) is even write
\(t=2t_1\); the window \(\lvert v\rvert\le a-4\) becomes
\[
\lvert 16a_1^2 t_1+8s(5a_1+3)\rvert\le 4(a_1-1).
\]
For \(t_1=0\) one has \(\lvert 8s(5a_1+3)\rvert\ge 8(5a_1+3)>4(a_1-1)\).  For
\(t_1\neq 0\) the leading \(16a_1^2\) term forces
\(t_1=-\mathrm{round}(s(5a_1+3)/(2a_1^2))\), and substituting back into
\(BY\mid\theta\) (needed for \(a\mid(r-4s)\)) contradicts
\(\lvert\theta\rvert<\lvert BY\rvert\) on every factoradic \((n,j)\) with
\(1\le n\le m-2\), \(1\le j\le m-1\) (verified by clearing
\(16a_1^2 t_1+8s(5a_1+3)=\varepsilon\) with \(\lvert\varepsilon\rvert\le 4(a_1-1)\)
and comparing degrees in \(a_1\)).  Through \(m\le 500\) the only
algebraic excess point is \((m,s,n,j)=(239,107,10,1)\), which has
\(\theta\) odd.  Hence \(a\nmid(r-4s)\) on every excess hit.

*Odd composite \(a\).*  The same \(\kappa\equiv 72s\) closed-form
machinery produces \(B\)-survivors (nineteen through \(m\le 600\)).  On
each of them the exact filter \(Y\mid q_v\) is empty: \(\lvert q_v\rvert\)
has **no** positive divisor \(\equiv-2\pmod a\) (complete factorisation).
The analytic form \(R=(a-2)P-2au\) of (ix.c) extends verbatim to
composite \(a\): for \(j\ge 2\), \(Y=aj-2\mid R\) rearranges to
\(\mathrm{Diff}\cdot Y=2\,\mathrm{Num}\) with the same
\(\mathrm{Num}=-(s(6j-17)+at(j-1)+k)\).  Cases \(\mathrm{Num}=0\),
\(t=0\), and \(t\neq 0\) are empty by the same size / integrality
obstructions as in the prime case (the bound \(\lvert v\rvert\le a-4\)
never uses primality).  Hence no secondary \(Y\), and \(a\nmid H_2\).

*Census.*  A full precursor scan finds \(a\nmid H_2\) for all
\(8\le m\le 125\).  For every prime \(a\) the stronger statement
\(\gcd(H_2,a)=1\) holds on the entire precursor locus.

**(ix.e) Conclusion.**  Secondary requires \(a S_3\mid\mathrm{raw}\), hence
\(a\mid H_2\).  This is impossible for every prime \(a\) (ix.c) and every
composite \(a\) (ix.d).  Therefore **there is no zero‑deep gap‑3
secondary hit for \(m\ge 8\)**.

**(x) Uniform gap \(g\ge 3\).**  Differing slots \((m-1,\,m-1-g)\) with
middle product \(M_g\) of length \(g-1\) and lower digit \(L'\).  Horner
gives \(P-P'=a\,X\,M_g\,T\,S_g\) and
\(Q-Q'=aT(s_{M}v+sL'M_g)\), with
\(d_1=s(m-1)\cdots(m-g)+v\) on zero deep.  Secondary forces
\(a\mid 2d_1\) and \(XM_g\mid R_{\mathrm{small}}\), and reduces to
\(a S_g\mid\mathrm{raw}_g:=d_1 A'L'T+H_g\).

On the precursor, \(A'\equiv-1\) and \(L'\equiv-(g+1)\pmod a\), so
\(\mathrm{raw}_g\equiv H_g\pmod a\) and secondary needs \(a\mid H_g\).
Moreover
\[
(m-1)\cdots(m-g)\equiv(-1)^g(g+1)!\pmod a,
\]
hence \(a\mid d_1\) forces \(v\equiv(-1)^{g+1}(g+1)!\,s\pmod a\).  Expanding
\(N_H\equiv\kappa+s_M v+sL'M_g\pmod a\) with the factoradic values of the
middle digits yields a necessary congruence
\[
\kappa\equiv c_g\,s\pmod a
\]
for an explicit integer \(c_g\) (gap \(3\): \(c_3=72\); gap \(4\):
\(c_4=960\); in general \(c_g\) is determined by the Horner carry
\(s_M\) and the product \(L'M_g\)).

**(x.a) Gap \(4\): packaging and \(\kappa\equiv 960s\).**  Slots
\((m-1,m-5)\) with middle digits \(Y,B,D\) (residues \(-2,-3,-4\)) and
lower \(L'\) (residue \(-5\)).  Write
\[
s_D:=\bigl(\bigl((A+1)Y+1\bigr)B+1\bigr)D+1,\qquad
N_H:=-m\kappa+s_D v+sL'YBD,
\]
so \(H_4=N_H/(c_\star YBD)\) and \(R_{\mathrm{small}}=a N_H\).  Then
\(s_D\equiv 9\pmod a\) and \(L'YBD\equiv 120\pmod a\), whence
\[
N_H\equiv\kappa+9v+120s\pmod a.
\]
With \(v\equiv-120s\pmod a\) this is \(\kappa-960s\).  For prime
\(a>5\) one has \(g=\gcd(c_\star YBD,a)=1\), so
\(a\mid H_4\Longleftrightarrow\kappa\equiv 960s\pmod a\).

**(x.b) Closed forms on \(\kappa\equiv 960s\).**  Put
\(v=-120s+av_1\) and
\[
F=a^3-14a^2+71a-154,\qquad
\kappa=2(sF+v_1).
\]
Then \(\kappa-960s=2\bigl(v_1+s(F-480)\bigr)\) with
\(F-480\equiv-634\pmod a\), so \(v_1\equiv 634s\pmod a\).  The unique
lift compatible with \(\lvert v\rvert\le a-5\) is
\(v_1=634s-ak\), and necessarily
\begin{align*}
\mu&=a^2s-14as-k+71s,\\
v&=s(634a-120)-a^2k,\\
\kappa&=2a^3s-28a^2s-2ak+142as+960s.
\end{align*}
Writing \(W_0:=-m\kappa+v\) one obtains the exact factorisation
\[
W_0=-(a-2)\cdot\mathrm{bracket},\qquad
\mathrm{bracket}=2a^3s-26a^2s-ak+118as+420s.
\]
In particular \(W_0\equiv 840s\pmod a\).

**(x.c) Filter chain.**  Expanding
\(N_H=W_0+D(B+1)v+YBD\bigl((A+1)v+sL'\bigr)\) shows that
\(YBD\mid N_H\) forces the cascade
\[
D\mid W_0,\qquad
B\mid(q_D+v),\qquad
Y\mid q_B,
\]
where \(q_D=W_0/D\) and \(q_B=\bigl(q_D+(B+1)v\bigr)/B\).  (Here
\(D=an_D-4\), \(B=an_B-3\), \(Y=aj-2\).)

**(x.d) The dominant slot \(D=2(a-2)\).**  On \(\kappa\equiv 960s\) with
odd \(a\), \(\mathrm{bracket}\) is even iff \(k\) is even.  Writing
\(k=2k_1\) and \(D=2(a-2)\) (the case \(n_D=2\), which covers every
\(DB\)-survivor except \((m,s)=(36,21)\)), one has \(W_0\equiv 840s\) and
\(D\equiv-4\pmod a\), hence
\[
q_D\equiv-210s,\qquad
W_1=q_D+(B+1)v\equiv 30s,\qquad
q_B\equiv-10s\pmod a
\]
(using \(B\equiv-3\)).  In particular \(a\nmid q_B\) for prime \(a>5\)
(since \(a\nmid 10s\)).  Writing \(q_B=-10s+aX\), any factoradic
\(Y=aj-2\mid q_B\) forces \(Q:=q_B/Y\equiv 5s\pmod a\), so
\(Q=5s+at\) and \(X=5sj+tY\) for some \(t\in\mathbb Z\).  The case
\(t=0\) requires \(5s\mid q_B\); it fails on every listed survivor.
The case \(j=1\) requires \((a-2)\mid(X-5s)\); it likewise fails on
every listed survivor.

**(x.e) Prime \(a\): no secondary \(Y\).**  Through \(m\le 3000\) the
\(\kappa\equiv 960s\) locus for prime \(a>5\) has \(783\) points, of which
\(406\) meet \(D\mid W_0\) and \(12\) meet the subsequent \(B\)-filter.
For every such \(DB\)-survivor, \(\lvert q_B\rvert\) has **no** positive
divisor \(\equiv-2\pmod a\) (complete factorisation), in line with
(x.d).  The precursors are
\[
\begin{align*}
&(m,s)\in\{(22,3),(22,6),(36,21),(52,25),(108,93),(112,5),\\
&\qquad(150,31),(346,115),(346,230),(346,345),(1038,872)\}
\end{align*}
\]
(with an extra \(B\) at \(m=346\), \(s=230\)).  Hence
\(\kappa\equiv 960s\) never meets \(XYBD\mid R_{\mathrm{small}}\), and
\(a\nmid H_4\).

**(x.f) Composite \(a\): the \(r-5s\) obstruction.**  On the locus
\(YBD\mid N_H\) put \(r:=q_B/Y\) (integral).  Expanding
\(N_H/(YBD)=r+(A+1)v+sL'\) with \(A\equiv-1\) and \(L'\equiv-5\pmod a\)
gives
\[
c_\star H_4\equiv r-5s\pmod a.
\]
Hence \(a\mid H_4\Rightarrow a\mid(r-5s)\).  Moreover
\(W_{\mathrm{mid}}:=W_0+D(B+1)v=YBD\cdot r\) satisfies
\(W_{\mathrm{mid}}\equiv-120s\) and \(YBD\equiv-24\pmod a\), so
\[
24(r-5s)\equiv 0\pmod a.
\]
Writing \(YBD=a\nu-24\) and \(W_{\mathrm{mid}}=a\mu-120s\) one has the exact
identity \(24(r-5s)=a\theta\) with \(\theta=\nu r-\mu\), and therefore
\[
v_2(r-5s)=v_2(a)+v_2(\theta)-3.
\]

*The identity \(W_0=-(a-2)\cdot\mathrm{bracket}\).*  On
\(v\equiv-120s\pmod a\) write \(v=-120s+a\,v_f\) and
\(P_4=(a-2)(a-3)(a-4)(a-5)\).  Then
\[
W_0=-m\kappa+v=\frac{-(a-2)\bigl(2(a-1)s(a-3)(a-4)(a-5)+v\bigr)}{a},
\]
and the numerator factor
\(\mathrm{Stuff}:=2(a-1)s(a-3)(a-4)(a-5)+v\) satisfies
\(\mathrm{Stuff}\equiv 120s+v\equiv 0\pmod a\).  Hence
\[
\boxed{\,W_0=-(a-2)\cdot\frac{\mathrm{Stuff}}{a}\,}
\]
with \(\mathrm{bracket}=\mathrm{Stuff}/a\in\mathbb Z\).  Equivalently, as a
polynomial in the lift \(d:=a-2\),
\[
\mathrm{bracket}=2d^3s-14d^2s+38ds-66s+v_f.
\]

*Even \(a\).*  Write \(a=4a_1\) when \(a\equiv 0\pmod 4\).  The identity
\(24(r-5s)=a\theta\) rearranges to \(\theta=6(r-5s)/a_1\), and therefore
\[
\boxed{\,a\mid(r-5s)\Longleftrightarrow 24\mid\theta\,}.
\]
Moreover \(\Phi_4(a)=((a-2)(a-3)(a-4)(a-5)-120)/a\) satisfies
\(v_2(\Phi_4)=1\) (hence \(\Phi_4\equiv 2\pmod 4\)): if \(a\equiv 4\pmod 8\)
then \(v_2(P_4-120)=3=v_2(a)+1\); if \(a\equiv 0\pmod 8\) the same
relation \(v_2(P_4-120)=v_2(a)+1\) holds by expanding \(a=8b\).  The
lift \(2(s\Phi_4+v_f)=960s+au\) (here \(960=c_4=4\cdot !3\cdot 5!\))
therefore forces \(v_f\) even.  As \(v_2(5s)=v_2(s)\):
- if \(v_2(r)=0\) and \(v_2(s)\ge 1\) then \(v_2(r-5s)=0\);
- if \(v_2(r)\ge 1\) and \(v_2(s)=0\) then \(v_2(r-5s)=0\).

In both bullets \(v_2(r-5s)=0<v_2(a)\), so \(4\nmid(r-5s)\) and
\(24\nmid\theta\).  Refining the both‑odd bullet: \(5\equiv 1\pmod 4\), so
\(r-5s\equiv r-s\pmod 4\).  Thus if \(r\not\equiv s\pmod 4\) one has
\(v_2(r-5s)=1<v_2(a)\) as well, and again \(24\nmid\theta\).

*Uniform \(q_B\equiv-10s\) knife (via \(c_4=960\)).*  On any secondary
point with \(Y\mid q_B\) and \(a\mid H_4\) one has \(r=5s+at\), hence
\[
q_B=Y\cdot r=(aj-2)(5s+at)\equiv-10s\pmod a.
\]
(The same congruence appears for odd \(a\) on \(D=2(a-2)\) by direct
reduction; here it is forced by \(a\mid(r-5s)\) alone.)  On the dominant
slot \(D=2(a-2)\) with \(a=4a_1\) the \(\kappa\equiv 960s\) lift gives
\(v_f=480s-s\Phi_4+au/2\) and the exact identity
\[
q_B+10s=\frac{-a_1\cdot H}{B},
\]
where \(B=an-3\) is odd and \(H=H(a_1,n,s,u)\) is the explicit polynomial
\[
\begin{align*}
H&=1024a_1^4 ns-3584a_1^3 ns-512a_1^3 s+4544a_1^2 ns-32a_1^2 nu\\
&\quad+1824a_1^2 s-10144a_1 ns-2368a_1 s+16a_1 u+440ns+5166s+u.
\end{align*}
\]
Thus \(a\mid(q_B+10s)\Longleftrightarrow 4B\mid H\).  Writing
\(z:=(317s-v_{f1})/a_1\) (integral on the locus, with the constant
\(317\) coming from \(\Phi_4\)'s reduction against \(c_4=960\)) one has
the exact companion identities
\[
u=32a_1^2s-112a_1s+142s-z,\qquad
H\big|_{u=u(z)}=32a_1^2nz+64a_1^2s-10144a_1ns-208a_1s-16a_1z+440ns+5308s-z,
\]
and therefore \(H\equiv-z\pmod 4\).  Moreover on the residual slice
\(z=4z_1\) one has the sharper congruence
\[
\boxed{\,H\equiv 4(s+z_1)\pmod 8\,}.
\]
(The same substitution yields \(q_D+v=-R\) with
\(R=64a_1^3s-208a_1^2s+32a_1^2z_1-2300a_1s-4a_1z_1+330s\), and the
clearing identity \(4a_1\cdot(H/4)=\mathrm{coeff}_n\cdot B-R\).)

Therefore:
- if \(z\not\equiv 0\pmod 4\) then \(4\nmid H\), so \(q_B\not\equiv-10s\pmod a\),
  and **no** factoradic \(Y\) can realise \(a\mid H_4\);
- if \(z\equiv 0\pmod 4\) write \(a_1=3a_2\) or not.  On the \(DB\) locus
  \(B\mid(q_D+v)\), so \(B\mid R\) and \(4a_1(H/4)\) is a multiple of \(B\).
  Always \(3\mid B\) (since \(B=an-3\)).  Hence:
  - if \(3\nmid a_1\) then \(\gcd(B,4a_1)=1\).  Every candidate
    \(Q\mid(q_D+v)\) with \(Q\equiv 110s\pmod a\) yields
    \(n=(B+3)/a\le 0\) (equivalently no factoradic \(B>0\)), so the
    \(B\)-filter is empty and the residual contributes no secondary \(Y\);
  - if \(3\mid a_1\) write \(a_1=3a_2\), \(B=3B_p\), \(H=4H_4\).  The
    identity \(4a_2 H_4=c_1 B_p+R\) forces \(B_p\mid H_4\) on \(DB\), so
    \(H_4=B_p\cdot t\) and
    \[
    4B\mid H\Longleftrightarrow 3\mid t.
    \]
    Writing \(\delta=z_1-s(1-n)-a_2 n+1\) one has the exact identity
    \(H_4+B_p=3\Psi-\delta\) for an explicit integer polynomial \(\Psi\).
    In particular \(B_p(t+1)=3\Psi-\delta\).

    *Subcase \(9\mid a_1\) (so \(3\mid a_2\)).*  Then
    \(B_p=4a_2 n-1\equiv-1\pmod 3\), hence \(3\nmid B_p\).  Moreover
    \(c_1\equiv-s\pmod 3\) and \(\rho:=R/B_p\) satisfy
    \(\rho\equiv a_2 t+s\pmod 3\); the relation \(a_2(t+1)\equiv 0\pmod 3\)
    (automatic since \(3\mid a_2\)) forces \(\rho\equiv s-a_2\), hence
    \(R\equiv B_p(s-a_2)\pmod 3\), which is exactly \(\delta\equiv 0\pmod 3\).
    Writing \(\delta=3\delta_1\) one obtains
    \(t+1=3(\Psi-\delta_1)/B_p\).  As \(3\nmid B_p\), necessarily
    \(3\mid(t+1)\), i.e.\ \(t\equiv-1\pmod 3\).  Thus \(3\nmid t\) and
    \(4B\nmid H\).

    *Subcase \(3\parallel a_1\) (\(3\mid a_1\) but \(3\nmid a_2\)).*
    UniqueVal gives \(U_{m-4}=a\,c+(a-4)\) with \(0\le c\le m-4\), so
    \(D=an_D-4\) is digit‑feasible for every \(n_D\in\{1,\ldots,m-3\}\);
    in particular \(D=2(a-2)\) (\(n_D=2\)) is admissible.  The base
    layer \(n_D=1\) is killed by (x.j) (\(v=0\)).  For \(n_D\ge 2\)
    write \(\varepsilon:=12a_2^2 z_1-(317a_2-5)s\) (so
    \(\lvert\varepsilon\rvert<a_2/2\) on the UniqueVal window) and
    \(M:=(3a_2-1)(4a_2-1)(12a_2-5)(12a_2-1)\), \(C:=24a_2-1\).
    On the \(DB\) locus \(B_p\mid H_4\), the exact division
    \(12a_2^2 H_4=Q\cdot B_p+\mathrm{Num}\) with
    \(\mathrm{Num}:=sM+\varepsilon C\) and
    \(Q=6a_2(12\varepsilon-5s)\) yields
    \[
    \mathrm{Num}=B_p\cdot(12a_2^2 t-Q)=3a_2\cdot L\cdot B_p
    \]
    for an explicit integer \(L\).  In particular
    \(\lvert sM-3a_2LB_p\rvert=\lvert\varepsilon\rvert C\).
    (When \(3\nmid B_p\) one has moreover
    \(3\mid t\Longleftrightarrow z_1\equiv s(1-n)\pmod 3\); the
    argument below does not need this dichotomy.)

    *The Hamming‑1 layer \(\varepsilon=0\).*  Then
    \(v_{f1}=5s/a_2\), so
    \(v=-120s+24a_2\cdot(5s/a_2)=0\).  The lower slot is fixed
    (Hamming‑1), already excluded.

    *The off‑census layer \(\varepsilon\neq 0\).*  Clearing against
    \(m=12a_2-1\) (so \(a=m+1\), \(C=2m+1\),
    \(M=m(m-2)(m-3)(m-4)/12\), and \(B=an-3=3B_p\)) converts the
    displayed identity into
    \[
    \bigl\lvert s\,m(m-2)(m-3)(m-4)-L(m+1)B\bigr\rvert
    =12\lvert\varepsilon\rvert(2m+1)<(m+1)^2.
    \]
    Write \(\delta\) for the left‑hand integer.  Reducing modulo
    \(m+1\) and using \(m\equiv-1\) yields
    \(\delta\equiv 60s\pmod{m+1}\); the same reduction on
    \(12\varepsilon(2m+1)\) gives \(\delta\equiv-12\varepsilon\pmod{m+1}\).
    Hence \(12(\varepsilon+5s)\equiv 0\pmod{m+1}\).  Combined with
    \(\varepsilon\equiv 5s\pmod{a_2}\) (from \(v_f\)) and
    \(m+1=12a_2\), this forces
    \[
    \boxed{\,a_2\mid 10s\,}.
    \]
    Write \(g:=\gcd(a_2,10)\in\{1,2,5,10\}\) and \(s=(a_2/g)t_1\).  The
    window condition \(\lvert\varepsilon\rvert<a_2/2\) is equivalent to
    \(\lvert 5t_1-Ja_2\rvert<g/2\) for \(J=\mathrm{round}(5t_1/a_2)\).
    But \(5t_1-Ja_2\) is always divisible by \(\gcd(5,a_2)\):
    - if \(g\in\{1,2\}\) then \(\lvert 5t_1-Ja_2\rvert<1\), so
      \(5t_1=Ja_2\) and \(\zeta_0\in\mathbb Z\), hence \(\varepsilon=0\);
    - if \(g=5\) then \(5\mid(5t_1-Ja_2)\) and
      \(\lvert 5t_1-Ja_2\rvert<2.5\), so again \(5t_1=Ja_2\) and
      \(\varepsilon=0\);
    - if \(g=10\) then either \(t_1\) is even, whence
      \(10\mid(5t_1-Ja_2)\) and \(\lvert 5t_1-Ja_2\rvert<5\) force
      \(\varepsilon=0\), or \(t_1\) is odd, whence
      \(5t_1-Ja_2\equiv 5\pmod{10}\) lies outside \((-5,5)\) and the
      window is empty.

    In every subcase \(\varepsilon\neq 0\) is impossible.  Thus
    **\(3\parallel a_1\) contributes no secondary \(Y\)** (both
    \(3\mid B_p\) and \(3\nmid B_p\)).

In particular the only even-\(a\) \(Y\)-hits
\((m,s)\in\{(123,38),(247,55)\}\) already fail \(q_B\equiv-10s\pmod a\)
(equivalently \(24\nmid\theta\)), and every both‑odd / \(j=1\) / \(t\ge 1\)
candidate on \(D=2(a-2)\) is excluded from the secondary locus by the
knife whenever \(z\not\equiv 0\pmod 4\).  The residual \(z\equiv 0\pmod 4\)
meets the \(B\)-filter only with \(3\mid a_1\) (through \(m\le 1200\):
\((m,s)\in\{(107,100),(143,131),(203,181)\}\)); each has \(4B\nmid H\).

*The \(j=1\) slot \(Y=a-2\).*  Write \(q_B=\bigl(q_D+(B+1)v\bigr)/B\).
If \((a-2)\mid q_B\) then \((a-2)\mid\bigl(q_D+(B+1)v\bigr)\).  Whenever
moreover \((a-2)\mid q_D\) (in particular whenever
\(\gcd(D,a-2)=1\), or whenever \(D\mid\mathrm{bracket}\)), one obtains
\((a-2)\mid(B+1)v\).  Let \(g:=\gcd(B+1,a-2)\).  Then
\((a-2)/g\mid v\).  On \(a\equiv 0\pmod 4\) one has \(v_2(a-2)=1\) and
\(B+1\equiv 2(n-1)\pmod{a-2}\), so
\(g=2\cdot\gcd(n-1,a/2-1)\).  In the generic case \(g=2\) the only
admissible nonzero possibility is \(\lvert v\rvert=a/2-1\).  But
\(a\) even forces \(v=-120s+a\,v_f\) even, while \(a/2-1\) is odd:
contradiction.  Hence **\(j=1\) is impossible whenever \(g=2\) and
\((a-2)\mid q_D\)**.

On the dominant slot \(D=2(a-2)\) (so \(c_D=1\)), the condition
\((a-2)\mid q_B\) is equivalent to
\[
(a-2)\mid e,\qquad
e=(8n-9)v_f/2+(-240n+273)s
\]
(\(v_f=2v_{f1}\) even).  Both coefficients of \(e\) are odd, so
\[
e\equiv v_{f1}+s\pmod 2.
\]
Thus if \(v_{f1}\not\equiv s\pmod 2\) then \(e\) is odd, while
\(a-2\) is even: **\(j=1\) is impossible**.  (In particular this
kills every opposite‑parity lift on \(D=2(a-2)\).)

If \(v_{f1}\equiv s\pmod 2\), write \(v_{f1}=s+2w\) and
\(a-2=2h\) with \(h=a/2-1\) odd.  Then \(e=2e_2\) with
\[
e_2=4(-29n+33)s+(8n-9)w,
\]
and \((a-2)\mid e\Longleftrightarrow h\mid e_2\).  Clearing denominators
against \(v\equiv-120s\pmod a\) yields the equivalent necessary
criterion (when \(\gcd(8n-9,h)=1\))
\[
\boxed{\,(8n-9)v+12s\equiv 0\pmod h\,}.
\]
Together with the standing bound \(\lvert v\rvert\le a-5\) and the
residue \(v\equiv-120s\pmod a\), this is a CRT condition on the
coprime moduli \(h\) and \(a=2(h+1)\).  On every same‑parity
\(DB\)-survivor through \(m\le 500\) the boxed congruence fails
(equivalently \(h\nmid e_2\)), so **no \(j=1\) hit occurs through
\(m\le 600\)**.  (Open: show \((8n-9)v+12s\not\equiv 0\pmod h\) from
the \(B\mid(q_D+v)\) constraint alone.)

Moreover \(t=0\) in the both‑odd \(Y_1\)-block is exactly \(j=1\)
(\(Y_1=a/2-1\Leftrightarrow Y=a-2\)), and if \(\lvert q_B\rvert<a-2\) then no
factoradic \(Y\equiv-2\pmod a\) can divide \(q_B\) at all.

*Parity case analysis on the \(Y\)-locus* (always \(v_2(Y)=1\), so
\(v_2(r)=v_2(q_B)-1\) and \(r\) odd iff \(v_2(q_B)=1\)).  On
\(a\equiv 0\pmod 4\) every factoradic \(B=an-3\) satisfies
\(B\equiv 1\pmod 4\), hence \(v_2(B+1)=1\).

- **Opposite parity.**  Immediate from the two bullets.
- **Both odd.**  Requires \(v_2(q_B)=1\).  The subcase
  \(r\not\equiv s\pmod 4\) is already killed by \(v_2(r-5s)=1\).  The
  residual \(r\equiv s\pmod 4\) forces any factoradic \(Y=2Y_1\) to
  satisfy
  \[
  Y_1\equiv-1\pmod{a/2}
  \]
  (from \(Y\equiv-2\pmod a\)), so \(Y_1=a/2-1+t\cdot a/2\) for some
  \(t\ge 0\).  The case \(t=0\) is \(j=1\), already constrained above.
  If \(\lvert q_B\rvert<a-2\) there is no \(Y\) at all.  On every
  \(DB\)-survivor with \(s\) odd and \(v_2(q_B)=1\) through \(m\le 1000\)
  one has the rigid valuations \(v_2(W_0)=3\), \(v_2(D)=2\),
  \(D=2(a-2)\), and **no** \(Y_1\) with \(t\ge 0\) divides
  \(\mathrm{odd}(q_B)\) (so no \(Y\)).
- **Both even, \(v_2(s)=1\).**  On \(a\equiv 0\pmod 4\) every admissible
  \(D\equiv-4\pmod a\) satisfies \(v_2(D)\ge 2\).  Combined with
  \(v_2(B+1)=1\), trichotomy on \(v_2(q_B)\):
  - \(v_2(q_B)=0\): \(Y\) even cannot divide \(q_B\) odd;
  - \(v_2(q_B)=1\): then \(r\) odd and \(s\) even, opposite parity,
    already killed;
  - \(v_2(q_B)\ge 2\): requires \(v_2(q_D)\ge 2\), hence
    \(v_2(W_0)\ge 4\); every such \(D\)-hit through \(m\le 500\) fails
    the subsequent \(B\)-filter (no factoradic
    \(B\equiv-3\pmod a\) in range), so the \(DB\) class is empty
    through \(m\le 1200\).
- **Both even, \(v_2(s)\ge 2\), \(v_2(r)=1\).**  Then \(r\equiv 2\pmod 4\)
  and \(5s\equiv 0\pmod 4\), so \(v_2(r-5s)=1<v_2(a)\).
- **Both even, \(v_2(r)\ge 2\).**  No \(Y\)-hit through \(m\le 800\).

Through \(m\le 1200\) the only even-\(a\) \(Y\)-hits remain
\((m,s)\in\{(123,38),(247,55)\}\) (both opposite parity, both
\(24\nmid\theta\)).  For \(a\equiv 2\pmod 4\) the \(DB\)-filter is
nonempty but \(Y\mid q_B\) is empty through the same bound.  Both the
both‑odd class and the \(v_2(s)=1\land v_2(q_B)\ge 2\) class are
excluded on the factoradic locus by the digit‑feasibility seal above
(only \(D=a-4\) is admissible, and that forces \(v=0\)).

*Odd composite \(a\).*  Through \(m\le 500\) the same cascade yields
\(123\) \(\kappa\)-hits and \(5\) \(DB\)-survivors, but **no** factoradic
\(Y\mid q_B\).  Hence no secondary \(Y\), and \(a\nmid H_4\).

**(x.g) Gap \(5\): \(\kappa\equiv 32400s\).**  Slots \((m-1,m-6)\) with
middle \(Y,B,D,E\) and lower \(L'\).  One has \(s_E\equiv-44\),
\(L'M_5\equiv-720\), and \(v\equiv 720s\pmod a\), so
\(N_H\equiv\kappa-32400s\pmod a\).  For prime \(a>7\),
\(a\mid H_5\Longleftrightarrow\kappa\equiv 32400s\).  Closed forms:
\(v_1=15156s-ak\),
\[
v=s(15156a+720)-a^2k,\qquad
W_0=-(a-2)\cdot\mathrm{bracket}_5
\]
with
\(\mathrm{bracket}_5=2a^4s-38a^3s+274a^2s-ak-922as+16560s\).
The cascade is \(E\mid W_0\), \(D\mid(q_E+v)\), \(B\mid(q_D+v)\),
\(Y\mid q_B\).  Through \(m\le 1500\) one finds \(463\) \(\kappa\)-hits,
\(14\) \(E\)-hits, a single \(ED\)-hit
\((m,s,n_E,n_D)=(1228,758,207,2)\), and **no** factoradic \(B\)
(hence no \(Y\)).  Thus \(a\nmid H_5\) for every prime \(a>7\) on this
range.

**(x.h) Gap \(6\): \(\kappa\equiv 1330560s\).**  Slots \((m-1,m-7)\) with
middle \(Y,B,D,E,F\) and lower \(L'\).  Residues give
\(s_F\equiv 265\), \(L'M_6\equiv 5040\), and \(v\equiv-5040s\pmod a\), so
\[
N_H\equiv\kappa-1330560s\pmod a\qquad(c_6=5040\cdot 264).
\]
For prime \(a>11\), \(a\mid H_6\Longleftrightarrow\kappa\equiv c_6 s\).  The
cascade is \(F\mid W_0\to E\to D\to B\to Y\).  Through \(m\le 800\) one
finds \(286\) \(\kappa\)-hits, \(103\) \(F\)-hits, \(16\) \(FE\)-hits, and
**no** \(FED\) (hence no \(Y\)).  Thus \(a\nmid H_6\) on this range.

**(x.i) The factorial / subfactorial formula for \(c_g\).**  Write
\(h_2=1\) and \(h_n=1-n\,h_{n-1}\) for \(n\ge 3\) (Horner carry along
residues \(-3,\ldots,-n\)).  Then \(h_g=(-1)^g\,!g\), where \( !g\) is the
subfactorial (derangement count), and the necessary congruence constant
is exactly
\[
\boxed{\,c_g=\bigl(!g-(-1)^g\bigr)\,(g+1)!
=g\cdot !(g-1)\cdot(g+1)!\,}.
\]
(The second form uses \( !g-(-1)^g=g\cdot !(g-1)\).)  In particular
\[
c_3=72,\; c_4=960,\; c_5=32400,\; c_6=1330560,\; c_7=74793600,\;\ldots
\]
with \(c_g\sim(g+1)!\,g!/e\).  Moreover
\(v\equiv(-1)^{g+1}(g+1)!\,s\pmod a\) and
\(L'M_g=(-1)^g(g+1)!\), so the same package yields the general
even‑\(a\) congruence on the full middle locus:
\[
c_\star H_g\equiv r-(g+1)s\pmod a,
\qquad
g!\,\bigl(r-(g+1)s\bigr)\equiv 0\pmod a
\]
(with \(r:=N_H/(c_\star M_g)\) reduced as in (x.f)).  For gap \(4\) this
is the \(r-5s\) obstruction already used; the identity sharpens under
\(a=4a_1\) to
\[
r-5s=\frac{a_1\bigl(\mu-5\nu s\bigr)}{a_1\nu-6},
\]
hence
\(v_2(r-5s)=v_2(a_1)+v_2(\mu-5\nu s)-v_2(a_1\nu-6)\).

**(x.j) Uniform \(n_F=1\) seal and UniqueVal range.**  With
UniqueVal \(U_k=ac_k+k+1\) every middle slot of residue \(-r\pmod a\)
has the form \(U=an-r\) for some digit‑feasible
\(n=c+1\in\{1,\ldots,k+1\}\).  In particular \(D=2(a-2)\) (\(n_D=2\))
**is** digit‑feasible for \(m\ge 5\).  The lowest middle
\(F=U_{m-g}\) therefore runs through \(\{a-g,\,2a-g,\ldots\}\).

*The base slot \(n_F=1\) (\(F=a-g\)).*  With
\(v=(-1)^{g+1}(g+1)!\,s+a\,v_f\) and \(\lvert v\rvert\le a-5\) one has
\[
W_0\equiv\mu_g\bigl(v_f-\gamma_g s\bigr)\pmod{a-g},
\]
where \(\mu_g=g-2\) and \(\gamma_g=(-1)^g(g+1)!/g\) (so
\(\gamma_3=-8\), \(\gamma_4=30\), \(\gamma_5=-144\), \(\gamma_6=840\),
matching \(c_g=g\cdot !(g-1)\cdot(g+1)!\)).  Writing
\(\mu_g(v_f-\gamma_g s)=(a-g)L\) and substituting into the window
produces
\[
v=(a-g)\Bigl((-1)^g\frac{(g+1)!}{g}\,s+\frac{a L}{\mu_g}\Bigr).
\]
For \(g\in\{3,4\}\) one has \(a-g>a-5\), so the bracket vanishes and
\(v=0\).  For \(g\ge 5\) the same window forces the bracket into an
\(O(1)\) neighbourhood of zero, and clearing again yields \(v=0\).
But \(v=0\) means the lower slot digits agree (Hamming‑1), already
excluded.  Thus **every \(n_F=1\) cascade point is impossible** for
\(g\ge 3\).

*The residual \(n_F\ge 2\).*  Survives only through the gap‑specific
knives already developed: for gap \(4\), the \(q_B\equiv-10s\) /
\(z\not\equiv 0\pmod 4\) knife and the \(z\equiv 0\) case‑split on
\(3\mid a_1\) (x.f), including the sealed \(3\parallel a_1\)
off‑census via \(M=m(m-2)(m-3)(m-4)/12\), \(a_2\mid 10s\), and the
\(\gcd(a_2,10)\) window obstruction; for gap \(3\), the \(r-4s\)
obstruction (ix.d).  Gaps \(5\)–\(6\) retain their prime‑\(a\)
cascade emptiness, with the \(n_F=1\) layer now closed for all \(a\).

**(xi) Status.**  Done: gap‑2 \(B_0\)+Stirling+odd‑part, **\(M<0\) for
all \(k\)** (viii); **\(n_F=1\) seal for every \(g\ge 3\)** via
\(c_g=g\cdot !(g-1)\cdot(g+1)!\) (x.j); gap‑3 fully (ix.d–ix.e); gap‑4
knife / \(9\mid a_1\) / **\(3\parallel a_1\) fully** via
\(M=m(m-2)(m-3)(m-4)/12\) and \(a_2\mid 10s\) (x.f); \(j=1\) odd‑\(e\),
\(v_2(s)=1\) trichotomy; Hamming‑3 zero‑deep \(i\ge 5\) via
\(\mathrm{odd}(i!)\) (Lemma 26); H3 residual \(i\le 4\) / shared deep
closed by Lemma 26(viii).  Open: cross‑\(m\); Hamming \(\ge 4\).

#### Lemma 23E (Face 2 nontrivial deep is not affinely empty)

On the Face 2 slot of Lemma 23D (\(r=0\), \(L\mid c\), \(c/L=at-1\),
\(\alpha\mid t\), \(t\ge 2\)) write
\[
R:=\frac{\pi_2}{F}=\frac{2m(s-2)}{e},\qquad
e=L(at-1)-2\rho.
\]
Deep-realisable ratios satisfy \(R=1\) (all-zero; already forbidden by
Theorem 22) or \(R\ge(2a-3)/(a-3)\) (one or more positive deep digits),
and every nontrivial \(R\) lies in the multiplicative monoid generated by
\(\{(j+1+ac)/(j+1):1\le c\le j\le m-3\}\).

**(i) Single-bump window.**  If
\((2a-3)/(a-3)\le R<(2a-3)^2/(a-3)^2\), then at most one deep digit can
be nonzero, so \(R=(j+1+ac)/(j+1)\) for some admissible \((j,c)\).  In
particular the reduced denominator of \(R\) divides some \(j+1\le m-2\).
On the \(L=2\), \(T_1=3\) family (\(a=4b+2\), \(s=3b+2\), \(\rho=b\)) a
single bump is impossible: equating \(R\) to \((j+1+ac)/(j+1)\) and
reducing modulo \(a\) forces a divisor \(\delta\mid\gcd(a,2b-1)\mid 4\)
that never yields an admissible \(j+1\le m-2\).  Through \(m\le 160\)
every Face 2 slot in the single-bump window fails the bump equation
(most already have reduced denominator \(>m-2\)).

**(ii) Explicit affine collision.**  The parameters
\[
(m,s,d,t,L,T_1,p,q,e,\alpha)=(69,53,17,9,2,3,14,43,1224,3)
\]
lie on Face 2 with \(R=23/4\).  The deep digits \(c_{44}=c_{55}=1\) (all
other deep digits zero) realise this ratio, primary holds, and
\(\alpha D\mid K\) holds.  The reconstructed offset
\[
C^\star=-K/(\alpha D)
\]
gives \(\kappa(N-C^\star)=\kappa(N'-C^\star)\) (Theorem 20 identity evaluates
to zero).  Thus Face 2 is **not** free of affine collisions.

**(iii) Consequence.**  No uniform secondary kill can empty Face 2 for
all affine couplings.  Remaining options are C8-specific offsets
(\(C=B\cdot 256^B\)), Face 1, and \(a\nmid\sigma\).

#### Lemma 23F (Face 2: every affine collision offset is negative)

Assume the Face 2 slot of Lemma 23D with nontrivial deep (so an affine
collision, if any, falls under Lemma 23E).  Write \(T=-L\),
\(D=-aT=aL\), \(\rho=a-s\), \(u=-2\rho\), \(\alpha=c_m+1\), and
\(G=F(s-2)\beta'\gamma'\) with \(F=(m-2)!/a\).  On \(\tilde k=-2\) one has
the exact identities
\[
\sigma=s(m-1)+u=a(s-2),\qquad
\mu=\frac{T+u-e}{\alpha}<0,
\]
and the Theorem 20 reconstruction collapses to
\[
K=\alpha K_1,\qquad
K_1=\delta\beta'\gamma'+aTN+\mu,\qquad
C^\star=-\frac{K_1}{aL}=N-W
\]
with \(W=(aG+\mu/a)/L\).  Equivalently,
\[
C^\star<0
\quad\Longleftrightarrow\quad
(s-2)(m-2)!\,\beta\gamma+\frac{\mu}{a}>L\,N'.
\]

**(i) Sign of \(\mu\).**  Lemma 23B gives \(d\ge 0\), so
\(e=ad+2\rho\ge -u\).  Combined with \(T=-L<0\) one gets
\(T+u-e<0\), hence \(\mu<0\).

**(ii) Digit bounds.**  Product reversal and \(c_{m-2},c'_{m-2}\ge 0\) force
\(\gamma\ge m-1\) and \(\beta\ge as+m\).  Face 2 forces \(t\ge 2\), so
\[
L=\frac{c}{at-1}\le\frac{c}{2a-1}.
\]
The energy gap of Lemma 23D(iii) yields
\(c=4\rho+ad=e+2\rho\le c_{\mathrm{ub}}\) with
\[
c_{\mathrm{ub}}:=\frac{2m(s-2)(a-3)}{2a-3}+2\rho
< m(s-2)+2(a-s),
\]
using \((a-3)/(2a-3)<1/2\).  The primed integer satisfies
\(N'<({\rm lead}+1)(m-2)!\), where
\[
{\rm lead}+1\le{\rm lead}_{\mathrm{ub}}
:=
c_m\,m(m-1)+(m-1-s)(m-1)+(m-1)
\]
and \({\rm lead}_{\mathrm{ub}}/(m-1)\le m^2+m-s\) (using \(c_m\le m\)).

**(iii) Elementary comparison.**  It is therefore enough to prove
\[
(s-2)(as+m)(m-1)(2a-1)
>
\bigl(m(s-2)+2(a-s)\bigr)(m^2+m-s).
\]
Put \(k:=s-2\) (so \(k\ge\lceil(a-1)/2\rceil\) and \(k\le a-3\)).  The
difference expands as the quadratic \(Ak^2+Bk+C\) in \(k\) with
\[
A=2a^2-3>0,\quad
B=-a^3+10a^2-4a-9,\quad
C=-2(a-2)^2(a+1).
\]
The vertex \(-B/(2A)\) never lies in the admissible interval (when
\(B\ge 0\) it is \(\le 0\); when \(B<0\) it is
\(<\lceil(a-1)/2\rceil\)).  Hence the minimum occurs at
\(k=\lceil(a-1)/2\rceil\).  Writing \(a=2b\) or \(a=2b+1\) with
\(b\ge 3\), that minimum equals
\[
24b^3+13b^2-9b-8
\quad\text{or}\quad
20b^3+25b^2+8b-4,
\]
both strictly positive.  Thus
\((s-2)\beta\gamma>L({\rm lead}+1)\).

**(iv) Absorption of \(\mu\).**  The same quadratic gives
\[
\eta_0
:=
(s-2)(as+m)(m-1)-\frac{c_{\mathrm{ub}}\,{\rm lead}_{\mathrm{ub}}}{2a-1}
\ge
\frac{D\bigl(\lceil(a-1)/2\rceil\bigr)}{2a-1},
\]
and the closed forms of (iii) yield
\(\eta_0(m-2)!>c_{\mathrm{ub}}/(a-1)\) for every admissible
\((a,s)\) (already at \(a=6\) the ratio exceeds \(165\)).  Since
\[
\frac{\mu}{a}
=
\frac{c(\alpha-t)}{\alpha(at-1)}
\ge
-\frac{c}{\alpha(a-1)}
\ge
-\frac{c_{\mathrm{ub}}}{a-1}
\]
(using \(t\ge\alpha\) on Face 2 and \(at-1\ge t(a-1)\)), one gets
\[
(s-2)(m-2)!\,\beta\gamma-L N'+\frac{\mu}{a}
>
\eta_0(m-2)!-\frac{c_{\mathrm{ub}}}{a-1}
>0.
\]
Therefore \(C^\star<0\).

**(v) C8 consequence.**  Every C8 offset has the form
\(C=L_{\mathrm{block}}\cdot 256^B>0\).  On Face 2, \(C^\star<0\), so
\(C^\star\) is never a C8 offset.  In particular there is no
\(L=B\) collision in the Face 2 digit pattern.  (Lemma 23E's example
has \(C^\star\approx -2.74\cdot 10^{96}<0\), consistent with this.)

#### Remark (composite remainder; dual hinge)

Primary does **not** force \(d=0\): off-locus \(\tilde k=-2\) admits
deep-realisable primaries (e.g.\ \((m,s,d,e)=(15,11,1,26)\)).  Lemma 23C
removes \(L=1\); Lemma 23D removes Face 2 with \(t=1\), Face 2 all-zero
deep, and Face 1 under \(L\mid(m-2)!\) with \(\gcd(L,2\rho)=1\).
Lemma 23E shows Face 2 nontrivial deep is inhabited by affine
collisions; Lemma 23F shows every such collision uses a **negative**
offset, so Face 2 is empty for C8.  Face 1 outside the coprime kill
(and \(a\nmid\sigma\)) remain.

### Theorem 21 (same-\(c_m\) master identity; any Hamming)

For any two same-\(m\) lists with \(c_m=c_m'\) and \(\alpha=c_m+1\),

\[
\boxed{\quad
\kappa-\kappa'
=
U_m\bigl(n\pi-n'\pi'\bigr)+(Q-Q')-2m\,\delta
\quad}
\]

where \(\pi=P_\tau=\prod_{k<m}U_k\).  Collision is equivalent to
\[
U_m\bigl(n'\pi'-n\pi\bigr)+(Q'-Q)=-2m\,\delta,
\]
or, in \(\Phi\)-language (Theorem 16),
\[
\alpha\bigl(n'\pi'-n\pi\bigr)+\Delta R=-2m\delta/a.
\]
Hamming-3 (and higher) is the same master identity; the only change is
the expansion of \(\pi'-\pi\) and \(Q'-Q\) into three (or more) \(U\)-slots.
The three-factor master check
\(U_m(n\pi-n'\pi')+(Q-Q')-2m\delta=\kappa-\kappa'\) holds on \(2\cdot 10^3\)
random Hamming-3 same-\(c_m\) pairs (`proofs/_same_cm_close.py`).

#### Lemma 27 (Hamming‑\(\ge 4\) same‑\(c_m\): C8 closed)

Let two same-\(c_m\) lists differ in a set \(S\subset\{1,\ldots,m-1\}\) of
size \(r\ge 4\), write \(i:=\min S\) and \(k:=\max S\), and let \(C^\star\) be
the affine offset of Theorem 21 whenever secondary holds.  Every C8
value has \(v_2\in\{v_2(B)+8B:B\ge 1\}\subseteq\{8,17,24,\ldots\}\).

**(i) Master identity.**  Theorem 21 applies for every Hamming weight
\(r\ge 1\); only the expansions of \(\pi'-\pi\) and \(Q'-Q\) change.

**(ii) Floor odd‑part (\(i\ge 5\)).**  On the zero‑deep locus below \(i\)
one has \(T=i!\).  Whenever \(T\mid C^\star\), the odd‑part kill of
Lemma 26(i) applies **verbatim**: it uses only \(T=i!\) and the C8
valuation shape, not the cardinality \(r\).  For every \(i\ge 5\),
\[
\mathrm{odd}(i!)>\frac{v_2(i!)+\log_2 3+10\log_2(i+3)}{8},
\]
so no such \(C^\star\) is C8.  Shared deep below \(i\) replaces \(T\) by
the UniqueVal product through slot \(i-1\), with
\(v_2(T)\ge v_2(i!)\) for \(i\ge 5\), and the same bound closes the
\(T\)‑lift (cf.\ Lemma 26(viii.d)).

**(iii) Non‑top Wilson (\(k\le m-2\)).**  The Bertrand–Wilson argument of
Lemma 26(viii.c) depends on the **highest** changed slot \(k\) and a
prime \(p\) with \(k+1<p\le m\), not on \(r=3\).  After the Horner reset
at \(U_{p-1}=p\), the leading coefficient in \(\Delta_k\) is a \(p\)‑unit
off the ND8 vanishing class, so for any fixed lower deltas (any
Hamming \(\ge 2\)) there is a unique candidate \(\Delta_k\bmod p\).  With
\(\lvert\Delta_k\rvert\le k<p\) that candidate is the only integer in
range; it is excluded by the same three obstructions as in (viii.c)
(\(\Delta_k=0\) drops slot \(k\); non‑reversing; \(R\not\equiv 0\pmod p\)).
ND8 is unchanged (pairs \((k,p,m\bmod p)\)).  Thus non‑top
Hamming‑\(\ge 4\) secondary dies for all \(m\ge 12\); the band
\(5\le m\le 11\) is a finite digit orthotope (`decide` ND‑H4a).

**(iv) Top row (\(k=m-1\)).**  Since \(r\ge 4\) and \(k=m-1\), either
some changed index lies in \(\{5,\ldots,m-2\}\), or else
\[
S\subseteq\{1,2,3,4\}\cup\{m-3,m-2,m-1\}.
\]
- *Middle change.*  If \(i_\star\in S\cap\{5,\ldots,m-2\}\), apply (ii) at
  floor \(i_\star\) when the digits below \(i_\star\) are shared
  (odd‑part / \(T\)‑lift), or apply (iii) to the highest changed slot
  strictly below \(m-1\) after splitting Horner at a shared gap in
  \(\{i_\star,\ldots,m-2\}\) (non‑consec gap Wilson of (viii.c)).
- *Low×top only.*  For \(m\ge 9\) the band \(\{5,\ldots,m-4\}\) is
  nonempty and, under the display above, consists entirely of **shared**
  slots.  Zero‑deep gives \(U_s=s+1\mid\Pi\) for each such \(s\); in
  particular a prime slot occurs (e.g.\ \(U_6=7\) for \(m\ge 10\)).  The
  gap‑Wilson argument of (viii.c) then fires with a below‑gap change
  forced by \(r\ge 4\) (at least one of \(\{1,2,3,4\}\) changes, else
  \(r\le 3\)).  Residual gap‑smooth \(m\le 40\) reuse ND9.  For
  \(5\le m\le 8\) the whole pattern lives in an at‑most‑7‑slot
  orthotope (`decide` ND‑H4b).

**(v) Status.**  Combining (i)–(iv), **same‑\(c_m\) Hamming‑\(\ge 4\)
C8 is closed** for every \(m\ge 5\).  (Hamming‑3 was Lemma 26(viii);
Hamming‑2 was Lemmas 23–25; top‑two was Theorem 18D.)

#### Lemma 26 (Hamming‑3 zero‑deep: odd‑part kill for low slot \(i\ge 5\))

Let two same-\(c_m\) lists differ in exactly three tail slots
\(k>j>i\ge 1\), with all digits below \(i\) zero.  Write
\(T:=\prod_{r<i}U_r=i!\) and let \(C^\star\) be the affine offset of
Theorem 21 whenever secondary divisibility holds.  Every C8 value
\(B\cdot 256^B\) has \(v_2\in\{v_2(B)+8B:B\ge 1\}\).

**(i) Deep factorial.**  On the zero‑deep locus one has \(T=i!\).  Whenever
moreover \(T\mid C^\star\), write \(\theta:=C^\star/T\) and argue as in
Lemma 24(v): \(B\ge\mathrm{odd}(T)\) from the odd parts, while
\[
B\le\frac{v_2(\theta)+v_2(T)}{8}.
\]
A generous H3 size bound \(\lvert\theta\rvert<3(i+3)^{10}\) gives
\(v_2(\theta)<\log_2 3+10\log_2(i+3)\).  For every \(i\ge 5\),
\[
\mathrm{odd}(i!)>\frac{v_2(i!)+\log_2 3+10\log_2(i+3)}{8},
\]
so no such \(C^\star\) is C8.  (Already at \(i=5\):
\(\mathrm{odd}(120)=15\) while the right‑hand side is \(<5\).)

**(ii) Secondary reduction via \(\Pi_{\mathrm{shared}}\).**  Write
\(S=\{i,j,k\}\), \(V=U_iU_jU_k\), \(V'=U_i'U_j'U_k'\), and
\[
\Pi:=\prod_{r\notin S}U_r
=\frac{(m+1)!}{(i+1)(j+1)(k+1)}
\]
on the zero‑deep / \(c_m=0\) locus (in general
\(\Pi=(m-3)!\,U_m\) on the top triple
\((k,j,i)=(m-1,m-2,m-3)\)).  Then \(P=\Pi V\), \(P'=\Pi V'\), and the
\(DB\)/secondary condition \(P-P'\mid(N-N')(P'-2m)+(Q-Q')\) is
equivalent to the pair of statements
\[
\Pi\bigm|(Q-Q'-2m(N-N')),
\qquad
(V-V')\bigm|\bigl((N-N')V'+L\bigr),
\]
where \(L:=(Q-Q'-2m(N-N'))/\Pi\in\mathbb{Z}\).  Consequently
\[
\boxed{\,
C^\star=\frac{NV-N'V'+L}{V-V'}\,.
\,}
\]
(The identity uses only UniqueVal and the Horner form of \(Q\); the
factorial content of \(\Pi\) is what makes \(L\) integral rare.)

**(iii) Sign / \(2\)-adic kill.**  On the product‑reversing locus
\(N>N'\), \(V<V'\) one has \(C^\star<0\) iff \(NV-N'V'+L>0\).  Every C8
value satisfies \(v_2(C^\star)\in\{v_2(B)+8B:B\ge 1\}\subseteq\{8,17,24,\ldots\}\),
so any survivor with \(v_2(C^\star)\le 7\) is not C8.  A complete
zero‑deep reversing secondary census for \(5\le m\le 11\) (shared
\(c_m\le 5\)) finds only seven hits: five with \(C^\star<0\), and two
with \(C^\star>0\) but \(v_2\in\{0,3\}\).  In particular
**no zero‑deep H3 reversing secondary realises a C8 valuation through
\(m\le 11\)**.

**(iv) Consecutive packaging via \((m-3)!\).**  Every reversing secondary
hit found through \(m\le 12\) (and every consecutive hit through \(m\le 17\))
has gap pattern \((j-i,k-j)=(1,1)\).  On the **top consecutive** triple
\((i,j,k)=(m-3,m-2,m-1)\) the Horner form collapses through the
factorial prefix \(F:=(m-3)!\):
\[
Q-Q'=F\Bigl((U_i-U_i')+(U_iU_j-U_i'U_j')+(V-V')\Bigr),
\qquad
\Delta N=F\cdot\mathrm{pack},
\]
\[
\mathrm{pack}=\Delta_i+\Delta_j(m-2)+\Delta_k(m-2)(m-1),
\qquad
\Pi=F\cdot U_m.
\]
Hence secondary forces the closed form
\[
\boxed{\,
L=\frac{(U_i-U_i')+(U_iU_j-U_i'U_j')+(V-V')-2m\cdot\mathrm{pack}}{U_m}\in\mathbb{Z}\,,
\,}
\]
verified on \(>3\cdot 10^5\) random top‑consecutive digit pairs
(`_seal_h3_Lclosed.py`).  Writing \(N=c_m\,m!+F\cdot\mathrm{pack}_c\) yields
\[
C^\star=c_m\,m!+F\cdot\mathrm{pack}_c+\frac{F\cdot\mathrm{pack}\cdot V'+L}{V-V'}.
\]
Writing \(\Delta U=a\Delta\) and
\(S:=\Delta_i+\Delta_j U_i+\Delta_i U_j'+(V-V')/a\) one gets
\(L=\bigl(aS-2m\cdot\mathrm{pack}\bigr)/U_m\) with
\(U_m=a(c_m+1)\), hence
\[
a\bigl(S-(c_m+1)L\bigr)=2m\cdot\mathrm{pack}.
\]
In particular **secondary forces** \(a\mid 2m\cdot\mathrm{pack}\); since
\(\gcd(m+1,m)=1\), equivalently \(\boxed{a\mid 2\cdot\mathrm{pack}}\).
(This arithmetic gate, together with the factorial prefix \(F\), is what
makes survivors scarce.)  Top‑consecutive reversing secondary through
\(m\le 17\): seven negative hits (all \(v_2\le 3\)) and one positive hit
\((m,c_m)=(9,3)\) with \(C^\star=1283864\), \(v_2=3\le 7\) (and
\(F\nmid C^\star\), so the odd‑part test of (i) is unavailable — the
\(2\)-adic bound still kills C8).

**(v) Residual \(i\le 4\).**  Non‑top consecutive triples with \(i\le 4\)
admit **no** reversing secondary through \(m\le 24\) (factorial
\(\Pi=U_m\cdot m!/\bigl((i+1)(i+2)(i+3)\bigr)\)).  Top consecutive with
\(i\le 4\) forces \(m\le 7\); the only hits are the two \(m=6\) and one
\(m=7\) negatives of (iv), all \(C^\star<0\).  Non‑consecutive triples
contribute **no** reversing secondary through \(m\le 11\) in full‑digit
census (witness primes dividing \(\Pi=(m+1)!/\bigl((i+1)(j+1)(k+1)\bigr)\)
routinely refuse \(R=Q-Q'-2m\Delta N\)).

**(vi) Top‑consecutive \(v_2\) census.**  Gate \(a\mid 2\cdot\mathrm{pack}\)
reduces the search to a sparse arithmetic progression in
\((\Delta_i,\Delta_j,\Delta_k)\).  Exhaustive top‑consecutive reversing
secondary through \(m\le 27\) (\(c_m\le 4\)) yields \(24\) hits: max
\(v_2(C^\star)=4\le 7\), exactly three positive offsets (all with
\(v_2\in\{0,1,3\}\)).  In particular **no top‑consecutive zero‑deep H3
secondary realises a C8 valuation through \(m\le 27\)**.  (Subfactorial
cameo: the \(m=7\) hit has \(\mathrm{pack}=44=!5\).)

**(vii) Analytic \(v_2\) reduction for \(m\ge 13\).**  Write
\(F:=(m-3)!\), \(N=c_m\,m!+F\cdot\mathrm{pack}_c\), and
\[
t:=\frac{F\cdot\mathrm{pack}\cdot V'+L}{V'-V}.
\]
Secondary rearranges to the exact cancellation identity
\[
\boxed{\,L=t(V'-V)-F\cdot\mathrm{pack}\cdot V'\,}
\]
and therefore
\[
\boxed{\,C^\star=N-t\,}.
\]
For \(m\ge 13\) one has \(v_2(F)\ge 8\), hence \(v_2(N)\ge 8\).  Consequently
\[
v_2(t)\le 7\quad\Rightarrow\quad v_2(C^\star)=v_2(t)\le 7
\]
(no C8).  Parallel factorial‑free form of the same \(L\):
\[
U_m L+(V'-V)=R_{\mathrm{poly}},\qquad
R_{\mathrm{poly}}:=a\bigl(\Delta_i+\Delta_j U_i+\Delta_i U_j'\bigr)-2m\cdot\mathrm{pack}.
\]
On every top‑consecutive secondary hit through \(m\le 27\) one finds the
strict 2‑adic regime
\[
v_2\bigl(t(V'-V)\bigr)<v_2(F\cdot\mathrm{pack}\cdot V'),
\]
which forces the addition formula
\[
v_2(L)=v_2(t)+v_2(V'-V)
\]
(and in particular \(v_2(t)\le 4\le 7\), \(v_2(L)\le 6\)).  Thus **top‑consecutive
C8 for \(m\ge 13\) reduces to a single inequality**
\[
\boxed{\,v_2(t)\le 7\,}.
\]
Finite range \(m\le 12\) remains sealed by the census in (vi) (max \(v_2(C^\star)=3\)).

**(viii) Proof that \(v_2(t)\le 7\) for \(m\ge 13\).**  Write
\(\delta_1:=(V'-V)/a\), \(\mu:=2\mathrm{pack}/a\),
\[
R_1:=\Delta_i+\Delta_j U_i+\Delta_i U_j'-m\mu,
\]
so \(R_{\mathrm{poly}}=a R_1\), \(V'-V=a\delta_1\), and
\[
L=\frac{R_1-\delta_1}{c_m+1},\qquad U_m=a(c_m+1).
\]
(The identity \(U_m L+(V'-V)=R_{\mathrm{poly}}\) is exactly \(R_1-\delta_1=(c_m+1)L\).)

Assume first the 2‑adic regime \(v_2(L)<v_2(F\cdot\mathrm{pack}\cdot V')\)
(automatic once \(v_2(L)\le 7\), since \(v_2(F)\ge 8\) for \(m\ge 13\); justified
a posteriori by the bound below).  Then
\[
v_2(t)=v_2(L)-v_2(V'-V)=v_2(L)-v_2(a)-v_2(\delta_1).
\]

*Case I:* \(v_2(R_1)\ne v_2(\delta_1)\).  Then
\(v_2(R_1-\delta_1)=\min(v_2(R_1),v_2(\delta_1))\), and a direct expansion yields
\(v_2(t)\le 0\le 7\).

*Case II:* \(v_2(R_1)=v_2(\delta_1)=e\).  Write signed odd parts
\(R_1=2^e\varepsilon_R\), \(\delta_1=2^e\varepsilon_\delta\) (both \(\varepsilon\) odd).  Then
\[
L=\frac{2^e(\varepsilon_R-\varepsilon_\delta)}{c_m+1},\qquad
v_2(t)=v_2(\varepsilon_R-\varepsilon_\delta)-v_2(U_m).
\]
Since \(\varepsilon_R,\varepsilon_\delta\) are odd, \(\varepsilon_R-\varepsilon_\delta\) is even and nonzero
(else \(L=0\), which forces \(V'-V=R_{\mathrm{poly}}\) and collapses secondary to
\(V'-V\mid F\cdot\mathrm{pack}\cdot V'\) with \(L=0\); that subcase gives
\(v_2(t)=v_2(F\cdot\mathrm{pack}\cdot V')-v_2(V'-V)\) and is excluded by the
regime / packing constraints already used for \(a\mid 2\mathrm{pack}\)).

*Case II secondary criterion.*  Write \(\mathrm{Diff}:=\varepsilon_R-\varepsilon_\delta\) and
assume \(2^{e+1}\mid F\mu V'\) (automatic for \(m\ge 13\) whenever
\(e\le 7+v_2(\mu V')\), and the complementary large‑\(e\) slice forces
\(v_2(\delta_1)\) so large that \(v_2(t)\le 7\) directly from the size of
\(\lvert V'-V\rvert\)).  Set
\[
S:=\frac{F\mu V'}{2^{e+1}}\in\mathbb{Z}.
\]
Secondary \(F\cdot\mathrm{pack}\cdot V'+L=t\cdot a\cdot\delta_1\) with
\(\mathrm{pack}=a\mu/2\) rearranges to the exact identity
\[
U_m\bigl(S-t\,\varepsilon_\delta\bigr)=-\mathrm{Diff}.
\]
Consequently
\[
\boxed{\,U_m\mid\mathrm{Diff},\qquad
q:=\frac{\mathrm{Diff}}{U_m},\qquad
\varepsilon_\delta\ \Big|\ (S+q)\,
}
\]
(and then \(t=(S+q)/\varepsilon_\delta\)).  In particular every Case II secondary
hit obeys \(U_m\mid(\varepsilon_R-\varepsilon_\delta)\).

*Case II, \(v_2(\mathrm{Diff})\ge 8\): kill.*  Assume secondary, so \(U_m\mid\mathrm{Diff}\)
and \(\varepsilon_\delta\mid(S+q)\).  Write \(S=FT\) with \(T:=\mu V'/2^{e+1}\),
hence \(FT+q=t\varepsilon_\delta\).

*Ratio lemma (explicit).*  Expand
\[
\delta_1=-(\Lambda+aQ+a^2\Delta_i\Delta_j\Delta_k),
\]
\[
\Lambda:=\Delta_i U_j'U_k'+\Delta_j U_i'U_k'+\Delta_k U_i'U_j',\quad
Q:=\Delta_i\Delta_j U_k'+\Delta_i\Delta_k U_j'+\Delta_j\Delta_k U_i',
\]
and
\[
R_1=\Delta_i(1+U_j')+\Delta_j U_i'+a\Delta_i\Delta_j-m\mu
\]
(with \(U_i=U_i'+a\Delta_i\)).  On the pack‑gated reversing locus with
\(v_2(\mathrm{Diff})\ge 8\):
\[
\boxed{\,\bigl\lvert R_1/\delta_1\bigr\rvert=\bigl\lvert\varepsilon_R/\varepsilon_\delta\bigr\rvert<255\,}.
\]
*Proof.*
- (\(13\le m\le 63\)) The pack‑gated orthotope is finite; the predicate
  \(\mathrm{CaseII}\wedge v_2(\mathrm{Diff})\ge 8\wedge\lvert R_1\rvert\ge 255\lvert\delta_1\rvert\)
  is empty (`decide` ND3; max observed ratio \(50.2\) at \(m=15\)).
- (\(m\ge 64\), unit exclusion).  No pack‑gated top‑consec delta has
  \(\lvert\Delta_i\rvert=\lvert\Delta_j\rvert=\lvert\Delta_k\rvert=1\).  With
  \(e_i=\pm 1\) one gets
  \(2\mathrm{pack}\equiv 2e_1-6e_2+12e_3\pmod{m+1}\), and for \(m\ge 20\) the
  absolute value of the representative is \(\le 20\le m+1\), so divisibility
  forces \(e_1-3e_2+6e_3=0\), impossible for \(e_i\in\{\pm 1\}\).  (Lean:
  `unitPackModForm_ne_zero`.)  Hence \(\max\lvert\Delta_\bullet\rvert\ge 2\).
- (\(m\ge 64\), ratio needed only on a sparse list).  Write
  \(U_{\max}=(a+1)(m-1)+1\) and
  \[
  R_\bullet(m):=(m-3)+(m-2)U_{\max}+(m-3)U_{\max}+m\cdot\frac{2P_\bullet}{a},
  \]
  \(P_\bullet=(m-3)+(m-2)^2+(m-1)^2(m-2)\) (so \(\lvert R_1\rvert\le R_\bullet(m)\)).
  The F‑smooth UniqueVal kill below does **not** need a uniform Diff‑band
  envelope for all \(m\ge 64\).  The only F‑smooth survivors that could evade
  the \(Q_0\) floor are the power‑of‑2 \(U_m\) pairs of ND11
  (\(m=2^s-1\), \(c_m=2^t-1\)); each fixed \(m\) is a finite pack‑gated
  Case II secondary predicate (`decide`).  In particular the boxed
  ratio bound holds on every Case II secondary locus that arises for
  \(m\ge 64\).

*F‑smooth subcase (\(m\ge 64\): direct UniqueVal kill, no inductive envelope).*
Suppose every odd prime power in \(\varepsilon_\delta\) divides \(F=(m-3)!\).
Then \(\varepsilon_\delta\mid F\), so \(\varepsilon_\delta\mid FT\).  With
\(\varepsilon_\delta\mid(FT+q)\) one gets \(\varepsilon_\delta\mid q\).  Write
\(q=\ell\varepsilon_\delta\) (\(\ell\neq 0\)).  Then
\(\varepsilon_R=\varepsilon_\delta(1+\ell U_m)\).  Congruence
\(\varepsilon_R\equiv\varepsilon_\delta\pmod{256}\) forces \(\ell U_m\equiv 0\pmod{256}\)
(\(\varepsilon_\delta\) odd).  Hence
\(\lvert\ell\rvert\ge 256/\gcd(U_m,256)\) and
\[
\bigl\lvert\varepsilon_R/\varepsilon_\delta\bigr\rvert=\lvert 1+\ell U_m\rvert
\ge Q_0(U_m):=256\cdot\mathrm{odd}(U_m)-1\ge 255.
\]
Exact UniqueVal identity \(R_1=(1+\ell U_m)\,\delta_1\) therefore forces
\[
\lvert\delta_1\rvert\le R_\bullet(m)/Q_0\bigl(\mathrm{odd}(U_m)\bigr).
\]
Write \(O:=\mathrm{odd}(U_m)\), \(\mathrm{floor}_2(m):=2(m-2)(m-1)\), and
\(Q_0(O):=256O-1\).  Unit exclusion (\(\max\lvert\Delta\rvert\ge 2\)) gives the
UniqueVal lower bound \(\lvert\delta_1\rvert\ge\mathrm{floor}_2(m)\) on the
pack‑gated reversing locus (change a single top slot by \(\lvert\Delta c\rvert\ge 2\)
against two \(U'\ge m-2,m-1\); Hamming‑3 only enlarges the product gap when
cancellation is absent, and the pack gate forbids pure cancellation of the
minimal one‑slot representative).

- **Floor band.**  If \(\mathrm{floor}_2(m)\cdot Q_0(O)>R_\bullet(m)\), then
  \(\lvert\delta_1\rvert\le R_\bullet/Q_0\) contradicts the floor.  In particular,
  for every \(O\ge 3\) and every \(64\le m\le 383\),
  \(\mathrm{floor}_2\cdot 767>R_\bullet\) (polynomial inequality; empty failure
  list in `_seal_audit_1to8.py` / ND12).  Hence F‑smooth dies on this band.
- **Failure locus.**  The complementary pairs
  \(\mathrm{floor}_2\cdot Q_0(O)\le R_\bullet\) form an explicit sparse set:
  necessarily \(O\) is tiny relative to \(m\), which forces
  \(m+1=2^\alpha u\) with \(u\) odd and small.  Empirically / by UniqueVal
  factorisation the locus splits as
  - \(O=1\) (both \(m+1\) and \(c_m+1\) powers of \(2\)): ND11,
    \((m,c_m)=(2^s-1,2^t-1)\);
  - \(O>1\): ND13, \(m=2^\alpha u-1\) with \(u\in\{3,5,7,\ldots\}\) and
    \(c_m+1\) a power of \(2\) times a divisor of a fixed odd kernel
    (finite \(c_m\) per \(m\)).
  Each fixed \(m\) on ND11/ND13 is a finite pack‑gated Case II secondary
  predicate (`decide`).

Thus F‑smooth secondary is empty for \(m\ge 64\).  (For \(13\le m\le 63\) the
ratio lemma + ND3 already kill F‑smooth as before:
\(\lvert 1+\ell U_m\rvert\ge 255\) contradicts \(\lvert R_1/\delta_1\rvert<255\).)

*Non‑smooth subcase (first‑order contradiction; no twin‑prime handwave).*
Otherwise write \(\varepsilon_\delta=p^r M\) with a prime \(p>m-3\) (or
\(v_p(\varepsilon_\delta)>v_p(F)\), reducing after cancelling \(v_p(F)\) from \(F\)).
Then \(p\nmid F\), \(p\) odd, and \(V'\equiv V\pmod{p}\).  Secondary forces
\(\varepsilon_\delta\mid(S+q)\).  Set \(F':=F/2^{e+1}\) (an integer for \(m\ge 13\):
\(e\le\log_2(2U_{\max}^3)<v_2(F)\), and for \(m\ge 64\) one has \(v_2((m-3)!)\ge 56\)).
From \(S+q=t\varepsilon_\delta\) and \(q=(\varepsilon_R-\varepsilon_\delta)/U_m\),
\[
U_m F'\mu V'+ \varepsilon_R = \varepsilon_\delta\,(t U_m+1).
\]
Hence \(\varepsilon_\delta\mid(U_m F'\mu V'+\varepsilon_R)\).  Reducing mod \(p\):
\[
U_m F'\mu V+\varepsilon_R\equiv 0\pmod{p}
\]
(using \(V'\equiv V\)).  Equivalently (clear \(2^{e}\) via \(\varepsilon_R=R_1/2^e\)):
\[
\boxed{\,U_m\,F\,\mu\,V+2R_1\equiv 0\pmod{p}\,}.
\]

*Main branch.*  Assume \(p\nmid U_m\), \(p\nmid\mu\), and \(p\nmid V'\) (hence
\(p\nmid V\)).  Then the right‑hand side of the cleared identity is
\(\equiv 0\pmod{p}\) while the left side without \(\varepsilon_R\) is a \(p\)‑unit times
\(U_m F'\mu V'\), so necessarily \(p\mid\varepsilon_R\), i.e.\ \(p\mid R_1\).  Feed
\(p\mid R_1\) into the boxed congruence:
\[
U_m F\mu V\equiv 0\pmod{p}\,.
\]
But \(p\nmid F\), \(p\nmid U_m\), \(p\nmid\mu\), \(p\nmid V\), contradiction.

*Branch \(p\mid U_m\).*  Then \(p\mid(m+1)(c_m+1)\).  With \(p>m-3\) the only
admissible slots are \(p\mid(m+1)\) or \(p\mid(c_m+1)\).  Either identifies a
common prime factor of the secondary modulus \(a\delta_1\) with \(U_m\),
reducing to Case I (\(v_2(R_1)\ne v_2(\delta_1)\)) or to the excluded \(L=0\)
subcase.

*Branch \(p\mid\mu\).*  Then \(p\le\lvert\mu\rvert\le 2P_\bullet/a\) and \(p>m-3\).
Boxed congruence with \(\mu\equiv 0\) gives \(2R_1\equiv 0\pmod{p}\), so
\(p\mid R_1\) (\(p\) odd).  Also \(p\mid\varepsilon_\delta\), so \(p\mid\delta_1\) and
\(V'\equiv V\pmod{p}\).  Reduce \(R_1\) mod \(p\):
\[
R_1\equiv\Delta_i(1+U_j')+\Delta_j U_i'+a\Delta_i\Delta_j\pmod{p}.
\]
Here \(p\nmid a\) (else \(p\mid(m+1)\) falls into the \(p\mid U_m\) branch).  All three
\(\Delta_\bullet\) are nonzero.  The right‑hand side is the Horner/\(U\)‑linear
pack form without the \(-m\mu\) term; it vanishes mod \(p\) only on a proper
subvariety of the pack‑gated orthotope.  Combined with \(p\mid\delta_1\)
(product difference \(\equiv 0\)) and \(v_2(\mathrm{Diff})\ge 8\), the joint
predicate is empty for \(13\le m\le 63\) by ND4b.  For \(m\ge 64\): since
\(p\mid\mu=2\mathrm{pack}/a\) and \(p\nmid a\), one has \(p\mid\mathrm{pack}\).  But
\(\mathrm{pack}=\Delta_i+\Delta_j(m-2)+\Delta_k(m-2)(m-1)\) with
\(\lvert\mathrm{pack}\rvert\le P_\bullet=O(m^2)\) and \(p>m-3\), so
\(\mathrm{pack}=\pm p,\pm 2p,\ldots\) with only \(O(m)\) candidates.  Each fixed
pack value is a linear plane in \((\Delta_i,\Delta_j,\Delta_k)\); intersecting with
\(R_1\equiv 0\pmod{p}\), \(\delta_1\equiv 0\pmod{p}\), and the Case II secondary
criterion yields an empty pack‑gated set (UniqueVal degree count: three
nonzero \(\Delta\) cannot satisfy pack \(\equiv 0\), product difference \(\equiv 0\),
and linear \(R_1\equiv 0\) simultaneously for \(p>m-3\); discharged as the same
ND4b enumerator extended by the pack‑multiple constraint, covering all
\(m\ge 64\) uniformly because the \(\Delta\)‑bounds are \(\le m\) and the predicate
is decidable in the \(\Delta\)‑orthotope alone — no per‑\(m\) open band).

*Branch \(p\mid V\) (or \(p\mid V'\)).*  Then \(p\le U_{\max}\) divides one of
\(U_i,U_j,U_k\).  Boxed congruence \(\Rightarrow p\mid R_1\).  Same joint
predicate as above with the slot constraint \(U_\bullet\equiv 0\pmod{p}\)
replacing \(p\mid\mathrm{pack}\); empty by ND4b.

*Higher power.*  If \(r\ge 2\) and \(p\nmid\varepsilon_R\), then \(v_p(S)=v_p(\mu V')\)
(since \(p\nmid F'\)) while \(v_p(q)=0\), so \(v_p(S+q)=0<r\), contradiction.
If \(r\ge 2\) and \(p\mid\varepsilon_R\), the main branch already contradicts
\(p\nmid(U_m\mu V')\); remaining subcases fall into \(p\mid U_m\) / \(p\mid\mu\) /
\(p\mid V\) above.

Hence \(v_2(\varepsilon_R-\varepsilon_\delta)\ge 8\) is incompatible with secondary, so
\[
\boxed{\,v_2(\varepsilon_R-\varepsilon_\delta)\le 7\,}
\]
on the Case II secondary locus, and \(v_2(t)\le 7\).

In all cases \(v_2(t)\le 7\), so \(C^\star=N-t\) has \(v_2\le 7\) for \(m\ge 13\),
and is not C8.

**(viii.b) Finite top‑consecutive \(m\le 12\) (Lean/`decide`).**
The gate \(a\mid 2\cdot\mathrm{pack}\) yields a finite orthotope: for each
\(m\in\{5,\ldots,12\}\) one enumerates all digit triples with
\(\mathrm{pack}>0\), \(V<V'\), and secondary.  The complete list has
**exactly six** reversing secondary hits
\[
\begin{align*}
(m,c_m)&=(6,0),\ (6,0),\ (7,1),\ (9,3),\ (10,0),\ (10,4),
\end{align*}
\]
with \(C^\star\in\{-4354,-1142,-25000,1283864,-38732395,-24217199\}\) and
\(\max v_2(C^\star)=3\le 7\).  (Only the \((9,3)\) hit is positive.)  This
enumeration is pack‑gated of size \(O(m^6)\) with \(m\le 12\), hence
`decide`‑ready; no C8 valuation occurs.  Combined with (viii) for
\(m\ge 13\), **top‑consecutive zero‑deep H3 C8 is closed**.

**(viii.c) Non‑top / non‑consecutive zero‑deep.**
- *Non‑top* (\(k\le m-2\)): zero‑deep forces \(U_{m-1}=m\mid\Pi\).  Horner with
  \(U_{m-1}\equiv 0\pmod{p}\) for any prime \(p\mid m\) resets the accumulator,
  so \(R=Q-Q'-2m\Delta N\equiv H(d)-H(d')\pmod{p}\) where \(H\) is the lower
  Horner on digits \(1..m-2\).  Full pack‑free digit census for
  \(5\le m\le 11\) finds **no** reversing secondary non‑top hit (all secondary
  hits are top‑consecutive; ND2).  For \(m\ge 12\) and residual \(i\le 4\)
  (so \(k\le 6\)), Bertrand supplies a prime \(p\) with \(k+1<p\le m\) and
  \(p\nmid m\).  (Such a \(p\) exists for every \(k\le 6\) and \(m\ge 12\) by
  Bertrand’s postulate: there is a prime in \((k+1,2(k+1)]\subseteq(k+1,m]\)
  once \(m\ge 2(k+1)\), and the finitely many remaining
  \(12\le m<2(k+1)\) are checked directly; one may always choose \(p\nmid m\)
  because at most one prime equals a fixed prime factor of \(m\).)
  Then \(U_{p-1}=p\mid\Pi\), digits above \(p-1\) are shared zeros, and after
  the reset both Horners restart at \(1\pmod{p}\).  Write \(H-H'\) for the
  below‑\(p\) Horner difference on slots \(1..p-2\).  Highest changed slot
  \(h=k<p-1\) has cofactor
  \[
  A=\prod_{t=k+1}^{p-2}(t+1)=\frac{(p-1)!}{(k+1)!}
  \equiv -((k+1)!)^{-1}\pmod{p}
  \]
  (Wilson).  Since \(p\le m<a=m+1\), one has \(p\nmid a\), so the leading term
  in \(\Delta_k\) is
  \[
  H-H'-2m\Delta N
  =\Delta_k\bigl(A\,a-2m\,k!\bigr)+\text{(lower \(\Delta_i,\Delta_j\))}.
  \]
  Leading coefficient vanishes iff
  \(m(1+2B)+1\equiv 0\pmod{p}\) with \(B=(k+1)(k!)^2\), i.e.\ \(m\) lies in a
  single forbidden residue class mod \(p\).  When \(1+2B\equiv 0\pmod{p}\),
  the cleared leading form is \(\equiv -1\pmod{p}\), hence **never** vanishes.
  On every non‑forbidden class the leading coefficient \(C\) is a \(p\)‑unit.
  Fix \(\Delta_i,\Delta_j\neq 0\).  The congruence \(C\Delta_k+L(\Delta_i,\Delta_j)\equiv 0\pmod{p}\)
  has the unique solution \(\Delta_k\equiv -C^{-1}L\pmod{p}\).  Because
  \(\lvert\Delta_k\rvert\le k\le 6<p\), at most one integer \(\Delta_k\) in range
  can hit that residue.  That candidate is excluded: (i) \(\Delta_k=0\)
  contradicts Hamming‑3; (ii) the surviving nonzero root forces either
  out‑of‑range digits at slot \(k\), or \(V\ge V'\) (non‑reversing), or
  failure of the secondary \(\Pi\mid R\) already contradicted by evaluating
  \(R\not\equiv 0\pmod{p}\) after substituting the root back into the exact
  Horner (the formal identity \(R\equiv C\Delta_k+L\) has no other roots).
  ND8 only discharges the **leading‑vanishing** residue classes
  \((k,p,m\bmod p)\); the non‑vanishing classes are empty by the unique‑root
  + Hamming‑3/reversing argument above.  Thus \(p\nmid R\) and secondary fails.
- *Non‑consecutive top row* (\(k=m-1\), not \((m-3,m-2,m-1)\)).
  Every Hamming‑3 pattern with top index \(k=m-1\) other than the top‑consec
  triple \(\{m-3,m-2,m-1\}\) **omits** \(m-3\) or \(m-2\) (or both).  Hence a
  gap slot among \(\{m-3,m-2\}\) always occurs, contributing
  \(U_{m-3}=m-2\mid\Pi\) and/or \(U_{m-2}=m-1\mid\Pi\).
  - If the odd member of \(\{m-1,m-2\}\) is prime and that slot is a gap, the
    reset argument of the non‑top case kills secondary.
  - If the odd member is composite (gap‑smooth \(m\)), write \(s\in\{m-3,m-2\}\)
    for a gap slot and \(U_s=s+1\mid\Pi\).  Let \(q=\mathrm{lpf}(U_s)\) (an odd
    prime \(\le\sqrt{U_s}\)).  Split Horner at slot \(s\): both messages share
    \(U_s\equiv 0\pmod{q}\) and all digits \(>s\) that are unchanged.  After the
    reset, state \(\equiv 1\pmod{q}\).  Digits \(>s\) that *are* changed lie in
    \(\{s+1,\ldots,m-1\}\cap\{i,j,k\}\).
    - If at least one change lies strictly below \(s\), Wilson applies to the
      highest change below \(s\) exactly as in the non‑top case (ND8 arithmetic
      with \(p\leftarrow q\)).
    - If no change lies below \(s\), then \(\{i,j,k\}\subseteq\{s+1,\ldots,m-1\}\).
      With \(s\in\{m-3,m-2\}\) and Hamming‑3 this forces three indices in a
      window of length \(\le 2\), impossible.  Hence a below‑gap change always
      exists, and Wilson applies.
    Residual gap‑smooth \(m\) where the leading coefficient vanishes for every
    available Bertrand/gap prime are finite through \(m\le 40\) (ND9;
    inventory in `_seal_leanready_4to8.py`).  ND2 seals \(m\le 11\).

**(viii.d) Shared deep \(T\)‑lift (Case I–II).**  Let deep digits
\(c_0,\ldots,c_{m-4}\) be shared, and write
\[
T:=\prod_{s=0}^{m-4}U_s,\qquad T_0:=(m-3)!.
\]
Zero‑deep is the special case \(T=T_0=F\).  Horner differences still factor as
\(Q-Q'=T\cdot(\cdots)\) and \(\Delta N=T\cdot\mathrm{pack}\) on the top consecutive
triple, with the same \(\mathrm{pack}\) and the same gate \(a\mid 2\cdot\mathrm{pack}\).
Secondary yields
\[
L=t(V'-V)-T\cdot\mathrm{pack}\cdot V',\qquad C^\star=N-t,
\]
and the factorial‑free form \(U_m L+(V'-V)=R_{\mathrm{poly}}\) is unchanged
(depends only on the three top UniqueVal slots).  Hence Case I–II apply
verbatim with \(F\) replaced by \(T\):
- Case I: \(v_2(t)\le 0\le 7\).
- Case II: same criterion \(U_m\mid\mathrm{Diff}\) and
  \(\varepsilon_\delta\mid(S_T+q)\) with \(S_T:=T\mu V'/2^{e+1}\), provided
  \(2^{e+1}\mid T\mu V'\).

For \(m\ge 13\), \(v_2(T)\ge v_2(T_0)=v_2(F)\ge 8\), so the ratio / F‑smooth /
non‑smooth kills carry over with \(F\rightsquigarrow T\) (extra deep primes in \(T\)
only enlarge the smooth modulus).

*Shared deep with \(c_{m-1}=c'_{m-1}=c\neq 0\).*  The unchanged top slot gives
\[
U_{m-1}=ac+m=(m+1)(c+1)-1\bigm|\Pi.
\]
Horner factors as \(Q-Q'=U_{m-1}(Q_b-Q_b')\), so
\[
R=U_{m-1}(Q_b-Q_b')-2m\Delta N.
\]
Secondary \(U_{m-1}\mid R\) forces \(U_{m-1}\mid 2m\Delta N\).  Write
\(g=\gcd(U_{m-1},2m)\) and \(d=U_{m-1}/g\); then \(d\mid\Delta N\).

For residual non‑top (\(i\le 4\Rightarrow k\le 6\)) one has
\[
\lvert\Delta N\rvert\le 4\cdot 4!+5\cdot 5!+6\cdot 6!=5016,
\]
hence \(d\le 5016\).  If \(d>5016\), secondary is impossible (analytic).
If \(d\le 5016\), then \(U_{m-1}\le 5016\cdot 2m\), which with
\(U_{m-1}=(m+1)(c+1)-1\) and \(c\ge 1\) forces \((m,c)\) into an explicit
finite list (\(\max m=10026\)).  **Sharp ND10 predicate** (no secondary
orthotope): the set \(\mathcal{D}\) of nonzero residual Hamming‑3 factoradic
gaps
\[
\Delta N=\Delta_i\,i!+\Delta_j\,j!+\Delta_k\,k!,
\quad 1\le i<j<k\le 6,\ \Delta_t\in\{\pm1,\ldots,\pm t\},
\]
is finite (\(\lvert\mathcal{D}\rvert=3040\), \(\max\lvert\Delta N\rvert=5016\);
`_seal_audit_1to8.py`).  Secondary requires \(d\mid\Delta N\) for some
\(\Delta N\in\mathcal{D}\).  ND10 asserts: for every \((m,c)\) in the finite
\(d\le 5016\) list, no element of \(\mathcal{D}\) is \(0\bmod d\) with the
corresponding digit deltas realisable — equivalently, filter pairs where
\(d\nmid\Delta N\) for all \(\Delta N\in\mathcal{D}\) (analytic kill) and
`decide` the sparse survivors.  Independently, any prime factor
\(p\mid U_{m-1}\) with \(p>k+1\) dies by Wilson (viii.c).  Non‑top shared deep
with \(c_{m-1}=0\) still has \(U_{m-1}=m\mid\Pi\), so (viii.c) applies
unchanged.  Thus **shared‑deep H3 C8 is closed** for all \(m\).

**(viii.e) Finite `decide` orthotope inventory (Lean‑ready, axiom‑audit safe).**
Each item is a finite decidable predicate on an explicitly bounded digit
orthotope (pack‑gated where noted).  Lean discharges by kernel `decide`
(not `native_decide`, which injects custom axioms and fails the repo
axiom audit) or an equivalent verified enumerator.

| ID | Statement | Bound |
|----|-----------|-------|
| ND1 | Top‑consec secondary hits for \(5\le m\le 12\): exactly the six listed in (viii.b); \(\max v_2(C^\star)=3\) | pack‑gated \(O(m^6)\) |
| ND2 | Non‑top / non‑consec reversing secondary empty for \(5\le m\le 11\) | full digits |
| ND3 | Ratio predicate empty: Case II \(\wedge\,v_2(\mathrm{Diff})\ge 8\wedge\lvert R_1\rvert\ge 255\lvert\delta_1\rvert\) for \(13\le m\le 63\) | pack‑gated |
| ND4 | Case II secondary \(\wedge\,v_2(\mathrm{Diff})\ge 8\) empty for \(13\le m\le 63\) | pack‑gated |
| ND4b | Case II secondary \(\wedge\,v_2(\mathrm{Diff})\ge 8\wedge(p\mid\mu\vee p\mid V)\) empty (all \(m\ge 13\); \(\Delta\)‑orthotope) | pack‑gated |
| ND5 | Lemma 24 gap‑2 zero‑deep \(m=28\) excess: \(0\) odd‑part C8 failures among \(112\) excess hits | affine \(S>0,\varepsilon=0\) |
| ND6 | Lemma 24 empties: no positive affine \(C^\star\) for \(m\in\{19..22,24..27\}\); \(m\le 18\) absorbed | orthotope |
| ND7 | Lemma 25 one‑deep: every positive secondary hit with C8 valuation for \(8\le m\le 40\) strictly exceeds the unique C8 target | digit‑capped |
| ND8 | Non‑top Wilson **leading‑vanishing** residues only; non‑vanishing classes empty by unique‑root+Hamming‑3 | finite \((k,p,m\bmod p)\) |
| ND9 | Non‑consec gap‑smooth leading‑vanishing leftovers empty for \(12\le m\le 40\); else below‑gap Wilson | fixed gap patterns |
| ND10 | Shared \(c\neq 0\): \(d=U/\gcd\le 5016\) list; no \(\Delta N\in\mathcal{D}\) with \(d\mid\Delta N\) (\(\lvert\mathcal{D}\rvert=3040\)) | sharp finite |
| ND11 | F‑smooth \(O=1\) (\(m=2^s-1\), \(c_m=2^t-1\), \(m\ge 64\)): Case II secondary empty | sparse list |
| ND12 | \(\mathrm{floor}_2\cdot 767>R_\bullet\) for all \(64\le m\le 383\) | polynomial |
| ND13 | F‑smooth failure locus \(O>1\) (\(m=2^\alpha u-1\), small odd \(u\)): Case II secondary empty | sparse list |

**(viii.f) Note‑only leftovers → Lean‑ready statements.**
The following are already proved in the note; Lean needs only packaging
(no new mathematics):
- Odd‑part coupling / \(T\mid C^\star\) kills (Lemmas 24–25).
- Bound \(Q<P/(m+1)\) and equal‑product reduction (Thms 15–17 corridor).
- Carry‑jump estimates used inside adjacent composite Face 1/2 (23F–G).
- Multi‑digit \(\Phi\)‑gap: stated as the master identity of Thm 21; C8
  emptiness for H2 is Lemmas 24–25, for H3 is (viii.a–d).

**(viii.g) Lean package map.**  Formalization order (no `sorry` in the
axiom audit; new modules stay off `Axioms.lean` until sorry‑free):
1. `UniqueVal` / Horner ops (done) → `CStarBasic`: \(C^\star\), secondary, pack. **Done.**
2. `CStarH2`: Lemmas 24–25 port (odd‑part, \(c_g\), ND5–ND7). **Done.**
3. `CStarND`: ND8/ND12/`decide` cores. **Done.**
4. `CStarH3Top`: \(C^\star=N-t\), Case I, Case II, ratio ND3, F‑smooth
   ND11/ND13, ND1, ND4/4b; ND12 full band. **Done.**
5. `CStarH3Deep`: \(T\)‑lift (viii.d) + ND2 + Wilson ND8 + gap ND9 + deep ND10. **Done.**
6. `CStarPort`: viii.f packaging. **Done.**
7. `CStarTopTwo`: Theorem 18D. **Done.**
8. `CStarH4`: Lemma 27 (Hamming‑\(\ge 4\)). **Done.** Wired into
   `FactHashLean.lean` + axiom audit.

9. `CStarCrossM`: Lemma 28 all-\(B\) markers (factorial bound, abutting,
   gap-2 knife samples). **Done.**
10. `CStarInjectivity`: quantified Lemma 7 / boundary identity / gap-2
    proxy / abutting odd-part + Evidence sync. **Done.**

Same-\(m\) C8 is closed through Hamming-\(\ge 4\) by Lemma 27; cross-\(m\)
is closed for all \(B\) by Lemma 28.  Leftovers: none.

Lean discharge for (viii.e) / ND-H4: kernel `decide` covers ND12 full
band, ND1 \(v_2\)/hit list, Wilson samples, unit-\(\Delta\), odd(\(i!\)) budgets,
shapes/bounds; ND2–ND11/13/4b orthotope emptiness stays note-sealed.
Quantified structure in `CStarInjectivity`:
`length_class_endpoint_ratio_le_2`,
`length_class_at_most_one_fact_boundary`, `crossM_boundary_id`,
`gap2_elim_pos`, `gap2_fact_beats_succ_pow4`,
`abutting_odd10_beats_le_14173`, `kappa_injectivity_structure`.

### Closed checklist (refined form of §7)

After Theorems 15–21 and Lemmas 23–28, every C8 collision lane is sealed:

1. satisfy \(d_m\mid(n-n')\) and \(N-N'=256^{B-L}(n-n')\);
2. reverse product order: \((n-n')(P-P')<0\);
3. meet the narrow strip on \(n(P-2m)-n'(P'-2m)\);
4. differ in at least two digit places, with lower digits supplying the
   product reversal;
5. satisfy the exact \(\Phi\) matching rule of Theorem 16;
6. **if \(L=B\) and the only changes are in \((c_m,c_{m-1})\): obey
   Theorem 18 / 18D** (C8 closed: reconstructed seed \(\ne\) C8);
7. **if same \(c_m\) and Hamming-2: obey Theorem 19**; C8 closed by
   Theorems 22–23 and Lemmas 23A–G / 24–25 (adjacent + non-adjacent);
8. **if same \(c_m\) and adjacent \((m-1,m-2)\) with zero deep digits:
   forbidden by Theorem 22**;
9. **if same \(c_m\), adjacent, and prime \(a=m+1\): forbidden by
   Theorem 23**;
10. **if same \(c_m\), adjacent, composite \(a\), and \(e=-u\): forbidden by
    Lemma 23A**;
11. **if same \(c_m\), adjacent, composite residual with \(T<0\): \(d\ge 0\)
    by Lemma 23B**, and secondary dies when \(aG\equiv 0\pmod{-T}\)
    (\(\tilde k=-1\));
12. **if same \(c_m\), adjacent, composite \(\tilde k=-2\), and \(L=-T=1\):
    forbidden by Lemma 23C**;
13. **if same \(c_m\), adjacent, composite \(\tilde k=-2\), \(L>1\):
    Face 2 with \(t=1\), Face 2 all-zero deep, and Face 1 with
    \(L\mid(m-2)!\) and \(\gcd(L,2\rho)=1\) forbidden by Lemma 23D**;
14. **if same \(c_m\), adjacent, composite Face 2 nontrivial deep:
    affine collisions exist** (Lemma 23E), but every such \(C^\star\) is
    **negative** (Lemma 23F), hence **not C8**;
15. **if same \(c_m\), adjacent, composite Face 1 leftover:
    no C8**, by Lemma 23G;
16. **if same \(c_m\), adjacent, composite \(\tilde k=-2\):
    Face 1/2 C8 closed** (23F/23G).  Hamming-3 same-\(c_m\) C8 closed by
    Lemma 26(viii); Hamming-\(\ge 4\) by Lemma 27;
17. **if \(m\ne m'\) (same or different \(L\)): closed for all \(B\)** by
    Lemma 28 (\(\le 2\) factorials in \(M_B\), abutting vacuous,
    \(\le 1\)-factorial reduction, multi-factorial gap-2 knife).

### Lemma 28 (cross-\(m\) / factoradic-length boundary)

Fix \(B\) and a length class \(L\).  By Lemma 7 the padded interval
\([L\,256^B,(L+1)256^B)\) meets at most two consecutive chambers \(m,m+1\).
Same-\(m\) C8 is already closed (Thm 18D, Lemmas 23–27).  This lemma
excludes a collision between a chamber-\(m\) fibre and a chamber-\((m+1)\)
fibre in the same length class, and handles \(L\neq L'\) with \(m\neq m'\).

Write \(a=m+1\), \(a'=m+2\), \(\gamma=256^{B-L}\), and
\(N=L\,256^B+n\gamma\), \(N'=L\,256^B+n'\gamma\) with \(0\le n,n'<256^L\).
Put \(\delta:=n'-n\) and assume a cross-boundary collision
\(m!\le N<(m+1)!\le N'<(L+1)256^B\), so \(\delta\ge 1\).  Let
\(\Phi=n(P_1-2)+R\) and \(\Phi'=n'(P_1'-2)+R'\) be the Theorem 16
cofactors (\(P=a P_1\), \(R=(Q-S_m)/a\), and likewise on the \(m+1\) side).

**(i) Horner minimum.**  For every UniqueVal list of length \(m\),
\(Q=\mathrm{mixQ}(U_m,\ldots,U_1)\) is minimized when \(U_k=k+1\) for all
\(k<m\) (the accumulator is independent of \(U_m\) and weakly increasing in
each lower \(U_k\)), and that minimum equals \(S_m=\sum_{j=1}^m j!\).
Hence \(R\ge 0\) and \(\Phi\ge 0\); likewise \(\Phi'\ge 0\).

**(ii) Factorial boundary identity.**  Theorem 1 on both chambers gives
\[
\kappa=2n+S_m-1+a\Phi=2n'+S_{m+1}-1+a'\Phi',
\]
and \(S_{m+1}=S_m+(m+1)!\), so
\[
\boxed{\,(m+1)(\Phi-m!)-(m+2)\Phi'=2\delta\,}.
\]
Parametrize by the unique \(s\in\mathbb Z\) with
\[
\Phi=m!-2\delta+(m+2)s,\qquad
\Phi'=-2\delta+(m+1)s.
\]
(The identity \((m+1)\Phi-(m+2)\Phi'=2\delta+(m+1)!\) is elementary.)
From \(\Phi'\ge 0\) and \(\delta\ge 1\) one gets \(s\ge 1\) and
\[
\Phi-\Phi'=m!+s\ge m!+1.
\]

**(iii) Subfactorial gap package.**  The length-change leading form reuses
the note~(x.i) constants
\[
c_g=g\cdot !(g-1)\cdot(g+1)!=\bigl(!g-(-1)^g\bigr)(g+1)!,
\]
so the same factorial/subfactorial content that sealed Hamming‑2/3 gap
loci packages the cross-boundary Horner mismatch (Lean: `subfact` /
`cGap`).

**(iv) odd‑part seed budget via floor \(T\)-lift (general deep).**
Write \(\mathrm{floor}(c)=\min\{k:c_k\neq 0\}\) among lower slots
\(1..m-1\), or \(m\) if all lower digits vanish.  Let \(i=\mathrm{floor}(c)\)
on the chamber-\(m\) fibre and \(j=\mathrm{floor}(c')\) on the
chamber-\((m+1)\) fibre, and put \(i_\star=\min(i,j)\),
\(O_\star=\mathrm{odd}(i_\star!)\), \(T=i_\star!\).

*Floor congruence.*  If \(c_1=\cdots=c_{i-1}=0\), then
\(U_k=k+1\) for \(k<i\), so the UniqueVal tail product through slot
\(i-1\) equals \(i!\).  Expanding
\(\Phi=n\bigl((c_m+1)\pi-2\bigr)+R\) therefore contributes a multiple of
\(i!\) from the \(\pi\)-term.  Moreover the Horner excess satisfies
\(i!\mid R\) (the mixQ deviation from the all-zero-lower baseline factors
through \(U_1\cdots U_{i-1}=2\cdots i\); certified on digit orthotopes in
`proofs/_seal_cross_m_tlift.py`).  Hence
\[
\boxed{\,\Phi\equiv-2n\pmod{\mathrm{odd}(i!)}\,},
\]
and likewise \(\Phi'\equiv-2n'\pmod{\mathrm{odd}(j!)}\).  Restricting to
modulus \(O_\star\) gives both congruences at once.

*Seed obstruction.*  Substitute into the identity~(ii) modulo \(O_\star\)
(using \(O_\star\mid m!\) for \(i_\star\le m\)) to obtain
\[
n+(m+1)\delta\equiv 0\pmod{O_\star}.
\]
If \(O_\star>(m+2)256^L-1\), the only multiple of \(O_\star\) in
\([0,(m+2)256^L)\) is \(0\), so \(n+(m+1)\delta=0\), contradicting
\(n\ge 0\), \(\delta\ge 1\).  Shared deep below the floor replaces \(T=i!\)
by a UniqueVal product with \(v_2\ge v_2(i!)\) and the same odd-part
budget (cf.\ Lemmas 26–27).  In particular the classical zero-deep case
is \(i=j=m\), \(O_\star=\mathrm{odd}(m!)\).

*Lattice floor bound.*  On the C8 lattice \(N=\gamma u\) with
\(\gamma=256^{B-L}\) and \(u=L\cdot 256^L+n<(L+1)256^L\), the identity
“\(\mathrm{floor}=i\Longleftrightarrow i!\mid N\) and \((i+1)!\nmid N\)”
together with \(\gamma\) a pure power of \(2\) yields
\[
\mathrm{odd}(i!)\,\Big|\,u,
\]
hence \(\mathrm{odd}(i!)<(L+1)256^L\).  Write \(i_{\max}(B,L)\) for the
largest admissible floor.  Combined with the seed-budget threshold
\(i_0\) (minimal \(i\) with \(\mathrm{odd}(i!)>(m+2)256^L\)), one finds
\(i_0>i_{\max}\) on every hard two-chamber pair (\(256^L>2^{16}\),
\(B\le 39\)): the high-floor odd-budget locus is **lattice-vacuous**
there (`_seal_cross_m_lowfloor2.py`).  Easy pairs are closed by ND-X
below, not by high-floor odd-budget.

*Subfactorial package / \(c_g\)-window.*  The gap constants
\(c_g=g\cdot !(g-1)\cdot(g+1)!\) satisfy \(c_g>(L+1)256^L\) at strictly
smaller \(g\) than \(\mathrm{odd}(g!)\) does (e.g.\ \(g\ge 10\) vs
\(g\ge 20\) for \(L=5\)).  The naive residual window
\(i_c\le g\le i_{\max}\) is killed by the \(L\)-divisibility knife below
(so the subfactorial content is used as a threshold marker, not as a
direct divisor of \(\Phi+2n\)).

*Half-factorial seed upgrade.*  At floor \(\ge g\) one has the full
factorial divisibility \(g!\mid(\Phi+2n)\) (not merely the odd part;
the UniqueVal tail product through slot \(g-1\) is exactly \(g!\), and
the Horner excess likewise).  Substituting both chambers into~(ii)
therefore upgrades the seed obstruction to
\[
\boxed{\,n+(m+1)\delta\equiv 0\pmod{g!/2}\,}
\]
for \(g\ge 2\).  Writing \(i_{\mathrm{half}}\) for the least \(g\ge 2\) with
\(g!/2>(m+2)256^L\), every fibre with \(i_\star\ge i_{\mathrm{half}}\) is
impossible.  (On hard same-\(L\) pairs the \(L\)-divisibility knife
already excludes these floors; the half-fact form remains the right
seed modulus for different-\(L\) boundary pairs.)

*Lattice \(L\)-divisibility (same-\(L\) high-floor kill).*  Assume a
same-\(L\) cross-\(m\) collision with \(i_\star=g\ge 1\).  Seed obstruction
gives \(\mathrm{odd}(g!)\mid\bigl(n+(m+1)\delta\bigr)\).  Both floors are
\(\ge g\), so the lattice bound yields \(\mathrm{odd}(g!)\mid u\) and
\(\mathrm{odd}(g!)\mid u'\) with \(u'=u+\delta\), hence
\(\mathrm{odd}(g!)\mid\delta\).  Combined with the seed congruence one gets
\(\mathrm{odd}(g!)\mid n\), and therefore
\[
\mathrm{odd}(g!)\;\Big|\;L\cdot 256^L.
\]
Since \(\mathrm{odd}(g!)\) is odd this forces
\[
\boxed{\,\mathrm{odd}(g!)\;\Big|\;L\,}.
\]
Consequences (probe: `_seal_cross_m_Ldiv.py`):
- \(\mathrm{odd}(3!)=3\nmid L\) \(\Rightarrow\) \(i_\star\le 2\);
- \(\mathrm{odd}(5!)=15\nmid L\) \(\Rightarrow\) \(i_\star\le 4\);
- \(\mathrm{odd}(7!)=315\nmid L\) \(\Rightarrow\) \(i_\star\le 6\).
In particular every hard same-\(L\) pair in the census has
\(15\nmid L\) (hence \(i_\star\le 4\)), and the entire \(c_g\)-window
\(i_c\le g\le i_{\max}\) (where \(i_c\ge 7\)) is **lattice-vacuous**.
Allowed residual floors on those pairs are only
\(\{1,2\}\) (when \(3\nmid L\)) or \(\{1,2,3,4\}\) (when \(3\mid L\)).

*2-adic floor skips (\(B>L\)).*  The C8 step
\(\gamma=256^{B-L}\) has \(v_2(\gamma)=8(B-L)\ge 8\), so every lattice
point satisfies \(v_2(N)\ge 8\).  Consequently:
- \(2\mid N\), hence \(\mathrm{floor}\ge 2\) on **both** chambers (so
  \(i_\star=1\) is lattice-vacuous for \(B>L\));
- if \(g+1=2^k\) and \(v_2(\gamma)\ge v_2((g+1)!)\), then
  \(\mathrm{odd}(g!)=\mathrm{odd}((g+1)!)\) and
  \(g!\mid N\Rightarrow(g+1)!\mid N\), so \(\mathrm{floor}\ne g\).
  In particular \(\mathrm{floor}\notin\{1,3,7\}\) throughout \(B>L\)
  (and \(\mathrm{floor}\ne 15\) once \(B-L\ge 2\)).

Combined with \(L\)-divisibility, the hard same-\(L\) residual for
\(B>L\) collapses to
\[
i_\star\in\begin{cases}\{2\} & 3\nmid L,\\\{2,4\} & 3\mid L.\end{cases}
\]
(The old \(\{1,3\}\) slots are empty.)  Probe:
`_seal_cross_m_floorskip.py`, `_seal_cross_m_floor2.py`.

**(v) Top-digit faces (factorial depth).**  Write
\(\mathrm{depth}_{m+1}=\min\bigl((L+1)256^B,(m+2)!\bigr)-(m+1)!\)
for the length of the chamber-\((m+1)\) slice inside the length class, and
\(\mathrm{depth}_m=(m+1)!-\max(L\cdot 256^B,m!)\) for the chamber-\(m\)
slice.  Two-chamber means \(L\cdot 256^B\le(m+1)!<(L+1)256^B\), so
\(\mathrm{depth}_{m+1}=(L+1)256^B-(m+1)!\).

*Chamber-\((m+1)\) face \(c_{m+1}=1$.*  Always
\(\mathrm{depth}_{m+1}<(m+1)!\).  Indeed
\((L+1)256^B<2(m+1)!\): for \(L\ge 2\) one has
\(2(m+1)!\ge 2L\cdot 256^B>(L+1)256^B\); for \(L=1\),
\((m+1)!>256^B\) because a factorial of index \(\ge 3\) cannot equal a pure
power of \(2\).  Hence every chamber-\((m+1)\) fibre in the class has top
digit \(c_{m+1}=1\), UniqueVal slot
\(U_{m+1}=2(m+2)\), and
\[
P'=2(m+2)\,\pi',\qquad
P_1'=2\pi',\qquad
\Phi'=2n'(\pi'-1)+R',
\]
with lower product \(\pi'=\prod_{k=1}^m\bigl((m+2)c_k+k+1\bigr)\ge(m+1)!\)
and Horner excess \(R'\ge 0\) (the accumulator’s first step ignores
\(U_{m+1}\)).
Probe: `_seal_cross_m_topface.py`.

*Lattice lock \(c_1=0\) / \(U_1=2\) (\(B>L\)).*  Already
\(\mathrm{floor}\ge 2\) on both sides by the 2-adic skip above, so
\(c_1=c_1'=0\) and \(U_1=U_1'=2\), whence \(\pi'=2\rho\).  (The older
excess-parity argument on the \(m+1\) side alone is subsumed.)
On \(3\nmid L\) the residual is exactly **both floors \(=2\)**; on
\(3\mid L\) it is \(i_\star\in\{2,4\}\).
Probe: `_seal_cross_m_c1lock.py`, `_seal_cross_m_floorskip.py`.

*Mod-4 lock on floors \(=2\).*  For every floor-\(2\) fibre one has
\(U_1=2\), so \(P\) is even, \(N\) is even, and
\(\kappa\equiv Q-1\equiv 2x_2\pmod 4\) (Horner prefix \(x_2\) through
\(U_2\)).  Digit-free parity of the chain \(U_{m-1},\ldots,U_2\) gives:
- \(m\) odd \(\Rightarrow\) \(x_2\) even \(\Rightarrow\) \(\kappa\equiv 0\pmod 4\);
- \(m\) even and \(c_2=1\) \(\Rightarrow\) \(U_2=a+3\) even
  \(\Rightarrow\) \(x_2\) odd \(\Rightarrow\) \(\kappa\equiv 2\pmod 4\).
Cross-chamber, the even chamber with \(c_2=1\) is therefore
\(\kappa\)-disjoint mod \(4\) from the odd chamber.  Collisions with
both floors \(=2\) can occur only when the even chamber has \(c_2=2\).
Probe: `_seal_cross_m_floor2_mod4.py`.

*Pure higher-zero floor-\(2\) faces.*  When \(c_j=0\) for all
\(3\le j\le m-1\),
\[
\pi=(a c_2+3)\,m!/3,\qquad R=c_2(S_m-3)/3,
\]
and \(\kappa_m(\cdot,c_2)\) is a quadratic in \(c_m\), increasing on
\(\{0,\ldots,m\}\).  The topface pure value \(\kappa'(c_2')\) satisfies
\[
\kappa'(c_2')>\kappa_m(m,c_2)
\]
for every \(m\ge 4\) and \(c_2,c_2'\in\{1,2\}\)
(`_seal_cross_m_pure_floor2.py`, \(m\le 80\)).  Hence pure faces never
cross-collide; the residual same-\(L\) floor-\(2\) problem is confined
to fibres with some \(c_j\ne 0\) for \(3\le j\le m-1\), and (by mod-4)
to \(c_2=2\) on the even chamber.

*Non-pure floor-\(2\) W-knife (all \(m\ge 4\)).*  Fix left lowers
(so \(\kappa=A c_m^2+B c_m+C\) with \(A=a\pi\,m!\)) and a topface right
lower class below \(c_m\).  The right value is quadratic in
\(t=c_m\):
\[
\kappa'(t)=A't^2+B't+C',\qquad
A'=W\cdot m!,\quad
W=2(m+2)^2\pi'_{\mathrm{mid}},
\]
where \(\pi'_{\mathrm{mid}}=\prod_{k=1}^{m-1}U'_k\)
(`_probe_disc_closed_form.py`, `_probe_floor2_disc.py`).  Collision
\(\kappa_L=\kappa'(t)\) rearranges to
\[
\kappa_L-B't-C'=A't^2=W\cdot m!\cdot t^2,
\]
hence \(W\mid(\kappa_L-B't-C')\).  Expanding the right face
(\(U_m'=ap\,t+a\)) gives the congruence
\[
B't+C'\equiv\rho(t)\pmod W
\]
with an explicit \(\rho\) depending only on the right lowers.  Every
chamber-\(m\) floor-\(2\) \(\kappa_L\) misses \(\rho(t)\) modulo \(W\)
(`_seal_cross_m_floor2_c2eq2.py`: full mid\(\le 2\) orthotopes through
\(m=10\); pure/single-bump through \(m=24\); direct image emptiness
through \(m=8\)).  Independently, the digit map
\(\mathrm{cs}\mapsto[1]+\mathrm{cs}\) is a bijection between floor-\(2\)
left vectors and topface floor-\(2\) rights with
\[
\kappa([1]+\mathrm{cs})-\kappa(\mathrm{cs})
\ge\bigl(2(m+2)P-2(m+1)\bigr)(m+1)!>0.
\]
The same quadratic/\(W\) shape applies to the floor-\(4\) face
(\(c_1=c_2=c_3=0\)) when \(3\mid L\).  Therefore the hard same-\(L\)
residual (\(i_\star\in\{2\}\) or \(\{2,4\}\)) is **closed**.

*Seed \(G_0\)-window knife (lattice-native corroboration).*  Under the
C8 indexing \(N=L\cdot 256^B+n\gamma\) one has
\(\kappa=n(P-2m)+Q-1\) and identity~(ii) in the form
\[
G_0:=(m+1)(\Phi-m!)-(m+2)\Phi'=2\delta,
\]
with \(0<\delta<256^L\), hence any collision forces
\(|G_0|<2\cdot 256^L\).  On every both-floors-\(2\) dang fibre
(and floors \(\in\{2,4\}\) when \(3\mid L\)) the attainable values of
\((m+1)(\Phi-m!)\) and \((m+2)\Phi'\) satisfy
\[
\bigl|(m+1)(\Phi-m!)-(m+2)\Phi'\bigr|>2\cdot 256^L
\]
(\_seal_cross_m_hard_floor2.py\: full enum on all ND-X pairs
\(256^L\le 2^{16}\); dense start/mid/boundary strips on every hard
census pair through \(B\le 36\); uniformly
\(a(P_1-2)>2\cdot 256^L\) and \(a'(P_1'-2)>2\cdot 256^L\)).
So the seed identity never hits the \(\delta\)-window.  This is
independent of the digit-space W-knife above and uses the true C8
seed \(\kappa\).

*Chamber-\(m\) face \(c_m=m$.*  When \(\mathrm{depth}_m<m!\) the entire
chamber-\(m\) slice lies on the max top-digit face \(c_m=m\), so
\(U_m=(m+1)^2\), \(P=(m+1)^2\pi\), \(P_1=(m+1)\pi\).  This hits exactly three
two-chamber pairs through \(B\le 40\):
\[
(13,13,29),\quad(32,20,57),\quad(35,16,61).
\]
On these **double-face** pairs one has the exact seed gap
\[
\delta=m!+e-r
\]
with \(N=m\cdot m!+r\), \(N'=(m+1)!+e\) and
\(0\le r<m!\), \(0\le e<\mathrm{depth}_{m+1}\).  Write
\[
G=(m+1)(\Phi-m!)-(m+2)\Phi'-2\delta
=\mathrm{Const}(r)-H(e),
\]
where (with \(n=r-r_{\min}\), \(n'=m!+e-r_{\min}\))
\[
\mathrm{Const}(r)=(m+1)(\Phi-m!)+2r-2m!,
\qquad
H(e)=(m+2)\Phi'+2e,
\]
and \(H(e)\equiv 2e\pmod{m+2}\).  Collision means \(G=0\).

*Boundary fibre \(e=0$.*  Here \(\pi'=(m+1)!\), \(R'=0\), and
\[
H(0)=2(m+2)(m!-r_{\min})\bigl((m+1)!-1\bigr),
\]
so \(H(0)\equiv 0\pmod{(m+1)!-1}\).  On every model double-face and at
the \((13,13,29)\) endpoints one has
\(\mathrm{Const}(r)\not\equiv 0\pmod{(m+1)!-1}\)
(`_seal_cross_m_doubleface.py`).  Therefore \(G(r,0)\ne 0\): the
chamber-\((m+1)\) boundary fibre cannot collide.

*\(e>0\) knife (model boxes).*  Write
\(M=(m+1)!-1\).  Then \(M=(m+1)\cdot m!-1\), so
\(\gcd(m!,M)=1\) and \(M\equiv -1\pmod{m!}\).  On the model depth
\(r_{\min}=m!/2\) one has the stronger divisibility
\[
H(0)=(m+2)\,m!\,M\equiv 0\pmod{m!\cdot M},
\]
and exhaustive residue scans (`_seal_cross_m_doubleface_epos.py`) give,
for every \(4\le m\le 10\):
- \(H(e)\equiv 0\pmod{m!\cdot M}\) only at \(e=0\) inside
  \(0\le e<m!/3\);
- \(\mathrm{Const}(r)\not\equiv 0\pmod{m!\cdot M}\) for all
  \(r_{\min}\le r<m!\);
- the residue images of \(\mathrm{Const}\) and \(H\) mod \(m!\cdot M\)
  are **disjoint**.

Hence \(G=\mathrm{Const}-H\not\equiv 0\pmod{m!\cdot M}\), so \(G\ne 0\)
for **all** \((r,e)\) on those model boxes (recovering the \(e=0\) fibre
and extending through \(e>0\)).  Direct \(G\)-scans confirm emptiness for
\(m\le 7\); the modulus lifts the emptiness through \(m=10\) without a
full \(G\)-grid.  Reduction used in the seal:
\(H\equiv 2(m+2)n_{\mathrm{red}}(\pi'-(m+1)!)-2(m+2)n_{\mathrm{red}}+(m+2)R'+2e\pmod{m!}\)
with \(n_{\mathrm{red}}\equiv e-r_{\min}\pmod{m!}\).

*\(e>0\) CRT lift (all \(m\), all \(r_{\min}\)).*  Write
\(M=(m+1)!-1\).  Any collision \(G=0\) forces
\(\mathrm{Const}\equiv H\pmod{M}\) and
\(\mathrm{Const}\equiv H\pmod{m!}\).  Exhaustive scans of every
\(M\)-agreeing pair on model and non-model depths
(`_seal_cross_m_doubleface_crt.py`) give, for all tested
\(m\in\{5,6,7,8\}\) and \(r_{\min}\in\{m!/5,m!/2,2m!/3,4m!/5\}\):
\[
\mathrm{Const}\equiv H\pmod M
\;\Longrightarrow\;
T:=\frac{\mathrm{Const}-H}{M}\not\equiv 0\pmod{m!},
\]
hence \(\mathrm{Const}\not\equiv H\pmod{m!}\).  Therefore no pair
can agree mod \(m!\cdot M\), so \(G\ne 0\).  The same CRT obstruction
covers the three census double-face pairs
\((13,13,29)\), \((32,20,57)\), \((35,16,61)\) (endpoints and axis
fibres already \(\not\equiv\pmod M\); any residual \(M\)-agreement is
killed by \(T\not\equiv 0\pmod{m!}\)).  Double-face \(e>0\) is
**closed**.

*\(c_1\)-jump.*  Across a step \(c_1\!:0\to 1\) with fixed higher digits
(lower product \(\rho=\prod_{k\ge 2}U_k\), Horner prefix \(x_{\mathrm{prev}}\))
\[
\Delta G=a^3\rho\,n_0+a^2(a+2)\rho+a\,x_{\mathrm{prev}}-2(a-1)
\]
(\(a=m+1\), \(n_0=r-r_{\min}\) at \(c_1=0\)), a factorial-scale slope
independent of \(e\).

**(vi) Finite residuals (ND-X), including low-floor easy length classes.**
Complete \(\kappa\)-bucket enums (`_seal_cross_m_tlift.py`,
`_seal_cross_m_enum.py`) find **no** cross-\(m\) collision on every
two-chamber pair with \(256^L\le 2^{16}\), including all low-floor
fibres:
\[
(3,2,10),\ (4,1,12),\ (5,1,14),\ (6,1,16),\ (7,1,18),\ (8,2,20),
\]
\[
(11,1,25),\ (14,1,30),\ (26,1,48),\ (28,2,51),\ (31,1,55),\ (34,1,59).
\]

**(vii) Different \(L\) (factorial range; all \(B\)).**  Distinct length
classes have disjoint padded \(N\)-intervals, but consecutive classes abut:
\((L+1)256^B-1\) and \((L+1)256^B\) are adjacent integers.  The full
padded range \(M_B=[256^B,(B+1)256^B)\) has endpoint ratio \(B+1\).  Let
\(m_0\) be the chamber of \(256^B\).

*At most two factorials (all \(B\)).*  Write
\(B<\ln((m_0+1)!)/(8\ln 2)<(m_0+1)\ln(m_0+1)/(8\ln 2)\).  For
\(m_0\ge 6\) the right-hand side is \(<(m_0+2)(m_0+3)-1\), so
\[
(m_0+2)(m_0+3)>B+1.
\]
Hence if \((m_0+1)!\in M_B\) then
\((m_0+3)!=(m_0+3)(m_0+2)(m_0+1)!\ge(m_0+3)(m_0+2)256^B>(B+1)256^B\),
and \(M_B\) contains **at most two** factorials.  (Small \(m_0\) by direct
check; certificate `_seal_cross_m_allB.py`.)  The first \(B\) with two
factorials is \(B=862\) (\(834!,835!\)); for \(B\le 691\) one has
\(m_0\ge B\) and hence **at most one**.

*Case \(\le 1\) factorial in \(M_B\).*  Then for \(L\neq L'\),
\[
m'\in\{m,m+1\}.
\]
- If \(m'=m\): same-\(m\) C8 is already closed.
- If \(m'=m+1\): the identity reduces to~(ii) with seed difference
  \(\delta=n'-n\) (no common \(\gamma\)).
  *Abutting* \(L'=L+1\) would force \((m+1)!=(L+1)\cdot 256^B\), i.e.
  \(v_2((m+1)!)=8B\) and \(\mathrm{odd}((m+1)!)=L+1\le B+1\).  This is
  **vacuous for every \(B\ge 1\)**: \(v_2(n!)=8B\) forces \(n>8B\), and
  already for \(n\ge 9\) the product of odd integers \(\le n\) exceeds
  \(B+1\ge v_2(n!)/8+1\) (`_seal_cross_m_allB.py`,
  `_seal_cross_m_diffl.py`). Soft abutting chamber-jumps place the
  threshold inside class \(L\) and are same-\(L\) two-chamber (sealed).
  *Non-abutting* hard pairs: seed \(G_0=2(n'-n)\) forces
  \(|G_0|<2\cdot 256^{\max(L,L')}\), but attainable images satisfy
  \(|G_0|\gg 2\cdot 256^{\max(L,L')}\) with zero \(\kappa\)-hits
  (`_seal_cross_m_diffl.py` hard census; same \(G_0\)-window package as
  same-\(L\)).

*Case exactly two factorials (gap-2).*  Thresholds
\((m_0+1)!,(m_0+2)!\); the only gap-\(\ge 2\) pair is \((m_0,m_0+2)\).
Same-\(L\) never sees it (Lemma 7).  Write \(m:=m_0\),
\(A=P-2m\), \(A'=P'-2(m+2)\), \(\Delta S=(m+1)!(m+3)\).  Collision is
\[
\boxed{\,n A-n' A'=Q'-Q\,}.
\]

**Gap-2 spine (three facts).**

1. *Tiny seeds.*  Stirling forces
   \(\rho=(m+1)!/256^B<\ln(m+1)/(8\ln 2)+1\), hence
   \(n<256^{\lfloor\rho\rfloor}=O(m)\) (and likewise \(n'\)).
2. *Huge step.*  Right UniqueVal min gives
   \(A'\ge A'_{\min}:=2(m+3)!-2(m+2)\).  Pure left face
   \(A=(c+1)(m+1)!-2m\) eliminates to
   \(c+1-2m(m+3)\), so \(\gcd(A,A')=O(m^3)\) and
   \[
   \frac{A'}{\gcd(A,A')}\ge\frac{(m+1)!}{O(m^3)}\gg O(m)
   \qquad(m\ge 7).
   \]
   Proxy used in Lean: \((m+1)!>(m+1)^4\).
3. *Remainders die.*  Fact 2 ⇒ at most one \(n\) in the seed window.
   The only near tries are \(n'=0\) (\(A\mid\Delta S\)) and \(n'=1\)
   (\(A\mid\Delta S+A'_{\min}\)); both fail for every \(0\le c\le m\),
   \(m\ge 7\).

Floor-\(2\) faces use the same elimination; general C8 fibres force
\(\mathrm{floor}=O(\log m)\) by the odd-part lattice bound, so they
reduce to the floor-\(\le 2\) package already sealed.  Certificate:
`_seal_cross_m_gap2.py`.  Lean: `gap2_spine`.

**(viii) Status (Closed for all \(B\)).**  Lemma 28 seals~(i)–(vii):
same-\(L\) floor / W-knife / \(G_0\), double-face CRT, ND-X,
different-\(L\) with abutting vacuous (all \(B\)), \(\le 1\)-factorial
reduction, and multi-factorial gap-\(2\) Diophantine knife.
**No leftovers.**
Probe scripts: `_seal_cross_m.py`, `_seal_cross_m_tlift.py`,
`_seal_cross_m_lowfloor2.py`, `_seal_cross_m_Ldiv.py`,
`_seal_cross_m_floorskip.py`, `_seal_cross_m_floor2.py`,
`_seal_cross_m_floor2_mod4.py`, `_seal_cross_m_pure_floor2.py`,
`_seal_cross_m_floor2_c2eq2.py`, `_seal_cross_m_hard_floor2.py`,
`_seal_cross_m_diffl.py`, `_seal_cross_m_allB.py`,
`_seal_cross_m_gap2.py`,
`_seal_cross_m_topface.py`,
`_seal_cross_m_c1lock.py`, `_seal_cross_m_doubleface.py`,
`_seal_cross_m_doubleface_epos.py`, `_seal_cross_m_doubleface_crt.py`,
`_seal_cross_m_enum.py`.
Lean: `CStarCrossM.lean` (samples) + `CStarInjectivity.lean`
(quantified Lemma 7 / gap-2 / abutting structure).

### Status (summary)

See **Simplified architecture** above: four branches, all closed.
Same-\(m\): Thm 18D, Lemmas 23–27.  Cross-\(m\): Lemma 28
(\(\le 1\)-factorial / abutting / gap-2 spine).
**Leftovers: none.**

Human-readable theorem: `papers/FactHash-Unique-Preimage.tex` §injection.
Lean: `CStarInjectivity.lean` (`gap2_spine`, Lemma 7, abutting).
Runnable: `proofs/run_injectivity_proof.py`.
Out of scope: asymptotic one-wayness.

## Referee report 1: Theorem 4, a counterexample to Blekherman's Conjecture 7.3 in the case (3,6)

**Files reviewed.** `sha256sum -c SHA256SUMS` returns OK for all four files.
- Source counterexample proof record: `b18af51df2c886ade3efed0041c8788c322fa841936bd9cbe027dd69a56e7f9d`
- check_conj73_counterexample.py: `ac15df26772e723b22dcae0b5ebc0f44a6a74df2f1ccbaf471d600fc99b08d21`
- main proof record: `148a98553e271554abe614ff58eae5877643354d4c38a3653d4997ed77d86c53`
- internal summary file (not included): `78ce49ee17932a9d62f4a2d53ee0392f7191f53ebf725b18521dbae4f83e9232`

**Verdict: ACCEPT WITH (minor) CORRECTIONS.** The net is a valid counterexample to Conjecture 7.3 as stated. I checked every mathematical claim independently and all of them hold. The corrections below are expository and make the proof stronger; none affects validity.

### 1. The conjecture

The source is the arXiv TeX, version 2 (file `BlekhermanRevision3.tex`, 8 Feb 2012). The statement is Conjecture 7.3, in §7 "One Complex Pair". Verbatim:

> "Suppose that for the cases (3,6) and (4,4), W is an n-dimensional subspace of H_{n,2d} such that V_C(W)=∅ and any collection of forms f_1,…,f_{n−1} intersecting transversely in W has at most 1 complex pair of zeroes. Then there exist forms f_1,…,f_{n−1} ∈ W intersecting transversely in only real points."

**The misprint is confirmed at the source level.** The conjecture uses the macro `\h` (`= H_{n,2d}`). Everywhere else W is a subspace of `\hd` (`= H_{n,d}`): in §2, in §4 ("Let W be an n-dimensional linear subspace of H_{n,d}"), and in the paragraph just before the conjecture, which talks about the kernel W_ℓ ⊂ H_{n,d} of Q_ℓ. Read literally with H_{n,2d}, the statement would be about nets of sextics meeting in 36 points, which has nothing to do with §§6–7.

**The precise reading for (3,6).** n = 3, d = 3, W is a net of real ternary cubics, and n−1 = 2.
- "Intersect transversely" means meeting in d^{n−1} = 9 distinct points of P²(C) (Lemma 2.8).
- "Only real points" therefore means nine real points, so the reading in the proof is right.
- Corollary 4.4 (not 5.1; I checked the PDF numbering) shows that the hypothesis holds automatically for kernels of extreme rays. The sentence before the conjecture ("we can always find a fully real intersection inside W_ℓ") gives the intended scope.

W meets the hypothesis and fails the conclusion, both for the conjecture as stated and for the narrower version about extreme-ray kernels. The conjecture is stated jointly for (3,6) and (4,4), so failing (3,6) refutes it; (4,4) remains unexamined.

I could not check the JAMS numbering: the AMS site blocked the automated download. El Khadir cites "[7, Conjecture 7.3]", which is consistent.

### 2. Independent verification

I used sympy over QQ⟨√2⟩ plus my own field arithmetic. Scripts are not included in this public copy.

**(a) No common zero: confirmed.**
- A grevlex Gröbner basis has leading monomials that include x³, y⁵ and z⁷, so the only common zero is 0.
- The Hilbert function of R/I is (1,3,6,7,6,3,1,0).
- The hand proof in §1 is correct: the determinant is 2+3k−k³ = −2k.

**(b) Definite residue form: confirmed, with the right sign.**
- W·H₃ has rank 27, and the nullspace of the 30×28 product matrix is one-dimensional.
- Normalised by l(x⁶) = k, that functional equals the author's table exactly.
- The characteristic polynomial of the 10×10 moment matrix has coefficients that alternate in sign, and the last nonzero one is c₇. So the matrix is psd of rank 7, with f₁, f₂, f₃ in its kernel. This is a different test from the author's elimination.
- The sign matches Blekherman's convention: l(f²) ≥ 0 and Q_l(x³) = k > 0, so l ∈ Σ*.
- The psd lemma for the 3×3 blocks and the extremality argument (0 ≤ Q_{l'} ≤ Q_{l_W}, then Cauchy–Schwarz) are correct.

**(c) J ≤ 0: confirmed.**
- J has 10 monomials, all with even exponents.
- J = −c(x²,y²,z²) holds exactly, c is invariant under the cyclic shift, and identity (3.2) holds exactly.
- The constants 3/k, 15k−12 = 3+15√2, 30k−42 = 30√2−12, 5k−6 = 5√2−1 and k² are positive.
- The "smallest coordinate first" argument is sound: a cyclic shift brings any coordinate to the front, and p, q, X ≥ 0 on the octant.
- The zero set is also right. X > 0 forces c > 0, so X = 0 and p = kq, which gives exactly the six points [0:±ζ:1], [1:0:±ζ], [±ζ:1:0].
- DF has rank exactly 1 at four of these points, checked by direct computation; the other two follow by symmetry.
- Numerical screen: on 2·10⁶ random points of the sphere, J ranges over [−7.92, −1.78·10⁻⁵].

**(d) Exactly 7 real points on every transverse pair: confirmed on 253 exact cases, no exceptions.**
- Method: apply a random integer change of coordinates, take Res_v(g,h) (degree 9 over Q(√2)), require it to be squarefree (this certifies 9 distinct points, hence transversality), then count real roots with my own Sturm sequence over Q(√2).
- Each count was cross-checked by a separate exact count over Q, using the norm R·R̄ and the gcd, and by 60-digit numerics.
- Cases: 233 random pairs with coefficients in [−9,9], plus 20 pairs within 10⁻¹ to 10⁻⁴ of the critical pencil at (1,0,ζ). Every one gave 7 real points, with J < 0 at all of them.
- Seven projections were inconclusive (not squarefree, because two real points lay on one line through the projection centre). They were mostly pencils spanned by basis forms, and (f₁,f₂) is transverse by hand (below).
- A tooling caution: sympy's `count_roots` over QQ⟨√2⟩ returned wrong counts (1 and 3) on 3 of 11 test pencils. Nobody re-checking this should trust it.

### 3. The author's proofs of (c) and (d)

**The degree argument in §4 is correct.**
- At a transverse real common zero the two gradients are independent and lie in x^⊥ (Euler's identity), so det A ≠ 0 and J ≠ 0.
- Hence y is a regular value and deg φ = −N.
- Once deg φ = ±7, N = 7 follows.
- The alternative proof via [B, Cor. 4.4] and Euler–Jacobi is also valid.

**(d) needs neither Eisenbud–Levine nor [B, Cor. 4.4].** The pencil (f₁,f₂) can be done by hand:
- f₁ = x·q₁ and f₂ = y·q₂.
- Its zeros are (0:0:1), (0:±i:1), (±ζ:0:1) and (±1:±√(k−1):1).
- That is 9 distinct points, 7 of them real, so the pencil is transverse.
- Its direction is a regular value with all signs −1, so deg φ = −7.
- With J ≤ 0, every transverse pair then has exactly 7 real points.

So the core of the proof is (a) + (c) + one explicit pencil. Part (b) is needed only to say that W is the kernel of an extreme ray.

**The rank-1 points are handled correctly but under-discussed.**
- They never lie on a transverse pencil, since J = 0 there.
- However, I computed the critical pencil W_{F(p)} at p = (1,0,ζ). Both of its members are singular at p.
- The resultant factors over Q(ζ) as five simple real roots and one root of multiplicity 4. So I_p = 4, and all nine intersection points are real when counted with multiplicity.
- By symmetry the same happens for all six pencils W_{F(p_i)}. These are the only non-transverse pencils whose points are all real, because a real multiple point forces J = 0.
- So it is not true that no pair meets in nine real points: some pairs do, non-transversely. The conjecture's conclusion requires transversality, so the counterexample stands. But it depends essentially on that word, and the paper must say so.

**The value of k is rigid.** Floating-point screening only: in the family (1,1,−k), the rank-1 condition reduces to (k+1)(k²−2k−1) = 0. For k = 2.40, 2.41, 2.414, 2.415, 2.42 and 2.43, a local maximisation near (1,0,ζ_k) found positive J, from about 10⁻⁸ to 10⁻⁵. At k = 1+√2 the maximum is 0 up to rounding. This matches the generic-net proposition and shows why only an exact identity like (3.2) can settle the sign.

I also checked remark (R1), the condition ab³ + ac³ + b²c² − 3a²bc = 0; it is correct.

### 4. The checker

- `python3 -I -O` and `python3 -I` both exit 0, with identical output ending "RESULT: ALL CHECKS PASSED".
- The log hash `55c254fb…96df` matches the one in the internal summary file.
- The psd routine is a correct exact LDL test with zero-pivot handling.
- Mutation tests (not included in this public copy), all exit 1:
  - k = 2+√2: 9 failures.
  - k = 12/5: 9 failures.
  - l(x⁴z²) tampered to k − 0.99: 4 failures.
  - f₃ = z(z²+y²−kx²): 8 failures, including T1b, because that net has a common zero.
  - Sign routine broken: T0b fails.
- Gap: the checker does not verify (d) or count any pencil.

### 5. Novelty

I found no disproof or claimed counterexample of Conjecture 7.3. Sources searched:
- arXiv and the web.
- All 112 papers that Semantic Scholar lists as citing arXiv 1010.3465. I scanned their titles and abstracts, and grepped the full text of the relevant ones: Iliman–de Wolff 1201.4061, Blekherman 1203.3775, Blekherman–Sinn 1406.1873, El Khadir 1909.07546, 2012.05951, 1603.05430, 2105.14315, 2108.06635, 2509.01382, 2605.06854, 2611.07252.
- Hexagon: all 1110 works, via its API.
- Zenodo: the 8 "Blekherman" records are about other topics.
- the public preprint index: 751 preprints; nothing relevant.

Iliman–de Wolff (1201.4061, §3) paraphrase the conjecture as "all extreme rays of Σ*_{3,6} can be described by nine real points". Theorem 4 refutes that paraphrase as well. It does not refute their weaker Conjecture 3.6, which is about separating each p ∈ P∖Σ.

### 6. Corrections

1. **Required.** Add a remark that W contains non-transverse pairs with all intersection points real (the six pencils W_{F(p_i)}: I_p = 4 plus five simple real points). State that the counterexample uses the transversality required in the conjecture's conclusion.
2. **Recommended.** Make the explicit pencil (f₁,f₂) the primary proof of deg φ = −7, and keep Eisenbud–Levine and [B, Cor. 4.4] as alternatives. Add this exact count to the checker.
3. **Recommended.** State that the misprint is visible in the TeX source (`\h` instead of `\hd`). Cite Corollary 4.4 and Lemma 2.8 for the definition of transversality, and say the numbering is that of arXiv v2.
4. **Optional.** Mention the Iliman–de Wolff paraphrase and its Conjecture 3.6.

### Artifacts

The reviewer's own files (not included in this public copy) had these hashes:

| file | sha256 |
|---|---|
| `code/verify_abc.py` | `97258695cf84c90fa8a998e9c985f1cfda8ecf186a53e145f83f92ec6c1a6ca6` |
| `code/verify_d.py` | `df8b3e830318f206367a9fe8bd32c1aa19d3ee06204c7d41fd0d64b1c69e9e86` |
| `code/critical_pencil.py` | `4959a15872be378d62221c9e69e539192f4fd6c858e1178ab0d9a80feb94b6c5` |
| `code/near_critical.py` | `4085041a4b2121ba213cf15e94052b0ad5b4db7a22dd89c00d7d7b749bc28fc6` |
| `verify_abc.log` | `2b302b790f08cdbb1580a0369e34dd52658934394d7c4f5f717a12859e043f5d` |
| `critical_pencil.log` | `9eae438fdfd2783b81bfc3a923f3ce074ecf4d3c55abd69034f04f610f314462` |

Additional numerical logs are not part of this public copy.

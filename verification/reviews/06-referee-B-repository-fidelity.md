# Fidelity review B: convex-ternary-sextics

## 1. Hash check

- The top-level `SHA256SUMS` hashes to `e3a478003ccfc27d554ef23819cc74372948fc9a57d7321d92d068b8528a4b3e`, as expected.
- `sha256sum -c` gives OK for every entry at three levels: the top level (26 entries), `paper/` (5) and `verification/` (13). Each manifest covers every file at its level except itself.
- Comparison with the ground truth:

| file in folder | folder sha256 | accepted source sha256 | relation |
|---|---|---|---|
| `counterexample proof record copy (reviewed version)` | `b18af51df2c886ade3efed0041c8788c322fa841936bd9cbe027dd69a56e7f9d` | `b18af51df2c886ade3efed0041c8788c322fa841936bd9cbe027dd69a56e7f9d` | identical |
| `main proof record copy (reviewed version)` | `96524ba5a6cae704a4bb6c034a2a30d8164838712f14ed1d2db448f8cf17fd1a` | `148a98553e271554abe614ff58eae5877643354d4c38a3653d4997ed77d86c53` | one word differs (line 317: "internal folder" became "supplementary folder"); this is documented in `verification/README.md` |
| `check_q2_convex_sextic.py` | `9fd82fb7a4cd777cac5bb01565cea38760512dcb197726f1b27651a4ce5196f8` | same | identical |
| `check_conj73_counterexample.py` | `ac15df26772e723b22dcae0b5ebc0f44a6a74df2f1ccbaf471d600fc99b08d21` | same | identical |
| recorded outputs | `1c584f1c5b3daa0cbf0a4c70e6a5a7045ae83c501184f02708c20872cd78c967`, `55c254fbee45f73d3bca25a52b2039f9074fe264cc3d450b9cbfc5471ed696df` | match the logs bound in the source reviews | identical |

- After this review the folder still verifies with no new files. All runs were made from a copy.

## 2. Statements check

What a complete proof of Theorem 1.1 (main.tex:45–51) needs:

1. Σ is closed. Separation plus an extreme-ray decomposition of Σ\* then gives an extreme ℓ with ℓ(p)<0 when p ∉ Σ.
2. A classification of the extreme rays of Σ\*₃,₆: point evaluations, or ℓ_W for a net W with no common complex zero and a definite residue form.
3. The inequality ℓ_W(p) ≥ 0 for convex p, at least on a dense subset of these nets.
4. A density argument inside the set D of definite nets, plus continuity of W ↦ ℓ_W, to pass to all of D.

What Theorem 1.2 (main.tex:57–72) needs:

- (a) an exact elimination;
- (b) ℓ vanishes on W·H₃, Q_ℓ is psd of rank 7 with kernel W, and the ray is extreme;
- (c) a certificate that J ≤ 0;
- (d) every transverse pair gives a regular value of F/|F|, plus the degree;
- the exact text of Conjecture 7.3, so that both its hypothesis and the failure of its conclusion can be checked.

The paper supplies all of these. Two caveats:

- Item 2 is imported from Blekherman with an imprecise citation (R1).
- The conjecture is only paraphrased, and "transverse pair" is never defined (R3).

I checked Conjecture 7.3 against the arXiv v2 text of Blekherman 1010.3465 (source copy). For (3,6) the hypotheses are V_C(W)=∅ and "every transverse pair has at most one complex pair". The conclusion is "some pair meets transversely in only real points". W meets both hypotheses and fails the conclusion. So the literal conjecture is refuted, not a weaker variant. W is also the kernel of an extreme ray, so the narrower extreme-ray reading is refuted too. The version that counts multiplicities is not refuted, and the paper says so correctly (main.tex:325).

## 3. Attack results per step

- **Section 2 (main.tex:80–106): duality and closedness.** Correct, including the trace normalisation ℓ(e) and the compact slice. Convex forms are nonnegative (main.tex:91), so point evaluations never separate.
- **Proposition 3.2 (main.tex:125–131): extreme rays.**
  - The statement is true. I re-derived the dimension claim: extremality forces W·H₃ to have codimension 1, and the Gorenstein pairing then forces dim W = 3.
  - But the proof cites "Blekherman's description" with no `\cite` and gives no reason for "dim ker Q_ℓ = 3" (R1).
- **Section 3, last paragraph (main.tex:132): G open, D open, ℓ_W continuous.** Correct.
- **Proposition 4.1 (main.tex:135–175): the real-pencil inequality.** Correct throughout.
  - u_i ≠ 0 (Chasles); a_i f₃(v_i) = κu_i with κ ≠ 0; exactly one negative weight; Σu_i²/a_i = 0, hence Σb_i = 1.
  - The Lagrange identity (main.tex:162) and the cube identity (main.tex:170) are re-verified exactly (my checks p1–p3). All three terms on the right are ≥ 0 by convexity.
  - It uses only Hessian ⪰ 0, so boundary cases of convexity (p with zeros) are covered.
  - Attribution is weakened relative to the source (R2).
- **Proposition 5.1 (main.tex:178–229): the degree argument.**
  - Step 1 is correct: I ⊇ m⁷, the smooth local algebra equals A_W, the hyperbolic part has signature 0, and the signature equals ±7.
  - Step 2 is correct: J = 3|F| det A and rank DF = 1 + rank dφ.
  - Step 3 is correct, but "In particular every fibre is finite" (main.tex:213) follows from the Bezout sentence, not from the transversality sentence it is attached to (O2).
  - Step 4 is correct.
  - Step 5 (main.tex:224) says "U … contains a regular value". It should say that φ(U) is open and contains a regular value by Sard (O3).
  - Step 6 is correct. Finite fibres exclude the collapsing example, and local homeomorphism, covering and simple connectivity give degree ±1, a contradiction.
  - Real versus complex base points: G is defined over C, and only the real rank condition is used. This is consistent.
  - Multiplicities: transversality at a real point is equivalent to J ≠ 0 there. This holds both ways.
- **Proposition 5.3 and the proof of the main theorem (main.tex:236–253): density and the limit.**
  - Correct. I re-verified independently that the 54 products for F\* have rank 28 over Q (my check n1). The Fermat net gives 16 and the counterexample net gives 22 (negative controls).
  - Passing from generic to all nets works because D is open, ℓ_W is continuous with fixed normalisation, and ℓ ↦ ℓ(p) is continuous. No degenerate limits occur, since t → 0 inside D.
- **Consistency check.** Proposition 5.1 plus J ≤ 0 would contradict Theorem 1.2(d) unless W has real points where DF has rank 1. I verified rank exactly 1 at all six points (c6). The existing checker verifies only one of them, item T5. There is no inconsistency.
- **Theorem 1.2.**
  - (a) (main.tex:263): correct; det = −2k, and W·H₄ = H₇ has rank 36.
  - (b) (main.tex:270–297): correct; the table vanishes on all 30 products, Q_ℓ is psd of rank 7 with kernel W, and extremality holds. The justification "psd of rank 2" for the 3×3 block was dropped (O4).
  - (c) (main.tex:299–316): the identities J = −c(x²,y²,z²) and (eq:c2) hold exactly, the constants are positive, and the zero set is exactly the six points.
  - (d) (main.tex:319–323): correct. Independently of the Eisenbud–Levine–Khimshiashvili formula, the pencil ⟨f₁,f₂⟩ has 9 distinct points, 7 of them real, with J < 0 at all seven, so deg φ = −7. I also computed ℓ(J) = −54k, which is consistent.
- **Remark on the six rank-one pencils (main.tex:325).** True, by my exact check m1–m10 and the explicit points. For p₀ = [0:ζ:1] the pencil is ⟨f₁,(k−1)f₂+ζf₃⟩. Its nine points are p₀ with multiplicity 4 (2 from the line plus 2 from the conic), the point [0:−1:ζ(k−1)], and the four points [±1:−1:√2/ζ] and [±2k:ζ(k−1):k+1] (conic parameters t = ±k and t = ±1/ζ). The paper gives no proof, and the existing checker does not cover it (R5).
- **Symmetry sentence (main.tex:327): false as written.** Double sign changes generate a group of order 4, which is order 12 with the cyclic shift (exactly the rotational tetrahedral group). The order-24 group needs the single sign changes. All 8 sign changes do preserve W (s1, s2) (R4).
- **Scope paragraph (main.tex:332).**
  - "Iliman and de Wolff" is cited nowhere and is missing from `refs.bib`.
  - "El Khadir's statement that the second requirement is unnecessary" misattributes: El Khadir (§6) presents this as Blekherman's conjecture.
  - Their Conjecture 3.6 includes a (4,4) part, which the paper does not treat.
  - The (3,6) consequences are true (density plus openness of ℓ(p) < 0), but no argument is given (R6).
  - "boundary net" is misleading: W lies in the open set D (O7).

## 4. Source versus paper

**Steps dropped or weakened:**

| source | paper | finding |
|---|---|---|
| v2:97–103 cites [B, Cor 2.3, Lem 2.4, Lem 2.6, Thm 2.7] | main.tex:129, no citation | R1 |
| v2:24–27, 115, 128, 144: Prop 1 is El Khadir's [EK, Thms 3.1, 6.1], resting on [B, Thm 6.1, Lem 2.9, Lem 4.1] (a required correction in Q2 referee B, 02:137) | main.tex:135, named only, no citation | R2 |
| v2:273–276 and CONJ73:12–15 quote Conjecture 7.3 verbatim | main.tex:260 paraphrase; "transverse" undefined | R3 |
| CONJ73:69–71 psd-rank-2 lemma | main.tex:296 asserts it | O4 |
| v2:186 "by [EL] the class of J is nonzero" | main.tex:194, no citation | O5 |
| v2:215–216 local diffeomorphism, φ(U) open | main.tex:224 garbled | O3 |
| v2:26–27 statement of what is new | dropped | O12 |
| v2:236–244 proof of the weights remark | compressed sketch (main.tex:232–234) | O16 |
| CONJ73:32–33 "rotation group of the tetrahedron" | main.tex:327 altered, wrong generator description | R4 |

**New claims not in the proof records.** These come from reviewer corrections (03, 04) and have not been reviewed in their final form:

- the multiplicity remark (verified true; needs a proof, R5);
- the order-24 symmetry claim (true group, false description, R4);
- the Iliman–de Wolff / El Khadir sentence (R6);
- "arXiv version 2 numbering" (consistent with both conjecture reviews).

## 5. Computations

All runs were made on a temporary copy not included here.

**Shipped entry point.** `python3 -I verification/run.py` and `python3 -I -O verification/run.py`:
- both exit 0 with empty stderr;
- stdout is byte-identical, sha256 `5d586ac436ec98b894fac0f7781f39dad87ee8b1bf522703a08c54bbc03045f8`;
- both end with `RESULT: PASS convex-ternary-sextics exact verification`.

**My own checks.** Standard library only, exact arithmetic in Q(ζ) with ζ⁴ = 2ζ² + 1 (so k = ζ²), rigorous interval sign test, no `assert`.

| run | script sha256 | output sha256 | result |
|---|---|---|---|
| independent exact checker, plain and optimized | `30435a3e86a5c9283ddac5bbdef1f0e8f9de57a4f86d3f5b78e0e6cd455c7443` | `40cd66acd90998975917d5d019407d2145637ccdf6ffacc5f460429905e5dba7` (identical under -O) | `ALL 47 CHECKS PASSED`, 13 negative controls rejected |
| independent explicit-point checker | `1745e34bf46d29def45e75c78a306faee5fa7cfd44677d795062a10a6c16060e` | `f04b8570014f5c6248ebb3d008d1f269c33f1baa2130c95939331274c93e3db3` (identical under -O) | passes, with 1 negative control |
| independent auxiliary conic-factor calculation | `225f2986e3b1e74cf61011bda6330f03754c7016a2800b360d216a246ab9482d` | not hashed | prints the residual conic factor t² − (k−2) = t² − 1/ζ² exactly |

What the independent exact checker covers:
- (a): the determinant, and W·H₄ = H₇ (36);
- (b): the table on 30 products, rank 27, psd rank 7, the block kernel;
- (c): J = −c, (eq:c2), cyclic invariance, the constants, rank 1 at all six points, ℓ(J) = −54k;
- (d): the explicit pencil;
- m1–m10: the multiplicity remark;
- s1–s2: the symmetry group orders 4, 12, 24;
- p1–p3: the cube, Hessian and Lagrange identities;
- n1: rank 28.

**Paper rebuild.** The rebuilt PDF's text is identical to the shipped `main.pdf` text (sha256 `5cca422498a6953dcdbdca9d70c2d82e1f1717478409cbf9b0d7bf3e6a595ff0`). The log has no overfull boxes and no undefined references.

**Markdown math checker** (run on a temporary copy): PASS under both -I and -I -O.

## 6. Public readiness

- **Name scan:** clean on all 26 non-PDF files and on both PDF-text outputs.
- **forbidden-check:** 6 hits, all on the AI-declaration line (main.tex:341 and its PDF rendering). That paragraph is where these names are allowed.
- **Other scans:** no local paths in any file. The PDF metadata is neutral (creator and producer only).
- **Public review copies:**
  - All four verdicts and all correction lists are kept. Edits are confined to paths and repository names.
  - Two corrections were corrupted by path substitution, which changes their meaning:
    - 01:141 now reads "`verification/core/checkers/` and `verification/core/checkers/` paths" (originally `checkers/` and `probes/`);
    - 04:102 now reads "given as `verification/core/checkers/` but the file sits at the top level". This is false in this repository; it originally said `checkers/`.
  - Leftovers: a headerless table (01:16–24), the placeholder "the local review artifact" (03:121), a process word (01:66, 04:26), the internal summary file (not included), and the awkward "the public preprint index CONTENTS.md" (02:132).
- **Public proof records** refer to files that are absent: `probes/…`, the quaternary-quartic note, and old `checkers/` paths (main proof record copy, lines 3, 294, 317–325; counterexample proof record copy, lines 3, 122, 143; reviewed version).
- **Placeholders:**
  - "Authors to be decided" (main.tex:31);
  - "Funding. To be decided." (main.tex:335), which is inconsistent with the acknowledgement at README.md:41;
  - the CITATION.cff author, encoded as family name "decided", given name "To be".
- **Runner:** `verification/run.py` writes its negative-control temporary directory inside the repository root, so it fails on a read-only checkout.

## 7. REQUIRED fixes

After making the edits: rebuild `main.pdf`, then regenerate `paper/SHA256SUMS`, `verification/SHA256SUMS` and the top-level `SHA256SUMS`. The checker bindings in `run.py` are not affected.

- **R1 (main.tex:129).** Replace the proof with: "For an extreme ray generator ℓ, \cite[Corollary 2.3]{Blekherman2012} gives that either Q_ℓ has rank one or the forms in ker Q_ℓ have no common zero in P²(C). In the rank-one case \cite[Lemma 2.4]{Blekherman2012} and positive semidefiniteness make ℓ a positive multiple of a point evaluation. Otherwise W = ker Q_ℓ has dimension 3 by \cite[Theorem 2.7]{Blekherman2012} (stated there as rank Q_ℓ = 7), so W ∈ G; by \cite[Lemma 2.6]{Blekherman2012} ℓ vanishes on W·H₃, hence is a multiple of ℓ_W, and positive semidefiniteness makes W definite. (Numbering of arXiv:1010.3465v2.)"
- **R2 (main.tex:135).** Change the header to `[El Khadir {\cite[Theorems 3.1 and 6.1]{ElKhadir2020}}]`. Add before the proof: "This is El Khadir's first requirement, inequality (6.1) of \cite[Theorem 6.1]{ElKhadir2020}, which rests on \cite[Lemma 2.9, Lemma 4.1 and Theorem 6.1]{Blekherman2012}; we give a self-contained proof."
- **R3 (main.tex:57–72 and 260).**
  - In Theorem 1.2, before (a), add: "A *transverse pair* is a pair of elements of W with nine distinct common zeros in P²(C)."
  - Replace the paraphrase at line 260 with the verbatim statement: "Conjecture 7.3 of \cite{Blekherman2012} (arXiv v2 numbering; the printed H_{n,2d} is a misprint for H_{n,d}): *Suppose that for the cases (3,6) and (4,4), W is an n-dimensional subspace of H_{n,d} such that V_C(W)=∅ and any collection of forms f₁,…,f_{n−1} intersecting transversely in W has at most 1 complex pair of zeroes. Then there exist forms f₁,…,f_{n−1} ∈ W intersecting transversely in only real points.* For (3,6), transverse intersection means nine distinct common zeros \cite[Lemma 2.8]{Blekherman2012}."
- **R4 (main.tex:327).** Replace "under the eight sign changes generated by changing the signs of two coordinates" with "under all eight sign changes (x,y,z) ↦ (±x,±y,±z), each of which maps every f_i to ±f_i". Optionally add: "the double sign changes and the cyclic shift alone form the rotational tetrahedral group of order 12."
- **R5 (main.tex:325).** After "five points are simple", add the proof: "For p₀=[0:ζ:1] one has F(p₀)=(0,ζ(k+1),1−k²), so the pencil is ⟨f₁,(k−1)f₂+ζf₃⟩; both generators are singular at p₀. The line x=0 meets the second generator at p₀ with multiplicity 2 and at [0:−1:ζ(k−1)]. The conic x²+y²=kz², parametrized by (2ζt, ζ(1−t²), 1+t²), meets it at t=0 (that is, p₀) with multiplicity 2 and simply at t=±k and t=±1/ζ, namely [±1:−1:√2/ζ] and [±2k:ζ(k−1):k+1]. The other five pencils follow by the symmetries."
- **R6 (main.tex:332, and refs.bib).**
  - Either delete the clause from "but it does not refute the weaker consequences" through "openness of strict separation".
  - Or replace it with: "It also refutes the paraphrase of Iliman and de Wolff \cite[§3]{IlimanDeWolff2012} that every extreme ray of Σ\*₃,₆ is described by nine real points (if ℓ_W were a combination of evaluations at nine real points, the cubics through them would lie in ker B_{ℓ_W}=W and form a transverse totally real pair). It refutes neither the (3,6) case of their Conjecture 3.6 nor the statement, which El Khadir \cite[§6]{ElKhadir2020} draws from Conjecture 7.3, that condition (6.2) of \cite[Theorem 6.1]{ElKhadir2020} is not needed: for p ∈ P₃,₆∖Σ, an extreme ray with ℓ_{W₀}(p)<0 is approximated by ℓ_{W_t} with W_t as in Propositions 5.1 and 5.3, and ℓ_{W_t}(p)<0 for small t."
  - With that option, add the bib entry: S. Iliman, T. de Wolff, *Separating inequalities for nonnegative polynomials that are not sums of squares*, arXiv:1201.4061 (journal data to be confirmed).
- **R7 (verification/reviews/01-referee-A-convex-sextic.md:141 and 04-referee-B-conjecture-counterexample.md:102).** Restore the original wording:
  - "The text refers to `checkers/` and `probes/` paths, but the R5 probe scripts are not in the reviewed files."
  - "The checker path is given as `checkers/` but the file sits at the top level of the reviewed files."
- **R8 (before any public release; owner decision).** Fill in the authors (main.tex:31, CITATION.cff) and the Funding paragraph (main.tex:335), consistently with README.md:41.

## 8. OPTIONAL fixes

- **O1 (main.tex:77):** write "for every real x≠0".
- **O2 (main.tex:211–214):** move "in particular every fibre is finite" to directly after the Bezout sentence.
- **O3 (main.tex:224):** write "φ is a local diffeomorphism on U={εJ<0}, so φ(U) is open and, by Sard's theorem, contains a regular value."
- **O4 (main.tex:296):** add "A symmetric matrix with a kernel vector whose first coordinate is nonzero and a positive definite complementary 2×2 block is positive semidefinite of rank two."
- **O5 (main.tex:194):** cite \cite{EisenbudLevine1977} for J ≠ 0 in A_W.
- **O6 (main.tex:330):** say the rank-one calculation uses exact arithmetic in Q(√k), not only Q(√2).
- **O7 (main.tex:332):** replace "boundary net" with "exceptional net (it lies in D but has real points where DF has rank one)".
- **O8 (main.tex:255):** add a one-line proof of Corollary 5.4 (Theorem 1.1 gives Σ\* ⊆ C\*, and C\* is that closed cone by bipolarity).
- **O9 (main.tex:87, 159):** define P(a^i,b^{6−i}) and v^{(3)} = v⊗v⊗v.
- **O10 (refs.bib):** add theorem numbers (EGH Theorem CB3; Fulton 5.3 and 5.5; EL Theorem 1.2), a Khimshiashvili 1977 reference, a source for Parrilo's 2007 question, and correct the Fulton edition data.
- **O11:** use the title "…to Blekherman's Conjecture 7.3".
- **O12:** add one sentence on what is new: Propositions 5.1 and 5.3 and the limit argument.
- **O13 (reviews):**
  - put a header on the table at 01:16–24, e.g. "Referee's own files (not included in this public copy)";
  - reword 03:121 the same way;
  - replace the old request label with "the review request" (01:66, 04:26);
  - fix "the public preprint index CONTENTS.md" (02:132);
  - note in `reviews/README.md` that the internal summary file was a summary of the reviewed files and is not reproduced.
- **O14 (`verification/README.md`):** state that the screening scripts (`probes/`) and the (4,4) write-up named in the proof records are not included.
- **O15 (`verification/run.py`):** use the system temporary directory for the negative control.
- **O16 (main.tex:232–234):** either restore the source proof of the weights remark or shorten it to a cited statement.
- **O17 (main.tex:319–323):** mention the explicit pencil ⟨f₁,f₂⟩ (points (0:0:1), (±ζ:0:1), (±1:±√(k−1):1), (0:±i:1)) as a proof of deg φ = −7 that does not use the signature formula.

## 9. Verdict

**ACCEPT WITH FIXES.**

Every mathematical step of both theorems survived the attacks above. Every quoted constant and explicit polynomial checks exactly, including all six rank-one points and the multiplicity remark. The counterexample refutes Conjecture 7.3 as literally stated.

The fixes are:
- citation and attribution of imported steps (R1, R2);
- the missing statement of the conjecture and the definition of "transverse" (R3);
- one false sentence (R4);
- two remarks without support, one of them uncited and overreaching (R5, R6);
- two corrupted corrections in the public review copies (R7);
- the owner's placeholders (R8).

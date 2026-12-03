# Referee report 2 of 2: "Every convex ternary sextic is a sum of squares of cubics"

**Verdict: ACCEPT WITH CORRECTIONS.** I could not break the proof. Every step either checked out by hand or I re-derived it independently, and no numerical test turned up a counterexample. The corrections needed are about attribution and wording, not mathematics.

## Hashes reviewed

All four match the reviewed files' SHA256SUMS.

| file | sha256 |
|---|---|
| main proof record | 46d7de67185186da91441cc394451ce02644cd5812325a260fc4b913c9ba31ef |
| check_q2_convex_sextic.py | 9fd82fb7a4cd777cac5bb01565cea38760512dcb197726f1b27651a4ce5196f8 |
| internal summary file (not included) | a200701e77a89cd3e199d075bdf588c15fc30c3e86ea5a420cc6d9cb5e10762c |
| SHA256SUMS | 2bd19b588ae9faff67b0d931a0d57b0c28d924e622d27f9c60fec929bc78db8e |

Additional scratch work is not part of this public copy.

## 1. Attack before reading the proof (SCREENING, floating point)

**Random rays to the convex boundary.**
- Method: 600 forms r³ + t·h, with h random and t pushed to the largest value keeping the Hessian PSD on a 3000-point grid. Convexity was re-checked on 40,000 points.
- Each form was then tested by an SDP for max λ such that p − λr³ is SOS.
- Result: every one was SOS. The smallest margin was λ = 0.0146 (coefficients normalised to max 1).

**Alternating separation search.**
- One step minimises l(p) over grid-convex p (Hessian ⪰ 0 at 1200 points, average of p over the sphere = 1), with l fixed.
- The other step takes the SOS dual functional of the minimiser.
- 12 starts × 6 rounds always converged to l(p*) ≈ 0 with SOS margins of ±6e−8, which is solver tolerance. These limits are degenerate forms with real zeros, where both cones touch. No separating functional appeared.

**Direct dual test on extreme rays.**
- For 61 extreme rays l_W (53 nine-point nets after random walks inside D, plus 8 nets near the boundary from the climbs below), I minimised l over the grid-relaxed convex cone.
- Every minimum was strictly positive; the smallest was 1.8e−5.
- The grid relaxation contains C, so this is numerical evidence that these l are positive on C \ {0}.

**Definite nets are rare under Gaussian sampling.** Out of 4000 random nets, the residue-form signatures were:

| signature | count |
|---|---|
| (4,3) | 3760 |
| (5,2) | 237 |
| (6,1) | 3 |
| (7,0) | 0 |

So I built definite nets from pencils with nine real points (products of lines), then moved them around inside D by random walks. Since the signature is locally constant on complete-intersection nets, it can only change across nets with a common real zero.

**An independent proof of Proposition 1, found before reading it.** Let N = p^{1/6}, which is a seminorm when p is convex.
- By Hahn–Banach, pick a linear φ with φ(v_9) = N(v_9) and |φ| ≤ N.
- Apply the Cayley–Bacharach relation to the cubic φ³. This gives |u_9| N(v_9)³ ≤ Σ_{i≤8} |u_i| N(v_i)³.
- Cauchy–Schwarz together with Σ u_i²/a_i = 0 then gives l_W(p) ≥ 0.
- So Prop. 1 holds even for p = N⁶ with any seminorm N. The reviewed files' route via identity (3.3) is equally valid.

## 2. The proof, step by step

**(2.2) Blekherman's description of the extreme rays.** I checked each cited statement against the arXiv text of 1010.3465v2:
- Corollary 2.3: rank 1, or the kernel has no common zero, real or complex.
- Lemma 2.4: rank 1 means a point evaluation.
- Theorem 2.5: Gorenstein with socle in degree n(d−1).
- Lemma 2.6: characterisation of the kernel.
- Theorem 2.7: rank = dim H_{n,d} − n = 7.
- Lemma 2.9: Cayley–Bacharach relation with all u_i nonzero.
- Lemma 4.1 and Theorem 6.1: the a_i and Σu_i²/a_i = 0.
- Corollary 4.4 and Conjecture 7.3: as paraphrased in R1. The conjecture has a typo in the original, "H_{n,2d}" where H_{n,d} is meant.

All are used as stated. I also re-derived Cor. 2.3 and Thm. 2.7 from scratch, using face dimensions plus Bezout, so (2.2) does not hinge on the citation numbers.

**Step 1 (signature formula).** This is correct.
- The local algebra of the germ is A_W, because I ⊇ m⁷.
- The functional λ = ±l_W composed with the projection to A_6 is well defined.
- The 27-dimensional form splits as A_3 plus a hyperbolic part: A_0 ⊕ A_1 ⊕ A_2 and A_4 ⊕ A_5 ⊕ A_6 are totally isotropic of dimension 10 each, and both are orthogonal to A_3. So the signature equals the signature on H_3/W, which is ±7 for a definite net.
- Screening confirmation: on 60 random nets, the degree computed as (1/4π)∫ det DF/(3|F|³) over the sphere matched the signature, oriented so that l(J) > 0, every time (±1, ±3).

**Step 2 (Jacobian and sphere map).** I verified J = 3|F| det A, where A is the tangential block, in the oriented bases (e₁, e₂, x) and (e₁′, e₂′, y). It follows that rank DF = 1 + rank dφ.

**Steps 3–5 (counting the fibre).** These are correct.
- W_y has no fixed component, so it has 9 base points in P²(C) counted with multiplicity.
- x and −x are never both in the same fibre, because F is odd.
- At a point with J ≠ 0 the base point has multiplicity 1.
- A regular fibre therefore has N₊ − N₋ = 7 and N₊ + N₋ ≤ 9, so it is (7,0) or (8,1).
- In the (8,1) case, all nine base points are real and distinct.
- The converse also holds: at a transversal base point, Euler's formula forces J ≠ 0. So a pencil with 9 distinct real base points implies the corresponding value is regular, which forces (8,1) and hence J < 0 somewhere. This proves "nine-point pair ⇔ J takes both signs", as claimed in R1.
- Screening: with a solver that finds all 9 roots and refines them by complex Newton steps, 5 definite nets × 200 regular values gave only (7,0) or (8,1) up to orientation. A further 24 nets after random walks × 150 values gave the same, with degree ±7.

**Step 6 (local homeomorphism).** This was the step I expected to fail. It is correct, but only because of the finite-fibre hypothesis.
- In general, constant-sign Jacobian plus rank ≥ 1 does not give local injectivity. For example, (u,v) ↦ (v, uv²) has Jacobian −v² ≤ 0, rank ≥ 1 everywhere, and collapses the u-axis to a point.
- The proof avoids this case explicitly: v ↦ g(u,v) is monotone, and it cannot be constant on an interval because fibres are finite (Bezout).
- From there, invariance of domain, then covering, then simple connectivity give degree ±1, which contradicts degree 7.

**Proposition 3 and §6 (density and limit).** These are correct.
- Δ(t) is a polynomial with Δ(1) ≠ 0, so it vanishes at only finitely many t.
- D is open, and W ↦ l_W is continuous on D (the 30×28 product matrix has constant rank 27).
- Nonnegativity on C is a closed condition, so it passes to the limit.
- Screening: along the segment F₀ + t(F* − F₀), every tested net stayed definite for t ≤ 1e−4. Larger t can leave D, which is harmless.
- I also checked an alternative density argument: the first-order term ε·tr(adj DF · DH) at a zero of J (second order at rank 1) lets one make J negative while staying in D.

**Proposition 1.** I re-derived (3.2) by hand; it needs Σb_i = 1, which follows from (3.1). I also re-derived (3.3) from 4(α³ − β³) = λ(λ² + 3σ²). Convexity makes all three terms nonnegative: P(λ⁴,σ²) ≥ 0, P(σ⁴,λ²) ≥ 0 and p(λ) ≥ 0.

**Trying to find a definite net with no nine-point pair (SCREENING).**
- I ran 8 hill-climbs inside D maximising min(J/|F|³) / max(J/|F|³).
- They reached values between −3.8e−5 and −5e−4 while staying well inside D (smallest residue-form eigenvalue between 3e−4 and 6e−3).
- None ever reached ≥ 0, which matches Step 6.
- Nine-point pencils were still present in each final net, though the share of regular values with an (8,1) fibre fell to about 2%.
- So the exceptional nets of R1 (definite, with one-signed J, which must have a real point where DF has rank 1) may exist as limits. If they exist they would contradict Conjecture 7.3 as stated. They are covered by Prop. 3 plus the limit argument and do not affect Theorem 1.

## 3. Checker

**Main runs.** From a copy, `python3 -I -O` and `python3 -I` both exit 0, with byte-identical output. The output's sha256, 1c584f1c5b3daa0cbf0a4c70e6a5a7045ae83c501184f02708c20872cd78c967, equals the log hash recorded in the internal summary file. There are 28 "ok" lines and the last line is `RESULT: ALL CHECKS PASSED`.

**Mutations.** All four were rejected with exit 1:

| mutation | checks that failed |
|---|---|
| f₃ coefficient of x³: −6 → −5 | 6 (X4, X5a, X7b, X9a, X9b, X10) |
| W* replaced by ⟨x³, y³, z³ + x²y⟩ | N1 |
| PSD routine made lenient (negative pivot replaced by its absolute value) | NC3, NC5, NC6 |
| weight constant 8 → 9 | 9 (X3–X10) |

**Independent check of [N1].** [N1] is the only computation the proof depends on. My own code (rank mod 2⁶¹−1, which bounds the rational rank from below) gives:

| net | rank of (2×2 minors of DF) · H₂ in H₆ |
|---|---|
| F* | 28 of 28 |
| Fermat control | 16 of 28 |
| perturbed control | 26 of 28 |

## 4. Novelty

- **El Khadir, arXiv 1909.07546.** He proves the (4,4) case and the (3,6) case conditional on Blekherman's Conjecture 7.3. In his §6, the obstacle he names is the extreme rays with one complex pair, where the constant B₃* > 1.
- **Ahmadi–Blekherman–Parrilo, arXiv 2404.14440.** Their Corollary 3.8 shows that convex ternary forms with a nonzero real zero are SOS. This confirms the description in the internal summary file, and it is why a counterexample would have to be strictly positive.
- **arXiv API searches** (convex + sextic(s); convex forms + sums of squares) returned only Blekherman 2009, El Khadir 2019, Saunderson 2021 and ABP 2024. None proves the theorem.
- **Hexagon:** no relevant entry. Its search page renders in JavaScript, so this check is shallow.
- **Zenodo API:** 0 hits for "convex ternary sextic".
- **A public repository of research manuscripts (CONTENTS.md):** no match for sums of squares, Blekherman, ternary, or convex form.
- **Conclusion:** the unconditional theorem appears to be new. The new part is Props. 2 and 3 plus the limit argument in §6, which make the complex-pair extreme rays unnecessary. Prop. 1 is essentially known.

## 5. Required corrections

1. **Attribution of Proposition 1.** Its content is El Khadir's "first requirement": his Theorem 6.1 combined with the inequality of his Theorem 3.1 with constant A₃* = 1, built on Blekherman's Theorem 6.1. The proof record credits only Blekherman for (b)–(d), and says in §0 only that El Khadir reduced the problem to the conjecture. It should state that Prop. 1 is El Khadir's, given here with a self-contained proof via (3.3). The internal summary file already says this; the proof file does not.
2. **Remark R1, "dense open subset of D".** Prop. 3 gives density only along segments. Openness needs one more sentence: having a real point where DF has rank ≤ 1 is a closed condition on D, by compactness of S². Alternatively, say "dense".
3. **Step 6 (recommended).** Add a sentence saying that the finiteness of fibres is essential, and why: a map with one-signed Jacobian and rank ≥ 1 can still collapse a curve, as in the example in §2.
4. **R1 (optional).** Quote Conjecture 7.3 with the typo H_{n,2d} → H_{n,d} corrected.

None of these affects the validity of Theorem 1.

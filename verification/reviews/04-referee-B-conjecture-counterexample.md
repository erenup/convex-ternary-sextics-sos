# Referee report 2 of 2: proposed counterexample to Blekherman's Conjecture 7.3, case (3,6)

**Verdict: ACCEPT WITH CORRECTIONS.** The corrections are minor and only affect the exposition. I found nothing wrong with the mathematics. As written, the conjecture says the net must contain two cubics that meet transversely in nine real points, and W refutes that statement.

**Reviewed files** (`sha256sum -c SHA256SUMS` passes):
- Source counterexample proof record: `b18af51df2c886ade3efed0041c8788c322fa841936bd9cbe027dd69a56e7f9d`
- check_conj73_counterexample.py: `ac15df26772e723b22dcae0b5ebc0f44a6a74df2f1ccbaf471d600fc99b08d21`
- main proof record: `148a98553e271554abe614ff58eae5877643354d4c38a3653d4997ed77d86c53`
- internal summary file (not included): `78ce49ee17932a9d62f4a2d53ee0392f7191f53ebf725b18521dbae4f83e9232`
- SHA256SUMS: `43818b31b9cff4e981c0be1a197d2ff8db3cec08860fce4d561757808ec388f5`

My scripts and outputs are not part of this public copy.

## 1. Floating-point screening (done before reading the proof)

Everything in this section is numerical screening, not proof.

- **Intersection counts.** A pencil in W is fixed by a normal vector c in RP². For each pencil I found all nine complex intersection points. I computed the resultant of the two cubics after a random rotation, recovered its coefficients by FFT, found the roots, and refined each point by Newton's method.
  - The solver passes its controls. It finds 9 real points for x(x²−z²), y(y²−z²). On random pairs of cubics the counts are {1, 3, 5, 7, 9} = {912, 879, 185, 23, 1}.
  - On W I sampled 800,000 pencils, half from a Fibonacci grid and half at random. Every pencil gave exactly 7 real points plus one complex pair.
  - The pencils that come closest to degenerating are six isolated pencils. Each one contains the rank-1 point p = [0:√k:1] or one of its symmetric images.
  - I zoomed in around these pencils at radii 2·10⁻², 2·10⁻³, 10⁻³, 10⁻⁴, 10⁻⁵ and 10⁻⁶, about 135,000 samples in all. Every sample gave 7.
  - Close to these pencils, the imaginary part of the complex pair shrinks like (distance)^½. That matches a quadratic local model in which the complex pair never becomes real.
  - One sample at radius 10⁻⁶ reported 9 real points, but two of its computed roots were identical. I recounted that pencil with an exact resultant and a Sturm sequence (√2 replaced by a 60-digit rational), and the count is 7. I also recounted five random pencils this way; all gave 7.
  - Control: changing k shows the solver can see 9 when it happens. k = 5 gives some pencils with 9; k = 2, 2.3, 2.5 and 3 give only 7.
- **Sign of J.** J has degree 6, so I normalised by |x|⁶. Sampling 4·10⁶ random points plus an 18·10⁶-point grid gave a minimum of −7.917 and a maximum of −4·10⁻⁷. Local maximisation from 400 random starts reaches about 0, and only at [0:±ζ:1] and its cyclic images, where ζ² = k. I never saw J > 0.
- **Residue form.** W·H₃ has rank 27, so the functional l_W is unique up to scale. The form (p,q) ↦ l_W(pq) on H₃ has 7 nonzero eigenvalues, all of the same sign, and its kernel is W. With l_W scaled so that this form is positive semidefinite (the sign for an element of Σ*), l_W(J) < 0.
  - For four random pencils I wrote l_W as a weighted sum Σ aᵢ·(evaluation at vᵢ) over the nine points. The seven real weights are all positive, which is the shape given by Blekherman's Theorem 7.1.
  - The product aᵢ·J(vᵢ) is the same at all nine points, namely −6k, so l_W(J) = −54k. This matches the exact value.

## 2. Exact verification

I wrote my own check in exact arithmetic over Q(√2), independent of the reviewed checker's arithmetic.

- **(a) No common complex zero.** I redid the hand proof; the determinant is −2k ≠ 0. Independently, W·H₄ = H₇ has exact rank 36.
- **(b) The residue form is definite.**
  - I computed l_W from the exact kernel of the 30×28 matrix of products, not from the displayed table. It agrees with the displayed values (k, 1, k−1, 1) up to scale.
  - The 10×10 Gram matrix has rank 7 and kernel containing f₁, f₂, f₃.
  - The characteristic polynomial det(λI − G) has signs alternating through degree 3, and its lowest three coefficients are 0. So the seven nonzero eigenvalues are all positive and the matrix is positive semidefinite of rank 7.
  - I also checked by hand the block argument on P_x: the kernel vector (1, 1, −k) and the 2×2 minor k − 2 > 0.
  - The deduction that l_W generates an extreme ray is correct.
- **(c) J ≤ 0.** I verified the identities J = −c(x², y², z²) (3.1), the shifted identity (3.2), and the cyclic invariance of c, all with exact symbolic algebra. The constants 3/k, 15k−12, 30k−42, 5k−6 and k² are positive. The step "c ≥ 0 when X is the smallest coordinate, then use cyclic shifts" is correct. The zero set is exactly the six points of RP² listed in the statement, and DF has rank 1 at [0:√k:1].
- **(d) Exactly seven real points.** Both proofs of (d) are sound.
  - At a real common zero of multiplicity 1, J ≠ 0, so every fibre over the corresponding point is regular. The degree of F/|F| is ±7 by Eisenbud–Levine. Since J < 0 at every fibre point, N = 7.
  - The sign works out: the functional with λ(J) > 0 is −l_W, which gives degree −7, and −7 = −N.
  - Non-real pencils have no real common zeros: a real point v needs F(v) parallel to c. So complex pairs do not change the picture.

## 3. The statement of Conjecture 7.3

I read arXiv 1010.3465v2 (8 February 2012). The JAMS site returned 403 to automated access, so I could not compare the published numbering.

The conjecture says: if W is an n-dimensional subspace with V_C(W) = ∅, and any forms in W that intersect transversely have at most one complex pair of common zeros, then some forms in W intersect transversely in real points only. The text has a misprint, H_{n,2d} for H_{n,d}, and the correction is right.

- **Transversality is required in the conclusion.** The conjecture does not ask for "nine real points counted with multiplicity".
- **The definiteness sign is consistent.** The displayed scaling has l_W(x⁶) = k > 0, and then Q_l is positive semidefinite, which is what an element of Σ* needs.
- **Pairs with multiplicity would satisfy a weaker conjecture.** This matters. The six non-transverse real pencils, those through the rank-1 points, are totally real counted with multiplicity. For example, ⟨f₁, 2k√k·f₂ + (3k+1)·f₃⟩ is singular at p = (0, √k, 1). I checked numerically at 50 digits that it has:
  - a real point of multiplicity 4 at p;
  - one further simple real point on the line x = 0, at y/z = −0.4551;
  - four further simple real points on the conic, at t = 0.427, 2.715, 5π/4 and 7π/4.

  So a version of the conjecture weakened to count multiplicity is **not** refuted by W.
- **Conclusion on the statement.** As written, the conjecture is refuted: both hypotheses hold and the conclusion fails. Since the conjecture is stated for (3,6) and (4,4) together, one failing case is enough.

## 4. Consistency with Theorem Q2

W is the boundary case predicted by the generic-net analysis: J is semidefinite and DF has rank 1 at real points.

- **Screening of l_W on convex forms.** I bounded the convex sextics from outside by imposing Hessian ≥ 0 at sample points, added cutting planes, and normalised the integral over the sphere to 1. The minimum of l_W was:
  - +16.86 on the four-dimensional subspace of forms with the same symmetries as l_W (any convex form can be averaged into it, so this loses nothing);
  - +16.83 on all 28 dimensions, at a form that is convex to within 10⁻⁹.
- **Control.** Replacing convexity by nonnegativity gives −6.97, so the test can detect negativity, and l_W does separate nonnegative forms from sums of squares.

There is no conflict with Theorem 1.

## 5. The checker

- Run from a copy with `python3 -I -O` and with plain `python3 -I`: ALL CHECKS PASSED, exit code 0, identical output.
- The code is standard library only. It works exactly in Q(√2), records failures without using `assert`, and its sign routine and positive-semidefinite routine are correct.
- **Mutations.** I tried 21 mutations:
  - k replaced by a rational approximation, or by 2;
  - one f₂ sign flipped, and an x/y swap in f₃;
  - three changes to the table of l values;
  - the constants −18 and 30k−42 changed;
  - the sign routine broken two ways;
  - the positive-semidefinite test forced to accept, or with its zero-row test disabled;
  - the rank function returning a constant;
  - the multiplication in Q(√2) broken;
  - the derivative routine broken, and the Jacobian built from the wrong derivative.

  Every one makes the checker fail with exit code 1. The only mutation that passes is disabling the failure recording itself, as expected.
- As the proof says, the deduction of (d) is not machine-checked.

## 6. Novelty

I found no known counterexample. I searched the web and arXiv (Blekherman–Sinn 1406.1873; Iliman–de Wolff 1201.4061; Blekherman, Positive Gorenstein ideals 1203.3775; Blekherman–Hauenstein–Ottem–Ranestad–Sturmfels 1107.1846; El Khadir 1909.07546; Henrion 2509.01382; the Blekherman–Parrilo–Thomas book chapter). There were no hits on Zenodo or Hexagon. El Khadir and Iliman–de Wolff restate the conjecture without settling it.

## Required corrections (expository)

1. **Add a remark on the six rank-1 pencils.** Each has all nine intersection points real counted with multiplicity (4 + 1 + 1 + 1 + 1 + 1). The counterexample therefore depends on the word "transversely", and a version counting multiplicity is not refuted.
2. **Sharpen (R2) on what survives.** W refutes the literal conjecture, and also the paraphrase in Iliman–de Wolff ("every extreme ray is described by nine real points" in the sense of Theorem 6.1). It does not refute the consequences used in the literature: El Khadir's "the second requirement is not needed" and Iliman–de Wolff's Conjecture 3.6. Both follow from Q2's density argument together with openness of the condition l(p) < 0.
3. **Small fixes:**
   - The checker path is given as `checkers/` but the file sits at the top level of the reviewed files.
   - Negative controls NC2 and NC5 are missing from the numbering.
   - The net is invariant under all eight sign changes, a group of order 24, which is larger than the tetrahedral rotation group named in the text.
   - The text should say the numbering is that of arXiv v2.

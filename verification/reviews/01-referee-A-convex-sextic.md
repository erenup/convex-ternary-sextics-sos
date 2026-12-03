**Verdict: ACCEPT WITH MINOR CORRECTIONS.** I found no mathematical error. Every step of the proof survived my checks. The corrections below concern attribution, citations and two sentences that should be spelled out; none affects validity.

# Referee report 1: Theorem Q2 (convex ternary sextics are sums of squares)

## Hashes

**Reviewed files:** all four match SHA256SUMS.

| File | sha256 |
|---|---|
| main proof record | `46d7de67185186da91441cc394451ce02644cd5812325a260fc4b913c9ba31ef` |
| check_q2_convex_sextic.py | `9fd82fb7a4cd777cac5bb01565cea38760512dcb197726f1b27651a4ce5196f8` |
| internal summary file (not included) | `a200701e77a89cd3e199d075bdf588c15fc30c3e86ea5a420cc6d9cb5e10762c` |
| SHA256SUMS | `2bd19b588ae9faff67b0d931a0d57b0c28d924e622d27f9c60fec929bc78db8e` |

**Reviewer's own files (not included in this public copy):**
| File | sha256 |
|---|---|
| out_O.txt (checker output) | `1c584f1c5b3daa0cbf0a4c70e6a5a7045ae83c501184f02708c20872cd78c967` |
| mychecks/r1_exact.py | `cf4714c10e9df5ff865a3cba44cea7497bb48432f2e4aeb392328cf3c561edb0` |
| mychecks/r1_screen.py | `18c938e11b07c9bc16902f83da079b61e622165f013b1348bd94cf6e9476f7b8` |
| mychecks/r1_e2e.py | `6bae63a58a87074df6d396e804f389a14732a03dfc3f5386e222ef11cb89a3eb` |
| Blekherman arXiv PDF (v2, used for (a)) | `31a85b66ddebd0e3609156fc7f5de9deb4b21416b118aed5c6f94bda1517406b` |

The checker output hash is identical to the log hash listed in the internal summary file. The e2e_31–33 runs used an earlier r1_e2e.py that differs only in lacking one diagnostic print line.

## (a) Step 2: Blekherman's extreme rays

I read arXiv 1010.3465v2 directly. The reviewed files use the cited statements as stated:
- **Corollary 2.3:** if Q spans an extreme ray of Σ*, then either rank Q = 1, or the forms in ker Q have "no common projective zeroes, real or complex".
- **Lemma 2.4:** a rank-1 Q equals λQ_v with λ real. Psd forces λ > 0, and (1.3) then gives l = λ·l_v.
- **Lemma 2.6:** p ∈ W_l iff l(pq) = 0 for all q. So l vanishes on W·H_3 automatically.
- **Theorem 2.7:** for (3,6), an extreme ray that is not a point evaluation has rank Q_l = 10 − 3 = 7.

The dimension count is right. The kernel W is 3-dimensional with V_C(W) = ∅. By Macaulay, A_W has Hilbert function (1,3,6,7,6,3,1), so W·H_3 has codimension 1 and l is a multiple of l_W. Q_l is psd with kernel W, so it is definite on H_3/W, i.e. W ∈ D.

Point evaluations and l_W with W ∈ D are the only extreme rays. Only this direction is used; the converse is not needed. Point evaluations are harmless because convex forms are nonnegative (1.1).

One small point in Blekherman: the complex-zero case of Corollary 2.3 must exclude λ of either sign. Both signs fail, so this is harmless.

## (b) Step 4: the crux

**Local algebra.** For homogeneous F, the ideal I contains m^7. So the C^∞ local algebra of Eisenbud–Levine equals R[x]/I = A_W, of dimension 27. The degree of F/|F| on S² is the local degree of F at 0.

**Grading and signature.** J has degree 6 and its class spans the socle A_6. Take λ = ±l_W on A_6 and 0 in other degrees. Then ⟨A_i, A_j⟩ = 0 unless i + j = 6.
- A_0⊕A_1⊕A_2 and A_4⊕A_5⊕A_6 are totally isotropic, each of dimension 10.
- Their sum U is orthogonal to A_3. Nondegeneracy of the whole form makes U nondegenerate, so U is hyperbolic with signature 0.
- Hence the signature equals the signature on A_3 = H_3/W (dimension 7), which is ±7 when W is definite.

I re-derived this and also checked it exactly (sympy) on the displayed example net:
- The annihilator of W·H_3, computed independently of the displayed weights, has moment matrix inertia (7,0,3).
- The Hilbert function is [1,3,6,7,6,3,1].
- l_W(J) = −243/38, so λ = −l_W.
- The full 27×27 Eisenbud–Levine form has inertia (10,17,0), signature −7.
- The signed count of J over the nine real base points of ⟨g1,g2⟩ is also −7. So the sign convention is consistent too.

**Fibre count.** φ⁻¹(y) is in bijection with the real projective common zeros of the pencil W_y.
- x and −x cannot both lie in the fibre, because F is odd and has no real zero.
- So N₊ + N₋ ≤ 9 by Bézout. Two independent members of W share no component, since a common component would meet the third cubic.
- Parity forces N₊ + N₋ odd. With N₊ − N₋ = 7, the only options are (7,0) and (8,1).
- At a point of the fibre, J ≠ 0 implies the two gradients are independent, so the intersection is transverse with multiplicity 1. The gradients vanish on x by Euler's relation, so this is transversality in P².
- So a regular value with N₋ ≥ 1 gives nine distinct real base points.

**Step 2 (sign comparison).** DF(x)x = 3F(x) gives the block form, so J = 3|F|·det A and rank DF = 1 + rank dφ. Correct.

**Step 6 (homeomorphism argument).** I checked the point raised in the review request, where rank DF = 2 but J = 0. There dφ has rank 1, and in suitable charts φ = (u, g(u,v)).
- ∂g/∂v is J times a nonvanishing factor. In the case εJ ≥ 0 everywhere, it does not change sign on a small rectangle.
- Fibres are finite, so g(u,·) is strictly monotone. Hence φ is injective there, and open by invariance of domain.
- So φ is a local homeomorphism of compact S² onto S². That makes it a covering, hence a homeomorphism of degree ±1, contradicting ±7.

The model case is (u,v) ↦ (u,v³). Branch points (rank DF = 1) are exactly what a degree-7 map with J ≥ 0 would need, and the hypothesis excludes them. The argument is correct.

## (c) Step 3: Lagrange and cube identities

Verified exactly (sympy, generic symbols):
- 16(α³−β³)² = l⁶ + 6l⁴s² + 9l²s⁴, and 4(α³−β³) = l(l² + 3s²).
- Identity (3.3) for a generic sextic (28 symbolic coefficients) and symbolic x, y.
- (1.0): D²p(a)[b,b] = 30·P(a⁴,b²).
- The eight-term Lagrange identity (3.2) under Σbᵢ = 1.

Positivity of the three terms in (3.3) is right: P(λ⁴,σ²) ≥ 0 is convexity at λ in direction σ, and P(λ²,σ⁴) ≥ 0 is convexity at σ in direction λ.

The bookkeeping in Prop. 1 (a)–(e) is right:
- uᵢ ≠ 0 by Chasles.
- aᵢ f₃(vᵢ) = κuᵢ, so every aᵢ is nonzero.
- Exactly one weight is negative: test u_j eᵢ − uᵢ e_j for two negatives, and ev(f₃) for none.
- Σuᵢ²/aᵢ = 0, hence Σbᵢ = 1.
- s_i^{1/3} is a real cube root, so P(x³,y³) = sᵢs_j·Πᵢⱼ.

## (d) Step 5: density and the limit

**Rank condition.** I re-verified [N1] independently: the 54×28 matrix has rank 28, and a Gröbner basis confirms xᵢ⁶ lies in the ideal of the 2×2 minors of DF*. So Δ(t) is a nonzero polynomial and fails only at finitely many t. The complex rank condition implies the real one.

**Membership in D and continuity.** W_t ∈ D for small t because D is open: the rank of W·H_3 is constant at 27 on G, so the residue form has constant rank 7 and locally constant signature. The psd-normalised l_W is continuous, since l_W(e) > 0 on D.

**Limit.** The approximation runs inside the open set D towards a fixed W₀ ∈ D, so no degenerate limits arise. The set of nets satisfying the rank condition is the complement of a proper algebraic subset, and Prop. 3 gives an explicit dense approximation from any W₀. Closedness and duality, (1.2)–(1.4) and §6, are standard and correctly done.

## (e) Checker and my own checks

**Exact checker.** `python3 -I -O` and plain `python3 -I` both exit 0 with byte-identical output, ending `RESULT: ALL CHECKS PASSED`. It is standard library only, with exact rationals and no asserts. The negative controls fire.

The only machine fact the proof depends on is [N1]. Everything else in the checker cross-checks hand proofs on one example.

**Exact checks (mine):** all items listed in (b)–(d). File: mychecks/r1_exact.py.

**Numerical screening only (not proof):**
1. **Complex-pair definite nets (24 nets).** I built them with Blekherman's Theorem 7.1 recipe: random cubic pencils with exactly 7 real base points plus one complex pair, random aᵢ > 0, and t, with m < 0 solving the side condition. For all 24:
   - the kernel's residue functional coincides with the constructed l;
   - the residue form is definite;
   - every fibre sampled had exact Sturm real count 7 or 9 and signed count ±7, so deg φ = ±7;
   - J takes both signs;
   - over φ(x₀) with εJ(x₀) < 0, the pencil has 9 real points (exact count). Re-expanding l_W on that pencil gives exactly one negative weight, with relative residual about 10⁻¹² and Σu²/a ≈ 0.

   So each of these nets has a totally real pencil, as Prop. 2 predicts. Files: cp_11–16.log.
2. **Random nets (30).** |signed fibre count| = |signature of the residue form| in 29 of 30 (27 at ±1, 3 at ±3). The one exception is a root-finding artefact: the exact count was 3 real points, but the numerics resolved only 1. Files: rnd_21–22.log.
3. **End to end (10 complex-pair nets).** I minimised l_W(p) with l_W(r⁶) = 1 over an outer approximation of the convex cone. The constraints were Hessian ⪰ 0 at 400+ sample points with cutting planes, ∫p fixed, and a box bound that stayed inactive (max |coefficient| ≈ 7–20).
   - The minimum was strictly positive in all 10 cases, ranging from +0.023 to +0.32.
   - Each optimiser was convex on a 6000-point grid.

   This is consistent with Theorem 1. The solver warned "solution may be inaccurate" in some rounds, so this is screening only. Files: e2e_31–35.log.

## (f) Novelty

I ran a search of arXiv (about 30 API queries, plus citations of El Khadir via Semantic Scholar and of Blekherman via OpenAlex), Hexagon, Zenodo and a public repository of research manuscripts; it has 721 manuscripts and nothing on SOS, convex forms or Blekherman. The search found nothing that settles the (3,6) case or Conjecture 7.3, fully or generically, and nothing linking the Eisenbud–Levine–Khimshiashvili degree to these nets.
- El Khadir (SIAGA 2020) states the sextic case as conditional on Conjecture 7.3.
- Ahmadi–Blekherman–Parrilo 2404.14440 is "Convex Ternary Quartics Are SOS-Convex" (SIAM J. Optim. 2025). Its Corollary 3.8 covers convex ternary forms with a real zero, and it lists the general characterisation as open.
- Ng–Saunderson (2508.04027v3, Adv. Geom. 2026) and Illmer–Netzer (2611.07252, November 2026) still treat it as open.

Not checked:
- A Konstanz Master's thesis (Schick 2020) on "convex quaternary quartics and ternary sextics" was behind a bot wall.
- MathSciNet and Google Scholar were not consulted.

## Corrections required (none affects validity)

1. **Attribution (§0).** "the question of Blekherman (2012)" is inaccurate. Per El Khadir's abstract, the question whether convex forms are SOS is Parrilo's (2007). Blekherman ("Convex forms that are not sums of squares", arXiv 0910.0656) showed by volume arguments that non-SOS convex forms exist for many variables. (3,6) and (4,4) are the minimal open cases, and El Khadir reduced (3,6) to Blekherman's Conjecture 7.3.
2. **Step 1.** Add one line: Eisenbud–Levine is stated for C^∞ germs, and Q_{C^∞}(F) = R[x]/I because I ⊇ m⁷.
3. **Step 3.** Spell out why J(x) ≠ 0 gives multiplicity 1. By Euler, ∇gₖ(x)·x = 3gₖ(x) = 0, so independence on x^⊥ is transversality in P².
4. **Citation of Chasles' theorem.** I could not verify that it is Theorem CB4 of Eisenbud–Green–Harris (the AMS PDF was blocked). I believe it is CB1, but this is unverified; please check.
5. **(R1).** Blekherman's printed Conjecture 7.3 has the typo H_{n,2d} for H_{n,d}; the paraphrase is correct. For the "iff", state the converse: a transverse totally real pencil is a regular fibre with 9 points, which forces (8,1) and hence a sign change of J.
6. **Remark on weights and Jacobians.** The Euler–Jacobi relation aᵢJ(vᵢ) = const is only verified on the example. Either prove it or say so; it is not used.
7. **Missing files.** The text refers to `checkers/` and `probes/` paths, but the R5 probe scripts are not in the reviewed files. R5 is screening, so this is not decisive.
8. **Internal summary file.** It says the end-to-end test is "still running"; that should be updated in the final record.

## Conclusion

Both pieces of the new argument are correct:
- deg(F/|F|) = ±7 for definite nets, via Eisenbud–Levine–Khimshiashvili and the graded Gorenstein reduction to A₃;
- the dichotomy between a sign change of J (giving an (8,1) fibre, i.e. a totally real pencil) and J semidefinite (giving a local homeomorphism, impossible at degree 7 unless DF has a real rank-1 point).

With density (one exact certificate, [N1], which I re-verified independently), continuity of l_W, Blekherman's description of the extreme rays (checked against the source), and Prop. 1, these prove Theorem 1. As a by-product, Conjecture 7.3 holds for definite nets off the proper algebraic set of nets whose DF has a rank-1 point.

The independent numerical screening agrees at every point.

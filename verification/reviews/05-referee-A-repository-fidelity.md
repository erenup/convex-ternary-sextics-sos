# Fidelity review A: convex-ternary-sextics

**Verdict: ACCEPT WITH FIXES.** The mathematics is correct and every proof step of both sources is in the paper in substance. The fixes needed are one expository gap (main.tex:319), one factual error in a remark (main.tex:327), one claim with neither proof nor checker (main.tex:325, which I confirmed exactly), uncited added claims (main.tex:332), wrong bibliography data, a `.gitignore` rule that breaks any Git clone, and garbled edits in the public review copies.

## 1. Hash check

- `sha256sum SHA256SUMS` gives `e3a478003ccfc27d554ef23819cc74372948fc9a57d7321d92d068b8528a4b3e`, as expected.
- `sha256sum -c` is clean at the top level (26 files), in `paper/` (5) and in `verification/` (13). It is still clean after all runs.
- **Checkers:** both are byte-identical to the sources (`9fd82fb7…`, `ac15df26…`).
- **Counterexample proof record copy:** identical to its source (`b18af51d…`).
- **Main proof record copy:** the copy (`96524ba5…`) differs from the source (`148a9855…`) only at line 317, where "internal folder" became "supplementary folder".
- **Review copies:** they differ from the four original reports only in the scrubbed lines, but several of those edits are garbled (section 5).

## 2. Target fidelity

- **Main theorem** (main.tex:45–51). Real field, degree 6, three variables, convexity as a function on R³: all match. One defect: the cubics f_i are not stated to be real, and over C the statement is trivial. The abstract (main.tex:38) has the same omission.
- **Counterexample** (main.tex:57–72). (a)–(d) match source Theorem 4. It addresses Conjecture 7.3 as printed (misprint corrected, arXiv v2 numbering, transverse reading).
  - "Transverse" is not defined in the statement.
  - The conjecture is paraphrased without a citation (main.tex:260: "displayed indexing correction", "asks whether").
- **Intro proposition** (main.tex:77) says "every x≠0"; the source and Proposition 5.1 say real x.
- **Claims beyond the proof records** (all taken from referee suggestions):
  - main.tex:325, the six rank-one pencils (4 + 5 simple points). It is true (I verified it, section 4) but has no proof or checker in the repository.
  - main.tex:327, the group of order 24. It is misdescribed.
  - main.tex:332:
    - It says the El Khadir consequence and Iliman–de Wolff Conjecture 3.6 "follow from the density argument and openness". I re-derived both and they are true, but neither is proved in the paper.
    - Iliman–de Wolff is not cited.
    - "El Khadir's statement" misattributes: El Khadir reports that Blekherman conjectures the second requirement is not needed.
- **Abstract, README and VERIFICATION.md** claim nothing else beyond the sources.

## 3. Mathematics

I derived these independently and they hold:
- **EKL step.** Q(F) = R[x]/I, because I ⊇ m⁷. With λ supported on A₆, A_i ⟂ A_j unless i+j = 6. A₀⊕A₁⊕A₂ and A₄⊕A₅⊕A₆ are 10-dimensional Lagrangians, so the signature comes from A₃ = H₃/W and equals ±7.
- **Sign comparison.** J = 3|F|·det A.
- **Fibre count.** (N₊,N₋) is (7,0) or (8,1).
- **Real base points.** If εJ < 0 somewhere, a regular value in φ(U) gives (8,1), i.e. nine real points.
- **Local homeomorphism.** Monotone plus finite fibres gives injectivity; then invariance of domain, covering, and degree ±1, a contradiction.
- **Density.** Δ(t) is a nonzero polynomial.
- **Closedness.** Σ is closed, ℓ_W is continuous on D, and the rank ≤ 1 locus is closed by compactness of S².
- **Proposition 1.** Weights, exactly one negative, the Lagrange identity and identity (3.3).
- **Counterexample.** det = −2k, the ℓ table, the P_x block, (3.2) positivity and the zero set.

### Step table: source main proof record

| Source step | Paper | Status | Class |
|---|---|---|---|
| §0 Theorem 1 | 45–51 | present; "real" missing for f_i | minor |
| §0 attribution | 53, 135 | condensed; Prop 1 credited by name only, no citation, novelty not stated | minor |
| §0 Prop 2 statement | 76–78 | present; "real x" missing | minor |
| (1.0), (1.1) | 87–94 | present | OK |
| (1.2) Σ closed | 96 | condensed (reason Γ ≻ 0 omitted) | OK |
| (1.3), (1.4) duality | 98–106 | condensed but complete | OK |
| §2 nets, (2.1) Macaulay | 109–117 | present; no statement number | OK |
| ker B_{ℓ_W} = W, D, normalisation | 119–123 | condensed (proof of kernel omitted) | minor |
| (2.2) extreme rays | 125–130 | condensed; Blekherman Cor 2.3, Lem 2.4, Lem 2.6, Thm 2.7 not cited | minor |
| (2.3) G, D open, continuity | 132 | condensed (G ⇔ W·H₄ = H₇ proof omitted) | OK |
| Prop 1 (a) | 140–144 | condensed (dimension count 19 omitted) | minor |
| Prop 1 (b) | 146–150 | condensed (reasons for f₃(v_i) ≠ 0 and κ ≠ 0 omitted) | minor |
| Prop 1 (c) | 150–153 | condensed (test vector u_j e_i − u_i e_j omitted) | minor |
| Prop 1 (d), (3.1) | 154–157 | present | OK |
| Prop 1 (e), (3.2) | 159–164 | condensed; v^(3) undefined, p(v₉) expansion omitted | minor |
| Prop 1 (f), (g), (3.3) | 166–174 | present | OK |
| Prop 2 Step 1 | 189–196 | present; J ≠ 0 in A₆ not attributed to EL | minor |
| Step 2 | 198–208 | present | OK |
| Step 3 | 210–213 | present | OK |
| Step 4 | 215–221 | present; Sard not named | minor |
| Step 5 | 223–224 | present; "U … contains a regular value" should be φ(U) | minor |
| Step 6 + finite-fibre example | 226–230 | present | OK |
| Remark, weights and Jacobians | 232–234 | condensed (proof sketched; unused) | OK |
| Prop 3 (density) | 236–246 | present; checker item N1 not referenced in the proof | OK |
| §6 proof of Theorem 1 | 250–252 | present | OK |
| Corollary | 254–256 | present; one-line proof and "= C*" omitted | minor |
| (R1) iff / dense-open / semidefinite ⇒ rank 1 | 248 | partly MISSING; "closed" asserted without the reason | minor |
| (R2)–(R5) | 330 | condensed / omitted (remarks, screening) | OK |

### Step table: source counterexample proof record

| Source step | Paper | Status | Class |
|---|---|---|---|
| §0 conjecture | 260 | altered to a paraphrase; uncited | minor |
| Theorem 4 (a)–(d) | 57–72 | present; transverse undefined | minor |
| Symmetry sentence | 327 | altered and wrong ("eight sign changes generated by changing two signs" generate 4) | **error** |
| §1 (a) | 262–267 | present, verbatim | OK |
| §2 (b) ℓ table, vanishing | 270–285 | present | OK |
| §2 (b) psd of rank 7 | 287–296 | condensed (orthogonality reason omitted) | minor |
| §2 (b) extremality | 296 | present | OK |
| §3 (c) | 298–310 | present | OK |
| Zero set, rank one | 312–316 | condensed (derivation from (3.2) and symmetry omitted) | minor |
| §4 (d) | 318–323 | altered: the logic "multiplicity 1 ⇒ gradients independent ⇒ det A ≠ 0 ⇒ J ≠ 0" is reversed or omitted | **gap** |
| Alternative proof via Blekherman Cor 4.4 | — | omitted (alternative) | OK |
| (R1) family F_{a,b,c} | — | omitted (screening) | OK |
| (R2), (R3), (R4) | 330–332 | present | OK |

## 4. Corrections from the four earlier reports

| Report and correction | Applied? | Paper location |
|---|---|---|
| A-sextic 1: attribution (Parrilo, Blekherman 2009, El Khadir) | yes; Parrilo uncited | main.tex:53 |
| A-sextic 2: smooth germ algebra = R[x]/I | yes | main.tex:190–194 |
| A-sextic 3: Euler ⇒ multiplicity 1 | yes | main.tex:213 |
| A-sextic 4: CB number for Chasles | number dropped; Blekherman Lemma 2.9 not added | main.tex:144 |
| A-sextic 5: misprint; converse of the "iff" | misprint yes; iff not stated; converse used at 319 with reversed logic | main.tex:260, 319 |
| A-sextic 6: weights remark proved or marked unused | yes | main.tex:232–234 |
| A-sextic 7: probe scripts missing | not in paper; proof copy points to a nonexistent "supplementary folder" | main proof record copy, line 317 (reviewed version) |
| A-sextic 8: summary-note status | n/a | — |
| B-sextic 1: Prop 1 is El Khadir's (EK Thms 3.1, 6.1; Blekherman Thm 6.1), self-contained proof | partial: name only, no citation | main.tex:135 |
| B-sextic 2: dense open needs closedness | says dense; "closed" unjustified | main.tex:248 |
| B-sextic 3: finite fibres essential, example | yes | main.tex:230 |
| B-sextic 4: quote the conjecture with misprint corrected | paraphrased | main.tex:260 |
| A-conj 1: six non-transverse totally real pencils; depends on "transversely" | yes; no proof or checker | main.tex:325 |
| A-conj 2: explicit pencil (f₁,f₂) as primary proof, add to checker (recommended) | no | — |
| A-conj 3: TeX-source misprint; cite Cor 4.4 and Lem 2.8; arXiv v2 numbering | v2 numbering only | main.tex:327 |
| A-conj 4: Iliman–de Wolff (optional) | mentioned; uncited | main.tex:332 |
| B-conj 1: rank-one pencils remark | yes | main.tex:325 |
| B-conj 2: what survives (El Khadir, Iliman–de Wolff Conj 3.6) | yes; unproved, uncited, misattributed | main.tex:332 |
| B-conj 3a: checker path | paper path correct; review copy now false | 04-referee-B…md:102 |
| B-conj 3b: NC2/NC5 numbering gap | no (checker frozen; gap remains) | — |
| B-conj 3c: group of order 24 | applied incorrectly | main.tex:327 |
| B-conj 3d: arXiv v2 numbering | yes | main.tex:327 |

## 5. Computations

All supporting files for this review are not included in this public copy.

**Runner.**
- `python3 -I verification/run.py` and `python3 -I -O verification/run.py` both exit 0 with no stderr. Their outputs are byte-identical, sha256 `5d586ac436ec98b894fac0f7781f39dad87ee8b1bf522703a08c54bbc03045f8`, ending `RESULT: PASS convex-ternary-sextics exact verification`.
- Run directly, each checker reproduces its recorded output in both modes (`1c584f1c…`, `55c254fb…`).

**Fail-closed tests** on copies of the folder, all exit 1:

| Alteration | Message |
|---|---|
| one byte of the convex-sextic checker (also under `-O`) | manifest mismatch |
| a byte of the counterexample checker, with SHA256SUMS regenerated | checker binding |
| one byte of a recorded `.out` | manifest mismatch |
| extra file added | manifest coverage |
| file deleted | manifest coverage |
| one byte of a proof file | manifest mismatch |

**Clone defect.** I made a Git copy using the reviewed `.gitignore`. Line 7 (`*.out`) excludes both recorded checker outputs. In a fresh clone, `run.py` fails ("manifest coverage") and `sha256sum -c` fails.

**Claims without a checker.** I wrote an independent exact checker (standard library, exact arithmetic in Q(√2), no assert). Its sha256 is `d7604af163f635641e91812b8aafef2d7e20f7aba3510c1792e9c7f51ba40100`. Plain and `-O` outputs are identical, sha256 `21409436b35950be6e06f565c0f5dd31b8cff12edb279430187b8bff6b70fe5f`, with 38 ok lines and ALL PASSED.
- **R1, the pencil through p = [0:ζ:1].** It is spanned by f₁ and g = 2kζ f₂ + (3k+1) f₃, both singular at p, and rank DF(p) = 1.
  - I used the coordinates (x,y,z) = (ζX, ζY, Z).
  - On X = 0: g = (14+10√2)(Y−Z)²(Y−rZ) with r = −1+√2/2.
  - On the conic X²+Y² = Z², parametrised by (2st, s²−t², s²+t²): g = t²·Q with Q(u,1) = −(96+68√2)u⁴ + (248+176√2)u² − (40+28√2). Q has 4 simple real roots (Sturm), none at u = 0.
  - So I_p = 2+2 = 4, plus 1 + 4 simple real points, total 9. The other five pencils are images of this one under the symmetry group.
- **R2, symmetry group.** W is invariant under all 8 sign changes and the cyclic shift, which generate a group of order 24. Sign changes of exactly two coordinates generate only 4 elements.
- **R3.** Identity (3.3) holds symbolically in (x,y) for all 28 monomials, and (1.0) holds for all monomials.
- **R4.** The Lagrange identity (3.2) holds symbolically under Σb_i = 1.
- **Negative controls, all rejected:** a tampered pencil coefficient, a non-squarefree input, (3.3) with 9→8, (3.2) with 2→1, and k = 2 (a pencil through (0,√2,1) without the 4+5 structure). The Sturm and sign routines also pass known-answer controls.
- **Mutants of my own checker** (Sturm count, conic parametrisation, line factor, g coefficient, sign routine) all exit 1.

## 6. Public readiness

- **Name checks.** The internal-name scan is clean on all 26 text files and on the PDF text. The forbidden-term scan has 4 hits: main.tex:341 (terms #3, #4) and the same declaration line in the PDF text. Both are expected.
- **My grep.** No local paths or internal coordination names. The PDF streams contain no paths.
- **README.md** follows the house section order exactly, and the acknowledgement text is exact.
- **Markdown math.** The Markdown math checker on a temporary copy passes (11 files) under plain and `-O`.
- **Defects:**
  - `.gitignore:7`: see section 5.
  - `verification/README.md:7`: "local coordination label" is process wording. The `probes/` scripts and the (4,4) note referenced in the proof records are not in the repository, and main proof record copy, line 317 (reviewed version) now names a nonexistent "supplementary folder".
  - main proof record copy, lines 336–338 (reviewed version) contains process words ("returned by a search engine … could not be downloaded here").
  - Review copies:
    - 01:16 deleted heading leaves an orphan table;
    - 01:66 "a process word";
    - 01:124 "That repository exists" now dangles;
    - 01:141 garbled into a duplicated path that loses "probes/";
    - 02:132 awkward substitution;
    - 03:30 and 03:93 old reviewer-folder names;
    - 03:121 "All in `the local review artifact`";
    - 04:26 "a process word";
    - 04:102 now states something false about this repository;
    - The internal summary file (not included) appears in the four earlier review copies.

## 7. Build and bibliography

The rebuild in a temporary build directory (pdflatex, bibtex, pdflatex ×2) has 0 errors, 0 warnings, 0 undefined references and 0 overfull boxes, 8 pages. The PDF text is identical to the reviewed `main.pdf` (sha256 `5cca4224…`).

All six entries are real publications. The bibliographic errors, checked against arXiv/OpenAlex/Semantic Scholar records and the bibliographies of downloaded papers:

| Entry | Problem | Correct value |
|---|---|---|
| Blekherman2012, refs.bib:8 | DOI wrong | 10.1090/S0894-0347-2012-00733-4 |
| ElKhadir2020, refs.bib:14 | first name "Badr" | Bachir |
| ElKhadir2020, refs.bib:20 | DOI wrong | 10.1137/19M1287584 |
| EisenbudLevine1977, refs.bib:33 | 10.2307/1971155 is J. E. West's paper in the same issue (pp. 1–18) | likely 10.2307/1971156; verify or drop |
| EisenbudGreenHarris1996, refs.bib:44 | DOI wrong | 10.1090/S0273-0979-96-00666-0 |
| Fulton2008, refs.bib:47–53 | "Addison-Wesley, 2008" conflates editions | Benjamin 1969 / Addison-Wesley reprint 1989, or "electronic edition, 2008" |
| (missing) | Iliman–de Wolff is named but has no entry | arXiv:1201.4061 |

## 8. REQUIRED fixes

1. **`.gitignore:7`.** Replace `*.out` with `paper/*.out`, then regenerate the top-level SHA256SUMS.
2. **main.tex:50.** "for some homogeneous cubic forms $`f_1,\ldots,f_r`$" → "for some homogeneous cubic forms $`f_1,\ldots,f_r\in\R[x_1,x_2,x_3]`$". **main.tex:38:** "sum of squares of cubic forms" → "sum of squares of real cubic forms".
3. **main.tex:77.** "for every $`x\ne0`$" → "for every real $`x\ne0`$".
4. **main.tex:69.** "every transverse pair in $`W`$" → "every transverse pair in $`W`$ (two cubics with nine distinct common zeros in $`\PP^2(\C)`$)".
5. **main.tex:319.** Replace "At each real common zero the gradients … is nonzero at every point of the fibre," with: "Since the nine common zeros are distinct, each has intersection multiplicity one, so at each real common zero $`x`$ the gradients of $g$ and $h$ are linearly independent. By Euler's identity they lie in $`x^\perp`$, so the block $`A`$ of Step~2 is invertible and $`J(x)=3|F(x)|\det A\neq0`$ by \eqref{eq:jacobian}; by part~(c), $`J(x)<0`$. Hence".
6. **main.tex:327.** "under the eight sign changes generated by changing the signs of two coordinates" → "under all eight sign changes of the coordinates (each $`f_i`$ goes to $`\pm f_i`$)".
7. **main.tex:325.** After "five points are simple." add: "For $`p=[0:\zeta:1]`$ the pencil is spanned by $`f_1`$ and $`g=2k\zeta f_2+(3k+1)f_3`$, both singular at $`p`$. In coordinates $`(x,y,z)=(\zeta X,\zeta Y,Z)`$ one has $`f_1=k\zeta X(X^2+Y^2-Z^2)`$; on $`X=0`$, $`g=(14+10\sqrt2)(Y-Z)^2(Y-rZ)`$ with $`r=-1+\sqrt2/2`$; on the conic, parametrized by $`(2st,s^2-t^2,s^2+t^2)`$ with $`p`$ at $`t=0`$, $`g=t^2Q(s,t)`$ where $`Q(u,1)=-(96+68\sqrt2)u^4+(248+176\sqrt2)u^2-(40+28\sqrt2)`$ has four simple real roots, none at $`u=0`$. Hence $`I_p=2+2=4`$. The other pencils are images under the symmetries below." Also add this item to VERIFICATION.md:12.
8. **Citations.**
   - main.tex:129: cite Blekherman Cor 2.3 (the dichotomy), Lem 2.4 (rank one), Thm 2.7 (dim ker = 3) and Lem 2.6 (ℓ vanishes on W·H₃).
   - main.tex:135: title "[El Khadir's first requirement \cite[Theorems~3.1 and~6.1]{ElKhadir2020}; see also \cite[Lemma~4.1, Theorem~6.1]{Blekherman2012}]". Then add "We give a self-contained proof." and, at main.tex:53, "What is new is Propositions~\ref{prop:degree} and~\ref{prop:density} and the limit argument."
   - main.tex:260: "Blekherman's Conjecture~7.3 \cite{Blekherman2012}, with the indexing correction $`H_{n,2d}\rightsquigarrow H_{n,d}`$, states that a net with no complex base point in which every transverse pair has at most one complex-conjugate pair of common zeros contains a transverse pair with only real common zeros."
9. **main.tex:332.** Add a bib entry and cite it as \cite[Conjecture~3.6]{IlimanDeWolff}. Replace "El Khadir's statement that the second requirement is unnecessary" with "the consequence, noted in \cite[Section~6]{ElKhadir2020}, that the second condition of \cite[Theorem~6.1]{ElKhadir2020} is not needed". Then do one of:
   - **(a) add a proof:** "If $`p\ge0`$, $`p\notin\Sig`$, some $`W_0\in D`$ has $`\ell_{W_0}(p)<0`$; by continuity $`\ell_{W_t}(p)<0`$ for the nets of Proposition~\ref{prop:density}, each $`\ell_{W_t}`$ spans an extreme ray (argument of Section~6.2), and each $`W_t`$ has a transverse totally real pair." (For the El Khadir consequence also add one Cauchy–Schwarz line.)
   - **(b) delete** "Those weaker consequences follow from … strict separation."
10. **refs.bib.** Apply the corrections in the table of section 7.
11. **verification/README.md:7.** Replace the last sentence with: "The public copy of the main proof record differs from its source only at line 317, where one word naming the folder of the screening scripts was replaced. The screening scripts (`probes/`) and the (4,4) note mentioned in the proof records are not included in this repository." Add the substitution column the house template requires. Also change line 317 of that copy to "The scripts (`probes/`) are not included in this repository;".
12. **main proof record copy, lines 336–338 (reviewed version).** Reduce the parenthetical to "(The statement needed is also [B, Lemma 2.9].)" and record the substitution.
13. **Review copies:**
    - 01:141 back to "refers to `checkers/` and `probes/` paths";
    - 04:102 back to "given as `checkers/`";
    - 01:16 insert "**Reviewer's own files** (not included in this public copy):";
    - 01:124 → "…Zenodo and a public repository of research manuscripts; it has 721 manuscripts…";
    - 02:132 → "**A public repository of research manuscripts (CONTENTS.md):**";
    - 03:30 → "Scripts are not included in this public copy.";
    - 03:93 → "(not included in this public copy)";
    - 03:121 → "The reviewer's own files (not included in this public copy) had these hashes:";
    - 01:66 → "I checked the case rank DF = 2, J = 0.";
    - 04:26 → "J has degree 6, so I normalised by |x|⁶.";
    - reviews/README.md: add an explicit note that the internal summary file, listed in the hash tables, is not included here.

## 9. OPTIONAL fixes

- Title, README and CITATION: "…to Blekherman's Conjecture 7.3".
- Cite Khimshiashvili (1977).
- Wording:
  - main.tex:194: attribute J ≠ 0 in A₆ to EL.
  - main.tex:216: name Sard.
  - main.tex:224: "φ(U) is open and contains a regular value".
  - main.tex:302: "identically in X,p,q".
  - main.tex:332: "this boundary net" → "this net".
  - main.tex:53: "was asked by Parrilo in 2007 (see \cite{ElKhadir2020})".
- Restore omitted details:
  - main.tex:248: closed by compactness of S²; state the dense-open corollary and the "iff" from source R1.
  - main.tex:144: dimension 19.
  - main.tex:150: f₃(v_i) ≠ 0, κ ≠ 0 and the test vector.
  - main.tex:159: define v^(3) and P(a^k,b^(6−k)), and add p(v₉) = Σc_ic_jΠ_ij.
  - main.tex:287: odd-exponent orthogonality.
  - main.tex:312: zero-set derivation and the symmetry argument.
  - main.tex:245: point to checker item N1.
  - main.tex:254: one-line proof and "= C*".
- Repository files:
  - CITATION.cff: use `- name: "To be decided"`.
  - run.py:84: use the system temp directory so read-only checkouts work.
  - README "Open": list the (4,4) case and the multiplicity variant.
  - reviews/README: state the hashes and note that version 1 (`46d7de67…`) is not included.
  - Drop "accepted" at README.md:5, VERIFICATION.md:3 and verification/README.md:7.
  - verification/README: note the NC2/NC5 gaps in the counterexample checker.
  - the main proof record's version header and §8: scrub per the public-copy rule or keep.

## Verdict

**ACCEPT WITH FIXES.** Required fixes 1, 5–10 and 13 must be applied before freezing; the rest of section 8 should be.

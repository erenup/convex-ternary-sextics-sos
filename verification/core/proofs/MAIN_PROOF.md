# Every convex ternary sextic is a sum of squares

This proof record is accompanied by the exact checker `check_q2_convex_sextic.py`.

## 0. Statement

Let H_d be the space of real forms of degree d in x = (x_1, x_2, x_3); dim H_3 = 10, dim H_6 = 28. Put

    C     = { p in H_6 : p is a convex function on R^3 }            (convex sextics),
    Sigma = { f_1^2 + ... + f_k^2 : f_i in H_3 }                    (sums of squares of cubics).

**Theorem 1.** C is contained in Sigma: every convex ternary sextic form is a sum of squares of cubic forms.

*Background and attribution.* The question whether every convex form is a sum of squares was asked by Parrilo
(2007). Blekherman (arXiv 0910.0656) showed that convex forms that are not sums of squares exist. By Hilbert's
theorem the first cases in which the answer is not automatic are (3,6), ternary sextics, and (4,4), quaternary
quartics. El Khadir (arXiv 1909.07546) proved the case (4,4) and reduced the case (3,6) to Conjecture 7.3 of
Blekherman's paper [B]. The proof below does not prove that conjecture in full. It proves its conclusion for a
dense set of the relevant nets of cubics (Proposition 2 with Proposition 3), and that is enough because
nonnegativity on C is a closed condition.

Proposition 1 below is El Khadir's "first requirement" (his Theorem 6.1 together with the inequality of his
Theorem 3.1 with constant A_3* = 1), which rests on [B, Theorem 6.1]; it is given here with a self-contained
proof through the identity (3.3). What is new is Propositions 2 and 3 and the limit argument of section 6,
which make the extreme rays with a pair of complex nodes unnecessary.

**Proposition 2** (the conjecture for generic nets; precise statement in section 4). Let W be a 3-dimensional
space of real ternary cubics without common zero in P^2(C) whose residue form is definite (section 2), with
basis F = (f_1, f_2, f_3). If the matrix DF(x) = (d f_i / d x_j) has rank >= 2 at every real x != 0, then W
contains two cubics that meet in nine distinct real points.

References.
[B]  G. Blekherman, Nonnegative polynomials and sums of squares, J. Amer. Math. Soc. 25 (2012) 617-635
     (arXiv 1010.3465; statement numbers below are those of the arXiv version).
[EK] B. El Khadir, On sum of squares representation of convex forms and generalized Cauchy-Schwarz
     inequalities, SIAM J. Appl. Algebra Geom. 4 (2020) 377-400 (arXiv 1909.07546).
[EL] D. Eisenbud, H. Levine, An algebraic formula for the degree of a C-infinity map germ, Ann. of Math. 106
     (1977) 19-44, Theorem 1.2; the same result is due independently to G. Khimshiashvili (1977). Statement:
     if f : (R^n,0) -> (R^n,0) is a smooth germ whose local algebra Q(f) is finite-dimensional, J is the class
     of the Jacobian determinant in Q(f), and lambda is a linear functional on Q(f) with lambda(J) > 0, then
     <a,b> = lambda(ab) is nondegenerate and its signature is the degree of f at 0.
[F]  W. Fulton, Algebraic Curves: Bezout's theorem (5.3) and Max Noether's fundamental theorem (5.5).
[EGH] D. Eisenbud, M. Green, J. Harris, Cayley-Bacharach theorems and conjectures, Bull. Amer. Math. Soc. 33
     (1996) 295-324: Theorem CB3 (Chasles: a cubic through eight of the nine common points of two cubics
     passes through the ninth).

## 1. Notation and standard facts

For p in H_6 let P be the symmetric 6-linear form with P(v,...,v) = p(v). We write P(a^k, b^(6-k)) for P with k
arguments a and 6-k arguments b. For a, b in R^3:

    D^2 p(a)[b,b] = (d/dt)^2 p(a + t b) at t = 0  =  30 P(a^4, b^2).                                      (1.0)

So p is in C iff P(a^4, b^2) >= 0 for all a, b.

(1.1) If p is in C then p(a) = P(a^6) = (1/30) D^2 p(a)[a,a] >= 0 for all a.

(1.2) Sigma is a closed convex cone. Proof. Let m be the vector of the ten cubic monomials. Sigma is the set of
all m^T G m with G positive semidefinite (psd). Gamma = integral of m m^T over the unit sphere is positive
definite (if c^T Gamma c = 0, the cubic c.m vanishes on the sphere, hence is 0). For G psd, the integral of
m^T G m over the sphere is tr(G Gamma) >= lambda_min(Gamma) tr G. If m^T G_k m converges to h, then tr G_k is
bounded, a subsequence of G_k converges to a psd G, and h = m^T G m.

(1.3) For a linear functional l on H_6 put B_l(f,g) = l(fg) and Q_l(f) = l(f^2) for f, g in H_3. Products of two
cubic monomials are all sextic monomials, so l is determined by B_l. Let

    Sigma* = { l : l >= 0 on Sigma } = { l : Q_l is psd }.

Let e = sum of the squares of the ten cubic monomials. For l in Sigma*, l(e) is the trace of the psd matrix
(l(x^(alpha+beta))), so l(e) >= 0 with equality only for l = 0. Hence K = { l in Sigma* : l(e) = 1 } is a compact
convex set and every element of Sigma* is a finite nonnegative combination of extreme points of K, i.e. of
generators of extreme rays of Sigma* (Minkowski).

(1.4) If p is in H_6 but not in Sigma, there is an extreme ray of Sigma* with a generator l such that l(p) < 0.
Proof. Sigma is closed and convex (1.2), so some l_0 in Sigma* has l_0(p) < 0; decompose l_0 by (1.3).

## 2. Nets of cubics and the extreme rays of Sigma*

A *net* is a 3-dimensional subspace W of H_3. Let G be the set of nets without common zero in P^2(C). For W in G
with basis f_1, f_2, f_3 let I = (f_1, f_2, f_3) and A_W = R[x]/I, a graded algebra.

(2.1) (Macaulay; [B, Theorem 2.5].) f_1, f_2, f_3 is a regular sequence, A_W is a finite-dimensional Gorenstein
algebra with Hilbert function (1, 3, 6, 7, 6, 3, 1), and multiplication A_3 x A_3 -> A_6 = R is a perfect pairing.

Consequences. I_6 = W.H_3 has dimension 27. Let l_W be a generator of the line of functionals on H_6 that
vanish on W.H_3. For f in H_3: B_{l_W}(f, .) = 0 iff f.H_3 lies in I_6 iff the class of f in A_3 is 0 iff f is in W.
So B_{l_W} has kernel exactly W and induces a nondegenerate symmetric form on H_3/W, of dimension 7. Its
signature is defined up to sign; the net is called *definite* if this form is definite. Let

    D = { W in G : W is definite }.

For W in D exactly one generator has Q psd; it lies in Sigma* \ {0}, so by (1.3) we can and do normalise
l_W(e) = 1. From now on l_W denotes this generator when W is in D.

(2.2) (Blekherman.) Every extreme ray of Sigma* is generated by a point evaluation l_v : p -> p(v), v in R^3
nonzero, or by l_W for some W in D.
Proof. Let l generate an extreme ray. By [B, Corollary 2.3], rank Q_l = 1 or the forms in ker Q_l have no common
zero in P^2(C). If rank Q_l = 1, then Q_l = c Q_{l_v} for some v by [B, Lemma 2.4], with c > 0 because Q_l is psd,
and l = c l_v by (1.3). Otherwise W = ker Q_l has dimension exactly 3 by [B, Theorem 2.7] (stated there as
rank Q_l = 7), so W is in G; l vanishes on W.H_3 ([B, Lemma 2.6]), so l is a multiple of l_W; and Q_l is psd with
kernel W, hence positive definite on H_3/W, so W is in D and l is a positive multiple of l_W.

(2.3) G is open in the Grassmannian of nets; D is open; and W -> l_W is continuous on D.
Proof. W is in G iff W.H_4 = H_7: if W has no common zero then A_7 = 0 by (2.1); if z is a common zero, all
elements of W.H_4 vanish at z. This is the condition that a matrix whose entries are linear in a basis of W
has rank 36, an open condition. On G, the 30 x 28 coefficient matrix of the products f_i x^alpha has constant
rank 27, so its kernel line R l_W varies continuously. With a locally continuous generator, the forms B_{l_W}
have constant rank 7, so their signature is locally constant; hence D is open, and on D the generator
normalised by l_W(e) = 1 is continuous.

## 3. Nets with a totally real pencil

**Proposition 1** (El Khadir's first requirement, [EK, Theorems 3.1 and 6.1], with [B, Theorem 6.1]). Let W be in
D and suppose that f_1, f_2 in W have nine distinct common zeros in P^2(C), all of them real. Then l_W(p) >= 0
for every p in C.

*Proof.* Let v_1, ..., v_9 in R^3 represent the nine points and let ev : H_d -> R^9 be evaluation at them.

(a) Two linearly independent elements of W have no common component (a common component would meet the zero
set of a third basis element of W, giving a common zero of W). By Bezout the nine intersection numbers of
f_1, f_2 are all 1. By Noether's theorem [F, 5.5] every form vanishing at the nine points is A f_1 + B f_2.
Hence ker(ev on H_3) = span(f_1, f_2), so ev(H_3) is a hyperplane u^perp of R^9, with u unique up to a scalar;
and ker(ev on H_6) = f_1 H_3 + f_2 H_3, of dimension 10 + 10 - 1 = 19, so ev : H_6 -> R^9 is onto. All u_i are
nonzero: if u_k = 0, the other eight evaluations would be dependent on H_3, so at least three independent
cubics would pass through those eight points; but every cubic through eight of the nine points passes through
the ninth (Chasles; [EGH, Theorem CB3]), so these cubics lie in span(f_1, f_2). (This is [B, Lemma 2.9].)

(b) l_W vanishes on f_1 H_3 + f_2 H_3 = ker(ev on H_6), so l_W(p) = sum_i a_i p(v_i) for unique real a_i.
Let f_3 complete f_1, f_2 to a basis of W. Then f_3(v_i) != 0 for all i, and l_W(f_3 g) = 0 for all g in H_3
says that the vector (a_i f_3(v_i))_i is orthogonal to ev(H_3) = u^perp. So a_i f_3(v_i) = kappa u_i with a real
kappa, and kappa != 0 because l_W != 0. In particular all a_i are nonzero.

(c) Q_{l_W}(g) = sum_i a_i g(v_i)^2 >= 0 for all g, i.e. the diagonal form sum a_i x_i^2 is psd on u^perp. Two
negative weights a_i, a_j are impossible (the vector u_j e_i - u_i e_j lies in u^perp). If all a_i were positive
the form would be positive definite on u^perp, but it vanishes at the nonzero vector ev(f_3) of u^perp. So
exactly one weight is negative; we number the points so that a_9 < 0 < a_1, ..., a_8.

(d) ev(f_3) = kappa (u_i / a_i)_i lies in u^perp, so

    sum_{i=1}^{9} u_i^2 / a_i = 0.                                                                       (3.1)

(Statements (b)-(d) are [B, Lemma 4.1 and Theorem 6.1].)

(e) The relation sum_i u_i g(v_i) = 0 for all cubics g means sum_i u_i v_i^{(3)} = 0, where v^{(3)} denotes
v (x) v (x) v in Sym^3 R^3. With c_i = -u_i/u_9 (i <= 8): v_9^{(3)} = sum_{i<=8} c_i v_i^{(3)}. Let p be in H_6 and
Pi_ij = P(v_i^3, v_j^3) for i, j <= 8, so Pi_ii = p(v_i) and p(v_9) = sum_{i,j<=8} c_i c_j Pi_ij. Put
b_i = c_i^2 |a_9| / a_i > 0 (i <= 8). By (3.1), sum_{i<=8} b_i = 1. Then

    l_W(p) / |a_9| = sum_{i<=8} (c_i^2 / b_i) Pi_ii - sum_{i,j<=8} c_i c_j Pi_ij
                   = sum_{i<j<=8} b_i b_j [ s_i^2 Pi_ii + s_j^2 Pi_jj - 2 s_i s_j Pi_ij ],     s_i = c_i / b_i.     (3.2)

(Lagrange's identity: the diagonal terms on the right add up to sum_i s_i^2 b_i (1 - b_i) Pi_ii.)

(f) Fix i < j <= 8 and let x = s_i^(1/3) v_i, y = s_j^(1/3) v_j (real cube roots). The bracket in (3.2) equals
p(x) + p(y) - 2 P(x^3, y^3). For all x, y in R^3,

    p(x) + p(y) - 2 P(x^3, y^3) = (1/16) [ p(x-y) + 6 P((x-y)^4, (x+y)^2) + 9 P((x-y)^2, (x+y)^4) ].      (3.3)

Indeed, with the linear forms al = <x,z>, be = <y,z>, l = al - be, s = al + be one has
4(al^3 - be^3) = l (l^2 + 3 s^2), i.e. 4 (x^{(3)} - y^{(3)}) = lam^{(3)} + 3 Sym(lam (x) sig (x) sig) with
lam = x - y, sig = x + y; evaluating the symmetric bilinear form induced by P on Sym^3 R^3 at this tensor
gives (3.3).

(g) If p is in C, the three terms on the right of (3.3) are >= 0 by (1.0) and (1.1). So every bracket in (3.2)
is >= 0, and l_W(p) >= 0. ∎

## 4. Nine real points: the degree argument

**Proposition 2.** Let W be in D with basis F = (f_1, f_2, f_3), regarded as a map F : R^3 -> R^3, and let
DF(x) be its Jacobian matrix, J = det DF in H_6. Assume rank DF(x) >= 2 for all real x != 0. Then there are
f, g in W with nine distinct common zeros in P^2(C), all real.

(The assumption does not depend on the basis: a change of basis multiplies DF(x) by a constant invertible
matrix.)

*Proof.* F has no real zero except 0, so phi = F/|F| : S^2 -> S^2 is a real-analytic map.

Step 1: deg phi = +7 or -7. The theorem of [EL] is stated for germs of smooth maps and their local algebra
Q(F) = (germs of smooth functions at 0)/(f_1, f_2, f_3). Here Q(F) = R[x]/I = A_W: by (2.1), A_7 = 0, so I
contains every monomial of degree 7; by Taylor's formula every smooth germ is a polynomial of degree <= 6 plus
a combination of monomials of degree 7 with smooth coefficients, hence congruent to that polynomial modulo
(f_1,f_2,f_3); and a polynomial lies in the ideal generated by f_1, f_2, f_3 in the ring of germs only if it
lies in I (compare Taylor coefficients, I being homogeneous). So Q(F) has dimension 27. By [EL], the class of J
in A_W is nonzero, and for a linear functional lambda on A_W with lambda(J) > 0 the form <a,b> = lambda(ab) on A_W is
nondegenerate with signature equal to the local degree of F at 0, which is deg phi. Take lambda = +-l_W composed
with the projection A_W -> A_6 = H_6/I_6; this is nonzero on A_6, a line containing the nonzero class of J, so
one sign gives lambda(J) > 0. For this lambda, A_i is orthogonal to A_j unless i + j = 6. So A_0+A_1+A_2 and
A_4+A_5+A_6 are totally isotropic of dimension 10 each, their sum is orthogonal to A_3, and the form is
nondegenerate; hence its signature is the signature of its restriction to A_3 = H_3/W, which is +-B_{l_W},
definite of rank 7.

Step 2: for x in S^2, det(d phi_x) and J(x) have the same sign (zero included), S^2 oriented by the outward
normal. Let y = phi(x), and take positively oriented orthonormal bases (e_1, e_2, x) and (e_1', e_2', y) of R^3.
By Euler's formula DF(x) x = 3 F(x) = 3|F(x)| y, so in these bases DF(x) = [[A, 0], [*, 3|F(x)|]] with a
2 x 2 block A, and d phi_x has matrix A/|F(x)| in the bases (e_1,e_2), (e_1',e_2'). So J(x) = 3|F(x)| det A.
In particular rank DF(x) = 1 + rank d phi_x.

Step 3: fibres. For y in S^2 let W_y = { c.F : c orthogonal to y }, a 2-dimensional subspace of W. Its
elements have no common component (as in (a) above), so by Bezout W_y has finitely many common zeros in
P^2(C), with multiplicities adding up to 9. The fibre phi^{-1}(y) consists of real common zeros of W_y; the
points x and -x never both lie in it (F is odd); conversely for every real common zero [x] of W_y exactly one
of x, -x lies in phi^{-1}(y). Let x be in phi^{-1}(y) with J(x) != 0, and let h_1 = e_1'.F, h_2 = e_2'.F be the
generators of W_y belonging to the basis of Step 2. Their gradients at x are the first two rows of DF(x) in
that basis, namely (A, 0): by Euler's identity grad h_k(x).x = 3 h_k(x) = 0, so both gradients lie in the plane
x^perp, and they are linearly independent because det A != 0. Two curves whose gradients at a common point [x]
are linearly independent are smooth there with distinct tangent lines in P^2, so [x] is a common zero of
multiplicity 1. All fibres of phi are finite.

Step 4: let eps = +-1 with deg phi = 7 eps, and let y be a regular value of phi (regular values are dense by
Sard's theorem). Let N_+ and N_- be the numbers of points of phi^{-1}(y) with eps J > 0 and eps J < 0. Then
N_+ - N_- = 7 (Step 2) and N_+ + N_- <= 9 (Step 3), so (N_+, N_-) is (7, 0) or (8, 1).

Step 5: if eps J(x_0) < 0 for some x_0 in S^2, then phi is a local diffeomorphism on the open set
U = { eps J < 0 }, so phi(U) is open and contains a regular value y. For it N_- >= 1, hence (N_+, N_-) = (8, 1):
W_y has nine distinct real common zeros, each of multiplicity 1, and no others. Two generators f, g of W_y
are as required.

Step 6: the remaining case eps J >= 0 on S^2 is impossible. We show that phi would be a local homeomorphism.
At points with J != 0 this is the inverse function theorem. Let J(x_0) = 0. By assumption rank DF(x_0) = 2,
so d phi at x_0 has rank 1 (Step 2). Choose an analytic chart (a, b) of S^2 near phi(x_0) with
d(a o phi) nonzero at x_0; then u = a o phi is part of an analytic chart (u, v) near x_0, in which
phi(u, v) = (u, g(u, v)) with g analytic. The Jacobian determinant in these charts is dg/dv; it is J times a
nowhere vanishing continuous function, so on a small rectangle around x_0 it does not change sign. For fixed
u the analytic function v -> g(u, v) is therefore monotone, and it is not constant on any interval, because phi
has finite fibres (Step 3). So it is strictly monotone, and phi is injective on the rectangle. By invariance
of domain phi is a homeomorphism from the rectangle onto an open set. Thus phi : S^2 -> S^2 is a local
homeomorphism of a compact space, hence a covering map, hence a homeomorphism because S^2 is simply
connected. Then deg phi = +-1, contradicting Step 1. ∎

The finiteness of the fibres is essential in Step 6. A one-signed Jacobian together with rank >= 1 does not
imply local injectivity in general: the map (u, v) -> (v, u v^2) has Jacobian determinant -v^2 <= 0 and rank
>= 1 everywhere, and it collapses the line v = 0 to a point. Here this is excluded by Bezout (Step 3).

Remark (weights and Jacobians; not used in the proofs). In the situation of Proposition 1,
a_i J(v_i) does not depend on i. Proof. By (b), a_i = kappa u_i / f_3(v_i). At v_i the gradients of f_1, f_2 span
v_i^perp (Step 3), and grad f_3(v_i).v_i = 3 f_3(v_i), so J(v_i) = 3 f_3(v_i) D_i / |v_i|^2 with
D_i = det(grad f_1(v_i), grad f_2(v_i), v_i). Hence a_i J(v_i) = 3 kappa u_i D_i / |v_i|^2. In an affine chart
x_3 = 1 containing the nine points, D_i = |v_i|^2 j_i, where j_i is the Jacobian determinant of (f_1, f_2) in the
affine coordinates (use Euler's identity to clear the third column), and the Euler-Jacobi formula
sum_i g(v_i)/j_i = 0 for polynomials g of degree <= 3 identifies u_i with a constant multiple of 1/j_i by the
uniqueness of the relation. So the weight signs are the signs of J at the nine points, and "exactly one
negative weight" is the case (8, 1) of Step 4. The checker verifies a_i J(v_i) = const on the example ([X9]).

## 5. The assumption of Proposition 2 holds on a dense set of nets

**Proposition 3.** Let W_0 be in D with basis F_0, let F_* = (x_1^3 + x_2^2 x_3, x_2^3 + x_3^2 x_1, x_3^3 + x_1^2 x_2),
and for real t let F_t = F_0 + t (F_* - F_0) and W_t the span of its three components. Then there is delta > 0
such that for all but finitely many t in (0, delta): W_t is in D and rank DF_t(x) >= 2 for all nonzero x in C^3.

*Proof.* For small |t| the components of F_t are independent and W_t is in D, by (2.3). Let M_t be the span,
inside the complex forms of degree 6, of the products (2 x 2 minor of DF_t) . (monomial of degree 2); these are
54 forms whose coefficients are polynomials in t. By item [N1] of the checker, M_1 is the whole space of sextic
forms, so some 28 x 28 minor Delta(t) of the 54 x 28 coefficient matrix is nonzero at t = 1. Delta is a
polynomial in t, not identically zero, so it has finitely many zeros. If Delta(t) != 0, then M_t contains
x_1^6, x_2^6, x_3^6, so the nine 2 x 2 minors of DF_t have no common zero in C^3 other than 0, i.e.
rank DF_t(x) >= 2 for all x != 0. ∎

## 6. Proof of Theorem 1

Suppose p is in C and not in Sigma. By (1.4) there is a generator l of an extreme ray of Sigma* with l(p) < 0.
By (1.1), l is not a positive multiple of a point evaluation, so by (2.2) l = c l_{W_0} with c > 0, W_0 in D.
Choose t_k -> 0 as in Proposition 3. By Proposition 2 each W_{t_k} contains two cubics with nine distinct real
common zeros, so l_{W_{t_k}}(p) >= 0 by Proposition 1. By (2.3), l_{W_{t_k}} -> l_{W_0}. Hence l(p) >= 0, a
contradiction. ∎

**Corollary.** Sigma* is contained in the closed cone generated by the functionals p -> D^2 p(a)[b,b]
(a, b in R^3), which is the dual cone of C.

## 7. Remarks

(R1) *Blekherman's Conjecture 7.3.* In [B] it reads (with the misprint H_{n,2d} corrected to H_{n,d}): "Suppose
that for the cases (3,6) and (4,4), W is an n-dimensional subspace of H_{n,d} such that V_C(W) is empty and any
collection of forms f_1, ..., f_{n-1} intersecting transversely in W has at most 1 complex pair of zeroes. Then
there exist forms f_1, ..., f_{n-1} in W intersecting transversely in only real points."
For the nets that occur as kernels of extreme rays (the set D; they satisfy the hypothesis by
[B, Corollary 4.4], and also by Step 4) the proof of Proposition 2 gives:

* W in D contains two cubics meeting transversely in nine real points if and only if J takes both signs on R^3.
  "If" is Step 5, which does not use the rank assumption. "Only if": the nine points form a fibre of phi over a
  point y; by Step 3 (read backwards: at a common zero of multiplicity 1 the two gradients are independent, so
  det A != 0) J is nonzero at all nine, so y is a regular value with N_+ + N_- = 9, hence (N_+, N_-) = (8, 1) and
  J takes both signs.
* If J is semidefinite, then DF has rank 1 at some real point (Step 6).
* The set of W in D that have a real point x != 0 with rank DF(x) <= 1 is closed in D (if W_k -> W and x_k in S^2
  has rank DF_k(x_k) <= 1, any limit point x of the x_k has rank DF(x) <= 1), and its complement is dense by
  Proposition 3. So the conclusion of the conjecture holds on a dense open subset of D.

Whether there are nets in D with semidefinite J is not decided in this note; such a net would be a
counterexample to the conjecture as stated, without affecting Theorem 1.

(R2) *The case (4,4).* The same argument applies to 4-dimensional spaces of quaternary quadrics. It is written
out in a separate quaternary-quartic argument (with its own checker) and gives a second proof of El Khadir's theorem that convex
quaternary quartics are sums of squares. It is not needed here.

(R3) *What is machine-checked* (`check_q2_convex_sextic.py`, Python standard library, exact rationals):
* [N1] for F_*: the nine 2 x 2 minors of DF_* generate all 28 sextic monomials in degree 6 (used in
  Proposition 3); [N2] the components of F_* are independent;
* [A1]-[A4] the identities behind (3.2) and (3.3), the latter on all 28 monomials for three pairs of rational
  vectors (cross-checks; both are proved in the text);
* [X] a complete example: g_1 = x_1 x_2 x_3, g_2 = (x_1+x_2+x_3)(x_1-x_2+2x_3)(x_1+2x_2-x_3),
  16 f_3 = -6x_1^3 - 10x_1^2 x_2 + 4x_1^2 x_3 + 4x_1 x_2^2 + 8x_1 x_3^2 + 6x_2^3 - 6x_2^2 x_3 - 3x_2 x_3^2:
  nine distinct real points, rank 8 on cubics, the relation u, the weights a (one negative, (3.1)),
  f_3(v_i) = u_i/a_i, l = sum a_i ev(v_i) spans the annihilator of W.H_3, W.H_4 = H_7, the moment matrix is psd
  of rank 7 with kernel W (so W is in D), the decomposition (3.2), the Jacobian signs (8 against 1) and
  a_i J(v_i) = const, l(g_1^2+g_2^2+f_3^2) = 0, and l >= 0 on four explicit convex sextics;
* negative controls: the Fermat net <x_1^3, x_2^3, x_3^3> has signature 1 (NC1) and has rank-1 points, the
  test [N1] fails for it (NC2); tampered weights are rejected (NC3, NC6); a tampered identity is rejected
  (NC4); controls of the elimination routine (NC5).

(R4) *Not machine-checked, proved above or quoted:* the facts of section 1; (2.1) (Macaulay); (2.2) (Blekherman
[B, Cor. 2.3, Lemma 2.4, Lemma 2.6, Thm. 2.7]); the theorem of Eisenbud-Levine and Khimshiashvili (Step 1);
Bezout and Noether's theorem [F], Chasles' nine-point theorem [EGH]; Sard's theorem, invariance of domain
and the covering argument (Steps 4-6); the Euler-Jacobi formula (only in the unused remark of section 4).

(R5) *Screening only (floating point, not used).* The scripts (`probes/`) are not included in this repository; they are not
checkers and nothing in the proof depends on them.
* `probes/q2_degree.py`: for 60 random nets the degree of F/|F|, computed by counting signed preimages, agreed
  with the signature of the residue form (57 times +-1, 3 times +-3).
* `probes/q2_definite.py`: for 30 definite nets built as in [X] the degree was +-7, all fibres found had 7 or 9
  real points, and J changed sign.
* `probes/q2_endtoend.py`: 8 convex sextics that are extreme in random directions for an outer approximation
  of C (cutting planes from a Hessian minimiser) all had SOS margin >= -5e-10 with respect to e, i.e. they are
  sums of squares within solver tolerance.


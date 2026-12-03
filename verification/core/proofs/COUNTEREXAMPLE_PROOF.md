# A counterexample to Blekherman's Conjecture 7.3 in the case (3,6)

This proof record is accompanied by the exact checker `check_conj73_counterexample.py`. The notation and references
[B] and [EL] agree with the main proof record. The main theorem is proved there without Conjecture 7.3; this record
shows that the conjecture itself does not hold for all nets.

## 0. Statement

Conjecture 7.3 of [B], case (3,6) (with the misprint H_{n,2d} corrected to H_{n,d}): *if W is a 3-dimensional space
of real ternary cubics such that V_C(W) is empty and any two forms of W that intersect transversely have at most
one pair of complex conjugate common zeros, then W contains two forms that intersect transversely in real points
only.*

Let k = 1 + sqrt(2) and

    f_1 = x (x^2 + y^2 - k z^2),     f_2 = y (y^2 + z^2 - k x^2),     f_3 = z (z^2 + x^2 - k y^2),

W = span(f_1, f_2, f_3), F = (f_1, f_2, f_3), J = det DF.

**Theorem 4.**
(a) W has no common zero in P^2(C).
(b) The residue form of W is definite; so l_W generates an extreme ray of Sigma*_{3,6} whose kernel is W.
(c) J(x,y,z) <= 0 for all real (x,y,z).
(d) Any two forms of W that intersect transversely (nine distinct common zeros in P^2(C)) have exactly seven real
    common zeros and one pair of complex conjugate ones.

Consequently W satisfies the hypothesis of Conjecture 7.3 and not its conclusion.

The net is invariant under the rotation group of the tetrahedron: the cyclic shift (x,y,z) -> (y,z,x) maps
f_1 -> f_2 -> f_3 -> f_1, and the sign changes (x,y,z) -> (-x,-y,z) etc. map each f_i to +-f_i.

## 1. Proof of (a)

Let (x,y,z) in C^3 be a common zero. If x = 0, then y(y^2 + z^2) = 0 and z(z^2 - k y^2) = 0; y = 0 gives z = 0, and
y != 0 gives y^2 = -z^2, hence (1+k) z^3 = 0, z = 0, y = 0. By the cyclic symmetry the same holds if y = 0 or
z = 0. If xyz != 0, then X = x^2, Y = y^2, Z = z^2 satisfy X + Y - kZ = 0, -kX + Y + Z = 0, X - kY + Z = 0, a linear
system with determinant 2 + 3k - k^3 = -2k != 0 (k^2 = 2k + 1, k^3 = 5k + 2). So X = Y = Z = 0. ∎

## 2. Proof of (b)

Define a linear functional l on H_6 on monomials: l(x^i y^j z^m) = 0 if one of i, j, m is odd, and

    l(x^6) = l(y^6) = l(z^6) = k,                  l(x^4y^2) = l(y^4z^2) = l(z^4x^2) = 1,
    l(x^4z^2) = l(y^4x^2) = l(z^4y^2) = k - 1,     l(x^2y^2z^2) = 1.

l is invariant under the cyclic shift. *l vanishes on W.H_3.* Let m be a cubic monomial. Every monomial of f_1 has
odd degree in x and even degree in y and in z. So if m is not one of x^3, xy^2, xz^2, every monomial of f_1 m
has an odd exponent and l(f_1 m) = 0. For the three remaining monomials, with X = x^2, Y = y^2, Z = z^2:

    l(f_1 x^3)  = l(X^3) + l(X^2Y) - k l(X^2Z) = k + 1 - k(k-1) = 0,
    l(f_1 xy^2) = l(X^2Y) + l(XY^2) - k l(XYZ) = 1 + (k-1) - k = 0,
    l(f_1 xz^2) = l(X^2Z) + l(XYZ) - k l(XZ^2) = (k-1) + 1 - k = 0.

By the cyclic symmetry l vanishes on f_2 H_3 and f_3 H_3 as well. By (a) and (2.1), W.H_3 has codimension 1, so
l is a generator l_W.

*Q_l is positive semidefinite of rank 7.* H_3 is the direct sum of P_x = span(x^3, xy^2, xz^2), its cyclic images
P_y, P_z, and the line spanned by xyz; the product of two monomials from different summands has an odd exponent,
so the summands are orthogonal for B_l. On P_x, in the basis (x^3, xy^2, xz^2), the matrix of B_l is

    [ k     1     k-1 ]
    [ 1     k-1   1   ]
    [ k-1   1     1   ] .

Its kernel contains (1, 1, -k), the coordinates of f_1, and its lower right 2 x 2 block is positive definite
(diagonal entries k-1, 1 > 0, determinant k - 2 = sqrt(2) - 1 > 0). A symmetric matrix with a kernel vector whose
first coordinate is nonzero and a positive definite complementary block is positive semidefinite of rank 2. The
same holds on P_y and P_z, and B_l(xyz, xyz) = 1. So Q_l is psd of rank 2 + 2 + 2 + 1 = 7 with kernel W: the
residue form is definite, W is in D.

*l_W generates an extreme ray.* If l_W = l' + l'' with l', l'' in Sigma*, then 0 <= Q_{l'} <= Q_{l_W}, so Q_{l'}
vanishes on W, so W lies in the kernel of the psd form Q_{l'}, so l' vanishes on W.H_3 and is a multiple of
l_W. ∎

## 3. Proof of (c)

J contains only monomials with even exponents (direct expansion of the determinant). The checker verifies the
polynomial identities (items [T3a], [T3c])

    J(x,y,z) = - c(x^2, y^2, z^2),
    c(X,Y,Z) = (3/k) [ X (Z - kX + k^2 Y)^2 + Y (X - kY + k^2 Z)^2 + Z (Y - kZ + k^2 X)^2 ] - 18 XYZ,           (3.1)

    c(X, X+p, X+q) = (3/k)(p - kq)^2 (q + k^2 p) + X [ (15k-12)(p^2+q^2) + (30k-42) pq ]
                     + 9(5k-6) [ (p+q) X^2 + X^3 ].                                                       (3.2)

The constants 3/k, 15k - 12, 30k - 42, 5k - 6, k^2 are positive. So c(X,Y,Z) >= 0 whenever 0 <= X <= Y, Z (put
p = Y - X, q = Z - X). The form c is invariant under the cyclic shift of (X,Y,Z), and every point of the closed
positive octant can be shifted cyclically so that its first coordinate is the smallest. Hence c >= 0 on the
octant, and J <= 0 on R^3. ∎

(From (3.2): c vanishes on the octant only at the multiples of (0,k,1), (1,0,k), (k,1,0); so J vanishes exactly at
the six real points [0 : +-zeta : 1], [1 : 0 : +-zeta], [+-zeta : 1 : 0] of P^2, zeta^2 = k. At these points DF has
rank 1, checker item [T5]; this is the situation excluded by the generic-net proposition in the main proof record.)

## 4. Proof of (d), and conclusion

Let g, h in W have nine distinct common zeros in P^2(C). They span W_y for some y in S^2 (notation of
Proposition 2, Step 3), and the real common zeros of g, h correspond bijectively to the points of the fibre
phi^{-1}(y), phi = F/|F|. At each real common zero the gradients of g and h are linearly independent
(multiplicity 1), so the block A of Step 2 is invertible there and J != 0; by (c), J < 0. Hence all points of
phi^{-1}(y) are regular points, y is a regular value, and the degree of phi is the sum of the signs of J over the
fibre, that is, minus the number N of real common zeros. By (b) and Step 1 of Proposition 2 (the theorem of
Eisenbud-Levine and Khimshiashvili), deg phi = +-7. So N = 7. The two remaining common zeros are not real, and
they are complex conjugate because g and h are real. ∎

(A second proof of (d) without the degree formula: N is 7 or 9 by [B, Corollary 4.4] applied to the extreme ray
l_W; and N = 9 is impossible because then l_W = sum a_i ev(v_i) with exactly one negative weight (Proposition 1,
(c)) while a_i J(v_i) is independent of i (the weights remark in the main proof record) and J(v_i) < 0 for all i.)

*Conclusion.* V_C(W) is empty by (a); any two forms of W intersecting transversely have exactly one pair of complex
conjugate common zeros by (d); so the hypothesis of Conjecture 7.3 holds, and by (d) no two forms of W intersect
transversely in real points only. ∎

## 5. Remarks

(R1) The net belongs to the family F_{a,b,c} = (x(ax^2+by^2+cz^2), y(ay^2+bz^2+cx^2), z(az^2+bx^2+cy^2)) of cubic
maps that commute with the rotation group of the tetrahedron. DF_{a,b,c} has rank 1 at (1, 0, +-sqrt(-c/b)) exactly
when bc < 0 and a b^3 + a c^3 + b^2 c^2 - 3 a^2 bc = 0; (a,b,c) = (1,1,-k) is a point of this curve. Floating-point
additional screening calculations (not included and not a proof) indicate that the nets on a whole arc of this curve are
definite with semidefinite J; only (1,1,-k) is claimed here.

(R2) The main theorem is not affected: l_W is nonnegative on convex sextics because W is a limit of
nets in D that do contain a totally real transverse pair (the density and degree propositions). What fails is only the
existence of such a pair inside W itself.

(R3) The case (4,4) of the conjecture is not examined here.

(R4) *Machine-checked* (`check_conj73_counterexample.py`, Python standard library, exact arithmetic in Q(sqrt 2)):
[T0] arithmetic and sign routine; [T4] cyclic symmetry; [T1] the determinant -2k and, independently of the hand
proof, W.H_4 = H_7; [T2] l vanishes on the 30 products f_i x^alpha, W.H_3 has rank 27, the 10 x 10 moment matrix
is psd of rank 7 with kernel containing f_1, f_2, f_3, and its block on P_x is the matrix displayed above;
[T3] the identities (3.1), (3.2), cyclic invariance of c, positivity of the constants, c(1,0,k) = 0;
[T5] rank DF = 1 at (1,0,zeta). Negative controls: k replaced by 3 (the functional no longer vanishes on W.H_3
and J takes both signs at two rational points), a tampered value of l, a tampered identity, controls of the psd
routine, and the Fermat net (semidefinite J but residue form of signature 1).

*Not machine-checked:* the deductions of sections 1-4 from these facts; the quoted results ((2.1); Steps 1-3 of
the degree proposition in the main proof record, which rest on [EL]; alternatively [B, Corollary 4.4]).

*Screening only* (additional numerical tests not included): for 60 random directions y the fibre of phi had exactly 7 real
points with signed count -7; J <= -2.5e-6 on 2,000,000 random points of the sphere.

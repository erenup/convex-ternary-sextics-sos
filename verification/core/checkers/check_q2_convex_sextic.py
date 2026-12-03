#!/usr/bin/env python3
"""Exact checker for the convex ternary sextic theorem.

Python standard library only; exact integers / rationals; fails closed (no assert); same output under -I -O.

What the proof needs from a machine:
  [N]  the explicit net W* = <x^3+y^2 z, y^3+z^2 x, z^3+x^2 y> has no point of P^2(C) at which the 3x3 matrix
       of partial derivatives has rank <= 1 (the nine 2x2 minors generate everything in degree 6).
Everything else below re-checks, on explicit data, statements that are proved by hand in the text:
  [A]  the algebraic identities of section 3 (cube difference, its polarised form, Lagrange's identity);
  [X]  a completely explicit rational example: a net W with definite residue form, two cubics of W meeting
       in nine real points, the weights, the positive semidefinite moment matrix of rank 7, the decomposition of
       the functional l_W used in Proposition 1, and the signs of the Jacobian at the nine points (8 against 1);
  [NC] negative controls, all required to be rejected.
"""
import sys
from fractions import Fraction as Fr
from itertools import combinations
from math import comb

FAILS = []


def check(cond, label):
    if cond:
        print('  ok    ' + label)
    else:
        print('  FAIL  ' + label)
        FAILS.append(label)


def expect_reject(cond_rejected, label):
    if cond_rejected:
        print('  ok    (rejected, as required) ' + label)
    else:
        print('  FAIL  (not rejected) ' + label)
        FAILS.append(label)


# ---------------------------------------------------------------- polynomial arithmetic in x,y,z
def padd(p, q, c=1):
    r = dict(p)
    for m, v in q.items():
        w = r.get(m, 0) + c * v
        if w == 0:
            r.pop(m, None)
        else:
            r[m] = w
    return r


def pmul(p, q):
    r = {}
    for m1, v1 in p.items():
        for m2, v2 in q.items():
            m = (m1[0] + m2[0], m1[1] + m2[1], m1[2] + m2[2])
            w = r.get(m, 0) + v1 * v2
            if w == 0:
                r.pop(m, None)
            else:
                r[m] = w
    return r


def pscale(p, c):
    return {m: v * c for m, v in p.items()} if c != 0 else {}


def pdiff(p, j):
    r = {}
    for m, v in p.items():
        if m[j] > 0:
            mm = list(m); mm[j] -= 1
            r[tuple(mm)] = v * m[j]
    return r


def peval(p, pt):
    s = Fr(0)
    for m, v in p.items():
        s += v * Fr(pt[0]) ** m[0] * Fr(pt[1]) ** m[1] * Fr(pt[2]) ** m[2]
    return s


def lin(c):
    p = {}
    for j in range(3):
        if c[j] != 0:
            m = [0, 0, 0]; m[j] = 1
            p[tuple(m)] = Fr(c[j])
    return p


def mons(d):
    return [(a, b, d - a - b) for a in range(d, -1, -1) for b in range(d - a, -1, -1)]


def mono(m):
    return {m: Fr(1)}


def vec(p, basis):
    return [p.get(m, Fr(0)) for m in basis]


# ---------------------------------------------------------------- exact linear algebra
def rank(rows):
    M = [list(map(Fr, r)) for r in rows]
    if not M:
        return 0
    ncol = len(M[0]); rk = 0
    for c in range(ncol):
        piv = None
        for i in range(rk, len(M)):
            if M[i][c] != 0:
                piv = i; break
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        pv = M[rk][c]
        for i in range(rk + 1, len(M)):
            if M[i][c] != 0:
                f = M[i][c] / pv
                Mi = M[i]; Mr = M[rk]
                for j in range(c, ncol):
                    Mi[j] -= f * Mr[j]
        rk += 1
        if rk == len(M):
            break
    return rk


def psd_rank(S):
    """exact test of positive semidefiniteness by symmetric elimination; returns (is_psd, rank).
    A zero pivot is accepted only if its whole row is zero."""
    n = len(S); M = [list(map(Fr, r)) for r in S]; rk = 0
    for i in range(n):
        d = M[i][i]
        if d < 0:
            return False, None
        if d == 0:
            if any(M[i][j] != 0 for j in range(i, n)):
                return False, None
            continue
        rk += 1
        for r in range(i + 1, n):
            if M[r][i] != 0:
                f = M[r][i] / d
                for c in range(i, n):
                    M[r][c] -= f * M[i][c]
    return True, rk


def inertia(S):
    """(positive, negative, zero) index of a rational symmetric matrix, by congruence."""
    n = len(S); M = [list(map(Fr, r)) for r in S]; pos = neg = 0
    active = list(range(n))
    while active:
        i = None
        for k in active:
            if M[k][k] != 0:
                i = k; break
        if i is None:
            pair = None
            for a in active:
                for b in active:
                    if a < b and M[a][b] != 0:
                        pair = (a, b); break
                if pair:
                    break
            if pair is None:
                break
            a, b = pair                      # replace e_a by e_a + e_b
            for c in range(n):
                M[a][c] += M[b][c]
            for r in range(n):
                M[r][a] += M[r][b]
            i = a
        d = M[i][i]
        if d > 0:
            pos += 1
        else:
            neg += 1
        for r in active:
            if r != i and M[r][i] != 0:
                f = M[r][i] / d
                for c in range(n):
                    M[r][c] -= f * M[i][c]
                for c in range(n):
                    M[c][r] = M[r][c]
        active.remove(i)
        for c in range(n):
            M[i][c] = Fr(0); M[c][i] = Fr(0)
    return pos, neg, n - pos - neg


# ---------------------------------------------------------------- polar forms of sextic monomials
def polar_mono(gamma, a, b, k):
    """P(a,...,a,b,...,b) with 6-k copies of a and k copies of b, for the monomial x^gamma (degree 6):
    coefficient of t^k in prod_j (a_j + t b_j)^gamma_j, divided by binomial(6,k)."""
    poly = [Fr(1)]
    for j in range(3):
        for _ in range(gamma[j]):
            new = [Fr(0)] * (len(poly) + 1)
            for i, c in enumerate(poly):
                new[i] += c * Fr(a[j]); new[i + 1] += c * Fr(b[j])
            poly = new
    return poly[k] / comb(6, k)


M3 = mons(3); M6 = mons(6); M7 = mons(7)


def jacobian_matrix(F):
    return [[pdiff(F[i], j) for j in range(3)] for i in range(3)]


def det3(D):
    def m2(a, b, c, d):
        return padd(pmul(a, d), pmul(b, c), -1)
    t0 = pmul(D[0][0], m2(D[1][1], D[1][2], D[2][1], D[2][2]))
    t1 = pmul(D[0][1], m2(D[1][0], D[1][2], D[2][0], D[2][2]))
    t2 = pmul(D[0][2], m2(D[1][0], D[1][1], D[2][0], D[2][1]))
    return padd(padd(t0, t1, -1), t2)


def minors_rank(F, d):
    """rank, in degree d, of the ideal generated by the nine 2x2 minors of the Jacobian matrix of F"""
    D = jacobian_matrix(F)
    mins = []
    for r in combinations(range(3), 2):
        for c in combinations(range(3), 2):
            mins.append(padd(pmul(D[r[0]][c[0]], D[r[1]][c[1]]), pmul(D[r[0]][c[1]], D[r[1]][c[0]]), -1))
    basis = mons(d)
    rows = []
    for m4 in mins:
        if not m4:
            continue
        for mm in mons(d - 4):
            rows.append(vec(pmul(m4, mono(mm)), basis))
    return rank(rows), len(basis)


def main():
    X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    x, y, z = mono(X), mono(Y), mono(Z)

    # ============================================================ [A] identities
    print('[A] algebraic identities (two variables al, be are modelled by x, y)')
    al, be = x, y
    l = padd(al, be, -1); s = padd(al, be)
    cube = lambda p: pmul(p, pmul(p, p))
    sq = lambda p: pmul(p, p)
    d3 = padd(cube(al), cube(be), -1)
    rhs1 = pmul(l, padd(sq(l), pscale(sq(s), Fr(3))))
    check(pscale(d3, Fr(4)) == rhs1, 'A1  4(al^3 - be^3) = l (l^2 + 3 s^2),  l = al - be, s = al + be')
    l2, s2 = sq(l), sq(s)
    rhs2 = padd(padd(cube(l2), pscale(pmul(sq(l2), s2), Fr(6))), pscale(pmul(l2, sq(s2)), Fr(9)))
    check(pscale(sq(d3), Fr(16)) == rhs2, 'A2  16(al^3 - be^3)^2 = l^6 + 6 l^4 s^2 + 9 l^2 s^4')
    bad = padd(padd(cube(l2), pscale(pmul(sq(l2), s2), Fr(5))), pscale(pmul(l2, sq(s2)), Fr(9)))
    expect_reject(pscale(sq(d3), Fr(16)) != bad, 'NC4 the same identity with 6 replaced by 5')
    # polarised form on all 28 sextic monomials, for several rational pairs of vectors
    okA3 = True
    for (vx, vy) in (((1, 2, -1), (3, -1, 2)), ((Fr(1, 2), -3, 5), (2, 7, Fr(-1, 3))), ((0, 1, 1), (1, 0, -2))):
        lam = tuple(Fr(vx[j]) - Fr(vy[j]) for j in range(3)); sig = tuple(Fr(vx[j]) + Fr(vy[j]) for j in range(3))
        for g in M6:
            lhs = polar_mono(g, vx, vx, 0) + polar_mono(g, vy, vy, 0) - 2 * polar_mono(g, vx, vy, 3)
            rhs = (polar_mono(g, lam, lam, 0) + 6 * polar_mono(g, lam, sig, 2) + 9 * polar_mono(g, lam, sig, 4)) / 16
            if lhs != rhs:
                okA3 = False
    check(okA3, 'A3  p(x)+p(y)-2P(x^3,y^3) = [p(x-y) + 6P((x-y)^4,(x+y)^2) + 9P((x-y)^2,(x+y)^4)]/16 on all monomials')
    # Lagrange identity with 8 terms
    c = [Fr(v) for v in (3, -1, 2, 5, -7, 1, 4, -2)]
    b = [Fr(v, 36) for v in (1, 2, 3, 4, 5, 6, 7, 8)]
    Pi = [[Fr((i + 1) * (j + 1) + (i - j) ** 2 * 3 - 7) for j in range(8)] for i in range(8)]
    lhs = sum(c[i] ** 2 / b[i] * Pi[i][i] for i in range(8)) - sum(c[i] * c[j] * Pi[i][j] for i in range(8) for j in range(8))
    rhs = sum(b[i] * b[j] * ((c[i] / b[i]) ** 2 * Pi[i][i] + (c[j] / b[j]) ** 2 * Pi[j][j]
                             - 2 * (c[i] / b[i]) * (c[j] / b[j]) * Pi[i][j]) for i in range(8) for j in range(i + 1, 8))
    check(sum(b) == 1 and lhs == rhs, 'A4  Lagrange identity (8 terms, sum b_i = 1)')

    # ============================================================ [N] the net W*
    print('[N] the net W* = <x^3+y^2 z, y^3+z^2 x, z^3+x^2 y> has no point with rank DF <= 1')
    Wstar = [padd(cube(x), pmul(sq(y), z)), padd(cube(y), pmul(sq(z), x)), padd(cube(z), pmul(sq(x), y))]
    rk, dm = minors_rank(Wstar, 6)
    print('      rank of the degree-6 part of the ideal of 2x2 minors:', rk, 'of', dm)
    check(rk == 28 and dm == 28, 'N1  the nine 2x2 minors of DF generate all forms of degree 6 (so they have no common zero)')
    check(rank([vec(f, M3) for f in Wstar]) == 3, 'N2  W* is 3-dimensional')
    fermat = [cube(x), cube(y), cube(z)]
    rkF = [minors_rank(fermat, d) for d in (6, 7, 8)]
    print('      Fermat net, same ranks in degrees 6,7,8:', rkF)
    expect_reject(all(r < dm_ for (r, dm_) in rkF), 'NC2 Fermat net <x^3,y^3,z^3> (it has rank-1 points such as (1,0,0))')

    # ============================================================ [X] worked example
    print('[X] explicit example: g1 = xyz, g2 = (x+y+z)(x-y+2z)(x+2y-z), and a third cubic f3')
    L1 = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    L2 = [(1, 1, 1), (1, -1, 2), (1, 2, -1)]
    g1 = pmul(lin(L1[0]), pmul(lin(L1[1]), lin(L1[2])))
    g2 = pmul(lin(L2[0]), pmul(lin(L2[1]), lin(L2[2])))

    def cross(a, b_):
        return (a[1] * b_[2] - a[2] * b_[1], a[2] * b_[0] - a[0] * b_[2], a[0] * b_[1] - a[1] * b_[0])
    V = [cross(a, b_) for a in L1 for b_ in L2]
    print('      nine points:', V)
    check(all(peval(g1, v) == 0 and peval(g2, v) == 0 for v in V), 'X1a g1 = g2 = 0 at the nine points')
    check(all(cross(V[i], V[j]) != (0, 0, 0) for i in range(9) for j in range(i)), 'X1b the nine points are pairwise distinct in P^2')
    E = [[peval(mono(m), v) for m in M3] for v in V]                       # 9 x 10
    check(rank(E) == 8, 'X2a the nine points impose exactly 8 conditions on cubics')
    u = [Fr(t) for t in (-2, -1, -1, -9, 3, -3, -9, -3, 3)]
    check(all(sum(u[i] * E[i][k] for i in range(9)) == 0 for k in range(10)) and all(t != 0 for t in u),
          'X2b Cayley-Bacharach relation sum u_i f(v_i) = 0 for all cubics f, with all u_i nonzero')
    kneg = 4
    a = [Fr(8) * u[i] ** 2 / u[kneg] ** 2 for i in range(9)]; a[kneg] = Fr(-1)
    print('      weights a =', [str(t) for t in a])
    check(sum(u[i] ** 2 / a[i] for i in range(9)) == 0 and sum(1 for t in a if t < 0) == 1,
          'X3  exactly one negative weight and sum u_i^2/a_i = 0')
    f3num = {(3, 0, 0): -6, (2, 1, 0): -10, (2, 0, 1): 4, (1, 2, 0): 4, (1, 0, 2): 8, (0, 3, 0): 6, (0, 2, 1): -6, (0, 1, 2): -3}
    f3 = {m: Fr(v, 16) for m, v in f3num.items()}
    check(all(peval(f3, V[i]) == u[i] / a[i] for i in range(9)), 'X4  f3(v_i) = u_i / a_i (in particular f3 has no zero among the nine points)')
    W = [g1, g2, f3]
    ell = {g: sum(a[i] * peval(mono(g), V[i]) for i in range(9)) for g in M6}      # functional on sextic monomials

    def ell_of(p):
        return sum(v * ell[m] for m, v in p.items())
    prods = [pmul(f, mono(m)) for f in W for m in M3]
    check(all(ell_of(p) == 0 for p in prods), 'X5a l = sum a_i ev(v_i) vanishes on W.H_3')
    check(rank([vec(p, M6) for p in prods]) == 27 and any(v != 0 for v in ell.values()),
          'X5b W.H_3 has codimension 1 in H_6, so l spans its annihilator')
    check(rank([vec(pmul(f, mono(m)), M7) for f in W for m in mons(4)]) == 36,
          'X6  W.H_4 = H_7, hence W has no common zero in P^2(C)')
    Mom = [[ell[(m1[0] + m2[0], m1[1] + m2[1], m1[2] + m2[2])] for m2 in M3] for m1 in M3]
    ok, rk = psd_rank(Mom)
    check(ok and rk == 7, 'X7a the moment matrix (l(x^(alpha+beta))) is positive semidefinite of rank 7')
    check(all(all(sum(Mom[i][j] * vec(f, M3)[j] for j in range(10)) == 0 for i in range(10)) for f in W),
          'X7b its kernel contains g1, g2, f3 (so the residue form of W is definite and l is in Sigma*)')
    print('      inertia of the moment matrix:', inertia(Mom))
    # Lagrange decomposition of l
    idx = [i for i in range(9) if i != kneg]
    cc = {i: -u[i] / u[kneg] for i in idx}
    bb = {i: cc[i] ** 2 * abs(a[kneg]) / a[i] for i in idx}
    check(sum(bb.values()) == 1 and all(t > 0 for t in bb.values()), 'X8a b_i = c_i^2 |a_9| / a_i are positive and sum to 1')
    okX8 = True
    for g in M6:
        tot = Fr(0)
        for i_, i in enumerate(idx):
            for j in idx[i_ + 1:]:
                si = cc[i] / bb[i]; sj = cc[j] / bb[j]
                T = si ** 2 * polar_mono(g, V[i], V[i], 0) + sj ** 2 * polar_mono(g, V[j], V[j], 0) \
                    - 2 * si * sj * polar_mono(g, V[i], V[j], 3)
                tot += bb[i] * bb[j] * T
        if tot * abs(a[kneg]) != ell[g]:
            okX8 = False
    check(okX8, 'X8b l = |a_9| sum_{i<j} b_i b_j T_ij,  T_ij(p) = s_i^2 p(v_i) + s_j^2 p(v_j) - 2 s_i s_j P(v_i^3, v_j^3)')
    # Jacobian at the nine points
    Jdet = det3(jacobian_matrix(W))
    Jv = [peval(Jdet, v) for v in V]
    signs = [1 if t > 0 else (-1 if t < 0 else 0) for t in Jv]
    print('      signs of det DF at the nine points:', signs)
    check(0 not in signs and sorted(signs.count(sg) for sg in (1, -1)) == [1, 8] and signs[kneg] != signs[(kneg + 1) % 9],
          'X9a eight Jacobian signs agree and the ninth (the node of negative weight) is opposite: |8 - 1| = 7')
    check(len({a[i] * Jv[i] for i in range(9)}) == 1, 'X9b a_i * det DF(v_i) is the same for all i (Euler-Jacobi)')
    # a strictly positive sextic on the boundary of Sigma, and values of l on some convex sextics
    q = padd(padd(sq(g1), sq(g2)), sq(f3))
    r2 = padd(padd(sq(x), sq(y)), sq(z))
    e = {}
    for m in M3:
        e = padd(e, sq(mono(m)))
    conv = {'(x^2+y^2+z^2)^3': cube(r2), 'x^6+y^6+z^6': padd(padd(cube(sq(x)), cube(sq(y))), cube(sq(z))),
            '(x^2+2y^2+3z^2)^3': cube(padd(padd(sq(x), pscale(sq(y), Fr(2))), pscale(sq(z), Fr(3)))),
            '(x+y+z)^6 + (x-2y)^6 + z^6': padd(padd(cube(sq(lin((1, 1, 1)))), cube(sq(lin((1, -2, 0))))), cube(sq(z)))}
    vals = {k: ell_of(p) for k, p in conv.items()}
    print('      l on some convex sextics:', {k: str(v) for k, v in vals.items()})
    check(ell_of(q) == 0 and ell_of(e) > 0 and all(v >= 0 for v in vals.values()),
          'X10 l(g1^2+g2^2+f3^2) = 0, l(e) > 0, and l >= 0 on the listed convex sextics')

    # ============================================================ [NC] further negative controls
    print('[NC] negative controls')
    ellF = {g: Fr(1 if g == (2, 2, 2) else 0) for g in M6}
    MomF = [[ellF[(m1[0] + m2[0], m1[1] + m2[1], m1[2] + m2[2])] for m2 in M3] for m1 in M3]
    inF = inertia(MomF)
    print('      Fermat net: inertia of its residue form on H_3:', inF)
    expect_reject(inF == (4, 3, 3) and not psd_rank(MomF)[0], 'NC1 the Fermat net is not definite (signature 1)')
    a_bad = list(a); a_bad[kneg] = Fr(-2)
    ell_bad = {g: sum(a_bad[i] * peval(mono(g), V[i]) for i in range(9)) for g in M6}
    Mom_bad = [[ell_bad[(m1[0] + m2[0], m1[1] + m2[1], m1[2] + m2[2])] for m2 in M3] for m1 in M3]
    expect_reject(not psd_rank(Mom_bad)[0], 'NC3 the negative weight replaced by -2: moment matrix not positive semidefinite')
    a_sw = list(a); a_sw[kneg], a_sw[0] = abs(a[kneg]), -a[0]
    ell_sw = {g: sum(a_sw[i] * peval(mono(g), V[i]) for i in range(9)) for g in M6}
    Mom_sw = [[ell_sw[(m1[0] + m2[0], m1[1] + m2[1], m1[2] + m2[2])] for m2 in M3] for m1 in M3]
    expect_reject(not psd_rank(Mom_sw)[0], 'NC6 the negative sign moved to another node: not positive semidefinite')
    expect_reject(psd_rank([[1, 1], [1, 1]]) == (True, 1) and not psd_rank([[0, 1], [1, 0]])[0] and not psd_rank([[1, 2], [2, 1]])[0],
                  'NC5 elimination routine: accepts [[1,1],[1,1]], rejects [[0,1],[1,0]] and [[1,2],[2,1]]')

    print()
    if FAILS:
        print('RESULT: FAILED (%d): %s' % (len(FAILS), '; '.join(FAILS)))
        return 1
    print('RESULT: ALL CHECKS PASSED')
    return 0


if __name__ == '__main__':
    sys.exit(main())

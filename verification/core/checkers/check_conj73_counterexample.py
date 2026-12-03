#!/usr/bin/env python3
"""Exact checker for the explicit ternary cubic net that satisfies the hypothesis of Blekherman's
Conjecture 7.3 (case (3,6)) and not its conclusion.

    k = 1 + sqrt(2),   f1 = x(x^2 + y^2 - k z^2),  f2 = y(y^2 + z^2 - k x^2),  f3 = z(z^2 + x^2 - k y^2).

Python standard library only; exact arithmetic in Q(sqrt 2) (pairs of rationals); fails closed (no assert);
same output under -I -O.

  [T0] arithmetic of Q(sqrt2) and of k;                [T4] cyclic symmetry of the net;
  [T1] W has no common zero in P^2(C);                 [T2] the residue form of W is definite (explicit l);
  [T3] J = det DF is <= 0 on R^3: two polynomial identities and four sign tests;
  [T5] DF has rank 1 at (1, 0, zeta), zeta^2 = k (not needed for the theorem);
  [NC] negative controls.
"""
import sys
from fractions import Fraction as Fr

FAILS = []


def check(cond, label):
    print(('  ok    ' if cond else '  FAIL  ') + label)
    if not cond:
        FAILS.append(label)


def expect_reject(rejected, label):
    print(('  ok    (rejected, as required) ' if rejected else '  FAIL  (not rejected) ') + label)
    if not rejected:
        FAILS.append(label)


class Q2:
    """a + b*sqrt(2), a, b rational"""
    __slots__ = ('a', 'b')

    def __init__(self, a=0, b=0):
        self.a = Fr(a); self.b = Fr(b)

    @staticmethod
    def of(v):
        return v if isinstance(v, Q2) else Q2(v)

    def __add__(self, o):
        o = Q2.of(o); return Q2(self.a + o.a, self.b + o.b)
    __radd__ = __add__

    def __neg__(self):
        return Q2(-self.a, -self.b)

    def __sub__(self, o):
        o = Q2.of(o); return Q2(self.a - o.a, self.b - o.b)

    def __rsub__(self, o):
        return Q2.of(o) - self

    def __mul__(self, o):
        o = Q2.of(o); return Q2(self.a * o.a + 2 * self.b * o.b, self.a * o.b + self.b * o.a)
    __rmul__ = __mul__

    def inv(self):
        n = self.a * self.a - 2 * self.b * self.b          # nonzero unless self == 0 (sqrt2 is irrational)
        if n == 0:
            raise ZeroDivisionError('inverse of zero in Q(sqrt2)')
        return Q2(self.a / n, -self.b / n)

    def __truediv__(self, o):
        return self * Q2.of(o).inv()

    def __rtruediv__(self, o):
        return Q2.of(o) * self.inv()

    def __eq__(self, o):
        o = Q2.of(o); return self.a == o.a and self.b == o.b

    def __ne__(self, o):
        return not self.__eq__(o)

    def __hash__(self):
        return hash((self.a, self.b))

    def is_zero(self):
        return self.a == 0 and self.b == 0

    def sign(self):
        a, b = self.a, self.b
        if a == 0 and b == 0:
            return 0
        if a >= 0 and b >= 0:
            return 1
        if a <= 0 and b <= 0:
            return -1
        # opposite signs: compare a^2 with 2 b^2
        if a > 0:                                    # b < 0
            return 1 if a * a > 2 * b * b else -1
        return 1 if 2 * b * b > a * a else -1        # a < 0 < b

    def __repr__(self):
        return '%s%+s*sqrt2' % (self.a, self.b)


ZERO = Q2(0); ONE = Q2(1); S2 = Q2(0, 1); K = Q2(1, 1)


# ---------------------------------------------------------------- polynomials with Q2 coefficients
def padd(p, q, c=ONE):
    c = Q2.of(c); r = dict(p)
    for m, v in q.items():
        w = r.get(m, ZERO) + c * v
        if w.is_zero():
            r.pop(m, None)
        else:
            r[m] = w
    return r


def pmul(p, q):
    r = {}
    for m1, v1 in p.items():
        for m2, v2 in q.items():
            m = tuple(a + b for a, b in zip(m1, m2))
            w = r.get(m, ZERO) + v1 * v2
            if w.is_zero():
                r.pop(m, None)
            else:
                r[m] = w
    return r


def pscale(p, c):
    c = Q2.of(c)
    return {} if c.is_zero() else {m: v * c for m, v in p.items()}


def pdiff(p, j):
    r = {}
    for m, v in p.items():
        if m[j] > 0:
            mm = list(m); mm[j] -= 1
            r[tuple(mm)] = v * m[j]
    return r


def peval(p, pt):
    s = ZERO
    for m, v in p.items():
        t = v
        for j in range(len(pt)):
            for _ in range(m[j]):
                t = t * pt[j]
        s = s + t
    return s


def psubst(p, images):
    """substitute variable j -> polynomial images[j]"""
    nv_out = len(next(iter(images[0])))
    r = {}
    for m, v in p.items():
        t = {tuple([0] * nv_out): v}
        for j in range(len(images)):
            for _ in range(m[j]):
                t = pmul(t, images[j])
        r = padd(r, t)
    return r


def mono(m):
    return {tuple(m): ONE}


def mons(d, nv=3):
    if nv == 1:
        return [(d,)]
    return [(a,) + rest for a in range(d, -1, -1) for rest in mons(d - a, nv - 1)]


def vec(p, basis):
    return [p.get(m, ZERO) for m in basis]


def rank(rows):
    M = [list(r) for r in rows]
    if not M:
        return 0
    ncol = len(M[0]); rk = 0
    for c in range(ncol):
        piv = None
        for i in range(rk, len(M)):
            if not M[i][c].is_zero():
                piv = i; break
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        pinv = M[rk][c].inv()
        for i in range(rk + 1, len(M)):
            if not M[i][c].is_zero():
                f = M[i][c] * pinv
                Mi = M[i]; Mr = M[rk]
                for j in range(c, ncol):
                    if not Mr[j].is_zero():
                        Mi[j] = Mi[j] - f * Mr[j]
        rk += 1
        if rk == len(M):
            break
    return rk


def psd_rank(S):
    """exact psd test over Q(sqrt2) by symmetric elimination; a zero pivot needs a zero row"""
    n = len(S); M = [[Q2.of(v) for v in r] for r in S]; rk = 0
    for i in range(n):
        d = M[i][i]; sg = d.sign()
        if sg < 0:
            return False, None
        if sg == 0:
            if any(not M[i][j].is_zero() for j in range(i, n)):
                return False, None
            continue
        rk += 1; dinv = d.inv()
        for r in range(i + 1, n):
            if not M[r][i].is_zero():
                f = M[r][i] * dinv
                for c in range(i, n):
                    M[r][c] = M[r][c] - f * M[i][c]
    return True, rk


def det3(D):
    def m2(a, b, c, d):
        return padd(pmul(a, d), pmul(b, c), -ONE)
    t0 = pmul(D[0][0], m2(D[1][1], D[1][2], D[2][1], D[2][2]))
    t1 = pmul(D[0][1], m2(D[1][0], D[1][2], D[2][0], D[2][2]))
    t2 = pmul(D[0][2], m2(D[1][0], D[1][1], D[2][0], D[2][1]))
    return padd(padd(t0, t1, -ONE), t2)


def net(k):
    x, y, z = mono((1, 0, 0)), mono((0, 1, 0)), mono((0, 0, 1))
    sq = lambda p: pmul(p, p)
    f1 = pmul(x, padd(padd(sq(x), sq(y)), sq(z), -k))
    f2 = pmul(y, padd(padd(sq(y), sq(z)), sq(x), -k))
    f3 = pmul(z, padd(padd(sq(z), sq(x)), sq(y), -k))
    return [f1, f2, f3]


def jacobian(F):
    return [[pdiff(F[i], j) for j in range(3)] for i in range(3)]


def lam_functional(k, l111=ONE):
    """l on sextic monomials: zero if an exponent is odd; on x^(2a) y^(2b) z^(2c) the cyclic values
       300 -> k, 210 -> 1, 201 -> k-1, 111 -> l111   (a,b,c) up to cyclic shifts"""
    table = {}
    for (a, b, c), v in (((3, 0, 0), k), ((2, 1, 0), ONE), ((2, 0, 1), k - 1), ((1, 1, 1), l111)):
        for sh in ((a, b, c), (c, a, b), (b, c, a)):       # (a,b,c) -> exponents of (X,Y,Z) shifted cyclically
            table[sh] = v

    def l(mon):
        if any(e % 2 for e in mon):
            return ZERO
        return table[tuple(e // 2 for e in mon)]
    return l


def main():
    M3, M4, M6, M7 = mons(3), mons(4), mons(6), mons(7)
    print('[T0] arithmetic in Q(sqrt2); k = 1 + sqrt2')
    check(K * K == 2 * K + 1 and K * K * K == 5 * K + 2 and ONE / K == K - 2 and S2 * S2 == Q2(2),
          'T0a k^2 = 2k+1, k^3 = 5k+2, 1/k = k-2, sqrt2^2 = 2')
    check(Q2(3, -2).sign() == 1 and Q2(7, -5).sign() == -1 and Q2(-1, 1).sign() == 1 and Q2(0).sign() == 0
          and Q2(-3, 2).sign() == -1, 'T0b sign routine: 3-2sqrt2 > 0, 7-5sqrt2 < 0, -1+sqrt2 > 0, -3+2sqrt2 < 0')

    F = net(K)
    print('[T4] cyclic symmetry')
    x, y, z = mono((1, 0, 0)), mono((0, 1, 0)), mono((0, 0, 1))
    cyc = [y, z, x]                                           # (x,y,z) -> (y,z,x)
    check(psubst(F[0], cyc) == F[1] and psubst(F[1], cyc) == F[2] and psubst(F[2], cyc) == F[0],
          'T4  f1(y,z,x) = f2, f2(y,z,x) = f3, f3(y,z,x) = f1')

    print('[T1] no common zero in P^2(C)')
    dsys = K * 0 + (ONE * (ONE + K) - ONE * (-K - ONE) + (-K) * (K * K - ONE))
    check(dsys == -2 * K and not dsys.is_zero(), 'T1a det [[1,1,-k],[-k,1,1],[1,-k,1]] = -2k, nonzero')
    r7 = rank([vec(pmul(f, mono(m)), M7) for f in F for m in M4])
    check(r7 == 36, 'T1b W.H_4 = H_7 (rank 36 of 36)')

    print('[T2] the residue form is definite')
    l = lam_functional(K)

    def l_of(p):
        s = ZERO
        for m, v in p.items():
            s = s + v * l(m)
        return s
    prods = [pmul(f, mono(m)) for f in F for m in M3]
    check(all(l_of(p).is_zero() for p in prods), 'T2a l vanishes on W.H_3 (30 products)')
    check(rank([vec(p, M6) for p in prods]) == 27, 'T2b W.H_3 has codimension 1 in H_6')
    Mom = [[l(tuple(a + b for a, b in zip(m1, m2))) for m2 in M3] for m1 in M3]
    ok, rk = psd_rank(Mom)
    check(ok and rk == 7, 'T2c moment matrix (l(x^(alpha+beta))) is positive semidefinite of rank 7')
    check(all(all(sum((Mom[i][j] * vec(f, M3)[j] for j in range(10)), ZERO).is_zero() for i in range(10)) for f in F),
          'T2d its kernel contains f1, f2, f3')
    blockx = [[K, ONE, K - 1], [ONE, K - 1, ONE], [K - 1, ONE, ONE]]
    idx = [M3.index((3, 0, 0)), M3.index((1, 2, 0)), M3.index((1, 0, 2))]
    check(all(Mom[idx[i]][idx[j]] == blockx[i][j] for i in range(3) for j in range(3))
          and (blockx[1][1] * blockx[2][2] - blockx[1][2] * blockx[2][1]) == K - 2 and (K - 2).sign() == 1
          and Mom[M3.index((1, 1, 1))][M3.index((1, 1, 1))] == ONE,
          'T2e block on (x^3, xy^2, xz^2) is [[k,1,k-1],[1,k-1,1],[k-1,1,1]], minor k-2 > 0; l(x^2y^2z^2) = 1')

    print('[T3] J = det DF is <= 0 on R^3')
    Jd = det3(jacobian(F))
    X, Y, Z = mono((1, 0, 0)), mono((0, 1, 0)), mono((0, 0, 1))

    def cform(k):
        def term(A, B, C):                                   # A (C - k A + k^2 B)^2
            lin = padd(padd(C, A, -k), B, k * k)
            return pmul(A, pmul(lin, lin))
        s = padd(padd(term(X, Y, Z), term(Y, Z, X)), term(Z, X, Y))
        return padd(pscale(s, 3 / k), pmul(X, pmul(Y, Z)), Q2(-18))
    c = cform(K)
    sqv = [pmul(x, x), pmul(y, y), pmul(z, z)]
    check(padd(Jd, psubst(c, sqv)) == {}, 'T3a J(x,y,z) = -c(x^2,y^2,z^2),  c = (3/k) sum_cyc X (Z - kX + k^2 Y)^2 - 18 XYZ')
    check(psubst(c, [Y, Z, X]) == c, 'T3b c is invariant under the cyclic shift of (X,Y,Z)')
    # c(X, X+p, X+q) in variables (X, p, q)
    Xv, p, q = mono((1, 0, 0)), mono((0, 1, 0)), mono((0, 0, 1))
    lhs = psubst(c, [Xv, padd(Xv, p), padd(Xv, q)])
    pq2 = pmul(padd(p, q, -K), padd(p, q, -K))
    t0 = pscale(pmul(pq2, padd(q, p, K * K)), 3 / K)
    t1 = pmul(Xv, padd(pscale(padd(pmul(p, p), pmul(q, q)), 15 * K - 12), pscale(pmul(p, q), 30 * K - 42)))
    t2 = pscale(padd(pmul(pmul(Xv, Xv), padd(p, q)), pmul(Xv, pmul(Xv, Xv))), 9 * (5 * K - 6))
    check(lhs == padd(padd(t0, t1), t2),
          'T3c c(X,X+p,X+q) = (3/k)(p-kq)^2(q+k^2 p) + X[(15k-12)(p^2+q^2)+(30k-42)pq] + 9(5k-6)[(p+q)X^2 + X^3]')
    check((3 / K).sign() == 1 and (15 * K - 12).sign() == 1 and (30 * K - 42).sign() == 1 and (5 * K - 6).sign() == 1
          and (K * K).sign() == 1, 'T3d the constants 3/k, 15k-12, 30k-42, 5k-6, k^2 are positive')
    check(peval(c, [ONE, ZERO, K]).is_zero() and peval(c, [ONE, ONE, ONE]) == 9 * (5 * K - 6),
          'T3e c(1,0,k) = 0 and c(1,1,1) = 9(5k-6)')

    print('[T5] rank of DF at (1, 0, zeta), zeta^2 = k')
    D = jacobian(F)

    def at_zeta(pol):
        """value at (1, 0, zeta) as (A, B) meaning A + B zeta, using zeta^2 = k"""
        A = ZERO; B = ZERO
        for m, v in pol.items():
            if m[1] != 0:
                continue
            kp = ONE
            for _ in range(m[2] // 2):
                kp = kp * K
            if m[2] % 2 == 0:
                A = A + v * kp
            else:
                B = B + v * kp
        return A, B

    def mul_zeta(u, v):
        return (u[0] * v[0] + u[1] * v[1] * K, u[0] * v[1] + u[1] * v[0])
    Dz = [[at_zeta(D[i][j]) for j in range(3)] for i in range(3)]
    okr = True
    for r0 in range(3):
        for r1 in range(r0 + 1, 3):
            for c0 in range(3):
                for c1 in range(c0 + 1, 3):
                    u = mul_zeta(Dz[r0][c0], Dz[r1][c1]); v = mul_zeta(Dz[r0][c1], Dz[r1][c0])
                    if not ((u[0] - v[0]).is_zero() and (u[1] - v[1]).is_zero()):
                        okr = False
    nonzero = any(not (e[0].is_zero() and e[1].is_zero()) for row in Dz for e in row)
    check(okr and nonzero, 'T5  all 2x2 minors of DF vanish at (1,0,zeta) and DF is not zero there: rank exactly 1')

    print('[NC] negative controls')
    k2 = Q2(3)
    F2 = net(k2); l2 = lam_functional(k2)
    bad = any(not sum((v * l2(m) for m, v in pmul(f, mono(mm)).items()), ZERO).is_zero() for f in F2 for mm in M3)
    J2 = det3(jacobian(F2))
    s1 = peval(J2, [ONE, ZERO, ZERO]).sign(); s2 = peval(J2, [ONE, ZERO, Q2(Fr(3, 2))]).sign()
    print('      k = 3: sign J(1,0,0) =', s1, ', sign J(1,0,3/2) =', s2)
    expect_reject(bad and s1 * s2 == -1, 'NC1 k replaced by 3: the functional no longer vanishes on W.H_3 and J takes both signs')
    l3 = lam_functional(K, l111=Q2(2))
    expect_reject(any(not sum((v * l3(m) for m, v in p_.items()), ZERO).is_zero() for p_ in prods),
                  'NC3 l(x^2y^2z^2) replaced by 2: no longer vanishes on W.H_3')
    expect_reject(psd_rank([[ONE, S2], [S2, Q2(2)]]) == (True, 1) and not psd_rank([[ONE, S2], [S2, ONE]])[0]
                  and not psd_rank([[ZERO, ONE], [ONE, ZERO]])[0],
                  'NC4 psd routine: accepts [[1,r],[r,2]], rejects [[1,r],[r,1]] and [[0,1],[1,0]]  (r = sqrt2)')
    cbad = padd(c, pmul(X, pmul(Y, Z)), Q2(-1))
    expect_reject(padd(Jd, psubst(cbad, sqv)) != {}, 'NC6 identity T3a with -19 XYZ instead of -18 XYZ')
    fermat = [mono((3, 0, 0)), mono((0, 3, 0)), mono((0, 0, 3))]
    lF = lambda m: ONE if tuple(m) == (2, 2, 2) else ZERO
    MomF = [[lF(tuple(a + b for a, b in zip(m1, m2))) for m2 in M3] for m1 in M3]
    expect_reject(not psd_rank(MomF)[0] and not psd_rank([[-v for v in r] for r in MomF])[0],
                  'NC7 Fermat net (J = 27 x^2y^2z^2 >= 0): its residue form is not definite')
    print()
    if FAILS:
        print('RESULT: FAILED (%d): %s' % (len(FAILS), '; '.join(FAILS)))
        return 1
    print('RESULT: ALL CHECKS PASSED')
    return 0


if __name__ == '__main__':
    sys.exit(main())

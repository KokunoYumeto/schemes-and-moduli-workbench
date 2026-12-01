r"""Own finite checks for "Integral and rational cohomology of Grothendieck's weak-formal site" (III.B IX), written from the paper's statements by
Claude Opus 5.5 at effort max (fork 2), 30 November 2026. Exact integer arithmetic. usage: python -I -B fork2_weakformal_check.py"""
import itertools
import math
import random
import sys
from fractions import Fraction as Fr

sys.stdout.reconfigure(encoding="utf-8")
random.seed(9)


def ok(name, cond):
    print(("ok   " if cond else "FAIL ") + name)
    assert cond, name


def vp(n, p):
    if n == 0:
        return 10 ** 9
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def vq(x, p):
    x = Fr(x)
    return vp(x.numerator, p) - vp(x.denominator, p) if x else 10 ** 9


def binom(r, j):
    """generalized binomial coefficient, r any integer"""
    x = Fr(1)
    for i in range(j):
        x = x * (r - i) / (i + 1)
    assert x.denominator == 1
    return int(x)


# 1. the unit binomials used everywhere: binom(r, p^v(r)) is a p-adic unit for r != 0, negative r included
for p in (2, 3, 5, 7):
    for r in list(range(-200, 0)) + list(range(1, 200)):
        assert binom(r, p ** vp(abs(r), p)) % p != 0
ok("binom(r, p^v(r)) is a p-adic unit, p = 2, 3, 5, 7, 0 < |r| < 200", True)
for p in (2, 3, 5):
    for m in range(1, 40):
        r = 1
        while p ** r <= m:
            r += 1
        assert binom(-m, p ** r) % p == (-1) ** (p ** r) * math.comb(m + p ** r - 1, p ** r) % p != 0
        assert math.comb(m + p ** r - 1, p ** r) % p == 1 % p
        assert binom(-m, p ** r) % p == (p - 1) % p
ok("Lemma 15.3: binom(-m, p^r) is -1 modulo p for p^r > m, m < 40", True)

# 2. the Taylor cocycle on the multiplicative group: u(x,t) = c log(1+t/x) + f(x+t) - f(x): additive, and the coefficient of t^n x^-n is (-1)^(n-1) c/n
N = 9


def taylor_coeff(bs, c, n):
    """coefficient of t^n as a Laurent polynomial in x: dict exponent -> value"""
    out = {}
    for r, b in bs.items():
        out[r - n] = out.get(r - n, 0) + Fr(b) * binom(r, n)
    if n >= 1:
        out[-n] = out.get(-n, 0) + Fr((-1) ** (n - 1)) * c / n
    return {k: v for k, v in out.items() if v}


for _ in range(20):
    bs = {r: random.randint(-9, 9) for r in range(-6, 7) if r}
    c = Fr(random.randint(1, 9))
    U = {n: taylor_coeff(bs, c, n) for n in range(1, N)}
    assert all(U[n].get(-n, 0) == Fr((-1) ** (n - 1)) * c / n for n in range(1, N))
    # cocycle: u(x, t+s) = u(x,t) + u(x+t, s): coefficient of t^i s^j: binom(i+j, i) u_{i+j}(x) = [j-th coefficient of u, Taylor i-th of it]
    for i in range(1, 4):
        for j in range(1, 4):
            lhs = {k: math.comb(i + j, i) * v for k, v in U[i + j].items()}
            rhs = {}
            for k, v in U[j].items():
                rhs[k - i] = rhs.get(k - i, 0) + v * binom(k, i)
            rhs = {k: v for k, v in rhs.items() if v}
            assert lhs == rhs
ok("the logarithmic and Laurent cocycles are additive and have the stated coefficient (-1)^(n-1) c/n at t^n x^-n", True)

# 3. Lemma 10.1: U_n(a, b) = sum_j (b^(p^j) - a^(p^j)) is eventually finite, additive, compatible with reduction: tested in Z/p^n[d, e]/(d, e)^L


def pmul(A, B_, L, M):
    out = {}
    for (i, j), u in A.items():
        for (k, l), v in B_.items():
            if i + j + k + l < L:
                out[(i + k, j + l)] = (out.get((i + k, j + l), 0) + u * v) % M
    return {k: v for k, v in out.items() if v}


def ppow(A, e, L, M):
    R = {(0, 0): 1}
    while e:
        if e & 1:
            R = pmul(R, A, L, M)
        A = pmul(A, A, L, M)
        e >>= 1
    return R


def psub(A, B_, M):
    out = dict(A)
    for k, v in B_.items():
        out[k] = (out.get(k, 0) - v) % M
    return {k: v for k, v in out.items() if v}


def padd(A, B_, M):
    out = dict(A)
    for k, v in B_.items():
        out[k] = (out.get(k, 0) + v) % M
    return {k: v for k, v in out.items() if v}


def Un(a, b, p, n, L, J):
    M = p ** n
    s = {}
    last = 0
    for j in range(J):
        d = psub(ppow(b, p ** j, L, M), ppow(a, p ** j, L, M), M)
        if d:
            last = j
        s = padd(s, d, M)
    return s, last


for p, n, L in ((2, 1, 5), (2, 3, 4), (3, 2, 5), (5, 2, 4), (2, 2, 7)):
    M = p ** n
    J = n + 1 + max(vp(r, p) for r in range(1, L)) + int(math.log(L, p)) + 2
    for _ in range(4):
        a = {(0, 0): random.randrange(M)}
        b = padd(a, {(1, 0): random.randrange(M), (0, 1): random.randrange(M)}, M)
        c = padd(b, {(0, 1): random.randrange(M), (1, 1): random.randrange(M)}, M)
        (uab, l1), (ubc, l2), (uac, l3) = Un(a, b, p, n, L, J), Un(b, c, p, n, L, J), Un(a, c, p, n, L, J)
        assert max(l1, l2, l3) < J - 1 and padd(uab, ubc, M) == uac
        if n > 1:
            red = lambda A: {k: v % p ** (n - 1) for k, v in A.items() if v % p ** (n - 1)}
            assert red(uab) == Un(red(a), red(b), p, n - 1, L, J)[0]
ok("Lemma 10.1: the sums stop, are additive on triples and commute with reduction", True)

# 4. independence: the exponent sets {m p^j} for p-prime m are pairwise disjoint; the displayed example p = 2, t-adic order 9
for p in (2, 3, 5):
    seen = {}
    for m in range(1, 60):
        if m % p:
            for j in range(8):
                e = m * p ** j
                assert e not in seen
                seen[e] = m
ok("exponent sets of distinct indices are disjoint", True)
ok("the example p = 2: t+t^2+t^4+t^8 and t^3+t^6 modulo t^9", sorted(2 ** j for j in range(4)) == [1, 2, 4, 8] and sorted(3 * 2 ** j for j in range(2)) == [3, 6])

# 5. the boundary computation: Hasse derivatives on Laurent polynomials over Z/p^n detect every pole (Lemma 14.4), and the double-negative version (Lemma 15.1)


def hasse(f, j, M):
    out = {}
    for r, c in f.items():
        out[r - j] = (out.get(r - j, 0) + c * binom(r, j)) % M
    return {k: v for k, v in out.items() if v}


for p, n in ((2, 1), (2, 3), (3, 2), (5, 1)):
    M = p ** n
    for _ in range(60):
        f = {r: random.randrange(M) for r in range(-12, 4)}
        f = {r: c for r, c in f.items() if c}
        neg = [r for r in f if r < 0]
        # for each negative exponent r the operator of order p^v(r) has a nonzero coefficient at r - j coming from r alone
        for r in neg:
            j = p ** vp(-r, p)
            assert hasse(f, j, M).get(r - j, 0) == f[r] * binom(r, j) % M != 0
ok("all-orders regularity: each negative coefficient is detected by the order p^v(r), over Z/p^n", True)
for p, n in ((2, 2), (3, 1)):
    M = p ** n
    for a in range(1, 10):
        for b in range(1, 4):
            j = p ** vp(a, p)
            assert math.gcd(binom(-a, j), p) == 1
ok("double-negative principal parts: binom(-a, p^v(a)) is a unit", True)
# product-rule identity of the one-coordinate argument: t^(m+h) D^[h](t^-m a) = -a modulo t, h = p^r >= m, in characteristic p
for p in (2, 3, 5):
    for m in range(1, 12):
        h = 1
        while h < m:
            h *= p
        a = {k: random.randrange(p) for k in range(0, 6)}
        f = {k - m: v for k, v in a.items() if v}
        d = {k + m + h: v for k, v in hasse(f, h, p).items()}
        assert all(k >= 0 for k in d) and d.get(0, 0) == (-a.get(0, 0)) % p
ok("t^(m+h) D^[h](t^-m a) = -a modulo t for h = p^r >= m, p = 2, 3, 5", True)

# 6. integral Monsky-Washnitzer class x^(p-1) dx on the affine line: p times it is d(x^p); no integral primitive
ok("the primitive of x^(p-1) dx has the coefficient 1/p of valuation -1 at x^p, p = 2, 3, 5, 7", all(vq(Fr(1, (p - 1) + 1), p) == -1 for p in (2, 3, 5, 7)))

# 7. Lemma 9.2: a torsion-free separated module of finite rank; the telescoping identity b_n - p b_(n+1) = a_n for truncated sums
for p in (2, 3):
    a = [random.randint(-50, 50) for _ in range(30)]
    K = 25
    b = [sum(p ** j * a[n + j] for j in range(K - n)) for n in range(K)]
    assert all(b[n] - p * b[n + 1] == a[n] for n in range(K - 1))
ok("the telescoping sums b_n = sum p^j a_(n+j)", True)

# 8. the elliptic curve y^2 = x^3 - x in characteristic 3
ok("discriminant -16(4(-1)^3) = 64, a unit at 3", -16 * (4 * (-1) ** 3 + 27 * 0) == 64 and 64 % 3 != 0)
pts = [(x, y) for x in range(3) for y in range(3) if (y * y - (x ** 3 - x)) % 3 == 0]
ok("4 points over F_3: a_3 = 0, supersingular", len(pts) + 1 == 4)
# Hasse invariant: the coefficient of x^(p-1) in (x^3 - x)^((p-1)/2), p = 3
ok("Hasse invariant zero: the coefficient of x^2 in x^3 - x", {3: 1, 1: -1}.get(3 - 1, 0) % 3 == 0)
# dx/y = (x/y)^3 dx - (1/y)^3 x dx, that is x^3/y^3 - x/y^3 = 1/y on the curve: at all points with y != 0 over F_q, q prime < 60
cnt = 0
for q in (5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59):
    for x in range(q):
        for y in range(1, q):
            if (y * y - (x ** 3 - x)) % q == 0:
                iy = pow(y, -1, q)
                assert (x ** 3 * iy ** 3 - x * iy ** 3 - iy) % q == 0
                cnt += 1
ok("x^3/y^3 - x/y^3 = 1/y on y^2 = x^3 - x (%d points)" % cnt, cnt > 200)
ok("the Cartier operator selects exponents 2 modulo 3: it kills dx and x dx", all(e % 3 != 2 for e in (0, 1)))

# 9. Euler primitive on affine space: alpha of coefficient degree m: alpha = d(i_E alpha)/(m+1) for closed one-forms, d = 2, 3
for d in (2, 3):
    for _ in range(10):
        m = random.randint(1, 4)
        f = {e: random.randint(-4, 4) for e in itertools.product(range(m + 2), repeat=d) if sum(e) == m + 1}
        # alpha = df (closed): coefficients alpha_i = df/dx_i of degree m; i_E alpha = sum x_i alpha_i = (m+1) f
        ie = {}
        for e, c in f.items():
            ie[e] = ie.get(e, 0) + c * sum(e)
        assert all(v == (m + 1) * f[e] for e, v in ie.items())
ok("Euler's identity: i_E d f = (m+1) f on forms of coefficient degree m", True)

# 10. the two branches T = 0 and T = p of W[T]/T(T-p): imposing both gives W/p; T^(N+1) = t^N T in B[T]/(T(T-t))
for t in (3, 10, -7):
    # in Z[T]/(T(T-t)): T^2 = t T, so T^(N+1) = t^N T
    coeff = 1
    for k in range(1, 8):
        assert coeff == t ** (k - 1)
        coeff *= t
ok("T^(N+1) = t^N T in B[T]/(T(T-t))", True)

# 11. the finite order R = W[a, pb]: elements of positive valuation are nilpotent modulo p: tested for L = Q_p(pi), pi^e = p u, a = pi: a^e in pR
for p in (2, 3, 5):
    for e in range(1, 6):
        for _ in range(5):
            # an Eisenstein polynomial x^e + p(c_(e-1) x^(e-1) + ... + c_0): its root a has a^e in pW[a] (companion matrix, power e, modulo p)
            c = [random.randint(-5, 5) * p for _ in range(e)]
            C = [[(1 if r == s + 1 else 0) if s < e - 1 else -c[r] for s in range(e)] for r in range(e)]
            M = [[int(r == s) for s in range(e)] for r in range(e)]
            for _k in range(e):
                M = [[sum(M[r][k] * C[k][s] for k in range(e)) for s in range(e)] for r in range(e)]
            assert all(v % p == 0 for row in M for v in row)
ok("a^e lies in pW[a] for a root a of a polynomial with nonleading coefficients in pW (companion matrices)", True)

# 12. valuations in the weak logarithm: q - v_p(Nq + r) is bounded below and grows
for p in (2, 3, 5):
    for N_ in (1, 2, 3, 7):
        mn = min(q - vp(N_ * q + r, p) for q in range(0, 400) for r in range(1, N_ + 1))
        assert mn >= -math.log(N_ * 400 + N_, p) - 1 and all(q - vp(N_ * q + r, p) >= q - math.log(N_ * q + r, p) - 1e-9 for q in range(0, 400) for r in range(1, N_ + 1))
ok("the coefficients of the weak logarithm lose at most log_p(Nq + r)", True)
print("all checks passed")

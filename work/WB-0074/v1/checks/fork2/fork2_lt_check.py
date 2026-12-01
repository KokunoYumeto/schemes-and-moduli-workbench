"""Independent check of the relative position of the two Lubin-Tate lattices (VOL_III_B_CRYSTALS paper 03, Theorem C and
Propositions on the component): Claude Opus 5.5 at effort max (fork 2, session 78d702d1), 30 November 2026. Written from the printed
statements, with none of the run's code. Smith exponents of multiplication by g = prod_j (1 - b^{p^(i+(j-1)f)}/t) on
B = V[t]/E(t) over V = Z_p[b]/E(b), E a random Eisenstein polynomial, in arithmetic modulo p^N."""
import random

N = 60


class Ring:
    def __init__(self, p, E):          # E = [a_0, ..., a_{e-1}] with b^e = -(a_0 + ... + a_{e-1} b^{e-1})
        self.p, self.E, self.e, self.M = p, E, len(E), p ** N

    def red(self, c):
        c = list(c)
        e, M = self.e, self.M
        for k in range(len(c) - 1, e - 1, -1):
            x = c[k] % M
            if x:
                for j in range(e):
                    c[k - e + j] -= x * self.E[j]
            c[k] = 0
        return [x % M for x in c[:e]] + [0] * max(0, e - len(c))

    def mul(self, x, y):
        r = [0] * (2 * self.e - 1)
        for i, u in enumerate(x):
            if u:
                for j, v in enumerate(y):
                    if v:
                        r[i + j] += u * v
        return self.red(r)

    def add(self, x, y):
        return [(u + v) % self.M for u, v in zip(x, y)]

    def sub(self, x, y):
        return [(u - v) % self.M for u, v in zip(x, y)]

    def const(self, n):
        return [n % self.M] + [0] * (self.e - 1)

    def vp(self, n):
        if n % self.M == 0:
            return N
        k = 0
        while n % self.p == 0:
            n //= self.p
            k += 1
        return k

    def v(self, x):
        return min(self.e * self.vp(u) + i for i, u in enumerate(x))

    def power_b(self, n):
        c = [0] * (n + 1)
        c[n] = 1
        return self.red(c) if n >= self.e else (c + [0] * self.e)[: self.e]

    def div_b(self, x, k):             # x / b^k for v(x) >= k
        for _ in range(k):
            # x = b y: multiply by b^{e-1} + a_{e-1} b^{e-2} + ... + a_1 = -a_0/b, then divide by -a_0
            m = [self.E[j + 1] for j in range(self.e - 1)] + [1]
            z = self.mul(x, m)
            a0 = self.E[0]
            s = self.vp(a0)
            assert s == 1
            w = pow((a0 // self.p) % self.M, -1, self.M)
            assert all(u % self.p == 0 for u in z), "division"
            x = [(-(u // self.p) * w) % self.M for u in z]
        return x

    def inv_unit(self, u):
        assert u[0] % self.p
        x = self.const(pow(u[0], -1, self.p))
        two = self.const(2)
        n = 1
        while n < 2 * N * self.e:
            x = self.mul(x, self.sub(two, self.mul(u, x)))
            n *= 2
        return x

    def div(self, x, y):
        k = self.v(y)
        return self.mul(self.div_b(x, k), self.inv_unit(self.div_b(y, k)))


def smith(R, A):
    n = len(A)
    A = [row[:] for row in A]
    out = []
    rows, cols = list(range(n)), list(range(n))
    while rows:
        best = min(((R.v(A[r][c]), r, c) for r in rows for c in cols), key=lambda t: t[0])
        v, r, c = best
        out.append(v)
        for r2 in rows:
            if r2 != r:
                if any(A[r2][c]):
                    m = R.div(A[r2][c], A[r][c])
                    for c2 in cols:
                        A[r2][c2] = R.sub(A[r2][c2], R.mul(m, A[r][c2]))
        rows.remove(r)
        cols.remove(c)
    return sorted(out)


def poly_mul(R, x, y):                 # in B = V[t]/E(t)
    e = R.e
    r = [R.const(0) for _ in range(2 * e - 1)]
    for i, u in enumerate(x):
        if any(u):
            for j, v in enumerate(y):
                if any(v):
                    r[i + j] = R.add(r[i + j], R.mul(u, v))
    for k in range(2 * e - 2, e - 1, -1):
        top = r[k]
        if any(top):
            for j in range(e):
                r[k - e + j] = R.sub(r[k - e + j], [(t * R.E[j]) % R.M for t in top])
    return r[:e]


def test(p, f, e, i, rng, extra=2, pure=False):
    while True:
        u0 = 1 if pure else rng.choice([x for x in range(1, p * p) if x % p])
        E = [p * u0] + [0 if pure else p * rng.randrange(0, p) for _ in range(e - 1)]
        R = Ring(p, E)
        break
    # t^{-1} = -(t^{e-1} + a_{e-1} t^{e-2} + ... + a_1)/a_0 : keep p t^{-1}
    w = pow((E[0] // p) % R.M, -1, R.M)
    ptinv = [R.const(-w * E[j + 1]) for j in range(e - 1)] + [R.const(-w)]
    # factors (1 - c/t) = (p - c p t^{-1})/p ; each carries a denominator p, counted in den
    js, j, more = [], 1, 0
    while True:
        n = p ** (i + (j - 1) * f)
        if n >= e:
            more += 1
            if more > extra:
                break
        js.append(n)
        j += 1
    one = [R.const(1)] + [R.const(0)] * (e - 1)
    g, den = one, 0
    for n in js:
        c = R.power_b(n)
        fac = [R.sub(R.const(p if k == 0 else 0), R.mul(c, ptinv[k])) for k in range(e)]
        g = poly_mul(R, g, fac)
        den += 1
    # matrix of multiplication by p^den g on 1, t, ..., t^{e-1}
    t = [R.const(0)] * e
    t = [R.const(1 if k == 1 else 0) for k in range(e)] if e > 1 else [R.const(-E[0])]
    cols, x = [], g
    for k in range(e):
        cols.append(x)
        x = poly_mul(R, x, t)
    A = [[cols[c][r] for c in range(e)] for r in range(e)]
    got = sorted(s - den * e for s in smith(R, A))
    S, pred = 0, []
    for j in range(1, 40):
        bj = p ** (i + (j - 1) * f)
        d = e - S - j * bj
        if d > 0:
            pred += [d, -d]
        S += bj
        if bj > 10 * e:
            break
    pred = sorted(pred + [0] * (e - len(pred)))
    return got == pred, got, pred, E


if __name__ == "__main__":
    rng = random.Random(20261130)
    n = 0
    for p, es in ((2, list(range(1, 15))), (3, list(range(1, 14))), (5, list(range(1, 9))), (7, [8, 9])):
        for e in es:
            for f in (1, 2, 3):
                for i in range(1, f + 1):
                    if p ** i > 40 and f > 1:
                        continue
                    ok, got, pred, E = test(p, f, e, i, rng)
                    n += 1
                    assert ok, (p, f, e, i, E, got, pred)
    print("random Eisenstein equations:", n, "cases agree")
    print("p=2 f=1 e=11:", test(2, 1, 11, 1, rng, pure=True)[1])

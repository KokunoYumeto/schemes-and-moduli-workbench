# independent check (Claude Opus 5.5 at effort max, fork 2, 30 Nov 2026): divided-power axioms of the nine-dimensional detector,
# random elements, p = 2,3,5,7,11; own multiplication by monomial dictionary; all indices up to 4p.
import random, math
random.seed(20261130)
BAS = [(0,0,0,0),(1,0,0,0),(0,1,0,0),(2,0,0,0),(1,1,0,0),(0,2,0,0),(0,0,1,0),(0,0,0,1),(0,0,1,1)]
S = set(BAS)
def mul(a, b, p):
    r = {}
    for m, c in a.items():
        for n, d in b.items():
            k = tuple(i + j for i, j in zip(m, n))
            if k in S:
                r[k] = (r.get(k, 0) + c * d) % p
    return {k: v for k, v in r.items() if v}
def add(a, b, p):
    r = dict(a)
    for k, v in b.items():
        r[k] = (r.get(k, 0) + v) % p
    return {k: v for k, v in r.items() if v}
def sc(c, a, p):
    return {k: c * v % p for k, v in a.items() if c * v % p}
def pw(a, n, p):
    r = {(0,0,0,0): 1}
    for _ in range(n):
        r = mul(r, a, p)
    return r
X2, XY, Y2, U, V, UV = BAS[3:]
def gam(z, n, p):
    if n == 0:
        return {(0,0,0,0): 1}
    if n == 1:
        return dict(z)
    al, be, ch, de, ep, ze = [z.get(k, 0) for k in (X2, XY, Y2, U, V, UV)]
    g = {}
    def put(k, v):
        g[k] = (g.get(k, 0) + v) % p
    if n == 2: put(UV, de * ep)
    if n == p: put(U, pow(al, p, p)); put(V, pow(ch, p, p))
    if n == p + 1: put(UV, pow(al, p, p) * ep + pow(ch, p, p) * de)
    if n == 2 * p: put(UV, pow(al, p, p) * pow(ch, p, p))
    return {k: v for k, v in g.items() if v}
def relt(p, ideal):
    r = {k: random.randrange(p) for k in (BAS[3:] if ideal else BAS)}
    return {k: v for k, v in r.items() if v}
for p in (2, 3, 5, 7, 11):
    for t in range(150):
        z, w, r = relt(p, 1), relt(p, 1), relt(p, 0)
        for n in range(0, 4 * p + 1):
            s = {}
            for i in range(n + 1):
                s = add(s, mul(gam(z, i, p), gam(w, n - i, p), p), p)
            assert s == gam(add(z, w, p), n, p), (p, n, "sum")
            assert gam(mul(r, z, p), n, p) == mul(pw(r, n, p), gam(z, n, p), p), (p, n, "scalar")
        for m in range(0, 2 * p + 3):
            for n in range(0, 2 * p + 3):
                assert mul(gam(z, m, p), gam(z, n, p), p) == sc(math.comb(m + n, m) % p, gam(z, m + n, p), p), (p, m, n, "prod")
                if n >= 1:
                    c = math.factorial(m * n) // (math.factorial(m) * math.factorial(n) ** m)
                    assert gam(gam(z, n, p), m, p) == sc(c % p, gam(z, m * n, p), p), (p, m, n, "comp")
    x2, xy, y2 = {X2: 1}, {XY: 1}, {Y2: 1}
    tau = add(mul(gam(x2, p, p), gam(y2, p, p), p), sc(p - 1, mul(gam(xy, p, p), gam(xy, p, p), p), p), p)
    print(p, "all axioms on 150 random triples; tau ->", tau)
# the formula printed in Stacks Tag 07LJ at p = 2 (no mixed term)
print("Tag 07LJ at p=2: delta_2(u+v) printed =", {}, "; required delta_2(u)+uv+delta_2(v) = uv")

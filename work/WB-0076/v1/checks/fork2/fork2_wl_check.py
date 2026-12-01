"""Arithmetic of "Counterexamples to integral weak Lefschetz in Grothendieck's Cristaux, after Raynaud and Mukai" (III.B paper VI):
Claude Opus 5.5 at effort max (fork 2, session 78d702d1), 30 November 2026. Own program, written from the printed formulas, none of the
run's code."""


def dim(gens, n):                     # functions on the affine curve with pole order <= n at infinity
    ok = [False] * (n + 1)
    ok[0] = True
    for i in range(1, n + 1):
        ok[i] = any(i >= g and ok[i - g] for g in gens)
    return sum(ok)


ceil = lambda a, b: -(-a // b)

# 1. the surface (characteristic two)
hN = lambda b: dim((2, 15), 2 * b)
assert (hN(1), hN(3)) == (2, 4) and hN(1) + hN(3) == 6
assert sum(sum(hN(b + 3 * h) for h in range(a + 1)) for a, b in ((6, 9), (5, 11), (4, 13))) == 556
# one-forms: 7 + 2 from the untwisted part, 8i + 1 from the residues on G, 556 branch components
assert (7 + 2) + (8 + 1) + (16 + 1) == 35 and 35 + 556 == 591
m = 591 * 9 ** 556 + 2
assert 1 * (m - 1) - 591 * 9 ** 556 == 1
# B_p of (4.3) at p = 2 and r = h^0(S, L^q)
for p in (2, 3, 5, 7, 11):
    h = 8 if p == 2 else p * p - 2
    m0, d0, l = h * p - 1, (p - 1) * h - 2, p + 1
    n, g = d0 // l, (p - 1) * (m0 - 1) // 2
    Bp = g + p + 2 + p ** 3 * (p + 1) * n // 2
    assert Bp == g + 2 + sum(p * p * i * n + 1 for i in range(1, p + 1))
    q = l * l
    r = 0
    for i in range(p + 1):
        a = p * l - i
        r += (a + 1) * ((q + p * i) * n + 1 - g) + l * n * a * (a + 1) // 2
        assert all((q + p * i + l * j) * n > 2 * g - 2 for j in range(a + 1))
        assert sum((q + p * i + l * j) * n + 1 - g for j in range(a + 1)) == (a + 1) * ((q + p * i) * n + 1 - g) + l * n * a * (a + 1) // 2
    if p == 2:
        assert Bp == 35 and r == 556
    # m_i(r): the twisted one-forms vanish for r >= p + 1
    mi = lambda i, s: ceil(p * (s + i), p + 1)
    for s in range(p + 1, 6 * p):
        for i in range(p + 1):
            deg = p - mi(i, s)                     # fibre degree of the left graded piece
            assert deg < 0 or (deg == 0 and i == 0 and s == p + 1 and p * i - s < 0)
    # negative cohomology for r >= p^2 - p: exponents are negative
    for s in range(max(1, p * p - p), p * p + 20):
        assert all(p * i - s - (p + 1) < 0 for i in range(p + 1))
    # the two conditions of the product criterion hold for d >= 2 and 2d >= p + 1, once H^1(L^-r) = 0 for r >= 2
    d0_ = max(2, ceil(p + 1, 2))
    assert 2 * d0_ >= p + 1 and (p not in (2, 3) or d0_ == 2)

# 2. the threefold
g = (843 - 1) // 2
assert g == 421 and 2 * g - 2 == 840 and 2 * 210 == 420 and 21 * 10 == 210
hN0 = lambda b: dim((2, 843), 2 * b)
assert all(hN0(b) == b + 1 for b in range(106))
eig = lambda a, q: [(a - 2 * i) // q for i in range(q)]           # fibre degrees of the eigensheaves of O(aE)
assert [i for i, e in enumerate(eig(2, 21)) if e >= 0] == [0, 1]
hB = hN0(1) + hN0(21)
assert hB == 24
idx = [i for i, e in enumerate(eig(10, 21)) if e >= 0]
assert idx == [0, 1, 2, 3, 4, 5]
hB5 = sum(hN0(5 + 20 * i) for i in idx)
assert hB5 == 336
assert [i for i, e in enumerate(eig(2, 5)) if e >= 0] == [0, 1]       # g_*L = B + B^5
assert 2 * 10 == 20 and 2 * (2 * 5) == 20 and (21 - 1, 10) == (20, 10) and (5 - 1, 2) == (4, 2)
assert 2 * 445 == 5 * 178 and 2 * 441 == 21 * 42


def h1(r):
    """H^1(R, L^-r): index j, symmetric degree m_j - 2, exponent e_j; returns the list of contributing (degree, exponent)"""
    out = []
    for j in range(5):
        mj, e = ceil(2 * (r + j), 5), 4 * j - r - 10
        if mj >= 2:
            out.append((mj - 2, e))
    return out


def value(s, e):                              # H^0(S, (Sym^s V)^dual B^e) by the printed arguments
    if s == 0:
        return {0: 1, 1: hB, 5: hB5}.get(e, 0 if e < 0 else None)
    if s == 1:
        return 0 if e < 10 else None          # (5.2): no sections of V^dual B^e for e < 10 (negative e by the filtration)
    if s == 2:
        return 0 if e < 10 else None          # (5.4): V^dual B^e + B^(e-20)
    return 0 if e < 0 else None


tab = {}
for r in range(1, 40):
    v = [value(*t) for t in h1(r)]
    assert None not in v, (r, h1(r))
    tab[r] = sum(v)
assert tab[1] == 360 and tab[2] == 1 and all(tab[r] == 0 for r in range(3, 40))
assert tab[1] + 843 * tab[2] == 1203 and tab[2] + 843 * tab[3] == 1
assert 1203 - 2 * g == 361 and 2 * g == 842

# 3. negative one-forms on R: the left piece O(2 - m_j) B^(4j - r)
for r in range(2, 30):
    pieces = [(2 - ceil(2 * (r + j), 5), 4 * j - r) for j in range(5)]
    pos = [(a, e) for a, e in pieces if a >= 0]
    L = [(a, e) for a, e in ((e_, 4 * i + (4 - r)) for i, e_ in enumerate(eig(2 * (4 - r), 5))) if a >= 0] if r <= 4 else []
    if r == 2:
        assert pos == [(1, -2), (0, 2), (0, 6), (0, 10)] and L == [(0, 2), (0, 6), (0, 10)]
    elif r == 3:
        assert [e for a, e in pos if e >= 0] == [1, 5] == [e for a, e in L]
    elif r == 4:
        assert [e for a, e in pos if e >= 0] == [0] == [e for a, e in L]
    else:
        assert all(e < 0 for a, e in pos)
# 4. the differential of the base coordinate: 20 div(f1) + 4 div(f2) + 2 D2 = 4 D0 in the basis (Pinf, G1', G2', E1, E2)
N0 = {"P": 2}
def add(*ts):
    out = {}
    for c, t in ts:
        for k, v in t.items():
            out[k] = out.get(k, 0) + c * v
    return {k: v for k, v in out.items() if v}
B = add((2, {"E1": 1}), (1, N0))
f1 = add((1, {"G1": 1}), (-2, {"E1": 1}), (20, N0))
f2 = add((1, {"G2": 1}), (-2, {"E2": 1}), (4, B))
D2 = add((2, add((2, {"E2": 1}), (1, B))))
D0 = {"P": 210, "G1": 5, "G2": 1}
assert add((20, f1), (4, f2), (2, D2)) == add((4, D0))
print("all assertions hold; H^1(R, L^-r) =", [tab[r] for r in range(1, 6)])

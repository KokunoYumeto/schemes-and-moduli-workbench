"""Independent check of A7's eight bivector coefficients (CRISTAUX_FINISH cp23, monodromy/bivector_full.tex), by fork 1.5,
Claude Opus 5.5 at effort max, 30 Nov 2026: Psi = M B M + x2 C^t + C x2^t over GF(2), coefficients of the listed monomials."""
import itertools
import sys

from sympy import Poly, symbols, expand

sys.stdout.reconfigure(encoding="utf-8")
X = symbols("x0:9")
pa, pb, pc, pd = symbols("a b c d")
L = ["a", "b", "c", "d"]
DIRS = {"a": (1, 0), "b": (0, 1), "c": (1, 1), "d": (1, 2)}
PAR = {"a": pa, "b": pb, "c": pc, "d": pd}
w = {i: symbols("w_" + i) for i in L}
t = {i: symbols("t_" + i) for i in L}
eta = {i: symbols("eta_" + i) for i in L}
u = {(i, j): symbols("u_" + i + j) for i in L for j in L if i != j}
pts = [(i, j) for i in range(3) for j in range(3)]          # index 3i+j
idx = {p: 3 * p[0] + p[1] for p in pts}


def add(p, q):
    return ((p[0] + q[0]) % 3, (p[1] + q[1]) % 3)


def neg(p):
    return ((-p[0]) % 3, (-p[1]) % 3)


def direction(v):
    for k, dv in DIRS.items():
        if v == dv or v == neg(dv):
            return k
    return None


def xv(p):
    return X[idx[p]]


def param(v):
    return 1 if v == (0, 0) else PAR[direction(v)]


def Q(j, m):
    if j == "0":
        return xv(m) ** 2
    dv = DIRS[j]
    return xv(add(m, dv)) * xv(add(m, neg(dv)))


M = [[param(add(r, neg(s))) * xv(neg(add(r, s))) for s in pts] for r in pts]
B = [[0] * 9 for _ in range(9)]
for r in pts:
    for s in pts:
        if r == s:
            continue
        i = direction(add(r, neg(s)))
        m = neg(add(r, s))
        val = w[i] * Q("0", m) + t[i] * Q(i, m) + sum(u[(i, j)] * Q(j, m) for j in L if j != i)
        B[idx[r]][idx[s]] = val
C = [sum(eta[i] * Q(i, r) for i in L) for r in pts]
x2 = [X[k] ** 2 for k in range(9)]


def psi(r, s):
    e = sum(M[r][k] * B[k][l] * M[l][s] for k in range(9) for l in range(9))
    e += x2[r] * C[s] + C[r] * x2[s]
    return expand(e)


def coeff(entry, mono):
    r, s = entry
    P = Poly(psi(r, s), *X)
    c = P.coeff_monomial(mono)
    return Poly(c, *(list(PAR.values()) + list(w.values()) + list(t.values()) + list(eta.values()) + list(u.values())),
                modulus=2).as_expr() if c != 0 else 0


x0, x1, x2_, x3, x4, x5, x6, x7, x8 = X
CHECKS = [((0, 3), x0 * x3 * x6 ** 2, "w_a+a^2 t_a"),
          ((0, 3), x3 ** 3 * x6, "a^2 w_a + a t_a + eta_a"),
          ((0, 3), x0 * x3 * x7 * x8, "u_ab + d^2 u_ca + c^2 u_da"),
          ((0, 4), x1 * x3 * x8 ** 2, "b^2 w_a + a^2 w_b + c^2 u_cd"),
          ((0, 1), x2_ * x7 ** 3, "ab w_a + ad u_bc + bd w_d"),
          ((0, 3), x2_ * x4 * x7 * x8, "c^2 (t_b + t_d) + b^2 u_cb + d^2 u_cd")]
for entry, mono, claimed in CHECKS:
    print(entry, mono, "->", coeff(entry, mono), "   | paper:", claimed)
# the two further coefficients at t_i = 1, u = 0, w_i = a_i^2, eta_i = a_i^4 + a_i
sub = {**{t[i]: 1 for i in L}, **{w[i]: PAR[i] ** 2 for i in L}, **{eta[i]: PAR[i] ** 4 + PAR[i] for i in L},
       **{v: 0 for v in u.values()}}
for mono, claimed in ((x3 ** 2 * x5 * x7, "b^3 d + c^3 d + d^4 + d"), (x2_ * x5 * x7 ** 2, "a^2 b^2 + c d")):
    c = Poly(psi(0, 3), *X).coeff_monomial(mono)
    c = expand(c.subs(sub))
    print((0, 3), mono, "->", Poly(c, pa, pb, pc, pd, modulus=2).as_expr() if c != 0 else 0, "   | paper:", claimed)

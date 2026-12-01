"""Arithmetic of "Very ample counterexamples to Kodaira vanishing on surfaces, after Raynaud" (III.C paper II): Claude Opus 5.5 at
effort max (fork 2, session 78d702d1), 30 November 2026. Own program, written from the printed formulas, none of the run's code."""
from math import comb


def semigroup_dim(gens, n):                     # dimension of L(n infinity) when the affine ring is k[semigroup functions]
    ok = [False] * (n + 1)
    ok[0] = True
    for i in range(1, n + 1):
        ok[i] = any(i >= g and ok[i - g] for g in gens)
    return sum(ok)


# characteristic two: y^2 + y = x^15, poles 2 and 15 at infinity, N = O(2 infinity)
hN = lambda b: semigroup_dim((2, 15), 2 * b)
g = (2 - 1) * (15 - 1) // 2
assert g == 7 and 2 * g - 2 == 12
assert hN(1) == 2 and hN(3) == 4
assert hN(1) + hN(3) == 6                                             # h^0(Q)
assert g + hN(1) == 9                                                 # h^1(O_S)
h0 = [sum(hN(b + 3 * h) for h in range(a + 1)) for a, b in ((6, 9), (5, 11), (4, 13))]
assert h0 == [210, 186, 160] and sum(h0) == 556
for a, b in ((6, 9), (5, 11), (4, 13)):                               # Riemann-Roch agrees with the semigroup
    assert all(hN(b + 3 * h) == 2 * (b + 3 * h) + 1 - g for h in range(a + 1))
assert 6 + 556 == 562 and 9 + 556 == 565

# every characteristic: the curve, the positivity margins, and the exact range of the family for a = p, b = 1
for p in (2, 3, 5, 7, 11, 13, 17, 19, 23):
    h = 8 if p == 2 else p * p - 2
    m0, d0, l = h * p - 1, (p - 1) * h - 2, p + 1
    assert m0 % p and d0 % l == 0
    n = d0 // l
    assert n == (2 if p == 2 else p * (p - 2)) and n % p == 0
    g = (p - 1) * (m0 - 1) // 2
    assert 2 * g - 2 == p * d0
    assert l * l * n >= 2 * g + 1 and (l * l + p) * n >= 2 * g          # the two embedding conditions
    assert l * l * n - (2 * g + 1) == d0 - 3 > 0
    # Proposition (exact nonvanishing range): a < l and b <= l - max(a, ceil(2/d)); here d = 1
    nonzero = lambda a, b, ell, d: a < ell and b <= ell - max(a, -(-2 // d))
    assert nonzero(p, 1, l, 1)
    assert not any(nonzero(p * r, r, l, 1) for r in range(2, 60))
    for ell in [e for e in range(2, l + 1) if l % e == 0]:
        d = l // ell
        for a in range(1, 2 * ell + 2):
            for b in range(1, 2 * ell + 2):
                # summands of the first direct image: index i, symmetric degree n_i, slope excess (ell - i - b) for i >= a, -(i+b) for i < a
                idx = [i for i in range(ell) if i >= a and i * d >= 2 and i <= ell - b] if a < ell else []
                assert bool(idx) == nonzero(a, b, ell, d), (p, ell, a, b)
                if idx:
                    i = ell - b
                    assert i in idx and i * p - b - ell == ell * (i * d - 2)      # the target line is T^(n_i)
    # the two usual inequalities differ from the range only at d = 1, a = 1, b = l - 1
    diff = [(a, b) for a in range(1, l) for b in range(1, l - a + 1) if not nonzero(a, b, l, 1)]
    assert diff == [(1, l - 1)], (p, diff)

# the counterexample to Corollary 4.4 of arXiv:1509.04993v1: p = 5, y^5 - y = x^9
p, l, h = 5, 6, 2
assert h * p - 1 == 9 and (p - 1) * h - 2 == 6 and (p - 1) * (9 - 1) // 2 == 16
KP = (-2, 30 + 6)                                                     # K_P = -2D + 36F
branch = (6, -30)                                                     # D + G = 6D - 30F
KX = (6 * (KP[0] + 5), KP[1] - 25)                                    # psi^*D = 6E, (5/6)(D+G) = 5D - 25F
assert KX == (18, 11)
assert (24 - KX[0], 24 - KX[1]) == (6, 13)                            # 24(E+F) - K_X
assert 5 ** 2 - 1 == 24
# characteristic two: K_S = f^*N^5
assert (-2 + 2, 12 + 6 - 8) == (0, 10)
print("all assertions hold")

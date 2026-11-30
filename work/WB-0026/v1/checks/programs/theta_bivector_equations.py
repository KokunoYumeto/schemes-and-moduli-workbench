#!/usr/bin/env python3
"""Exact characteristic-two equations for theta-invariant bivectors.

The output is a symbolic coefficient certificate, not a classification of
geometric theta constants or a proof that all such bivectors vanish.
Requires python-flint; all arithmetic of the universal equations is exact.
CC0 1.0. GPT-6 Astra Pro, effort not surfaced, /root/block.
"""
from pathlib import Path
from flint import nmod_mpoly_ctx
import hashlib
import json

DEST = Path(__file__).resolve().parents[1] / 'certificates'
POINTS = [(i // 3, i % 3) for i in range(9)]
DIRECTIONS = [(1, 0), (0, 1), (1, 1), (1, 2)]

def ix(v):
    return 3 * (v[0] % 3) + v[1] % 3

def direction(v):
    for d, w in enumerate(DIRECTIONS):
        if ix(v) in (ix(w), ix((-w[0], -w[1]))):
            return d
    raise ValueError(v)

names_x = ['x' + str(i) for i in range(9)]
names_a = ['a' + str(i) for i in range(4)]
names_b = ['b' + str(d) + str(e) for d in range(4) for e in range(5)]
names_c = ['c' + str(i) for i in range(4)]
names = names_x + names_a + names_b + names_c
R = nmod_mpoly_ctx.get(tuple(names), 2)
gens = R.gens()
x, a, b, c = gens[:9], gens[9:13], gens[13:33], gens[33:]
Z = R.constant(0)

M = [[x[i] if i == j else a[direction((u[0]-v[0], u[1]-v[1]))]
      * x[ix((-u[0]-v[0], -u[1]-v[1]))]
      for j, v in enumerate(POINTS)] for i, u in enumerate(POINTS)]

def quadratic_forms(center):
    z = ix(center)
    return [x[z]**2] + [x[ix((center[0]+e[0], center[1]+e[1]))]
             * x[ix((center[0]-e[0], center[1]-e[1]))] for e in DIRECTIONS]

B = [[Z for _ in POINTS] for _ in POINTS]
for i, u in enumerate(POINTS):
    for j, v in enumerate(POINTS):
        if i != j:
            d = direction((u[0]-v[0], u[1]-v[1]))
            B[i][j] = sum((b[5*d+e] * q for e, q in enumerate(
                       quadratic_forms((-u[0]-v[0], -u[1]-v[1])))), Z)
C = [sum((c[e]*q for e, q in enumerate(quadratic_forms(u)[1:])), Z)
     for u in POINTS]

# Translation and symmetry reduce the 36 off-diagonal entries to these four.
representatives = [(0, ix(d)) for d in DIRECTIONS]
equations = []
linear_rows = []
for i, j in representatives:
    value = sum((M[i][u] * B[u][v] * M[v][j]
                 for u in range(9) for v in range(9)), Z)
    value += B[i][j]**2 + x[i]**2*C[j] + C[i]*x[j]**2
    grouped = {}
    for exp, coefficient in value.to_dict().items():
        grouped.setdefault(tuple(map(int, exp[:9])), []).append(
            [list(map(int, exp[9:])), int(coefficient)])
    for xexp, terms in sorted(grouped.items()):
        equations.append({'entry': [i, j], 'x_exponents': list(xexp),
                          'coefficient': sorted(terms)})
        if any(v % 2 for v in xexp):
            row = [[] for _ in range(24)]
            for exp, coefficient in terms:
                assert sum(exp[4:]) == 1
                col = next(t for t, e in enumerate(exp[4:]) if e)
                row[col].append([exp[:4], coefficient])
            linear_rows.append({'entry': [i, j], 'x_exponents': list(xexp),
                                'row': row})

# Exact finite-field specializations are exploratory rank witnesses only.
# GF(16)=F2[z]/(z^4+z+1). Nonzero 24x24 minors witness generic rank, if found.
def mul(u, v):
    w = 0
    while v:
        if v & 1:
            w ^= u
        u <<= 1
        if u & 16:
            u ^= 19
        v >>= 1
    return w

def power(u, n):
    w = 1
    while n:
        if n & 1:
            w = mul(w, u)
        u = mul(u, u)
        n >>= 1
    return w

def evaluate(poly, parameters):
    v = 0
    for exponents, coefficient in poly:
        t = coefficient
        for u, e in zip(parameters, exponents):
            t = mul(t, power(u, e))
        v ^= t
    return v

def matrix_rank(parameters):
    rows = [[evaluate(poly, parameters) for poly in record['row']]
            for record in linear_rows]
    original_rows = list(range(len(rows)))
    pivots = []
    rank = 0
    for col in range(24):
        pivot = next((j for j in range(rank, len(rows)) if rows[j][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        original_rows[rank], original_rows[pivot] = original_rows[pivot], original_rows[rank]
        inv = power(rows[rank][col], 14)
        rows[rank] = [mul(inv, t) for t in rows[rank]]
        for j in range(rank+1, len(rows)):
            factor = rows[j][col]
            if factor:
                rows[j] = [u ^ mul(factor, v) for u, v in zip(rows[j], rows[rank])]
        pivots.append([original_rows[rank], col])
        rank += 1
    return {'parameters_GF16': parameters, 'linear_rank': rank,
            'pivot_rows_and_columns': pivots}

tests = [[0, 0, 0, 0], [2, 3, 4, 5], [2, 3, mul(2, 3), mul(2, 3)],
         [1, 1, 1, 1], [2, 4, 8, 3]]
result = {
    'field': 'F2', 'points': POINTS, 'direction_representatives': DIRECTIONS,
    'coefficient_variable_order': names_a + names_b + names_c,
    'unknown_order_for_linear_rows': names_b + names_c,
    'equation': 'M B M + B^[2] + x^[2] C^t + C (x^[2])^t = 0',
    'B_basis': 'B_ij=sum_e b_(direction(i-j),e) Q_e(-i-j), B_ii=0',
    'Q_basis': 'Q_0(m)=x_m^2; Q_(e+1)(m)=x_(m+d_e)x_(m-d_e)',
    'C_basis': 'C_i=sum_e c_e x_(i+d_e)x_(i-d_e); scalar x^[2] omitted',
    'scope': 'Exact universal coefficient equations; finite-field tests do not assert geometric realization.',
    'representative_entries': representatives, 'equations': equations,
    'odd_exponent_linear_rows': linear_rows,
    'specializations': [matrix_rank(t) for t in tests],
}
DEST.mkdir(exist_ok=True, parents=True)
path = DEST / 'theta_bivector_equations.json'
path.write_text(json.dumps(result, indent=2) + '\n')
print('coefficient equations:', len(equations), 'linear odd-exponent rows:', len(linear_rows))
for test in result['specializations']:
    print(test['parameters_GF16'], 'rank', test['linear_rank'])
print('sha256:', hashlib.sha256(path.read_bytes()).hexdigest())

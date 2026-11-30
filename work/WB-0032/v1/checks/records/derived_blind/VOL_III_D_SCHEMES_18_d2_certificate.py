#!/usr/bin/env python3
"""Independent exact certificate for Paper XVIII, statement-only example D.

Authored in this reconstruction.  No prior certificate or output was read.
The mathematical all-degree argument is separate from this finite check.
"""
from itertools import permutations, product
from math import gcd
from functools import reduce
from hashlib import sha256
import json
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

vertices = ["v0", "v1", "v2"]
edges = ["e01", "e02", "e12"]
tops = ["t+", "t-"]
objects = vertices + edges + tops
support = {v: {int(v[1])} for v in vertices}
support.update({e: {int(e[1]), int(e[2])} for e in edges})
support.update({t: {0, 1, 2} for t in tops})

def greater(x, y):
    return len(support[x]) > len(support[y]) and support[y] < support[x]

chains = [[(x,) for x in objects]]
for degree in (1, 2, 3):
    chains.append([c + (y,) for c in chains[-1] for y in objects if greater(c[-1], y)])

def boundary(degree):
    rows = {c: j for j, c in enumerate(chains[degree - 1])}
    answer = sp.zeros(len(rows), len(chains[degree]))
    for j, chain in enumerate(chains[degree]):
        for k in range(degree + 1):
            answer[rows[chain[:k] + chain[k + 1:]], j] += (-1) ** k
    return answer

b1, b2 = boundary(1), boundary(2)
assert b1 * b2 == sp.zeros(8, 12)

def permutation_sign(p):
    return (-1) ** sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))

z = sp.zeros(len(chains[2]), 1)
positions = {c: i for i, c in enumerate(chains[2])}
for top, orientation in (("t+", 1), ("t-", -1)):
    for p in permutations((0, 1, 2)):
        edge = "e" + "".join(map(str, sorted(p[:2])))
        z[positions[(top, edge, "v" + str(p[0]))]] += orientation * permutation_sign(p)

def smith_invariants(matrix):
    smith = smith_normal_form(matrix, domain=ZZ)
    return [abs(int(smith[i, i])) for i in range(min(smith.shape)) if smith[i, i]]

i1, i2 = smith_invariants(b1), smith_invariants(b2)
assert [len(c) for c in chains] == [8, 18, 12, 0]
assert i1 == [1] * 7
assert i2 == [1] * 11
assert b2 * z == sp.zeros(18, 1)
assert reduce(gcd, (abs(int(x)) for x in z)) == 1
assert b2.rank() == 11 and b1.rank() == 7

payload = {
    "purpose": "Exact integral homology certificate; all-degree proofs are separate",
    "chain_counts": [len(c) for c in chains],
    "smith_nonzero_B1": i1,
    "smith_nonzero_B2": i2,
    "homology": {"H0": "Z", "H1": "0", "H2": "Z", "higher": "0"},
    "primitive_oriented_generator": [
        {"chain": list(c), "coefficient": int(z[j])}
        for j, c in enumerate(chains[2]) if z[j]
    ],
    "boundary_square_zero": True,
    "generator_boundary_zero": True,
    "matrices": {
        "B1": [[int(x) for x in b1.row(i)] for i in range(b1.rows)],
        "B2": [[int(x) for x in b2.row(i)] for i in range(b2.rows)],
    },
}
payload["matrix_sha256"] = sha256(json.dumps(payload["matrices"], sort_keys=True).encode()).hexdigest()
print(json.dumps(payload, indent=2, sort_keys=True))

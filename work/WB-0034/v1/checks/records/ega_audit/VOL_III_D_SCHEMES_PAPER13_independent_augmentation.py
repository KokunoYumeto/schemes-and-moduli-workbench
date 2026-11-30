"""Independent implementation after source exposure, not a blind proof.

Pairs encode F_2[epsilon]/epsilon^2.  Orbit sizes and action kernels give
two independent obstructions to an equivariant bijection of the actions.
This code is original audit material; it does not copy the source script.
"""
from itertools import product, permutations
import json

A = list(product(range(2), repeat=2))
H = list(product(range(2), repeat=2))

def affine(h, x):
    u, v = h
    c, e = x
    return c, (e + u*c + v) % 2

def linear(h, x):
    u, _ = h
    c, e = x
    return c, (e + u*c) % 2

def compose(g, h):
    return tuple((x+y) % 2 for x, y in zip(g, h))

def orbit_partition(action):
    unseen = set(A)
    result = []
    while unseen:
        x = min(unseen)
        orbit = {action(h, x) for h in H}
        result.append(sorted(orbit))
        unseen -= orbit
    return result

def kernel(action):
    return [h for h in H if all(action(h, x) == x for x in A)]

for action in (affine, linear):
    for h in H:
        assert len({action(h, x) for x in A}) == 4
    for g, h, x in product(H, H, A):
        assert action(g, action(h, x)) == action(compose(g, h), x)

equivariant_bijections = []
for ordering in permutations(A):
    f = dict(zip(A, ordering))
    if all(f[affine(h, x)] == linear(h, f[x]) for h, x in product(H, A)):
        equivariant_bijections.append(ordering)

affine_orbits, linear_orbits = orbit_partition(affine), orbit_partition(linear)
assert sorted(map(len, affine_orbits)) == [2, 2]
assert sorted(map(len, linear_orbits)) == [1, 1, 2]
assert kernel(affine) == [(0, 0)]
assert kernel(linear) == [(0, 0), (0, 1)]
assert not equivariant_bijections

print(json.dumps({
    "status": "PASS",
    "coefficient_ring": "F2[epsilon]/(epsilon^2), encoded by coefficient pairs",
    "group": "(u,v) means a=1+u*epsilon, b=v*epsilon",
    "affine_orbits": affine_orbits,
    "linear_orbits": linear_orbits,
    "affine_kernel": kernel(affine),
    "linear_kernel": kernel(linear),
    "bijections_checked": 24,
    "equivariant_bijections": len(equivariant_bijections),
    "scope": "Finite nonreduced-test certificate for the two actions; after source exposure."
}, indent=2))

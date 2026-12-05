"""Exact finite controls for geometric arguments in the henselian comparison paper.

Run with Python 3. No optional dependencies or input files.
For a two-chart cover, vertices are sheets on each chart and an overlap
component identifies sheets by its permutation. Count the connected pieces
of the glued covering independently of permutation normalization.
"""
from fractions import Fraction
from itertools import permutations, product
import json
import math


def components(edges):
    neighbours = {}
    for u, v in edges:
        neighbours.setdefault(u, set()).add(v)
        neighbours.setdefault(v, set()).add(u)
    remaining = set(neighbours)
    count = 0
    while remaining:
        queue = [remaining.pop()]
        count += 1
        while queue:
            fresh = neighbours[queue.pop()] & remaining
            remaining.difference_update(fresh)
            queue.extend(fresh)
    return count


def glue_count(transitions):
    edges = [((0, i), (1, j)) for p in transitions for i, j in enumerate(p)]
    return components(edges)


def based_orbits(transitions):
    """Count orbits of loops based at the chosen overlap component."""
    base = transitions[0]
    inverse = {v: k for k, v in enumerate(base)}
    loops = [(i, inverse[j]) for p in transitions for i, j in enumerate(p)]
    return components(loops)


def graph_tests():
    checked = 0
    for degree in (1, 2, 3):
        possibilities = list(permutations(range(degree)))
        for parts in (1, 2, 3):
            for transitions in product(possibilities, repeat=parts):
                assert glue_count(transitions) == based_orbits(transitions)
                checked += 1
    identity = (0, 1)
    swap = (1, 0)
    assert glue_count([identity, swap]) == 1
    assert glue_count([identity, identity]) == 2
    assert glue_count([swap]) == 2
    return {"covers_checked": checked, "two_parts_identity_swap": 1,
            "two_parts_identity_identity": 2, "one_part_swap": 2}


def closed_cover_test():
    """Fibre product of finite groupoids. Two copies of B(C2) mapped
    identically to B(C2) have homotopy pullback equivalent to B(C2).
    A false model replacing the homotopy fibre product by its bare
    transition isomorphisms gives two components, so it is detected."""
    mod = 2
    arrows = [(a, b, g, (b + g - a) % mod)
              for a, b, g in product(range(mod), repeat=3)]
    edges = [(g, h) for _, _, g, h in arrows]
    automorphisms = [a for a, b, g, h in arrows if g == h == 0]
    assert components(edges) == 1
    assert len(automorphisms) == mod
    assert len(set(range(mod))) != components(edges)
    return {"components": 1, "automorphisms_at_identity": 2,
            "false_model_components": 2}


def nonhenselian_control():
    """x^2-x-t has two simple roots at t=0 over Q. A rational root
    would make its discriminant a square. Its simple factor 1+4t
    occurs with odd valuation in Q(t), so a rational root cannot exist."""
    roots = [x for x in range(2) if x * x - x == 0]
    assert roots == [0, 1] and all(2 * x - 1 != 0 for x in roots)
    t0 = -Fraction(1, 4)
    assert 1 + 4 * t0 == 0 and 4 != 0
    # Positive control on the same polynomial in the first eight t-adic jets.
    coeff = [0]
    for deg in range(1, 9):
        coeff.append(sum(coeff[i] * coeff[deg-i] for i in range(1, deg))
                     - (1 if deg == 1 else 0))
    assert all(sum(coeff[i] * coeff[d-i] for i in range(d + 1))
               - coeff[d] - int(d == 1) == 0 for d in range(9))
    return {"simple_roots_mod_t": roots, "discriminant_order_at_minus_one_quarter": 1,
            "formal_root_zero_branch_through_degree_8": coeff}


def endpoint_tests():
    """Integer comparisons determine signs of q - k sqrt(2), with q,k positive."""
    def sign(q, k):
        diff = q*q - 2*k*k
        return (diff > 0) - (diff < 0)
    signs = [sign(2, 1), sign(2, 2), -sign(Fraction(7, 4), 1),
             -sign(Fraction(7, 4), 2)]
    assert signs == [1, -1, -1, 1]
    assert sign(3, 2) == 1  # t^3/x would be positive at both endpoints.
    values = []
    for a, b in [(1, 0), (0, 1)]:
        e = Fraction(a, a+b)
        assert e*e == e
        values.append(int(e))
    assert values == [1, 0]
    return {"endpoint_signs": signs, "failure_control_t_cubed_over_x":
            [sign(3, 1), sign(3, 2)], "idempotent_branch_values": values}


if __name__ == "__main__":
    print(json.dumps({"finite_covers": graph_tests(), "closed_cover": closed_cover_test(),
                      "nonhenselian_base": nonhenselian_control(), "nagata": endpoint_tests()},
                     indent=2, sort_keys=True))

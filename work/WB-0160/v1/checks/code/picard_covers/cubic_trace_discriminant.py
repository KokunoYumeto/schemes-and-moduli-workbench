#!/usr/bin/env python3
"""Compute the tame-cubic trace discriminant from the multiplication matrix.

This exact standard-library computation supports the source counterexample in
REFEREE_picard_covers.md. The infinite-fibre and formal-normal-form deductions
are mathematical arguments in that report, not assertions proved by enumeration.
"""
from fractions import Fraction as Q
from itertools import permutations
import json


def add(*polys):
    out = {}
    for poly in polys:
        for mon, c in poly.items():
            out[mon] = out.get(mon, Q(0)) + c
    return {mon: c for mon, c in out.items() if c}


def scale(c, poly):
    return {mon: Q(c) * val for mon, val in poly.items() if c * val}


def mul(a, b):
    out = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            mon = tuple(x + y for x, y in zip(ma, mb))
            out[mon] = out.get(mon, Q(0)) + ca * cb
    return {mon: c for mon, c in out.items() if c}


def mmul(a, b):
    return [[add(*(mul(a[i][k], b[k][j]) for k in range(len(b))))
             for j in range(len(b[0]))] for i in range(len(a))]


def det(a):
    out = {}
    for p in permutations(range(len(a))):
        inversions = sum(p[i] > p[j] for i in range(len(p)) for j in range(i+1, len(p)))
        term = {(0, 0, 0): Q((-1) ** inversions)}
        for i, j in enumerate(p):
            term = mul(term, a[i][j])
        out = add(out, term)
    return out


def mod2(poly):
    # All denominators that occur here are odd.
    return {mon: int(c.numerator % 2)
            for mon, c in poly.items() if c.numerator % 2 and c.denominator % 2}


def serial(poly):
    return [{"a0_exponent": mon[0], "a1_exponent": mon[1],
             "t_exponent": mon[2], "coefficient": str(c)}
            for mon, c in sorted(poly.items())]


def main():
    zero = {}
    one = {(0, 0, 0): Q(1)}
    a0 = {(1, 0, 0): Q(1)}
    a1 = {(0, 1, 0): Q(1)}
    t = {(0, 0, 1): Q(1)}
    t_minus_a0 = add(t, scale(-1, a0))
    # Multiplication by s where s^3=-a1*s+(t-a0).
    companion = [[zero, zero, t_minus_a0],
                 [one, zero, scale(-1, a1)],
                 [zero, one, zero]]
    power = [[one if i == j else zero for j in range(3)] for i in range(3)]
    traces = []
    for degree in range(5):
        traces.append(add(*(power[i][i] for i in range(3))))
        power = mmul(power, companion)
    trace_gram = [[traces[i+j] for j in range(3)] for i in range(3)]
    discriminant = det(trace_gram)
    expected = add(scale(-4, mul(mul(a1, a1), a1)),
                   scale(-27, mul(t_minus_a0, t_minus_a0)))
    assert discriminant == expected
    normalized = scale(Q(-1, 27), discriminant)
    assert normalized == add(mul(t_minus_a0, t_minus_a0),
                             scale(Q(4, 27), mul(mul(a1, a1), a1)))
    reduced = mod2(normalized)
    assert reduced == {(0, 0, 2): 1, (2, 0, 0): 1}
    assert all(mon[1] == 0 for mon in reduced)
    linear_t_coefficient = {mon: c for mon, c in normalized.items() if mon[2] == 1}
    assert linear_t_coefficient == {(1, 0, 1): Q(-2)}
    print(json.dumps({
        "scope": "de Jong-Katz Lemmas4.4-4.5: tame degree3 in residue characteristic2",
        "basis": ["1", "s", "s^2"],
        "defining_equation": "s^3+a1*s+a0-t=0",
        "trace_gram_determinant": serial(discriminant),
        "monic_discriminant": serial(normalized),
        "mod2_monic_discriminant": serial(reduced),
        "independent_of_a1_mod2": True,
        "b1_equals_minus2_a0": True,
        "closed_fibre": "k[[a0,a1]]/(a0^2), not finite-dimensional over k",
        "prescribed_lift": "t^2+2*t",
        "forced_parameter": "a0=-1, incompatible with a0 in the maximal ideal",
        "limitations": [
            "The trace determinant is computed exactly from the algebra definition.",
            "Formal normalization and the impossibility over every finite DVR extension are proved in the referee report.",
            "This counterexample concerns the nearest source, not the paper's fixed-local-algebra lifting lemma."
        ],
    }, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

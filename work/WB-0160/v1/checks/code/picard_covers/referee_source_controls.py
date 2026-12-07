#!/usr/bin/env python3
"""Exact countercontrols for two printed Crainic v1 proof formulas.

This verifies the complete special deformation-retract data in a two-term
contractible rational complex, and distinguishes the printed expressions from
their corrected versions. It does not purport to prove the manuscript's
infinite-dimensional perturbation construction.
"""

from fractions import Fraction as F
import json


def mat(rows):
    return tuple(tuple(F(x) for x in row) for row in rows)


def add(a, b):
    return tuple(tuple(x + y for x, y in zip(ra, rb)) for ra, rb in zip(a, b))


def neg(a):
    return tuple(tuple(-x for x in row) for row in a)


def sub(a, b):
    return add(a, neg(b))


def mul(a, b):
    return tuple(tuple(sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
                       for j in range(len(b[0]))) for i in range(len(a)))


def scale(c, a):
    return tuple(tuple(F(c) * x for x in row) for row in a)


def inv2(a):
    det = a[0][0] * a[1][1] - a[0][1] * a[1][0]
    assert det
    return scale(1 / det, mat(((a[1][1], -a[0][1]), (-a[1][0], a[0][0]))))


def serial(a):
    return [[str(x) for x in row] for row in a]


def main():
    eye = mat(((1, 0), (0, 1)))
    zero = mat(((0, 0), (0, 0)))
    b = mat(((0, 0), (1, 0)))
    h = mat(((0, -1), (0, 0)))
    delta = b
    # L=0, M=Q in each of two adjacent degrees; i=p=0.
    assert mul(b, b) == zero
    assert add(eye, add(mul(b, h), mul(h, b))) == zero
    assert mul(h, h) == zero
    b_new = add(b, delta)
    assert mul(b_new, b_new) == zero
    A = mul(inv2(sub(eye, mul(delta, h))), delta)
    assert A == scale(F(1, 2), b)
    assert mul(sub(eye, mul(delta, h)), A) == delta
    assert mul(A, sub(eye, mul(h, delta))) == delta
    assert sub(sub(A, delta), mul(mul(delta, h), A)) == zero
    h_new = add(h, mul(mul(h, A), h))
    assert add(eye, add(mul(b_new, h_new), mul(h_new, b_new))) == zero
    assert mul(h_new, h_new) == zero

    printed_p3 = mul(mul(mul(b, h), A), b)
    corrected_p3 = mul(mul(mul(b, h), A), h)
    assert printed_p3 != corrected_p3
    printed_p4_lhs = mul(A, sub(eye, mul(h, delta)))
    assert printed_p4_lhs != eye
    assert printed_p4_lhs == delta

    # Printed p2's left/right placement multiplies a zero expression. Hence it
    # is not an independent false equality under the perturbation hypotheses.
    zero_factor = sub(sub(A, delta), mul(mul(delta, h), A))
    assert mul(h, zero_factor) == mul(zero_factor, h) == zero

    result = {
        "scope": "Crainic arXiv:math/0403266v1, exact rational 2x2 countercontrols",
        "hypotheses": {
            "b_squared_zero": True,
            "ip_equals_identity_plus_bh_plus_hb_for_L_zero": True,
            "h_squared_zero": True,
            "b_plus_delta_squared_zero": True,
            "identity_minus_delta_h_invertible": True,
        },
        "b": serial(b), "h": serial(h), "delta": serial(delta), "A": serial(A),
        "p3_step4_printed_bhAb": serial(printed_p3),
        "p3_step4_correct_bhAh": serial(corrected_p3),
        "p3_terms_differ": printed_p3 != corrected_p3,
        "p4_printed_A_times_identity_minus_h_delta": serial(printed_p4_lhs),
        "p4_correct_rhs_delta": serial(delta),
        "p4_printed_rhs_identity_is_false": printed_p4_lhs != eye,
        "corrected_special_retract_identity_passes": True,
        "p2_ordering_zero_factor_caveat": "Both placements vanish; no false equality is asserted from this example.",
        "limitation": "A finite exact control, not a proof of the whole manuscript or the perturbation lemma.",
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

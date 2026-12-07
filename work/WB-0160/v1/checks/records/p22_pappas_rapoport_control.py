#!/usr/bin/env python3
"""Check a printed orientation slip in PR arXiv:0811.1170v1, p. 8.

This is an exact finite coefficient control in F_2[u]/(u^8).  It tests a
displayed intermediate equality, not the validity of Proposition 2.2.
"""

import json

PRECISION = 8
MASK = (1 << PRECISION) - 1


def multiply(a, b):
    out = 0
    while b:
        if b & 1:
            out ^= a
        a <<= 1
        b >>= 1
    return out & MASK


def inverse(a):
    assert a & 1
    # a=1+x with x nilpotent; (1+x)^(-1)=sum x^i in characteristic two.
    x = a ^ 1
    term = out = 1
    for _ in range(1, PRECISION):
        term = multiply(term, x)
        out ^= term
    assert multiply(a, out) == 1
    return out


def phi(a):
    # Coefficients in F_2 are fixed, u is sent to u^2.
    return sum(((a >> i) & 1) << (2 * i)
               for i in range((PRECISION + 1) // 2)) & MASK


def coefficients(a):
    return [(a >> i) & 1 for i in range(PRECISION)]


def main():
    p, m, n = 2, 0, 1
    assert (p - 1) * n > 2 * m
    A = 1
    g = 1 | (1 << n)
    H_inverse = multiply(multiply(inverse(g), A), phi(g))
    corrected = H_inverse
    printed = multiply(multiply(g, A), inverse(phi(g)))
    assert H_inverse == g
    assert printed == inverse(g)
    assert printed != H_inverse
    assert ((printed ^ H_inverse) >> 2) & 1
    assert corrected == multiply(H_inverse, A)
    print(json.dumps({
        "source": "Pappas–Rapoport, arXiv:0811.1170v1, printed p.8, proof of Proposition2.2(1), two sentences following the displayed definition of H^{-1}",
        "ring": "F_2[u]/(u^8)",
        "parameters": {"p": p, "m": m, "n": n, "A": 1},
        "strict_threshold_holds": True,
        "g_coefficients": coefficients(g),
        "H_inverse_coefficients": coefficients(H_inverse),
        "printed_g_A_phi_g_inverse_coefficients": coefficients(printed),
        "correct_g_inverse_A_phi_g_coefficients": coefficients(corrected),
        "printed_equality_fails_at_u_squared": True,
        "corrected_equality_passes": True,
        "scope": "An intermediate orientation slip only; the proposition statement and its subsequent contraction construction have the correct intended orientation. No counterexample to the proposition is asserted.",
    }, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

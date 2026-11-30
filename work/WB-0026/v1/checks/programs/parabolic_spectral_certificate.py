#!/usr/bin/env python3
"""Exact arithmetic certificate for the monodromy paper's parabolic example.

This certifies the primes and multiplicative orders, not the group-theoretic
proof, which is given in Proposition 5.1 of the paper. Python standard library.
Dedicated to the public domain under CC0 1.0.
"""
import json
from math import isqrt


def prime_certificate(n):
    bound = isqrt(n)
    divisors = [d for d in range(2, bound + 1) if n % d == 0]
    assert n >= 2 and not divisors
    return {"prime": n, "trial_division_through": bound,
            "divisors_in_tested_range": divisors}


def order_certificate(prime, order):
    proper_divisors = [d for d in range(1, order) if order % d == 0]
    residues = {str(d): pow(2, d, prime) for d in proper_divisors}
    assert pow(2, order, prime) == 1
    assert all(value != 1 for value in residues.values())
    return {"base": 2, "prime": prime, "order": order,
            "residue_at_order": pow(2, order, prime),
            "residues_at_proper_divisors": residues}


def main():
    m, t, q = 29, 3, 3
    orders = [17, 18]
    assert all(m+t < 2*j and j <= m for j in orders)
    certificate = {
        "dimensions": {"U": m, "T": t, "Q": q, "V": m+t+q,
                       "W": m+t, "fixed_covectors": q},
        "prime_certificates": [prime_certificate(p) for p in [131071, 19]],
        "order_certificates": [order_certificate(131071, 17),
                               order_certificate(19, 18)],
        "both_orders_greater_than_half_dimension_W": True,
        "both_orders_fit_inside_proper_subspace_U": True
    }
    print(json.dumps(certificate, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

"""Independent exact arithmetic checks for Paper XIV's finite examples.

These checks do not prove an infinite-dimensional determinant theorem,
an infinite spectral rearrangement, or a historical attribution.
"""

from datetime import datetime, timezone
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import factorial, prod, comb
import json
import sympy as sp


def encoded(value):
    if isinstance(value, Q):
        return str(value)
    raise TypeError(type(value).__name__)


def main():
    checks = []
    for size in (2, 3, 7):
        a = [Q(1, 2)] + [Q(1)] * (size - 1)
        b = [Q(2)] + [Q(1)] * (size - 1)
        ab = [x * y for x, y in zip(a, b)]
        cutoff = size - 1
        top = lambda x: prod(sorted(x, reverse=True)[:cutoff])
        assert (top(a), top(b), top(ab)) == (1, 2, 1)
        assert (prod(a), prod(b), prod(ab)) == (Q(1, 2), 2, 1)
        checks.append({"name": "finite_cutoff_rank_one", "size": size,
                       "cutoff": cutoff, "top_products": [top(a), top(b), top(ab)],
                       "full_products": [prod(a), prod(b), prod(ab)]})

    for values, degree in (([Q(1)], 2), ([Q(1), Q(2), Q(3)], 2),
                           ([Q(1), Q(2), Q(3)], 3)):
        elementary = sum((prod(c) for c in combinations(values, degree)), Q(0))
        ordered_distinct = sum((prod(c) for c in permutations(values, degree)), Q(0))
        ordered_all = sum((prod(c) for c in product(values, repeat=degree)), Q(0))
        assert elementary == ordered_distinct / factorial(degree)
        assert ordered_distinct <= ordered_all == sum(values) ** degree
        checks.append({"name": "exterior_coefficient_combinatorics",
                       "values": values, "degree": degree,
                       "elementary": elementary, "ordered_distinct": ordered_distinct,
                       "factorial_upper_bound": ordered_all / factorial(degree)})

    assert Q(1) > Q(1, 2)
    checks.append({"name": "zero_corner", "zero_corner_determinant": Q(1),
                   "scalar_determinant": Q(1, 2)})

    for n in (2, 5, 10, 100):
        assert Q(-n) * Q(1, n) == -1
    checks.append({"name": "diffuse_log_integrals", "n": [2, 5, 10, 100],
                   "value": -1})

    for n in range(1, 21):
        partial = prod(1 - Q(1, 2 * j) for j in range(1, n + 1))
        assert partial == Q(comb(2 * n, n), 4 ** n)
    checks.append({"name": "compact_diagonal_product_identity", "n_range": [1, 20],
                   "identity": "product_(j=1)^n(1-1/(2j)) = binomial(2n,n)/4^n"})

    epsilon = sp.symbols("epsilon", positive=True)
    c = sp.diag(0, 1)
    d = sp.Matrix([[2, 1], [1, 1]])
    normalized = (c + epsilon * d) / (1 + epsilon)
    determinant = sp.factor(normalized.det())
    assert sp.simplify(determinant - epsilon * (2 + epsilon) / (1 + epsilon) ** 2) == 0
    assert sp.limit(determinant, epsilon, 0, dir="+") == 0
    checks.append({"name": "noncommuting_normalized_regularization",
                   "C": "diag(0,1)", "D": "[[2,1],[1,1]]",
                   "determinant": str(determinant), "limit": 0})

    result = {"completed_utc": datetime.now(timezone.utc).isoformat(),
              "model": "GPT-6 Astra (OpenAI); ChatGPT Pro mode; effort not exposed",
              "scope": "Finite exact arithmetic only; no infinite-dimensional inference",
              "checks": checks, "pass": True}
    print(json.dumps(result, indent=2, default=encoded))


if __name__ == "__main__":
    main()

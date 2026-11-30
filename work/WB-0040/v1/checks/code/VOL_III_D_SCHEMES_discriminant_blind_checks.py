"""Exact supplementary calculations for the Paper XII blind self-audit.

Model: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed
by the runtime. This file checks algebra, not the granted discriminant theorem.
It reads no manuscript or other proof file.
"""

from datetime import datetime, timezone
from itertools import combinations
import json
from pathlib import Path
import sys

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form


def smith_units(matrix):
    if not matrix.rows or not matrix.cols:
        return []
    smith = smith_normal_form(matrix, domain=sp.ZZ)
    values = [int(smith[i, i]) for i in range(min(smith.shape)) if smith[i, i]]
    assert all(abs(value) == 1 for value in values)
    return values


result = {
    "volume": "VOL_III_D_SCHEMES",
    "paper": "XII",
    "model": "GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed by the runtime",
    "checked_at_utc": datetime.now(timezone.utc).isoformat(),
    "python_version": sys.version.split()[0],
    "sympy_version": sp.__version__,
}

a, b, c, u, v, t = sp.symbols("a b c u v t")
hessian = sp.Matrix([[2*a, u, v], [u, 2*b, t], [v, t, 2*c]])
quadratic_disc = 4*a*b*c - a*t**2 - b*v**2 - c*u**2 + u*v*t
assert sp.expand(hessian.det() - 2*quadratic_disc) == 0
specialization = {a: 1, b: 0, c: 0, u: 0, v: 0, t: 1}
specialized_disc = int(quadratic_disc.subs(specialization))
reduced_hessian = hessian.subs(specialization).applyfunc(lambda x: int(x) % 2)
assert specialized_disc % 2 == 1
assert reduced_hessian.det() == 0
result["ternary_quadratic"] = {
    "hessian_determinant": str(sp.expand(hessian.det())),
    "discriminant": str(quadratic_disc),
    "determinant_equals_twice_discriminant": True,
    "x_squared_plus_yz_disc_over_Z": specialized_disc,
    "x_squared_plus_yz_disc_mod_2": specialized_disc % 2,
    "derivative_resultant_mod_2": int(reduced_hessian.det()),
}

# Diagonal evaluation of the classical Macaulay determinant quotient for
# three quadrics. The degree-four matrix has diagonal entries indexed by
# degree-four monomials. Rows are assigned to the first square dividing the
# monomial. The extraneous submatrix is indexed by monomials divisible by
# at least two of the three squares. This independently checks the scalar
# exponents used in the Fermat-cubic resultant computation.
alpha, beta, gamma = sp.symbols("alpha beta gamma")
diagonal_coefficients = [alpha, beta, gamma]
degree_four_monomials = [(i, j, 4-i-j) for i in range(5) for j in range(5-i)]
owner_counts = [0, 0, 0]
extraneous_counts = [0, 0, 0]
numerator = sp.Integer(1)
denominator = sp.Integer(1)
for exponents in degree_four_monomials:
    eligible = [i for i, exponent in enumerate(exponents) if exponent >= 2]
    assert eligible
    owner = eligible[0]
    owner_counts[owner] += 1
    numerator *= diagonal_coefficients[owner]
    if len(eligible) >= 2:
        extraneous_counts[owner] += 1
        denominator *= diagonal_coefficients[owner]
diagonal_resultant = sp.cancel(numerator / denominator)
assert len(degree_four_monomials) == 15
assert diagonal_resultant == alpha**4 * beta**4 * gamma**4
lam = sp.symbols("lambda")
derivative_resultant = diagonal_resultant.subs({alpha: 3*lam, beta: 3*lam, gamma: 3*lam})
cubic_disc = sp.expand(derivative_resultant / 3**3)
assert cubic_disc == 3**9 * lam**12
result["ternary_cubic"] = {
    "macaulay_matrix_size": len(degree_four_monomials),
    "numerator_scalar_counts": owner_counts,
    "extraneous_scalar_counts": extraneous_counts,
    "diagonal_resultant": str(diagonal_resultant),
    "fermat_derivative_resultant": str(derivative_resultant),
    "content_divisor": 3**3,
    "fermat_discriminant": str(cubic_disc),
    "lambda_degree": sp.degree(cubic_disc, lam),
}

# All eight possible negative-exponent supports in the three-coordinate
# ordered Cech complex. Smith entries of magnitude one and the cohomology
# ranks verify exactness over Z (and split exactness in the zero cases).
cech_results = []
vertices = tuple(range(3))
for mask in range(8):
    negative = {i for i in vertices if mask & (1 << i)}
    bases = [
        [subset for subset in combinations(vertices, q+1) if negative.issubset(subset)]
        for q in range(3)
    ]
    differentials = []
    for q in range(2):
        source, target = bases[q], bases[q+1]
        differential = sp.zeros(len(target), len(source))
        for row, target_subset in enumerate(target):
            for omitted in range(len(target_subset)):
                source_subset = target_subset[:omitted] + target_subset[omitted+1:]
                if source_subset in source:
                    differential[row, source.index(source_subset)] = (-1)**omitted
        differentials.append(differential)
    assert differentials[1] * differentials[0] == sp.zeros(len(bases[2]), len(bases[0]))
    ranks = [matrix.rank() for matrix in differentials]
    cohomology_ranks = [
        len(bases[0]) - ranks[0],
        len(bases[1]) - ranks[0] - ranks[1],
        len(bases[2]) - ranks[1],
    ]
    expected = [1, 0, 0] if not negative else ([0, 0, 1] if len(negative) == 3 else [0, 0, 0])
    assert cohomology_ranks == expected
    cech_results.append({
        "negative_support": sorted(negative),
        "term_ranks": list(map(len, bases)),
        "differential_ranks": ranks,
        "smith_nonzero_entries": [smith_units(matrix) for matrix in differentials],
        "cohomology_ranks": cohomology_ranks,
    })
result["cech_support_checks"] = cech_results
result["all_assertions_passed"] = True

destination = Path(__file__).with_name("VOL_III_D_SCHEMES_12_independent_calculation_results.json")
destination.write_text(json.dumps(result, indent=2, default=int) + "\n")
print(json.dumps({"output_path": str(destination), "all_assertions_passed": True, "checked_at_utc": result["checked_at_utc"]}, indent=2))

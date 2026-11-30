"""Finite/symbolic checks for the displayed Paper XII examples.

Source-aware independent implementation by GPT-6 Astra (OpenAI),
ChatGPT Pro mode; effort setting not exposed. 2026-11-29.
No general discriminant or smoothness theorem is certified by this program.
Run directly; JSON goes to stdout, allowing the caller to preserve a receipt.
"""

from itertools import permutations, product
from time import perf_counter
import json
import sympy as sp


def determinant3(matrix):
    result = 0
    for p in permutations(range(3)):
        inversions = sum(p[i] > p[j] for i in range(3) for j in range(i + 1, 3))
        term = (-1) ** inversions
        for i in range(3):
            term *= matrix[i][p[i]]
        result += term
    return result


def discriminant3(coefficients):
    a, b, c, d, e, f = coefficients
    return 4 * a * b * c - a * f * f - b * e * e - c * d * d + d * e * f


def change_quadratic(coefficients, matrix):
    diagonal = coefficients[:3]
    off_diagonal = [(0, 1, coefficients[3]), (0, 2, coefficients[4]),
                    (1, 2, coefficients[5])]
    squares = [
        sum(diagonal[i] * matrix[i][j] ** 2 for i in range(3))
        + sum(c * matrix[i][j] * matrix[k][j] for i, k, c in off_diagonal)
        for j in range(3)
    ]
    crosses = [
        sum(2 * diagonal[i] * matrix[i][j] * matrix[i][l] for i in range(3))
        + sum(c * (matrix[i][j] * matrix[k][l] + matrix[i][l] * matrix[k][j])
              for i, k, c in off_diagonal)
        for j, l in [(0, 1), (0, 2), (1, 2)]
    ]
    return tuple(squares + crosses)


def main():
    start = perf_counter()
    a, b, c, d, e, f = coefficients = sp.symbols("a b c d e f")
    hessian = [[2 * a, d, e], [d, 2 * b, f], [e, f, 2 * c]]
    leibniz_det = sp.Poly(sp.expand(determinant3(hessian)), *coefficients)
    assert leibniz_det.content() == 2
    assert sp.expand(leibniz_det.as_expr() - 2 * discriminant3(coefficients)) == 0

    # Exact ideal-membership certificates, valid before reduction modulo 2.
    # In characteristic 2 the relevant partial derivatives are 0,z,y.
    x, y, z = sp.symbols("x y z")
    q = x * x + y * z
    dy, dz = z, y
    certificates = {
        "x=1": q - y * dy - (x + 1) * (x - 1),
        "y=1": dz - (y - 1),
        "z=1": dy - (z - 1),
    }
    assert all(sp.expand(expr) == 1 for expr in certificates.values())
    assert discriminant3((1, 0, 0, 0, 0, 1)) == -1

    # Exhaust every ternary quadratic and every 3x3 coordinate matrix over F2.
    # Noninvertible matrices are included; this is a finite check only.
    checks = 0
    for entries in product(range(2), repeat=9):
        g = [entries[0:3], entries[3:6], entries[6:9]]
        determinant = determinant3(g) % 2
        for coeff in product(range(2), repeat=6):
            transformed = change_quadratic(coeff, g)
            assert (discriminant3(transformed)
                    - determinant ** 2 * discriminant3(coeff)) % 2 == 0
            checks += 1
    assert checks == 32768

    degree, number_of_variables = 3, 3
    a_exponent = ((degree - 1) ** number_of_variables
                  - (-1) ** number_of_variables) // degree
    each_partial_resultant_degree = (degree - 1) ** (number_of_variables - 1)
    resultant_scaling_degree = number_of_variables * each_partial_resultant_degree
    normalization_divisor = degree ** a_exponent
    normalized_fermat_constant = degree ** resultant_scaling_degree // normalization_divisor
    assert (a_exponent, resultant_scaling_degree, normalization_divisor,
            normalized_fermat_constant) == (3, 12, 27, 19683)

    coefficient_degree = 3 * (3 - 1) ** 2
    determinant_weight = 3 * (3 - 1) ** 2
    archival_line_power = -6 * coefficient_degree + 5 * determinant_weight
    assert archival_line_power == -12

    output = {
        "scope": "displayed finite and symbolic examples only; not a general theorem proof",
        "implementation": "source-aware, separately implemented; no blind claim",
        "ternary_quadratic": {
            "hessian_content": int(leibniz_det.content()),
            "divided_discriminant": str(discriminant3(coefficients)),
            "example_integral_value": -1,
            "example_F2_value": 1,
        },
        "affine_chart_ideal_certificates": {
            "x=1": "1=q-y*(partial_y q)-(x+1)*(x-1)",
            "y=1": "1=(partial_z q)-(y-1)",
            "z=1": "1=(partial_y q)-(z-1)",
        },
        "F2_covariance_checks": checks,
        "fermat_cubic": {
            "partial_resultant": "3^12 lambda^12",
            "content_divisor": normalization_divisor,
            "divided_discriminant": "3^9 lambda^12",
            "coefficient_degree": resultant_scaling_degree,
            "refuted_archival_degree": 6,
        },
        "cubic_archival_L_power": archival_line_power,
        "elapsed_seconds": perf_counter() - start,
        "result": "PASS",
    }
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()

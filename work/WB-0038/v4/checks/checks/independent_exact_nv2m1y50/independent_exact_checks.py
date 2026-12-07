#!/usr/bin/env python3
"""Independent exact finite controls for paper 1; Python standard library only.

Implemented from the assigned formulas and the relevant manuscript statements
before reading either historical checker. This is separate from the recovered
blind Theorem C proof. No infinite-dimensional conclusion is inferred from
finite matrix dimensions or a finite range of truncation indices.
"""

from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import comb, factorial, prod
import json


def trimmed(coefficients):
    result = list(coefficients)
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return tuple(result or [Q(0)])


def p_add(left, right):
    return trimmed([
        (left[i] if i < len(left) else Q(0))
        + (right[i] if i < len(right) else Q(0))
        for i in range(max(len(left), len(right)))
    ])


def p_mul(left, right):
    result = [Q(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return trimmed(result)


def p_scale(polynomial, scalar):
    return trimmed([scalar * coefficient for coefficient in polynomial])


def p_power(polynomial, exponent):
    result = (Q(1),)
    for _ in range(exponent):
        result = p_mul(result, polynomial)
    return result


def permutation_sign(order):
    inversions = sum(
        order[i] > order[j]
        for i in range(len(order))
        for j in range(i + 1, len(order))
    )
    return -1 if inversions % 2 else 1


def determinant(matrix):
    """Leibniz formula over Q, including the empty determinant."""
    n = len(matrix)
    return sum(
        (permutation_sign(order) * prod(
            (matrix[i][order[i]] for i in range(n)), start=Q(1)
        ) for order in permutations(range(n))),
        start=Q(0),
    )


def determinant_polynomial(matrix):
    """Leibniz formula over Q[z]; coefficients are in ascending order."""
    n = len(matrix)
    result = (Q(0),)
    for order in permutations(range(n)):
        term = (Q(permutation_sign(order)),)
        for i in range(n):
            term = p_mul(term, matrix[i][order[i]])
        result = p_add(result, term)
    return result


def eye(n):
    return tuple(tuple(Q(i == j) for j in range(n)) for i in range(n))


def diagonal(entries):
    return tuple(tuple(Q(value) if i == j else Q(0)
                       for j in range(len(entries)))
                 for i, value in enumerate(entries))


def matrix_multiply(left, right):
    n = len(left)
    return tuple(tuple(sum((left[i][k] * right[k][j] for k in range(n)), Q(0))
                       for j in range(n)) for i in range(n))


def matrix_subtract(left, right):
    return tuple(tuple(a - b for a, b in zip(row_a, row_b))
                 for row_a, row_b in zip(left, right))


def rank(matrix):
    rows = [list(map(Q, row)) for row in matrix]
    n = len(rows)
    pivot_row = 0
    for column in range(n):
        pivot = next((r for r in range(pivot_row, n) if rows[r][column]), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        divisor = rows[pivot_row][column]
        rows[pivot_row] = [entry / divisor for entry in rows[pivot_row]]
        for r in range(n):
            if r != pivot_row:
                factor = rows[r][column]
                rows[r] = [a - factor * b for a, b in zip(rows[r], rows[pivot_row])]
        pivot_row += 1
    return pivot_row


def det_identity_plus_z(matrix):
    n = len(matrix)
    return determinant_polynomial(tuple(
        tuple(trimmed((Q(i == j), matrix[i][j])) for j in range(n))
        for i in range(n)
    ))


def characteristic_polynomial(matrix):
    n = len(matrix)
    return determinant_polynomial(tuple(
        tuple(trimmed((-matrix[i][j], Q(i == j))) for j in range(n))
        for i in range(n)
    ))


@dataclass(frozen=True)
class QOmega:
    """a + b*omega in Q[omega], with omega^2 + omega + 1 = 0."""
    a: Q
    b: Q

    def __add__(self, other):
        return QOmega(self.a + other.a, self.b + other.b)

    def __neg__(self):
        return QOmega(-self.a, -self.b)

    def __mul__(self, other):
        return QOmega(self.a * other.a - self.b * other.b,
                      self.a * other.b + self.b * other.a - self.b * other.b)


O_ZERO = QOmega(Q(0), Q(0))
O_ONE = QOmega(Q(1), Q(0))
OMEGA = QOmega(Q(0), Q(1))


def omega_polynomial_multiply(left, right):
    result = [O_ZERO] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] = result[i + j] + a * b
    while len(result) > 1 and result[-1] == O_ZERO:
        result.pop()
    return tuple(result)


def serial(value):
    if isinstance(value, Q):
        return str(value)
    if isinstance(value, QOmega):
        return {"constant": str(value.a), "omega": str(value.b)}
    if isinstance(value, (tuple, list)):
        return [serial(entry) for entry in value]
    if isinstance(value, dict):
        return {key: serial(entry) for key, entry in value.items()}
    return value


GROUPS = []


def group(name):
    record = {"name": name, "checks": []}
    GROUPS.append(record)
    return record


def equal(record, name, actual, expected):
    if actual != expected:
        raise AssertionError(f"{name}: {actual!r} != {expected!r}")
    record["checks"].append({"name": name, "kind": "exact_equality",
                             "actual": serial(actual), "expected": serial(expected),
                             "passed": True})


def reject(record, name, actual, false_value):
    if actual == false_value:
        raise AssertionError(f"Adverse control failed: {name}")
    record["checks"].append({"name": name, "kind": "adverse_false_equality",
                             "actual": serial(actual), "rejected_value": serial(false_value),
                             "passed": True})


def require(record, name, condition, evidence):
    if not condition:
        raise AssertionError(name)
    record["checks"].append({"name": name, "kind": "exact_predicate",
                             "evidence": serial(evidence), "passed": True})


def rank_one_cutoff():
    record = group("rank_one_cutoff_and_full_product")
    equal(record, "empty determinant", determinant(()), Q(1))
    for n in range(1, 9):
        a = (Q(1, 2),) + (Q(1),) * (n - 1)
        b = (Q(2),) + (Q(1),) * (n - 1)
        ab = tuple(x * y for x, y in zip(a, b))
        full_a, full_b, full_ab = prod(a), prod(b), prod(ab)
        top_a = prod(sorted(a, reverse=True)[:n - 1], start=Q(1))
        top_b = prod(sorted(b, reverse=True)[:n - 1], start=Q(1))
        top_ab = prod(sorted(ab, reverse=True)[:n - 1], start=Q(1))
        equal(record, f"N={n}: full product A", full_a, Q(1, 2))
        equal(record, f"N={n}: full-product multiplicativity", full_ab, full_a * full_b)
        equal(record, f"N={n}: cutoff A", top_a, Q(1))
        reject(record, f"N={n}: cutoff A equals full A", top_a, full_a)
        if n >= 2:
            equal(record, f"N={n}: cutoff B", top_b, Q(2))
            reject(record, f"N={n}: cutoff multiplicativity", top_ab, top_a * top_b)
        else:
            equal(record, "N=1: empty-cutoff product", (top_a, top_b, top_ab), (Q(1),) * 3)
    record["scope"] = "Diagonal matrices N=1..8; largest N-1 entries versus all N entries."


def exterior_coefficients():
    record = group("exterior_coefficients_and_false_equalities")
    for label, singular in [("rank_one", (Q(2), Q(0), Q(0))),
                            ("rank_two", (Q(2), Q(3), Q(0)))]:
        coefficients = det_identity_plus_z(diagonal(singular))
        for degree in range(4):
            increasing = sum((prod((singular[i] for i in indices), start=Q(1))
                              for indices in combinations(range(3), degree)), Q(0))
            ordered_distinct = sum((prod((singular[i] for i in indices), start=Q(1))
                                    for indices in permutations(range(3), degree)), Q(0))
            coefficient = coefficients[degree] if degree < len(coefficients) else Q(0)
            bound = sum(singular, Q(0)) ** degree / factorial(degree)
            equal(record, f"{label}, degree {degree}: exterior coefficient", coefficient, increasing)
            equal(record, f"{label}, degree {degree}: ordered-distinct normalization",
                  increasing, ordered_distinct / factorial(degree))
            require(record, f"{label}, degree {degree}: trace-norm bound",
                    increasing <= bound, {"coefficient": increasing, "bound": bound})
    reject(record, "false 1/2! applied again to increasing-index sum", Q(6), Q(3))
    reject(record, "rank-one degree-two coefficient equals trace-norm square / 2", Q(0), Q(2))
    reject(record, "rank-two degree-two coefficient equals trace-norm square / 2", Q(6), Q(25, 2))
    record["scope"] = "Two positive diagonal 3x3 matrices; degrees 0..3, including vanishing coefficients."


def compact_truncations():
    record = group("original_compact_diagonal_binomial_products")
    running = Q(1)
    equal(record, "N=0: empty product", running, Q(1))
    for n in range(1, 21):
        previous = running
        running *= Q(2 * n - 1, 2 * n)
        expected = Q(comb(2 * n, n), 4 ** n)
        equal(record, f"N={n}: product equals central binomial / 4^N", running, expected)
        require(record, f"N={n}: positive strict decrease", Q(0) < running < previous,
                {"product": running, "previous": previous})
    reject(record, "N=2: replacing -1/(2n) by the telescoping diagonal gives wrong product",
           Q(3, 8), Q(1, 3))
    reject(record, "N=2: incorrect denominator 2^N", Q(3, 8), Q(comb(4, 2), 2 ** 2))
    record["scope"] = "Only N=0..20 for K_N=-diag(1/(2n)); no infinite-limit assertion."


def nilpotent_and_jordan():
    record = group("nilpotent_and_jordan_multiplicities")
    nilpotent = ((Q(0), Q(1), Q(0)), (Q(0), Q(0), Q(1)), (Q(0), Q(0), Q(0)))
    zero = diagonal((0, 0, 0))
    power = eye(3)
    nullities = []
    for _ in range(3):
        power = matrix_multiply(power, nilpotent)
        nullities.append(3 - rank(power))
    equal(record, "kernel dimensions of N, N^2, N^3", nullities, [1, 2, 3])
    equal(record, "N^3=0", power, zero)
    equal(record, "nilpotent characteristic polynomial", characteristic_polynomial(nilpotent), (Q(0), Q(0), Q(0), Q(1)))
    equal(record, "nilpotent determinant det(I+zN)", det_identity_plus_z(nilpotent), (Q(1),))
    jordan = tuple(tuple(nilpotent[i][j] + Q(2 * (i == j)) for j in range(3)) for i in range(3))
    equal(record, "Jordan characteristic polynomial (lambda-2)^3", characteristic_polynomial(jordan), p_power((Q(-2), Q(1)), 3))
    equal(record, "Jordan determinant (1+2z)^3", det_identity_plus_z(jordan), p_power((Q(1), Q(2)), 3))
    geometric = 3 - rank(matrix_subtract(jordan, diagonal((2, 2, 2))))
    equal(record, "geometric multiplicity of 2", geometric, 1)
    trace = sum((jordan[i][i] for i in range(3)), Q(0))
    equal(record, "trace uses algebraic multiplicity 3", trace, Q(2) * 3)
    reject(record, "trace from geometric multiplicity", trace, Q(2) * geometric)
    reject(record, "determinant from geometric multiplicity", det_identity_plus_z(jordan), p_power((Q(1), Q(2)), geometric))
    equal(record, "det(I+J) at z=1", determinant(tuple(tuple(Q(i == j) + jordan[i][j] for j in range(3)) for i in range(3))), Q(27))


def cyclotomic_identity():
    record = group("cyclotomic_identity_in_Q_omega")
    omega_squared = OMEGA * OMEGA
    equal(record, "omega^2=-1-omega", omega_squared, QOmega(Q(-1), Q(-1)))
    equal(record, "omega^3=1", omega_squared * OMEGA, O_ONE)
    equal(record, "1+omega+omega^2=0", O_ONE + OMEGA + omega_squared, O_ZERO)
    actual = omega_polynomial_multiply(
        omega_polynomial_multiply((O_ONE, -O_ONE), (O_ONE, -OMEGA)),
        (O_ONE, -omega_squared),
    )
    expected = (O_ONE, O_ZERO, O_ZERO, -O_ONE)
    equal(record, "(1-z)(1-omega*z)(1-omega^2*z)=1-z^3", actual, expected)
    duplicated_rotation = omega_polynomial_multiply(
        omega_polynomial_multiply((O_ONE, -O_ONE), (O_ONE, -OMEGA)),
        (O_ONE, -OMEGA),
    )
    reject(record, "duplicating omega instead of omega^2", duplicated_rotation, expected)
    reject(record, "quadratic exponent on right", actual, (O_ONE, O_ZERO, -O_ONE))
    record["scope"] = "Exact polynomial identity in Q[omega][z], omega^2+omega+1=0; no floating roots."


def noncommuting_normalization():
    record = group("noncommuting_normalized_positive_matrices")
    c = diagonal((0, 1))
    d = ((Q(2), Q(1)), (Q(1), Q(1)))
    commutator = matrix_subtract(matrix_multiply(c, d), matrix_multiply(d, c))
    equal(record, "commutator CD-DC", commutator, ((Q(0), Q(-1)), (Q(1), Q(0))))
    reject(record, "C and D commute", commutator, diagonal((0, 0)))
    equal(record, "det D", determinant(d), Q(1))
    numerator_matrix = tuple(tuple(trimmed((c[i][j], d[i][j])) for j in range(2)) for i in range(2))
    equal(record, "symbolic det(C+epsilon*D)=epsilon^2+2epsilon",
          determinant_polynomial(numerator_matrix), (Q(0), Q(2), Q(1)))
    for epsilon in (Q(0), Q(1, 8), Q(1, 4), Q(1, 2), Q(1), Q(2), Q(4)):
        normalized = tuple(tuple((c[i][j] + epsilon * d[i][j]) / (1 + epsilon)
                                 for j in range(2)) for i in range(2))
        expected = (epsilon ** 2 + 2 * epsilon) / (1 + epsilon) ** 2
        equal(record, f"epsilon={epsilon}: normalized determinant", determinant(normalized), expected)
        if epsilon > 0:
            require(record, f"epsilon={epsilon}: positive leading minors",
                    normalized[0][0] > 0 and determinant(normalized) > 0,
                    {"first_minor": normalized[0][0], "determinant": determinant(normalized)})
    reject(record, "epsilon=1: omitted denominator", Q(3, 4), Q(3))
    reject(record, "epsilon=1: only one power in denominator", Q(3, 4), Q(3, 2))
    reject(record, "epsilon=1: determinant of average equals average of determinants", Q(3, 4), Q(1, 2))


def scalar_analytic_control():
    record = group("M1_scalar_exact_log_correction_analytic_control")
    c = epsilon = Q(1)
    normalized = (c + epsilon) / (1 + epsilon)
    equal(record, "C=1, epsilon=1: normalized scalar and determinant", normalized, Q(1))
    partial_e = sum((Q(1, factorial(k)) for k in range(3)), Q(0))
    next_term = Q(1, factorial(3))
    equal(record, "Euler-series terms through k=2", partial_e, Q(5, 2))
    require(record, "next Euler-series term is positive", next_term > 0, next_term)
    upper_bound = Q(2) / partial_e
    equal(record, "2/(5/2)=4/5", upper_bound, Q(4, 5))
    require(record, "exact upper bound is below normalized determinant", upper_bound < normalized,
            {"bound": upper_bound, "normalized_determinant": normalized})
    record["analytical_control"] = {
        "correct_logarithm": "log((1+1)/(1+1))=0",
        "incorrect_subtraction": "log(1+1)-1=log(2)-1; exponential 2/e",
        "proof": "e=sum_{k=0}^infinity 1/k! > 1+1+1/2=5/2 because all remaining terms are positive. Therefore 0<2/e<4/5<1.",
        "scope": "The series positivity argument is explicit analytical reasoning; code checks only the exact rational certificate and does not numerically approximate e or log(2).",
        "false_equality_rejected_analytically": "2/e=1",
    }


def main():
    for check_group in (rank_one_cutoff, exterior_coefficients, compact_truncations,
                        nilpotent_and_jordan, cyclotomic_identity,
                        noncommuting_normalization, scalar_analytic_control):
        check_group()
    checks = [check for item in GROUPS for check in item["checks"]]
    report = {
        "status": "PASS",
        "implementation": "independent Python standard-library exact arithmetic",
        "finite_scope": "N<=20 truncations, matrices of stated finite dimensions, and exact polynomial identities. No infinite-dimensional theorem follows from these samples. The scalar e inequality has a separately stated analytical proof.",
        "groups_passed": len(GROUPS),
        "exact_checks_passed": len(checks),
        "adverse_false_equalities_rejected": sum(check["kind"] == "adverse_false_equality" for check in checks),
        "additional_analytical_false_equality_rejected": "2/e=1",
        "groups": GROUPS,
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()

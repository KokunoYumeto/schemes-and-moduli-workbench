#!/usr/bin/env python3
"""Finite arithmetic checks and negative controls for the AUT revision.

These computations test algebra used in the proof. They do not certify
analytic continuation, properness, classification, or sheaf cohomology.
Requires Python 3 and SymPy. Run in an empty directory; no data files needed.
"""
import json
from fractions import Fraction
import sympy as s

results = {}

# Poincare duality gives Betti vector (1,b1,0,b3,0,b1,1).
positive = []
for b1 in range(25):
    for b3 in range(0, 50, 2):
        betti = [1, b1, 0, b3, 0, b1, 1]
        euler = sum((-1) ** degree * rank for degree, rank in enumerate(betti))
        if euler > 0:
            positive.append([b1, b3, euler])
assert positive == [[0, 0, 2]]
results["positive_euler_b2_zero"] = positive

# Derive the degree-three Riemann--Roch expression from Chern roots,
# using exponential and Todd series rather than the printed formula.
x, y, z, t = s.symbols("x y z t")
roots = [x, y, z]
chern_character = sum(sum((t * a) ** k / s.factorial(k) for k in range(4)) for a in roots)
todd = s.prod(1 + t * a / 2 + t ** 2 * a ** 2 / 12 for a in roots)
rr = s.expand(chern_character * todd).coeff(t, 3)
c1, c2, c3 = x + y + z, x*y+x*z+y*z, x*y*z
formula = c1**3/s.Integer(2) - s.Rational(19,24)*c1*c2 + c3/s.Integer(2)
assert s.expand(rr - formula) == 0
results["tangent_riemann_roch"] = "c1^3/2 - 19*c1*c2/24 + c3/2"
results["rationally_trivial_c1_c2"] = "c3/2"

# Negative control: omitting b2=0 does not preserve the reduction.
cp3_betti = [1, 0, 1, 0, 1, 0, 1]
cp3_euler = sum((-1)**i * b for i, b in enumerate(cp3_betti))
cp3_tangent_chi = Fraction(64,2) - Fraction(19*24,24) + Fraction(4,2)
assert cp3_euler == 4 and cp3_tangent_chi == 15
assert cp3_tangent_chi != Fraction(cp3_euler,2)
results["negative_control_omit_b2_zero"] = {"euler": cp3_euler, "tangent_chi": int(cp3_tangent_chi), "false_e_over_2_claim_rejected": True}

# Unit eigenvalues of an integral quadratic with product one.
# Trace is an integer in [-2,2]; b=1 is excluded in this branch.
q = s.symbols("q")
orders = {-2:2, -1:3, 0:4, 1:6}
for trace, order in orders.items():
    polynomial = q*q-trace*q+1
    divisor = q+1 if trace == -2 else polynomial
    assert s.rem(q**order-1, divisor, domain=s.QQ) == 0
    for smaller in range(1, order):
        assert s.rem(q**smaller-1, divisor, domain=s.QQ) != 0
results["nontrivial_unit_eigenvalue_orders"] = sorted(set(orders.values()))
hyperbolic = s.Matrix([[2,1],[1,1]])
assert hyperbolic.det() == 1 and hyperbolic.trace() == 3
assert hyperbolic.trace() > 2
results["negative_control_lattice_without_complex_line"] = "determinant-one matrix [[2,1],[1,1]] has trace 3, rejected by unit-modulus condition"

# Integral-degree compatibility for the two nontrivial endpoint weights.
tested = 0
for order in orders.values():
    for a in range(1, order):
        if s.gcd(a, order) != 1:
            continue
        for i in range(5):
            for j in range(5):
                p0 = Fraction(a,order)+i
                pinfty = Fraction(order-a,order)+j
                degree = -p0-pinfty
                assert degree.denominator == 1 and degree <= -1
                tested += 1
results["positive_endpoint_weight_pairs"] = tested

# The fixed-point lemma must fail for these dropped hypotheses.
lam, mu, point = s.symbols("lam mu point")
assert s.expand(lam*(mu*point)-(lam*mu)*point) == 0
assert (lam*point).subs(point,0) == 0
assert (lam*point).subs({lam:2,point:1}) != 1
assert (-point).subs(point,0) == 0 and (-point).subs(point,1) != 1
results["negative_control_drop_compactness"] = "C* scaling C fixes 0 and is nontrivial"
results["negative_control_drop_group_connectedness"] = "{+1,-1} scaling C fixes 0 and is nontrivial"

# A check on the stated comb example, independent of a chosen splitting:
# all nonnegative rank-two splittings of degree 2m-1 have 2m+1 sections.
for m in range(12, 41):
    for a in range(2*m):
        b = 2*m-1-a
        assert (a+1)+(b+1) == 2*m+1
assert 2*12+1 == 25 and 25 > 2
results["comb_first_example_h0"] = 25
results["negative_control_universal_h0_le_2"] = "rejected by m=12 comb input"

print(json.dumps({"status":"PASS", "scope":"finite algebraic checks, not a proof certificate", "results":results}, indent=2))

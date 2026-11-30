"""Source-aware algebraic normalization check, not a new theorem proof.

GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed.
Checks Saito arXiv:1110.1717v2, section 5.3, by a separate Sylvester calculation.
"""
import json
import sympy as sp

x, y, z = sp.symbols("x y z")
a1, a2, a3, a4, a6 = sp.symbols("a1 a2 a3 a4 a6")
b2, b4, b6 = sp.symbols("b2 b4 b6")
F = y*y*z + a1*x*y*z + a3*y*z*z - x**3 - a2*x*x*z - a4*x*z*z - a6*z**3
Fx, Fy, Fz = (sp.diff(F, t) for t in (x, y, z))
assert sp.expand(Fy - z*(2*y+a1*x+a3*z)) == 0
sub_y = -(a1*x+a3*z)/2
b_values = {b2: a1*a1+4*a2, b4: a1*a3+2*a4, b6: a3*a3+4*a6}
p = -6*x*x-b2*x*z-b4*z*z
q = -b2*x*x-4*b4*x*z-3*b6*z*z
assert sp.expand(2*Fx.subs(y, sub_y)-p.subs(b_values)) == 0
assert sp.expand(4*Fz.subs(y, sub_y)-q.subs(b_values)) == 0

# Multiplicativity in Fy=z*(2y+a1x+a3z): the z factor contributes 9.
# Elimination of the linear y factor contributes Res(p,q)/4.
# The three-variable resultant therefore is (9/4)*Res(p,q), and its
# positive normalizing divisor is 3^3. This leaves Res(p,q)/12.
P2, P1, P0 = -6, -b2, -b4
Q2, Q1, Q0 = -b2, -4*b4, -3*b6
sylvester = sp.Matrix([[P2,P1,P0,0], [0,P2,P1,P0],
                      [Q2,Q1,Q0,0], [0,Q2,Q1,Q0]])
binary_resultant = sp.expand(sylvester.det())
c4 = b2*b2-24*b4
c6 = -b2**3+36*b2*b4-216*b6
classical_delta = sp.expand((c4**3-c6**2)/1728)
normalized_disc = sp.expand(binary_resultant/12)
assert sp.expand(normalized_disc+classical_delta) == 0
delta_integral = sp.Poly(classical_delta.subs(b_values), a1,a2,a3,a4,a6)
assert all(c.q == 1 for c in delta_integral.coeffs())
fermat_jacobian_delta = delta_integral.as_expr().subs({a1:0,a2:0,a3:1,a4:0,a6:-7})
assert fermat_jacobian_delta == -3**9

print(json.dumps({
    "scope": "universal Weierstrass normalization; source-aware algebraic check",
    "binary_resultant": str(binary_resultant),
    "normalized_disc_plus_classical_delta": 0,
    "additional_factor": -1,
    "integral_Weierstrass_discriminant": True,
    "Fermat_Jacobian_equation": "Y^2 Z + Y Z^2 = X^3 - 7 Z^3",
    "Fermat_Jacobian_delta": int(fermat_jacobian_delta),
    "Fermat_divided_disc": 3**9,
    "result": "PASS"
}, indent=2))

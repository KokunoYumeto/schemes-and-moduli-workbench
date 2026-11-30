"""Exact post-sealing checks for the Paper XIII blind reconstruction.
These finite computations test signs and conventions; they do not replace proofs.
"""
from pathlib import Path
import datetime
import hashlib
import json
import sympy as sp

ROOT = Path(__file__).resolve().parent
ORIGINAL = ROOT / 'VOL_III_D_SCHEMES_13_original_reconstruction.md'
EXPECTED_SHA256 = 'bd7ab14ed0d976752e0236dc952007da2e87eb5c6fb6617319b5cbf41a28f941'

checks = []
def record(name, condition, details=None):
    ok = bool(condition)
    checks.append({'name': name, 'passed': ok, 'details': details})
    if not ok:
        raise AssertionError(name)

record('sealed_original_hash_before', hashlib.sha256(ORIGINAL.read_bytes()).hexdigest() == EXPECTED_SHA256)
record('sealed_original_read_only', (ORIGINAL.stat().st_mode & 0o222) == 0)

t, eps = sp.symbols('t eps')
def nilred(expr):
    p = sp.Poly(sp.expand(expr), eps)
    return sp.expand(p.nth(0) + eps*p.nth(1))

for n in range(1, 7):
    g = t + eps*t**(n+1)
    inv = t - eps*t**(n+1)
    record(f'nilpotent_inverse_left_n{n}', nilred(g.subs(t, inv)) == t)
    record(f'nilpotent_inverse_right_n{n}', nilred(inv.subs(t, g)) == t)
    record(f'pointed_n_jet_identity_n{n}', all(sp.expand(g-t).coeff(t, j) == 0 for j in range(n+1)))
    coeffs = sp.symbols('a1:'+str(n+3))
    frame = sum(coeffs[j-1]*t**j for j in range(1, n+3))
    transformed = nilred(frame.subs(t, inv))
    expected = coeffs[n] - eps*coeffs[0]
    actual = sp.expand(transformed).coeff(t, n+1)
    record(f'infinite_frame_coefficient_n{n}', sp.expand(actual-expected) == 0,
           {'coordinate':f'a{n+1}', 'pullback':str(actual)})

linear_g = (1+eps)*t
linear_inv = (1-eps)*t
record('zero_order_inverse', nilred(linear_g.subs(t, linear_inv)) == t)
record('zero_order_frame_coefficient', nilred(linear_inv).coeff(t,1) == 1-eps)

x,y = sp.symbols('x y')
def trunc3(expr):
    poly = sp.Poly(sp.expand(expr), x,y)
    return sp.expand(sum(c*x**i*y**j for (i,j),c in poly.terms() if i+j <= 3))
g = (x+y**2, y)
h = (x, y+x**2)
# Algebra composition g o h substitutes g into the images h_i.
gh = tuple(trunc3(f.subs({x:g[0], y:g[1]}, simultaneous=True)) for f in h)
hg = tuple(trunc3(f.subs({x:h[0], y:h[1]}, simultaneous=True)) for f in g)
record('noncommuting_coordinate_example', gh != hg,
       {'algebra_g_after_h_equals_geometric_h_after_g':list(map(str,gh)),
        'reverse_composition':list(map(str,hg))})
record('composition_degree3_first', gh[0] == x+y**2)
record('composition_degree3_second', gh[1] == y+x**2+2*x*y**2)

G = sp.Matrix([[1,1],[0,1]])
H = sp.Matrix([[1,0],[1,1]])
record('matrix_anti_action', (G*H).inv() == H.inv()*G.inv())
record('matrix_wrong_orientation_is_detected', (G*H).inv() != G.inv()*H.inv())

a,c,b,e,v = sp.symbols('a c b e v')
def mod2(expr):
    return sp.Poly(sp.expand(expr),a,c,b,e,v,modulus=2).as_expr()
geom_comp = a*(c*v+e)+b
geom_product_action = (a*c)*v+(a*e+b)
alg_product_naive_left_action = (a*c)*v+(e+c*b)
record('geometric_H_left_action_law', mod2(geom_comp-geom_product_action) == 0)
defect = mod2(geom_comp-alg_product_naive_left_action)
record('algebra_H_naive_formula_is_not_left_action', defect != 0,
       {'defect_in_characteristic_two':str(defect)})
record('alpha2_translation_is_nontrivial', sp.expand((v+b)-v) == b and b != 0)
record('alpha2_relation_is_preserved_mod_v2_b2', mod2((v+b)**2-v**2-b**2) == 0)

record('sealed_original_hash_after', hashlib.sha256(ORIGINAL.read_bytes()).hexdigest() == EXPECTED_SHA256)
result = {'run_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='microseconds').replace('+00:00','Z'),
          'sympy_version':sp.__version__,
          'source_exposure':'Local exact symbolic computation only; no network or other-worker proof.',
          'expected_original_sha256':EXPECTED_SHA256,
          'number_of_checks':len(checks),'all_passed':all(c['passed'] for c in checks),'checks':checks}
path = ROOT / 'VOL_III_D_SCHEMES_13_exact_checks_results.json'
path.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'result_path':str(path),'number_of_checks':len(checks),'all_passed':result['all_passed'],'run_utc':result['run_utc']},indent=2))

"""Exact post-seal algebraic checks. These tests do not prove infinite-dimensional limits."""
from pathlib import Path
import datetime, hashlib, itertools, json
import sympy as sp

ROOT=Path(__file__).resolve().parent
ORIGINAL=ROOT/'VOL_III_D_SCHEMES_14_original_reconstruction.md'
EXPECTED='92284e06b96a01eded4c9a431ac02279ed94c27fcff90487c4f3eda62c7757f2'
checks=[]
def record(name, condition, category='mathematical', details=None):
    ok=bool(condition)
    checks.append({'name':name,'passed':ok,'category':category,'details':details})
    if not ok: raise AssertionError(name)
def zero_matrix(M):
    return all(sp.simplify(x)==0 for x in M)
record('original_hash_before',hashlib.sha256(ORIGINAL.read_bytes()).hexdigest()==EXPECTED,'integrity')
record('original_read_only',(ORIGINAL.stat().st_mode & 0o222)==0,'integrity')

s=sp.symbols('s',positive=True)
matrices=[
 sp.Matrix([[1,2],[0,0]]),
 sp.Matrix([[2,1],[0,3]]),
 sp.Matrix([[0,1,0],[0,0,1],[0,0,0]])]
for index,A in enumerate(matrices,1):
    I=sp.eye(A.rows)
    H=A.conjugate().T*A
    Hp=A*A.conjugate().T
    R=(H+s*I).inv()
    Rp=(Hp+s*I).inv()
    record(f'intertwining_{index}',zero_matrix(A*R-Rp*A))
    comm=A.conjugate().T*A*R-A*R*A.conjugate().T
    record(f'resolvent_commutator_sign_{index}',zero_matrix(comm+s*(R-Rp)))
    record(f'resolvent_trace_difference_{index}',sp.simplify(sp.trace(R-Rp))==0)

z=sp.symbols('z')
for n in [2,3]:
    if n==2:
        xs=[sp.Matrix([1,sp.I,0]),sp.Matrix([0,1,1])]
        ys=[sp.Matrix([1,0,1]),sp.Matrix([0,2,sp.I])]
    else:
        xs=[sp.eye(3)[:,i] for i in range(3)]
        ys=[sp.Matrix([1,1,0]),sp.Matrix([0,1,1]),sp.Matrix([1,0,2])]
    Ts=[x*y.conjugate().T for x,y in zip(xs,ys)]
    ts=sp.symbols('t0:'+str(n))
    total=sp.zeros(3)
    for t,T in zip(ts,Ts): total += t*T
    polynomial=sp.Poly(sp.expand((sp.eye(3)+total).det()),*ts)
    coefficient=polynomial.coeff_monomial(sp.prod(ts))
    gram=sp.Matrix(n,n,lambda i,j:(ys[i].conjugate().T*xs[j])[0])
    detgram=sp.simplify(gram.det())
    record(f'rank_one_mixed_coefficient_n{n}',sp.simplify(coefficient-detgram)==0,
           details={'mixed_coefficient':str(coefficient),'polarized_value':str(detgram/sp.factorial(n))})
    difference=0
    for mask in itertools.product([0,1],repeat=n):
        S=sp.zeros(3)
        for present,T in zip(mask,Ts):
            if present:S+=T
        homogeneous=sp.expand((sp.eye(3)+z*S).det()).coeff(z,n)
        difference += (-1)**(n-sum(mask))*homogeneous
    record(f'finite_difference_polarization_n{n}',sp.simplify(difference/sp.factorial(n)-detgram/sp.factorial(n))==0)
    bound=sp.prod((x.conjugate().T*x)[0]*(y.conjugate().T*y)[0] for x,y in zip(xs,ys))
    record(f'mixed_gram_bound_n{n}',sp.simplify(bound-detgram*sp.conjugate(detgram))>=0)

t,u=sp.symbols('t u')
E=sp.Matrix([[2,1,0],[1,3,1],[0,1,5]])
for rank,R in [(1,sp.diag(1,0,0)),(2,sp.diag(1,1,0))]:
    polynomial=sp.Poly(sp.expand((sp.eye(3)+z*(t*R+u*E)).det()),t,u,z)
    record(f'mixed_rank_vanishing_r{rank}',polynomial.degree(t)<=rank)
    witness=polynomial.coeff_monomial(t**rank*u**(3-rank)*z**3)
    record(f'mixed_rank_boundary_nonzero_r{rank}',witness!=0,details={'coefficient':str(witness)})

rho,eta,w=sp.symbols('rho eta w')
for rank in range(4):
    left=sum(sum(rho**k*eta**(n-k)/(sp.factorial(k)*sp.factorial(n-k))
                 for k in range(min(rank,n)+1))*w**n for n in range(7))
    right=sp.series(sum((w*rho)**k/sp.factorial(k) for k in range(rank+1))*sp.exp(w*eta),w,0,7).removeO()
    record(f'conditional_majorant_factorials_r{rank}',sp.expand(left-right)==0)

T=sp.Matrix([[2,1,0],[0,2,1],[0,0,0]])
F=sp.expand((sp.eye(3)+z*T).det())
record('nonnormal_jordan_product',sp.expand(F-(1+2*z)**2)==0)
record('nonnormal_trace_first_coefficient',F.coeff(z,1)==sp.trace(T)==4)
record('jordan_zero_algebraic_multiplicity',F.subs(z,-sp.Rational(1,2))==0 and sp.diff(F,z).subs(z,-sp.Rational(1,2))==0 and sp.diff(F,z,2).subs(z,-sp.Rational(1,2))!=0)
N=sp.Matrix([[0,3,0],[0,0,7],[0,0,0]])
record('nilpotent_determinant_one',sp.expand((sp.eye(3)+z*N).det())==1)
record('nilpotent_trace_zero',sp.trace(N)==0)

x,delta=sp.symbols('x delta',positive=True)
f=sp.log((x+delta)/(1+delta))
record('normalized_log_at_one',sp.simplify(f.subs(x,1))==0)
record('normalized_log_x_derivative',sp.simplify(sp.diff(f,x)-1/(x+delta))==0)
record('normalized_log_delta_sign_formula',sp.simplify(sp.diff(f,delta)-(1-x)/((x+delta)*(1+delta)))==0)
record('upper_semicontinuity_scalar_ratio',sp.simplify((1+delta)*x/(x+delta)-(1+delta*(x-1)/(x+delta)))==0)

n=sp.symbols('n',positive=True,integer=True)
record('diffuse_log_gap',sp.simplify(sp.log(sp.exp(-n))/n)==-1)
record('diffuse_l1_convergence',sp.limit((1-sp.exp(-n))/n,n,sp.oo)==0)
record('diffuse_determinant_gap',sp.exp(-1)!=1)
record('diffuse_divergent_log_variant',sp.simplify(sp.log(sp.exp(-n**2))/n)==-n)

theta=sp.symbols('theta',real=True)
r=sp.symbols('r',positive=True)
harmonic=r*sp.cos(theta)+2*r**2*sp.cos(2*theta)-r**2*sp.sin(2*theta)
record('harmonic_mean_zero',sp.integrate(harmonic,(theta,0,2*sp.pi))==0)
for k,c in [(1,sp.Integer(1)),(2,2+sp.I)]:
    coefficient=sp.integrate(harmonic*(sp.cos(k*theta)-sp.I*sp.sin(k*theta)),(theta,0,2*sp.pi))/(2*sp.pi)
    record(f'harmonic_fourier_half_factor_k{k}',sp.simplify(coefficient-c*r**k/2)==0)

leading=2+sp.I
roots=[1+sp.I,-2,3*sp.I]
origin_example=sp.expand(leading*z**3*sp.prod(1-z/a for a in roots))
record('origin_zero_leading_coefficient',sp.simplify(origin_example.coeff(z,3)-leading)==0)
record('origin_zero_order',all(origin_example.coeff(z,k)==0 for k in range(3)) and origin_example.coeff(z,3)!=0)

record('original_hash_after',hashlib.sha256(ORIGINAL.read_bytes()).hexdigest()==EXPECTED,'integrity')
result={
 'run_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='microseconds').replace('+00:00','Z'),
 'sympy_version':sp.__version__,'original_sha256':EXPECTED,
 'counts':{'total':len(checks),'mathematical':sum(c['category']=='mathematical' for c in checks),'integrity':sum(c['category']=='integrity' for c in checks)},
 'all_passed':all(c['passed'] for c in checks),
 'limitations':'Finite exact algebraic checks do not prove infinite-dimensional trace limits, semicontinuity, or entire-function growth.',
 'checks':checks}
output=ROOT/'VOL_III_D_SCHEMES_14_exact_checks_results.json'
output.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'result_path':str(output),'counts':result['counts'],'all_passed':result['all_passed'],'run_utc':result['run_utc']},indent=2))

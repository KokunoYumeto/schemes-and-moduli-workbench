from pathlib import Path
import datetime, hashlib, json, math, platform
import sympy as sp

BASE=Path(__file__).resolve().parent
ORIGINALS={
 'AE':(BASE/'VOL_III_D_SCHEMES_15_original_reconstruction.md',
       '1ac13c17e9c14f8f5f8d0fd9ebb2e386ad8ec9941232809a75a5a2ef33266c86'),
 'FG':(BASE/'VOL_III_D_SCHEMES_15_FG_original_reconstruction.md',
       '510916abd70aa24090d2666a65a8d27c1ab9b2e4cb95aa3488a95c2508476727')
}
checks=[]
def check(name, condition, inputs='', evidence='', kind='mathematical'):
    condition=bool(condition)
    checks.append({'name':name,'kind':kind,'passed':condition,
                   'inputs':str(inputs),'evidence':str(evidence)})
    if not condition: raise AssertionError(name)
def eq(name,left,right,inputs='',kind='mathematical'):
    diff=sp.simplify(sp.expand(left-right))
    check(name,diff==0,inputs,'exact difference = '+str(diff),kind)
for label,(path,expected) in ORIGINALS.items():
    got=hashlib.sha256(path.read_bytes()).hexdigest()
    check(label+' original digest before',got==expected,str(path),got,'preservation')
    mode=path.stat().st_mode & 0o777
    check(label+' original read-only mode',mode==0o444,str(path),oct(mode),'preservation')

s,w,v,c,b,rho,z=sp.symbols('s w v c b rho z')
u=s*(1-s)
gamma=-sp.I*(rho-sp.Rational(1,2))
eq('quadratic zero coordinate',gamma**2+sp.Rational(1,4),rho*(1-rho),'rho symbolic')
eq('completed scalar factor',(1-u*b/(1+b/4))*(1+b/4),1-(u-sp.Rational(1,4))*b,'b,s symbolic')
eq('inverse completion', (b/(1+b/4))/(1-(b/(1+b/4))/4),b,'b symbolic')
eq('completed logarithmic derivative sign',sp.diff(sp.log(1-u*c),s),(2*s-1)*c/(1-u*c),'c,s symbolic')
eq('completed endpoint zero', (1-u*c).subs(s,0),1,'s=0')
eq('completed endpoint one', (1-u*c).subs(s,1),1,'s=1')
N=sp.Matrix([[0,1],[0,0]])
eq('nilpotent determinant',(sp.eye(2)-w*N).det(),1,'N=[[0,1],[0,0]]')
check('nilpotent power traces',all(sp.trace(N**n)==0 for n in range(1,7)),'n=1,...,6','all six traces are zero')
check('nilpotent non-selfadjoint',N!=N.conjugate().T,'N=[[0,1],[0,0]]','N differs from its adjoint')

for n in range(1,7):
    left=sp.diff(s**(n-1)*sp.log(1-u*c),s,n).subs(s,1)/sp.factorial(n-1)
    P=2-2*sp.chebyshevt(n,1-c/2)
    eq('paired Li derivative n='+str(n),left,P,'n='+str(n)+', c symbolic')
for n in range(1,5):
    left=sp.diff(s**(n-1)*sp.log(1-s/rho),s,n).subs(s,1)/sp.factorial(n-1)
    eq('single-zero Li sign n='+str(n),left,1-(rho/(rho-1))**n,'n='+str(n)+', rho symbolic')
check('Li slope at zero',all(sp.diff(2-2*sp.chebyshevt(n,1-c/2),c).subs(c,0)==n*n for n in range(1,9)),
      'n=1,...,8','P_n derivative at zero equals n^2')
eq('Li P1',2-2*sp.chebyshevt(1,1-c/2),c,'c symbolic')
eq('Li P2',2-2*sp.chebyshevt(2,1-c/2),4*c-c*c,'c symbolic')
eq('Li P3',2-2*sp.chebyshevt(3,1-c/2),9*c-6*c*c+c**3,'c symbolic')

freq=[sp.Integer(2),sp.Integer(2),sp.Integer(3)]
bs=[1/a**2 for a in freq]
cs=[1/(a**2+sp.Rational(1,4)) for a in freq]
G=sp.prod(1-w*a for a in bs)
Q=sp.prod(1-v*a for a in cs)
eq('finite completed normalized product',Q.subs(v,u),G.subs(w,u-sp.Rational(1,4))/G.subs(w,-sp.Rational(1,4)),
   'frequencies 2,2,3')
eq('finite trace and first Li',sp.diff(sp.log(Q.subs(v,u)),s).subs(s,1),sum(cs),'frequencies 2,2,3')
for n in range(2,5):
    left=sp.diff(s**(n-1)*sp.log(Q.subs(v,u)),s,n).subs(s,1)/sp.factorial(n-1)
    right=sum(2-2*sp.chebyshevt(n,1-a/2) for a in cs)
    eq('finite Li trace n='+str(n),left,right,'frequencies 2,2,3')
BT=sp.diag(N,*bs)
eq('nilpotent direct-sum determinant',(sp.eye(5)-w*BT).det(),G,'N direct-sum diag(1/4,1/4,1/9)')
mass2=sp.Rational(2)/(4+sp.Rational(1,4))
mass3=sp.Rational(1)/(9+sp.Rational(1,4))
check('atomic full-multiplicity recovery',(4+sp.Rational(1,4))*mass2==2 and (9+sp.Rational(1,4))*mass3==1,
      'masses 8/17 and 4/37','recovered multiplicities 2 and 1')
R=(1-w/4)*(1-w/9)
eq('cyclic reduced product loses repeated multiplicity',G/R,1-w/4,'frequencies 2,2,3')
eq('full signed cyclic determinant',sp.prod(1-w/a**2 for a in [-3,-2,2,3]),R**2,'signed distinct atoms -3,-2,2,3')
eq('positive definite noninteger mass example',(1+sp.Rational(1,4))*sp.Rational(1,2),sp.Rational(5,8),'k(t)=cos(t)')

beta,tau,ut,vt=sp.symbols('beta tau ut vt',real=True)
rr=beta+sp.I*tau
mqv=sp.exp((rr-sp.Rational(1,2))*vt)/rr
mqudual=sp.exp(((1-sp.conjugate(rr))-sp.Rational(1,2))*ut)/(1-sp.conjugate(rr))
expected=sp.exp((rr-sp.Rational(1,2))*(vt-ut))/(rr*(1-rr))
eq('Weil conjugation and difference variable',sp.conjugate(mqudual)*mqv,expected,'rho=beta+i tau; u,v real')
x,y,k0,kt,a=sp.symbols('x y k0 kt a',real=True)
aa=x+sp.I*y
for sign in [1,-1]:
    coeff=sp.Matrix([1,sign*aa])
    gram=sp.Matrix([[k0,kt],[kt,k0]])
    val=(coeff.conjugate().T*gram*coeff)[0]
    eq('Weil complex coefficient sign '+str(sign),val,k0*(1+x*x+y*y)+sign*2*x*kt,'a=x+i y; real k0,kt')
eq('Weil real coefficient',k0*(1+a*a)+2*a*kt,k0+2*a*kt+a*a*k0,'real a')
eq('Weil endpoint plus',(k0*(1+a*a)+2*a*kt).subs({a:1,kt:k0}),4*k0,'a=1, kt=k0')
eq('Weil endpoint minus',(k0*(1+a*a)-2*a*kt).subs({a:1,kt:k0}),0,'a=1, kt=k0')
X=sp.symbols('X',positive=True)
eq('arithmetic Fourier mean Jacobian',X**(-sp.Rational(1,2))/X,X**(-sp.Rational(3,2)),'X=e^t, dt=dX/X')
nn=10
eq('endpoint b-series finite identity',sum(sp.Rational(1,2*j*(2*j+1)) for j in range(1,nn+1)),
   1+sp.harmonic(nn)-sp.harmonic(2*nn+1),'N=10; finite exact harmonic identity')
n=sp.symbols('n',positive=True)
zz=sp.symbols('zz',real=True)
eq('Laplace transform prime summand',n**(-zz)/(zz-1)-n**(-zz)/zz,n**(-zz)/(zz*(zz-1)),
   'Re z>1 transform of 1_(t>=log n)(e^t/n-1)')

r=sp.symbols('r')
Hi=(s-r)*(1-s-r)/(-r*(1-r))
eq('noncentral symmetric normalized factor',Hi,1-u/(r*(1-r)),'r symbolic')
Hc=(s-sp.Rational(1,2))*(sp.Rational(1,2)-s)/(-sp.Rational(1,4))
eq('central normalized factor',Hc,1-4*u,'central pair')
eq('central ramification',1-4*u.subs(s,z+sp.Rational(1,2)),4*z*z,'z=s-1/2')
eq('central resolvent double pole',4/(1-4*u.subs(s,z+sp.Rational(1,2))),1/z**2,'one eigenvalue 4')
noncentral=(2*s-1)/(r*(1-r)-u)
eq('noncentral logarithmic residue',sp.cancel((s-r)*noncentral).subs(s,r),1,'r != 1/2')
eq('central normalized residue M2',(2*z/2)*(1/z**2),1/z,'M=2, central eigenvalue 4 of multiplicity 1')
eq('critical eigenvalue',1/((sp.Rational(1,2)+2*sp.I)*(sp.Rational(1,2)-2*sp.I)),sp.Rational(4,17),'rho=1/2+2i')
eq('real off-center positive eigenvalue',1/(sp.Rational(1,3)*sp.Rational(2,3)),sp.Rational(9,2),'rho=1/3')
off=sp.Rational(1,3)+2*sp.I
check('nonreal off-center eigenvalue',sp.im(sp.simplify(1/(off*(1-off))))!=0,'rho=1/3+2i',sp.simplify(1/(off*(1-off))))
d=3
check('uniform rational exponent clearing',2*d*sp.Rational(1,2)==d and 2*d*sp.Rational(1,d)/2==1,'d=3; alpha=1,1/3','b=3,1')
numbers=[sp.Rational(2),sp.Rational(3,2),sp.Rational(5,6),sp.Rational(1,4)]
D=math.lcm(*[int(sp.denom(q)) for q in numbers])
check('integer divisor denominator lcm',D==12 and all((D*q).is_integer for q in numbers)
      and all(not all((k*q).is_integer for q in numbers) for k in range(1,D)),
      'noncentral 2,3/2,5/6; central half-order 1/4','least positive integer multiplier 12')
check('central odd residue obstruction',not sp.Rational(1,2).is_integer,'S_center=1','S_center/2=1/2')
a1,o1,o2=sp.symbols('a1 o1 o2')
eq('inverse-closed weight simplification',a1*(o1+o2)/2+a1*(o2+o1)/2,a1*o1+a1*o2,'two dual indices, equal weight a1')
Dpoly=(1-v/sp.Rational(2,9))**2*(1-4*v)**2
Qmulti=(1-v/sp.Rational(2,9))**6*(1-4*v)**6
eq('finite-family sufficiency product',Dpoly**3,Qmulti,'M=3; noncentral S=2; central S=4')
eq('finite-family sufficiency log derivative',sp.diff(sp.log(Dpoly.subs(v,u)),s),
   sp.diff(sp.log(Qmulti.subs(v,u)),s)/3,'M=3; same divisor model')
positive=[sp.Rational(1,2),sp.Rational(1,3)]
MM=2
eq('resolvent scaling constant match',sum(positive)/MM,sum(q/MM for q in positive),'C=diag(1/2,1/3), M=2')
difference=sum(q*q for q in positive)/MM-sum((q/MM)**2 for q in positive)
eq('resolvent scaling first-coefficient difference',difference,sp.Rational(13,144),'C=diag(1/2,1/3), M=2')
check('resolvent scaling difference nonzero',difference>0,'same exact rational model',str(difference))

for label,(path,expected) in ORIGINALS.items():
    got=hashlib.sha256(path.read_bytes()).hexdigest()
    check(label+' original digest after',got==expected,str(path),got,'preservation')
result={
 'completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat().replace('+00:00','Z'),
 'python':platform.python_version(),'sympy':sp.__version__,
 'total_checks':len(checks),
 'mathematical_checks':sum(c['kind']=='mathematical' for c in checks),
 'preservation_checks':sum(c['kind']=='preservation' for c in checks),
 'all_passed':all(c['passed'] for c in checks),
 'scope':'Exact finite algebra/sign/coefficient checks and original-integrity checks; not numerical evidence for RH or a replacement for the infinite-dimensional proofs.',
 'checks':checks
}
out=BASE/'VOL_III_D_SCHEMES_15_exact_checks_results.json'
with out.open('x',encoding='utf-8') as f:
    json.dump(result,f,indent=2);f.write('\n')
print(json.dumps({k:v for k,v in result.items() if k!='checks'},indent=2))

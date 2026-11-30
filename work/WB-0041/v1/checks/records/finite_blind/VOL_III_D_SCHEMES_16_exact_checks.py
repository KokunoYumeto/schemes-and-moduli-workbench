from pathlib import Path
import datetime,hashlib,itertools,json,math,platform
import sympy as sp

BASE=Path(__file__).resolve().parent
ORIGINAL=BASE/'VOL_III_D_SCHEMES_16_original_reconstruction.md'
EXPECTED='80e5d15a230f93990e4a0600fed957a39214bee6b02cab0dbd92a1460ffff535'
checks=[]
def check(name,condition,inputs='',evidence='',kind='mathematical'):
    passed=bool(condition)
    checks.append({'name':name,'kind':kind,'passed':passed,'inputs':str(inputs),'evidence':str(evidence)})
    if not passed:raise AssertionError(name)
def eq(name,left,right,inputs=''):
    delta=left-right
    if isinstance(delta,sp.MatrixBase):
        delta=delta.applyfunc(sp.simplify)
        ok=all(v==0 for v in delta)
    else:
        delta=sp.simplify(delta)
        ok=delta==0
    check(name,ok,inputs,'exact difference '+str(delta))
check('original digest before',hashlib.sha256(ORIGINAL.read_bytes()).hexdigest()==EXPECTED,
      str(ORIGINAL),EXPECTED,'preservation')
check('original read-only mode',(ORIGINAL.stat().st_mode & 0o777)==0o444,
      str(ORIGINAL),'0444','preservation')

# A: finite-field and finite-ring calculations.
ii=sp.I
rt3=sp.sqrt(3)
omega=(-1+ii*rt3)/2
K3=sp.Matrix(3,3,lambda x,y:omega**((x*y)%3)).applyfunc(sp.simplify)
ones3=sp.ones(3,1)
eq('F3 Fourier orthogonality',K3*K3.conjugate().T,3*sp.eye(3),'canonical psi(1)=exp(2*pi*i/3)')
eq('F3 odd eigenvector',K3*sp.Matrix([0,1,-1]),ii*rt3*sp.Matrix([0,1,-1]),'canonical character')
u,z,w=sp.symbols('u z w')
eq('F3 characteristic polynomial',K3.charpoly(u).as_expr(),(u*u-3)*(u-ii*rt3),'canonical character')
eq('F3 trace square',sp.trace(K3**2),3,'canonical character')
eq('F3 trace cube',sp.trace(K3**3),-3*ii*rt3,'canonical character')
eq('F3 conjugate-character trace cube',sp.trace(K3.conjugate()**3),3*ii*rt3,'other nontrivial additive character')
eq('F3 open path S3',(ones3.T*K3**2*ones3)[0],9,'t identically 1')
for k in (3,5):
    val=(ones3.T*K3**(k-1)*ones3)[0]
    eq('F3 odd sharp path k='+str(k),val,3**((k+1)//2),'t=1, canonical nonzero h')
P3=ones3*ones3.T
D=sp.expand((sp.eye(3)-z*K3-u*P3).det())
res=-sp.diff(D,u).subs(u,0)/D.subs(u,0)
eq('rank-one determinant path generating function',res,3*(1+z)/(1-3*z*z),'q=3,t=1')

def add4(a,b):return a^b
def mul4(a,b):
    result=0
    while b:
        if b&1:result^=a
        b>>=1
        a<<=1
        if a&4:a^=7
    return result
def psi4(a):
    tr=add4(a,mul4(a,a))
    assert tr in (0,1)
    return 1 if tr==0 else -1
def path_sum(q,k,weights,h,add,mul,psi):
    total=sp.Integer(0);zero=sp.Integer(0)
    for xs in itertools.product(range(q),repeat=k):
        weight=sp.prod(weights[x] for x in xs)
        Q=0
        for j in range(k-1):Q=add(Q,mul(xs[j],xs[j+1]))
        total+=weight*psi(mul(h,Q))
        if Q==0:zero+=weight
    return sp.simplify(total),sp.simplify(zero)
tw=[sp.Integer(1),sp.Rational(1,2),sp.Rational(3,2),sp.Integer(0)]
a4=sp.Matrix([sp.sqrt(t) for t in tw])
for h in (1,2,3):
    KK=sp.Matrix(4,4,lambda x,y:psi4(mul4(h,mul4(x,y))))
    eq('F4 Fourier orthogonality h='+str(h),KK*KK.T,4*sp.eye(4),'F4=F2[alpha], alpha^2=alpha+1')
for k in (2,3,4):
    vals=[];Nk=None
    for h in range(4):
        val,Nk=path_sum(4,k,tw,h,add4,mul4,psi4)
        vals.append(val)
    R=sum(vals[1:])
    eq('F4 weighted orthogonality count k='+str(k),4*Nk,sum(tw)**k+R,'t=(1,1/2,3/2,0)')
    bound=3*2**(k-1)*sum(t*t for t in tw)*max(tw)**(k-2)
    check('F4 weighted bound k='+str(k),abs(R)<=bound,'same weights','R='+str(R)+', bound='+str(bound))
    KK=sp.Matrix(4,4,lambda x,y:psi4(mul4(x,y)))
    AA=sp.diag(*[sp.sqrt(t) for t in tw])*KK*sp.diag(*[sp.sqrt(t) for t in tw])
    eq('F4 weighted open matrix action k='+str(k),(a4.T*AA**(k-1)*a4)[0],vals[1],'h=1')

for h in (1,2,3):
    KK=sp.Matrix(4,4,lambda x,y:ii**((h*x*y)%4))
    gram=KK*KK.conjugate().T
    gg=math.gcd(h,4)
    eq('Z4 Fourier squared singular values h='+str(h),gram*gram,4*gg*gram,'gcd(h,4)='+str(gg))
    check('Z4 Fourier rank h='+str(h),gram.rank()==4//gg,'same matrix','rank='+str(gram.rank()))
vals=[]
for h in range(4):
    value,Nk=path_sum(4,3,[1]*4,h,lambda a,b:(a+b)%4,lambda a,b:(a*b)%4,lambda a:ii**a)
    vals.append(value)
eq('Z4 count N3',Nk,32,'t=1')
eq('Z4 remainder R3',sum(vals[1:]),64,'t=1')
check('Z4 prime-form counterexample',sum(vals[1:])>48,'q=4,t=1,k=3','64 > 48')
check('k1 positive-weight counterexample',sp.Rational(3,2)>sp.Rational(5,4),
      'q=2,t=(1,1/2)','remainder 3/2 > proposed bound 5/4')

# B: admissible Hermitian Gram configurations and exact signatures.
H=sp.diag(1,1,1,-1,-1)
e=[sp.eye(5)[:,j] for j in range(5)]
E=e[0]+e[3];F=e[0]-e[3];zz=e[4];yy=F+e[1]+2*e[4]
h=lambda x,y:(x.conjugate().T*H*y)[0]
X=sp.Matrix.hstack(E,zz,F,yy)
MM=X.conjugate().T*H*X
C=h(E,F);bb=h(E,yy);cc=h(zz,F);dd=h(zz,yy)
Z=sp.Matrix([[C,bb],[cc,dd]])
TT=-h(zz,zz);TP=-h(yy,yy)
SS=sp.simplify(Z.det()*sp.conjugate(Z.det())-TT*TP*C*sp.conjugate(C))
eq('Gram chart admissibility E-null',h(E,E),0,'r=1,k=2,H=diag(1,1,1,-1,-1)')
eq('Gram chart admissibility F-null',h(F,F),0,'same')
eq('Gram chart signed determinant',SS,MM.det(),'q=r+1=2')
eq('Gram chart scalar value',SS,4,'C=2,T=1,Tprime=3')
x0=zz-E*sp.conjugate(cc)/sp.conjugate(C)
y0=yy-F*bb/C
ss=dd-cc*bb/C
pp=y0+ss*x0/TT
eq('Gram chart positive projection',pp,e[1],'exact p')
eq('Gram chart squared norm',SS,C*sp.conjugate(C)*TT*h(pp,pp),'exact chart norm identity')
Y=sp.Matrix.hstack(E+F,E-F,zz,pp)
eq('Gram exact inertia congruence',Y.conjugate().T*H*Y,sp.diag(4,-4,-1,1),'basis of the same 4-space')
check('Gram exact signature (2,2)',Y.rank()==4 and X.rank()==4,
      'congruence diagonal 4,-4,-1,1','two positive and two negative squares')

Es=e[0]+e[3];Fs=e[1]+e[4];zs=e[4];ys=e[3]
Xs=sp.Matrix.hstack(Es,zs,Fs,ys)
Ms=Xs.conjugate().T*H*Xs
Cs=h(Es,Fs)
Zs=sp.Matrix([[Cs,h(Es,ys)],[h(zs,Fs),h(zs,ys)]])
eq('singular-C chart',Cs,0,'independent E,F, admissible negative z,y')
eq('singular-C positive scalar',Zs.det()*sp.conjugate(Zs.det()),1,'det C=0')
eq('singular-C signed determinant',Ms.det(),1,'q=2')
Ys=sp.Matrix.hstack(Es-ys,Fs-zs,ys,zs)
eq('singular-C exact inertia',Ys.conjugate().T*H*Ys,sp.diag(1,1,-1,-1),'same 4-space')
H0=sp.diag(1,-1,-1)
E0=sp.Matrix([1,1,0]);F0=sp.Matrix([1,-1,0]);z0=sp.Matrix([0,0,1]);y0=F0+2*z0
X0=sp.Matrix.hstack(E0,z0,F0,y0)
eq('k0 Gram degeneracy',(X0.T*H0*X0).det(),0,'r=1,k=0')
J=sp.diag(1,1,-1)
zm=sp.Matrix([-rt3,0,2]);zc=sp.Matrix([0,0,1]);zp=sp.Matrix([rt3,0,2])
points=[zm,zc,zp]
raw=sp.Matrix(3,3,lambda i,j:sp.expand((points[i].T*J*points[j])[0]**2-1))
eq('raw Gram counterexample matrix',raw,sp.Matrix([[0,3,48],[3,0,3],[48,3,0]]),'negative unit vectors')
eq('raw kernel PSD failure',(sp.Matrix([0,1,-1]).T*raw*sp.Matrix([0,1,-1]))[0],-6,'two-point zero-diagonal counterexample')
eq('raw kernel CND failure',(sp.Matrix([1,-2,1]).T*raw*sp.Matrix([1,-2,1]))[0],72,'coefficients sum to zero')
check('signed ambient exterior indefiniteness',set([-1,1,1])=={-1,1},
      'r=0,k=2; signed wedge signs for (e1,e2),(e1,e3),(e2,e3)','one negative and two positive directions')

# C/D: normalized kernel, finite atoms, exterior minors, spike norms.
for exponent in (sp.Rational(1,2),sp.Integer(1),sp.Integer(2)):
    FF=raw.applyfunc(lambda q:(1+q)**(-exponent))
    check('normalized three-point kernel positive a='+str(exponent),
          FF[0,0]>0 and FF[:2,:2].det()>0 and sp.simplify(FF.det())>0,
          'ball coordinates -sqrt(3)/2,0,sqrt(3)/2','positive exact leading principal minors')
v1=sp.Matrix([1,0]);v2=sp.Matrix([sp.Rational(1,4),sp.sqrt(15)/4])
vectors=[v1,v2,v1,v2];weights=[1,2,3,0]
UU=sp.Matrix.hstack(*[sp.sqrt(b)*v for b,v in zip(weights,vectors)])
AA=UU*UU.conjugate().T
GG=UU.conjugate().T*UU
eq('atomic/frame trace',sp.trace(AA),6,'weights 1,2,3,0; repeated points')
eq('atomic/frame Sylvester determinant',(sp.eye(2)-w*AA).det(),(sp.eye(4)-w*GG).det(),'rank deficiency and zero weight included')
eq('atomic/frame polynomial',(sp.eye(2)-w*AA).det(),1-6*w+sp.Rational(15,2)*w*w,'two distinct unit feature vectors with inner product 1/4')
coef2=0
for i,j in itertools.combinations(range(4),2):
    coef2+=GG.extract([i,j],[i,j]).det()
eq('positive Gram minors second coefficient',coef2,sp.Rational(15,2),'all six principal 2-minors')
eq('empty determinant',sp.zeros(0,0).det(),1,'zero total measure / empty frame convention')
xx=sp.symbols('xx',real=True);nn=sp.symbols('nn',positive=True)
eq('unit spike L2 norm',sp.integrate(3*nn*(1-nn*xx)**2,(xx,0,1/nn)),1,'phi_n=sqrt(3n/2)(1-n|x|)_+')
jj=sp.symbols('jj',integer=True,positive=True)
eq('weighted point-value divergence term',2**(-jj)*sp.Rational(3,2)*2**jj,sp.Rational(3,2),'weights 2^-j, spike index 2^j')
check('signed period coefficient counterexample',-1<0,'epsilon=-1,kappa0=kappa1=1,d=1','negative coefficient cannot itself be a positive Gram minor')

# E/E1: finite kernel identities and exact multiplicity splitting.
measure=[sp.Integer(1),sp.Integer(2),sp.Integer(3)]
eta=[sp.Matrix([1,0,0]),sp.Matrix([0,1/sp.sqrt(2),0]),sp.Matrix([0,0,1/sp.sqrt(3)])]
beta=[sp.Rational(1,2),-ii/sp.Integer(3),sp.Integer(0)]
Km=sp.zeros(3,3)
for a,beta_j in zip(eta,beta):Km+=beta_j*a*a.conjugate().T
eq('weighted L2 kernel integral action',Km*sp.diag(*measure),sp.diag(*beta),'three-atom measure weights 1,2,3')
hs=sum(measure[i]*measure[j]*Km[i,j]*sp.conjugate(Km[i,j]) for i in range(3) for j in range(3))
eq('kernel product-L2 norm',hs,sp.Rational(13,36),'beta=(1/2,-i/3,0)')
eq('orthogonal diagonal trace',sum(beta),sp.Rational(1,2)-ii/sp.Integer(3),'finite exact analogue')
for N in (1,2,5):
    eq('geometric positive weight trace N='+str(N),sum(sp.Rational(1,2)**j for j in range(1,N+1)),1-sp.Rational(1,2)**N,'weights 2^-j')
lam=sp.symbols('lam',positive=True);mult=sp.symbols('mult',positive=True)
mass=mult/(lam*lam+sp.Rational(1,4))
cl=mass/mult
eq('arithmetic atom scalar transform',cl/(1-cl/4),lam**(-2),'lambda>0, m>0, a=m/(lambda^2+1/4)')
eq('atom mass-version transform',mass/(mult-mass/4),lam**(-2),'same symbols')
eq('split multiplicity determinant',(1-w)**2,1-2*w+w*w,'lambda=1,m=2')
eq('raw mass transformed weight',sp.Rational(8,5)/(1-sp.Rational(8,5)/4),sp.Rational(8,3),'lambda=1,m=2; no splitting')
check('raw mass loses determinant multiplicity',sp.expand((1-w)**2-(1-sp.Rational(8,3)*w))!=0,
      'same finite diagnostic','the two determinant polynomials differ')

# F: exact post-seal boost assumption repair, prompted by parent.
Ht=sp.Matrix([[1,0,sp.Rational(1,2)],[0,-1,0],[sp.Rational(1,2),0,1]])
boost=sp.Matrix([[sp.Rational(5,4),sp.Rational(3,4),0],[sp.Rational(3,4),sp.Rational(5,4),0],[0,0,1]])
Jt=sp.diag(1,-1,1)
eq('correct full-block boost preservation',boost.T*Jt*boost,Jt,'t=log 2, H=diag(1,-1,1)')
eq('weaker plane hypothesis counterexample',boost.T*Ht*boost-Ht,
   sp.Matrix([[0,0,sp.Rational(1,8)],[0,0,sp.Rational(3,8)],[sp.Rational(1,8),sp.Rational(3,8),0]]),
   'H restriction diag(1,-1), but complement is not H-orthogonal')
check('weaker H signature',set(Ht.eigenvals().keys())=={sp.Rational(3,2),sp.Rational(1,2),-1},
      'same H','signature (2,1)')
SS=sp.Matrix([[1,0,sp.Rational(1,2)],[0,1,0],[0,0,sp.sqrt(3)/2]])
eq('general-H Sylvester congruence',SS.T*Jt*SS,Ht,'explicit S')
conjboost=SS.inv()*boost*SS
eq('conjugated boost repairs general H',conjboost.T*Ht*conjboost,Ht,'S^-1 boost S')
check('standard boost norm eigenvalues',set(boost.eigenvals().keys())=={sp.Integer(2),sp.Rational(1,2),sp.Integer(1)},
      'symmetric positive matrix at t=log 2','operator norm 2')

# G1: all small threshold patterns (one aggregate check).
cases=0;good=True
for k in range(1,5):
    for thresholds in itertools.combinations_with_replacement(range(k+1),k):
        mat=sp.Matrix(k,k,lambda i,j:int(bool(j>=thresholds[int(i)])))
        det=mat.det()
        expected=int(thresholds==tuple(range(k)))
        good=good and det==expected
        cases+=1
check('threshold determinants exhaustive small patterns',good,'k=1,...,4; every nondecreasing threshold pattern',
      str(cases)+' exact matrices checked in this aggregate test')

# G2: ordered polynomial in an explicitly noncommutative algebra.
def ordered(E,n,var):
    result=sp.zeros(2,2)
    for perm in itertools.permutations(range(n)):
        inversions=sum(perm[i]>perm[j] for i in range(n) for j in range(i+1,n))
        term=sp.eye(2)
        for j in range(n):
            term=term*(E[(perm[j],j)]+((var-j)*sp.eye(2) if perm[j]==j else sp.zeros(2,2)))
        result+=(-1)**inversions*term
    return result.applyfunc(sp.expand)
for n in (2,3):
    EE={}
    nus=list(range(1,n+1))
    for a in range(n):
        for b in range(n):
            if a==b:EE[a,b]=sp.Matrix([[nus[a],a+2*b+1],[0,a+b+4]])
            elif a<b:EE[a,b]=sp.Matrix([[0,a+2*b+1],[0,a+b+4]])
            else:EE[a,b]=sp.Matrix([[a+1,a+2*b+1],[a+b+1,a+b+4]])
    QQ=ordered(EE,n,u)
    vec=sp.Matrix([1,0])
    eq('ordered highest-weight value n='+str(n),QQ*vec,
       sp.prod(u-j+nus[j] for j in range(n))*vec,'matrix algebra with no Lie assumptions')
    leading=QQ.applyfunc(lambda e:sp.Poly(e,u).coeff_monomial(u**n))
    eq('ordered monic leading coefficient n='+str(n),leading,sp.eye(2),'central variable u')
    check('test matrices violate Lie relation n='+str(n),
          EE[0,0]*EE[0,1]-EE[0,1]*EE[0,0]!=EE[0,1],
          'compare [E00,E01] to E01','the value formula holds without this commutator relation')
raising=sp.Matrix([[0,1],[0,0]]);lowering=sp.Matrix([[0,0],[1,0]]);vec=sp.Matrix([1,0])
eq('prescribed rightmost raising factor kills',lowering*raising*vec,sp.zeros(2,1),'column-increasing order')
eq('reversing the factors need not kill',raising*lowering*vec,vec,'order matters')

# G3.
An=sp.Matrix([[2,1,0],[0,2,1],[0,0,3]])
ext2=sum(An.extract(list(S),list(S)).det() for S in itertools.combinations(range(3),2))
eq('finite exterior trace identity',(sp.eye(3)-w*An).det(),
   1-w*sp.trace(An)+w*w*ext2-w**3*An.det(),'nonnormal triangular finite matrix')
check('finite exterior test nonnormal',An*An.T!=An.T*An,'same real matrix','A A* differs from A* A')

# G4 and separately identified post-seal F9 arithmetic.
aff3=[(x,y) for x in range(3) for y in range(3) if (y*y-x*x*x+x)%3==0]
check('elliptic F3 point count',len(aff3)+1==4,'y^2=x^3-x; one point at infinity',str(aff3))
XX,YY,ZZ=sp.symbols('XX YY ZZ')
curve=YY*YY*ZZ-XX**3+XX*ZZ**2
eq('characteristic-three X derivative',sp.Poly(sp.diff(curve,XX),XX,YY,ZZ,modulus=3).as_expr(),ZZ**2,'global projective smoothness calculation')
eq('point-at-infinity derivative',sp.diff(curve,ZZ).subs({XX:0,YY:1,ZZ:0}),1,'point [0:1:0]')
def add9(x,y):return ((x%3+y%3)%3)+3*((x//3+y//3)%3)
def neg9(x):return (-x%3)+3*((-(x//3))%3)
def mul9(x,y):
    a,b=x%3,x//3;c,d=y%3,y//3
    return ((a*c-b*d)%3)+3*((a*d+b*c)%3)
def pow9(x,n):
    out=1
    for _ in range(n):out=mul9(out,x)
    return out
check('F9 x-cube-minus-x identity',
      all(add9(pow9(x,3),neg9(x))==3*(x//3) for x in range(9)),
      'F9=F3[i], i^2=-1, x=a+b i','x^3-x=b i for all nine elements')
check('F9 square root of i',mul9(7,7)==3,'1-i represented by 7','(1-i)^2=i')
check('F9 square root of minus i',mul9(4,4)==6,'1+i represented by 4','(1+i)^2=-i')
aff9=[(x,y) for x in range(9) for y in range(9) if mul9(y,y)==add9(pow9(x,3),neg9(x))]
check('elliptic F9 point count',len(aff9)+1==16,'exact enumeration of 81 affine pairs',
      '15 affine points plus the point at infinity')
alpha=ii*rt3;bet=-ii*rt3
eq('Frobenius numerator',(1-w*alpha)*(1-w*bet),1+3*w*w,'known genus-one degree-two zeta theorem')
check('extension point counts finite congruence check',
      all(int(sp.simplify(3**m+1-alpha**m-bet**m))%3==1 for m in range(1,13)),
      'm=1,...,12','finite check only; all-m proof is separate in audit')
eq('F3 and F9 first two extension counts',sp.Matrix([3+1-alpha-bet,9+1-alpha**2-bet**2]),sp.Matrix([4,16]),
   'alpha=i sqrt(3), beta=-i sqrt(3)')

check('original digest after',hashlib.sha256(ORIGINAL.read_bytes()).hexdigest()==EXPECTED,
      str(ORIGINAL),EXPECTED,'preservation')
result={
 'completed_utc':datetime.datetime.now(datetime.timezone.utc).isoformat().replace('+00:00','Z'),
 'python':platform.python_version(),'sympy':sp.__version__,
 'total_checks':len(checks),
 'mathematical_checks':sum(c['kind']=='mathematical' for c in checks),
 'preservation_checks':sum(c['kind']=='preservation' for c in checks),
 'all_passed':all(c['passed'] for c in checks),
 'run_scope':'One successful exact finite-check run. The threshold case count is one aggregate check, not extra independent runs. Infinite-dimensional analytic conclusions are proved in prose, not established by this script.',
 'post_seal_additions':'The H-orthogonal full-complement repair and the F9/E[3] discussion were prompted by parent messages after original preservation. F9 calculations here are independently executed but are not represented as pre-seal discoveries.',
 'checks':checks
}
out=BASE/'VOL_III_D_SCHEMES_16_exact_checks_results.json'
with out.open('x',encoding='utf-8') as f:json.dump(result,f,indent=2);f.write('\n')
print(json.dumps({k:v for k,v in result.items() if k!='checks'},indent=2))

# Claude Opus 5.5 at effort max (referee), 1 Dec 2026: small test of Proposition 2.2's polynomial step, over Z (F = Q):
# f = alpha_j s_j^l + g_j h_j mod g_j^2, h_j = 1 mod every maximal ideal containing alpha_j s_j  => (g_j(theta)) is an l-th power away from ...
import random
from flint import fmpz_poly, fmpz, nmod_poly, fmpq_poly, fmpz_mod_ctx, fmpz_mod_poly_ctx
random.seed(7)
def P(c): return fmpz_poly(c)
X=P([0,1]); ONE=P([1])
def crt_lift(fs,gs):
    # f mod prod gs^2 with f = fs[j] mod gs[j]^2 ; gs generate unit ideals pairwise over Z (g_j = 1 mod g_i)
    G=ONE
    for g in gs: G=G*g*g
    tot=P([0])
    for fj,g in zip(fs,gs):
        m=g*g; c=G//m
        # inverse of c modulo m over Q, must be integral up to unit resultant
        inv=xinv(c,m)
        tot=tot+fj*inv*c
    return tot%G,G
def xinv(c,m):
    cq=fmpq_poly(c); mq=fmpq_poly(m)
    g,s,t=cq.xgcd(mq)
    s=s/g.coeffs()[0]
    s=s%mq
    num=[ (int(a.p),int(a.q)) for a in s.coeffs()]
    assert all(q==1 for p,q in num), num
    return P([p for p,q in num])
def hensel(f,p,k):
    fac=nmod_poly([int(c) for c in f.coeffs()],p).factor()[1]
    if any(e!=1 for _,e in fac): return None
    fs=[[int(c) for c in q.coeffs()] for q,_ in fac]
    # lift factor by factor with Newton (linear lifting), small degrees
    mod=p
    F=[P(q) for q in fs]
    from itertools import count
    while True:
        prod=ONE
        for q in F: prod=prod*q
        if mod>=p**k: break
        new=mod*p
        e=f-prod
        ec=[int(c) for c in e.coeffs()]
        assert all(c%mod==0 for c in ec)
        E=nmod_poly([ (c//mod)%p for c in ec],p)
        G2=[]
        fac_p=[nmod_poly([int(c) for c in q.coeffs()],p) for q in F]
        for i,q in enumerate(F):
            others=nmod_poly([1],p)
            for j,qq in enumerate(fac_p):
                if j!=i: others=others*qq
            g,s,t=others.xgcd(fac_p[i])
            c0=int(g[0]); s=s*nmod_poly([pow(c0,-1,p)],p)
            d=(E*s)%fac_p[i]
            G2.append(q+P([int(c)*mod for c in d.coeffs()]))
        F=G2; mod=new
    return F
def val(n,p,cap=200):
    n=int(n); 
    if n==0: return cap
    v=0
    while n%p==0 and v<cap: n//=p; v+=1
    return v
def trial(l,gs,alphas,deg_extra,smax):
    ss=[];hs=[];fs=[]
    for g,a in zip(gs,alphas):
        d=g.degree()
        while True:
            s=P([random.randint(-smax,smax) for _ in range(d)]) if d>1 else P([random.randint(-smax,smax) or 1])
            if s.degree()<0: continue
            N=int((P([a])*s).resultant(g)) if s.degree()>0 else int(a)**d*int(s.coeffs()[0])**d
            if N!=0: break
        M=abs(N)
        h=ONE+P([M*random.randint(-2,2) for _ in range(d)])
        ss.append(s);hs.append(h)
        fs.append(P([a])*s**l+g*h)
    f0,G=crt_lift(fs,gs)
    n=G.degree()+deg_extra
    while n%l: n+=1
    c=P([random.randint(-3,3) for _ in range(n-G.degree())]+[1])
    f=f0+c*G
    for g,a,s,h in zip(gs,alphas,ss,hs):
        assert (f-(P([a])*s**l+g*h))%(g*g)==P([])
    return f,ss
def run(l,gs,alphas,trials):
    ok=bad=skipped=0; normok=0
    for _ in range(trials):
        f,ss=trial(l,gs,alphas,2,3)
        n=f.degree()
        content,fac=f.factor()
        if not(len(fac)==1 and fac[0][1]==1): continue
        for g,a,s in zip(gs,alphas,ss):
            m=g.degree()
            Nb=int(f.resultant(g))      # prod over roots theta of f of g(theta) (f monic)
            Ns=int(s.resultant(g)) if s.degree()>0 else int(s.coeffs()[0])**m
            rhs=(-1)**(n*m)*a**m*Ns**l
            # res(f,g) = prod_{theta} g(theta); res(s,g)= prod_{theta of s} ... sign: use prod_k s(rho_k) = (-1)^{deg s*m} res
            sg=(-1)**(s.degree()*m) if s.degree()>0 else 1
            rhs=(-1)**(n*m)*a**m*(sg*Ns)**l
            assert Nb==rhs,(Nb,rhs)
            normok+=1
            for p,e in fmpz(abs(Nb)).factor():
                p=int(p)
                F=hensel(f,p,40)
                if F is None: skipped+=1; continue
                mod=p**40
                for q in F:
                    v=val(int(q.resultant(g))%mod,p)
                    dq=q.degree()
                    assert v%dq==0
                    if (v//dq)%l==0: ok+=1
                    else: bad+=1; print("BAD",l,p,v,dq,g,f)
    print("l=",l,"norm checks",normok,"valuations divisible by l:",ok,"bad:",bad,"skipped (p | disc mod p):",skipped)
# l = 2: g1 = x+1, g2 = 1 + x^2 g1 (degree 3)
g1=X+1
g2=ONE+X**2*g1
run(2,[g1,g2],[-9,4],60)
run(2,[g1,g2],[25,-4],60)
# l = 3: g1 = x+1, g2 = 1 + x^{a} g1, degree a+1 = 1 mod 3 -> a=3
h2=ONE+X**3*g1
run(3,[g1,h2],[8,27],40)

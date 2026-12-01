"""Lubin--Tate Smith certificate: exact finite checks of the comparison matrices.
GPT-6 Astra (OpenAI), ChatGPT Pro mode, 30 November 2026.
Adapted by the primary reviewer from this run's formal-audit implementation.
These checks follow proof exposure; they are not a separate blind reconstruction.
No third-party code has been copied. All arithmetic in the lattice checks is exact.
"""
from fractions import Fraction
from itertools import product
import json, hashlib, time
from pathlib import Path
import sympy as sp


def vp(x,p):
    x=Fraction(x)
    if not x:return float('inf')
    a,b=abs(x.numerator),x.denominator;n=0
    while a%p==0:a//=p;n+=1
    while b%p==0:b//=p;n-=1
    return n

class EF:
    """Q[pi]/E(pi), with E a monic Eisenstein polynomial at p."""
    def __init__(self,p,low):
        self.p=p;self.low=tuple(Fraction(c) for c in low);self.e=len(low)
        self.zero=(Fraction(0),)*self.e
        self.one=(Fraction(1),)+(Fraction(0),)*(self.e-1)
        self.x=sp.Symbol('x')
        self.poly=self.x**self.e+sum(sp.Rational(c.numerator,c.denominator)*self.x**i for i,c in enumerate(self.low))
        self.invs={}
    def const(self,c):return (Fraction(c),)+(Fraction(0),)*(self.e-1)
    def add(self,a,b):return tuple(x+y for x,y in zip(a,b))
    def neg(self,a):return tuple(-x for x in a)
    def sub(self,a,b):return self.add(a,self.neg(b))
    def mul(self,a,b):
        v=[Fraction(0)]*(2*self.e-1)
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b):
                    if y:v[i+j]+=x*y
        for i in range(len(v)-1,self.e-1,-1):
            t=v[i]
            if t:
                for j,c in enumerate(self.low):v[i-self.e+j]-=t*c
        return tuple(v[:self.e])
    def power(self,a,n):
        if n<0:return self.power(self.inv(a),-n)
        out=self.one
        while n:
            if n&1:out=self.mul(out,a)
            a=self.mul(a,a);n//=2
        return out
    def inv(self,a):
        if a in self.invs:return self.invs[a]
        aa=sum(sp.Rational(c.numerator,c.denominator)*self.x**i for i,c in enumerate(a))
        ip=sp.Poly(sp.invert(aa,self.poly,self.x),self.x)
        out=tuple(Fraction(ip.nth(i)) for i in range(self.e))
        assert self.mul(a,out)==self.one
        self.invs[a]=out
        return out
    def val(self,a):return min(self.e*vp(c,self.p)+i for i,c in enumerate(a))
    def pi(self):return (Fraction(0),Fraction(1))+(Fraction(0),)*(self.e-2)


def matmul(F,A,B):
    n=len(A);C=[[F.zero for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for k in range(n):
            if A[i][k]!=F.zero:
                for j in range(n):
                    if B[k][j]!=F.zero:C[i][j]=F.add(C[i][j],F.mul(A[i][k],B[k][j]))
    return C

def identity(F):return [[F.one if i==j else F.zero for j in range(F.e)] for i in range(F.e)]

def gaussian_smith_values(F,M):
    """DVR row/column operations; choose a minimum-valued pivot at each step.
    Schur elimination is integral because every pivot is a minimum in its block.
    Returned valuations are relative exponents, even when negative initially.
    """
    M=[row[:] for row in M];out=[];n=len(M)
    for k in range(n):
        value,i,j=min((F.val(M[i][j]),i,j) for i in range(k,n) for j in range(k,n))
        assert value!=float('inf')
        M[k],M[i]=M[i],M[k]
        for row in M:row[k],row[j]=row[j],row[k]
        out.append(value);pinv=F.inv(M[k][k])
        for i in range(k+1,n):
            if M[i][k]==F.zero:continue
            ratio=F.mul(M[i][k],pinv)
            assert F.val(ratio)>=0
            for j in range(k+1,n):M[i][j]=F.sub(M[i][j],F.mul(ratio,M[k][j]))
            M[i][k]=F.zero
    assert out==sorted(out)
    return out


def lattice_check(p,e,f,i,low):
    F=EF(p,low)
    # Multiplication by a^{-1}: a^e + sum low[j] a^j=0.
    ai=[F.const(-low[j+1]/Fraction(low[0])) for j in range(e-1)]+[F.const(-1/Fraction(low[0]))]
    Tinv=[[F.zero for _ in range(e)] for _ in range(e)]
    for r in range(e):Tinv[r][0]=ai[r]
    for j in range(1,e):Tinv[j-1][j]=F.one
    G=identity(F);b=p**i;bs=[]
    while b<e:
        bs.append(b);c=F.power(F.pi(),b)
        fac=[[F.sub(F.one if r==s else F.zero,F.mul(c,Tinv[r][s])) for s in range(e)] for r in range(e)]
        G=matmul(F,G,fac);b*=p**f
    got=gaussian_smith_values(F,G)
    ds=[];S=0;j=1;b=p**i
    while e-S-j*b>0:
        ds.append(e-S-j*b);S+=b;j+=1;b*=p**f
    expected=sorted([-d for d in ds]+[0]*(e-2*len(ds))+ds)
    assert got==expected,(p,e,f,i,low,got,expected)
    return {'p':p,'e':e,'f':f,'factor_i':i,'E_low':low,'retained_b':bs,'exponents':got,'status':'exact finite check passed'}


if __name__ == '__main__':
    import argparse
    parser=argparse.ArgumentParser();parser.add_argument('--output',required=True);args=parser.parse_args()
    cases=[(2,2,1,1,[2,0]),(2,3,1,1,[2,0,0]),(2,4,1,1,[2,2,0,0]),
      (2,5,1,1,[2,0,2,0,0]),(2,6,1,1,[2,2,0,0,2,0]),
      (2,7,2,1,[2,0,0,2,0,0,0]),(2,7,2,2,[2,0,0,2,0,0,0]),
      (2,11,1,1,[2,0,2,0,0,0,0,0,0,0,0]),
      (3,3,1,1,[3,0,0]),(3,4,1,1,[3,3,0,0]),
      (3,7,1,1,[3,0,0,3,0,0,0]),(3,10,1,1,[3,0,3,0,0,0,0,0,0,0]),
      (5,6,1,1,[5,0,0,0,0,0])]
    rows=[lattice_check(*case) for case in cases]
    out={'program':'Lubin--Tate Smith certificate','identity':'GPT-6 Astra (OpenAI), ChatGPT Pro mode, 30 November 2026','method':'Exact rational arithmetic in Eisenstein number fields and minimum-valuation Smith pivots','scope':'Finite corroboration after proof exposure; infinite product tails are handled by the printed proof','cases':rows,'all_passed':True,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    Path(args.output).write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'cases':len(rows),'all_passed':True}))

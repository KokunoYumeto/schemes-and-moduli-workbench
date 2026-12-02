# Claude Opus 5.5 at effort max (referee): explicit instance of Prop 2.2 for l=2, F=Q(i), S={1+i}, r=0, N=1 (t=1, g=x+1, alpha=1), n=4.
def mul(a,b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def add(a,b): return (a[0]+b[0],a[1]+b[1])
def sub(a,b): return (a[0]-b[0],a[1]-b[1])
def pw(a,n):
    r=(1,0)
    for _ in range(n): r=mul(r,a)
    return r
def val(a):
    if a==(0,0): return 10**6
    v=0
    while True:
        # divide by 1+i: a/(1+i) = a(1-i)/2
        t=mul(a,(1,-1))
        if t[0]%2 or t[1]%2: return v
        a=(t[0]//2,t[1]//2); v+=1
w=(1,1)
tau=pw(w,13); s=add((1,0),tau)
d=pw(w,20)
Ns=s[0]**2+s[1]**2
from math import gcd
assert gcd(s[0],s[1])==1
# Z[i]/(s) = Z/Ns : i = -s0/s1
I=(-s[0]*pow(s[1],-1,Ns))%Ns
tonum=lambda a:(a[0]+a[1]*I)%Ns
k=((tonum(d)-4)*pow(tonum(pw(w,16)),-1,Ns))%Ns
b=mul(pw(w,16),(k,0))
c=sub(add(add((1,0),b),d),mul(s,s))
print("s =",s,"N(s) =",Ns,"\nf = x^4 + b x^2 + c x + d, b,c,d =",b,c,d)
print("valuations at 1+i of b,c,d:",val(b),val(c),val(d),"(needed >=10 (strict for reduction),15,20)")
# f(-1) = 1+b-c+d = s^2 ; f'(-1) = -4 -2b + c  = 1 mod s
fm1=add(sub(add((1,0),b),c),d); assert fm1==mul(s,s)
dm1=add(sub((-4,0),add(b,b)),c); print("f(-1) = s^2: ok;  f'(-1) mod s =",tonum(dm1))
# find degree-one primes w | p = 1 mod 4 with a simple root rho of f and rho+1 non-square, and check squareness pattern at primes over 2-power etc.
def isprime(n):
    if n<2: return False
    q=2
    while q*q<=n:
        if n%q==0: return False
        q+=1
    return True
found=[]; 
for p in range(5,400):
    if p%4!=1 or not isprime(p) or Ns%p==0: continue
    ii=next(z for z in range(2,p) if z*z%p==p-1)
    for sg in (ii,p-ii):
        B=(b[0]+b[1]*sg)%p; C=(c[0]+c[1]*sg)%p; Dd=(d[0]+d[1]*sg)%p
        for r in range(p):
            if (pow(r,4,p)+B*r*r+C*r+Dd)%p==0 and (4*pow(r,3,p)+2*B*r+C)%p!=0:
                if pow((r+1)%p,(p-1)//2,p)==p-1: found.append((p,sg,r))
print("degree-one places where beta=theta+1 is a non-square unit (so beta is not a square in L):",found[:6])

#!/usr/bin/env python3
"""Independently expand the eight coefficients used in the theta bivector proof.
Run from the workbench: python3 programs/check_theta_bivector_eight_coefficients.py
Expected output: eight coefficients verified exactly over F_2.
This is a coefficient certificate, not a proof of the geometric theorem.
"""
from itertools import product
import sympy as S
A=S.symbols('a b c d'); W=S.symbols('w_a w_b w_c w_d'); T=S.symbols('t_a t_b t_c t_d'); E=S.symbols('eta_a eta_b eta_c eta_d')
U={(i,j):S.Symbol('u_'+str(i)+str(j)) for i in range(4) for j in range(4) if i!=j}
variables=(*A,*W,*T,*U.values(),*E)
pts=list(product(range(3),repeat=2)); ds=[(1,0),(0,1),(1,1),(1,2)]
def add(a,b):return ((a[0]+b[0])%3,(a[1]+b[1])%3)
def neg(a):return ((-a[0])%3,(-a[1])%3)
def direction(a):return next(i for i,d in enumerate(ds) if a==d or a==neg(d))
def mon(indices):
 e=[0]*9
 for i in indices:e[i]+=1
 return tuple(e)
def q(mid,i):return [pts.index(add(mid,ds[i])),pts.index(add(mid,neg(ds[i])))]
def m(i,j):
 x=pts.index(neg(add(pts[i],pts[j])))
 return (1 if i==j else A[direction(add(pts[i],neg(pts[j])))]),x

def coefficient(row,col,target):
 val=0
 for i in range(9):
  left,x=m(row,i)
  for j in range(9):
   if i==j:continue
   right,y=m(j,col);mid=neg(add(pts[i],pts[j]));di=direction(add(pts[i],neg(pts[j])))
   terms=[(W[di],[pts.index(mid)]*2)]+[(T[di] if h==di else U[di,h],q(mid,h)) for h in range(4)]
   for b,xx in terms:
    if mon([x,y]+xx)==target:val+=left*b*right
 for h in range(4):
  if mon([row,row]+q(pts[col],h))==target:val+=E[h]
  if mon([col,col]+q(pts[row],h))==target:val+=E[h]
 return S.Poly(val,*variables,modulus=2).as_expr()
a,b,c,d=A
checks=[(0,3,[0,3,6,6],W[0]+a*a*T[0]),(0,3,[3,3,3,6],a*a*W[0]+a*T[0]+E[0]),(0,3,[0,3,7,8],U[0,1]+d*d*U[2,0]+c*c*U[3,0]),(0,4,[1,3,8,8],b*b*W[0]+a*a*W[1]+c*c*U[2,3]),(0,1,[2,7,7,7],a*b*W[0]+a*d*U[1,2]+b*d*W[3]),(0,3,[2,4,7,8],c*c*(T[1]+T[3])+b*b*U[2,1]+d*d*U[2,3])]
for row,col,xs,expected in checks:
 got=coefficient(row,col,mon(xs))
 assert S.Poly(got-expected,*variables,modulus=2).is_zero,(row,col,xs,got,expected)
subs={**{T[i]:1 for i in range(4)},**{W[i]:A[i]**2 for i in range(4)},**{E[i]:A[i]**4+A[i] for i in range(4)},**{v:0 for v in U.values()}}
for xs,expected in [([3,3,5,7],b**3*d+c**3*d+d**4+d),([2,5,7,7],a*a*b*b+c*d)]:
 got=coefficient(0,3,mon(xs)).subs(subs)
 assert S.Poly(got-expected,*A,modulus=2).is_zero,(xs,got,expected)
print('eight coefficients verified exactly over F_2')

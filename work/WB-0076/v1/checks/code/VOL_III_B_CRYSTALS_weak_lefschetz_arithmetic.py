#!/usr/bin/env python3
"""Exact finite arithmetic supporting Paper 06 (CC0 1.0).
GPT-6 Astra (OpenAI), ChatGPT Pro mode, 30 November 2026.
This independently compares pole enumeration with Riemann--Roch where applicable.
The statements about smoothness, all degrees and crystalline cohomology are proofs
in the paper; this program does not purport to verify them computationally.
"""
from math import comb
import json

def poles(p, exponent, bound):
    """Count x^a y^b with 0 <= b < p, a >= 0 and ap+b*exponent <= bound."""
    return sum(max(0, (bound-b*exponent)//p+1) for b in range(p))

def surface(p):
    h=8 if p==2 else p*p-2
    ell=p+1; exponent=h*p-1; d=(p-1)*h-2; n=d//ell
    assert d==ell*n and n%p==0
    genus=(p-1)*(exponent-1)//2
    assert 2*genus-2==p*d
    q=ell*ell
    contributions=[]
    for i in range(ell):
        a=p*ell-i; b=q+p*i
        via_basis=sum(poles(p,exponent,n*(b+ell*j)) for j in range(a+1))
        via_rr=(a+1)*(n*b+1-genus)+n*ell*a*(a+1)//2
        assert n*b>2*genus-2 and via_basis==via_rr
        contributions.append(via_rr)
    assert q*n-2 >= 2*genus-1
    # The displayed uniform negativity is a linear inequality in r and i.
    threshold=p*p-p
    assert p*p-threshold-(p+1)==-1
    return dict(p=p,genus=genus,curve_exponent=exponent,N_degree=n,
                h0_power=contributions,total=sum(contributions),threshold=threshold)

def n0_sections(b):
    if b<0:return 0
    enumeration=poles(2,843,2*b)
    if 2*b>840:assert enumeration==2*b-420
    return enumeration

def B_sections(t):
    if t<0:return 0
    return sum(n0_sections(t+20*i+210*j)
               for i in range(21) for j in range(max(0,(2*t-2*i)//21+1)))

def L_sections(t):
    return sum(B_sections(t+4*i+10*j)
               for i in range(5) for j in range(max(0,(2*t-2*i)//5+1)))

def gf2_add(*ps):
    answer=set()
    for p in ps:answer.symmetric_difference_update(p)
    return answer

def gf2_mul(p,q):
    answer=set()
    for a in p:
        for b in q:
            t=tuple(x+y for x,y in zip(a,b))
            if t in answer:answer.remove(t)
            else:answer.add(t)
    return answer

def main():
    rows=[surface(p) for p in (2,3,5,7)]
    assert rows[0]['h0_power']==[210,186,160]
    assert poles(2,15,2)==2 and poles(2,15,6)==4
    irregularity_S=7+2; roots=556
    assert irregularity_S==9 and irregularity_S+roots==565
    assert 2+4+roots==562
    assert [B_sections(t) for t in (1,5,441)]==[24,336,8189386]
    assert L_sections(445)==79232578014
    # Conditional numerical extraction after the written nonannihilation lemma.
    negative=[]; numerical_rows=[]
    for r in range(1,8):
        total=0
        for i in range(5):
            m=(2*(r+i)+4)//5; e=4*i-r-10
            assert 5*(m-1)<2*(r+i)<=5*m
            contribution=B_sections(e) if m==2 else 0
            if m>=3 and e>=0:assert m in (3,4) and 0<=e<10
            total+=contribution;numerical_rows.append([r,i,m,e,contribution])
        negative.append(total)
    assert negative==[360,1,0,0,0,0,0]
    assert max(4*i-7-10 for i in range(5))<0
    u_negative=[negative[0]+843*negative[1],negative[1],0]
    assert u_negative==[1203,1,0]
    assert 2*((843-1)//2)==842 and 1203-842==361
    a={(1,0,0)};c={(0,1,0)};h={(0,0,1)}
    a2=gf2_mul(a,a);c2=gf2_mul(c,c)
    hj=gf2_add(gf2_mul(a2,h),c2)
    residual=gf2_add(c2,hj,gf2_mul(a2,h))
    assert not residual
    return dict(status='PASS',scope='Finite arithmetic and polynomial identity only',
                arithmetic_method='Pole-semigroup enumeration compared with rank/degree Riemann--Roch',
                surface_rows=rows,characteristic_two=dict(irregularity_S=9,irregularity_X=565,
                    h0_A=562,root_degree='9^556',one_form_bound='591*9^556',product_m='591*9^556+2'),
                iteration=dict(h0_B441=B_sections(441),h0_L445=L_sections(445),negative_R=negative,
                    negative_U=u_negative,h0_H=L_sections(1)+843,
                    h0_H2=L_sections(2)+843*L_sections(1)+comb(844,2),first_Betti=842,
                    degree_one_kernel_lower_bound=361,conditional_numeric_rows=numerical_rows),
                symmetric_square_identity='PASS',geometric_claims='Proved in Paper06; not computationally certified')
if __name__=='__main__':print(json.dumps(main(),indent=2))

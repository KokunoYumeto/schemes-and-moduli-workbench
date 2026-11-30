#!/usr/bin/env python3
"""Exact finite Hopf-algebra check for Paper XX, using no external libraries.

R_m=F2[e,x_1,...,x_m]/(e^2,e*x_i,x_i^2). A monomial is a
squarefree set of x-indices or the symbol e. Elements are frozensets of
monomials with coefficient1. This is a fresh scoped implementation of
the finite example; it is not a certificate for the general theorems.
"""
from itertools import product
from pathlib import Path
from datetime import datetime,timezone
import argparse,hashlib,json

E='e'
ONE=frozenset({frozenset()})
ZERO=frozenset()
def basis(m):return [frozenset(j for j in range(m) if mask>>j&1) for mask in range(1<<m)]+[E]
def add(a,b):return a^b
def monomial_product(a,b):
    if a==E:return E if b==frozenset() else None
    if b==E:return E if a==frozenset() else None
    return None if a&b else a|b
def mul(a,b):
    result=set()
    for x in a:
        for y in b:
            z=monomial_product(x,y)
            if z is not None:
                if z in result:result.remove(z)
                else:result.add(z)
    return frozenset(result)
def substitute(a,images):
    result=ZERO
    for monomial in a:
        value=frozenset({E}) if monomial==E else ONE
        if monomial!=E:
            for j in monomial:value=mul(value,images[j])
        result=add(result,value)
    return result
def all_elements(m):
    b=basis(m)
    return [frozenset(x for i,x in enumerate(b) if mask>>i&1) for mask in range(1<<len(b))]
def variable(j):return frozenset({frozenset({j})})
def rank_f2(columns,m):
    b=basis(m);pivots={}
    for c in columns:
        v=sum(1<<i for i,z in enumerate(b) if z in c)
        while v:
            j=v.bit_length()-1
            if j in pivots:v^=pivots[j]
            else:pivots[j]=v;break
    return len(pivots)

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--record',type=Path,required=True);args=parser.parse_args()
    assert not args.record.exists(),'Use a new record name for a new execution.'
    elements=all_elements(1);x=variable(0);eps=frozenset({E})
    delta=lambda a:substitute(a,[add(variable(0),variable(1))])
    assert len(elements)==8 and len(basis(1))==3 and len(basis(2))==5
    for a,b,c in product(elements,repeat=3):assert mul(mul(a,b),c)==mul(a,mul(b,c))
    for a,b in product(elements,repeat=2):
        assert delta(mul(a,b))==mul(delta(a),delta(b))
        assert delta(add(a,b))==add(delta(a),delta(b))
    assert delta(ONE)==ONE
    for a in elements:
        left=substitute(delta(a),[add(variable(0),variable(1)),variable(2)])
        right=substitute(delta(a),[variable(0),add(variable(1),variable(2))])
        assert left==right
        assert substitute(delta(a),[ZERO,x])==a
        assert substitute(delta(a),[x,ZERO])==a
        assert substitute(delta(a),[x,x])==substitute(a,[ZERO])
    image={mul(eps,a) for a in elements};kernel={a for a in elements if mul(eps,a)==ZERO}
    assert len(image)==2 and len(kernel)==4 and image<kernel
    # For the trivial right G-torsor, beta sends (x_left,x_right) to(x,x+t).
    beta=lambda a:substitute(a,[variable(0),add(variable(0),variable(1))])
    tensor_elements=all_elements(2)
    assert all(beta(beta(a))==a for a in tensor_elements)
    canonical_rank=rank_f2([beta(frozenset({z})) for z in basis(2)],2)
    assert canonical_rank==5
    record={'executed_at':datetime.now(timezone.utc).isoformat(),'status':'PASS','arithmetic':'exactF2; nofloatingpoint',
     'program_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
     'basis_B':['1','x','epsilon'],'basis_B_tensor_A_B':['1','x','t','xt','epsilon'],
     'associativity_triples':512,'coproduct_multiplicativity_pairs':64,'coproduct_additivity_pairs':64,
     'coassociativity_elements':8,'each_counit_law_elements':8,'antipode_law_elements':8,
     'epsilon_image_cardinality':2,'epsilon_kernel_cardinality':4,
     'nonflatness_witness':'epsilon*x=0, butxdoesnotlieinepsilon*B; kernel/imagefornilpotentbaseactiondiffer.',
     'canonical_beta_rank_F2':canonical_rank,'canonical_beta_involution_elements':32,
     'scope':'Finite dual-number Hopf example and its trivial torsor only. General quotient,descent,Hopf-classificationandalpha_presultsrequiretheirwrittenproofs.',
     'model':'GPT-6 Astra(OpenAI),ChatGPT Pro mode;effort not exposed.'}
    args.record.parent.mkdir(parents=True,exist_ok=True)
    with args.record.open('x') as f:json.dump(record,f,indent=2);f.write('\n')
    print(json.dumps(record,indent=2))
if __name__=='__main__':main()

#!/usr/bin/env python3
"""Recompute the eight coefficients used in the cubic GL8 proof, over F2.

Standard library only. Polynomials are sets of monomials; cancellation is XOR.
This verifies the coefficient arithmetic, not the surrounding mathematical proof.
CC0 1.0. GPT-6 Astra Pro, effort not surfaced, /root/block.
"""
from pathlib import Path
import hashlib
import json

POINTS = [(i // 3, i % 3) for i in range(9)]
DIRS = [(1, 0), (0, 1), (1, 1), (1, 2)]
LABELS = 'abcd'
NAMES = ['x'+str(i) for i in range(9)] + list(LABELS)
NAMES += ['w_'+i for i in LABELS] + ['t_'+i for i in LABELS]
NAMES += ['u_'+i+j for i in LABELS for j in LABELS if i != j]
NAMES += ['eta_'+i for i in LABELS]
N = len(NAMES)
ZERO = set()
ONE = {tuple([0]*N)}

def var(name):
    v = [0]*N
    v[NAMES.index(name)] = 1
    return {tuple(v)}

def add(*polys):
    out = set()
    for p in polys:
        out.symmetric_difference_update(p)
    return out

def mul(*polys):
    out = ONE
    for p in polys:
        nxt = set()
        for u in out:
            for v in p:
                w = tuple(a+b for a,b in zip(u,v))
                if w in nxt:
                    nxt.remove(w)
                else:
                    nxt.add(w)
        out = nxt
    return out

def sq(p):
    return {tuple(2*a for a in u) for u in p}

def index(p):
    return 3*(p[0] % 3) + p[1] % 3

def direction(p):
    for d,q in enumerate(DIRS):
        if index(p) in (index(q),index((-q[0],-q[1]))):
            return d
    raise ValueError(p)

x = [var('x'+str(i)) for i in range(9)]
a = [var(i) for i in LABELS]
w = [var('w_'+i) for i in LABELS]
t = [var('t_'+i) for i in LABELS]
eta = [var('eta_'+i) for i in LABELS]

def q(center,d):
    v = DIRS[d]
    return mul(x[index((center[0]+v[0],center[1]+v[1]))],
               x[index((center[0]-v[0],center[1]-v[1]))])

def matrices(equal_t=False):
    M = [[ZERO for _ in POINTS] for _ in POINTS]
    B = [[ZERO for _ in POINTS] for _ in POINTS]
    C = []
    ww = [sq(z) for z in a] if equal_t else w
    tt = [ONE]*4 if equal_t else t
    ee = [add(sq(sq(z)),z) for z in a] if equal_t else eta
    for i,r in enumerate(POINTS):
        C.append(add(*(mul(ee[d],q(r,d)) for d in range(4))))
        for j,s in enumerate(POINTS):
            if i == j:
                M[i][j] = x[i]
                continue
            d = direction((r[0]-s[0],r[1]-s[1]))
            center = (-r[0]-s[0],-r[1]-s[1])
            M[i][j] = mul(a[d],x[index(center)])
            pieces = [mul(ww[d],sq(x[index(center)])),mul(tt[d],q(center,d))]
            if not equal_t:
                pieces += [mul(var('u_'+LABELS[d]+LABELS[e]),q(center,e))
                           for e in range(4) if e != d]
            B[i][j] = add(*pieces)
    return M,B,C

def coefficient(entry,monomial,equal_t=False):
    M,B,C = matrices(equal_t)
    i,j = entry
    value = add(*(mul(M[i][r],B[r][s],M[s][j]) for r in range(9) for s in range(9)),
                mul(sq(x[i]),C[j]),mul(C[i],sq(x[j])))
    exp = [0]*9
    for k,power in monomial.items():
        exp[k] = power
    return {tuple([0]*9)+v[9:] for v in value if list(v[:9]) == exp}

u = lambda i,j: var('u_'+i+j)
tests = [
 ((0,3),{0:1,3:1,6:2},False,add(w[0],mul(sq(a[0]),t[0]))),
 ((0,3),{3:3,6:1},False,add(mul(sq(a[0]),w[0]),mul(a[0],t[0]),eta[0])),
 ((0,3),{0:1,3:1,7:1,8:1},False,add(u('a','b'),mul(sq(a[3]),u('c','a')),mul(sq(a[2]),u('d','a')))),
 ((0,4),{1:1,3:1,8:2},False,add(mul(sq(a[1]),w[0]),mul(sq(a[0]),w[1]),mul(sq(a[2]),u('c','d')))),
 ((0,1),{2:1,7:3},False,add(mul(a[0],a[1],w[0]),mul(a[0],a[3],u('b','c')),mul(a[1],a[3],w[3]))),
 ((0,3),{2:1,4:1,7:1,8:1},False,add(mul(sq(a[2]),add(t[1],t[3])),mul(sq(a[1]),u('c','b')),mul(sq(a[3]),u('c','d')))),
 ((0,3),{3:2,5:1,7:1},True,add(mul(a[1],sq(a[1]),a[3]),mul(a[2],sq(a[2]),a[3]),sq(sq(a[3])),a[3])),
 ((0,3),{2:1,5:1,7:2},True,add(mul(sq(a[0]),sq(a[1])),mul(a[2],a[3]))),
]

records=[]
for number,(entry,monomial,equal_t,expected) in enumerate(tests,1):
    actual = coefficient(entry,monomial,equal_t)
    assert actual == expected, (number, actual, expected)
    records.append({'number':number,'entry':entry,'x_monomial':monomial,
        'equal_t_substitution':equal_t,'coefficient_terms':[list(e) for e in sorted(actual)],
        'expected_equals_recomputed':True})
result={'field':'F2','arithmetic':'sets of exponent tuples; XOR addition',
    'variables':NAMES,'equal_t_substitution':'t_i=1,u_ij=0,w_i=a_i^2,eta_i=a_i^4+a_i',
    'scope':'Eight exact coefficient identities; the hand proof supplies the other deductions.',
    'checks':records}
dest=Path(__file__).resolve().parents[1]/'certificates'/'theta_bivector_eight_coefficients.json'
dest.write_text(json.dumps(result,indent=2)+'\n')
print('Eight independently expanded coefficient identities verified.')
print('sha256:',hashlib.sha256(dest.read_bytes()).hexdigest())

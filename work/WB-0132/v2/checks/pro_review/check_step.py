"""Run with Python 3.12 and cypari 2.5.7 (PARI 2.15.4).

Print the first 60 examples in each deterministic family. Relatively prime
rational norms are a sufficient test of the derivative condition at 5s.
"""
import csv
import itertools
import math
import sys
from cypari import pari

def in_span(columns, target):
    """Linear dependence in an elementary abelian 2-group, as bit vectors."""
    pivots = {}
    for column in columns:
        while column:
            bit = column.bit_length()
            if bit not in pivots:
                pivots[bit] = column
                break
            column ^= pivots[bit]
    while target:
        pivot = pivots.get(target.bit_length())
        if pivot is None:
            return False
        target ^= pivot
    return True

def class_bits(ideal):
    exponents = pari.bnfisprincipal(field, ideal, 0)
    return sum((int(exponents[i]) % 2) << i for i in even_indices)

def candidates():
    for bound in itertools.count(1):
        for i in range(-bound, bound + 1):
            for j in range(-bound, bound + 1):
                if max(abs(i), abs(j)) == bound:
                    yield i, j

pari('setrand(20261202)')
pari('F=nfinit(y^2-y+9)')
pari('w=Mod(y,F.pol)')
pari('s=1+2*w')
base = pari('bnfinit(F,1)')
assert int(pari.bnfcertify(base)) == 1
assert str(base.bnf_get_cyc()) == '[2]'
assert list(map(int, pari.bnfisprincipal(base, pari.idealprimedec(base, 5)[0], 0))) == [1]
assert list(map(int, pari.bnfisprincipal(base, pari.idealprimedec(base, 2)[0], 0))) == [0]

writer = csv.writer(sys.stdout, delimiter='\t', lineterminator='\n')
writer.writerow(['family','b_const','b_w','absolute_polynomial','class_group','nonsquare'])
for family in ('constrained','control'):
    seen = set()
    for i, j in candidates():
        pari(f'b={i}+({j})*w')
        # f(X)=X^2+8aX+64b. For the first family f(-1)=5s^2;
        # the control adds 8 to a, leaving the reduction of f(8X)/64 intact.
        pari('a=(1+64*b-5*s^2)/8' + ('+8' if family == 'control' else ''))
        if math.gcd(int(pari('norm(8*a-2)')), int(pari('norm(5*s)'))) != 1:
            continue
        if int(pari('polisirreducible(subst(lift( (x^2+a*x+b) ), y, ffgen(Mod(1,2)*(y^2+y+1))))')) != 1:
            continue
        pol = pari('polredabs(rnfequation(F,x^2+8*a*x+64*b))')
        if str(pol) in seen:
            continue
        field = pari.bnfinit(pol, 1)
        assert int(pari.bnfcertify(field)) == 1
        two = pari.idealprimedec(field, 2)
        assert len(two) == 1 and int(two[0][2]) == 1 and int(two[0][3]) == 4
        invariants = list(map(int,field.bnf_get_cyc()))
        even_indices = [idx for idx, d in enumerate(invariants) if d % 2 == 0]
        at_five = pari.idealprimedec(field, 5)
        target = 0
        for prime in at_five:
            e = int(prime[2])
            assert e % 2 == 0
            if (e // 2) % 2:
                target ^= class_bits(prime)
        survives = not in_span([class_bits(P) for P in two], target)
        if family == 'constrained':
            assert survives
        writer.writerow([family, i,j,str(pol),str(invariants),int(survives)])
        sys.stdout.flush()
        seen.add(str(pol))
        if len(seen) == 60:
            break

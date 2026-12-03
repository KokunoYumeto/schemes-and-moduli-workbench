"""Independent characteristic-two expansion of the normalized 9 by 9 theta tensor.

Run with Python 3. Each coefficient is the set of its surviving parameter
monomials. Symmetric difference adds polynomials with coefficients in F_2.
"""
from collections import Counter, defaultdict
from itertools import permutations
from math import isqrt

directions = dict(a=3, b=1, c=4, d=5)
points = range(9)

def combine(i, j, sign=1):
    return 3 * ((i // 3 + sign * (j // 3)) % 3) + (i + sign * j) % 3

def minus(i):
    return combine(0, i, -1)

labels = {point: letter for letter, d in directions.items() for point in (d, minus(d))}

def linear_entry(i, j):
    return minus(combine(i, j)), labels.get(combine(i, j, -1), '')

def quadratic_entries(i, j):
    if i == j:
        return
    center = minus(combine(i, j))
    direction = labels[combine(i, j, -1)]
    yield (center, center), 'w' + direction
    for label, shift in directions.items():
        coeff = 't' + direction if label == direction else 'u' + direction + label
        yield (combine(center, shift), combine(center, shift, -1)), coeff

def expansion(i, j, square_term=True, specialize=False):
    result = defaultdict(set)

    def add(coords, params):
        factors = sorted(p for p in params if p)
        alternatives = [factors]
        if specialize:
            # t_i=1, w_i=a_i^2, u_ij=0, eta_i=a_i^4+a_i.
            if any(p.startswith('u') for p in factors):
                return
            alternatives = [[]]
            for p in factors:
                if len(p) == 1:
                    choices = [[p]]
                else:
                    a = p[-1]
                    choices = {'w': [[a, a]], 't': [[]], 'e': [[a] * 4, [a]]}[p[0]]
                alternatives = [left + right for left in alternatives for right in choices]
        for factors in alternatives:
            key = tuple(sorted(coords))
            result[key].symmetric_difference_update({tuple(sorted(factors))})
    for k in points:
        x, a = linear_entry(i, k)
        for l in points:
            y, b = linear_entry(l, j)
            for pair, symbol in quadratic_entries(k, l):
                add((x, y) + pair, (a, symbol, b))
    for left, right in [(i, j), (j, i)]:
        for label, shift in directions.items():
            add((left, left, combine(right, shift), combine(right, shift, -1)), ('e' + label,))
    if square_term:
        for pair, symbol in quadratic_entries(i, j):
            add(pair + pair, (symbol, symbol))
    return {k: v for k, v in result.items() if v}


def monomials(expr):
    return {tuple(sorted(term.split())) for term in expr.split('+')}

def output(case):
    i, j, coords, expected, special = case
    coefficients = expansion(i, j, square_term=False, specialize=special)
    got = coefficients[tuple(sorted(coords))]
    assert got == monomials(expected), (got, expected)
    return f'{i},{j} {coords}: ' + ' + '.join(' '.join(t) for t in sorted(got))

examples = [
    (0, 3, (0,3,6,6), 'wa+a a ta', False),
    (0, 3, (3,3,3,6), 'a a wa+a ta+ea', False),
    (0, 3, (0,3,7,8), 'uab+d d uca+c c uda', False),
    (0, 4, (1,3,8,8), 'b b wa+a a wb+c c ucd', False),
    (0, 1, (2,7,7,7), 'a b wa+a d ubc+b d wd', False),
    (0, 3, (2,4,7,8), 'c c tb+c c td+b b ucb+d d ucd', False),
    (0, 3, (3,3,5,7), 'b b b d+c c c d+d d d d+d', True),
    (0, 3, (2,5,7,7), 'a a b b+c d', True)
]
if __name__ == '__main__':
    for case in examples:
        print(output(case))
    full = [expansion(0,d) for d in directions.values()]
    odd = sum(any(m % 2 for m in Counter(coords).values())
              for row in full for coords in row)
    assert (sum(map(len, full)), odd) == (220, 200)
    assert all(not expansion(i,i) for i in points)
    induced = set()
    for v in range(1,9):
        for w in range(1,9):
            if (v // 3 * (w % 3) - w // 3 * (v % 3)) % 3:
                induced.add((labels[v],labels[w],labels[combine(v,w)],labels[combine(v,w,-1)]))
    assert induced == set(permutations('abcd'))
    def order(p):
        n=1
        while pow(2,n,p)!=1:
            n+=1
        return n
    for p, n in [(131071,17),(19,18)]:
        assert all(p % divisor for divisor in range(2, isqrt(p) + 1))
        assert order(p) == n
    # Change the x^2 C^t + C (x^2)^t term to zero in the second prediction.
    control = examples[1]
    try:
        output((*control[:3], control[3].replace('+ea',''), False))
    except AssertionError:
        print('Deletion of eta_a in coefficient 2 caught.')
    else:
        raise AssertionError('Control passed unexpectedly')
    print('220 nonzero equations; 200 odd; 9 zero diagonals; 24 index permutations.')
    print('Primes 131071 and 19 have multiplicative orders 17 and 18 for 2.')

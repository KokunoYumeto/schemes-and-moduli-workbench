"""Finite controls for Deligne's lifting and pro-Tor problems, using Python 3."""
from itertools import product


def add(p, q):
    return tuple((a + b) % 3 for a, b in zip(p, q))


def scale(coeff, p):
    return tuple(coeff * x % 3 for x in p)


def multiply(p, q):
    result = [0] * len(p)
    for i, a in enumerate(p):
        for j in range(len(q) - i):
            result[i + j] = (result[i + j] + a * q[j]) % 3
    return tuple(result)


def midpoint_test(n):
    elements = list(product(range(3), repeat=n))
    lifts = [p for p in elements if p[0] == 0]
    failures = 0
    for x, y in product(lifts, repeat=2):
        midpoint = scale(2, add(x, y))
        on_square = scale(2, add(multiply(x, x), multiply(y, y)))
        failures += multiply(midpoint, midpoint) != on_square
    return len(lifts) ** 2, failures


def t_power(vector, exponent):
    return tuple(([0] * exponent + list(vector))[:len(vector)])


def tor_transition(r, s, j):
    # Kernel of t^s on F_2[t]/t^j = cycles of the two-term free resolution.
    elements = product(range(2), repeat=j)
    zero = (0,) * j
    image = {t_power(v, s-r) for v in elements if t_power(v, s) == zero}
    assert all(t_power(v, r) == zero for v in image)
    return len(image)


def squarefree_product(multiset):
    # Monomial reduction in F_2[z_1,...]/(z_i^2) by the defining relations.
    present = set()
    for i in multiset:
        if i in present:
            return None
        present.add(i)
    return frozenset(present)


if __name__ == "__main__":
    for n in (2, 3):
        tested, failed = midpoint_test(n)
        print(f"F3[t]/t^{n}: {tested} midpoint tests; {failed} fail multiplicativity on X^2.")
        assert (failed == 0) == (n == 2)
    for r in (1, 2, 3):
        for s in range(r+1, 9):
            assert tor_transition(r, s, 1) == 1
            assert tor_transition(r, s, s) > 1
            for j in range(1, min(s-r, 7)+1):
                assert tor_transition(r, s, j) == 1
    print("Tor: bounded cyclic coefficients give zero transitions after their exponent;")
    print("  coefficient F2[t]/t^s gives a surviving image at every tested s -> r, s <= 8.")
    for n in range(1, 15):
        assert squarefree_product(range(n)) == frozenset(range(n))
        assert squarefree_product([*range(n), 0]) is None
    print("Squarefree truncations: every initial product survives through 14 factors;")
    print("  repeating an index kills each tested product.")
    # Evaluate the two-generator flatness obstruction at generic s=0 and t=1.
    pairs = set(product(range(5), repeat=2))
    sol = lambda b: {(x, y) for x, y in pairs
                      if x * (1 + x) % 5 == 0 and (y * (1 + x) + b * x) % 5 == 0}
    assert sol(0) == {(0,0)} | {(4,y) for y in range(5)}
    assert sol(1) == {(0,0)}
    print("Two equations over F5 at t=1: s=0 has an isolated point and an entire line;")
    print("  s=1 has exactly the isolated point.")

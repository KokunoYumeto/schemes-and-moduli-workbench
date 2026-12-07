#!/usr/bin/env python3
"""Finite definition-based controls for the curve representation/cover audit.

No input files or third-party packages are needed. These are exact finite
controls, not certificates for the infinite-dimensional geometric arguments.
Run with Python 3.12: python3 check_from_definitions.py
"""

from collections import Counter
from itertools import permutations, product
from math import comb, factorial, gcd
import json


def f4mul(a, b):
    out = 0
    while b:
        if b & 1:
            out ^= a
        a <<= 1
        if a & 4:
            a ^= 7  # alpha^2 + alpha + 1
        b >>= 1
    return out


def vadd(v, w):
    return tuple(a ^ b for a, b in zip(v, w))


def smul(a, v):
    return tuple(f4mul(a, x) for x in v)


def semilinear_g(v):
    a, b = (f4mul(x, x) for x in v)
    return a ^ b, b  # unipotent matrix after the field automorphism


def trace_control():
    vectors = list(product(range(4), repeat=2))
    invariant = [v for v in vectors if semilinear_g(v) == v]
    assert len(invariant) == 4
    assert all(semilinear_g(semilinear_g(v)) == v for v in vectors)
    basis, dual = (1, 2), (3, 1)
    trace = lambda a: a ^ f4mul(a, a)
    assert [[trace(f4mul(x, y)) for y in dual] for x in basis] == [[1, 0], [0, 1]]
    trials = 0
    bad_inner = None
    for d, w in product(range(1, 4), vectors):
        reconstructed = (0, 0)
        for b, bd in zip(basis, dual):
            z = smul(f4mul(d, bd), w)
            inner = vadd(z, semilinear_g(z))
            assert semilinear_g(inner) == inner
            reconstructed = vadd(reconstructed, smul(b, inner))
            z_bad = smul(bd, w)
            inner_bad = smul(d, vadd(z_bad, semilinear_g(z_bad)))
            if semilinear_g(inner_bad) != inner_bad and bad_inner is None:
                bad_inner = {"d": d, "w": w, "dual": bd, "inner": inner_bad}
        assert reconstructed == smul(d, w)
        trials += 1
    assert bad_inner is not None
    # Descent is also checked as a literal finite span, without choosing a basis
    # suggested by the manuscript.
    span = {(0, 0)}
    for v in invariant:
        span = {vadd(w, smul(a, v)) for w in span for a in range(4)}
    assert len(span) == 16
    return {"trace_identity_trials": trials, "invariants": len(invariant),
            "extended_span": len(span), "false_pulling_d_outside_action": bad_inner}


class JetRing:
    """F_p[epsilon]/epsilon^m with exact finite Laurent-polynomial support.

    Elements are sparse dictionaries (epsilon exponent,t exponent)->coefficient.
    Negative t powers are allowed during multiplication by U^{-1}; the
    transport outputs tested below must be integral. The cap is an assertion
    guard, never a truncation: discarded high terms could return after a
    negative shift, so silently truncating them would be unsafe.
    """
    def __init__(self, p, m, cap):
        self.p, self.m, self.cap = p, m, cap

    def clean(self, a):
        reduced = {k: v % self.p for k, v in a.items()
                   if 0 <= k[0] < self.m and v % self.p}
        assert all(t < self.cap for e, t in reduced), "support guard exceeded"
        return reduced

    def mono(self, e=0, t=0, c=1):
        return self.clean({(e, t): c})

    def add(self, a, b):
        out = dict(a)
        for k, v in b.items():
            out[k] = out.get(k, 0) + v
        return self.clean(out)

    def mul(self, a, b):
        out = {}
        for (e, t), x in a.items():
            for (f, u), y in b.items():
                k = e + f, t + u
                out[k] = out.get(k, 0) + x * y
        return self.clean(out)

    def frob(self, a):
        return self.clean({(self.p * e, self.p * t): pow(v, self.p, self.p)
                           for (e, t), v in a.items()})

    def basechange(self, a, power):
        out = {}
        for (e, t), v in a.items():
            k = power * e, t
            out[k] = out.get(k, 0) + v
        return self.clean(out)

    def matrix_mul(self, a, b):
        return [[self.add(self.mul(a[i][0], b[0][j]), self.mul(a[i][1], b[1][j]))
                 for j in range(2)] for i in range(2)]

    def transport(self, a, c):
        z, one = {}, self.mono()
        U_inverse = [[self.mono(t=-c), z], [z, one]]
        V = [[self.mono(t=c), z], [z, one]]
        F = [[self.frob(x) for x in row] for row in a]
        return self.matrix_mul(self.matrix_mul(V, F), U_inverse)

    def identity_lower(self, a):
        return [[self.mono(), {}], [a, self.mono()]]


def jet_controls():
    trials = 0
    iterations = []
    # This computes the actual three matrix products, not a hard-coded
    # lower-entry recurrence. Every surviving term is kept; the guard would
    # explicitly fail if its exponent exceeded the chosen working bound.
    for p, m, c in product((2, 3, 5), (2, 3, 5, 9), (0, 1, 2, 4)):
        N = c // (p - 1) + 1
        R = JetRing(p, m, 128)
        h = R.identity_lower(R.mono(e=1, t=N))
        count = 0
        while h[1][0]:
            old_order = min(t for e, t in h[1][0])
            new = R.transport(h, c)
            if new[1][0]:
                new_order = min(t for e, t in new[1][0])
                assert new_order >= p * old_order - c > old_order
                assert min(t for e, t in new[1][0]) >= N
            # epsilon -> epsilon^2 is an actual endomorphism of this ring.
            mapped = [[R.basechange(x, 2) for x in row] for row in h]
            left = R.transport(mapped, c)
            right = [[R.basechange(x, 2) for x in row] for row in new]
            assert left == right
            h = new
            count += 1
            assert count < 10
        iterations.append(count)
        trials += 1
    R = JetRing(2, 3, 16)
    start = R.identity_lower(R.mono(e=1, t=2))
    next_h = R.transport(start, 1)
    assert next_h[1][0] == R.mono(e=2, t=3)
    assert R.transport(next_h, 1)[1][0] == {}
    assert start[1][0] != {}  # the exact solution loses the original 3-jet
    equality_cases = []
    for p, N in product((2, 3, 5), (1, 2, 4)):
        R = JetRing(p, 2, 128)
        c = (p - 1) * N
        h = R.identity_lower(R.mono(t=N))
        identity = R.identity_lower({})
        assert R.transport(h, c) == h
        assert R.transport(identity, c) == identity
        assert h != identity
        equality_cases.append({"p": p, "N": N, "c": c})
    return {"strict_threshold_trials": trials, "nilpotent_iteration_counts": iterations,
            "full_L_jet_preservation_false": True,
            "equality_threshold_uniqueness_false_cases": equality_cases,
            "limitation": "Exact Laurent polynomials over finite nilpotent coefficient rings test contraction and counterexamples; completeness supplies the general limit."}


def hom_degree_controls():
    # RHom(F,G) has Ext degrees 0,1 for vector bundles on a curve. An error
    # summand in cohomological degree -a shifts the Hom degree by target-source.
    def hom(source_degree, target_degree):
        return {target_degree - source_degree + e for e in (0, 1)}
    a, b = 7, 3
    degrees = {
        "honest_to_target_error": sorted(hom(0, -b)),
        "source_error_to_honest": sorted(hom(-a, 0)),
        "source_error_to_target_error": sorted(hom(-a, -b)),
    }
    assert all(not ({0, 1, 2} & set(ds)) for ds in degrees.values())
    equal_length = hom(-3, -3)
    assert equal_length == {0, 1}
    return {"length7_to_length3_error_degrees": degrees,
            "false_equal_length_error_degrees": sorted(equal_length)}


def cyclic_cohomology():
    cases = []
    for p in (2, 3, 5):
        for f in range(1, 7):
            if p ** f > 20000:
                continue
            n = p ** f - 1
            for a in range(1, f + 1):
                if f % a:
                    continue
                q0 = p ** (f // a)
                action_minus_one = q0 - 1
                norm = sum(q0 ** j for j in range(a))
                elems = range(n)
                im_sigma = {(action_minus_one * x) % n for x in elems}
                ker_norm = {x for x in elems if norm * x % n == 0}
                im_norm = {(norm * x) % n for x in elems}
                ker_sigma = {x for x in elems if action_minus_one * x % n == 0}
                assert im_sigma == ker_norm
                assert im_norm == ker_sigma
                assert len(ker_sigma) == q0 - 1
                cases.append({"p": p, "f": f, "a": a, "n": n,
                              "local_classes": len(ker_sigma), "p_divides_a": a % p == 0})
    assert any(c["p_divides_a"] for c in cases)
    assert any(gcd(c["a"], c["n"]) > 1 for c in cases)
    # Replacing the genuine scalar action by a trivial action changes H1/H2.
    n, a = 63, 3
    ker_norm = {x for x in range(n) if a * x % n == 0}
    im_sigma = {0}
    im_norm = {(a * x) % n for x in range(n)}
    assert len(ker_norm) // len(im_sigma) == 3
    assert n // len(im_norm) == 3
    return {"cases": cases, "false_trivial_action_H1_order": 3,
            "false_trivial_action_H2_order": 3}


def compose(s, t):
    return tuple(s[t[i]] for i in range(len(s)))


def permutation_controls():
    rows = []
    checked = 0
    for n in range(1, 8):
        counts = Counter()
        for sigma in permutations(range(n)):
            unseen = set(range(n))
            cycles = []
            while unseen:
                x = min(unseen)
                cyc = []
                while x in unseen:
                    unseen.remove(x)
                    cyc.append(x)
                    x = sigma[x]
                cycles.append(cyc)
            word = []
            for cyc in cycles:
                # (c0 c1 ... ck)=(c0 ck)...(c0 c1) under left composition.
                word.extend((cyc[0], x) for x in cyc[1:])
            rebuilt = tuple(range(n))
            for i, j in word:
                transposition = list(range(n))
                transposition[i], transposition[j] = transposition[j], transposition[i]
                rebuilt = compose(tuple(transposition), rebuilt)
            assert rebuilt == sigma
            index = n - len(cycles)
            assert len(word) == index
            counts[index] += 1
            checked += 1
        for d, number in counts.items():
            assert number <= comb(n, 2) ** d <= n ** (2 * d)
        assert sum(counts.values()) == factorial(n)
        rows.append({"n": n, "counts_by_index": dict(sorted(counts.items()))})
    # A branch point need not contribute index one: a three-cycle has index2.
    assert compose((1, 2, 0), (1, 2, 0)) != tuple(range(3))
    return {"permutations_checked": checked, "rows": rows,
            "false_every_inertia_is_a_transposition": {"permutation": [1, 2, 0], "index": 2}}


def finitefield9_controls():
    # F9=F3[i]/(i^2+1); arithmetic constructed from this defining relation.
    add = lambda x, y: ((x[0] + y[0]) % 3, (x[1] + y[1]) % 3)
    def mul(x, y):
        return ((x[0]*y[0]+2*x[1]*y[1]) % 3,
                (x[0]*y[1]+x[1]*y[0]) % 3)
    def power(x, n):
        y = (1, 0)
        for _ in range(n):
            y = mul(y, x)
        return y
    elements = list(product(range(3), repeat=2))
    assert all(power(x, 9) == x for x in elements)
    assert all(power(x, 8) == (1, 0) for x in elements if x != (0, 0))
    b = (1, 1)
    norm = mul(b, power(b, 3))
    assert norm == (2, 0)
    # g=(diag(b,1),sigma_3) has g^2=diag(-1,1), nontrivial in PGL2.
    assert norm != (1, 0)
    assert mul(norm, norm) == (1, 0)
    return {"b": b, "b_times_sigma_b": norm,
            "field_character_order": 2, "semilinear_element_order": 4,
            "false_field_order_implies_matrix_product_identity": True}


def different_and_cotangent_controls():
    # AS equation y^p-y=x, s=1/y, t=1/x gives
    # t=s^p/(1-s^(p-1)). Formal quotient differentiation is done coefficientwise.
    rows = []
    for p in (2, 3, 5, 7, 11):
        num = {p: 1}
        den = {0: 1, p-1: p-1}
        deriv = lambda a: {e-1: (e*c) % p for e,c in a.items() if e and (e*c) % p}
        def pmul(a,b):
            out={}
            for e,x in a.items():
                for f,y in b.items(): out[e+f]=(out.get(e+f,0)+x*y)%p
            return {e:c for e,c in out.items() if c}
        a,b = pmul(deriv(num),den), pmul(num,deriv(den))
        for e,c in b.items(): a[e]=(a.get(e,0)-c)%p
        a={e:c for e,c in a.items() if c}
        valuation=min(a)
        assert valuation == 2*p-2 and valuation != p-1
        rows.append({"p":p,"different_exponent":valuation,"false_tame_exponent":p-1})
    # In the Stacks02HT displayed equality after S'=R[x_1,...,x_n]/I^2,
    # take R=k, n=2, I=(x). Tensoring Omega(S'/k) with S=k[y] kills
    # the relation 2x dx, so the module is S dx + S dy (rank2), not rankm=1.
    defining_relation = {(2, 0): 1}  # x^2, over F3
    def partial(poly, variable):
        answer = {}
        for powers, coefficient in poly.items():
            if powers[variable]:
                new_powers = list(powers)
                new_powers[variable] -= 1
                answer[tuple(new_powers)] = powers[variable] * coefficient % 3
        return {key: value for key, value in answer.items() if value}
    differential = [partial(defining_relation, j) for j in range(2)]
    assert differential == [{(1, 0): 2}, {}]
    # Tensor with S=F3[y] by setting x=0, retaining all y coefficients.
    reduced_differential = [{powers: coefficient for powers, coefficient in component.items()
                            if powers[0] == 0} for component in differential]
    assert reduced_differential == [{}, {}]
    # Every relation coefficient is identically zero over F3[y], so its rank
    # over F3(y) is computed by this empty set of nonzero rows.
    nonzero_rows = [reduced_differential] if any(reduced_differential) else []
    rank_relations = len(nonzero_rows)
    actual_rank = len(differential) - rank_relations
    printed_rank = 1
    assert actual_rank == 2 and actual_rank != printed_rank
    return {"artin_schreier": rows,
            "Stacks02HT_false_m_index": {"n":2,"m":1,"actual_rank":actual_rank,"printed_rank":printed_rank}}


def main():
    result = {
        "scope": "Exact finite controls from definitions; no claim of formal proof of the geometric theorems.",
        "trace_descent": trace_control(),
        "finite_jets": jet_controls(),
        "partial_resolution_degrees": hom_degree_controls(),
        "cyclic_scalar_cohomology": cyclic_cohomology(),
        "permutation_index": permutation_controls(),
        "semilinear_descent": finitefield9_controls(),
        "local_different_and_source_correction": different_and_cotangent_controls(),
        "all_checks_passed": True,
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

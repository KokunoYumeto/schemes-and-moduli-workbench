#!/usr/bin/env python3
"""New exact finite certificate for the Q27/Q39 counterexamples.

Written from the supplied mathematical constructions in this session. This is
not an original-return program, a blind reconstruction, or an all-degree proof.
Python standard library only. Every matrix operation is integral or rational
exact arithmetic. The output includes bases, matrices, unimodular transforms,
and elementary-operation logs. Existing output files are never overwritten.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools as it
import json
import platform
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from pathlib import Path


def eye(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def zeros(m, n):
    return [[0] * n for _ in range(m)]


def mm(a, b):
    assert a and b and len(a[0]) == len(b)
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def mv(a, v):
    return [sum(x * y for x, y in zip(row, v)) for row in a]


def det(a):
    """Bareiss determinant, including pivot permutations."""
    b = [r[:] for r in a]
    n = len(b)
    if not n:
        return 1
    sign, previous = 1, 1
    for k in range(n - 1):
        if not b[k][k]:
            pivot = next((i for i in range(k + 1, n) if b[i][k]), None)
            if pivot is None:
                return 0
            b[k], b[pivot] = b[pivot], b[k]
            sign *= -1
        pivot = b[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = pivot * b[i][j] - b[i][k] * b[k][j]
                assert numerator % previous == 0
                b[i][j] = numerator // previous
            b[i][k] = 0
        previous = pivot
    return sign * b[-1][-1]


def integral_inverse(a):
    n = len(a)
    b = [[Fraction(x) for x in row + ident] for row, ident in zip(a, eye(n))]
    for k in range(n):
        pivot = next(i for i in range(k, n) if b[i][k])
        b[k], b[pivot] = b[pivot], b[k]
        scalar = b[k][k]
        b[k] = [x / scalar for x in b[k]]
        for i in range(n):
            if i != k:
                scalar = b[i][k]
                b[i] = [x - scalar * y for x, y in zip(b[i], b[k])]
    answer = [row[n:] for row in b]
    assert all(x.denominator == 1 for row in answer for x in row)
    return [[int(x) for x in row] for row in answer]


def smith(a):
    """Return U,A,V with U*A*V diagonal and U,V unimodular.

    All transformations are recorded elementary integral row/column operations.
    Division-with-remainder and the final divisibility test ensure Smith form.
    An independent multiplication/determinant verification follows the reduction.
    """
    m, n = len(a), len(a[0])
    b, u, v, ops = [r[:] for r in a], eye(m), eye(n), []

    def rs(i, j):
        b[i], b[j] = b[j], b[i]
        u[i], u[j] = u[j], u[i]
        ops.append(["row_swap", i, j])

    def cs(i, j):
        for matrix in (b, v):
            for row in matrix:
                row[i], row[j] = row[j], row[i]
        ops.append(["column_swap", i, j])

    def ra(i, j, q):
        if q:
            b[i] = [x + q * y for x, y in zip(b[i], b[j])]
            u[i] = [x + q * y for x, y in zip(u[i], u[j])]
            ops.append(["row_add", i, j, q])

    def ca(i, j, q):
        if q:
            for matrix in (b, v):
                for row in matrix:
                    row[i] += q * row[j]
            ops.append(["column_add", i, j, q])

    rank = 0
    for k in range(min(m, n)):
        possible = [(abs(b[i][j]), i, j) for i in range(k, m)
                    for j in range(k, n) if b[i][j]]
        if not possible:
            break
        _, i, j = min(possible)
        if i != k:
            rs(i, k)
        if j != k:
            cs(j, k)
        for iteration in range(10000):
            found = next((i for i in range(k + 1, m) if b[i][k]), None)
            if found is not None:
                ra(found, k, -(b[found][k] // b[k][k]))
                if b[found][k]:
                    rs(found, k)
                continue
            found = next((j for j in range(k + 1, n) if b[k][j]), None)
            if found is not None:
                ca(found, k, -(b[k][found] // b[k][k]))
                if b[k][found]:
                    cs(found, k)
                continue
            bad = next(((i, j) for i in range(k + 1, m)
                        for j in range(k + 1, n) if b[i][j] % b[k][k]), None)
            if bad is None:
                break
            ra(k, bad[0], 1)
        else:
            raise AssertionError("Smith reduction failed to terminate")
        if b[k][k] < 0:
            b[k] = [-x for x in b[k]]
            u[k] = [-x for x in u[k]]
            ops.append(["row_negate", k])
        rank += 1
    assert mm(mm(u, a), v) == b
    assert abs(det(u)) == abs(det(v)) == 1
    assert all(b[i][j] == 0 for i in range(m) for j in range(n) if i != j)
    diag = [b[i][i] for i in range(rank)]
    assert all(x > 0 for x in diag)
    assert all(y % x == 0 for x, y in zip(diag, diag[1:]))
    return {"rank": rank, "nonzero_invariants": diag, "diagonal_matrix": b,
            "left_unimodular": u, "right_unimodular": v,
            "left_determinant": det(u), "right_determinant": det(v),
            "elementary_operations": ops}


def homology_two(d1, d2, cycle):
    assert mm(d1, d2) == zeros(len(d1), len(d2[0]))
    s1, s2 = smith(d1), smith(d2)
    v1i = integral_inverse(s1["right_unimodular"])
    coords = mm(v1i, d2)
    r1 = s1["rank"]
    assert all(x == 0 for row in coords[:r1] for x in row)
    kernel_relations = coords[r1:]
    sk = smith(kernel_relations)
    assert mv(d2, cycle) == [0] * len(d2)
    top_coords = mv(integral_inverse(s2["right_unimodular"]), cycle)
    assert top_coords[:s2["rank"]] == [0] * s2["rank"]
    assert len(cycle) - s2["rank"] == 1
    assert abs(top_coords[-1]) == 1
    h0 = {"free_rank": len(d1) - r1,
          "torsion_orders": [x for x in s1["nonzero_invariants"] if x > 1]}
    h1 = {"free_rank": len(kernel_relations) - sk["rank"],
          "torsion_orders": [x for x in sk["nonzero_invariants"] if x > 1]}
    return {"d1": d1, "d2": d2, "d1_smith": s1, "d2_smith": s2,
            "d2_in_d1_kernel_coordinates": kernel_relations,
            "kernel_relation_smith": sk, "top_cycle": cycle,
            "top_cycle_in_smith_coordinates": top_coords,
            "homology": {"H0": h0, "H1": h1,
                         "H2": {"free_rank": 1, "torsion_orders": []}}}


def two_triangles():
    objects = ["v0", "v1", "v2", "e01", "e02", "e12", "T0", "T1"]

    def below(a, b):
        if a.startswith("T"):
            return b.startswith(("e", "v"))
        return a.startswith("e") and b.startswith("v") and b[1] in a[1:]

    chains = [[(x,) for x in objects]]
    for size in range(1, 4):
        chains.append([chain + (y,) for chain in chains[-1] for y in objects
                       if below(chain[-1], y)])
    assert list(map(len, chains)) == [8, 18, 12, 0]
    ds = []
    for degree in (1, 2):
        index = {chain: i for i, chain in enumerate(chains[degree - 1])}
        mat = zeros(len(index), len(chains[degree]))
        for col, chain in enumerate(chains[degree]):
            for j in range(degree + 1):
                mat[index[chain[:j] + chain[j + 1:]]][col] += (-1) ** j
        ds.append(mat)
    z = [0] * len(chains[2])
    index = {chain: i for i, chain in enumerate(chains[2])}
    for perm in it.permutations(range(3)):
        sign = (-1) ** sum(perm[i] > perm[j] for i in range(3) for j in range(i + 1, 3))
        edge = "e" + "".join(map(str, sorted(perm[:2])))
        vertex = "v" + str(perm[0])
        for top, scalar in (("T0", sign), ("T1", -sign)):
            z[index[(top, edge, vertex)]] += scalar
    result = homology_two(*ds, z)
    assert result["homology"] == {"H0": {"free_rank": 1, "torsion_orders": []},
                                  "H1": {"free_rank": 0, "torsion_orders": []},
                                  "H2": {"free_rank": 1, "torsion_orders": []}}
    result["chain_bases"] = chains
    result["convention"] = "P opposite; boundary deletes vertex j with sign (-1)^j"
    cd1 = [[-1, -1, 0], [1, 0, -1], [0, 1, 1]]
    cd2 = [[1, 1], [-1, -1], [1, 1]]
    result["cellular_crosscheck"] = homology_two(cd1, cd2, [1, -1])
    # Explicit subdivision, including the sign relating the two top cycles.
    sub0 = zeros(8, 3)
    for i in range(3):
        sub0[i][i] = 1
    sub1 = zeros(18, 3)
    i1 = {chain: i for i, chain in enumerate(chains[1])}
    for col, (i, j) in enumerate(((0, 1), (0, 2), (1, 2))):
        edge = f"e{i}{j}"
        sub1[i1[(edge, f"v{j}")]][col] = 1
        sub1[i1[(edge, f"v{i}")]][col] = -1
    sub2 = zeros(12, 2)
    for row, chain in enumerate(chains[2]):
        top = int(chain[0][-1])
        sub2[row][top] = -z[row] if top == 0 else z[row]
    assert mm(ds[0], sub1) == mm(sub0, cd1)
    assert mm(ds[1], sub2) == mm(sub1, cd2)
    assert mv(sub2, [1, -1]) == [-x for x in z]
    result["subdivision_chain_map"] = {"degree0": sub0, "degree1": sub1, "degree2": sub2,
                                          "top_generator_sign": -1}
    return result


def simplicial_identities(objects, face, degeneracy, maximum):
    counts = Counter()
    for n in range(maximum + 1):
        for x in objects(n):
            for j in range(n + 1 if n >= 2 else 0):
                for i in range(j):
                    assert face(n - 1, face(n, x, j), i) == face(n - 1, face(n, x, i), j - 1)
                    counts["face_face"] += 1
            for j in range(n + 1):
                for i in range(j + 1):
                    assert degeneracy(n + 1, degeneracy(n, x, j), i) == degeneracy(n + 1, degeneracy(n, x, i), j + 1)
                    counts["degeneracy_degeneracy"] += 1
                for i in range(n + 2):
                    lhs = face(n + 1, degeneracy(n, x, j), i)
                    if i < j:
                        rhs = degeneracy(n - 1, face(n, x, i), j - 1)
                    elif i in (j, j + 1):
                        rhs = x
                    else:
                        rhs = degeneracy(n - 1, face(n, x, i - 1), j)
                    assert lhs == rhs
                    counts["face_degeneracy"] += 1
    return {"input_degrees": [0, maximum], "largest_intermediate_degree": maximum + 2,
            "identity_counts": dict(counts), "total": sum(counts.values())}


@lru_cache(None)
def star_objects(n):
    return (None,) + tuple(w for w in it.combinations_with_replacement(range(4), n + 1)
                           if len(set(w)) >= 3)


def star_restrict(x, alpha):
    if x is None:
        return None
    y = tuple(x[i] for i in alpha)
    return y if len(set(y)) >= 3 else None


def star_face(n, x, i):
    return star_restrict(x, tuple(j for j in range(n + 1) if j != i))


def star_degeneracy(n, x, i):
    return star_restrict(x, tuple(range(i + 1)) + tuple(range(i, n + 1)))


def star_checks():
    result = simplicial_identities(star_objects, star_face, star_degeneracy, 6)
    result["nonbasepoint_counts_0_to_6"] = [len(star_objects(n)) - 1 for n in range(7)]
    assert result["nonbasepoint_counts_0_to_6"] == [0, 0, 4, 13, 28, 50, 80]
    fibres = []
    for n in range(2, 7):
        for target in star_objects(n)[1:]:
            actual = [x for x in star_objects(n + 1) if star_face(n + 1, x, 0) == target]
            expected = [(j,) + target for j in range(target[0] + 1)]
            assert actual == expected
            fibres.append({"target": target, "lifts": actual})
    assert len(fibres) == 175
    assert next(x["lifts"] for x in fibres if x["target"] == (1, 2, 3)) == [(0, 1, 2, 3), (1, 1, 2, 3)]
    result["all_target_atom_fibres_degrees_2_to_6"] = fibres
    result["fold_at_123"] = {"matrix": [[1, 1]], "primitive_kernel": [1, -1]}
    return result


# R.2 cell objects: ('b', word in {0=a,1=1}) or (cell,surjection).
def dimension(x):
    return len(x[1]) if x[0] == "b" else len(x[1]) - 1


@lru_cache(None)
def restrict(x, alpha):
    assert alpha and all(0 <= i <= dimension(x) for i in alpha)
    assert tuple(sorted(alpha)) == alpha
    kind, data = x
    if kind == "b":
        return ("b", tuple(min(data[a:b], default=1) for a, b in zip(alpha, alpha[1:])))
    beta = tuple(data[i] for i in alpha)
    r = 2 if kind == "x" else 3
    missing = next((j for j in range(r + 1) if j not in beta), None)
    if missing is None:
        return (kind, beta)
    if kind == "x":
        boundary = ("b", (1,))
    elif kind == "y":
        boundary = ("x", (0, 1, 2)) if missing <= 1 else ("b", (1, 1))
    else:
        boundary = ("x", (0, 1, 2)) if missing == 0 else ("b", (0, 1))
    return restrict(boundary, tuple(j - (j > missing) for j in beta))


def cell_face(n, x, i):
    return restrict(x, tuple(j for j in range(n + 1) if j != i))


def cell_degeneracy(n, x, i):
    return restrict(x, tuple(range(i + 1)) + tuple(range(i, n + 1)))


def surjections(n, r):
    if n < r:
        return []
    result = []
    for cuts in it.combinations(range(1, n + 1), r):
        cuts = (0,) + cuts + (n + 1,)
        result.append(tuple(j for j in range(r + 1) for _ in range(cuts[j + 1] - cuts[j])))
    return sorted(result)


@lru_cache(None)
def cell_objects(n):
    return tuple([("b", word) for word in it.product((0, 1), repeat=n)]
                 + [("x", alpha) for alpha in surjections(n, 2)]
                 + [(g, alpha) for g in ("y", "z") for alpha in surjections(n, 3)])


def ell(x):
    if x[0] == "b":
        return x
    value = {"x": (1, 1), "y": (1, 1, 1), "z": (0, 1, 1)}[x[0]]
    return restrict(("b", value), x[1])


def label(x):
    if x[0] == "b":
        return "".join("a" if a == 0 else "1" for a in x[1]) or "*0"
    return x[0] + "[" + "".join(map(str, x[1])) + "]"


@lru_cache(None)
def preorder(n):
    objects = cell_objects(n)
    ix = {x: i for i, x in enumerate(objects)}
    rows = [1 << i for i in range(len(objects))]
    generators = set()

    def add(a, b):
        i, j = ix[a], ix[b]
        rows[i] |= 1 << j
        generators.add((i, j))

    base = [x for x in objects if x[0] == "b"]
    for a in base:
        for b in base:
            if all(i <= j for i, j in zip(a[1], b[1])):
                add(a, b)
    for x in objects:
        add(x, ell(x))
    z, sx, y = ("z", (0, 1, 2, 3)), ("x", (0, 0, 1, 2)), ("y", (0, 1, 2, 3))
    for alpha in it.combinations_with_replacement(range(4), n + 1):
        add(restrict(z, alpha), restrict(sx, alpha))
        add(restrict(z, alpha), restrict(y, alpha))
    for k in range(len(objects)):
        bit, row = 1 << k, rows[k]
        for i in range(len(objects)):
            if rows[i] & bit:
                rows[i] |= row
    return objects, ix, tuple(rows), tuple(sorted(generators))


def components(indices, rows):
    remaining = set(indices)
    result = []
    while remaining:
        start = min(remaining)
        seen, todo = {start}, [start]
        remaining.remove(start)
        while todo:
            i = todo.pop()
            adjacent = {j for j in remaining if (rows[i] >> j) & 1 or (rows[j] >> i) & 1}
            seen |= adjacent
            remaining -= adjacent
            todo.extend(sorted(adjacent))
        result.append(sorted(seen))
    return result


def restricted_bc(maximum=6):
    simplicial = simplicial_identities(cell_objects, cell_face, cell_degeneracy, maximum)
    monotone, ell_checks, terminal_checks = 0, 0, 0
    order_data, comma_data, first_bc = [], [], []
    for n in range(maximum + 1):
        objects, index, rows, generators = preorder(n)
        terminal = index[("b", (1,) * n)]
        assert all((row >> terminal) & 1 for row in rows)
        terminal_checks += len(objects)
        operations = []
        if n > 0:
            operations.extend(("d", i, n - 1, cell_face) for i in range(n + 1))
        if n < maximum:
            operations.extend(("s", i, n + 1, cell_degeneracy) for i in range(n + 1))
        for kind, op, degree, fun in operations:
            target, ti, tr, _ = preorder(degree)
            image = [ti[fun(n, x, op)] for x in objects]
            for i, row in enumerate(rows):
                for j in range(len(objects)):
                    if (row >> j) & 1:
                        assert (tr[image[i]] >> image[j]) & 1
                        monotone += 1
            for x in objects:
                assert ell(fun(n, x, op)) == fun(n, ell(x), op)
                ell_checks += 1
        order_data.append({"degree": n, "objects": list(map(label, objects)),
                           "generating_relations": generators,
                           "transitive_closure_successors": [[j for j in range(len(objects)) if (row >> j) & 1] for row in rows]})
    for n in range(1, maximum):
        objects, ix, rows, _ = preorder(n + 1)
        selected = [i for i, x in enumerate(objects) if restrict(x, (n, n + 1)) == ("b", (0,))]
        p = ix[("b", (1,) * n + (0,))]
        assert p in selected and all((rows[i] >> p) & 1 for i in selected)
        assert cell_face(n + 1, objects[p], n + 1) == ("b", (1,) * n)
        first_bc.append({"n": n, "last_edge_a_objects": [label(objects[i]) for i in selected],
                         "terminal": label(objects[p]), "terminal_image": "1" * n})
    for n in range(maximum):
        targets, ti, tr, _ = preorder(n)
        objects, ix, rows, _ = preorder(n + 1)
        image = [ti[cell_face(n + 1, x, 0)] for x in objects]
        for j, target in enumerate(targets):
            selected = [i for i, im in enumerate(image) if (tr[im] >> j) & 1]
            comp = components(selected, rows)
            assert len(comp) == 1
            assert ix[cell_degeneracy(n, target, 0)] in selected
            comma_data.append({"target_degree": n, "target": label(target),
                               "objects": [label(objects[i]) for i in selected], "components": 1})
    objects, ix, rows, _ = preorder(3)
    targets, ti, tr, _ = preorder(2)
    xindex = ti[("x", (0, 1, 2))]
    selected = [i for i, x in enumerate(objects) if (tr[ti[cell_face(3, x, 0)]] >> xindex) & 1]
    expected = {"aaa", "aa1", "1aa", "1a1", "x[0012]", "y[0123]", "z[0123]"}
    assert {label(objects[i]) for i in selected} == expected
    positive = [i for i in selected if restrict(objects[i], (0, 1)) == ("b", (1,))]
    assert {label(objects[i]) for i in positive} == {"1aa", "1a1", "x[0012]", "y[0123]"}
    for i in positive:
        assert not any((rows[i] >> j) & 1 for j in selected if j not in positive)
    comp = components(positive, rows)
    assert sorted(map(len, comp)) == [1, 3]
    pindex = {x: i for i, x in enumerate(positive)}
    columns, arrows = [], []
    for i in positive:
        for j in positive:
            if i != j and (rows[i] >> j) & 1:
                v = [0] * len(positive)
                v[pindex[j]], v[pindex[i]] = 1, -1
                columns.append(v)
                arrows.append([label(objects[i]), label(objects[j])])
    relation = [list(row) for row in zip(*columns)]
    sr = smith(relation)
    assert sr["rank"] == len(positive) - 2
    assert sr["nonzero_invariants"] == [1] * sr["rank"]
    return {"degree_bound_for_preorders": maximum, "simplicial_identities": simplicial,
            "monotonicity_relation_checks": monotone, "ell_naturality_checks": ell_checks,
            "terminal_relation_checks": terminal_checks, "all_preorders": order_data,
            "first_base_change_terminal_tests": first_bc,
            "restricted_comma_connectivity_tests": comma_data,
            "full_base_change_failure": {
                "comma_objects": [label(objects[i]) for i in selected],
                "nonzero_coefficients": [label(objects[i]) for i in positive],
                "positive_components": [[label(objects[i]) for i in c] for c in comp],
                "coefficient_relation_arrows": arrows, "coefficient_relation_matrix": relation,
                "relation_smith": sr, "colimit_free_rank": 2, "colimit_torsion_orders": [],
                "comparison_matrix_on_component_basis": [[1, 1]], "primitive_kernel": [1, -1]},
            "scope": "finite levels only; no all-degree theorem is inferred from this run"}


def first_total():
    d1 = [[0, 1, 1]]
    d2 = [[1, 1], [0, 0], [0, 0]]
    result = homology_two(d1, d2, [1, -1])
    assert result["homology"]["H0"]["free_rank"] == 0
    assert result["homology"]["H1"]["free_rank"] == 1
    compare = [[0, 0, 1]]
    sigma = [0, -1, 1]
    assert mm(compare, d2) == [[0, 0]]
    assert mv(d1, sigma) == [0] and mv(compare, sigma) == [1]
    result["naive_bar_homology"] = {"H1": {"free_rank": 1, "torsion_orders": []}}
    result["comparison_degree_minus1"] = compare
    result["chosen_H_minus1_cycle"] = sigma
    result["comparison_coefficient_on_chosen_cycle"] = 1
    result["interpretation"] = "Homological r is cohomological -r; matrices are integral and all invariants are 1, so the displayed ranks persist over every field. Geometric/projective identifications are proved in the source, not by this matrix test."
    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", type=Path, required=True)
    ap.add_argument("--run-utc", required=True)
    args = ap.parse_args()
    if args.output.exists():
        raise SystemExit("Refusing to overwrite an existing certificate")
    result = {"status": "PASS", "program_kind": "new source-aware exact finite certificate",
              "run_utc_supplied_by_clock_tool": args.run_utc, "python": platform.python_version(),
              "program_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "arithmetic": "Python integers and fractions; no floating point, external algebra package, random sampling or original-return code",
              "source": {"Q39_sha256": "9acd182623bda154db02bac1150abff72d6d3875f12706644d704214e9e0c28f",
                         "Q27b_sha256": "d0503eba53455ac6f3425b80f338a86d100fef1a7511933cfa77b675c70daf78"}}
    result["first_total_counterexample"] = first_total()
    print("PASS first-total integral complex and comparison coefficient +1", flush=True)
    result["two_triangle_integral_homology"] = two_triangles()
    print("PASS full face-poset integral homology, unimodular reductions and subdivision sign", flush=True)
    result["star_simplicial_counterexample"] = star_checks()
    print("PASS star simplicial identities and all 175 atom fibres", flush=True)
    result["restricted_base_change_counterexample"] = restricted_bc()
    print("PASS restricted-BC preorder construction, bounded identities/monotonicity/connectivity, and integral fold obstruction", flush=True)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    summary = {"certificate": str(args.output.resolve()), "certificate_sha256": hashlib.sha256(args.output.read_bytes()).hexdigest(),
               "program_sha256": result["program_sha256"],
               "face_poset_ranks": [8, 18, 12], "face_poset_homology": result["two_triangle_integral_homology"]["homology"],
               "star_identity_checks": result["star_simplicial_counterexample"]["total"],
               "cell_identity_checks": result["restricted_base_change_counterexample"]["simplicial_identities"]["total"],
               "monotonicity_relation_checks": result["restricted_base_change_counterexample"]["monotonicity_relation_checks"],
               "restricted_comma_tests": len(result["restricted_base_change_counterexample"]["restricted_comma_connectivity_tests"])}
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()

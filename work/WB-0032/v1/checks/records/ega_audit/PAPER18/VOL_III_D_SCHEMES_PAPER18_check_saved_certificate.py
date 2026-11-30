#!/usr/bin/env python3
"""Check the saved finite certificate without importing its generating program.

This verifier uses Fraction Gaussian elimination for determinants and graph
reachability for transitive closures, independently of the generator's Bareiss
determinants and bitset Warshall closure. It checks finite certificate data only.
"""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path


def product(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def determinant(a):
    b = [[Fraction(x) for x in r] for r in a]
    answer = Fraction(1)
    for k in range(len(b)):
        i = next((i for i in range(k, len(b)) if b[i][k]), None)
        if i is None:
            return 0
        if i != k:
            b[i], b[k] = b[k], b[i]
            answer = -answer
        pivot = b[k][k]
        answer *= pivot
        for j in range(k + 1, len(b)):
            scalar = b[j][k] / pivot
            b[j] = [x - scalar * y for x, y in zip(b[j], b[k])]
    return answer


def check_smith(a, s):
    u, v, diagonal = s["left_unimodular"], s["right_unimodular"], s["diagonal_matrix"]
    assert product(product(u, a), v) == diagonal
    assert determinant(u) in (-1, 1) and determinant(v) in (-1, 1)
    assert all(not diagonal[i][j] for i in range(len(a)) for j in range(len(a[0])) if i != j)
    nonzero = [diagonal[i][i] for i in range(min(len(a), len(a[0]))) if diagonal[i][i]]
    assert nonzero == s["nonzero_invariants"] and len(nonzero) == s["rank"]
    assert all(x > 0 for x in nonzero)
    assert all(y % x == 0 for x, y in zip(nonzero, nonzero[1:]))


def check_complex(c):
    d1, d2 = c["d1"], c["d2"]
    assert all(not x for row in product(d1, d2) for x in row)
    check_smith(d1, c["d1_smith"])
    check_smith(d2, c["d2_smith"])
    relations = c["d2_in_d1_kernel_coordinates"]
    rank = c["d1_smith"]["rank"]
    padded = [[0] * len(d2[0]) for _ in range(rank)] + relations
    assert product(c["d1_smith"]["right_unimodular"], padded) == d2
    check_smith(relations, c["kernel_relation_smith"])
    z = [[x] for x in c["top_cycle"]]
    coordinates = [[x] for x in c["top_cycle_in_smith_coordinates"]]
    assert product(c["d2_smith"]["right_unimodular"], coordinates) == z
    assert all(not x for row in product(d2, z) for x in row)
    assert all(not x[0] for x in coordinates[:c["d2_smith"]["rank"]])
    assert len(coordinates) - c["d2_smith"]["rank"] == 1
    assert abs(coordinates[-1][0]) == 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("certificate", type=Path)
    args = ap.parse_args()
    data = json.loads(args.certificate.read_text())
    complexes = [data["first_total_counterexample"], data["two_triangle_integral_homology"],
                 data["two_triangle_integral_homology"]["cellular_crosscheck"]]
    for c in complexes:
        check_complex(c)
    base = data["restricted_base_change_counterexample"]
    witness = base["full_base_change_failure"]
    check_smith(witness["coefficient_relation_matrix"], witness["relation_smith"])
    closure_pairs = 0
    for level in base["all_preorders"]:
        n = len(level["objects"])
        successors = [set() for _ in range(n)]
        for a, b in level["generating_relations"]:
            successors[a].add(b)
        for start in range(n):
            seen, stack = {start}, [start]
            while stack:
                fresh = successors[stack.pop()] - seen
                seen.update(fresh)
                stack.extend(fresh)
            assert seen == set(level["transitive_closure_successors"][start])
            closure_pairs += len(seen)
    print(json.dumps({"status": "PASS", "certificate_sha256": hashlib.sha256(args.certificate.read_bytes()).hexdigest(),
                      "verifier_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                      "integral_complexes": 3, "smith_certificates": 10,
                      "preorders": len(base["all_preorders"]), "closure_relation_pairs": closure_pairs,
                      "method": "separate certificate-only verifier; rational Gaussian determinants, BFS closures, exact matrix identities; no all-degree proof claim"}, indent=2))


if __name__ == "__main__":
    main()

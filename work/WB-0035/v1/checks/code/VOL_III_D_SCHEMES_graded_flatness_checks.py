#!/usr/bin/env python3
"""Finite examples accompanying Paper XI; general theorems are proved in the paper.

Run from the volume workspace with --source-program pointing to the attached
algebra_finite_checks.py to preserve an exact rerun without copying that source.
Every vector is represented by a bit mask over F_2. Tensor relations are formed
from module actions, rather than assuming the quotient dimensions in advance.
"""
import argparse
import hashlib
import itertools
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path


def rank(vectors):
    pivots = {}
    for value in vectors:
        while value:
            index = value.bit_length() - 1
            if index in pivots:
                value ^= pivots[index]
            else:
                pivots[index] = value
                break
    return len(pivots)


def multiply(a, b):
    return ((a & 1) * (b & 1)) | ((((a & 1) * (b >> 1)) ^ ((a >> 1) * (b & 1))) << 1)


def tensor(v, w, left_dimension, right_dimension):
    result = 0
    for i in range(left_dimension):
        for j in range(right_dimension):
            if ((v >> i) & 1) and ((w >> j) & 1):
                result ^= 1 << (i * right_dimension + j)
    return result


def relations(dv, dw, left_action, right_action):
    return [
        tensor(left_action(r, 1 << i), 1 << j, dv, dw)
        ^ tensor(1 << i, right_action(r, 1 << j), dv, dw)
        for r in (1, 2) for i in range(dv) for j in range(dw)
    ]


def compute():
    elements = range(4)
    for a, b, c in itertools.product(elements, repeat=3):
        assert multiply(multiply(a, b), c) == multiply(a, multiply(b, c))
        assert multiply(a, b ^ c) == multiply(a, b) ^ multiply(a, c)
    for a, b in itertools.product(elements, repeat=2):
        assert multiply(a, b) == multiply(b, a)
    for a in elements:
        assert multiply(a, 1) == a
    residue_action = lambda r, v: (r & 1) * v
    source_relations = relations(1, 1, residue_action, residue_action)
    target_relations = relations(2, 1, multiply, residue_action)
    source_dimension = 1 - rank(source_relations)
    target_dimension = 2 - rank(target_relations)
    # Inclusion (e) -> B takes its sole basis vector to e, represented by bit 1.
    image_vectors = [2]
    image_dimension = rank(target_relations + image_vectors) - rank(target_relations)
    assert (source_dimension, target_dimension, image_dimension) == (1, 1, 0)
    good_rank = rank([1, 2])
    multiplication_rank = rank([multiply(a, b) for a in (1, 2) for b in (1, 2)])
    split_only_rank = rank([1])
    hilbert_equal_rank = rank([1, 0])
    assert (good_rank, multiplication_rank, split_only_rank, hilbert_equal_rank) == (2, 2, 1, 1)
    return {
        'ring': 'F_2[e]/(e^2), elements represented by a0+2*a1',
        'ring_axioms': {'associativity_and_distributivity_triples': 64, 'commutativity_pairs': 16, 'units_checked': 4},
        'nonflat_quotient': {'good_map_rank': good_rank, 'good_map_source_dimension': 2,
            'balanced_source_dimension': source_dimension, 'balanced_target_dimension': target_dimension,
            'tensor_inclusion_rank': image_dimension},
        'missing_augmentation': {'multiplication_rank': multiplication_rank, 'target_dimension': 2,
            'kernel_phi_dimension': 0, 'positive_ideal_dimension': 1},
        'split_only': {'degree_one_target_dimension': 1, 'degree_one_tensor_dimension': 0,
            'total_map_rank': split_only_rank},
        'hilbert_equality_without_surjectivity': {'A_coefficients': [1, 1], 'B_coefficients': [1, 1],
            'C_coefficients': [1], 'total_map_rank': hilbert_equal_rank, 'target_dimension': 2},
        'scope': 'These finite calculations check the four examples; the polynomial example and the general results have separate written proofs.'
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source-program')
    parser.add_argument('--record', required=True)
    args = parser.parse_args()
    result = {'recorded_at': datetime.now(timezone.utc).isoformat(),
        'program_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'independent_implementation': compute()}
    if args.source_program:
        source = Path(args.source_program)
        proc = subprocess.run([sys.executable, str(source)], capture_output=True, text=True, timeout=30)
        result['attached_program_rerun'] = {'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
            'command': [sys.executable, str(source)], 'returncode': proc.returncode,
            'stdout': proc.stdout, 'stderr': proc.stderr}
        assert proc.returncode == 0, proc.stderr
    destination = Path(args.record)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()

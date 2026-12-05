"""Finite tests for the replicated field points in the meromorphic realization."""
from itertools import combinations


def deletion_counts(residues, max_deleted):
    regular = obstructed = 0
    for k in range(max_deleted + 1):
        for removed in combinations(range(len(residues)), k):
            if all(a != 0 for i, a in enumerate(residues) if i not in removed):
                regular += 1
            else:
                obstructed += 1
    return regular, obstructed


if __name__ == '__main__':
    # At the testing prime (v), u has nonzero residue and v zero.
    # One exceptional coordinate is already allowed to have any value.
    for count in range(2, 11):
        units = [1] * count
        vanishing = [0] * count
        assert deletion_counts(units, count - 1)[1] == 0
        assert deletion_counts(vanishing, count - 1)[0] == 0
        assert deletion_counts(vanishing, count)[0] == 1
        perturbed = [1] + vanishing[1:]
        assert deletion_counts(perturbed, count - 2)[0] == 0
    print("2 through 10 copies: a nonzero residue stays regular after every deletion.")
    print("A zero residue is obstructed while a zero coordinate remains.")
    print("One exceptional nonzero value cannot repair two surviving copies.")
    print("Negative control: deleting every copy in a finite model removes the obstruction.")

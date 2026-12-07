"""Exact control of one printed identity, not of the cutoff theorem.

Compute in F_2[z]/(z^7), with N=2, g=b=b0=h1=1, h2=1+z^2.
Coefficient Frobenius fixes these coefficients and the variable z.
"""
import json

TRUNCATION = 7


def product(a, b):
    out = [0] * TRUNCATION
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            if i + j < TRUNCATION:
                out[i + j] ^= ai & bj
    return out


def inverse(a):
    assert a[0] == 1
    out = [1] + [0] * (TRUNCATION - 1)
    for degree in range(1, TRUNCATION):
        out[degree] = sum(a[i] * out[degree - i] for i in range(1, degree + 1)) % 2
    return out


if __name__ == "__main__":
    one = [1] + [0] * (TRUNCATION - 1)
    h2 = one.copy()
    h2[2] = 1
    h2_inverse = inverse(h2)
    assert product(h2, h2_inverse) == one
    lhs = h2
    printed_rhs = h2_inverse
    corrected_rhs = h2
    differences = [i for i in range(TRUNCATION) if lhs[i] != printed_rhs[i]]
    result = {
        "scope": "Viehmann-Wedhorn arXiv:2506.01740v1, proof of Theorem 6.31, identity immediately preceding (6.4.1); latest listed arXiv version confirmed separately.",
        "primary_url": "https://arxiv.org/html/2506.01740v1#S6.SS4",
        "web_ref": "turn173154983view1",
        "source_identity": "g b' phi(g)^(-1) = (g h1 g^(-1)) b0 phi(g h2 g^(-1))^(-1), with b'=h1 b h2 and g^(-1)b0 phi(g)=b",
        "corrected_identity": "g b' phi(g)^(-1) = (g h1 g^(-1)) b0 (phi(g) h2 phi(g)^(-1))",
        "ring": "F_2[z]/(z^7)", "N": 2,
        "data": "G=G_m; g=b=b0=h1=1; h2=1+z^2; phi fixes z and the displayed coefficients",
        "lhs_coefficients_low_to_high": lhs,
        "printed_rhs_coefficients_low_to_high": printed_rhs,
        "corrected_rhs_coefficients_low_to_high": corrected_rhs,
        "differing_degrees": differences,
        "printed_identity_passes": lhs == printed_rhs,
        "corrected_identity_passes": lhs == corrected_rhs,
        "theorem_status": "No counterexample to Theorem 6.31 or Corollary 6.32. The needed congruence-coset containment survives with the corrected second factor, because coefficient Frobenius preserves K_N and the bounds on the double cosets.",
        "scope_limit": "No re-audit of external inputs in Theorem 6.33; no false-theorem claim about the separate orientation conventions in Corollary 6.34 or Lemma 6.35."
    }
    assert not result["printed_identity_passes"]
    assert result["corrected_identity_passes"]
    assert differences[0] == 4
    print(json.dumps(result, indent=2))

#!/usr/bin/env python3
"""Exact algebra checks supplementing Paper IV's universal proofs.

No external inputs or numerical approximation are used. This program does not
certify connectedness, sheaf cohomology, or any cited existence theorem.
Run from any directory with Python 3 and SymPy:
  python symbolic_identities.py --output RESULT.json
"""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform

import sympy as sp


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    checks: list[dict[str, object]] = []

    def identity(name: str, expression: sp.Expr) -> None:
        value = sp.cancel(sp.expand(expression))
        assert value == 0, (name, value)
        checks.append({"name": name, "kind": "exact rational identity", "result": "PASS"})

    z, x, a, b, r, u, v, s = sp.symbols("z x a b r u v s")
    identity("Nagata fractions, with t=z^4", (z**8 / x) * (x / z**7) - z)
    alpha = sp.sqrt(2)
    values = [2 - alpha, 2 - 2 * alpha, alpha - sp.Rational(7, 4),
              2 * alpha - sp.Rational(7, 4)]
    expected = [1, -1, -1, 1]
    signs = [int(sp.sign(value)) for value in values]
    assert signs == expected
    checks.append({"name": "four endpoint valuation signs", "kind": "exact algebraic real signs",
                   "values": [str(value) for value in values], "signs": signs, "result": "PASS"})
    identity("Goldman overlap idempotent numerator", a**2 - a * (a + b) + a * b)
    identity("Goldman overlap value at b=0", (a / (a + b)).subs(b, 0) - 1)
    identity("Goldman overlap value at a=0", (a / (a + b)).subs(a, 0))

    # The two roots have the same parameter r=t/x. This is a symbolic reduction,
    # not a sampled calculation in a finite quotient.
    relations = sp.groebner([u**2 - u - r, v**2 - v - r], u, v, r,
                           order="lex", domain=sp.QQ)
    delta, denominator = u - v, 2 * u - 1
    remainder = relations.reduce(sp.expand(delta**2 - denominator * delta))[1]
    assert remainder == 0
    checks.append({"name": "Cech idempotent cleared denominator",
                   "kind": "Groebner reduction over Q", "remainder": str(remainder), "result": "PASS"})
    identity("Cech idempotent under multiplication", (delta / denominator).subs(v, u))
    identity("Cech idempotent under conjugation", (delta / denominator).subs(v, 1 - u) - 1)
    identity("quadratic discriminant", sp.discriminant(u**2 - u - r, u) - (1 + 4 * r))

    node_x, node_y = s**2 - 1, s * (s**2 - 1)
    identity("nodal normalization lies on the cubic", node_y**2 - node_x**2 * (node_x + 1))
    assert [node_x.subs(s, sign) for sign in (-1, 1)] == [0, 0]
    assert [node_y.subs(s, sign) for sign in (-1, 1)] == [0, 0]
    checks.append({"name": "two distinct normalization points above the node",
                   "kind": "exact substitution", "points": [-1, 1], "result": "PASS"})
    identity("nodal normalization inverse off x=0", node_y / node_x - s)
    identity("GKU square-root representative", (1 + 2 * u)**2 - 1 - 4 * (u**2 + u))

    # A proposed replacement exponent 3 puts both endpoint valuations
    # on the same side of zero, so these tests distinguish the needed data.
    control = [int(sp.sign(3-alpha)), int(sp.sign(3-2*alpha))]
    assert control == [1, 1]
    checks.append({"name": "unused exponent 3 fails sign change",
                   "kind": "negative control", "signs": control, "result": "PASS"})

    source = Path(__file__).read_bytes()
    result = {
        "status": "PASS", "checked_at_utc": datetime.now(timezone.utc).isoformat(),
        "python": platform.python_version(), "sympy": sp.__version__,
        "program_sha256": hashlib.sha256(source).hexdigest(),
        "checks": checks, "check_count": len(checks),
        "scope": "Exact algebra only; geometric and cohomological claims have separate proofs and readings.",
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": result["status"], "check_count": len(checks),
                      "program_sha256": result["program_sha256"]}))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Run the four finite algebra certificates cited as Picard polynomial checks.

Run from any working directory with Python 3 and SymPy. This checks finite
symbolic identities only; the geometric proofs are in the first paper.
"""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import datetime
import hashlib
import json
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "code/output"
JOBS = [
    ("rational_graph", "code/first_paper/", "VOL_III_C_PICARD_imperfect_graph_certificate", 24),
    ("elliptic_graph", "code/first_paper/", "VOL_III_C_PICARD_abelian_graph_certificate", 19),
    ("elliptic_factors", "audits/VOL_III_C_PICARD_B2q_current/code/", "VOL_III_C_PICARD_B2q_elliptic_certificate", 11),
    ("threefold_charts", "audits/VOL_III_C_PICARD_B2q_current/code/", "VOL_III_C_PICARD_B2q_local_geometry_certificate", 11),
]


def run(job):
    name, directory, stem, expected = job
    script = ROOT / directory / (stem + ".py")
    output_dir = script.parent / "output" if "first_paper" in directory else script.parent.parent / "output"
    output_dir.mkdir(parents=True, exist_ok=True)
    command = [sys.executable, str(script)]
    result = subprocess.run(command, capture_output=True, text=True, cwd=ROOT)
    (OUT / ("VOL_III_C_PICARD_" + name + ".stdout.txt")).write_text(result.stdout)
    (OUT / ("VOL_III_C_PICARD_" + name + ".stderr.txt")).write_text(result.stderr)
    if result.returncode:
        raise RuntimeError(f"{name}: exit code {result.returncode}")
    certificate = output_dir / (stem + ".json")
    data = json.loads(certificate.read_text())
    if "runs" in data:
        values = [v for row in data["runs"] for v in row["assertions"].values()]
    else:
        values = [row["passed"] for row in data["checks"]]
    if len(values) != expected or not all(v is True for v in values):
        raise RuntimeError(f"{name}: wrong assertion count or failed assertion")
    return {
        "name": name,
        "command": command,
        "script": str(script.relative_to(ROOT)),
        "script_sha256": hashlib.sha256(script.read_bytes()).hexdigest(),
        "certificate": str(certificate.relative_to(ROOT)),
        "certificate_sha256": hashlib.sha256(certificate.read_bytes()).hexdigest(),
        "assertions": len(values),
        "passed": True,
    }


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(run, JOBS))
    summary = {
        "program": "Picard polynomial checks",
        "date_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "python": sys.version,
        "results": results,
        "total_assertions": sum(row["assertions"] for row in results),
        "all_passed": True,
        "scope": "Exact finite algebra only. Normality, Albanese identities and stabilization require the paper's written proofs.",
    }
    dest = OUT / "VOL_III_C_PICARD_picard_polynomial_checks.json"
    dest.write_text(json.dumps(summary, indent=2) + "\n")
    print(f"PASS: {len(results)} certificates; {summary['total_assertions']} assertions.")
    print(dest)


if __name__ == "__main__":
    main()

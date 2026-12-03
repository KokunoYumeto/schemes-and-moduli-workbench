#!/usr/bin/env python3
"""Run the recovered exact program and compare its complete mathematical record."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import subprocess
import sys


def main():
    base = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser()
    parser.add_argument('--output-dir', type=Path, default=base/'replay')
    args = parser.parse_args()
    output = args.output_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)
    program = base/'programs/VOL_III_D_SCHEMES_henselian_identity_checks.py'
    result_path = output/'henselian_identity_checks_current.json'
    env = os.environ.copy()
    env.pop('PYTHONOPTIMIZE', None)
    run = subprocess.run(
        [sys.executable, '-B', str(program), '--output', str(result_path)],
        cwd=base, env=env, capture_output=True, check=True)
    (output/'stdout.txt').write_bytes(run.stdout)
    (output/'stderr.txt').write_bytes(run.stderr)
    current = json.loads(result_path.read_text())
    expected = json.loads((base/'expected/henselian_identity_checks_current.json').read_text())
    ignored = ['checked_at_utc', 'python']
    normalize = lambda record: {k: v for k, v in record.items() if k not in ignored}
    if normalize(current) != normalize(expected):
        raise SystemExit('The exact result differs from the checked expected result.')
    report = {
        'status': 'PASS', 'exit_code': run.returncode,
        'assertions_enabled_in_child': True,
        'program_sha256': hashlib.sha256(program.read_bytes()).hexdigest(),
        'output_sha256': hashlib.sha256(result_path.read_bytes()).hexdigest(),
        'check_count': current['check_count'],
        'comparison_ignored_fields': ignored,
        'expected_run_metadata': {k: expected[k] for k in ignored},
        'current_run_metadata': {k: current[k] for k in ignored},
        'all_other_fields_identical': True,
    }
    (output/'run_report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()

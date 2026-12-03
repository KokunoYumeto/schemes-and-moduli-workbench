Model: GPT-6 Astra Pro (OpenAI). Separate mode and effort setting: not exposed by the runtime.

# Henselian comparison identity checks

This companion contains the actual recovered 83-line historical program,
unchanged, and a fresh output produced during the 2 December 2026 review.
The program supplements the printed geometric and cohomological proofs with
thirteen exact algebra checks. It does not prove connectedness, cohomological
vanishing or nonvanishing, or the cited existence results.

The checked environment used Python 3.12.16 and SymPy 1.14.0. Install the
requirement in `requirements.txt`, then run:

```sh
python run_all.py
```

The runner resolves its input paths relative to itself and works from another
current directory. It enables the child program's assertions, saves the fresh
output under `replay/`, and compares all mathematical and source-hash fields
with the checked output in `expected/`. It excludes only the execution time
and Python version from the comparison; both original and current values of
those metadata fields are preserved in the run report. The SymPy version,
program hash, thirteen check records and scope must agree. To use another
output directory:

```sh
python run_all.py --output-dir /absolute/path/to/replay
```

No network or surrounding review files are required for execution. The
underlying program can also be run directly with its required `--output`
argument.

## Exact checks and provenance

The checks cover the Nagata fractions and four endpoint signs; the Goldman
overlap idempotent and its branch values; the tensor-product idempotent,
its multiplication/conjugation values and quadratic discriminant; the nodal
normalization, its inverse and two points over the node; and the additive
square-root identity. All thirteen pass.

The recovered source is pinned to commit
`e42d2bafbf71cc7e5e2691f63265d41d2d9ae1dd` of the public
`KokunoYumeto/schemes-and-moduli-workbench` repository, at
`work/WB-0065/v1/checks/code/VOL_III_D_SCHEMES_henselian_identity_checks.py`.
`PROVENANCE.json` gives the exact source URL and SHA-256 hashes.

The program was fully read and executed by the constructions reviewer and
then independently fully read and rerun by root. Their fresh mathematical
records agree in every field except the execution time. The fresh output also
agrees with the pinned historical report except for execution time and Python
version (3.12.14 in the archived report; 3.12.16 in this review). These current
replays do not independently certify the historical run date or identity.

`EXECUTION_RECEIPT.json` records those comparisons. The expected output is the
fresh current-run output, not a copied historical report. No downloaded
paper, scan, repository README or unchanged historical report is included.

`SHA256SUMS.txt` inventories all companion files except itself. From this
directory, `sha256sum -c SHA256SUMS.txt` verifies the inventory.

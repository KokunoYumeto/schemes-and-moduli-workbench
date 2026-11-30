# Verifier path correction

The first invocation of `VOL_III_D_SCHEMES_19_verify_successor.py`
exited 1 after its 250 equation-expression checks and the 188 unit hash
checks. The new checker incorrectly attempted to open
`RECORDS.json`; Python raised `FileNotFoundError`.
No mathematical unit, sealed input, or central table was changed.

The original accepted-cohort validator was consulted for its actual
paths: `stacks_units/RECORDS.jsonl` and
`VOL_III_D_SCHEMES_STACKS_HOMES.tsv`. The two checker
paths were corrected. This was an administrative checker error,
not a source-proof, native-proof, or LaTeX compilation failure.
The separate final verification JSON records the subsequent result.

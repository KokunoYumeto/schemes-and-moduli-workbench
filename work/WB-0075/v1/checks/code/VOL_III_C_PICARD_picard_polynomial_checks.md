# Picard polynomial checks

This is the program named once in the first paper. It runs four exact algebra
certificates and verifies their output counts and success flags. Python 3.12
and SymPy 1.14.0 were used for the recorded run.

From the volume folder, run:

```sh
python code/VOL_III_C_PICARD_picard_polynomial_checks.py
```

Expected terminal result: `PASS: 4 certificates; 65 assertions.` The JSON
summary is written to `code/output/VOL_III_C_PICARD_picard_polynomial_checks.json`.
The summary records program and certificate hashes. Individual stdout/stderr
files and detailed certificates are retained at the paths it lists.

| Certificate | Assertions | Mathematical scope |
|---|---:|---|
| Rational graph | 24 | Birational substitutions, characteristic-p derivatives, and normalization identities for p=2,3,5. |
| Elliptic graph | 19 | Gradients, singular-locus ideal, finite-field arithmetic, transversality, and cusp identities in characteristic three. |
| Elliptic factors | 11 | Flex equations and ordinary/supersingular elliptic factors. |
| Threefold charts | 11 | Local equations and the displayed resolution-chart identities. |

These are exact finite algebra checks. They do not certify global geometric
normality, Picard or Albanese functor identities, or stabilization. Those
arguments are printed and separately checked in the paper. The component
programs identify their earlier AI-produced mathematical source and the small
editorial changes made for this volume.

# Paper 22 exact controls

The four core programs and the separate audit-only supplement use only Python 3.12 standard-library modules and require no input files. To reproduce an isolated run, copy one program into an otherwise empty directory and run the corresponding command there:

```sh
python3 check_from_definitions.py
python3 referee_source_controls.py
python3 cubic_trace_discriminant.py
python3 frobenius_orientation_control.py
python3 shtuka_source_orientation.py
```

Each program prints JSON. Its exact expected output is the matching `.json` file in this directory. `clean_reruns.json` records the four core runs; `background_clean_rerun.json` records the fifth, audit-only run. The receipts identify Python 3.12.16, exact commands, program and output SHA-256 hashes, initial directory contents, zero exit status, empty standard error, and byte-for-byte output equality.

## Core checks

| Program | What is computed | Deliberately false controls and limits |
|---|---|---|
| `check_from_definitions.py` | Semilinear trace identities over $\mathbf F_4/\mathbf F_2$; finite-support Laurent matrix transport over nilpotent rings; partial-resolution Hom shifts; kernels and images for 42 actual cyclic scalar actions; all 5,913 permutations through degree 7; a semilinear element over $\mathbf F_9$; Artin–Schreier different exponents; and the cotangent relation derived from $d(x^2)$. There are 48 trace cases and 48 strict-threshold jet cases. | Rejects equality in the jet threshold, retention of the entire longer initiating jet, equal resolution lengths, a falsely trivial scalar action, an extra field-order relation on the global monodromy element, and a tame substitute for the wild different. The Laurent support cap is an assertion, never silent truncation. The geometric Ext range is supplied to the degree calculation; this code does not prove that range. |
| `referee_source_controls.py` | An exact rational $2\times 2$ special deformation retract, including the operator $A=b/2$. | Rejects two printed Crainic matrix identities and passes their repairs. The harmless placement of a factor that is zero under the hypotheses is explicitly excluded from the false-identity count. |
| `cubic_trace_discriminant.py` | Multiplication by $s$ and its trace Gram matrix for $s^3+a_1s+a_0-t$; the determinant, its characteristic-2 degeneracy, and the forced constant coefficient in the source counterexample. | Computes the determinant from the algebra rather than merely inserting the expected formula. Arbitrary formal normalization, necessity and sufficiency over finite DVR extensions, and the general corrected lifting assertion are proved in the paper, not by this program. |
| `frobenius_orientation_control.py` | The intermediate orientation switch in the proof of Pappas–Rapoport Proposition 2.2, p. 8, in $\mathbf F_2[u]/(u^8)$. | The printed switch fails at $u^2$, while the corrected expression passes. This is not a counterexample to the proposition. |

## Audit-only background supplement

`shtuka_source_orientation.py` checks the identity immediately before equation (6.4.1) in Viehmann–Wedhorn, arXiv:2506.01740v1, Theorem 6.31. For $G=\mathbf G_m$ over $\mathbf F_2[z]/(z^7)$, with $g=b=b_0=h_1=1$ and $h_2=1+z^2$, the printed right side differs from the left side at $z^4$ and $z^6$. The corrected second factor $\phi(g)h_2\phi(g)^{-1}$ gives equality. Coefficient Frobenius fixes $z$ and the displayed coefficients.

The required congruence-coset containment survives the correction. Neither Theorem 6.31 nor Corollary 6.32 is refuted. The program and source are background for the audit, not inputs to the manuscript’s theorems. The external cutoff inputs and the separate orientation conventions in Corollary 6.34 and Lemma 6.35 were not re-proved.

## Scope of verification

These programs perform exact finite computations. They are not formal certificates for the geometric counting theorems. The mathematical arguments concerning arbitrary coefficient rings, infinite-dimensional deformation problems, slopes, patching, specialization, and component bounds are checked separately in the proof and referee records. A successful finite run does not complete an independent reconstruction or a final-release gate.

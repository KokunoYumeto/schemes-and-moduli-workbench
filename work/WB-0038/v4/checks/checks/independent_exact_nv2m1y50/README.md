# Paper 1: independent exact controls and additional original-program rerun

## Results

The new independently implemented checker passed its first execution: **7 groups, 160 exact checks, including 28 rejected false equalities**. A separate analytical control proves the requested strict inequality \(2/e<1\) using \(e>5/2\), with its rational certificate checked by the program.

The additional historical checker ran unchanged and passed **44 checks: 41 mathematical checks and 3 integrity checks**. Both processes exited with status 0 and produced empty stderr logs.

The new implementation uses only Python's standard library. All its numerical calculations use `fractions.Fraction`; polynomial coefficients are exact. The cyclotomic calculation uses the explicit relation \(\omega^2=-1-\omega\) in \(\mathbb Q[\omega]\).

## Independence and provenance

The new source was written and first executed before this worker read either historical checker's code. Its inputs were the parent-assigned controls and the relevant paper-1 manuscript statements, including the exterior-coefficient formula and the normalized positive path. It is an independent computational implementation, with this source exposure explicitly recorded. The earlier recovered blind Theorem C proof record remains a separate artifact and was not edited in this task.

The independent run directory was newly created and observed empty. Immediately before execution, it contained only `independent_exact_checks.py`. The additional historical run used a separate newly created, initially empty subdirectory. Its two pre-execution entries were the unchanged historical script and its exact original integrity fixture.

Independent first execution: **2026-12-06T23:56:20.807373+00:00**, completed at **2026-12-06T23:56:20.856789+00:00**.

Independent source SHA-256:

```text
8c6ccad360698de93abf5a03679398ebc41d6a52bf58d9da3d8b9c2731a9cff5
```

The complete invocation, Python version, pre-execution directory listing, source hash, timestamps, and exit status are recorded in `INDEPENDENT_RUN.json`. The full per-check results are in `INDEPENDENT_STDOUT.json`.

## Exact controls and their scope

| Group | Checks | Rejected false equalities | Exact content |
|---|---:|---:|---|
| Rank-one cutoff and full product | 48 | 15 | Diagonal matrices of dimensions 1 through 8; largest \(N-1\) entries versus the full product; the empty-cutoff endpoint is included. |
| Exterior coefficients | 27 | 3 | Rank-one and rank-two positive diagonal \(3\times3\) matrices; coefficient degrees 0 through 3; ordered-distinct normalization and the trace-norm bound. |
| Original compact diagonal | 43 | 2 | The empty product and all truncations \(N=1,\ldots,20\) of \(K=-\operatorname{diag}(1/(2n))\). |
| Nilpotent and Jordan matrices | 11 | 2 | Exact characteristic and determinant polynomials, ranks, kernel dimensions, and algebraic versus geometric multiplicity. |
| Cyclotomic identity | 6 | 2 | Exact multiplication in \(\mathbb Q[\omega][z]\), with \(\omega^2+\omega+1=0\). |
| Noncommuting normalized matrices | 20 | 4 | An exact commutator, a symbolic determinant numerator, and rational normalized determinants at seven specified parameters. |
| Scalar logarithm correction | 5 | 0 | Exact normalized scalar and rational certificate for the separately proved analytical inequality. |
| **Total** | **160** | **28** | The analytical rejection of \(2/e=1\) is stated separately. |

### 1. Rank-one cutoff versus the full product

For \(1\le N\le8\), the checker uses
\[
A_N=\operatorname{diag}(1/2,1,\ldots,1),\qquad
B_N=\operatorname{diag}(2,1,\ldots,1),\qquad A_NB_N=I_N.
\]
The full products are \(1/2\), \(2\), and \(1\), respectively. For \(N\ge2\), the products of the largest \(N-1\) singular values are \(1\), \(2\), and \(1\), respectively, giving the explicit failed equality \(1\ne1\cdot2\). At \(N=1\), every cutoff is an empty product equal to 1; the program treats that boundary separately. It also checks the empty determinant.

These are finite products with a specified cutoff. The infinite-algebra generalized singular-value calculation belongs to the mathematical proof record; it is not inferred from these dimensions.

### 2. Exterior coefficients and the two false equalities

The tested singular-value lists are \((2,0,0)\) and \((2,3,0)\). For degrees \(k=0,1,2,3\), the program computes coefficients of \(\det(I+z\operatorname{diag}(s))\), sums over increasing indices, and sums over ordered distinct indices. It checks
\[
e_k(s)=\frac1{k!}\sum_{(i_1,\ldots,i_k)\text{ distinct}}s_{i_1}\cdots s_{i_k}
\le\frac{(\sum_i s_i)^k}{k!}.
\]
At degree two, the rank-two example gives \(e_2(2,3,0)=6\), the increasing-index sum divided again by \(2!\) gives 3, and the trace-norm upper bound gives \(25/2\). The rank-one example gives \(e_2(2,0,0)=0\), while its trace-norm upper bound is 2. These exact values reject both proposed false equalities. Degree zero and coefficients beyond the rank are included.

### 3. Original compact-diagonal truncations

For every integer \(1\le N\le20\), the checker evaluates the finite product directly and compares it with a separately formed binomial expression:
\[
\prod_{n=1}^{N}\left(1-\frac1{2n}\right)
=\frac{\binom{2N}{N}}{4^N}.
\]
It also verifies positivity and strict decrease at these twenty steps. The endpoint \(N=0\) is the empty product 1. At \(N=2\), the computed product is \(3/8\); the unrelated telescoping value \(1/(N+1)=1/3\) and the incorrect denominator \(2^N\) are rejected explicitly.

This program makes no claim about the infinite product or trace-class membership from the twenty truncations. Those require the separate operator-theoretic and series arguments.

### 4. Nilpotent and Jordan controls

Let \(N\) be the \(3\times3\) nilpotent matrix with ones immediately above the diagonal, and let \(J=2I+N\). The checker obtains
\[
\dim\ker N=1,\quad\dim\ker N^2=2,\quad\dim\ker N^3=3,
\]
\[
\det(I+zN)=1,\qquad
\det(\lambda I-J)=(\lambda-2)^3,\qquad
\det(I+zJ)=(1+2z)^3.
\]
The geometric multiplicity of the eigenvalue 2 is 1, while its algebraic multiplicity is 3. Accordingly, \(\operatorname{tr}J=6\), and the geometric-multiplicity expression gives 2. At \(z=1\), the determinant is 27. The program rejects both the incorrect trace and determinant obtained by using geometric multiplicity.

### 5. Cyclotomic identity

An element of \(\mathbb Q[\omega]\) is represented as a pair \((a,b)\) for \(a+b\omega\). Multiplication is implemented as
\[
(a+b\omega)(c+d\omega)
=(ac-bd)+(ad+bc-bd)\omega.
\]
The resulting polynomial multiplication gives
\[
(1-z)(1-\omega z)(1-\omega^2z)=1-z^3.
\]
The checker rejects replacing the last rotation by a second \(\omega\), and it rejects a quadratic exponent on the right. No approximate complex root or tolerance is used.

### 6. Noncommuting normalized positive matrices

The inputs are
\[
C=\begin{pmatrix}0&0\\0&1\end{pmatrix},\qquad
D=\begin{pmatrix}2&1\\1&1\end{pmatrix}.
\]
Their exact commutator is
\[
CD-DC=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\]
The program computes the determinant numerator symbolically:
\[
\det(C+\varepsilon D)=\varepsilon^2+2\varepsilon.
\]
It then checks
\[
\det\left(\frac{C+\varepsilon D}{1+\varepsilon}\right)
=\frac{\varepsilon^2+2\varepsilon}{(1+\varepsilon)^2}
\]
at \(\varepsilon=0,1/8,1/4,1/2,1,2,4\), and checks positive leading principal minors at each positive listed parameter. At \(\varepsilon=1\), the value is \(3/4\). Omitting the denominator gives 3; using only one power gives \(3/2\); averaging determinants gives \(1/2\). All three false values are rejected.

### 7. Exact scalar correction and the analytical control

In \(M_1\), set \(C=1\) and \(\varepsilon=1\). Then
\[
\log\left(\frac{C+\varepsilon}{1+\varepsilon}\right)=\log1=0,
\qquad
\exp0=1.
\]
Subtracting \(\varepsilon\) in place of \(\log(1+\varepsilon)\) gives \(\log2-1\), whose exponential is \(2/e\). The positive-term series for \(e\) proves
\[
e=\sum_{k=0}^\infty\frac1{k!}>1+1+\frac12=\frac52,
\qquad
0<\frac2e<\frac45<1.
\]
The strict first inequality follows because the remaining series terms are positive; the next term is \(1/6>0\). The checker verifies the exact rational partial sum, this positive next term, \(2/(5/2)=4/5\), and \(4/5<1\). The series-positivity proof is the analytical control; the program does not pretend to represent \(e\) as a rational number or infer an infinite conclusion from a numerical sample.

## Additional historical check programs

The v1 root listing contains one child directory, `checks`. Its complete recursive tree has **60 entries** and reports `truncated=false` at tree SHA:

```text
f4726186e10fa2ac5c5afc1af3d1a78c7c858ae0
```

The full tree and classification are preserved in `ORIGINAL_V1_PROGRAM_INVENTORY.json`. The following five Python programs occur in that tree:

| Original path under `work/WB-0038/v1/checks/` | Bytes | Treatment |
|---|---:|---|
| `code/VOL_III_D_SCHEMES_finite_determinant_checks.py` | 3,533 | Parent already reran this program; its logs are in the enclosing checks directory. |
| `records/ega_audit/VOL_III_D_SCHEMES_PAPER14_finite_checks.py` | 3,533 | Exact duplicate of the preceding program: Git blob `30c8e7ba53cdc3c725799019da4ac257cee76d03`. |
| `records/trace_blind/VOL_III_D_SCHEMES_14_exact_checks.py` | 6,534 | Additional unique substantive checker, rerun unchanged here. |
| `code/VOL_III_D_SCHEMES_build.py` | 4,123 | Build utility; excluded from this task as requested. |
| `code/VOL_III_D_SCHEMES_render_paper14.py` | 837 | Rendering utility; excluded from this task as requested. |

Source inventory: [v1 directory](https://github.com/KokunoYumeto/schemes-and-moduli-workbench/tree/main/work/WB-0038/v1), with the immutable checks-tree SHA above. Additional script: [original exact checker](https://github.com/KokunoYumeto/schemes-and-moduli-workbench/blob/main/work/WB-0038/v1/checks/records/trace_blind/VOL_III_D_SCHEMES_14_exact_checks.py).

### Unchanged additional-program rerun

The script has Git blob `2f74d6145088e2d237b1fd0e208da1dc0262319f` and SHA-256:

```text
26ca6145905144e0566be7c07e06fc0a4d02e8dfb39905ce068be216f83b4a0c
```

It requires its original reconstruction Markdown as an integrity fixture. That fixture was fetched by Git blob `bd622d7063b4099cc80df2473c2a0b34426d1fda`, verified at 32,311 bytes, and set read-only with mode `0444`. Its SHA-256 before and after the run is:

```text
92284e06b96a01eded4c9a431ac02279ed94c27fcff90487c4f3eda62c7757f2
```

The fixture was restored byte for byte to meet the unchanged program's existing checks. It was not used to construct the independent checker. The historical program and fixture both had their Git blob hashes recomputed locally from `blob <byte-count>\0<content>` before execution.

After the run, the parent requested that unchanged repository inputs remain outside the deliverable directory. Both input files were moved to `/tmp/trace-additional-inputs-xtoj48zn`, and their SHA-256 values were checked again after the move. `ORIGINAL_INPUT_LOCATIONS.json` records their current paths, immutable blob URLs, hashes, and the relocation time. The original execution metadata retains the actual working directory used for that execution. The deliverable directory contains no duplicate of the historical proof fixture or checker source.

Execution began at **2026-12-06T23:57:22.274658+00:00** and ended at **2026-12-06T23:57:23.360830+00:00**, using SymPy **1.14.0**. Its 41 mathematical checks cover finite resolvent identities, mixed rank-one coefficients and polarization, rank-vanishing boundaries, finite coefficient identities, Jordan and nilpotent examples, scalar normalized-log identities, explicit diffuse scalar examples, finite harmonic-polynomial integrals, and origin-zero coefficients. It also checks the fixture hash before and after execution and the fixture's read-only mode.

The historical program includes an explicit scalar limit and symbolic scalar integrals. Their scope is those displayed scalar expressions. Neither its output nor the new finite checker establishes arbitrary infinite-dimensional trace limits, determinant multiplicativity, semicontinuity, or entire-function growth.

## Reproduction

For the independent checker, use Python 3.12 or another compatible Python 3 version; it has no external package dependency. The recorded command was:

```text
/opt/codex/runtimes/codex-primary-runtime/dependencies/python/bin/python -I independent_exact_checks.py
```

Run it from a new directory containing only a copy of the source to reproduce the original clean-directory setup. Its JSON report is written to stdout; a failed check raises an exception and exits nonzero.

For the additional historical checker, install the recorded SymPy version, copy the exact script and fixture into a new directory, and preserve the fixture's read-only mode. The recorded command was:

```text
/opt/codex/runtimes/codex-primary-runtime/dependencies/python/bin/python -I VOL_III_D_SCHEMES_14_exact_checks.py
```

The script writes its detailed results JSON next to itself and reports the result path and counts on stdout.

## Files produced

The top-level directory contains the new source, `README.md`, `INDEPENDENT_RUN.json`, `INDEPENDENT_STDOUT.json`, `INDEPENDENT_STDERR.txt`, `ORIGINAL_V1_PROGRAM_INVENTORY.json`, `ORIGINAL_INPUT_LOCATIONS.json`, and the concise `STATUS.json` report.

The `original_additional_run` subdirectory contains `ORIGINAL_ADDITIONAL_RUN.json`, stdout and stderr logs, and the detailed `VOL_III_D_SCHEMES_14_exact_checks_results.json` generated by the historical program. Its unchanged source and original read-only fixture are retained only at the `/tmp` input paths recorded above.

All activity in this task concerned paper 1. No later-paper work was performed.

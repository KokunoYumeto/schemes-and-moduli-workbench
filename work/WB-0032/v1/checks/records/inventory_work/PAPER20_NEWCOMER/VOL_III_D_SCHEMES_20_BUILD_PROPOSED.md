# Build Paper XX — proposed metadata for root review

## Inputs and reproduction

The local mathematical inputs are `VOL_III_D_SCHEMES_20_quotients_torsors.tex` and `VOL_III_D_SCHEMES_20_references.bib`. The standalone article uses standard TeX packages and no external TeX includes, figures, custom styles or mathematical data files. Its author field is empty. Original exposition: CC0 1.0.

From the paper directory:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -g VOL_III_D_SCHEMES_20_quotients_torsors.tex
```

From the deliverable root:

```sh
python checks/code/VOL_III_D_SCHEMES_build.py paper/VOL_III_D_SCHEMES_20_quotients_torsors.tex
```

The shared wrapper supplies the task-local format-cache repair when needed. The existing build record reports pdfTeX 3.141592653-2.6-1.40.26 (TeX Live 2025/dev/Debian), exit code 0, no overfull boxes and no unresolved references or citations. The final log reports 11 pages. Its first pass has the ordinary changed-label rerun warning; the later pass completes and latexmk reports every target up to date. This metadata preparation did not rerun compilation.

The reviewed V2 bytes are:

| Input | SHA256 |
|---|---|
| TeX | `036f547c6999486b037f7ef2b66e8c559e5da9689d7ffff37d8e903e14637ddd` |
| Bibliography | `b7af4c7a85379ca56ffe26cb9682db5386c98992e81641d46abc700ab19cffac` |
| PDF, 11 pages | `51ed35ce1060c34b1e2b397bcf279aba70026c870dd5fe3dac81249979090db5` |
| Existing build JSON | `1c122797e0bb849d01d0117aaaf4279f4fb6d64927a9d15ea4638c535b5e0f33` |
| Existing build log | `7dfd2ccf8bd2740f499243340203408dedc07e6e0f1380a1c05a773ebb4d1212` |

A rebuild may change PDF metadata. The review binds the accepted snapshot, rather than every future rebuild.

## Rendering and actual readings

From the deliverable root:

```sh
python checks/code/VOL_III_D_SCHEMES_render_paper20.py --output /tmp/VOL_III_D_SCHEMES_paper20_pages
```

The renderer uses Poppler at 110 dpi and PyMuPDF for extraction/metadata. Rendering is not a page-viewing event. Root's actual complete V2 visual and text reading covers pages 1–11 in four groups and is recorded in `checks/records/paper20_root/VOL_III_D_SCHEMES_20_v2_visual_read.json`, SHA256 `c71cf5b72353b0830658cddd9b239d72c22fbc468c459838ade1c249d31937c7`.

The separate newcomer reader completed the entire V1 PDF text and then a fresh entire V2 PDF-text reading, including references. The V1 visual scope of that reader was only pages 1, 2, 3 and 11; the V2 newcomer event makes no image-inspection claim. Both immutable receipts are in `records/inventory_work/PAPER20_NEWCOMER/`. The final V2 receipt is `VOL_III_D_SCHEMES_20_NEWCOMER_V2_RECEIPT.json`, SHA256 `f0016252e8baf370c3ebc8efb14112bf11bb38c2e79938c5e2e075d2bab49f3c`.

The mathematical proof review, exact published-source comparisons and statement-only reconstruction are distinct parent-controlled records. None is inferred from the build, the newcomer reading or this metadata preparation. Same-model checking is not human or different-model verification.

## Finite arithmetic and its boundary

The executable `checks/code/VOL_III_D_SCHEMES_20_finite_hopf_check.py` implements exact characteristic-two checks for the finite dual-number Hopf example and its trivial torsor. To make a new, separately dated record in scratch:

```sh
python checks/code/VOL_III_D_SCHEMES_20_finite_hopf_check.py --record /tmp/VOL_III_D_SCHEMES_20_finite_hopf_new_run.json
```

The record path must not already exist. Its declared scope is the finite example; it does not replace the general quotient, descent, Hopf-classification or alpha_p proofs. This metadata task inspected its interface and declared output scope but did not rerun it or create a new mathematical check event. Root binds the actual existing arithmetic event in the publication gate.

## Native format and integration

The twelve printed units concern algebraic geometry. Their native export and central identity/Stacks comparison records are separate integration gates; this proposed build sheet does not establish their completion or an upstream Stacks build containing them. The paper's printed Corollary 3.3 may retain its paper environment while any native export must use the permitted native environment and preserve the paper identity. No existing native unit, accepted assembly or central record was changed by this preparation.

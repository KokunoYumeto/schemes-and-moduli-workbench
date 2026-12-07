# Build and verification

Source: `AUDIT_WAITING_PAPERS_20261206_picard_covers.tex`, 95,702 bytes, SHA-256 `578f4d6284aca0ccfe9d06fb2153c3f64c2fc83f0b7249dea1722cadb1a62be9`.

PDF: `AUDIT_WAITING_PAPERS_20261206_picard_covers.pdf`, 589,186 bytes, 26 pages, SHA-256 `fb0a0f437eec561be3485972640878bdf828bb8c0d147edec190c50d2a2c7c6f`.

The self-contained source uses pdfLaTeX and an inline bibliography. From the directory holding the TeX file, run this command three times:

```sh
pdflatex -interaction=nonstopmode -halt-on-error AUDIT_WAITING_PAPERS_20261206_picard_covers.tex
```

The audited engine was pdfTeX 3.141592653-2.6-1.40.26 (TeX Live 2025/dev/Debian). The exact executed command, environment and three exit-zero results are in `records/p22_release_build.json`; complete outputs are `records/p22_release_build_pass1.log` through `p22_release_build_pass3.log`. Machine-specific TEXMF/TEXMFVAR/TEXFORMATS/TEXFONTMAPS overrides select system trees and a writable private cache; a normal TeX installation does not need those scratch paths. The final pass has zero undefined references or citations, zero rerun warnings, and zero overfull boxes.

The exact final source contains 25 formal items, 21 proofs with matched outlines, and 80 display blocks: 20 numbered equations and 60 unnumbered displays. Its three full main theorems are in Section1. The abstract has182 whitespace-delimited tokens. The author field is empty; both original repository addresses and CC0 are preserved. Eleven bibliography keys are used in29 citation commands. The final inventory has52 labels and83 references, with no unresolved or duplicate labels or missing/unused bibliography keys.

Every page appearance has actual visual inspection. Root viewed final pages1–13. The nonediting referee viewed all initial pages14–26, identified four malformed discriminant glyphs, then freshly rendered the corrected PDF. Pages14–22 are byte-identical to the inspected appearances, and final pages23–26 were actually viewed again. All corrected symbols and the alphabetized bibliography pass. The two visual receipts preserve the page-specific evidence and initial defect; clean build logs alone did not reveal the defect.

All three main theorems and both strengthened forms have a complete frozen statement-led same-model reconstruction and a complete post-freeze comparison, each read in full by root. The nonediting whole-paper referee separately checked every proof and the alternate quantitative reconstruction. Their exact exposure limits, public theorem imports and metadata limitations remain recorded. These are AI checks, not human peer review or formal certification.

Five programs in `code/picard_covers/` were independently run from otherwise empty directories under Python3.12.16 and reproduced their exact expected outputs. Four are cited by the paper; the fifth is an audit-only source-identity control. Exact commands and scope are in README.md, clean_reruns.json and background_clean_rerun.json. No local Lean formalization was executed, and the finite programs are not certificates of the global geometric arguments.

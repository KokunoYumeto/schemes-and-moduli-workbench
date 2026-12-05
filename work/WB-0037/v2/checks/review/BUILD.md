# Current build and page review

Build and visual review: 2026-12-03T01:41:53.870412+00:00. Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode.

The source builds with a normal TeX Live installation from this directory:

    pdflatex -interaction=nonstopmode -halt-on-error VOL_III_D_SCHEMES_papers_meromorphic.tex

Run the command three times to settle cross-references. The bibliography is embedded.
The recorded engine is `pdfTeX 3.141592653-2.6-1.40.26 (TeX Live 2025/dev/Debian)`. This host used the private support
directory `/tmp/vol_iiid_tex_support` through `code/stage2_build.py`; no system
configuration was changed.

The current PDF has 5 pages. The build returned zero on all three
passes, with maximum overfull width 0 pt,
0 overfull boxes exceeding 2 pt, and no unresolved
references or citations. Every rendered page was actually inspected.
Root actually inspected all 22 contact sheets and all 77 pages: EGA14, depth7, meromorphic5, nerve10, diagrams25, networks16. Equations, running heads, blank author areas, citations and page boundaries are legible and uncut; builds report no overfull boxes or unresolved references. EGA page14 and nerve page10 contain only two reference entries; shorten repetitive method prose before the final release and reinspect any rebuilt pages. This receipt binds only the source and PDF hashes in the build report, not later edits. This is a layout review, not a proof certificate.

Source SHA-256: `87e8194eb3d2444fbe8f1e2ebf28f8bbad5f6858283c37bf489ae06dfbfc1976`.

PDF SHA-256: `d2ead531789004f2082503d1d70e990291f7b98659325c6ecd7652a86f82b650`.

The exact build report and dated page-review record accompany the manuscript
under `research/stage2/root_checks/`.

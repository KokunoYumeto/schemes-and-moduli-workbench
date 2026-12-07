# Current build and page review

Build and visual review: 2026-12-03T01:41:53.870412+00:00. Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode.

The source builds with a normal TeX Live installation from this directory:

    pdflatex -interaction=nonstopmode -halt-on-error VOL_III_D_SCHEMES_papers_depth.tex

Run the command three times to settle cross-references. The bibliography is embedded.
The recorded engine is `pdfTeX 3.141592653-2.6-1.40.26 (TeX Live 2025/dev/Debian)`. This host used the private support
directory `/tmp/vol_iiid_tex_support` through `code/stage2_build.py`; no system
configuration was changed.

The current PDF has 7 pages. The build returned zero on all three
passes, with maximum overfull width 0 pt,
0 overfull boxes exceeding 2 pt, and no unresolved
references or citations. Every rendered page was actually inspected.
Root actually inspected all 22 contact sheets and all 77 pages: EGA14, depth7, meromorphic5, nerve10, diagrams25, networks16. Equations, running heads, blank author areas, citations and page boundaries are legible and uncut; builds report no overfull boxes or unresolved references. EGA page14 and nerve page10 contain only two reference entries; shorten repetitive method prose before the final release and reinspect any rebuilt pages. This receipt binds only the source and PDF hashes in the build report, not later edits. This is a layout review, not a proof certificate.

Source SHA-256: `703b0e67f43a78b952ce781636c690883b5d59cc6aeabe24f2df5bb95fea0cfc`.

PDF SHA-256: `782797db90e84198bf8e0c4b048b8b86c94a51271a2b787fe80956cbb5c1e7c1`.

The exact build report and dated page-review record accompany the manuscript
under `research/stage2/root_checks/`.

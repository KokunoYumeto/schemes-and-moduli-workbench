# Build

Engine used: pdfTeX 3.141592653-2.6-1.40.26 (TeX Live 2025/dev/Debian), running LaTeX through `pdflatex`. Python 3 is used only to drive the build. The bibliography is inside `paper.tex`; there are no local TeX inputs, custom styles, figures or bibliography files.

From this directory run:

```sh
python3 build.py
```

The script runs `pdflatex -interaction=nonstopmode -halt-on-error paper.tex` three times. If the TeX installation has no `pdflatex.fmt`, it creates a temporary format and font map using the installed Debian TeX trees. It installs nothing and accesses no network. On an initialized TeX Live installation the three `pdflatex` commands can be run directly. Required standard packages are `fontenc`, `inputenc`, `lmodern`, `amsmath`, `amssymb`, `amsthm`, `mathtools`, `microtype`, `geometry` and `hyperref`.

The final pass must report no undefined references and no overfull box wider than 2 pt. The review build produced **7 pages, zero overfull boxes, zero undefined references**. All seven rendered pages were visually inspected. A fresh directory containing only the delivered source, driver, diff and review programs reproduced the same PDF text and numerical output. Exact hashes and check results are in `../BUILD_AND_VISUAL_QA.json`.

The arithmetic check requires SymPy:

```sh
python3 ../code/check_aut_numerics.py
```

Expected output: `../NUMERICAL_CHECK_OUTPUT.json`. These are finite checks, not a proof certificate.

The revision can be checked without an unchanged copy of the posted source:

```sh
python3 ../code/revise_aut.py --check-delivered .
```

It reverses `changes.diff` in memory, reapplies the revision, and requires exact equality with the delivered `paper.tex`. To regenerate from the user's extracted attachment instead, run `python3 ../code/revise_aut.py EXTRACTED_SOURCE_ROOT OUTPUT_DIRECTORY`.

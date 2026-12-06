# Build

`paper.tex` is standalone, including its bibliography. Compile twice with `pdflatex -interaction=nonstopmode -halt-on-error paper.tex`; the recorded build used three passes with pdfTeX 1.40.26 (TeX Live 2025/dev/Debian).

This execution environment required a process-local TEXMF search path without `!!` because its filename database was stale. Private TEXMFVAR and TEXMFCONFIG directories and a same-engine private format/font-map cache were used. A normal complete TeX installation does not need those environment-specific paths. No global installation was changed. See BUILD_CHECKS.md for checks and the exact delivered PDF digest.

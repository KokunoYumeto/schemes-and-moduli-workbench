# Candidate printed-source correction: EGA IV16.1.2 transition kernel

29 November2026. GPT-6 Astra (OpenAI), ChatGPT Pro mode, agent `ega_audit`; effort setting not exposed. Source-aware mathematical check, not blind or formal verification. This record does not alter a source file or the central erratum list.

While opening the principal-parts foundation for Paper XIII, the transition paragraph immediately after EGA IV16.1.2 was read in the attached transcription and then checked against the **actual original page image**. It is printed p.6, physical PDF page5 of `research_cache/paper10/EGAIV4_original.pdf`, SHA `b4277fb99c6edf8feec5b01f54368e4b8521bcd52871316c0edf6ff4ae69389e`. The inspected image is `research_cache/paper13/EGAIV4_physical005.png`. The attached TeX at `source/latex_sources/EGA_FR/source/ega4/ega4-16-fr.tex`, lines54–62, reproduces the same local issue.

Let `C` denote the pulled-back ring sheaf and `I` its augmentation kernel. The defined infinitesimal neighborhood is `C/I^(n+1)`. For `n<=m`, the canonical transition is

\[
C/I^{m+1}\longrightarrow C/I^{n+1}.
\]

Its kernel is

\[
I^{n+1}/I^{m+1}
=\bigl(I/I^{m+1}\bigr)^{n+1},
\]

an ideal of the **source** ring `C/I^(m+1)`. The printed paragraph instead uses the expression `(I/I^(n+1))^m` and refers to the augmentation ideal in the target neighborhood. Those subscripts and exponent do not describe the displayed transition. The corrected kernel formula follows immediately by quotienting the original ideal powers; no geometric hypothesis is needed.

A minimal check is `C=k[t]`, `I=(t)`, `n=m=1`. The transition is the identity of `k[t]/(t^2)`, so its kernel is zero. The printed expression has first power of the nonzero augmentation ideal and would instead kill the class of `t`. The correction above has square of that ideal and gives zero, as required.

A literal search for `16.1.2` in the supplied EGA IV errata lists returned no matching entry. That bounded search is not a historical priority claim or proof that no published correction exists. This isolated transition-description defect does not affect the principal-parts definition, locality, the affine diagonal-quotient formula, or any argument proposed for Paper XIII. Parent adjudication and any central entry remain separate.

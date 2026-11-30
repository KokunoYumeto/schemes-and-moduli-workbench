# Paper VI: two complete reading passes

Date: 2026-11-29. Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed by the runtime; agent `ega_audit`.

## Material and event boundaries

The paper is `paper/VOL_III_D_SCHEMES_06_power_series.tex`. Both readings included the title, abstract, main statements, every proof and example, credit/scope discussion, method statement, bibliography source, and rendered bibliography text. These are reading/proof-review events after exposure to the source proofs, not independent statement-only reconstructions.

The expert pass read the entire 695-line draft with SHA256 `c66653deae3b20bedc876fdd46d99722c2a9277524adb7bc4f914ba3c6893102`. The parent subsequently added the relative-lifting corollary, refined the scan022 wording, and corrected the Datta–Olander version numbers. These changes received targeted expert checks. The newcomer pass then read the complete current draft, including all additions, with SHA256 `f8a85385ba61478f4fb302fdae4a4d395674262fc83c0dd2491791ebaeb4719c`. Bibliography SHA256 at that pass: `51da2a6ca72742f5372ae5cd06ac688e77e1f2485bde04c9b8bf26269f4de17e`.

## Expert pass

No mathematical gap was found in the main arguments. The following points were checked rather than assumed:

- The coefficient map is injective for arbitrary field extensions, and coefficientwise coordinate derivations give a left inverse in finite dimension.
- The infinite-dimensional nonsplitting proof uses only finitely truncated identities into the separated target ring; it does not assume continuity of arbitrary module-valued derivations.
- The separate nonprojectivity proof uses a split embedding into a free module and preserves injectivity after reduction modulo the maximal ideal. The selected coordinate value is a unit, which makes its leading term nonzero.
- The exponential argument is entirely formal, works over every characteristic-zero coefficient field, and constructs a fraction-field derivation detecting a nonzero differential divisible by every power of $t_1$. Several variables are covered by algebraic independence over (K($t_1$)).
- The characteristic-$p$ compositum equality is proved in both directions. Finite extension of $K^p$, not finite relative rank over $k$, controls its coefficient support.
- The coefficient-adjustment lemma gives an actual lift for every square-zero $K$-algebra test. The correction has the correct sign and extends the difference from the prescribed coefficient homomorphism.
- Theorem B is a credited deduction from Tanimoto1984 and the field criterion. Its $p$-basis computation independently verifies the correct EGA relative-Frobenius injectivity and finite assembly hypotheses.
- The inseparable example correctly has free ordinary differentials but fails formal smoothness by its coefficient-field retract.
- The zero-variable boundary and the perfect-base boundary are explicit and correct.

The new relative-lifting corollary was checked in full after the original expert ranges had been read. In $C=A\oplus(A\otimes_K\Omega_{K/k})$, the coefficient map $c\mapsto(c,dc)$ is a ring homomorphism by the derivation rule. It is compatible with the ordinary $k$-structure because $d_{K/k}$ vanishes on $k$. Projection admits the stated $k$-section. Every $K$-section would give exactly the left inverse excluded by the preceding proposition. Thus the specific relative-to-$k$ clause in the archive is actually covered.

## Source/citation correction found

The initial draft attached the locators Lemma 3.33, Remark 3.34, and Example 4.8 to Datta–Olander arXiv v3. The exact v3 PDF and a comment/conditional-aware TeX counter check instead give **Lemma 3.31, Remark 3.32, and Example 4.11**. The other numbers arose from the publisher extract. The parent corrected the text and bibliography verification fields; the corrected numbers were checked in the second complete pass. This is a version-locator correction, not a change to the mathematical comparison.

Tanimoto's Theorem 3.2 is correctly credited in the abstract/introduction, theorem name, table, and proof. The original p.170 was visually inspected, confirming positive finite $n\geq1$. The EGA lifting theorem is cited with its actual sufficient hypotheses. Completed differentials are not used as a substitute for ordinary differentials.

## Newcomer pass

The overall argument can be followed in the printed order. The conventions distinguish discrete formal smoothness from adic smoothness and distinguish ordinary from completed differentials. The main criteria are stated before their proofs. The proof overview explains both finite-support and nonseparation mechanisms. The source-credit section distinguishes the already known same-ring theorem from the relative deduction and the explicit witnesses. The final cases explain why both separability and positive variable count matter.

No additional mathematical correction was requested. Two optional clarifications were sent to the parent:

1. At first use, define $R^{(J)}=\bigoplus_JR$ and $R^J=\prod_JR$; their distinction drives the argument.
2. Specify that the displayed completed differential module is completed for the maximal-ideal topology.

The Grothendieck22 bibliography verification can now record actual visual inspection of original scans022–025. The doubtful sign remains uncertain; the printed conditional discussion is appropriate. This reviewer inspected only the scan020 transcription, so that image should not be included in this reviewer's visual-opening claim.

## Result and limits

The mathematical and credit review passes at the hashes above, with the version-number correction incorporated. The optional notation clarifications do not change any theorem or proof. Final rendered-page inspection and the independently reconstructed main-theorem records are separate events owned by other reviewers; this record does not claim to have performed those events.

See `VOL_III_D_SCHEMES_PAPER06_POWER_SERIES_SOURCE_AUDIT.md` and `VOL_III_D_SCHEMES_CHECKS_PAPER06_POWER_SERIES.tsv` for source receipts, comparison scopes, historical ambiguities, and individual check rows.


## Final targeted confirmation

The final candidate source has SHA256 `b9b9219ee40244a01c82cd721e3936f485412301a4e8dbe16713b09aa025c05f`. Its bibliography hash remains `51da2a6ca72742f5372ae5cd06ac688e77e1f2485bde04c9b8bf26269f4de17e`. The reviewer reopened and checked the optional definitions, the completion-topology clarification, and the added variable-only relative-basis assertion in the finite-relative-basis corollary.

Both notation clarifications are accurate. The new assertion is also proved: for the infinite-imperfection coefficient field, the one-variable differential

\[
\eta=d\Bigl(\sum_{i\geq1}s_i t_1^{pi}\Bigr)
\]

is nonzero and stays nonzero after adjoining the other variables, because specialization of those variables to zero is a retraction. Each formal coordinate partial derivation sends this differential to zero. If it were a linear combination of the differentials of the variables, applying the coordinate derivations would make every coefficient zero. That contradicts nonvanishing, so those differentials do not generate. EGA21.2.5 then rules out the variables as a relative p-basis. The argument uses the ordinary universal differential and the induced linear maps from the coordinate derivations; it does not equate the universal derivation with a coordinatewise infinite sum.

**Final mathematical/credit confirmation: passed**, with no outstanding issue from this reviewer. The parent separately reported a clean build and visual inspection of all ten final pages, for PDF SHA256 `c28adf153e0f66e2d4000e725be3bdcafbc55e9c831fe6181b601e6470f80825`. Those are the parent's build/visual events and are not counted as this reviewer's own inspections.

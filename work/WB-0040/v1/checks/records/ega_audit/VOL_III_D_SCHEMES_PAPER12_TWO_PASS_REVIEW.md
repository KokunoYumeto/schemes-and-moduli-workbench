# Paper XII: full expert and newcomer readings

## Reader, exposure and version discipline

Reader: GPT-6 Astra (OpenAI), ChatGPT Pro mode, agent `ega_audit`; effort setting not exposed. Date: 29 November 2026. These are separate source-aware same-model readings, not blind reconstruction, human review or formal verification. The reader had previously read the supplied geometry source, archive images, and the exact published inputs recorded in the P12 source-credit audit. **The separate blind worker's reconstruction has not been opened.** No manuscript or bibliography was edited by this reader.

The expert reading began at 22:29:18 UTC and was completed before the 22:31:16 UTC version check. The entire initial 564-line TeX and all 48 bibliography lines were read in untruncated chunks. Initial source SHA-256: `931fdc12d4a0f72a945a7246d2bd2a206a31979558895aee25a4503c36d3e213`. Bibliography SHA-256: `83a7bd793493f21f2ceb6107be6b8d2894898dd004d91ea7737f3fd2396a6340`.

The parent then reported layout-only edits: keep Theorem A together, make the credit-table columns ragged and shorten its labels, and keep the final boundary proposition with its proof. These exact revised source ranges were subsequently opened and checked. No assertion or proof changed. The revised source SHA-256 is `97bedc73715ef21cf5be2b4309e7972533ad3e496bda5dbd8f74469639770a45`. The PDF available at 22:31:16 UTC has SHA-256 `1f1d91f87d8fd6f5ceb58fd1e19b74ae02eb19e95380c6af67accb8b34c66969`, eight pages, created at 22:30:47 UTC. Its text was extracted for the separate newcomer reading, which is recorded below only when actually completed. The parent owns page-image inspection; this record does not adopt that inspection as the reader's own.

## Pass 1: expert reading

**Outcome: pass; no mathematical repair required.** The following checks concern every printed numbered unit and the surrounding claims, proofs, credit paragraphs, boundary discussion, methodological disclosure and bibliography.

| Unit | Mathematical and credit check |
|---|---|
| Theorem A: relative discriminant | Formation for an arbitrary map is precisely Mordant 6.2.7(1) after dual conventions. The short substitution is an application, not a reproof. Subbundle/nonzero-fibre equivalence is valid for a map from an invertible sheaf to a finite locally free sheaf. The proof uses the exact fibrewise Cartier and smooth-divisor inputs and treats rank one separately. Arbitrary base change and arbitrary coefficient rings are retained. |
| Theorem B: cubic Hodge line | The pushforward assertion precedes and does not use smoothness. Smoothness supplies the locally free conormal sequence and rank-one differentials. Euler and conormal determinants give the correct determinant and equation-line signs. The specified cotangent isomorphism descends by pushforward/projection formula, so no unsupported injectivity of pullback is assumed. No elliptic section or constructed filtration is silently used. |
| Theorem 2.1: integral invariant | The normalization, content, scalar degree, full square-matrix law, and finite-extension critical-zero criterion match Demazure's read units. Universal division is explicitly before specialization. The one-variable boundary has the stated positive coefficient degree. The established proof is cited rather than reproduced. |
| Proposition 3.1: negative equation twist | The tautological quotient produces the map with `O(−d)`. Relative Cartierness proves injectivity under the subbundle hypothesis; arbitrary maps are not incorrectly asserted to give an invertible ideal. The projective-line Hom example is the correct sign test. |
| Example 3.2: characteristic-two conic | The polar determinant expansion is correct. The integral value for `x²+yz` is −1 and becomes 1 in characteristic two. The simultaneous equation/derivative calculation rules out geometric singular points, rather than just rational singular points. The unnormalized derivative resultant is zero. |
| Example 3.3: cubic degree | Each derivative coefficient has resultant degree four; resultant and divided values are respectively `3^12 λ^12` and `3^9 λ^12`. The text explicitly separates the zero parameter from the subbundle family. Degree six cannot give this scaling. |
| Remark 4.1: Weierstrass comparison | The known Saito comparison is `Disc=−Δ` in compatible Jacobian conventions; there is no further constant. The line identification alone does not fix the sign. No independent new result is claimed. |
| Example 5.1: zero equation | For a nonempty base, the zero form gives the smooth ambient projective bundle and zero non-generating discriminant. This qualifies only an unrestricted smoothness assertion, not Mordant's valid formation theorem or Saito's smooth-divisor theorem. |
| Proposition 5.2: linear and one-variable forms | A linear subbundle is locally a coordinate line and gives a smooth relative hyperplane or the empty scheme in rank one. The value 1 is expressly a separate degree-one convention, not an extrapolation through `0^0`. For rank one and degree at least two, the equation coefficient is a unit and Demazure's value is that coefficient. |

### Primary inputs additionally opened during this pass

The exact attached EGA III statements and their complete supplied proofs were read in `source/latex_sources/EGA_FR/source/ega3/ega3-2.tex`, lines 256–310: Proposition 2.1.12, Corollaries 2.1.13–14 and Proposition 2.1.15. They supply the projective-space and projective-bundle cohomology used in relative dimension two. The input is over arbitrary rings; the file's location in an `EGA_FR` directory does not change that its displayed text is English. No complete rereading of the preceding EGA chapter is claimed.

Hua's actual AI-usage declaration in the cached original `article.tex`, lines 286–288, was opened. It supports the manuscript's narrow description of this treatment as AI-produced; the source itself distinguishes the author's responsibility from model-written proofs. This review does not adopt the source's linked Lean verification as a verification of the present paper.

### Attribution and scope checks

The title and opening credit Demazure and Mordant for the known results. Both archive leaves remain unsigned, with the working hand unconfirmed. The doubtful final glyph is not silently emended. The smoothness comparison preserves the zero-equation exception and the all-base subbundle hypothesis. The draft makes no general Cartierness claim for the discriminant's vanishing locus and no unproved Weierstrass-filtration construction. The bibliography records exact read versions and separates verified scope from unread surrounding results.

The method paragraph's separate reconstruction is an event owned and checked by the parent; this reader has deliberately not opened that record. The parent reports reading the complete sealed reconstruction. The present expert review is not counted as another blind reconstruction.

## Pass 2: newcomer reading

**Outcome: pass; no required repair.** The pass used the complete extracted text of the eight-page PDF SHA-256 `1f1d91f87d8fd6f5ceb58fd1e19b74ae02eb19e95380c6af67accb8b34c66969`. Setup and extraction were completed after the 22:31:16 UTC version check; the actual reading was completed by the 22:33:25 UTC clock check. All 404 lines, from title and abstract through the final bibliography entry, were opened in four separate untruncated chunks: 1–105, 106–210, 211–315 and 316–404. This pass deliberately followed the presentation as a reader newly encountering the paper, separately from the earlier source/proof audit. It was a PDF-text reading, not page-image inspection.

The opening identifies the archive problem, gives the conventions before the theorems, and explicitly credits the full known relative result. The reader can distinguish arbitrary maps, the stronger subbundle hypothesis used for smoothness, and the zero-equation exception. Theorem B states the pushforward assertion without smoothness and then states the smooth Hodge conclusion conditionally. The equation ideal, conic normalization and cubic degree examples explain the reasons for the signs and exponents before the adjunction calculation. The filtration assumption is declared rather than silently constructed. The final boundary proposition treats degree one independently, and the documentary questions remain separate from proved mathematical corrections.

The exact known-input citations and source descriptions are sufficient to locate the normalization and formation theorems. The discussion of the Weierstrass sign neither infers a sign from a line bundle nor introduces an unverified constant. The methods paragraph distinguishes same-model checking from human or formal verification. The PDF's author-date references are readable and no unresolved citation or label appeared in the extracted text.

Two optional copy edits were sent to the parent: (1) replace the rendered repeated author wording `Demazure (Demazure, 2012, ...)` with a single textual author-date citation; (2) state `N=r+1` once when passing from the introductory projective dimension to the exponent notation. Neither affects a hypothesis, conclusion or proof.

The extracted text SHA-256 is `6fd858753cb31f4b51bde7d7c403271d3ae36e1508b9cff8bbc4586efca696e8`. The parent reported a subsequent bibliography-only reflow and removal of redundant locator notes, with all exact locators retained in the body. No third full reading is represented by the later targeted checks.

## Targeted revisions after the two full readings

At 22:34:46 UTC the source was `c03dbca67768392a1da8f9ff6a9607da6fefe777343fa3b5345744218af037b3`, bibliography `5e5ec860cd2ab4f7ea7daaf80a05b007a423cc120d972a44e29769c5870b335c`, and PDF `d40e8e0132182a044065ee3697db90d340ed68a22d70e88b23eb7bf662f0c03a`. Both optional clarity edits were applied and their exact source ranges checked. The bibliography was set smaller with reduced item spacing, and redundant Saito/Mordant notes were removed while retaining the exact body locators. These changes pass.

The newly added Euler-gluing explanation required one precision qualification. Relative differentials of projective affine coordinate ratios do not themselves transform by the base matrix. The intended statement concerns the differentials of homogeneous degree-one generators on the graded symmetric algebra. The following repair was sent to the parent: identify that graded setting explicitly, note that relative differentials of base coefficients vanish, and then state compatibility of the Euler map and gluing of its sheafified kernels. This changes no theorem or determinant formula; it makes the supporting explanation precise. Its final confirmation follows.

## Final targeted confirmation

**Pass.** At the 22:36:14 UTC version check, the final files had these SHA-256 values:

- TeX: `8234a0ca80deb37e666e05a8aa45ca5a317b80c72730fd53ba8714c44836fe09`.
- Bibliography: `5e5ec860cd2ab4f7ea7daaf80a05b007a423cc120d972a44e29769c5870b335c`.
- PDF: `dd2d97797809fc1b082437169ec678a84618e6727a530f13ac1622f942e7a604`.

The exact corrected Euler sentence was opened in the TeX and in the new PDF extraction. It now identifies the graded algebra `Sym E` and its homogeneous degree-one generators before asserting frame compatibility. That explanation is correct: relative differentials kill the coefficients pulled back from the base, the graded Euler maps commute with the frame change, and their sheafified kernels glue. The determinant and Hodge-line argument are unchanged.

The final PDF has seven pages. Its entire revised bibliography and closing/boundary portion were read as text, and the earlier notation/citation patches were checked in their exact source ranges. The build record reports exit code zero, no overfull boxes and no unresolved citations or references. These are observations of the build record, not a new build run by this reader. The final page images remain the parent's separate visual check.

Both full readings and this targeted confirmation are complete. No mathematical or credit issue remains open in this review. No blind-worker proof has been opened, no third full reading is claimed, and no human or formal verification is implied.

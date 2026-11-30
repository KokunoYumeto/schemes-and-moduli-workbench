# Paper XIX — separate whole newcomer reading of V1

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed.
This reading followed the saved complete expert reading. It checked the
exposition and first-use conventions separately; it was not an independent
reconstruction or a second mathematical computation.

## Exact source and actual reading

TeX: `0e332da7eca58b0c50930c7ab4cfc09e97c7b3300cd1624ee665afad6be8919b`.
Bibliography: `1f86f68706688fd32f6f2e415fc1e8a6d88464da55803557861da462d958ff9a`.
Draft PDF: `f4fe670fe89acc5694ec4b4c0ab8fff3ff872b6b886aef1503dbe3b6e3a3ccf2`.
Its complete 19-page text was read in distinct untruncated page groups
1–5, 6–10, 11–15 and 16–19, after the expert record was saved at 07:18:28 UTC
on 30 November 2026. The extracted reading text is
`work/paper19_draft_review/PAPER19_newcomer_text.txt`, SHA256
`3e223f7a62705a06e2f00c44ae4a0f23678dc17f429c7a8d0023aed41766ef5e`.
This is a whole textual reading of the rendered draft, not an all-page raster
inspection or a final publication layout gate.

## Findings

The opening explains the difference between induced-nerve identities and the
derived Hom comparison. It gives the exact category and argument bounds before
the proof, and the overview explains the different endpoint resolutions and
the telescope passage. The Sources subsection separates known constructions,
the previously known comparison criterion and essential-image argument, the
special invertible-structure antecedent, and the hypotheses weakened here.
The internal-category group application is explicitly credited and its
coefficient category is stated accurately.

Four small clarity corrections would make the definitions and proof roadmap
fully explicit:

1. **Theorem A, TeX 180–181:** “the first three assertions” is ambiguous in
   a theorem containing several equations and consequences. Specify that
   goodness and (I) are unnecessary for all assertions before the paragraph
   beginning “Under (I).” The theorem's actual hypothesis allocation is sound.
2. **Sources, TeX 366–367:** “the two resolutions of arbitrary first arguments”
   is inaccurate as a description. The first resolves `NM`; the second is an
   injective resolution of `N^o I`. Name these two objects, or say “the two
   endpoint resolutions.” Their roles are explained correctly in the overview.
3. **Evaluation-adjoint proof, before TeX 720:** introduce the object `A in B^o`
   before writing a morphism `f:A_n -> L`. The intended object and formula are
   mathematically clear from the adjunction, but the proof currently leaves
   that variable implicit.
4. **Lemma 6.1, TeX 990–998:** explicitly define the constant functor
   `underline Z`, the face `partial_i[alpha]=[alpha composed with delta^i]`,
   and the augmentation sending every basis element to 1. The proof already
   uses exactly this standard representable resolution; this is a first-use
   expansion, not a change of construction or hypotheses.

The expert pass's correction to the final sentence of Example 3.5 remains
necessary. The example's calculations themselves are correct. No further
mathematical defect was found in this separate reading.

## Boundaries and downstream export notes

The theorem keeps goodness and (I) for the general comparisons and keeps the
second argument bounded below. No proof step silently replaces product
totalization by a direct sum. The stated group result has no unproved
quasi-coherent or constructible enhancement. Original Illusie VI remains a
historical reference with an unopened body, as the local bibliography states.

For standalone export, retain the hypotheses that are currently supplied by
the surrounding section: goodness for the two nerve resolutions, and the
one-sided setup and cartesian ring wherever they are used. The general
essential-image lemma can use a cone of a roof in an arbitrary abelian
category; its present explicit injective-replacement explanation is valid
for the paper's category A, which has enough injectives. A future standalone
version should make that context or the roof construction explicit.

All 22 statement units are accounted for. This record makes no native-build,
whole-same, central integration, independent-proof, or final-layout claim.

# Paper XIX — complete expert reading of draft V1

Reviewed by GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed.
This is source-aware same-model mathematical review, not a fresh blind
reconstruction. No independent worker artifact was opened or contacted.

## Exact version and actual read

TeX SHA256: `0e332da7eca58b0c50930c7ab4cfc09e97c7b3300cd1624ee665afad6be8919b`.
Local bibliography SHA256: `1f86f68706688fd32f6f2e415fc1e8a6d88464da55803557861da462d958ff9a`.
The complete 1,602-line TeX was read in the untruncated ranges 1–260,
261–540, 541–830, 831–1100, 1101–1370, and 1371–1602.
The entire local bibliography was separately read. All 22 labelled mathematical
units and their proofs were included. The read began at 07:14 UTC on
30 November 2026 and was completed before this record was saved.
The untouched read source is preserved outside the deliverable under
`work/paper19_review_v1.tex` for later exact-delta comparison.

## Concrete correction

Example `example-point`, TeX 666–682, ends by claiming that this constant
example explains why the contraction sign cannot be discarded. That is false:
setting every homotopy component to 1 also contracts its alternating 1/0
complex. The example's displayed signed contraction and every mathematical
identity in it are correct. Replace only its closing inference by a statement
that it checks the augmentation and degree conventions. The necessity of the
general sign is exhibited by the preceding general cancellation calculation.
This correction has been sent to the parent and accepted for the batched V2.

## Proof assessment

No other mathematical defect was identified in this complete reading. This
records the bounded conclusion of an actual review, not a claim of infallibility.
In particular:

- The coinduction action is defined by the specified base-change counit mate;
  its unit and cocycle are proved using the injective evaluation bijections.
  The converse adjunction calculation uses the repeated endpoint (0,1,1).
- Enough injectives follows from exact U and its right adjoint. The additional
  underlying-module injectivity uses (I), and the exact-left-adjoint equivalence
  uses enough injectives in the correct target category of the left adjoint.
- The last-vertex contraction includes degree −1. The injective-coefficient
  consequence only needs a retract and does not claim a canonical contraction.
- The first resolution appends the terminal vertex; its signed cochain
  conversion gives the positive alternating Hom differential. Relative Ext
  vanishing is justified by exact evaluation adjunction and (I). Both double
  Hom comparisons have finite diagonals.
- The second resolution uses finite products and prepends the initial vertex.
  Its terms really are injective; the endpoint actions in its cofaces agree
  with the mixed cosimplicial maps. Its levelwise contraction is not asserted
  to commute with arbitrary total-category transitions.
- The general comparison criterion uses bounded-below cycles and dimension
  shifting, followed by a finite-diagonal Hom total. It identifies the
  canonical exact-functor comparison, not merely an abstract isomorphism.
- The representable T resolution is bounded above and projective. Its Hom
  model handles unbounded cosimplicial complexes with products, and the
  coefficient of the cosimplicial differential is exactly (−1)^a.
- The mixed injective model uses levelwise K-injectivity. It does not infer
  compatible level homotopies where only a levelwise quasi-isomorphism is
  required. The two bounded inputs really give finite total diagonals.
- The telescope uses smart truncations and exact coproducts. The displayed
  contravariant cone map has the correct degree sign. Products and homotopy
  limits are taken in Ab or its cosimplicial functor category, without an
  unwarranted exact-product claim for arbitrary sheaf-module categories.
- The Ext spectral sequence is first-quadrant, with the claimed (−1)^q
  horizontal sign. The bounded essential-image argument lifts the connecting
  morphism and its explicit cone has the prescribed positive boundary map.
- The internal-category slice squares give the canonical dependent-product
  mates. Module extension by zero is exact without group-scheme flatness.
  The result remains a slice-module assertion, with no QCoh, constructible,
  cotangent-complex, or presentation-independence conclusion.

## Credit and boundaries

The Sources subsection explicitly credits the current lessons' coinduction,
Lemma 1.2, Theorem 4.1, Theorem 4.3, Corollary 4.4, and Proposition 5.1 /
Example 5.2. It retains the special invertible-structure first-argument
antecedent and does not call every part new. The full ordinary/mixed
comparison keeps goodness and (I); only the coinduction contraction drops
them. The historical Illusie chapter is not asserted to have been opened
at the body level or to contain a freshly verified original-text error.
The local bibliography carries the corresponding scoped verification fields.

The separate newcomer reading and exact 12+6 source coverage matrix remain
pending at the time of this expert record. No target equality links, native
exports, manuscript edits or central mutations were made.

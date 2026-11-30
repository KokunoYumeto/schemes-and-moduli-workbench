# Paper XIX — complete V1 to V2 delta review

This record preserves a targeted review of the entire TeX and bibliography
diff after the two separate whole V1 readings. It is not a second whole
reading of V2, a raster-page review, a blind reconstruction or a numerical
execution. The first aggregate output was truncated and was not counted;
the complete TeX diff, complete bibliography diff and new primary context
were subsequently read in separate untruncated outputs.

## Bound versions and actual scope

The V1 TeX is `0e332da7eca58b0c50930c7ab4cfc09e97c7b3300cd1624ee665afad6be8919b`.
The V2 TeX is `3ad078372e5918a2988a3c33921a293191fe31b6b2eba7bb50c45359ccd89def`,
1,656 lines. The V2 bibliography is
`85662ccea791abdde3acee005087272b43106576abbd28b8d0067b66645aff93`.
The V2 PDF hash was checked as
`9f11e2bb479bac12b2ce15aa898776fdac9c6a9f6cd36f3cab922a64dabee224`;
this event does not claim a fresh full read of that PDF.

All five requested content corrections are present: the exact boundary of
the no-goodness/no-(I) assertions; the distinction between resolving NM and
resolving the injective N^oI; the object A in the second evaluation adjunction;
the constant functor, faces and augmentation in the projective resolution;
and the corrected pedagogical sign example. Both equation labels were
namespaced consistently. The actual mechanical check found 60 distinct
labels, no unresolved internal references and no collision with prior
paper labels.

## The expanded two-object calculation

For the category 0→1, coinduction of J=(0,Z) is the diagram Z→Z with
identity arrow. With M the same identity diagram, the augmentation into
C^0=Z² is z↦(z,z), and δ⁰(x,y)=(0,y−x,0) in the ordered arrows
(id₀,0→1,id₁). The transported extra degeneracy selects the arrow 0→1 and
id₁, so h¹(a,b,c)=(-b,-c), while h⁰(x,y)=y. Direct algebra gives
h¹δ⁰+ηh⁰=id; replacing h¹ by its unsigned version sends (1,0) to (-1,0).
In the printed degree-two order (000,001,011,111), the faces give
δ¹(a,b,c)=(a,a,c,c), and h² selects coordinates (001,011,111).
Thus h²δ¹=(a,c,c) and δ⁰h¹=(0,b−c,0); their sum is (a,b,c).
The constant example now correctly states that it does not detect the
odd homotopy signs. These are exact hand verifications, not a claimed
program run.

## New primary context

Illusie–Zheng arXiv v5, `quillen.tex` lines 969–1123, was freshly read in
full, including the conventions and the proofs of descent and the
quotient-stack consequence. The context paragraph accurately distinguishes
cartesian/constructible coefficient categories from arbitrary ambient
slice modules, and retains the flat locally finitely presented group
algebraic-space hypothesis of the cited quotient-stack setting. No main
finiteness theorem is represented as verified.

The OpenAI Hikita preprint's complete cached README, editable introduction
lines 1–115 and PDF pages 1–3 extracted text were read. The displayed
Theorem 1.1 and its definitions agree with the paper's contextual summary:
arbitrary finite quiver, commuting flavor torus, stable=semistable and a
free gauge action, and an isomorphism of graded coefficient algebras with
the coordinate ring of the scheme-theoretic fixed locus. The AI author and
date are explicitly supplied by its README; no model or effort is named.
This is a statement comparison only. Its proof and later supporting
artifacts were not checked. A fresh web attempt to the GitHub README
returned DisabledError; the actual read was of the cached primary source
that the parent had retrieved, with its hash recorded below.

## Remaining generality correction identified before V3

The complete abstract essential-image lemma and proof were reread at
V2 lines 1394–1460 after the parent identified the phrase about an
injective replacement. An arbitrary abelian source category need not have
enough injectives. The valid minimal correction is to represent the
lifted connecting map by a bounded roof C←C'→A[1], with C'→C a
quasi-isomorphism, and relabel C'. The cone has exactly the printed
differential and positive connecting map; its projection and section
calculation are unchanged. No injective existence is needed. This same
standalone issue had already been communicated to the native exporter,
which independently planned the bounded-roof formulation.

The V1→V2 changed passages pass their targeted check. V2 is not frozen as
the publication version: the abstract-proof correction remains pending
the parent's V3 edit and its bounded verification.

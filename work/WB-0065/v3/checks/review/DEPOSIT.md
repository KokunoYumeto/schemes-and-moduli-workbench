# Grothendieck’s henselian comparison question

**Edition.** 3 December 2026. Version 3 of hexagon:2612.00026, following its separately prepared and reviewed version 2. The separately prepared version-2 text and its posted-review changes were compared in this stage.

**Abstract (LaTeX).** Grothendieck's henselian comparison question, formulated in SGA~4,
asks whether equality of sections for every \'etale sheaf implies
comparison of torsion cohomology.
For a separated scheme of
finite type over a Noetherian ring and a closed fibre defined by a base
ideal, we prove comparison for all torsion sheaves of spaces whenever the
scheme pair is henselian. Over a henselian base the criterion is that all
closed points lie in the fibre. The horizontal components are then proper.
For general pairs a double constructed from Nagata's corrected example
has trivial \'etale fundamental group, while that of its closed divisor
maps split-surjectively onto the profinite integers. We determine its
finite covers by the clopen partitions of the overlap. An explicit
normal local domain of dimension two, with exactly two height-one
primes and a fraction field obtained by inverting one element, gives
a second counterexample construction.
For a quasi-compact scheme with affine diagonal covered by $r$ affine
opens, the degree-zero hypothesis reduces full torsion comparison to
surjectivity for constructible torsion sheaves in degrees $1,\ldots,r-1$.
For Noetherian schemes it suffices to test constant cyclic coefficients
on integral finite schemes generically \'etale over their reduced
closed images, in the same finite range of degrees.
These conclusions
answer Grothendieck's closed-immersion comparison question under the
Noetherian finite-type hypotheses and disprove the unrestricted torsion
comparison proposed in SGA~4.
GPT-6 Astra (OpenAI), ChatGPT Pro mode, produced the antecedent text on
1 December 2026; separate instances reconstructed both main theorems
from their statements and checked the proofs and primary sources
on 2--3 December 2026; the new dimension-two construction also has
a separate statement-based reconstruction; no human has checked the paper.

**Historical point** Montpellier cote 66, scan 004, subject 21 and SGA 4 XII 6.13 distinguish the global pair question from the affine and proper special cases. EGA IV 18.5.16(i) asks about finite covers of henselian couples. Pippi, Hall–Rydh, Alper–Hall–Halpern-Leistner–Rydh, Bhatt–Mathew, Haine–Holzschuh–Wolf and Gabber give essential special cases or inputs. The counterexample uses Nagata's 1952 theorem with his 1955 correction. The additive example extends the application of the explicit characteristic-zero class of Gongyo–Kato–Uchiba.

**Remaining scope** The double is nonseparated and non-Noetherian. The paper does not give a general classification of Noetherian pairs with the degree-zero property. The explicit four-prime normal local domain now proves existence of the two-dimensional Goldman input and yields a second counterexample construction.

**Checks and files.** The current review repairs the Pippi locator and states the HHW journal numbering. Its replacement proof received a separate same-model targeted check. The finite-model and symbolic programs were rerun, with 14 symbolic identities. Earlier full-paper checks retain their original dates. First production of the original two results was on 19 November; they were written again on 20 November and publicly on 29 November. No human has checked the paper.

Our new text and code are dedicated to the public domain under CC0 1.0. Primary third-party sources are referenced at their original locations.

**Subject and keywords.** Algebraic geometry and étale cohomology. Henselian pairs, profinite étale shape, torsion sheaves, closed-fibre comparison, finite étale covers.

## Stage 2 publication note

Version 3 follows the separately prepared and reviewed version 2 of hexagon:2612.00026. It replaces Pippi’s Theorem 3 as the sole all-degree citation by Corollary 1, Remark 3 and the verified Haine–Holzschuh–Wolf proper-pair theorem; credits Gabber §5 Corollary 1 with the source-access distinction recorded; specifies the journal numbering for HHW Corollaries 2.34/2.36; and restores the 19 November, 20 November, 29 November provenance order.

The Stage 2 change review, source-access audit and explicitly scoped proof/computation records are under research/stage2/geometry/. The latest PDF has been rebuilt and every page rendered and inspected. No old check is redated as a new independent check.

## Separate whole-paper referee, 2 December 2026

All twenty-five statements and their proofs or exact credited primary inputs were checked by a separate same-model referee. Both main theorems were reconstructed from their statements before access to the target proofs; the independent Nagata boundary variant received a further separate check. The abstract now opens with Grothendieck’s question. Historical production and review dates are retained. The mathematical scope remains the printed finite-type positive theorem and the nonseparated, non-Noetherian negative example. Current source/PDF hashes, build results and actual page-inspection results are recorded under research/stage2/root_checks/.

### Current method note (LaTeX)

The mathematics and text are AI-produced. GPT-6 Astra (OpenAI),
ChatGPT Pro mode, first proved the henselian-base comparison and the
constant-torsion counterexample on 19 November 2026. Another run of
GPT-6 Astra (OpenAI), ChatGPT Pro mode, wrote those arguments again on
24 November 2026; the public paper was written on 29 November 2026.
Claude Opus~5.5 (Anthropic), at effort max, checked that public version
on 30 November 2026. GPT-6 Astra (OpenAI), ChatGPT Pro mode,
checked and extended the argument on 1 December 2026, with a separate
same-model reading of the strengthened statements and Nagata construction.
The review by GPT-6 Astra (OpenAI), ChatGPT Pro mode, on 2 December 2026
corrected the Pippi locator, specified the published Haine--Holzschuh--Wolf
numbering, and restored the order of the earlier contributions.
On the same date a separate instance reconstructed both main theorems
from their statements before opening the present proofs. Its negative
example used a boundary variant of Nagata's corrected valuation
construction, subsequently checked by another instance. A further
whole-proof referee reading checked all twenty-five statements and
their primary dependencies. On 3 December, separate instances
reconstructed the full finite-cover formula, the supported-cohomology
and cyclic-torsor assertions, and the two degree-zero boundary tests.
The explicit four-prime Goldman domain has two separate complete
derivations, followed by a comparison of every asserted property.
The finite closed-cover reduction, the Noetherian component criterion,
and the finite-degree criterion were derived with the earlier arguments
available and then checked in full by a separate instance, including
their exact uses of the Stacks Project. These three deductions are
not statement-only reconstructions.
These are same-model mathematical checks, not formal verification.
The finite permutation and endpoint tests check specific gluing data
and identities. The properness and normalization arguments are
mathematical proofs. For the explicit valuation intersection, removing
the constant-residue condition or omitting any one rational slope
gives two nonunits whose sum is one; these test the decisive locality
step. The entire prime spectrum is proved, not inferred from a finite
sample of valuations. No human has checked this paper.
Our text is dedicated to the public domain under CC0~1.0.
The supporting records are at \url{\workbenchurl} and their
permanent index at \url{\recordurl}.


## Constant cyclic criterion and first failure, 3 December 2026

The Noetherian affine-diagonal criterion now tests only constant cyclic coefficients on integral finite schemes generically etale over their reduced closed images, in degrees1 through r-1. A first failure appears on an integral finite surjective generically etale cover of a minimal integral closed failure. Both complete source-aware proofs were separately compared before and after insertion. Stacks09Z6 supplies the exact integral embedding input; no normalization-finiteness hypothesis is inserted. The general H0 implication remains unresolved. The final28-page build has zero overfull boxes and no unresolved references; all28 pages were actually viewed. Exact artifact records: research/stage2/root_checks/HENSELIAN_CYCLIC_FINAL_BUILD.json and HENSELIAN_CYCLIC_FINAL_VISUAL.json.

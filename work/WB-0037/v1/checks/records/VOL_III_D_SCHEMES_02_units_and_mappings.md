# Paper II: unit conversion and scoped source integration

Date: 29 November 2026. Unit checker and recorder: GPT-6 Astra (OpenAI),
ChatGPT Pro mode, worker `/root/inventory`; the runtime does not expose an
effort setting. This is a targeted reading of visible proofs. The independent
main-theorem proof belongs to the separate `/root/ega_audit` worker and keeps
its own event. No human, different-family or formal verification is claimed.

## Paper and proof scope

The complete final Paper II was read, including its fourteen labeled results,
every written proof, the explanatory arguments following cited propositions,
definitions, source-credit discussion and bibliography. Its final TeX hash is
`80f9bdd982c6eb9b94af38348c466cdb08e6145fa5ea4756d78f4b5fca7f2c45`.
The parent's final ten-page review is separately recorded in
`VOL_III_D_SCHEMES_02_page_review.md`; its completion was explicitly confirmed
before the page events were entered.

The expert and newcomer readings in
`ega_audit/VOL_III_D_SCHEMES_PAPER02_TWO_PASS_REVIEW.md` were made on an
earlier source hash. Their requested corrections were incorporated, and the
final source was then checked during this conversion. The central events
preserve those separate scopes. A newcomer reading and a visual page review
are recorded as `other`, not as mathematical certificates. The expert pass
is a targeted proof check. Only the statement-only main-theorem event is
called `independent-re-proof`.

The independent proof covers the polynomial regularity counterexample, its
Koszul and quasi-regular properties, the homogeneous repair and the general
separated-successive-quotient criterion. It does not cover the two ancillary
arbitrary-subquotient examples. That limitation remains in both source and
printed-event records.

## Exact source relationships

The complete source statements D5–D17 were opened in
`returns/RESEARCH_SA23/RESEARCH_SA23/sections/algebra_D.tex`, as were the
additional D6 proof paragraphs and the complete D13 proof. The current
source-proof assessments are in the SA23 and EGA audit directories.

| Paper label | Source identity | Relation and precise scope |
|---|---|---|
| theorem-positive-degree-correction | SA23-D-6 | Same labeled compound theorem: counterexample, additional regularity properties and repaired hypotheses. The Stacks example is only one component. |
| example-nonseparated-subquotients | D6 proof, lines 279–292 | Two supplementary proof-paragraph claims, separately printed; no second whole-D6 same link. |
| proposition-deligne-filtered-criterion | SA23-D-5 | Same nonseparated filtered implication, with the two degrees and canonical map retained. |
| proposition-ega-finite-conormal-test | SA23-D-17 | Same finite-conormal, maximal-ideal polynomial-test equivalence, with no separatedness added. |
| proposition-differential-sign | SA23-D-7 | Same sign convention and historical consistency correction. The displayed split square-zero isomorphism explicitly unfolds the identification checked in the source proof. |
| proposition-differentials-fraction-fields | SA23-D-8 | Same localization, torsion equivalence and algebraic-separable sufficient condition. No unrestricted converse is introduced. |
| proposition-immersion-neighborhoods | SA23-D-9 | Same final EGA immersion conclusions, including section-dependent algebra structures and finite type. The letter is dated 15 December 1966; the source's October shorthand is not retained. |
| example-finite-presentation-infinite-kernel | SA23-D-10 | Same square-zero localization counterexample and separate surjective repair. |
| proposition-completion-fraction-inclusion | SA23-D-11 | Same corrected localization, prime criterion and preserved unibranch conclusion. Its source-proof strictness witness is made explicit in the statement. |
| proposition-locally-regular-sheaf | SA23-D-12 | Same restriction failure, locally regular subsheaf and all-open equivalence. |
| example-kleiman-stalk-obstruction | SA23-D-13 | The labeled existential claim is sharpened by the explicit construction and all stalk equalities. The source proof already uses every infinite field; no new field-scope extension beyond it is claimed. |
| proposition-meromorphic-units-pullbacks | SA23-D-14 | Same whole ringed-space package, with restricted denominators and Cartier positivity retained. |
| proposition-canonical-cartier-coefficient | SA23-D-15 | Same multiplication coefficient and valid canonical-section conclusion. |
| proposition-cycle-codimension-notation | SA23-D-16 | Precise termwise codimension replaces ambiguous pure-support wording. This is recorded as a sharpening, not an unqualified same-result merge. |

There are **eleven exact source `same` links**, two `sharpens` links and one
additional proof-paragraph example. The source D16 placement row remains
represented separately because its wording has been refined; its unit pointer
does not assert equivalence to the original ambiguous interpretation.

For cycles, the ambiguity is substantive. On an integral positive-dimensional
scheme the union of the support of `[X]+[Z]` can be `X`, even when `Z` has
positive codimension. The definition of a codimension part therefore concerns
each prime term, not that union. The paper does not claim that Lê asserted a
false cycle theorem. His surviving correction concerns the Fraktur notation;
the canceled 21.2.12 and 21.3.6 proposals remain canceled source material.

## Known statements and unit treatment

Each of the fourteen results has a unit. None of the fourteen complete
statements is identical to one read Stacks tag. Proper-clause matches therefore
do not remove the full unit or become whole-statement `same` links.

For the two known filtered/formal-smoothness clauses, the unit proof is an
exact application of the cited EGA theorem, with its parameter map stated.
The immersion unit similarly applies EGA IV 16.1.5–16.1.6 and identifies all
three clauses and the finite-type corollary. These are complete arguments by
known theorems, without copying their published proofs or presenting them as
new results.

The complete primary statements, hypotheses and relevant proofs were reopened
for the following EGA inputs:

- IV 19.5.4–19.5.6, including Deligne's printed credit and the actual graded
  wording: `source_aligned/ega4-19.tex:938–1083`.
- 0_IV 15.1.9: `ega4/ega0-15-fr.tex:275–337`.
- 0_IV 19.5.4–19.5.5: `ega4/ega0-19-fr.tex:1919–1941,2105–2142`.
- IV 16.1.5–16.1.6: `ega4/ega4-16-fr.tex:135–190`.
- III 4.3.6 and its original argument:
  `ega3/ega3-1-fr.tex:11583–11625`; the published inclusion correction is at
  `ega3/ega3-7-fr.tex:4137–4139`.
- The original meromorphic definition and coefficient formula:
  `ega4/ega4-20-fr.tex:60–74` and `ega4/ega4-21a-fr.tex:355–389`.

These paths are inside the supplied `latex_sources/EGA_FR/source/` tree.
Lê's actual coefficient correction was also read on cote 23, scan 046.
The primary Kleiman scans were read by the EGA audit worker, as recorded in
its source manifest and audit. That check retains the actual reader; this
unit conversion does not invent a second primary-scan reading.

All comparison tags used here were read as complete pinned-source statements:
00LG, 062F, 00IQ, 00RW, 00RT, 0630, 04EY, 00R2, 00MC, 01WZ, 01X2,
01X3, 02OV, 02OU, 01WX and 02QR. The meromorphic definition's preceding
presheaf and the cycle definition's base situation were included. The
Koszul-regularity proof of 062F was also reopened. Earlier full proof
inspections of other dependencies retain their named source-auditor records.

The exact comparison decisions are:

| Whole result | Component match and limit |
|---|---|
| Positive-degree theorem | 00LG gives the same polynomial sequence and nonregular order, but not the entire grading, Koszul/quasi-regular and repair assertion. |
| Filtered implication | Exact `(b) implies (c)` clause of the larger EGA IV 19.5.5; no extra separatedness. |
| Finite-conormal test | Exact `(a) equivalent to (d)` clause of the larger EGA 0_IV 19.5.5; not Stacks 07NJ. |
| Differential sign | 00RW matches the canonical differential formula, not the historical erratum comparison. |
| Fraction-field differentials | Both 00RT clauses yield the localization formula; the full torsion and arbitrary algebraic-separable statement is a combination. |
| Immersion package | 0630 and 04EY match two constructions; the section-dependent quasi-coherence and full finite-type package are the cited EGA clauses. |
| Infinite kernel | Only the surjective positive assertion is the zero-variable case of 00R2. |
| Completion inclusion | 00MC supplies faithful flatness; it does not state the full generic formal-fiber criterion and strictness witness. |
| Denominator sheaf | 01WZ and 01X2 overlap the definition but do not include the finite-type counterexample or the entire ringed-space assertion. |
| Stalk obstruction | 01X3 has a different ring and conclusion. Kleiman's algebraically closed specialization is compared with the rational-point construction for arbitrary infinite fields; this comparison is to his publication, not to the already infinite-field SA23 proof. |
| Meromorphic pullback package | 02OU supplies sufficient scheme conditions for full pullback; the unit uses restricted denominators for arbitrary ringed-space morphisms. |
| Cartier coefficient | 01WX covers effective divisors on schemes; the current unit concerns arbitrary invertible fractional ideals and general Cartier divisors. |
| Cycles | 02QR uses a dimension function on a fixed universally catenary base. Codimension-p maps to dimension-(n-p) only on the stated common pure-dimensional range. |

The seven Stacks results actually cited by the units have separate known-input
entries and citation-only homes. They receive no duplicate unit. These entries
reuse existing tags; the run mints no permanent tags.

## Five refutations with preserved true conclusions

The existing ledger identities are reused:

| Existing EGA identity | What is refuted | What remains true |
|---|---|---|
| E:ega-IV:19.5.6-ii | Positive homogeneous components alone imply quasi-regular implies regular. | Homogeneous positive-degree generators, or the stated separated successive quotients, give a sufficient repair. |
| E:ega-III:4.3.6 | Equality of the generic-fiber localization with the completed fraction field. | The inclusion and analytically integral implies unibranch; EGA itself published the correction. |
| E:ega-IV:20.1.3-sections | Unrestricted sectionwise nonzerodivisors define a presheaf. | Stalkwise or all-open regularity defines the correct multiplicative sheaf. |
| E:ega-IV:20.1.3-stalks | All nonzerodivisors of every local ring are locally regular denominator germs. | The locally Noetherian stalk theorem. |
| E:ega-IV:21.2.9 | The reciprocal coefficient formula in the fixed basis. | Multiplication by the generator and `div(s_D)=D`. |

Each `refutes` link and event names this exact scope. Neither a bad formula
nor an inherited historical refutation stamp is promoted into a claim that
the entire surrounding theorem is false.

## Documentary records and unfinished gates

Six canonical dossier claims are updated only as far as this paper reaches.
The broader Koszul replacement narrative in `C-SA23-ega-049` still includes
generator, descent and composition claims. `CL-SA12-675` still distinguishes
the separate converse-failure clause. `C-SA23-ega-061` still includes the
unverified proof-simplification proposals and other algebraic corrections.
The global-meromorphic-sections claim in `C-SA23-ega-046` is not closed merely
by the local statements. These identities remain separate, with no automatic
same links or fabricated full-scope certification.

Original check rows for the source results and newly used existing ledger
inputs are imported into `INDEX_STAGING/CHECKS.tsv` with their original dates,
checkers, types, scopes and record locations. Current check events are written
separately. The original provenance is retained in each unit's metadata and
in the source inventory; the current author is not substituted for Deligne,
Lê, Kleiman, Grothendieck, Dieudonné, or the Stacks authors.

## Conversion and validation

Units explicitly restore their local definitions: regularity conventions,
preadic topology, formal smoothness, conormal grading, square-zero
multiplication, denominator sheaf and Cartier quotient sheaf. They have no
dependency on an unexplained “Theorem A” or on paper-specific macros.
References to Stacks use its chapter labels; outside references use the
chapter bibliography. No Stacks statement or proof is copied.

The reproducible builder is
`checks/code/VOL_III_D_SCHEMES_second_paper_records.py`. Its working harness stays
outside the deliverable tree. The assembled fourteen-unit build succeeded
with pdfTeX 3.141592653-2.6-1.40.26, zero overfull boxes and no unresolved
references or citations. This verifies syntax and references; the final
paper's visual review is the distinct parent record.

```bash
python checks/code/VOL_III_D_SCHEMES_second_paper_records.py
python checks/code/VOL_III_D_SCHEMES_build.py work/unit_checks/paper02/verify_paper02_units.tex
```

The root inventory after this integration has 7,387 rows: 7,352 identities
already present in the supplied ledger, 22 current printed identities, and
13 newly registered literature identities. Relative to the original 7,345
source coverage, the seven added existing identities are the five addressed
EGA claims and the already indexed Stacks 00R2 and 00MC inputs. The supplied
manifest count and its complete successful verification remain unchanged.

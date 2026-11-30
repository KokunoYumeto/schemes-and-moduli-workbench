# Paper XIX — root literature and primary-source addendum

Date: 30 November 2026. Reader: GPT-6 Astra (OpenAI), ChatGPT Pro mode;
effort setting not exposed by the runtime. These are actual scoped readings
and searches, not a certification of the literature outside those scopes.
The source mapper's separately recorded searches and reads remain distinct.

## Search questions and boundaries

The root searched general equivariant-cohomology and diagram-derived-Hom
terminology, as required by the opening's context condition, including
recent mathematical work of AI laboratories. The engine-1 searches included
`site:openai.com mathematics research equivariant cohomology derived categories`,
`"equivariant modules" "one-sided" "cohomology"`, and
`Illusie Zheng equivariant cohomology algebraic stacks cartesian smooth topos 1305.0365`.
They located the current Open Maths lesson, the Illusie–Zheng primary
preprint and author page, and OpenAI's mathematical release catalogue.
Later engine-2 searches were
`site:github.com/openai/math "equivariant" "derived"` and
`site:github.com/openai/math "topoi"`.
These located a directly relevant multiplicative equivariant-cohomology
statement. No search establishes the absence of an earlier comparison
theorem or a priority claim. An exact-text catalogue find for “topos” found
no match; that is only a string-search result, not a mathematical exclusion.

## Current Open Maths lessons

The root actually read the following editable primary-source intervals;
all four authorships publicly identify Claude Opus 5.5 (Anthropic), dated
20 October 2026, with effort undisclosed. The attribution says self-checked.
The current public versions are not asserted to be identical to an unseen
historical lesson attachment. URLs are retained in the paper bibliography
and the source mapper's retrieval receipts.

| Editable source | Root's completed reading | SHA-256 |
| --- | --- | --- |
| Equivariant sheaves on simplicial topoi | Lines 1–340, including the adjunction, coinduced injective embeddings and coinduction identities; not a claim to have read later lines | `49b1323ff01007d105939befca3c49c23b8eac4b5b7259138423ebc3ec4f2e46` |
| Cohomology of equivariant modules | Lines 1–180; the cited bounded criterion, comparison assumptions, image criterion and slice localization result were read with their proofs | `879f253201d9bc6a58f3e5d5659dfbbed3c9124a84354bbdb47168466de6c224` |
| Mixed Hom complexes and Ext groups of equivariant modules | Lines 1–48 and 99–178, complete cited model and comparison sections; no fresh certification of the intervening general-adjunction section | `423c794cec5c64db441e9fa63c622d0b45db9251ab94a08de06b730f4936750d` |
| Nerves of induced and coinduced modules | Lines 1–133, complete cited Sections 1–3; not the later induced-module section | `9baa03505700cd65d100f2a843b6ea2962e9051626779c833c3c38a193da565f` |

The coinduction adjunction and enough-injectives construction are known
background, specifically the equivariant lesson's Propositions 4.1–4.2
and 6.2. The bounded relative-Ext criterion is a specialization of the
cohomology lesson's Lemma 1.2. Its Theorem 4.1 already gives an (I)-only
comparison for first complexes with invertible equivariant structure;
Theorem 4.3 uses (I)+(E), with two-sidedness for the first nerve.
The cited mixed comparison Theorem 3.3 and Corollary 3.4 also retain (E).
Paper XIX's source theorem covers arbitrary first equivariant modules
under its stated weaker hypotheses. The group-action slice consequence
is a specialization of the cohomology lesson's Proposition 5.1 and
Example 5.2, and is credited accordingly. These exact relations are the
contextual claims in Section 1.3; no relative-merit or priority claim is made.

## Illusie–Zheng: geometric coefficient categories

Primary citation: Illusie, L., & Zheng, W. (2016). Quotient stacks and
equivariant étale cohomology algebras: Quillen's theory revisited.
*Journal of Algebraic Geometry, 25*(2), 289–400.
https://doi.org/10.1090/jag/674. Editable preprint:
https://arxiv.org/abs/1305.0365v5.

The root read `quillen.tex` lines 1–165 (notation/macros), 165–196
(title and abstract), and the complete relevant interval 969–1123.
The last interval contains the smooth-topos conventions, cartesian and
constructible categories, descent argument and quotient-stack corollary.
The TeX SHA-256 is
`b25c54aea88f96bc653c8ac8d8a618c2cdccf6f04bd41d51e23ffbb908d117f3`.
The source archive was retrieved by the mapper at 06:57:06 UTC;
its SHA-256 is
`73d0224ce94b46f2b0ed1f0f9be1374960b4e987594efb085702598758410042`.

The author page https://server.mcm.ac.cn/~zheng/research.html was opened
and its relevant publication entry read; it verifies the journal metadata.
The publisher DOI returned HTTP403. The one-page author corrigendum,
https://server.mcm.ac.cn/~zheng/quillen-corr.pdf, was opened and all twelve
returned text lines read. Its two corrections concern Construction11.6
and Example4.10; neither is invoked by XIX. This is a text read, not a
page-raster inspection. The main structure/finiteness theorem and its
proof are outside the credited scope.

The cited quotient-stack setting assumes a flat locally finitely
presented group algebraic space and uses specified cartesian or
constructible coefficients. XIX identifies derived Hom in ambient slice
module categories. It does not identify those categories or prove a
constructible/quasi-coherent restriction. This is the sole use of the
Illusie–Zheng context paragraph.

## OpenAI: a multiplicative equivariant-cohomology statement

Primary citation: OpenAI. (2026, September 24). *The equivariant
cohomological Hikita conjecture for arbitrary quivers* [Preprint].
https://github.com/openai/math/blob/main/preprints/The-equivariant-cohomological-Hikita-conjecture-for-arbitrary-quivers-September-24-2026/main.pdf.
The primary README names OpenAI as the author and supplies that date;
it does not name the generating model or its effort setting.

The root read the complete 703-byte README, editable `introduction.tex`
lines 1–110, including the setup and complete Theorem1.1 statement,
and PDF pages1–3 as extracted text to confirm the numbering and scope.
No raster-page inspection, proof check, formal artifact check or
independent reconstruction of this Hikita theorem is claimed.

| Primary asset | SHA-256 | Actual use |
| --- | --- | --- |
| README | `4702059fc4da399444e8cf588ada4e87812450de2037d5a93c55c989e63ca504` | Author, date and primary citation |
| Editable introduction | `e33c1de4f8e5388ddffa044b094467ceb9c46d49be7937d834fe76f883cbb7ca` | Definitions and complete Theorem1.1 statement |
| Main PDF | `9f66ad939e0e51ecbe116ea72084ecef9f1121c6fea1cc733c7dde6d70b3e47b` | Pages1–3 textual numbering and statement match |
| GitHub directory API response | `28725cffdfe1a1c2b6031ee1b145795b5dc409bb98d81048b946fc659b99cd4c` | Primary file-location metadata only |

Download receipts with the exact URLs, timestamps, sizes and hashes are
the four `VOL_III_D_SCHEMES_19_OpenAIHikita_*_download.json` records in
this directory. Downloads took place between07:28:23 and07:29:52 UTC.
The cached source files themselves remain outside the deliverables.

The statement concerns arbitrary finite quivers, the indicated gauge
and commuting flavor torus data, and regular stability (stable equals
semistable, with a free gauge action). It identifies a graded
cohomology algebra with the coordinate ring of the scheme-theoretic
fixed locus on the flavor Coulomb-branch side, compatibly with the
coefficient maps. XIX says that the preprint **states** this result.
Its derived-Hom comparison alone supplies no such multiplicative
presentation. The citation is context only and is not a proof dependency.
The bibliography's “verified” field is explicitly limited to this
opened statement/context match, not the theorem's truth or proof.

The root also opened https://openai.com/index/sharing-ai-progress-in-mathematics/
and the primary https://github.com/openai/math repository. The raw release
catalogue was opened at
https://raw.githubusercontent.com/openai/math/main/CONTENTS.md, with its
first78 returned lines and targeted Hikita/descent find contexts read.
The whole7,885-line catalogue was not read. Web retrievals of some raw
GitHub URLs returned DisabledError or a URL restriction; a later ordinary
primary-source download succeeded, as the receipts document. A blocked
web attempt therefore is not represented as final source unavailability.
Neither the release catalogue's aggregate claims nor its formalization
percentage is a theorem used or cited in XIX.

## Classical metadata and Stacks scope

The root freshly opened the publisher's Illusie ChapterVI record,
https://link.springer.com/chapter/10.1007/BFb0059574. Its metadata title is
“Cohomologie de diagrammes,” pages1–179 in LNM283 (1972). The chapter
body remains unavailable. XIX uses historical-programme credit only;
the master bibliography's longer title variant requires an explicit
metadata reconciliation, not an assertion that an original printed title
was checked. The completed XVIII manuscript is not silently rewritten.

The mapper's scoped Spaltenstein and SGA4IV/VI readings retain their
actual scope. They are not promoted to new whole-source readings by the
root. Additional root complete pinned-source reads for this stage cover
05SQ,06UQ,0FCL,08Q9,08QD,05V8,05V9; the comparison record keeps them
related, not whole matches to XIX's results. The root's errata receipts
separately adjudicate013R,064C and08Q8 against the pinned text and opened
current official pages. No pinned source was modified, no public comment
was posted, and08Q8 is not a proof dependency of the paper.

## Retrieval-reference audit

Tool references are provenance aids only; they are not invented bibliographic
identities. The scoped successful opens included `turn269326137view0`
(OpenAI release article), `turn269326137view1` (Zheng author page),
`turn867208160view0` (OpenAI repository), `turn867208160view1`
(corrigendum), `turn177435733view0` (raw catalogue), and
`turn483652174view0` (Hikita editable introduction). The Hikita setup was
then read again in its locally downloaded primary TeX. Catalogue find
contexts are `turn917565230view0`, `turn917565230view1`, and
`turn917565230view2`; no full-catalogue reading is inferred. The08Q8
official page is `turn940562281view0`. Every mathematical use above is
limited to the explicitly stated reading, even where a larger asset was
downloaded or a longer page was returned.

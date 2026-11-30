# Paper XVIII: bounded primary-literature and retrieval log

Recorded 2026-11-30 04:49 UTC. GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort unavailable. External source copies are kept exclusively in `research_cache/paper18`. A downloaded source is not counted as read unless a range is stated below. No global absence, novelty, or recursive proof-closure claim is made.

## Exact published and institutional sources

| Source / URL | Retrieval and actual reading | Use |
|---|---|---|
| Illusie, *Complexe cotangent et déformations II*, Chapter VI, https://link.springer.com/chapter/10.1007/BFb0059574 | Full publisher metadata page read: 1972, LNM 283, pp.1–179. Attempted `/content/pdf/10.1007/BFb0059574.pdf` returned HTML (209933 bytes), not the chapter. | Bibliographic metadata verified; VI theorem wording and proof **not opened**. |
| Illusie institutional thesis/exposition, https://bibliotheque.imo.universite-paris-saclay.fr/media/filer_public/ce/24/ce243c31-2953-498e-92cb-c8b2e70d207d/i_illusie-64.pdf | Downloaded 35-page PDF, SHA256 `ea17f4da0bc208b58d950885cc17f4337bd850e36938028605e789dd8d5c488e`; extracted text lines 1–220 read, including title, preface and first exposition pages. | The preface identifies the Halifax exposition and separate two-volume thesis publication. This is not Chapter VI. |
| Illusie author errata, https://www.imo.universite-paris-saclay.fr/~luc.illusie/Errsln283.pdf | One-page PDF entirely read; SHA256 `a94a04f38564b959c032e2921cb8a3dca262fec15b0c07449fe23b34acdefc2e`. | Corrections concern pp.246,277,279–281,292; no resolution of the VI attribution gate. |
| Illusie author page, https://www.imo.universite-paris-saclay.fr/~luc.illusie/ | First 31 returned lines read; links used for discovery. | Do not claim a complete author-site audit. |
| Segal (1968), https://www.numdam.org/item/PMIHES_1968__34__105_0.pdf | Original PDF downloaded, SHA256 `10d84b6de849398e59128ee2dd2db4d63e5414ffbb9a7ac9e16dfb8c74b9245d`; extracted lines 55–145 read, including all Proposition 2.1 and proof on printed p.106 and the adjoining nerve paragraph. | Exact natural-transformation/classifying-space homotopy input. No original page image inspection claimed. |
| Deligne (1974), https://www.numdam.org/item/PMIHES_1974__44__5_0.pdf | Downloaded SHA256 `d78d4f46742916cd669279e7db365e4db6a43f38d2dcdec6862c6d27d07216b3`; extracted text available. | At this record boundary, no exact passage is yet counted as read. |
| Chakhvashvili, arXiv:2507.15341v1, https://arxiv.org/src/2507.15341v1 | Original source archive SHA256 `f9ec231f3cbc21a4b29d4914691923365d31d0394f8eddf50410ea5e0c12783e`; `main-3.tex` lines 47–145 and 306–348 read. The first range includes title, abstract, BC definition, two propositions with proofs and nerve corollary. | Context: weak-pullback/surjectivity simplicial-set BC. Not the same as the invertible mate condition here. Later examples are only bounded context, not a full proof audit. |
| Volpe, arXiv:2110.10212v3, https://arxiv.org/src/2110.10212v3 | Original source archive SHA256 `cf889eca05b306960e42b5c186fff0f99272b50ad2895b1c42466aa9cbbda62b`; `supports.tex` lines 128–170 and 960–1010 read, including all proposition `locconstsheqdef` and definition `dfnloccontr`. | Context: essential/locally contractible infinity-topoi and relative projection formula. Different setting; no exact-overlap claim. |
| Volpe publisher, https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/topo.70050 | Primary search result supplies Journal of Topology 18(4), e70050, first publication 20 November 2025. | Metadata result, not a whole publisher-page or article reading. |
| Cisinski–Déglise, https://arxiv.org/abs/0712.3296 | Full arXiv metadata/abstract page read; only v1 listed (19 December 2007). Initial guessed v2 source request failed 404. Correct v1 retrieval pending at this record boundary. | General model-structure context; no exact theorem read yet. |
| Cisinski–Déglise author PDF, https://www.math.univ-toulouse.fr/~dcisinsk/sp.pdf | Downloaded 405451-byte PDF, SHA256 `8d90284391a12d6378514b7452874f24d1ce66d2d6a38cde6e76fe404ea8ac13`; text extracted. | No exact passage counted as read yet. |
| Groth, https://arxiv.org/abs/1112.3840 | Full metadata/abstract page read: latest v2, 13 February 2012; AGT 13 (2013),313–374, DOI 10.2140/agt.2013.13.313. Initial guessed v3 source request failed 404. | Context only pending exact-unit reading. |
| Groth publisher PDF, https://msp.org/agt/2013/13-1/agt-v13-n1-p10-s.pdf | Downloaded 560969-byte PDF, SHA256 `e9d8f81f593f47cd76072bd2f8848eaa5160a5c47fa5c59f771d8b3398c45447`; text extracted. | No exact passage counted as read yet. |

## Attached primary editions and exact units

The detailed ranges of Stacks and attached SGA 4 readings are in the companion source audit and `SOURCE_READS.tsv`. SGA 4 was read in the supplied French transcription, not from original printed page images. Stacks 08ND was additionally compared with the current official full page. The chapter-level source hashes are recorded separately. General proofs are to be cited at exact units rather than restated as new work.

## Search coverage

The following query groups were actually issued during this source-audit turn. Search findings are discovery unless an actual opening above or in the source-read table is recorded.

- Illusie retrieval: “Illusie Complexe cotangent déformations II chapitre VI pdf 1972”; “Illusie cohomologie diagrammes 6.6.2.1 6.6.4”; “Illusie Cohomologie de diagrammes pdf”; exact quoted “6.6.2.1”; and thesis/PDF variants. Publisher and institutional sources were then opened. A restricted working edition of volume I was discovered; its stated volume-II status does not supply the missing VI text.
- Derived and diagram comparison: “derived essential topoi left adjoint”; arXiv searches combining Beck–Chevalley, simplicial, and topoi; “The six operations in topology author arxiv”; direct exact-title and source-version lookups for the primary files above.
- Recent/venue coverage: `site:hexagonmath.org Illusie topoi` with a 365-day window; `site:arxiv.org derived left adjoints topoi` with a 730-day window; `site:eccc.weizmann.ac.il Beck-Chevalley`; and `site:openai.com Beck-Chevalley OR total topoi OR Illusie`. No exact new dependency was selected from the ECCC or AI-laboratory results. This is a bounded search outcome, not a claim that none exists.
- Earlier Hexagon-domain guesses `hexagon.edu` and `hexagon.com` returned no useful result and are not evidence about Hexagon mathematics. The corrected domain search exposed Hua 2611.00125 as a contextual discovery; no relevant exact proof passage was opened in this turn.
- Hora arXiv:2503.04317 and a contemporary Openmath lesson were discovery hits. No theorem/proof from either is used.

## Bibliographic recommendations

Use the Stacks Project's current stable tags for exact cited statements, with the pinned source receipt retained. Use SGA 4 exposé and section numbers with the original volume metadata verified by the root bibliography process. Segal's exact original reference is *Classifying spaces and spectral sequences*, Publications Mathématiques de l'IHÉS, 34 (1968),105–112. For Illusie, cite the chapter metadata only for historical location until the text is available; do not attach a theorem-credit claim to an unopened label. Contemporary Volpe/Chakhvashvili references are optional context, not prerequisites of the core proofs.

## Retrieval/read addendum, completed 2026-11-30 04:52:46 UTC

- Correct arXiv source versions were successfully obtained: Cisinski–Déglise 0712.3296v1, source archive SHA256 `79a2fee905b4f7b2be7a6e940308791db83e7236e57cabd09e4dd1030bec5d72`; Groth 1112.3840v2, source archive SHA256 `cfae87eb940406a239e80ce47d516f81452bece8eb6718066d59146965241c7a`. Earlier failed version guesses remain retrieval failures, not source readings.
- Cisinski–Déglise: actual arXiv `cmfab.tex`80–115 and473–545, `sp.tex`50–90; published PDF text1–70 and430–515, including the entire Theorem2.14 proof and Remark2.15 on p.228. Journal metadata actually read: *Homology, Homotopy and Applications*,11(1),219–260 (2009), published12June2009.
- Groth: actual arXiv `groth_derivators.tex`895–960; published PDF text1–65 and1060–1160. Exact model-category/Quillen/derivator units and their displayed proofs read; no recursive closure through all cited model-category background. Journal metadata actually read: *Algebraic & Geometric Topology*,13,313–374 (2013), published25February2013.
- Deligne: original PDF text1–55,230–295,410–535, including all5.3.5 clauses; the mathematical source explicitly credits SGA4 Vbis for their proofs. No original page images viewed.
- Official Stacks08ND response cached with SHA256 `5e28722cb550204dbdcabb895855447a157497ca6f4222c3011cd6b0b3b514ff`.

## Final bibliographic and supporting-unit openings

- Official SGA4 Tome1 metadata: https://link.springer.com/book/10.1007/BFb0081551, entire returned188line page read. It confirms1972,LNM269 and Grothendieck–Verdier's *Topos*,pp.299–518.
- Official SGA4 Tome2 metadata: https://link.springer.com/book/10.1007/BFb0061319, entire returned199line page read. It confirms1972,LNM270, Saint-Donat's Vbis pp.83–162 and Grothendieck–Verdier's VI pp.163–340. Original page images remain unopened; mathematical readings use the attached French transcription.
- Stacks03DI/03DJ complete units/proofs and03ES/03ET/03EV/03EW/03EX complete printed units read in the pinned file. A printed proof that says omitted is recorded as such.
- Q28 source1078–1173 (with1142–1173 reread untruncated) was opened for the circle and group/punctual application boundaries and computation declarations, not to certify its unread positive proofs.
- Cisinski–Déglise DOI10.4310/HHA.2009.v11.n1.a11 was present in the supplied source bibliography; the direct DOI browser opening returned an internal retrieval error. The author-hosted final PDF provides independently opened journal metadata and exact theorem wording; the recommendations use that verified URL.

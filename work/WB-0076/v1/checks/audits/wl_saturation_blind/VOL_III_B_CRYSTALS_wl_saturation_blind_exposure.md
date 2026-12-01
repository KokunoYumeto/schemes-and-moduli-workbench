# Exposure and source record for the statement-only saturation reconstruction

**Worker identity:** GPT-6 Astra (OpenAI), ChatGPT Pro mode, 30 November 2026.

**Classification:** Separate current reconstruction by the same model. This is not a claim of an external human referee, an independent model family, or a proof independent of the geometric starting data.

## 1. Exposure boundary

Before freezing, the worker read the complete approved statement-only packet, the limited classical source material enumerated below, and its own newly written files. It did not read the candidate manuscript, candidate proof, other project audits, other workbench proofs, parent composition records, prior worker histories, or any Hexagon/project paper. It did not obtain proof hints from another worker and did not delegate mathematical work.

The parent supplied the task, explicitly approved the packet's starting geometry and classical scope, and requested a proof of the full integral cokernel assertion. The only later inbound parent message before this record was frozen was a logistical instruction to move third-party excerpts and rendered source pages out of the delivered audit directory. It contained no mathematical content. That instruction was followed. A status message sent to the parent did not request proof information and expressly asked that candidate material continue to be withheld until the freeze.

The packet itself prints surrounding portions of Theorem B for identification. Those sentences were read as part of the packet and were not used as input theorems for saturation. The geometric setup was used as given. The proof establishes its own line-bundle and differential vanishing estimates.

## 2. Approved statement packet

- Path: `/workspace/scratch/7059b408b64b/VOL_III_B_CRYSTALS_work/audits/crystalline/wl_saturation_statement/VOL_III_B_CRYSTALS_wl_saturation_statement_packet.md`
- Actual exposure: complete file, printed to the worker at the first tool call.
- SHA-256: `11f446d88f14ffc669b3e2d6e7df08bc74d231f6c683b204f1f790e91a5ff45b`
- The observed hash agreed with the hash in the assignment.
- Sections used: §1 for the integral assertion and conventions; all of §2 as the granted construction; §4.1 for the permitted crystalline comparison and perfectness. §3 and §4.2 were read but were not invoked as mathematical input to the proof.

## 3. Berthelot–Ogus source

- Source: P. Berthelot and A. Ogus, *Notes on Crystalline Cohomology*, Princeton University Press, 1978.
- Original local PDF: `/workspace/scratch/7059b408b64b/VOL_III_B_CRYSTALS_base/library/002_Notes on Crystalline Cohomology/Berthelot & Ogus, Notes on Crystalline Cohomology(Princeton, 1978).pdf`
- Original PDF SHA-256: `f3565d2ce264c92a71f8f98495df563bbacfcbe75ee83b834aa620931c2e5534`
- Processing: the complete PDF bytes were read to hash the file; `pdftotext -layout` processed the PDF to locate relevant page text. The worker was shown only the search-hit pages listed below, followed by images of the three intended pages.
- Intended and invoked locations: Corollary 7.9, printed p. 7.15 / PDF page 150; Theorem 7.24.2–3, printed pp. 7-31–7-32 / PDF pages 166–167. The page images were inspected because formulas were omitted by text extraction.
- Incidental search-hit exposure: printed p. 7.24 / PDF page 159, containing Proposition 7.19 and the beginning of Lemma 7.20, appeared as extracted text because the search string matched the page number. This passage was not used. It was not rendered or inspected as an image.
- Adjacent material on the intended whole pages was also visible: the preceding proof fragment and Remark 7.10 on PDF page 150; the end of the preceding result and Theorem 7.24.1 on page 166; the proof of Theorem 7.24 and opening of Corollary 7.25 on page 167. Only the declared comparison/perfectness results were invoked.

The raw excerpt and page images were moved to the temporary sources directory at the parent's instruction. No third-party page image or extracted source text is included in the delivered audit directory.

## 4. Official Stacks retrieval

All external mathematical search and open operations used official Stacks Project sources. Searches were limited by the `site:stacks.math.columbia.edu` query and no nonprimary mathematical source was opened. The exact returned snippets and normalized open outputs are retained in the temporary source archives identified below, including incidental snippets that were not used.

The source links actually cited in the proof are:

- [Tag 01XS, §30.8](https://stacks.math.columbia.edu/tag/01XS): Lemmas 30.8.1 and 30.8.4, especially the rank-two projective-bundle direct-image formula and its quotient convention.
- [Tag 0BED, Lemma 33.29.1](https://stacks.math.columbia.edu/tag/0BED): coherent Künneth over a field.
- [Tag 06BB, §37.63(2)](https://stacks.math.columbia.edu/tag/06BB): the conormal exact sequence under the smoothness hypotheses used.
- [Tag 012X, §12.25](https://stacks.math.columbia.edu/tag/012X): Lemmas 12.25.1 and 12.25.3, double-complex spectral-sequence terms and convergence.
- [Tag 01FP, §20.25](https://stacks.math.columbia.edu/tag/01FP): Lemma 20.25.2, acyclic-cover computation of hypercohomology, considered for sheaves of k-vector spaces.

### Retrieval event 1

Tool: web search, `system2_search_query`, with the three queries:

1. `site:stacks.math.columbia.edu "Künneth formula" "field" "coherent"`
2. `site:stacks.math.columbia.edu "conormal" "smooth" "differentials" "exact"`
3. `site:stacks.math.columbia.edu "projective bundle" "Sym" "cohomology"`

Actual exposure: the returned search snippets. The referenced full PDFs were not downloaded or read by this operation.

### Retrieval event 2

Tool: web `open` for Tags 0BED, 01XS, 06BB, and `system1_search_query` for:

`site:stacks.math.columbia.edu "spectral sequence" "H^q" "hypercohomology"`

Actual exposure: the returned normalized page portions and search snippets. This included the statement of coherent Künneth, the beginning of the projective-space cohomology section, the conormal summary, and hypercohomology search results.

### Retrieval event 3

Tool: web `open` at Tag 01XS with requested line 140, Tag 01FP with requested line 85, and Tag 012X.

Actual exposure: the returned portions, including Tag 01XS lines 126–187 (the projective-bundle formula at lines 162–169); Tag 01FP lines 77–102 (Lemma 20.25.2 and subsequent discussion); Tag 012X lines 0–55 (the relevant double-complex formulas and convergence). No further linked source was opened.

## 5. Sources mentioned but not opened

The local Nakkajima–Yobuko file named in the assignment,

`/workspace/scratch/7059b408b64b/VOL_III_B_CRYSTALS_research_sources/crystalline/1902.09110v3.tex`,

was not opened, searched, or hashed. Its title and the proposed rational weak Lefschetz statement were read only as text already present in the approved packet and assignment. The proof does not invoke rational weak Lefschetz.

No prior project paper, manuscript bibliography, candidate argument, candidate source locator, or prior audit was used to guide this reconstruction.

## 6. Source asset hashes and retention

The following are temporary third-party source assets, outside the delivered audit directory. Hashes of web archives identify the exact locally serialized tool-return record, including snippets and normalized page portions. They are **not** asserted to be hashes of canonical HTML or PDF bytes served by the websites.

- Path: `/workspace/scratch/7059b408b64b/tmp/VOL_III_B_CRYSTALS_wl_saturation_blind_sources/VOL_III_B_CRYSTALS_web_01_retrieval.json`
  - SHA-256: `9ce6b181be84cee91ef2ea1281c970759f613036e23a5a9a7206c68194e3d417`
  - Content: Official Stacks searches for coherent Kunneth, conormal sequences, and projective-bundle cohomology.
- Path: `/workspace/scratch/7059b408b64b/tmp/VOL_III_B_CRYSTALS_wl_saturation_blind_sources/VOL_III_B_CRYSTALS_web_02_retrieval.json`
  - SHA-256: `19cddde6481cc3d9aff8ddeae7423bca0449ab33647cfd1a8a1dc1cf08632e28`
  - Content: Opened Stacks 0BED, 01XS and 06BB; searched official Stacks for hypercohomology.
- Path: `/workspace/scratch/7059b408b64b/tmp/VOL_III_B_CRYSTALS_wl_saturation_blind_sources/VOL_III_B_CRYSTALS_web_03_retrieval.json`
  - SHA-256: `79ad037da1b99b9a552ea9244d9c4f06c603167d81b6dac8ac49e06068735765`
  - Content: Opened focused portions of 01XS, 01FP and 012X.
- Path: `/workspace/scratch/7059b408b64b/tmp/VOL_III_B_CRYSTALS_wl_saturation_blind_sources/VOL_III_B_CRYSTALS_bo_located_excerpt.json`
  - SHA-256: `2c9088f76d0ae67b69f11950534dbf1f5d4dd6535eb07a8d5efcbf0a67ce6d15`
- Path: `/workspace/scratch/7059b408b64b/tmp/VOL_III_B_CRYSTALS_wl_saturation_blind_sources/VOL_III_B_CRYSTALS_bo_pdf_page_150.png`
  - SHA-256: `4ae369f928bdd6b68fbfced4c684cbbe776ac83ef3484ada81e4256397447abf`
- Path: `/workspace/scratch/7059b408b64b/tmp/VOL_III_B_CRYSTALS_wl_saturation_blind_sources/VOL_III_B_CRYSTALS_bo_pdf_page_166.png`
  - SHA-256: `68777033be3cddd65f1f8af4190d15ee63dac604c3128dad92fa731ac7c47fa7`
- Path: `/workspace/scratch/7059b408b64b/tmp/VOL_III_B_CRYSTALS_wl_saturation_blind_sources/VOL_III_B_CRYSTALS_bo_pdf_page_167.png`
  - SHA-256: `649ace1683c9c92074d0cef6633ec2c6765f9a88bdafb05591be10e8c3b99a0f`

## 7. Complete returned source-reference inventory

The tables identify every source heading included in the three returned web results. A row means snippet or normalized-output exposure only, with the narrower actual use described above. It does not imply the full linked page was read.

### Event 1

| Retrieval reference | Source URL |
| --- | --- |
| `turn823365807search21` | [https://stacks.math.columbia.edu/download/book.pdf](https://stacks.math.columbia.edu/download/book.pdf) |
| `turn823365807search0` | [https://stacks.math.columbia.edu/tag/0BEC](https://stacks.math.columbia.edu/tag/0BEC) |
| `turn823365807search22` | [https://stacks.math.columbia.edu/download/varieties.pdf](https://stacks.math.columbia.edu/download/varieties.pdf) |
| `turn823365807search1` | [https://stacks.math.columbia.edu/tag/0FLN](https://stacks.math.columbia.edu/tag/0FLN) |
| `turn823365807search2` | [https://stacks.math.columbia.edu/tag/06BB](https://stacks.math.columbia.edu/tag/06BB) |
| `turn823365807search3` | [https://stacks.math.columbia.edu/tag/06CD](https://stacks.math.columbia.edu/tag/06CD) |
| `turn823365807search4` | [https://stacks.math.columbia.edu/tag/01XS](https://stacks.math.columbia.edu/tag/01XS) |
| `turn823365807search23` | [https://stacks.math.columbia.edu/download/spaces-more-morphisms.pdf](https://stacks.math.columbia.edu/download/spaces-more-morphisms.pdf) |
| `turn823365807search5` | [https://stacks.math.columbia.edu/tag/0ELP](https://stacks.math.columbia.edu/tag/0ELP) |
| `turn823365807search6` | [https://stacks.math.columbia.edu/tag/0B1N](https://stacks.math.columbia.edu/tag/0B1N) |
| `turn823365807search7` | [https://stacks.math.columbia.edu/tag/0209](https://stacks.math.columbia.edu/tag/0209) |
| `turn823365807search8` | [https://stacks.math.columbia.edu/tag/02GX](https://stacks.math.columbia.edu/tag/02GX) |
| `turn823365807search9` | [https://stacks.math.columbia.edu/tag/049R](https://stacks.math.columbia.edu/tag/049R) |
| `turn823365807search10` | [https://stacks.math.columbia.edu/tag/055S](https://stacks.math.columbia.edu/tag/055S) |
| `turn823365807search11` | [https://stacks.math.columbia.edu/tag/0ELQ](https://stacks.math.columbia.edu/tag/0ELQ) |
| `turn823365807search12` | [https://stacks.math.columbia.edu/tag/049F](https://stacks.math.columbia.edu/tag/049F) |
| `turn823365807search13` | [https://stacks.math.columbia.edu/tag/0D0G](https://stacks.math.columbia.edu/tag/0D0G) |
| `turn823365807search14` | [https://stacks.math.columbia.edu/tag/0G8F](https://stacks.math.columbia.edu/tag/0G8F) |
| `turn823365807search15` | [https://stacks.math.columbia.edu/tag/0ELT](https://stacks.math.columbia.edu/tag/0ELT) |
| `turn823365807search16` | [https://stacks.math.columbia.edu/tag/0ELV](https://stacks.math.columbia.edu/tag/0ELV) |
| `turn823365807search17` | [https://stacks.math.columbia.edu/tag/0BEZ](https://stacks.math.columbia.edu/tag/0BEZ) |
| `turn823365807search18` | [https://stacks.math.columbia.edu/tag/00AO](https://stacks.math.columbia.edu/tag/00AO) |

### Event 2

| Retrieval reference | Source URL |
| --- | --- |
| `turn737761720search0` | [https://stacks.math.columbia.edu/tag/01FP](https://stacks.math.columbia.edu/tag/01FP) |
| `turn737761720search4` | [https://stacks.math.columbia.edu/download/book.pdf](https://stacks.math.columbia.edu/download/book.pdf) |
| `turn737761720search1` | [https://stacks.math.columbia.edu/tag/09VX](https://stacks.math.columbia.edu/tag/09VX) |
| `turn737761720search5` | [https://stacks.math.columbia.edu/download/hypercovering.pdf](https://stacks.math.columbia.edu/download/hypercovering.pdf) |
| `turn737761720view0` | [https://stacks.math.columbia.edu/tag/0BED](https://stacks.math.columbia.edu/tag/0BED) |
| `turn737761720view1` | [https://stacks.math.columbia.edu/tag/01XS](https://stacks.math.columbia.edu/tag/01XS) |
| `turn737761720view2` | [https://stacks.math.columbia.edu/tag/06BB](https://stacks.math.columbia.edu/tag/06BB) |

### Event 3

| Retrieval reference | Source URL |
| --- | --- |
| `turn546670307view0` | [https://stacks.math.columbia.edu/tag/01XS](https://stacks.math.columbia.edu/tag/01XS) |
| `turn546670307view1` | [https://stacks.math.columbia.edu/tag/01FP](https://stacks.math.columbia.edu/tag/01FP) |
| `turn546670307view2` | [https://stacks.math.columbia.edu/tag/012X](https://stacks.math.columbia.edu/tag/012X) |

## 8. Original deliverables and freeze policy

Original proof: `VOL_III_B_CRYSTALS_wl_saturation_blind_proof.md`.

Original exposure record: this file.

Original source-asset metadata: `VOL_III_B_CRYSTALS_source_asset_metadata.json`; it contains paths, hashes, and descriptions, not third-party source text.

The immutable JSON freeze records the exact SHA-256 values of those original deliverables and the approved packet, the worker identity, and the UTC freeze time. The proof and exposure files were reread and checked before the freeze. The check included the characteristic-2 endpoint, the symmetric-power dual convention, the local differential and residue formulas, the shift in the relative derived cone, and preservation of torsion in the final cokernel. Any later candidate comparison or correction must be saved separately, leaving these frozen bytes unchanged.

The conclusion is a complete proof of the assigned saturation assertion, conditional only on the packet's given geometric setup and the declared classical input. It also proves injectivity and finite freeness of the degree-two cokernel. No equality of p-torsion dimensions is used as a replacement for an integral cokernel argument.

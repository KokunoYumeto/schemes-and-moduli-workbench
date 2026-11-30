# Paper VII: primary-source access and opening record

Date: 29 November 2026. Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed by the runtime. This record reports actual opening and comparison, not an independent reproof.

The JSON receipt beside this record gives URLs, byte counts and SHA-256 values for every successfully fetched external mathematical source used in Paper VII. Original texts and extracts remain outside deliverables. The attached EGA and Stacks texts are identified by their original source locations and the pinned Stacks commit a04446e. No source files were changed.

## Full root readings supporting the paper

- EGA IV.1, original French TeX, 0_IV19.2.1–5;19.7.2–3;19.8.1–2. The full published lifting theorem is complete local; its arbitrary base ideal does not itself provide the nonlocal square-zero result. The Cohen definition requires flatness and a separable closed-fibre field. Proposition19.2.5 already proves both module properties under tensor product and completion, so these known facts are cited rather than re-proved.
- Cote22 attached transcription scans010–016, read in full. The undefined P is not identified with either explicit modern module condition. Literal B/C comparisons, finite associated-graded criteria, countable projective towers, completed-base-change closure and the Artinian regular-sequence step are distinguished. Independent original-image verification is in the source reviewer's separate record.
- Stacks:00IN,00MA,00MB,00MG,0321,04EG,051C,051F,051G,059K,05CZ,05GG,05GH,07DV,07ED,07EG,07LV,07NP,07NQ,07PM,08QQ,08QX,08SF,08SP,091D. The cited full statements and proof units were opened. For091D the referenced abelian-system proof was also read in full (more-algebra.tex22943–23009), not just the sentence referring to it. For00MG the one-element criterion00MF and its dependency00ME were read. Every rank/finiteness assumption was compared with the manuscript.
- Blickle–Fink arXiv2501.09437v1: original TeX Theorem2.10, context and2.11 proof; the PDF confirms exact numbering. André's criterion is used through this opened source. The original André monograph was not independently opened and is not a separately verified dependency. The 2026 journal publication has different bibliographic status; the cited version is explicitly the2025 arXiv v1.
- Neeman1992: original journal PDF, full Lemmas2.9–2.14 and proof of2.8 around pp526–528; the page containing2.12 was visually checked. Its vanishing criterion applies to arbitrary complexes over a Noetherian ring, without finite cohomology. No original TeX was found.
- Pérez Rodríguez0801.2846v1: exact pseudo-finite-type definition and full affine lifting corollary/proof chain. Author page https://martapr.webs.uvigo.es/Inv.html and primary journal metadata were opened. A pseudo-finite-type lifting theorem is not treated as an arbitrary Noetherian-algebra theorem.
- Tabaâ2002.02727v1: original TeX Lemma3.3 and its proof. The paper's local field-base Noetherianity criterion is credited as a comparison; the general completion input in our corollary is the opened Stacks05GG/05GH.
- Magarian–Mott1972: original Cambridge PDF, pp235–238 opened, with §1p235 specifically used for the classical non-Noetherian field-tensor phenomenon. The characteristic-zero Cohen-algebra example is given with an explicit ascending chain.

## Access limitations, not mathematical dependencies

The older Rochester URL for Neeman returned503; the current Ravenel archive URL succeeded and its PDF was read. Pérez's arXiv source is a gzip-compressed single TeX file; the initial tar extraction failed, then direct gzip decompression succeeded. These are access/format events, not proof failures.

Vámos1978, DOI10.1017/S0305004100054840, publisher title/metadata page was opened. Both the initially constructed and the canonical publisher PDF URL redirected to the abstract page and returned HTML, not a PDF. No full-text opening or theorem verification is claimed. Secondary discussions identify its Theorem11 as a broader field-tensor criterion, but this inaccessible theorem is not a mathematical dependency or a verified bibliography entry. The saved HTML and failed-access receipts remain outside deliverables. No priority is inferred from these access limits.

## Search coverage

Primary-source searches covered arXiv, journal pages, authors' pages, ECCC and Hexagon. Searches addressed nonlocal Noetherian adic Cohen lifting; square-zero formally smooth lifting; complete-local versus general adic hypotheses; cotangent complexes of regular maps; residue-field detection; topological projectivity and Artin–Rees; and Noetherian completed tensor products. ECCC hits for Cohen were unrelated complexity-theory works; Hexagon searches did not supply an exact published replacement. These negative results are not evidence of priority.

The additional exact query strings used for the completed-base-change audit were: '"tensor product" "fields" "Noetherian" "Vámos"'; '"completed tensor product" "Cohen" "Noetherian" algebra formal smoothness'; '"tensor product" "Noetherian" "Vámos" "Theorem 11"'; and '"K" "finitely generated" "tensor product" "Vámos" fields Noetherian filetype:pdf'. They located the Magarian–Mott primary PDF, Tabaâ's original arXiv source, Vámos's restricted publisher page, and author-hosted later applications. Only the sources opened at the required mathematical loci support the paper.

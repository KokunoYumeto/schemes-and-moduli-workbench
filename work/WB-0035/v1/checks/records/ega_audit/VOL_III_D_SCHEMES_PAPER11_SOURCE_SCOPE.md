# Paper XI: source scope and target-adic formal projectivity

## Status and exposure

Date: 2026-11-29. Auditor: GPT-6 Astra (OpenAI), ChatGPT Pro mode, agent `ega_audit`; the effort setting is not exposed. This is an **after-exposure source and proof audit**. It is not a blind reconstruction, human certification, or formal verification. The future independent worker's proof has not been opened. No central inventory or manuscript was edited.

The assigned mathematical scope is the target-adic assertion `C-SA23-ega-060`, together with a hypothesis check of the parent's graded statement packet. Relative depth and the neighboring proposed simplifications of EGA 0_IV 19.4.6–19.4.7 are outside the selected paper. The parent owns the full graded G1–G4 source audit.

**Conclusion.** The full target-adic equivalence is mathematically valid with the exact hypotheses in the packet. Its proof follows from the opened EGA definition, the Artin–Rees pro-homology result Stacks 0EGU, and local flatness results 00MK and 0523. It does not require completeness, a regular closed fibre, or equality of the source-adic and target-adic topologies. An exact prior-publication comparison with Suzuki's 1966 and 1968 papers remains unresolved: bibliographic records were obtained, but their mathematical statements and proofs were not. No priority or novelty conclusion follows from that access limitation.

## Canonical records and archival scope

The complete canonical objects for `C-SA23-ega-055` and `C-SA23-ega-060` were read from `work/ledger_cache/dossier_canonical_records.jsonl`. A working source copy is in `work/paper11/ega055_060_canonical.json`, outside deliverables. The original ledger locators are `OTHER_other_sources_notes_papers_outside_results.tex`, starts 416808 and 416868 respectively. The inherited check lists were treated as provenance, not as new mathematical checks.

| Item | Exact scope recovered | Relation to earlier papers |
|---|---|---|
| `E:DOSSIER_EGA_SGA:C-SA23-ega-055` | Deligne's pro-Tor comparison for a local Noetherian map, a finite source module N, a finite target module M, and powers of an ideal of the source; the surrounding text also proposes an application to relative depth. | The precise pro-Tor assertion was covered in Paper IX. That does not by itself settle every relative-depth assertion in the surrounding prose. The latter remains separate. |
| `E:DOSSIER_EGA_SGA:C-SA23-ega-060` | For a local map (A,m)→(B,n) of Noetherian local rings and a finite B-module M, A-flatness is equivalent to formal projectivity when A has its m-adic topology and M its **n-adic** topology. | Paper VII contains a proper-hypothesis special case and square-zero preservation statements. Paper IX uses a different, source-adic pro-system. Neither is a whole-statement duplicate of this target-adic assertion. |

All six supplied transcriptions `source/his_text/23/23_scan060.tex` through `23_scan065.tex` were read in full. Original images of scans 064 and 065 were actually viewed in this task. They are printed leaves 63 and 64. The former states both topologies and finite generation over B; the latter contains the Artinian reduction, arbitrary coefficient-module Ext test, uniform vanishing concern, and finite-B-complex Artin–Rees route. These observations do not depend on an inferred reading of an unread scan.

The original official PDF is `research_cache/paper09/Grothendieck_cote23.pdf`, from `https://grothendieck.umontpellier.fr/23.pdf`, SHA-256 `4e34450a12349194215f837a7d683c4fc45255ebd60a69ffa09dd5ff12420a6c`. The actually viewed images were `research_cache/paper10/cote23_scan-064.png` and `research_cache/paper09/cote23_scan-065.png`.

The neighboring canonical claims were inspected for scope. The regular-sequence package `ega-058` belongs to Paper X; `ega-056` and `ega-057` have the Cohen-factorization and algebraic-extension scope of Paper IX. The heterogeneous `ega-061` record must not be marked wholly settled merely because some of its D-series corrections appeared in Papers I–II. Its proposals about 19.4.6–19.4.7 remain distinct and are not included here.

## Exact known inputs actually opened

| Primary unit | Actual reading | Sufficient content and qualification |
|---|---|---|
| EGA 0_IV 19.2.1–19.2.5 | Full statements and proofs, attached French TeX, lines 734–875. | Definition of formal projectivity; equivalent quotient tests; strict formal projectivity; equality of the two notions when the module topology is induced by the base topology; completion/base-change preservation. The induced-topology hypothesis of 19.2.4 cannot simply be assumed for the n-adic topology. |
| EGA 0_IV 19.7.1 and 19.7.1.1 | Full statement and first numbered proof, lines 3140–3205. | The flat local algebra with formally smooth closed fibre admits cofinal quotients by powers of lifted regular parameters which are free over the Artinian base. This supplies the quoted strict-projectivity special case, not the whole arbitrary-finite-module assertion. |
| Stacks 0EGU | Complete statement and proof, `more-algebra.tex` 28867–28997. | For a finite three-term complex over a Noetherian ring and a fixed ideal, homology after quotient by powers of that ideal is pro-isomorphic to the corresponding quotients of homology. Apply over **B with ideal n**. |
| Stacks 00MK | Complete statement and proof, `algebra.tex` 23583 onward. | If R→S is a local map of Noetherian local rings and M is a finite S-module, vanishing of Tor₁ᴿ(κ(R),M) implies R-flatness. No finiteness of M over R is required. |
| Stacks 0523 | Complete statement and proof, `algebra.tex` 23808 onward. | For Noetherian R,S and M finite over S, flatness of every M/I^sM over R/I^s gives flatness at primes over IS. The local specialization gives exactly the passage from all Artinian quotients back to A. |
| Stacks 051C, 0AS8, and the nearby variant of the local flatness criterion | Complete statements and proofs read as context. | These support the flatness conventions. They are not substituted for 0523's all-powers assertion. |

The full pinned Stacks TeX corpus was searched for the exact terminology “formally projective,” “formal projectivity,” and “topologically projective”; no matching theorem unit was found. This limited text search does not establish absence of an equivalent result under other terminology.

Additional EGA context was opened: 19.1.11–19.1.15 and 19.4.5–19.4.6 in full; the statement and beginning of the proof of 19.4.7 only. **The complete 19.4.7 proof was not read in this task.** These readings do not widen Paper XI's scope or certify the archive's proposed simplifications.

## Checked proof of the target-adic equivalence

This is an original audit reconstruction using the known inputs above. Its purpose is to verify every inference and distinguish the topologies. It is not a claim that the theorem or its general homological ingredients are new.

Let (A,m)→(B,n) be local and Noetherian, let M be finite over B, and put X_r=M/n^rM. EGA's definition requires a lifting for every open ideal J of A, every surjection P→Q of discrete A/J-modules, and every continuous A-linear map M→Q. In particular, the test modules are not restricted to finitely generated modules. The phrase “discrete test module” here means an A/J-module for one open J, so it is uniformly annihilated by that ideal. It should not silently be replaced by an arbitrary module which is only elementwise m-power torsion.

### 1. Reduction to Artinian base quotients

For every s≥1 set A_s=A/m^s, B_s=B/m^sB, and M_s=M/m^sM, with the quotient n-adic topology. Continuous A-linear maps from M into a module annihilated by m^s factor uniquely through M_s, and continuity is equivalent after taking this quotient. Every open ideal of A contains some m^s. Consequently EGA 19.2.1–19.2.2 give

    M formally projective over A  ⇔  every M_s formally projective over discrete A_s.

The rings B_s are still Noetherian local rings and the modules M_s are finite over them. If M is A-flat, each M_s is A_s-flat. Conversely, if every M_s is A_s-flat, Stacks 0523 with I=m gives A-flatness of M. Thus it suffices to prove the equivalence for Artinian local A. Testing only the residue-field quotient is not the same as this all-powers reduction.

### 2. The continuous Ext criterion over an Artinian base

Assume A is Artinian, so its m-adic topology is discrete. For an arbitrary A-module N set

    T^i(N) = colim_r Ext^i_A(X_r,N).

Then T^0(N)=Hom_cont,A(M,N), with N discrete. Filtered colimits are exact, so the Ext long exact sequences remain exact after taking these colimits. If T^1(N)=0 for every N, the exact sequence associated to 0→N→P→Q→0 gives every required continuous lift. Conversely, embed N into an injective A-module E. Formal projectivity gives surjectivity T^0(E)→T^0(E/N), and T^1(E)=0, hence T^1(N)=0. Therefore

    M formally projective  ⇔  T^1(N)=0 for every A-module N.

The general continuous-Ext lifting criterion was already used in the source and Paper VII. It should be cited or recalled briefly in the manuscript, not advertised as a new general theorem.

### 3. Arbitrary coefficient modules and uniform pro-zero

Let k=A/m. Nilpotence of m gives every A-module a finite Loewy filtration whose factors are k-vector spaces, regardless of their dimension. The long exact sequences therefore reduce vanishing of T^1 for all A-modules to vanishing for all k-vector spaces V.

For every r and arbitrary k-vector space V there is a natural isomorphism

    Ext^1_A(X_r,V) ≅ Hom_k(Tor^A_1(X_r,k),V).

To verify it, use a free A-resolution of X_r. Its Hom complex into V is the k-linear dual-to-V of its tensor complex with k. The functor Hom_k(-,V) is exact, even when the vector spaces or free modules have infinite rank. Naturality in X_r gives the compatibility with transition maps.

Write U_r=Tor^A_1(X_r,k), an inverse system. If it is pro-zero, every transition to any fixed level eventually vanishes, so the displayed Hom colimit vanishes for every V. Conversely, fix r and take the **particular allowable test space V=U_r**. The identity map of U_r represents an element at level r. Its vanishing in the colimit means that for some s≥r its pullback U_s→U_r is zero. This is exactly pro-zero, with one transition killing the whole target U_r. Thus

    M formally projective  ⇔  {Tor^A_1(X_r,k)}_r is pro-zero.

This identity-class argument directly verifies the needed uniformity. It neither assumes that the U_r are finite-dimensional over k nor replaces the arbitrary-coefficient lifting condition by a residue-field-only Ext test.

### 4. Target-adic Artin–Rees and local flatness

Choose a free A-resolution F_•→k having finite free terms; A is Noetherian and k is finite, so this is possible. The complex C_•=F_•⊗_A M has finite B-module terms. At degree one use the three terms C_2→C_1→C_0. Applying Stacks 0EGU over B with the ideal n gives

    {Tor^A_1(M/n^rM,k)}_r ≅ {H/n^rH}_r,
    H=Tor^A_1(M,k).

The module H is finite over B because it is homology of finite B-module terms. If H=0, the system is pro-zero. Conversely, all transition maps H/n^sH→H/nH are surjective. Pro-zero forces one of them to be zero, hence H/nH=0. Finite-module Nakayama then gives H=0. No completeness or Krull-intersection argument is needed in this last step.

Finally, Stacks 00MK identifies H=0 with A-flatness of M. Together with steps 1–3 this proves the complete assertion of `ega-060` and Theorem C of the packet.

### 5. Hypotheses used, and no hidden topology identification

Noetherianity of A supplies finite free terms in a resolution of k and Artinian quotients A/m^s. Noetherianity of B and finiteness of M over B supply finite complex terms, finite H, Artin–Rees, and Nakayama. Locality puts mB inside n and makes the local criterion apply. Completeness, finiteness of B over A, and regularity of B/mB are unused.

The two adic topologies can genuinely differ. Take A=k[[x]], B=A[[t]], and M=B. No power of n=(x,t) is contained in xB, since t^r is not divisible by x. The quotient map B→B/xB=k[[t]], with its target discrete, is continuous for the xB-adic topology and is not continuous for the n-adic topology. Thus equality of the two lifting categories cannot be assumed. Both flatness and the theorem's formal-projectivity conclusion hold in this example, but they hold by the proved theorem, not by identifying the topologies.

## Precise comparison with completed papers

### Paper VII and root_A3

The full proofs of source A18 and A19 were reread. A18 is square-zero preservation of formal projectivity for a flat Noetherian algebra B; A19 adds completeness and strict formal projectivity in its hypothesis and conclusion. Neither is a whole-statement version of arbitrary finite M with the target maximal-adic topology.

Paper VII's `corollary-artinian-base-regular-sequence-projective-quotients` was reread in full, including its proof. Its scope is A Artinian local, B flat and local Noetherian over A, with a closed-fibre regular sequence whose ideal is maximal-primary. Powers of lifts give cofinal open ideals and free A-module quotients. It therefore proves strict formal projectivity of B in that proper-hypothesis case, without a completeness assumption. It is a valid special case of the present target-adic theorem for M=B. It does not settle arbitrary finite M or an arbitrary closed fibre. The earlier pointer to Paper VIII was a numbering slip: root_A3 belongs to **Paper VII**; Paper VIII treats root_A4 and nonopen loci.

### Paper IX

Paper IX's pro-Tor theorem uses a source ideal a⊂A and the system N/a^rN. Here the system is M/n^rM over the target ring. Applying the finite-complex Artin–Rees theorem over B directly gives this target-adic comparison; it does not require importing a nonexistent equality n^rM=m^rM or a cofinality assertion. The two results share an established homological input, but their whole statements and topology data differ.

## Hypothesis check of the parent's statement packet

The entire packet `checks/records/VOL_III_D_SCHEMES_11_statement_packet.md` was read. Its SHA-256 at this reading is `c27ab080fe01a610e0778e05b347cd2e618115a48cc50a2562802e5a4af31e5b`. This reading is source-aware; no blind-proof claim is made.

**Theorem A.** All four conclusions have sufficient hypotheses. The tensor description and the degree-zero direct summands prove the two flatness equivalences and the flat/projective/finite-projective component assertions. In particular, no finite generation is needed for the projective assertion: tensor products of projective modules over a commutative ring are projective, finite sums preserve projectivity, and the two end summands recover A_n and C_n.

For A(3), augmentation compatibility is indeed unnecessary. If C is B-flat, the kernel I of the split surjection B→C satisfies I/I²=0. The graded ideal I has no degree-zero part, so induction on degree gives I=0 without finite generation. Thus φ is an isomorphism and u=φ⁻¹. For a homogeneous a∈A_+ the isomorphism v sends both a⊗1 and 1⊗φψ(a) to ψ(a). They lie in distinct direct summands of the total graded tensor product, so their equality forces a=0. Conversely A=K makes v=u an isomorphism. The dual-number example satisfies every hypothesis and shows the missing C-over-B flatness precisely.

**Theorem B.** The added equation φψ(A_+)=0 is sufficient for the kernel/surjectivity equivalence and section independence. The degree-inductive argument terminates in each total degree even if the components are infinitely generated. For the Hilbert assertion, the degree-n source is a finite sum of tensor products of finite projectives. A surjection to finite projective B_n splits; equality of all fibre ranks forces its projective kernel to vanish. Over a local base the closed point alone suffices because these modules are finite free. Surjectivity is indispensable. All four stated failures were checked from their explicit maps; no missing algebra-map or section hypothesis was found.

**Theorem C.** The statement is exactly the checked target-adic theorem above. Its definition correctly uses arbitrary discrete A/J-modules, includes every open ideal, and does not add completeness or a closed-fibre condition.

## Suzuki literature gate: metadata versus mathematical source access

The following works were identified accurately, but **neither original mathematical text was successfully opened**:

- Suzuki, S. (1966). Note on formally projective modules. *Journal of Mathematics of Kyoto University, 5*(3), 193–196. DOI: `10.1215/kjm/1250524481`.
- Suzuki, S. (1968). On the flatness of complete formally projective modules. *Proceedings of the American Mathematical Society, 19*(4), 919–922. DOI: `10.1090/S0002-9939-1968-0227161-3`.

Crossref metadata for both was downloaded and read. The 1966 page range was also supported by the indexed bibliography of Suzuki's later primary paper, but that later paper was not itself read in full. OpenAlex provided only Euclid locations for the 1966 paper, not an independent institutional full-text copy.

Publisher/host attempts were recorded rather than mistaken for successful PDF retrieval. Euclid's current, legacy, and DOI download URLs returned an access-challenge HTML page. The AMS URLs returned HTTP 403. The JSTOR stable PDF URL `https://www.jstor.org/stable/pdf/2035340.pdf` returned a 3,038-byte HTML page rather than a PDF. No challenge was bypassed. Exact-title, DOI, theorem-term, and institutional-repository searches did not yield another opened primary copy. Secondary biographies and bibliographic mirrors were used only to discover addresses and metadata, not to infer theorem scope.

Receipts and metadata are under `research_cache/paper11/`. In particular:

| Cache | SHA-256 / status |
|---|---|
| `Suzuki1966_crossref.json` | `099e2fe8456762254fbaba655d8b5c994569f5bf2f10c05b45803da5a3a6ec6c` |
| `Suzuki1968_crossref.json` | `fd4de330376f4d0510032e8d1743f0bca5b15a899b5ca8cdbfdbd67d0a187633` |
| `Suzuki1966_openalex.json` | `4e2dbbdf5c1383cefc4550c064eec283b6a66a1bdfed7a97210552c5c1ca7081` |
| `Suzuki1968_jstor.html` | `32ed63159c77e21ee19ca1b9aa3213ccf0218eb59539560b132a8e68ef0e18ea`; not a PDF |

Accordingly, no whole-result equality, nonoverlap, or priority relation with either Suzuki paper has been checked. Their titles alone do not determine whether their topology is induced, whether completeness is required, or whether a finite target-module hypothesis is present. They are not mathematical dependencies of the proof above. A manuscript may honestly present the archival assertion and a proof from the opened EGA/Stacks inputs without claiming originality, but must not label Suzuki's exact theorem as read or compared until the original statement is available.

## Reading fingerprints

| File | SHA-256 |
|---|---|
| `source/his_text/23/23_scan060.tex` | `0e0d9f0ee9f97f26f5456217d1f357becceea2f9692d3c22478cf92e7b81d9c3` |
| `source/his_text/23/23_scan061.tex` | `80e44143454dd6b18186d6861961d61fe33972cb5fee22670045f4e4d98c03da` |
| `source/his_text/23/23_scan062.tex` | `16660753d85698da3db68dd115763cf1023a552d156b173299e5dfadbdd9d913` |
| `source/his_text/23/23_scan063.tex` | `071897551844ecda4b0a86032cc64383147b3dd67c2d4239b1a1c46fdfebb642` |
| `source/his_text/23/23_scan064.tex` | `003c911d9e436d94aa11b9830b959952819daf99f8036a3a206afb20d4b7486a` |
| `source/his_text/23/23_scan065.tex` | `cb5e8a3272a0a8bd9fc7a04c2f7b9479b30f7279fafe9a5d3d0e93a6d2d3f70f` |
| `source/latex_sources/EGA_FR/source/ega4/ega0-19-fr.tex` | `08fafaa8a1fda880a3db69689244db3de2a2a9494c6eceab04a09f2eb9eb189e` |
| `source/stacks/source/algebra.tex` | `fdbe752528ebb5c0487904cc2655b99710d3dd18c21363ac1363953128123ed4` |
| `source/stacks/source/more-algebra.tex` | `ebd7a98350960545d81d56202c18f91ba33dbc0a44c19d53510ead45677e471e` |
| `source/returns/RESEARCH_SA23/RESEARCH_SA23/sections/root_A3.tex` | `a27fd00f82311990911a0b4fbf000810a04914a99a2d5005d8b84c907eeddc82` |
| Paper VII TeX | `e7ca19202806ea5e9b494f91ec768a8576ccee43b11d440c9be0a00583dab6d6` |
| Paper IX TeX | `efc611c0493b393a72d55a04211ced9497fce27933b36d7aa9938fc2228cbb24` |

## Supplement: graded source and additional primary readings

After the first source audit was saved and before the full manuscript reading, the entire supplied `algebra_G.tex`, including all four labeled statements and every proof, was read. All three complete transcriptions 096–098 were read, and all three original full-page images in `research_cache/paper11/cote23_scan-96.png` through `cote23_scan-98.png` were actually viewed. Their archive footers are 95–97. This is the auditor's own image inspection, distinct from the parent's earlier inspection.

The G1–G4 proofs pass after exposure. The original diagram contains no written augmentation-composition condition; the section has the displayed direction C→B. The source's degree-one margin on scan 096 gives the additional equivalent kernel description when A is generated by A₁. The original scan 097 visibly conditions its Hilbert inequality on the splitting clause alone. Its deletions and margin changes justify retaining the cautious literal-reading formulation rather than attributing a definite final erroneous intention. Scan 098 states the three flatness implications in the order used by the manuscript. The parent's additional polynomial section-dependence example is not falsely described as one of the old source's finite examples.

The degree-one margin has a short complete verification: if A is generated by A₁, its positive ideal is generated by A₁. Thus I=ψ(A_+)B is equivalent to I=ψ(A₁)B. In degree one this gives I₁=ψ(A₁), because B₀=K. Conversely I₁=ψ(A₁) and generation of I by I₁ give the same ideal equality. No separately assumed augmentation condition is needed for this particular equivalence: either of those conditions already places ψ(A₁) in kerφ, and hence places ψ(A_+) there. This observation was sent to the parent for explicit coverage of the margin.

The following additional pinned Stacks primary units were read in full, including their proofs: 00HC, `lemma-composition-flat` at algebra.tex 8671–8705; 00HI, `lemma-flat-base-change` at 8888–8900; 00M6, the complete conormal-Tor remark at 18689–18698; 05CF, `lemma-characterize-projective` at 18794–18843; and 00NX, `lemma-finite-projective` at 19026–19167. These are exact sufficient inputs for the manuscript's standard flatness, projectivity, and fibre-rank claims. Tag 00NV is a section locator, while 05CF gives the exact arbitrary-rank projective/direct-summand equivalence.

Additional fingerprints:

| File | SHA-256 |
|---|---|
| `source/returns/RESEARCH_SA23/RESEARCH_SA23/sections/algebra_G.tex` | `cd5c8e5ea28870974de668b01335ef09f1836b824253516f7996aa521ba15b2a` |
| `source/his_text/23/23_scan096.tex` | `0633a18a03de8762be75586cc1e4ef5b0abe04d0fc552bb2671a054db3382271` |
| `source/his_text/23/23_scan097.tex` | `3bc6fc10b0a132486053b84824acd62ed0edc7f09ddd74d6bdddc2d04a09e2ee` |
| `source/his_text/23/23_scan098.tex` | `7cd5039a4947143b7a2cb533d5b7acaf30be224ec8c4935d80ae6f47ee94ec86` |

## Primary references used mathematically

Grothendieck, A., & Dieudonné, J. (1964). *Éléments de géométrie algébrique IV: Étude locale des schémas et des morphismes de schémas, première partie*. Publications Mathématiques de l'IHÉS, 20, 5–259. Exact units: 0_IV 19.2.1–19.2.5 and 19.7.1.1; attached French source locators are recorded above.

The Stacks Project Authors. (2026). *The Stacks Project*. Exact units: [00MK](https://stacks.math.columbia.edu/tag/00MK), [0523](https://stacks.math.columbia.edu/tag/0523), and [0EGU](https://stacks.math.columbia.edu/tag/0EGU). Mathematical readings in this audit used the pinned supplied TeX and full proofs, with the hashes above.

## Final added known-input comparison

The revised manuscript credits the field-valued Ext–Tor identification to derived tensor–restriction adjunction, Stacks [0GMT](https://stacks.math.columbia.edu/tag/0GMT). The entire 0GMT statement and proof at `more-algebra.tex` 14753–14766 were opened. The complete cited adjunction lemma [0FND](https://stacks.math.columbia.edu/tag/0FND), including its preceding triangulated-localization setup and full proof, was read at `derived.tex` 9479–9568. The SHA-256 of `derived.tex` is `a9b8db97c916374012e2ee8dc0ad45d91ff66fd4623feed45058d56b2e913cf9`.

The specialization is exact: derived tensor along A→k is left adjoint to restriction; apply this to X and N[1], then use that Hom_k(-,N) is exact. The resulting degree-one formula is natural in X, and arbitrary dimensions and arbitrary free-resolution ranks are permitted. The manuscript's short verification is properly labeled as this known field-valued form. This added source comparison does not alter the theorem's hypotheses or the unresolved Suzuki comparison.

# Paper IX: source and proof audit

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed. This is an after-exposure review of the supplied arguments, not a blind reconstruction. No independent worker proof has been opened. Source copies remain outside deliverables in research_cache/paper09.

## Completed readings at the first audit stage

The complete supplied sections algebra_B1.tex (122 lines) and algebra_B2.tex (116 lines) have been read, including every statement, proof, and scope remark. The complete archive transcriptions cote23 scans060–063 have also been read. At this initial stage the original images had not yet been read; their subsequent opening is recorded below. Root owns the source-PDF retrieval.

The relevant conventions, Definitions2.1,2.3,2.5 and full Fact2.6 in Nasseh–Sather-Wagstaff arXiv:1205.2119v3 have been opened in the original TeX cached by root. The complete supplied Stacks0EGU statement and proof (more-algebra.tex28866–28997) have been opened. The original Avramov–Foxby–Herzog paper has not been opened; its theorem is credited through the precise NSW primary-source statement.

## B1-1: minimal Cohen factorization

The exact known result is NSW Fact2.6(a), with the definitions preceding it: a local homomorphism with complete target admits a minimal Cohen factorization through a complete Noetherian local ring; the first map is flat with regular closed fibre and the second is surjective. No separability hypothesis is present in this existence assertion. This must not be confused with NSW's separately defined Cohen homomorphism, which does include separability of the residue-field extension.

The supplied conversion to the archival formulation is correct. For a flat local map A→C, the local dimension formula identifies dim(C)−dim(A) with dim(C/mC). Regularity of this closed fibre identifies its dimension with its embedding dimension. Minimality equates that number with edim(B/mB). The surjection of the closed fibres has common residue field K and a surjection of finite-dimensional K-cotangent spaces; equality of dimensions makes it an isomorphism. Degree zero is the residue-field identification. The converse degree-zero/one identification gives the same minimality equality. This is the correct precise match with Deligne's scan061 proposition.

## B1-2: known finite-term Artin–Rees comparison

The supplied lemma and its proof are valid, but the result is already exactly contained in Stacks0EGU. For a fixed homological degree p, use the three-term complex L_(p+1)→L_p→L_(p−1); the source requires those terms finite over the Noetherian ring, not a globally bounded complex. The correct paper treatment is an exact known-source citation and a short explanation of this three-term application, without reproducing an established general proof or attributing the lemma as new.

The literal final-proof substitution error in0EGU was already identified and assigned to root. Its final part(6) needs the class of fz in H, not fy, since z is the genuine cycle. The asserted theorem and the pro-isomorphism in parts(1)–(2) are unaffected. This audit does not duplicate that finding as a new correction.

## B1-3: pro-Tor comparison

The complete supplied proof passes. When B is complete, choose the known Cohen factorization A→C→B. A finite free C-resolution of the finite C-module M is also an A-flat resolution. Each term of F⊗_A N is finite over C because N is finite over A. Its homology is Tor over A, and quotienting by (aC)^r gives exactly F⊗_A(N/a^rN). Applying0EGU in each fixed degree gives the canonical pro-comparison, with no finite projective-dimension or bounded-resolution hypothesis.

For arbitrary B, completing at its maximal ideal is faithfully flat. An A-free resolution of N identifies the source and target Tor groups and their comparison maps after tensoring with Bhat. Flatness identifies the levelwise kernels and cokernels after this tensor product. For each chosen target index, the completed argument supplies a later transition index with zero kernel/cokernel map; faithful flatness makes that same map zero before completion. Thus both original systems are pro-zero. The argument descends actual zero maps and does not interchange tensor product with an inverse limit. Isomorphic pro-objects have isomorphic limits, giving the asserted completion identity.

The ideal a is arbitrary, as the underlined archival text explicitly says; it must not be replaced silently by the maximal ideal. The module M is required finite over B, not over A. Tor groups in question are B-modules. The comparison is canonical and B-linear; the factorization through C is only used to prove it.

## B2-1: finite regular-sequence lifts

The complete supplied nilpotent-filtration proof passes. Its associated graded Koszul complex is the tensor product of gr_m(A) with the residual Koszul complex. The finite length of the filtration, rather than finite rank of the terms, permits successive lifting. A lifted basis of the residue quotient gives a free A-module, including for an infinite basis because each individual correction uses finitely many terms.

For the paper, root proposes a shorter route through established finite-variable criteria. That route has the correct scope: a finite family of lifted polynomials has finite total variable support; the residual regular sequence descends to that finite polynomial subring by faithful flatness. At primes containing all relations, apply the Noetherian local regular-sequence lifting criterion. At other primes at least one Koszul generator is a unit, so the complex is contractible. Global flatness and Koszul vanishing follow, and adjoining all remaining variables is a free extension. Exact cited units are being opened next; this paragraph records the checked reduction, not a completed source-opening claim for those units.

## B2-2: arbitrary algebraic extensions and arbitrary lifts

The transfinite presentation passes at full cardinality. A well-ordered set of field generators gives intermediate fields K_<alpha, because any element belongs to a finite algebraic subextension. A monic minimal polynomial for the next generator has finitely many coefficients, each represented by a polynomial in finitely many earlier generators. Successor stages use that minimal polynomial; limit stages use the directed union.

Every finite increasing family of residual relations is regular in the full polynomial algebra. Earlier chosen relations involve no variable of a later chosen main index, so the next relation stays monic in an independent polynomial variable over the preceding quotient. A monic polynomial is a nonzerodivisor over any coefficient ring. The quotient remains nonzero because evaluation maps it to K.

Crucially, the lifted relations need not remain triangular: they may introduce arbitrary later variables with coefficients in m. Any finite family still has finite support, and its reduction is the regular sequence just checked. The finite-family lifting result therefore applies. The quotient by all lifted relations is the filtered colimit of these flat finite-family quotients, hence flat. A flat module over an Artinian local ring is free without a finite-generation hypothesis. No finite p-basis, bounded inseparability exponent, separability, or cardinality restriction is needed.

## Archival scope and credit

The letter is dated Brussels,17October1966 and addressed to Grothendieck. Scan061 contains both the pro-Tor assertion and the complete-target factorization proposition. Scan062 outlines reductions through transcendental, separable, and purely inseparable residue-field extensions; the preceding proof is evidence for the intended finite-variable lifting mechanism. The first part of scan063 explicitly asks for a presentation of every algebraic field extension whose arbitrary Artinian lifts remain flat. The remainder of scan063 begins a different regular-sequence/Ext equivalence family and is not automatically covered by the present B1/B2 paper.

The historical assertions and questions are Deligne's; modern minimal Cohen factorization is credited to Avramov–Foxby–Herzog through the opened NSW source. The Artin–Rees mechanism is known and exactly cited. No priority claim is made for the transfinite presentation or the two deductions.


## Exact lifting inputs now opened

The complete supplied statements and proofs have now been opened for00ON (local dimension formula under going down, in particular flatness),00MC (faithful flatness of Noetherian local completion),00MG (regular-sequence lifting for flat local maps of Noetherian local rings),051G (flat/projective/free equivalence for every module over a local ring with nilpotent maximal ideal),051H (lifting arbitrary bases across a nilpotent ideal under Tor1-vanishing),062F (regular implies Koszul-regular),062H (flat base change for Koszul-regularity),0663 (Koszul multiplication by each generator is null-homotopic), and05UT (filtered colimits of flat modules are flat).

The complete French statement and proof of EGA0_IV15.1.16 were read in source/latex_sources/EGA_FR/source/ega4/ega0-15-fr.tex501–547. Its hypotheses are Noetherian local A and B, a local homomorphism, a finite B-module M, and generators in B's maximal ideal. Condition(c) is flatness over A plus residual regularity, and it implies regularity of the lifted sequence and flatness of every successive quotient. The proof expressly observes that the(c)⇒(a) implication does not require the generators to lie in the maximal ideal. The source's scan063 citation(c)⇒(b) is correct.

For the finite-variable reduction, all primes of the finite polynomial ring contain m because m is nilpotent. Thus localization at a prime containing the relations gives the required local map from A and allows00MG to apply. At primes outside the common zero locus, a generator is a unit;0663 then makes the entire Koszul complex contractible. The localized quotient is zero there and hence flat. Localization detects flatness and vanishing, and adjoining the remaining variables preserves both. The resulting A-flat module is free by051G, with no finite-generation claim. This fully verifies the shorter proposed proof without re-proving its known lifting criteria.

One precision edit was sent to root: the transfinite induction should explicitly identify k[T_beta:beta<alpha]/(P_beta:beta<alpha) with K_<alpha. Quotienting the full lambda-variable polynomial ring by only earlier relations would retain future variables. The submitted proof clearly intends the truncated ring, and the current draft makes it explicit.

## Original letter images viewed

All four original images cote23_scan-060.png through cote23_scan-063.png were actually viewed from research_cache/paper09. Their PDF pages60–63 bear printed archive page numbers59–62; the letter labels its later leaves2,3,4. The date17October1966, the arbitrary-ideal clause on scan061, the inserted regular-closed-fibre wording replacing the crossed-out power-series assertion, and the full algebraic-extension question on scan063 agree with the transcription. No stronger reading of uncertain marginal annotations is used.

The underlying official PDF hash was independently checked:4e34450a12349194215f837a7d683c4fc45255ebd60a69ffa09dd5ff12420a6c. This is an opening of the four relevant images, not a claim to have read all99pages of the PDF.

## Additional pro-category source

Stacks05PX was opened in full, but it only defines the pro-category and its morphisms. It does not itself state the kernel/cokernel isomorphism criterion used in the descent argument. A focused primary-source search found Cortiñas–Haesemeyer–Weibel, *Infinitesimal cohomology and the Chern character to negative cyclic homology*, §2, opening paragraphs. The author PDF at Rutgers, revised23July2008, p.8, has been opened at the exact full unit. It states that pro-objects in an abelian category, including the full subcategory of countable towers, form an abelian category; a strict morphism of towers is an isomorphism exactly when its levelwise kernel and cokernel towers are pro-zero. This applies to B-modules, with no finite-generation or countability-of-module restriction.

Publication metadata has been verified against the publisher and Rutgers institutional record: Mathematische Annalen344(4),891–922(2009), DOI10.1007/s00208-009-0333-9. The exact original arXiv version is math/0703133v2,27July2008. Both the original TeX and the institutional final published PDF have now been retrieved; exact-unit comparison in those versions follows below. No source text is copied into this deliverable.


### Original TeX and final published version comparison

The original arXiv:math/0703133v2 TeX was retrieved directly and the complete §2 opening unit read at research_cache/paper09/CortinasHaesemeyerWeibel_math0703133v2_source/main.tex526–553. Its strict-morphism criterion agrees with the author PDF and with the final published text on printed page897, §2, immediately before Lemma2.1. The latter unit was read in the institutional final PDF and its extracted text. This closes the source gate for using the criterion without repeating its general proof.

Exact receipts: source archive SHA256eea4fa6620cc8b9c79c58eaa92b4379c61bf11b72390399832404887cc4deaa4; final published PDF SHA256346fda3d4f3602fc6a0c5d3ce297bde7984ee64b833729d3a4ce7ed0009dbc23. Retrieval URLs and timestamps are in research_cache/paper09/CHW_final_primary_receipts.json.

Cortiñas, G., Haesemeyer, C., & Weibel, C. A. (2009). Infinitesimal cohomology and the Chern character to negative cyclic homology. *Mathematische Annalen,344*(4),891–922. https://doi.org/10.1007/s00208-009-0333-9 . Exact mathematical locator:§2,p.897, opening paragraphs. The paragraph credits Artin–Mazur,A.4.5 for the abelian-category background; that underlying book passage has not been opened in this audit and is not cited as a personally verified dependency.

## Source/proof audit completion status

The B1/B2 source/proof audit is complete, with no unresolved mathematical gate. The shorter credited proof routes have been checked against their exact primary statements. The manuscript's full expert and newcomer readings remain separate forthcoming events; no such full-reading claim is included in this source audit. The independent worker's preserved reconstruction has not been inspected.

## Direct vanishing requested at the end of scan065

At root's request, the full transcription source/his_text/23/23_scan065.tex was opened. Its last paragraph asks for a direct proof of the pro-zero positive Tor system in the special case N=A, M=B. This opening is of the transcription; the original image065 has not yet been viewed by this agent. The earlier archival image attestation remains restricted to060–063.

The exact pinned known source is Stacks Tag0921, more-algebra.tex27171–27218, with the complete setup Tag0BKC at26304–26326. Both the full setup and the complete proof of0921 were read. For a Noetherian ring R and a finite sequence x,0921 identifies the Koszul complexes on the componentwise powers x_i^r with the quotients R/(x_i^r) as pro-objects of D(R). Its proof explicitly establishes eventual zero transition maps on every positive Koszul homology module by Artin–Rees. Thus the underlying weak proregularity input is already known and should be cited, rather than presented as a new lemma with its known proof.

The coefficient version for any finite R-module M is an immediate application, including all transition maps: the idealization R⊕M is a Noetherian ring, and the Koszul complex on (x_i^r,0) is the direct sum of the R-valued and M-valued Koszul complexes. Applying0921 to R⊕M and taking the M summand shows that the positive homology of K_R(x_i^r;M) is pro-zero. This short deduction does not require M to be flat over R.

Here is a checked direct answer to the requested vanishing, without a Cohen factorization. Let A→B be any homomorphism of Noetherian rings, let M be finite over B, and write a=(x_1,...,x_d) in A. Put J_r=(x_1^r,...,x_d^r). Apply0921 over A and then the derived tensor functor M⊗_A^L−. The resulting pro-isomorphism identifies the derived systems {M⊗_A K_A(x_i^r)} and {M⊗_A^L A/J_r}. The first is the M-valued Koszul system over B, whose positive homology is pro-zero by the preceding idealization application over B. Hence {Tor_p^A(A/J_r,M)} is pro-zero for p>0. The inclusions a^{d(r−1)+1}⊆J_r⊆a^r make the J_r and a^r filtrations cofinal and yield {Tor_p^A(A/a^r,M)}=0. If d=0, the assertion is immediate because A/a^r=A. This proves the requested special case while imposing no locality or A-finiteness on M. The tensor argument can be taken in D(A); the homology maps are the canonical B-linear transition maps, so their vanishing is also vanishing as B-module maps.

For comparison, the complete statement and proof of Stacks0911, more-algebra.tex6449–6474, were also read. It gives uniform-shift pro-Tor vanishing when M is finite over the same Noetherian ring R and attributes this to Quillen's Lemma9.9. It is not by itself the exact result when M is finite only over a second ring B. Local Cohomology Remark0GA5 was opened through its comparison of the four derived pro-systems and its discussion of the uniform-shift distinction; its full later proof was not needed as a dependency. The direct argument above relies only on the fully opened0921 input, the finite idealization, and cofinality. No claim of source-free reconstruction is made: this is an after-exposure source-guided deduction, and the independent worker's proof remains unread.

### Adopted two-source route and original image065

The final candidate instead uses a simpler two-source application: apply0921 over A and over B, then tensor with M. The resulting ordinary Koszul complexes are canonically identical. Thus the A-relative Tor system with J_r is pro-isomorphic to the B-relative Tor system with J_rB. Cofinality with (aB)^r and0911 over B give the vanishing. This route was separately checked and passes without any flatness of B over A. The published known proofs are not repeated.

The original scan065 was subsequently rendered from the official PDF and actually viewed in research_cache/paper09/cote23_scan-065_ega_audit.png. Its final paragraph, with N=A and M=B and positive pro-Tor vanishing, agrees with the transcription. This expands the image-opening scope to060–063 and065; the rest of the99-page PDF remains unread by this agent. The complete final-candidate expert and newcomer readings are now separately preserved in VOL_III_D_SCHEMES_PAPER09_TWO_PASS_REVIEW.md.

# Paper X — source identity, credit and coverage audit

**Status:** source and draft coverage assessment; no central integration and no publication gate asserted by this record.

**Reviewer:** GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed by the runtime; worker `/root/sa23_audit`. Date: 29 November 2026.

The complete 442-line `source/returns/RESEARCH_SA23/RESEARCH_SA23/sections/algebra_C.tex` was read, including every statement, proof, remark, and the extra statements inside C9's proof. Its SHA-256 is `5408b9fd5bd738147379bf3f299435385a16c5e71f533d6e51bf48695d3f0ec5`. The complete Paper X draft was then read for mathematical scope and identity coverage. The stage receipt records the exact draft hash; this is not a claim to have read a later final version. No fresh statement-only reconstruction was opened.

## Main determination

All C1–C10 mathematical and documentary clauses are represented in the current eleven numbered environments and their surrounding prose. Four existing claims admit a whole mathematical equality comparison with a single current unit: C3, C4, C5, and C7. Other source identities are either proper clauses of a larger unit, joint coverage by several units, or documentary statements. No new priority is claimed for the positive criteria or for the negative permutation phenomenon.

C5, C6, and C10 were previously placed by the ledger extractor at CSV rows rather than their actual mathematical text. The comparison table supplies the exact TeX environments and retains the original extraction locations in its explanation. It does not alter the inherited ledger or manufacture a new historical check.

## Exact primary comparisons actually performed

### Quillen

The MIT scan `research_cache/paper10/Quillen1968_MIT.pdf` was visually read at PDF pages 51–52 and 55–57: printed pages 8.1–8.2 and 8.5–8.7. Definition 8.4 and the complete statement and proof of Proposition 8.13 were read. No claim to have read the entire book or all surrounding proofs is made.

Definition 8.4 calls an ideal quasi-regular when its conormal is flat and the canonical exterior-to-self-Tor map is an isomorphism; “regular” replaces flat by projective. Proposition 8.13 assumes the ambient ring Noetherian and equates these with projective conormal plus symmetric associated-graded isomorphism, and local generation by a regular sequence at every maximal ideal containing the given ideal. Localization supplies the all-primes formulation. In addition, projective conormal and surjectivity of the degree-two exterior map already suffice. The proof uses the five-term sequence for the Koszul homology spectral sequence and Nakayama. Its associated-graded comparison cites EGA 0_IV 15.1.11.

Thus the global core of C7/current Theorem A is known with an exact primary locator. The local Ext clause is an additional short deduction from the separately opened grade comparison and Koszul self-duality. It is not falsely described as a new conormal criterion. Quillen's definition must not be silently identified with the EGA associated-graded definition outside the stated equivalence hypotheses.

### Asgharzadeh–Tousi

In `research_cache/paper10/AsgharzadehTousi0809.1228_source/main.tex`, the definitions of Koszul and Ext grade, the complete Proposition 2.3 and proof, and the following Example 2.4 were read. The article's Proposition 2.3(iii) identifies Ext grade and Koszul grade for finitely generated ideals, without Noetherian, coherence, module-finiteness or minimal-generator assumptions. For a sequence of length r, self-duality identifies Koszul cohomology below r with positive Koszul homology, which gives the exact arbitrary-module implication in C8/current Theorem B. The quasi-regular conclusion is separately supplied by Stacks 062I; ordinary regularity requires the finite nonzero module, Noetherian local, proper-ideal hypotheses of 09CC.

The opened TeX has a notation slip in Proposition 2.3(iii): the hypothesis names the finitely generated ideal a, while the equality uses b. Definitions and the following example identify the intended same ideal. This is recorded as a source-text slip, not adopted as a theorem about a different arbitrary ideal. The proof credits Strooker, Proposition 6.1.6. That original book passage was not opened by this worker and is not described as directly verified. Root's separate receipt verifies the arXiv v2 PDF numbering and journal metadata; this worker's actual mathematical reading was the cached TeX.

### Berthelot, SGA 6 VII

The complete attached French text of 1.1–1.7 was read at `source/latex_sources/SGA6_FR/current/main.tex:10504–10676`. Original printed pages 416–424 were also individually viewed from the downloaded primary scan (physical PDF pages 423–431). This includes Definition 1.1, Lemma 1.2 and its proof, Proposition 1.3 and its proof, definitions and generator statements 1.4–1.4.3, Proposition 1.5 and proof, the conormal sequence 1.6, and all three clauses and the full proof of Proposition 1.7.

The chapter is by Pierre Berthelot and is entitled *Immersions régulières et calcul du K° d'un schéma éclaté*. Its “regular immersion” is the Koszul convention, explicitly replacing the non-Noetherian EGA definition. Its two unrestricted transitivity statements are composition and the split-conormal converse that recovers the inner immersion. The converse that recovers the outer immersion retains a Noetherian ambient hypothesis. C5/current Theorem C is therefore a counterexample to removing that hypothesis, not to the correctly printed theorem.

Original p.423 has A_0 rather than B_0 in the third Tor expression in the prose immediately above (1.7.2); the third displayed equivalence correctly uses B_0. This source slip was communicated to root, who records it separately from Stacks errata. No duplicate central erratum is created by this audit.

### EGA and the archive

The entire EGA 0_IV 15.1.19 statement and proof were read in `source/latex_sources/EGA_FR/source/ega4/ega0-15-fr.tex:614–650`. It assumes ordinary regularity on the associated graded module and separatedness of all the relevant successive quotient filtrations. It also gives the associated-graded quotient isomorphism. C9 refutes the proposed blanket weakening to Koszul regularity; it does not refute this printed ordinary-regular theorem. The present complete filtered result proves a sufficient positive-homology lifting repair and does not assert necessity of completeness or a new proof of every conclusion of the EGA proposition.

EGA IV 19.1.8 was read in the attached aligned edition and visually in the original printed p.189, cached as `research_cache/paper10/EGAIV4_printed189.png`. It explicitly specifies positive Koszul homology and refers to Grothendieck's 1966 seminar.

All transcriptions of cote23 scans050–054 and063–065 were read. Original images of scans053–054 were individually viewed. They have no visible signature or date, and scan053 has no recoverable inequality sign before the displayed zero. First-person seminar/editorial language is evidence for an attribution, not documentary certainty. The dated Deligne letter is a distinct source. The degree-zero algebraic calculation cannot restore missing ink.

## Targeted mathematical scrutiny of the distinctive clauses

The following checks are after source exposure, not blind reproofs.

- **C5/current Theorem C.** The D-module structure on k(x) is defined because a denominator outside (x,y) remains a nonzero polynomial after y=0. Units of D⋉k(x) are exactly those with unit D-component. The x-action is injective on D and bijective on k(x), so quotienting by x kills the square-zero summand and leaves k[y]_(y); y is regular there. Conversely y kills the entire nonzero square-zero module. The computed ideals I=yD⊕0, IJ=y(x,y)D⊕0, J=(x,y)D⊕V and J²=(x,y)²D⊕V give the stated split k→k²→k conormal sequence. The nonfaithful nonzero conormal I/I² over the local ring R/I rules out every Koszul-regular generating family, not merely the chosen element y. This ideal-level bridge is needed for the immersion conclusion.
- **C6 finite-prefix criterion.** The cone long exact sequence makes multiplication by the last generator surjective on each positive prefix homology module. Finiteness and membership in the maximal ideal allow Nakayama; degree one then gives injectivity on H0 of the prefix. Induction applies because finiteness was assumed for every prefix. The final quotient is nonzero since all generators lie in the maximal ideal of a nonzero local ring. It is a ring statement; an arbitrary-module version would additionally need a nonzero final quotient to conclude ordinary regularity.
- **C6 global example.** In k[x,y]×k[x,y], multiplication by (x,1) is injective, its quotient is k[y], and (y,0) acts as y there; the final quotient is k. In reverse order (0,1) is annihilated. This is independent of the non-Noetherian local example and prevents a global Noetherian overstatement.
- **C9 original example.** On each graded piece of k[t] for its t-adic filtration, (0,1−t) acts as (0,1), so the Koszul complex contracts. On k[t] the first homology is k[t]/(1−t)=k. Both required successive filtrations are separated; the ideal is proper.
- **C9 finite-module strengthening.** For N=k[t] and M=N⊕k[s,t], the degree-zero graded piece is k⊕k[s,t] and every positive graded piece is k. The k summands contract, while (s,1−t) is ordinary regular on the polynomial-ring summand and gives graded H0=k. On M, H1=k comes from N. The quotient filtration on M/sM=N⊕N is separated. Its completion is k[[t]]⊕k[s,t], larger than M; finiteness over a Noetherian ring does not make this non-adic filtration complete.
- **Complete filtered repair.** Finite Koszul terms are finite direct sums of M and remain complete and separated. The R-linear differential preserves every filtration level. Every positive graded cycle can be killed modulo the next filtration step, producing compatible partial boundary corrections. Completeness realizes the limit, and separation kills the residual cycle. The top degree, empty sequence and zero module cause no exception. No closure-of-image assumption or adic hypothesis is silently used.

## Identity and exclusion decisions

The machine-readable `paper10_identity_map.tsv` contains complete available source statements and proofs, exact original ledger locators, aliases, source questions, and clause-by-clause comparisons. `paper10_Stacks_comparisons.tsv` contains fifteen complete Stacks unit statements with exact pinned source locations. The four broad tags 062D,0638,061M,067M are valid sections, not obsolete or erroneous units.

The twenty preserved identities include C1–C10, ega049/058, MP041/043, SA23-1305/1307, D11-10017, both archived forecast identities, and the SGA6 bibliographic record. C2, C6, C8 and C9 are not equated wholesale to a single unequal statement. C1 and C10 also have documentary content. SA23-1307 remains a compound item with a Paper II filtered-comparison clause and a Paper X regular-criterion clause.

The neighboring Nagata prime-avoidance assertion, target-adic formal-projectivity assertion, later errata container, and Zariski Main packet remain separate. MP114's local-basis question is a relevant application, but finite module plus locality alone does not imply ordinary-basis independence: the present idealization has M=R finite. One needs the actual Noetherian local hypotheses, or the Koszul interpretation. The Grassmannian, generic-section, relative complete-intersection, quadratic/higher-degree tangent-cone, Hilbert-rank and abstract completion/descent containers are not settled by a matching subclause. Their full available formulations were read and retained in the exclusions table.

## Verification boundaries

Historical intake reports and their event tables remain historical, with their stated source-opening limitations. In particular the 2026-11-22 full-intake report says it did not reopen the cited primary literature and ran no scripts. This audit does not convert those events into current checks. It also does not claim a numerical experiment, proof assistant, human review, or different-model review. The positive cited results are assessed at the explicitly opened scope. Final unit extraction, compilation, standalone reading and central integration must use the parent's eventual final source hash and publication gate.

## Later source substitution: complete convergence

After the earlier full-draft reading recorded above, root announced replacement of the long successive-correction proof of D(ii) by a short application of Weibel (1994), Complete Convergence Theorem 5.5.10(2), printed pp.139–140. This worker then read that complete theorem and proof in `research_cache/paper10/Weibel_spectral_sequences.txt` and visually on `Weibel-20.png` and `Weibel-21.png`. Definitions 5.2.10–5.2.11 of regularity/convergence and the boundedness conventions were read in the extracted text. The prior direct proof assessment remains an actual earlier-version check, not a claim that the final paper still contains that proof.

The application is exact. For the homological Koszul complex C, set G_pC=F_{−p}C for p≤0 and G_pC=C for p≥0. The filtration is increasing, exhaustive and complete. Its E1 page is the homology of the graded Koszul complex, is zero for p>0, and is supported in total homological degree zero. Consequently it is bounded above and regular (all differentials vanish from E1). Weibel's theorem gives convergence with a separated exhaustive homology filtration; in positive total degrees all associated graded pieces vanish, hence the homology vanishes. D(ii) is therefore an explicitly credited known specialization. This changes the treatment and credit, not the statement or any identity relation. No claim to have independently reproved all the cited convergence machinery is made.


## Final integration boundary

The source/draft readings above retain their original scope. The final paper source was subsequently read completely at SHA2567a1f841f3478c62eeb347ca397e4fc2c1406aa4553777c17745eaa04b693618c, and all eleven standalone statements/proofs were read and built. Current completion and exact check accounting are in VOL_III_D_SCHEMES_paper10_units_and_identity_review.md and VOL_III_D_SCHEMES_paper10_integration_validation.json. The parent publication gate and ten final page inspections remain the parent’s events.

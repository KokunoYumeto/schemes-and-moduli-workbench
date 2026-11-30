# Paper XI: complete expert and newcomer readings

## Auditor and boundaries

Date: 2026-11-29. Auditor: GPT-6 Astra (OpenAI), ChatGPT Pro mode, agent `ega_audit`; effort setting not exposed. The initial two passes and the additional reviews of the expanded scope are preserved separately below. They are source-aware reviews, not blind reconstructions, human verification, or proof-assistant verification. The separate `flatness_blind` worker's full reconstruction file has not been opened; later exposure to a printed auxiliary proof is logged below.

The source and proof comparisons, original archive inspections, literature-access limitations, and exact primary-source locators are in `VOL_III_D_SCHEMES_PAPER11_SOURCE_SCOPE.md`. Only actual reading events are recorded below. The parent owns the final build and final page-image inspection; no such inspection is attributed to this auditor.

## Preliminary mathematical reading

The full initial 666-line TeX draft was read before the bibliography was assembled. Its SHA-256 was `76705e3d6109df4b34069a830f3f414ef10ca04873de12f1977bf8d6a41b2ba5`. Every mathematical argument passed. Two suggestions were sent: replace the ambiguous phrase “finite-free resolution” with “resolution with finite free terms,” and explicitly include the degree-one kernel refinement from the margin of scan 096. The parent made both changes. This preliminary pass is not counted as the complete bibliography-ready expert reading below.

## Pass 1: complete expert reading

The complete bibliography-ready manuscript was read from its preamble and title through the closing disclosure and bibliography command: **all 687 TeX lines**, together with **all 56 bibliography-source lines and the entire generated `.bbl`**. The source hashes were checked before and after the pass and were unchanged:

- TeX: `bcf319ea4be1d25a9ff7e4a03969b1244721dec8582f6d61710a21166ace3846`.
- Bibliography: `9d391db7a5dc50785e882f258c34cdd320d82140541279954cc7cd4ff220cafd`.
- Built PDF available at completion of this pass: `8fb3e233d8ffe3165e56e1637dec49678eee3d13931ef19c37ad7f5e46eb24fa`.

### Mathematical outcome

**Pass. No mathematical gap was found.** All three main theorems and all seven supporting numbered units were checked at their printed scope.

| Printed unit | Expert check |
|---|---|
| Theorem A | Base change and direct-summand arguments are valid over arbitrary K. Tensor products of arbitrary projectives are projective. Finite sums in each degree justify all componentwise statements. C-flatness over B forces I/I²=0; nonnegative grading forces I=0; distinct tensor bidegrees then force A_+=0. This last argument does not require augmentation compatibility or finite components. |
| Dual-number example | All good-decomposition hypotheses, finite free components, and nonflatness are explicitly verified. The conormal tensor map has nonzero source and zero image. |
| Theorem B | The kernel induction decreases total degree. Augmentation makes the relevant projection exact. The section-change operator lowers C-degree and is nilpotent on each total-degree component, including infinitely generated components. The Hilbert test uses an existing surjection of finite projectives, splits it, and annihilates its finite kernel by fibre ranks or local Nakayama. |
| Degree-one kernel corollary | Correct without an extra augmentation hypothesis. Generation by A₁ identifies the extended positive ideal with ψ(A₁)B; degree one recovers ψ(A₁). The converse is the stated ideal generation. Neither direction imports Theorem B's extra assumption. |
| Missing-augmentation kernel example | Multiplication A⊗A→A is surjective, while the two claimed kernels are 0 and (e), respectively. |
| Polynomial section-dependence example | Both maps C→B are algebra sections. The first comparison is the polynomial isomorphism; the second has image K[x] and nonzero kernel containing X−T. Every graded piece remains finite free. |
| Splitting-only Hilbert example | The only positive component is B₁, so the numerical inequality fails while the section exists. |
| Hilbert-equality example | The maps kill e and respect the augmentation condition; numerical equality holds but the comparison has image K and nonzero kernel. |
| Vector-space pro-zero lemma | The arbitrary target V_r and identity class produce one zero transition on all of V_r. The proof does not assume finite-dimensional vector spaces or confuse pro-zero with zero inverse limit. |
| Theorem C | Exact EGA open-ideal definition; quotient-topology reduction to all Artinian A/m^s; exact 0523 flatness reduction; arbitrary coefficient modules; finite Loewy filtration; natural Ext–Tor identification; uniform pro-zero test; 0EGU over B with ideal n; finite-B Nakayama; and 00MK all apply with the stated hypotheses. No completeness, source-finiteness, or regular-fibre condition was introduced. |

The target/source topology distinction is maintained throughout the theorem, overview, proof, and source-scope section. The change from finite free terms over A to finite B-module terms after tensoring with M is stated correctly. The known EGA/Stacks ingredients are cited rather than reproved. The references to Papers VII and IX identify the continuous-Ext criterion and the source-ideal pro-Tor context without falsely identifying Paper IX with the target-adic statement.

### Credit and source outcome

**Pass for the actual claims made.** The manuscript attributes the graded questions to Grothendieck and the formal-projectivity theorem and proof outline to Deligne. It preserves the uncertainty caused by archive deletions instead of inventing a final authorial intention. The added polynomial section example is not misidentified as an original archival example. The recent OpenAI paragraph remains limited to the previously opened coefficient-field and base-change context, with no use of the paper's main Lex-Plus-Powers theorem.

The Suzuki 1966/1968 source-access gate is unresolved in the audit record. Neither unread work is cited as an opened mathematical dependency, and the manuscript makes no priority claim. This is not a verified assertion of nonoverlap with Suzuki.

The bibliography's EGA and Stacks verification fields were corrected to the actual Paper XI units before this complete pass; the Paper IX field now says source-ideal comparison. The current disclosure accurately says same-model proof review and does not yet claim completion of the separate worker's reconstruction.

### Concrete fix sent

The generated bibliography lowercases proper names and a mathematical acronym in the two internal-paper titles. Protect `{Tor}` and `{Deligne}` in the Paper IX title, and `{Noetherian}` and `{Grothendieck}` in the Paper VII title. This is a bibliography presentation correction, with no mathematical or credit-scope change. Final targeted confirmation remains to be recorded after this edit and the eventual final disclosure.

## Pass 2: newcomer reading

After preserving the expert pass, a separate complete reading was made of **all nine pages of the rendered PDF's extracted text**, from the title and abstract through every proof, the source-scope section, closing disclosure, and all seven bibliography entries. PDF SHA-256: `8fb3e233d8ffe3165e56e1637dec49678eee3d13931ef19c37ad7f5e46eb24fa`. This is the same mathematical version as the expert pass. The complete extraction was returned without truncation and was read in full. This pass is an assessment from the perspective of a graduate reader approaching the exposition, not a claim that the model forgot its earlier source exposure.

**Outcome: pass, with three small optional wording improvements.**

The opening identifies the two source families and gives the common algebraic conventions before the main assertions. The module-versus-algebra status of the section is explicit. The augmentation condition is introduced before it is used and is correctly absent from Theorem A. The numerical conditions in Theorem B visibly include surjectivity and finite projectivity. The examples each state all maps and explain exactly which hypothesis fails, so the reader need not infer maps from a ring presentation.

The local argument is sufficiently self-contained for a reader familiar with Ext, Tor, and standard local flatness. It defines formal projectivity before Theorem C and pro-zero before its use. The finite filtration argument expressly allows arbitrarily large modules. The Ext–Tor identification explains its naturality, and the identity-class test explains uniformity. The last part displays the actual finite-B-term complex, identifies its homology, names both the ring and ideal in Artin–Rees, and uses the exact finiteness required by Nakayama. The source- and target-adic topologies are distinguished in the introduction, proof, and archival summary.

The source-scope section states which literal readings fail and which additional conditions repair them. Its account of the marginal corrections is cautious. The closing explicitly leaves the neighboring 19.4.6–19.4.7 proposals outside scope, without pretending that the present theorem settles them.

The following optional edits were sent to the parent:

1. In Example 4.2, replace the bare “part (i)” by “Theorem B(i),” since Corollary 4.1 now intervenes.
2. Immediately after the displayed pro-isomorphism (8), state that its two systems are pro-zero simultaneously. This makes the transition from the cited comparison to the quotient argument explicit.
3. Replace “the smallest example” after Theorem A by “an example,” because no size ordering or minimality assertion is developed in the paper.

The previously identified bibliography capitalization issue is visible in the rendered text and remains a presentation correction. No mathematical, historical-credit, or reader-comprehension blocker remains. The auditor did not inspect manuscript page images in this pass and does not claim the parent's visual work.

## Final targeted confirmation

The parent's revised candidate received a targeted reading of every changed mathematical, explanatory, credit, and disclosure passage, together with the entire revised bibliography. The hashes were checked again after that reading:

- TeX: `bc8687e8057d8c163ae30c662fbe925c5bc69da8a650bb397876dbddda604f29`.
- Bibliography: `7879153fc678bde871559decb19658e80106832c56a319c1530685f98c4ebfc5`.

**Pass.** The introductory qualifier now says “an example”; Example 4.2 explicitly names Theorem B(i); the pro-isomorphism paragraph explicitly transfers pro-zero in both directions; and the EGA special-case wording accurately says that regularity is deduced there from formal smoothness. Theorem C's added `samepage` wrapper is a formatting change. The internal-paper bibliography titles protect the proper names and Tor capitalization.

The added credit to Stacks 0GMT was checked against its full statement and proof in `more-algebra.tex` 14753–14766. Its cited general adjunction input, Stacks 0FND, was read with the preceding categorical setup and the full statement and proof in `derived.tex` 9479–9568. For A→k and the k-module N, the derived adjunction gives the displayed Ext–Tor formula after taking degree one and using exactness of Hom over a field. The short free-resolution verification is an exact specialization of this known input and is correctly credited. Neither finite dimension of N nor a bounded resolution is assumed. The updated Stacks bibliography verification field includes 0GMT.

The abstract and closing continue to report same-model proof review and independently implemented finite calculations, without claiming that the separate statement-only reconstruction has finished. The separate worker's proof remains unopened by this auditor. The parent will inspect that actual record and the final PDF independently. No final PDF-image inspection or final publication gate is claimed here.

The two full readings above remain preserved at their actual earlier hashes. All requested targeted changes pass at the two current hashes, with no outstanding mathematical, source-credit, or reader issue identified by this audit. The Suzuki exact-source gate remains explicitly unresolved in the separate source record and has not been converted into a nonoverlap or priority claim.

## Expanded scope: separate complete expert reading

Publication was subsequently held for the additional scan 099 polynomial material and the stronger strict-projectivity conclusion. The initial readings above are not represented as covering those later additions.

Before opening any new proof of the auxiliary cofinal-free-quotient statement, the auditor preserved a distinct statement-only argument at 21:44:52 UTC, SHA-256 `c68d1d14dee647dd15611e6317e6a0978b707cc3b4ea6865b3143688e6669660`. Its dependency on the already checked formal Theorem C, and the auditor's own earlier unverified idea, are explicitly disclosed. The immutable proof and its receipt remain unchanged. Only after that preservation, the printed finite-flag proof in the expanded manuscript was opened. This later exposure does not retroactively become part of the preserved argument. The separate worker's full reconstruction file remains unopened by this auditor.

The entire expanded **892-line TeX**, all **56 bibliography-source lines**, and the complete generated bibliography were then read in a new expert pass. This covers all fourteen numbered units, every source-scope and credit paragraph, and the changed methodology disclosure.

- Full-read TeX SHA-256: `9f241d6195685ee9d638e6eed4c2b7667234a3011ba29e69326485468f6f7a52`.
- Bibliography SHA-256: `19c0a29e3f17c05822aa2c0084f2ade33d6390434bb7981adf01b4719722d787`.

**Mathematical outcome: pass for all fourteen units.** The ten earlier units were reread in full, and the four added units received the following checks:

| Added unit | Exact check |
|---|---|
| Polynomial-extension corollary | Exact positive-degree generator lifts define an algebra section by the polynomial universal property. Augmentation compatibility and Theorem B(ii) turn its comparison into a compatible graded A-algebra isomorphism. The converse returns to the originally chosen linear section by B(ii). The existing polynomial counterexample correctly excludes the unqualified standard-quotient diagram. |
| Indecomposable normalization proposition | Identity on indecomposables gives t_i plus a decomposable term involving only strictly lower-degree variables. Finite induction constructs a two-sided graded inverse over arbitrary K, with no division. The weighted x,y example proves both failure of an unnormalized section and noninjectivity of normalization. Raw lifts do not bijectively parameterize sections. |
| Cofinal-free-quotient lemma | The S-submodule aN is finite even if a is not finitely generated over R. Artin–Rees over S gives the stated uniform inclusion. The r_i decrease and their image spaces form the correctly ordered finite flag. An adapted residue basis can be chosen in arbitrary dimension, and the lifts chosen at the earliest flag level lie at every required later level. Stacks 051F applies to a merely nilpotent local maximal ideal and arbitrary rank. The quotient by the selected basis vectors is free; each correction step contributes one factor of a and loses exactly c target-adic powers. Exactly h steps kill the quotient image, proving openness. G need not be S-stable. The zero-module and h=1 cases cause no exception. |
| Strict-projectivity corollary | Apply the lemma over A/m^q, with q≥r. The inverse image W contains m^qM and lies in n^rM because locality gives m^qM⊂n^rM. Varying q≥r gives jointly cofinal base ideals and open A-submodules, with free A/m^q quotients. This is the exact EGA 19.2.3 condition; compatible bases and completeness are not needed. Strict⇒formal and the earlier formal⇒flat give all three equivalences. |

The printed finite-flag proof is direct and mathematically distinct from the preserved argument through formal projectivity and a minimal free cover. It does not need the preserved argument's descent step proving R Noetherian. Both arguments prove the same auxiliary statement at its full scope.

The added primary units were opened in full: Stacks 00IN (algebra.tex 12186–12218), 051F (24294–24318), and 0G2X (categories.tex 3099–3117). The Artin–Rees and basis-lifting hypotheses match exactly. The vector-space zero-object test is correctly described as a specialization of the pro-object/covariant-functor description, not as a new general pro-category theorem.

### Precision changes checked after this full pass

The parent made four small changes during and after the pass: explicit archival credit for the scan 099 corollary; the phrase “implication from flatness to formal projectivity”; an explicit second use of B(ii) in the polynomial converse; and removal of the misleading suggestion that normalization restores a bijection with raw indecomposable lifts. All four complete changed passages were read and pass.

The resulting TeX hash was `8deb68dae1a6704609851d923236fdccfc9a8f365928d12bc946cae0492a8434`. Reversing **only those four textual edits in memory** reproduced the complete-read `9f241d…` hash exactly. Thus no unexamined mathematical change intervened between that full pass and this targeted version. The bibliography was unchanged at `19c0a29e…`.

The expanded closing accurately reports the parent's completed separate same-model reconstruction and full review of its proofs. The auditor does not claim to have personally read that whole reconstruction file. The parent's reported actual reading supports the disclosure, while the printed proofs have been checked here in full.

### Archival authorship qualification

The parent then asked whether the opening's personal authorship wording was supported. The original scans 096–099 contain no signature or date identifying the working hand. Canonical C078–C082 retain the qualification “Grothendieck or unattributed working hand.” Accordingly, the supported attribution is **unsigned working notes in the Grothendieck archive**, not a documented signature by Grothendieck. The auditor recommended qualifying the abstract, the credit sentence, and the ArchiveGraded bibliography entry accordingly. This does not alter the mathematics or Deligne's separately supported dated-letter attribution. The wording must not imply that placement in the archive proves the working hand.

## Expanded scope: separate complete newcomer reading

After the expanded expert pass and the subsequent precision and authorship changes, the auditor made a separate complete reader-oriented pass of **all eleven pages of the final PDF's extracted text**, from the title and abstract through every statement and proof, the archival-scope discussion, the method disclosure, and all seven references. The final PDF SHA-256 is `4716bd8790d48f4c995692cde2ba0f4efc76120421f85a1802b48f816d7207b0`.

A first whole-document extraction exceeded the available output context and was not counted as read. The actual complete pass was then performed in three untruncated returns, covering pages 1–4, 5–8, and 9–11 respectively. All of those returned texts were read in full. This is a distinct complete pass over the expanded fourteen-unit paper, not a reassignment of the earlier nine-page review. It assesses the exposition for a graduate reader; it does not assert that prior mathematical or source exposure was forgotten.

**Outcome: pass. No mathematical, credit, or reader-comprehension blocker was found.**

The opening now makes the two historical sources legible without assigning an undocumented working hand. The title names Deligne only for his separately supported formal-projectivity criterion. The abstract, graded conventions, and credit paragraph describe the other source as unsigned notes in the Grothendieck archive. The bibliography uses the archive as its institutional author and expressly records that the working hand is unconfirmed. Deligne's dated letter remains separately attributed. The phrase “Grothendieck's cote 23” identifies the archive item and does not override these explicit qualifications.

The graded exposition states the section's linear status before the main theorems, separates augmentation compatibility from the hypotheses of Theorem A, and specifies surjectivity before the numerical test. Each counterexample supplies its maps and identifies the exact failed implication. Corollary 4.1 is visibly independent of an added augmentation assumption. Corollary 4.6 makes the compatible quotient diagram part of its assertion and explicitly returns to the initially chosen linear section in its converse. Proposition 4.7 explains the triangular inverse by positive degrees and shows both why a raw lift need not be a section and why normalization is not an injective parameterization. These qualifications are retained in the final archival-scope section.

The local exposition defines formal projectivity with arbitrary discrete targets before stating the criterion. The overview and proof consistently distinguish source and target topologies. The proof explains the all-powers reduction, the finite filtration of possibly infinite modules, naturality of the field-valued Ext–Tor identification, and the identity-class test that makes pro-vanishing uniform. It displays the finite-B-term complex and names B and its maximal ideal as the Artin–Rees inputs. No bounded free resolution, finite-A hypothesis, or completeness hypothesis is introduced.

The new strict-projectivity argument is readable independently of the preserved alternative reconstruction. The finite flag is ordered correctly, the basis is allowed arbitrary rank, the successive corrections are explicitly counted, and the quotient is free because G is the span of a subset of a free basis. The final corollary distinguishes the suitable open A-submodules from B-submodules and from the usual quotients by powers of the target ideal. Its cofinal-pair argument does not ask for compatible free bases. The closing statement of scope preserves those limits.

The source-aware closing disclosure correctly reports same-model checks and does not suggest human or formal verification. The separate worker's full reconstruction file remains unopened by this auditor; the printed auxiliary argument was read only after the auditor's own alternative was preserved, as recorded above. This pass used PDF text, not page images. The parent owns the separate actual visual inspection of all final pages.

## Expanded scope: final targeted confirmation

At completion on 29 November 2026, the final manuscript and bibliography hashes were checked against the final PDF. The complete revised bibliography was read again, and every changed title, authorship, precision, and disclosure passage was inspected in the TeX as well as in the complete PDF-text pass.

- Final TeX SHA-256: `6674a7152c6293051a9504a621f358ea7c036a4dc51eea75647cb463696481b2`.
- Final bibliography SHA-256: `3ddf5ea5bc1f83c830999d1eb93edc53f1fc542498d86ca6e0b3effe21fbbabd`.
- Final PDF SHA-256: `4716bd8790d48f4c995692cde2ba0f4efc76120421f85a1802b48f816d7207b0`.

**Final result: pass.** The three mathematical/expository precision changes are all present: the contribution is the implication from flatness to *formal* projectivity; the polynomial converse returns to the original linear section via Theorem B(ii); and the raw indecomposable lifts are not claimed to parameterize sections bijectively. The unsigned archival-hand qualification is consistent across the title, abstract, body, and bibliography. The `samepage` wrapper around Corollary 4.6 and the bibliography hyphenation settings are only typesetting changes. The generated final references preserve the protected names and the source-scope notes.

All fourteen printed units have passed the expanded expert review and the distinct complete newcomer pass. The unresolved Suzuki access gate remains a limitation on exact literature comparison, not a proof gap in the printed arguments and not a license to claim novelty or nonoverlap. No further correction is requested by this auditor. The original two passes, expanded expert pass, later targeted confirmations, and statement-only auxiliary reconstruction remain separately identified at their actual versions.

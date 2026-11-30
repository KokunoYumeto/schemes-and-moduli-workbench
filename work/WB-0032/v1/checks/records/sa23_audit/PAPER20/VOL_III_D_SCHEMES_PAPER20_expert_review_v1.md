# Paper XX: sealed V1 whole expert reading

Recorded: 2026-11-30T09:23:16.267040+00:00. Reviewer: GPT-6 Astra (OpenAI); ChatGPT Pro mode; effort not exposed; /root/sa23_audit.

## Exact version and actual scope

The entire 839-line sealed TeX was read, including all statements, all proofs, contextual/source qualifications and the method paragraph, in actual ranges 1–230, 231–440, 441–565, 566–690 and 691–839. The first attempted 441–650 output was truncated without readable text and is not counted; the later complete smaller ranges supply that read. The complete five-entry bibliography was separately read.

- TeX: `checks/records/paper20_root/VOL_III_D_SCHEMES_20_v1/VOL_III_D_SCHEMES_20_quotients_torsors.tex`; SHA256 `d6400c20564481c8eca4fde98d5ee5a6c9ebd3c41bb30790dd4679d7ae8324d7`.
- Bibliography SHA256: `b7af4c7a85379ca56ffe26cb9682db5386c98992e81641d46abc700ab19cffac`.
- This is the source-aware expert pass. A distinct newcomer pass belongs to another reviewer. No PDF visual review, new computation, blind re-proof, or examination of the still-isolated reconstruction is claimed here.

## Outcome

All twelve numbered mathematical statements and their proofs or exact known-source deductions pass at the stated hypotheses. One sentence outside those statements needs a precise relative-affineness correction: V1 lines 93–94 say torsors under an affine group scheme are represented by affine schemes. The correct statement is that they are represented by **schemes affine over their base**. For example the trivial group over P¹ has P¹ as its trivial torsor; P¹ need not be affine as an absolute scheme. Theorem C has affine base and is unaffected. This defect was sent to the parent immediately; its V2 correction is assessed separately below.

No broad claim about all nonflat quotients, no automatic minimal definition field/ring, and no general coarse moduli theorem is proved or inferred. The finite constant-group/étale fundamental-group clause remains a III.C boundary. The fppf convention is retained for arbitrary nonflat affine groups, whose sheaf torsors need not be flat over the base.

## Unit-by-unit checks

### `theorem-homogeneous-flatness`

Statement 107–123; proof or cited deduction 349–365. Checked the free-action forward implication, algebraicity of [Q/H], the reduction-of-structure-group equivalence, and the 06PL converse. The explicit finite example supplies nonflatness without invoking this theorem, so the dependency graph is acyclic.

### `theorem-rigid-descent`

Statement 133–151; proof or cited deduction 457–516. Checked Isom-sheaf uniqueness, gluing, triple-overlap cocycle, effective marked descent and descended universal automorphism triviality. Separately checked the finite-Galois product-of-fields intersections: trivial Aut over L suffices, and no universal automorphism-sheaf conclusion is inferred in that clause.

### `theorem-hopf-torsors`

Statement 160–186; proof or cited deduction 577–635. Checked affine descent and finite local freeness; faithful flatness plus finite presentation makes Spec C an fppf cover; the canonical map and diagonal trivialize the action. Checked reversal of all coordinate arrows, their automatic invertibility, ranks m²=mq with m>0, faithfully flat invariants equalizer, arbitrary base change and affine gluing. No cocommutativity assumption is introduced.

### `theorem-alpha-p-groupoid`

Statement 194–214; proof or cited deduction 653–713. Checked the explicit inverse t↦w−z of the torsor map; essential surjectivity through affine additive H¹ vanishing and cocycle potentials; invariants force every equivariant arrow to have z′↦z+b with a′=a+b^p; composition adds b. Checked nonreduced automorphisms and the perfect-field polynomial quotient basis.

### `lemma-homogeneous-classifying`

Statement 304–312; proof or cited deduction 314–347. Checked the contracted-product action, f([p,h])=h⁻¹G, equivariance, local lift of Q=H/G, the fibre reduction P=f⁻¹(G), simple transitivity, both inverse natural maps and compatibility with arrows and base change. No flatness of G is used.

### `example-nonflat-finite-subgroup`

Statement 367–377; proof or cited deduction 379–403. Checked all Hopf operations on the defining generators and relations in characteristic two, the closed upper-unipotent GL₂ embedding, and the three-dimensional F₂ coordinate algebra. Finite flat modules over the length-two local Artinian base are free, so odd F₂ length proves nonflatness. This is a mathematical reading, not a program execution.

### `corollary-free-general-linear`

Statement 421–426; proof or cited deduction 428–430. Checked the exact known specialization of 06PH to the smooth finitely presented group GL_n; all-test-scheme freeness, algebraic-space quotient and fppf-torsor conclusion match. The wider source theorem is cited, not reproved.

### `example-fixed-point-free-not-free`

Statement 432–438; proof or cited deduction 440–450. Checked stabilizer μ₂, movement of every geometric point by g=2, fppf-local square roots and terminal orbit sheaf. The example disproves the torsor/freeness inference only; it explicitly has a represented quotient.

### `example-infinitesimal-automorphisms`

Statement 518–523; proof or cited deduction 525–533. Checked α_p(K)=0 for every field K and the nonzero infinitesimal translation over k[δ]/(δ²), including p=2. This distinguishes pointwise from universal rigidity and is not presented as a counterexample to finite-Galois descent.

### `proposition-torsor-cocycles`

Statement 540–555; proof or cited deduction 557–575. Checked the right-torsor gauge orientation g′ij=h_i⁻¹g_ij h_j and map s_i↦s′_i h_i⁻¹; composition, refinement and recovery of every equivariant map. The class-level known theorem is credited to Open Maths 7.1 and affine representability to 6.2; abelian derived H¹ uses 03AJ.

### `proposition-proper-bundle-stack`

Statement 735–741; proof or cited deduction 743–760. Checked BG algebraic by 06PL, its fppf atlas and locally finite presentation, descent of its affine finitely presented diagonal, and every hypothesis of published Hall–Rydh 1.2. Its affine-diagonal conclusion is the theorem’s part (iii), with proper flat finitely presented source and no projectivity assumption.

### `proposition-curve-bundle-stack`

Statement 762–770; proof or cited deduction 772–779. Compared the complete known curve/reductive-group statement with the independently opened standing hypotheses and Proposition 2.1.1 on Heinloth–Schmitt p.426. The source credits Behrend; no original Behrend thesis proof is claimed read. Smoothness also implies locally finite presentation by 0DNP; the printed Noetherian formulation is valid.

## Credit and verification limits

The known quotient and classifying-stack criteria, effective affine descent, additive cohomology, Hall–Rydh’s mapping-stack theorem and Heinloth–Schmitt’s statement of Behrend’s curve theorem remain credited inputs. Their uses are assessed at exact hypotheses; this is not a recursive verification of all cited dependencies. The current Open Maths primary Markdown was additionally read at its complete Lemma 6.1, Proposition 6.2 and Theorem 7.1 with proof; the gauge and representability conventions match. The lesson explicitly says “affine over S,” which independently confirms the required wording repair.

The method paragraph describes other agents’ and root’s checks. This expert pass does not certify those future/separate evidence files, rerun the finite algebra program, or examine the isolated blind reconstruction. Their admission requires their actual sealed records at the publication gate. The archival working hand remains unattributed. Current and older readings of item (f) remain distinguished; neither is silently promoted to an ink reading or to a determined coarse moduli problem.

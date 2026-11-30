# EGA 0_IV 19.3.12: targeted proof and source check

Date: 2026-11-29. Checker: GPT-6 Astra (OpenAI), ChatGPT Pro mode, effort not exposed by the runtime, worker sa23_audit. This is a targeted check after reading the previous proof, not a blind independent re-proof. No human check is asserted.

## Statements and source record

The source theorem is in `returns/RESEARCH_SA23/RESEARCH_SA23/sections/algebra_D.tex:71-142`, label SA23-D-3. Its necessary preliminary statements are D1, lines 14-42, and D2, lines 44-69. The critique of the original proof is D4, lines 144-171.

The original statement, all three hypotheses, and its flawed proof were read at `latex_sources/EGA_FR/source/ega4/ega0-19-fr.tex:1370-1444`, EGA 0_IV, Proposition 19.3.12, printed pp. 85-86. The explicit deletion was read at `latex_sources/EGA_FR/source/ega4/ega4-errata-addenda-list3-fr.tex:297-300`, EGA IV4, Err_IV 8, p. 347. The erratum says the proof is erroneous because the sets of lifts are not linear varieties. It supplies no counterexample to the assertion. Deligne's letter is the transcription of record `his_text/23/23_scan060.tex`, dated 17 October 1966. Deligne identifies precisely the absent square-zero hypothesis and supplies a polynomial-system compactness counterexample. This letter is Deligne's work, not a claim newly attributed to Grothendieck.

The checked restoration makes the topological-nilpotence hypothesis explicit: the image of J in each Artinian quotient is nilpotent. The conclusion is: every continuous A-algebra map B to C/J lifts continuously to C, where C is complete with its given directed Artinian-quotient topology, J is closed, B is formally smooth for continuous maps to discrete test algebras, and squares of open ideals of B are open. All rings are commutative. A and B may be arbitrary topological rings; only C is required to have a fundamental system of open ideals. The proof uses the open kernel of each map from B to a discrete quotient and therefore imposes no implicit linear-topology condition on B. This explicit nilpotence formulation is not asserted to change the meaning or scope of the original EGA hypothesis.

## D1: finitary affine equations in Artinian modules

The argument is valid. A nonempty finite intersection of cosets is a coset of the intersection of the underlying submodules. Artinianity gives a minimal underlying submodule among the nonempty finite intersections. Adding one more coset cannot shrink that submodule; two nonempty cosets with the same submodule, one contained in the other, coincide. Thus the whole family of cosets has nonempty intersection.

Well-ordering the variable set and preserving finite solvability works even at limit ordinals: any finite list of old fixing equations occurred before some earlier stage. For the new variable, the image of the solutions of each finite subsystem is a nonempty coset of a submodule of its Artinian module. Their finite intersection property follows by solving the union of the finitely many subsystems. Choosing from their intersection preserves finite solvability. At the end an original equation and the finitely many fixing equations for its variables force that equation for the selected values.

The proof applies only to affine linear equations. No compactness claim for polynomial equations is used.

## D2: complete closed quotients

The argument is valid. Closedness is exactly D = intersection(D+U_lambda), giving injectivity. To lift a compatible family in C/(D+U_lambda), consider one variable in each C/U_lambda. All compatibility and prescribed-residue conditions are affine C-linear equations. Each variable module is Artinian as a C-module because C acts through C/U_lambda. A finite family of constraints is solved by choosing a common dominating index and one representative in C of the prescribed residue there. D1 gives a compatible lift. The inverse-limit topology and quotient topology have the same fundamental kernels (D+U_lambda)/D, so the algebraic bijection is a homeomorphism.

## D3: square-zero lifting

The argument is valid. For J squared zero, each quotient image J_lambda is a square-zero Artinian C-module. Choose one continuous algebra lift at each index by formal smoothness. Differences from these chosen lifts are maps z_lambda:B→J_lambda satisfying additivity, the A-linear zero conditions, and the Leibniz rule with coefficients in C/U_lambda. The latter are C-linear conditions because the quadratic product z_lambda(b)z_lambda(b') vanishes. The condition that chosen lift plus z be compatible with a transition map is affine C-linear. A finite subsystem is solved by lifting at one common dominating Artinian index and projecting. D1 therefore supplies a compatible family.

D2 identifies C/J with its inverse limit and certifies that the resulting map reduces to the prescribed u. Continuity does not follow from arbitrary algebraic compatibility alone and is correctly proved separately. For each lambda choose an open ideal V in B killed by the composite B→C/J→C/(J+U_lambda). Any algebra lift sends V into J_lambda and hence kills V squared. By the stated hypothesis V squared is open. Every finite-quotient map is continuous, and therefore the limit map is continuous.

## D3: reduction of a general closed ideal

Set J_n = closure(J^n). Products satisfy J_n squared contained in J_(2n), hence in J_(n+1). This can be verified directly modulo every open ideal U_lambda; no general assertion that powers are already closed is needed. Consequently C/J_(n+1)→C/J_n has closed square-zero kernel. D2 says each quotient is complete and pro-Artinian, so the already proved case gives successive compatible continuous lifts.

The finite-quotient nilpotence hypothesis says for each lambda that some J^n is contained in U_lambda; U_lambda is closed, so the same holds for J_n. Thus intersection J_n is zero. To prove C≅lim_n C/J_n, choose representatives of a compatible family. Modulo each U_lambda their residues stabilize, and those stable residues are compatible across lambda. Completeness gives c in C. For any fixed n its difference from the representative of the nth class lies in every J_n+U_lambda and therefore in the closed ideal J_n. This proves surjectivity. The quotient topologies and the fact that each U_lambda contains some J_n prove the topological identification. Composing each continuous lift with the coordinate projection proves continuity of the limit map.

## D4: the flaw and its exact consequence

For an infinite field k, the equations (x-a)y_a=1 indexed by a∈k have solutions for every finite subfamily and no simultaneous solution. This is a complete counterexample to the polynomial compactness step. It does not refute the lifting theorem, since square-zero linearization followed by closed powers supplies an alternative proof.

The phrase “no hope” in the letter is documentary evidence of Deligne's judgment about this route. It must not be promoted to a theorem that the asserted lift fails. The restoration is the new contribution of the research run relative to this exact deleted statement; there is no priority claim against all mathematical literature.

## Checks and dependencies

Four targeted-proof-check events may be recorded for SA23-D-1, SA23-D-2, SA23-D-3, and SA23-D-4, each with outcome “argument checked under exactly stated hypotheses; no fault found.” D3 depends on D1 and D2. D4's finite-consistency argument is independent of D3; the conclusion that the theorem survives also uses D3. There is no computation or formal certificate. A separate blind worker was still required at the time of this targeted check; the parent subsequently reported a completed statement-only re-proof recorded separately in `checks/records/independent_restoration.md`. That check is not attributed to this worker.

## Initial literature searches

2026-11-29, search engine 2: `"EGA" "19.3.12" "smooth"`; `"formal smoothness" "pro-Artinian" lifting`; `"19.3.12" Deligne proof`. Mostly irrelevant indexed matches; no exact prior repair identified. Search engine 1 verification: `"EGA" "19.3.12"`; `"formally smooth" "linearly compact" lifting`; `"19.3.12" Grothendieck`. Returned general smoothness sources and a diplomatic EGA edition; no exact published restoration identified. These searches are not proof of novelty.

## Exact Stacks comparison

Read the complete statement and proof of `lemma-lift-continuous`, Tag 07NJ, in attached `stacks/source/more-algebra.tex:9255-9321`, and the topological formal-smoothness convention, Tag 07EB, starting at line 9132. Tag 07NJ assumes an adic source and an adic complete target, and a closed ideal whose sufficiently high power is contained in an ideal of definition. It does not require Artinian quotients. The restoration permits arbitrary directed Artinian-quotient topologies, which need not be adic. Thus neither whole statement contains the other. Record relation `none`, proposed chapter `more-algebra`, and note the common adic pro-Artinian special case; do not put Tag 07NJ in a `generalizes` row. The full EGA statement also permits general topological A and B, whereas Tag 07EB sets a linear-topology convention.

## Classical compactness source opened

Bergman, G. M. (2011). Continuity of homomorphisms on pro-nilpotent algebras. *Illinois Journal of Mathematics, 55*(3), 749–770. https://doi.org/10.1215/ijm/1369841783. The author's publication list says that this 2011 issue actually appeared in 2013. Definition 1, p. 750, defines linear compactness through the finite-intersection property for cosets of closed submodules. Lemma 3(i), (iv), pp. 751–752, states that discrete Artinian modules are linearly compact and that small products, indeed all small limits, of linearly compact modules are linearly compact.

The linked machine-readable source was downloaded and read at `https://math.berkeley.edu/~gbergman/papers/pro-np2.tex`: 65,492 bytes; SHA-256 `c9448364749da8306d4596fef1194ad4a81855c8feb8ce648a786eadcab12a8c`. Definition 1 is at source lines 151–164; Lemma 3 and its proof are at lines 198–249, label `L.lcp<=`. The PDF at `https://math.berkeley.edu/~gbergman/papers/pro-np2.pdf` was opened to match the printed locator. The external source is cached outside deliverables and must not be included in a returned ZIP.

D1 follows from those two clauses: put the product topology on the product of the discrete Artinian modules. Each finitary affine equation is a closed coset of the kernel of a continuous linear map to a discrete value module. Finite solvability is exactly the finite-intersection property. This is classical compactness, not a new result. The direct short proof above is the specialized module-valued, finitary form used by the restoration.

## Complete first-paper review

Read the complete first-paper draft `paper/VOL_III_D_SCHEMES_01_restoration.tex` as an expert and as a newcomer. No mathematical fault was found in its full proof, including arbitrary topological A/B, topology on iterated closed quotients, and the closed-power inverse-limit comparison. Its midpoint example over a field of characteristic different from 2 is correct: the midpoint of evaluation at 0 and t sends x squared to t squared/2, whereas the square of its value on x is t squared/4.

Corrections sent to the parent: replace the display typo `C_lambda` by `C_\\lambda`; say the EGA proposition was withdrawn *in* the published errata, not deleted *from* them; and replace “the same unexposed effort setting” by “its effort setting was likewise not exposed by the runtime,” since equality of unavailable settings is not observed. The first-page explanation makes the compatibility problem, exact conclusion, and role of Deligne's objection clear. This is a targeted review of a visible proof, not a blind independent re-proof.

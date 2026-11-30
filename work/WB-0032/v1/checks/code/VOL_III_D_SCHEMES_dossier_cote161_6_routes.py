#!/usr/bin/env python3
"""Original whole-object routing for cote161_6; no proof or central-record mutations.

Selection is mechanical. Only explicit manually authored ROUTES rows claim a
completed full reading. Partial tables remain outside central-overlay globs.
"""
from __future__ import annotations
import argparse,collections,csv,datetime,hashlib,json,re,subprocess,sys
from pathlib import Path
from VOL_III_D_SCHEMES_inventory import parse_blocks,split_place
BASE=Path(__file__).resolve().parents[2]
SOURCE=BASE/'source'
RECORDS=BASE/'records/inventory_work'
DEST=RECORDS/'cote161_6_work'
CACHE=BASE/'work/ledger_cache/VOL_III_D_SCHEMES_source_records.jsonl'
PREFIX='VOL_III_D_SCHEMES_dossier_cote161_6'
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed by runtime; 29–30 November2026'
DATE='2026-11-30'

ROUTES=r'''
SA23-1201|item|IV.B|euclidean-icosahedron-caps-incidence-and-tangent-circle-bundle|The complete item assembles real positive-definite Euclidean cap construction, twelve vertices, full and rotational graph symmetries and the tangent-circle quotient. The fourth face family and the claim identifying every graph automorphism with a rotation are distinct corrections; unspecified non-Euclidean scope is not supplied. Local trigonometric alarms and unfinished rotation calculations remain documentary layers.|Scans004–011 and018–020 carry the stated whole packet. The canonical prior run reports exact certificates and all28 then-supplied leaves read; this routing does not repeat those computations or archive readings. The current i-minus-1 face index is definite transcription, with an editorial i-minus-2 repair rather than an unresolved ink choice. No whole match with one linked claim.
SA23-1202|item|III.D|cyclotomic-algebra-invariants-and-undefined-twisting|The complete item concerns the rank-four cyclotomic finite algebra, its rank-two inversion invariants, trace and norm, and a coefficient proof valid also in characteristic two. The independent claim that an unspecified twist of mu_n is etale cannot be identified with ordinary fpqc twisting at primes dividing n; no alternative meaning of T is recovered.|Scans013 and015; expansion015:73 and equations015:88 survive the separately uncertain-sign predecessor015:71. The inherited Stacks03PK comparison concerns the invertible-n Kummer/etale setting. The canonical historical agrees status does not certify every speculative twist or constitute a new current proof.
SA23-1203|item|II|frame-coproduct-generated-coverage-versus-one-step-grid|The whole item is a conditional frame coproduct construction from rectangles, including a cancelled arbitrary-join argument and unfinished coverage condition. Generated product-site coverage is distinct from one-step independent coordinate-grid refinement; the latter fails in the recorded real-plane example. The incomplete axiom is not silently completed as authorial text.|Scans013,014,016; D11-6201 and inherited Lafforgue2024 pages47–48 support separate counterexample/generated-coverage comparisons. The historical read of all three leaves is retained as historical. This item is not identical to its conditional claim alone and adds no proof event.
SA23-1204|item|IV.B|homogeneous-sets-and-conditional-icosahedral-group-action|The complete group-action container supports the combinatorial icosahedron programme through equivariant coset maps, a five-object action and unfinished normalizer and lift calculations. Faithfulness is an additional hypothesis, and the general normalizer obstruction does not refute the special A5 calculation with C2 contained in V4. General homogeneous-set formulas are explicit categorical support, not group-scheme statements.|Scans017,019,020. Preserve the historical S3 counterexample separately from the historical successful A5 specialization and its undeclared lift alpha-prime. No exact group action or missing faithfulness proof is inferred from the title or from the item check flag.
SA23-1205|item|III.D|arithmetic-icosahedral-moduli-with-missing-base-and-form-data|The complete item asks for arithmetic existence, local conjugacy under SO of a quadratic form and isotropy of icosahedra with a quadratic parameter. This is scheme and group-action moduli scope, with the base, moduli object and quadratic hypotheses still missing. Its Euclidean combinatorial antecedent remains IV.B support, not an arithmetic proof.|Scan022:1–94 has a Z[1/4] base diagram while formulas divide by5. The inherited Ji and Liedtke–Satriano comparisons have narrower distinct scopes; they do not supply the unspecified moduli theorem. Historical reading of scan022 and an agrees record are not proof certification.
SA23-1206|item|II|cancelled-functor-topos-product-comparison|The entire item concerns the cancelled functor-topos construction, inverse/direct images and comparison with the bicategorical product of the presheaf topos and E. The modern product-site argument is separate from the source's withdrawn block. The earlier claim061 identity already belongs to the completed spaces001/EGA record and is not recreated.|Scan023:3–58 is wholly deleted. Preserve the question as cancelled, not as a current unresolved authorial theorem or a proof printed on that page. No merge of the whole item with the previously mapped clause is made.
SA23-1207|item|IV.B|ribbon-graph-neighborhoods-complementary-surfaces-and-embeddings|The whole item spans oriented regular neighborhoods of finite graphs, complement classification, mapping-class stabilizers and an embedding-space exact-sequence question. Genus and collar-end corrections, orientation and peripheral conditions, isotopy comparisons and the principal-bundle theorem are separate clauses. No unrestricted graph or noncompact-surface version is inferred.|Scans025–031 supply the whole source range; later exact isotopy and principal-bundle comparators are retained through the linked claims and independent questions. Canonical reports of a previous complete reading do not give this worker a fresh archive or proof event. Every clause remains in the IV.B graph/surface programme.
SA23-1208|item|IV.B|graph-permutations-circular-edges-and-coset-endpoints|The whole graph-action item concerns compatible permutations, isolated circular edges and the homogeneous-coset encoding of reversal and endpoints. The cancelled loop branch and the reversed stabilizer labels relative to the final quotient map must remain distinct source corrections. General coset formulas serve this graph programme without adding group-scheme assumptions.|Scans033–034; the branch033:34–57 is cancelled and labels034:16–17 are reversed relative to the final map. The inherited agrees status does not restore deleted material or identify all distinct graph conventions as one theorem.
C-SA23-misc-040|claim|IV.B|oriented-euclidean-frames-versus-modern-double-transitivity|The complete claim has oriented Euclidean dimension three: an ordered orthonormal pair extends uniquely to a positive frame, whereas its O3 stabilizer has order two. The source's doublement transitive wording means this two-element ambiguity in the retained comparison, not modern two-transitivity. An inserted non-Euclidean generalization lacks hypotheses and is not used.|Scan004:1–54; inherited SimoesPereira2016 and MilneGT2025 comparisons. Classical frame geometry is source-described background, not a new result or current independent proof. Preserve the precise positive-definite dimension-three scope.
C-SA23-misc-041|claim|IV.B|equal-chord-cap-identity-and-degenerate-endpoint|The complete cap-distance formulas equate squared distances from the summit with consecutive squared chord distances and obtain the stated cos-alpha relation. The nondegenerate angular range excludes the collapsed alpha-zero endpoint; equality there is not a regular cap. The geometric formulas and this qualification remain one scoped object.|Scans004,005,018; the exact quotient-field certificate and computation output are inherited from the prior run, not re-executed. The recorded SimoesPereira comparison does not license arbitrary angles or indefinite forms.
C-SA23-misc-042|claim|IV.B|icosahedral-vertices-versus-latitude-radius-correction|The complete object separates the twelve distinct regular-icosahedral vertices from the false latitude-circle centre and radius wording. The circle has centre cos(alpha)u and radius sin(alpha); four sin-squared(alpha/2) is squared chord distance from u. Correct vertices do not validate the erroneous radius assertion.|Scans005 and018; prior exact verification is preserved historically. No archival glyph is changed, and the composite source is not promoted to a wholly correct theorem by routing its repaired geometric clause.
C-SA23-misc-043|claim|IV.B|fivefold-cap-dihedral-and-rotation-stabilizers|The complete nondegenerate fivefold-cap claim has full stabilizer D10 fixing the summit, rotational stabilizer C5 and the stated two squared lengths. Distinct successive equal-edge points exhaust the pentagon under those conditions. The semidirect formula requires the rotational subgroup rather than the full group, and the collapsed endpoint is excluded.|Scans005–006; inherited SimoesPereira and Milne references plus old exact certificates. Preserve subgroup notation and nondegeneracy rather than identifying every cap stabilizer with the same unqualified action.
C-SA23-misc-044|claim|IV.B|neighboring-cap-rotation-and-unfinished-manuscript-calculation|The complete claim records six exact images under the written composite rotation and the resulting move to the neighboring cap. The manuscript's displayed calculation remains unfinished and omits the action on its final w term; the later complete certificate is not a proof on the original page. The summit wording and actual image cap are kept distinguishable.|Scans006–007, with the three deferred identities007:37–39. Historical exact image verification is not repeated here and the source status open-on-pages remains documentary rather than a present new open trigonometric problem.
C-SA23-misc-045|claim|IV.B|icosahedron-incidence-and-local-face-index-repair|The complete object retains the thirty-edge, twenty-triangle, degree-five minimum-distance graph, while the fourth displayed family with i-minus-1 is not a face. The suggested i-minus-2 replacement supplies the missing five faces. Correct global incidence counts and a false printed family are distinct clauses.|Scans008–009; exact current locus008:31 has the definite i-minus-1 transcription. Prior enumeration is historical; the proposed correction is not an ink determination or a mathematical-same relation for the whole false source list.
C-SA23-misc-046|claim|IV.B|icosahedral-full-group-and-simple-transitivity|The complete claim distinguishes the sixty-element rotation subgroup and the full orthogonal group of order120, with central inversion as a direct-product factor. Rotations act simply transitively on directed edges and the full group on ordered triangular frames. The recorded manuscript proof path needs the repaired face list.|Scans008–009; prior enumeration of rotations and graph automorphisms is preserved as an old check. These actions are not modern two-transitivity on vertices, and none is inferred solely from a group order.
C-SA23-misc-047|claim|IV.B|full-graph-automorphisms-versus-orientation-preserving-subgroup|The complete correction uses antipodal inversion to separate all abstract graph automorphisms of the icosahedron and dual dodecahedron from rotations. The full group is Gamma of order120; preserving a chosen coherent cyclic order gives Gamma-prime of order60. The source's unrestricted Gamma-prime claim stays recorded as false.|Scans009–010 and the cyclic-order qualification on011; historical exact enumeration and SimoesPereira comparison remain separate from this present routing. No blanket identification of graph and oriented-ribbon automorphisms is made.
C-SA23-misc-048|claim|IV.B|coherent-cyclic-orders-and-fifth-tangent-circle-power|The complete claim contains two sphere-orientation-induced cyclic orders and the cap bundle obtained from the unit tangent circle bundle by quotienting by C5. Under the circle fifth-power map the transition functions acquire fifth powers. The short source remark has a later supplied explanation; it is not an original page proof.|Scans009 and011. The circle-bundle statement belongs to real oriented differential topology; the notation mu5 here is not an automatic arithmetic group-scheme assertion at the prime5. No current proof or bundle computation is claimed.
C-SA23-misc-049|claim|III.D|cyclotomic-quadratic-invariant-trace-norm-discriminant|The whole cyclotomic identity over Z[1/5] gives t squared plus t minus one, conjugate minus-one-minus-t, trace and norm minus one and discriminant5. The radical expression additionally requires2 invertible, as the source itself says. This algebraic coefficient scope is retained independently of Euclidean trigonometry.|Scans013 and015; inherited Stacks03PK and exact cyclotomic reductions. No characteristic-two radical formula is inferred and no old computation is rerun or promoted.
C-SA23-misc-050|claim|III.D|primitive-fifth-root-finite-etale-c4-torsor|The complete claim concerns the primitive rank-four component over Spec Z[1/5], finite etale and a torsor under the constant power-action group C4. The free transitive geometric action is on that component. Nothing is asserted over the removed prime5 fibre.|Scan015:1–106; inherited Stacks59.28.1 proof supplies the invertible5 etale-polynomial comparison, recorded through tag03PK. This is an exact scoped known-background reference retained from the canonical source, not a fresh published proof read.
C-SA23-misc-051|claim|III.D|characteristic-two-safe-cyclotomic-fixed-subalgebra|The full claim identifies inversion invariants over every Z[1/5]-algebra with the indicated rank-two quadratic algebra. The coefficient expansion avoids division or averaging by2, so characteristic two is included. The inconsistent uncertain-sign predecessor is a separate editorial issue rather than a counterexample to the final coefficient proof.|Scan015 expansion73 and conclusion88; earlier uncertain display71 remains flagged. Historical coefficient verification and Stacks03PK context are preserved without fresh proof or ink claims.
C-SA23-misc-052|claim|III.D|ordinary-mu-n-forms-and-unidentified-twist|The complete object refutes etaleness of an ordinary faithfully flat form of mu_n at a prime dividing n while explicitly leaving the symbol T and intended alternative twisting operation unidentified. The ordinary fpqc-form obstruction does not refute every construction that might have been intended by the undefined symbol.|Scan015:1–106; inherited Stacks03PK distinguishes the etale and fppf Kummer settings. Preserve medium confidence about source identification and the finite-flat-versus-etale distinction. This is routing of the canonical correction, not a new counterexample event.
C-SA23-misc-053|claim|II|conditional-frame-coproduct-and-incomplete-cover-relation|The complete claim has a conditional universal map for a frame generated by finite meets, subject to separation and a sufficient cover-refinement relation. The latter is incomplete in transcription, while one-step independent-grid refinement is false even for the real plane. Generated factor coverage is a different sufficient published framework.|Scans013,014,016; inherited Lafforgue2024 pages47–48 and D11-6201, with cancelled calculation and deletion delimiters retained. No arbitrary frame-coproduct theorem is recovered from the unfinished d/e axioms.
C-SA23-misc-054|claim|IV.B|equivariant-homogeneous-set-evaluation-in-graph-symmetry-programme|The complete homogeneous-set formula evaluates an equivariant map G/H to E at the identity coset and identifies it with an H-fixed point, without a finiteness assumption on G. Its placement here follows the explicit supporting role in the neighboring graph and icosahedron calculations; the general category-of-actions clause is retained as II support.|Scan017:1–152 and inherited Milne4.7. This is ordinary group-set mathematics, not an assertion about representability or torsors for arbitrary group schemes. No new proof is attached to the classical formula.
C-SA23-misc-055|claim|IV.B|conditional-five-point-action-and-faithfulness-gap|The whole claim combines a transitive action with a commuting order-three permutation, yielding five cycles, and then identifies a sixty-element group with A5 only under the explicitly added faithfulness of its action on those five objects. The C60-to-C15 regular example preserves the necessity of the hypothesis. The alpha-prime lift is not determined.|Scan019:1–80; inherited Milne and SimoesPereira comparisons plus finite certificates. The transitive cycle argument is separate from faithfulness, so the conditional result does not complete the source's unfinished construction.
C-SA23-misc-056|claim|IV.B|icosahedral-angle-diagnostics-with-unresolved-local-readings|The complete exploratory object records the actual cap angle arccos(1/sqrt5), the failed sixty-degree trial and the impossible144-less-than120 inequality. Other theta versus half-theta choices and an omitted minus-one remain local reading alarms. No current open trigonometric theorem follows from the unfinished calculations.|Scans018–020; old exact and numerical checks remain historical. This routing does not decide every ambiguous symbol, rerun a computation or replace the positive-definite geometric hypotheses.
C-SA23-misc-057|claim|IV.B|coset-translation-and-qualified-normalizer-obstruction|The full claim distinguishes right-translation well-definedness from invertibility and then separates a false unrestricted normalizer-intersection identity from its valid C2-in-V4-in-A5 specialization. The intended subgroup H-prime of the sketch is not completely identified; the earlier unconditional refutation is therefore qualified. This supports the explicit polyhedral group-action programme.|Scan020:1–103; inherited Milne homogeneous-set framework and old exact permutation certificates. Preserve the inclusion criterion a-inverse-H-a contained in H, the equality for a normalizer, and the unresolved subgroup typing. No new group computation or generalized refutation is recorded.
C-SA23-misc-058|claim|III.D|unformulated-arithmetic-icosahedron-configuration-functor|The entire claim proposes local existence, SO-conjugacy and finite-etale A5 isotropy over a base with a quadratic angle parameter. The actual configuration functor, quadratic-form assumptions and roles of2 and5 remain unspecified. A Euclidean coordinate model or a theorem assuming local conjugacy does not establish this whole scheme-theoretic programme.|Scan022:1–94; inherited Esquisse section4, Ji2023 section3.1 with2 and5 excluded and section3.3 singular limitations, and Liedtke–Satriano4.7/5.2 with specified reductivity or prior local-conjugacy assumptions. Keep medium confidence and bad-prime gates; no result is invented from the moduli wording.
C-SA23-misc-059|claim|III.D|quadratic-parameter-identities-and-polar-normalization|The complete algebraic identity uses r-squared-plus-r-minus-one and invertibility of5 to obtain the displayed fraction and squared value. The polar formulas additionally depend on whether B or B/2 denotes the pairing and on invertibility of2. A base written Z[1/4] does not supply1/5, so the valid calculation does not justify the full base diagram.|Scan022:1–94, with inherited Ji coordinate comparison. Exact old quotient-field computation is preserved historically; no new numerical proof, normalization choice or bad-prime extension is asserted.
C-SA23-misc-060|claim|II|functor-topos-kan-adjoint-and-cancelled-product-question|The complete statement assumes small C and a Grothendieck topos E, with inverse image given by precomposition and pointwise inverse image. Its direct image uses right Kan extension and pointwise direct image; the generated product-site construction gives the indicated bicategorical product. This later precise theorem is separate from the cancelled manuscript block.|Scan023:3–58 is entirely deleted. Inherited Lafforgue2024 page47 supplies the scoped general product theorem; the merged061 endpoint already remains spaces001 and is not newly duplicated. A source open-on-pages field is not promoted into a current unresolved theorem or live source proof.
C-SA23-misc-062|claim|IV.B|oriented-regular-neighborhoods-of-finite-tame-graphs|The complete regular-neighborhood claim uses a finite graph tamely embedded in an oriented surface and its cyclic orders of incident darts. Compatible extensions over the neighborhood preserve that orientation and are unique up to the specified relative isotopy. Dropping tameness, finiteness or orientation is outside the recorded theorem.|Scans025–026; inherited Colin–de Mesmay Lemma5 and its orientation discussion give the exact finite-tame framework. Sage ribbon-graph context is retained but not substituted for the topological theorem. No new source or proof reading is claimed.
C-SA23-misc-063|claim|IV.B|ribbon-boundary-count-includes-genus|The complete correction replaces the proposed Betti-number-only count by b1 plus b0 minus twice total neighborhood genus. Different ribbon structures on the four-dart bouquet give the recorded three-boundary genus-zero and one-boundary genus-one cases. The original question is mathematically settled in this precise oriented regular-neighborhood setting.|Scan026:1–37; inherited Sage ribbon and Colin–de Mesmay references with old finite certificates. No current computation is performed, and the correction is not a theorem about arbitrary nonorientable or non-tame neighborhoods.
C-SA23-misc-064|claim|IV.B|oriented-finite-type-surface-classification-relative-to-marked-graph|The full classification retains a finite graph, an oriented finite-type ambient surface and the assumption that every surface component meets the graph. The relative labeled graph, ribbon neighborhood and complementary components with incident boundary subsets, genera and punctures together determine the orientation-preserving homeomorphism type. Bare abstract graph data are insufficient.|Scans026–027; inherited Colin–de Mesmay Lemma5 page8 provides the matching extended-map framework. The source's algebraic-surface wording is compared through the stated finite-type topological formulation, with no unrestricted disconnected-complement theorem inferred.
C-SA23-misc-065|claim|IV.B|surface-gluing-genus-and-incidence-graph-correction|The complete genus formula adds the first Betti number of the incidence graph to the sum of piece genera. For connected neighborhood and final surface this becomes the displayed boundary-count correction. The two-annulus torus witness satisfies the compact oriented gluing hypotheses and refutes the proposed simple sum, not the corrected formula.|Scan027:1–35; inherited Colin–de Mesmay and Sage context plus historical certificate. The puncture/end count is separate from genus, and the parenthetical verify request is not retained as a new open classification problem.
C-SA23-misc-066|claim|IV.B|mapping-class-orbit-stabilizer-with-fixed-conventions|The complete object is the mapping-class action on embedding-isotopy classes inside one orientation-preserving homeomorphism type, with the stabilizer of the selected graph embedding. Its formal G/H description requires those conventions. It does not identify the mapping-class group with all outer automorphisms of a fundamental group.|Scans028–029; inherited Milne orbit-stabilizer and Colin–de Mesmay embedding context. Preserve the separate tasks of identifying G and H rather than treating the formal quotient as their computation.
C-SA23-misc-067|claim|IV.B|mapping-class-orientation-and-peripheral-outer-automorphisms|The full correction rejects unrestricted Out of the surface fundamental group for orientation-preserving mapping classes. The torus determinant-minus-one automorphism is the stated obstruction. Boundary and puncture versions additionally need peripheral data and an explicit convention; an orientation-compatible statement is not the false unrestricted claim.|Scans028–029; inherited Epstein and Colin–de Mesmay comparisons. No identification with arithmetic or etale fundamental groups is made, and the classical surface theorem is not newly re-proved by inventory routing.
C-SA23-misc-068|claim|IV.B|surjective-graph-fundamental-group-and-scoped-trivial-stabilizer|The complete positive statement assumes connected X and a closed oriented aspherical surface: surjectivity on fundamental groups forces the stabilizer's outer action to be trivial, with the recorded homotopy-to-isotopy step. The disc-complement characterization fails for an open-annulus core. Exceptional surfaces, ends and boundary conventions remain separate.|Scan029:1–39; inherited Epstein6.3, Yagasaki and Colin–de Mesmay framework. The source's uncertainty and the later closed-surface proof are not conflated, and no punctured finite-type extension is supplied without its missing conditions.
C-SA23-misc-069|claim|IV.B|componentwise-conjugacy-criterion-for-graph-isotopy|The full criterion has a finite graph in the interior of a compact oriented surface and an orientation-preserving ambient homeomorphism. Componentwise fundamental-group homomorphisms agreeing up to conjugacy give the stated isotopy comparison, including disconnected graphs in that precise setting. The ambient homeomorphism and homotopy assumptions are essential scope.|Scans028 and030; inherited Colin–de Mesmay arXiv Theorem14 page14 is the exact later comparator. The original Ladegaillerie1984 was not directly opened in the canonical run; Esquisse reports1974–76 work. Preserve that attribution and access distinction without claiming a current literature check.
C-SA23-misc-070|claim|IV.B|ribbon-permutation-genus-zero-test-and-unresolved-target-symbol|The full modern test counts cycles of the cyclic-order/reversal permutation with its chosen composition convention and applies Euler characteristic to each connected nonempty component. The first transcribed S1 conflicts with the intended surface-genus interpretation; the later circle-isotopy parenthesis can be true independently. The intended target cannot be silently changed from ink-dependent evidence.|Scans027,029,030; exact local issue029:38. Inherited Sage and Colin–de Mesmay context supplies the ribbon test, not a reading decision between circle and sphere. Medium source-identification confidence is retained.
C-SA23-misc-071|claim|IV.B|embedding-restriction-principal-bundle-and-homotopy-sequence|The complete later statement uses restriction from a surface-homeomorphism group to the appropriate component of compact-subpolyhedron embeddings, with compact-open and proper-embedding hypotheses. Local extension gives a principal bundle and the corresponding long exact sequence. Later component classifications have exceptions; the manuscript supplies no fibration proof and leaves an index uncertain.|Scan031:1–19; inherited Yagasaki2000 Theorem1.1 and Corollary1.1, with2002/2005 component results separate. Preserve the uncertain1-or-2 source index rather than treating a typed modern exact sequence as its transcription.
C-SA23-misc-072|claim|IV.B|compatible-graph-permutations-and-isolated-circle-wreath-product|The complete claim requires vertex/dart permutations to preserve incidence and reversal. Only the special graph of isolated vertices and isolated circular edges has the stated product with the C2 wreath product. The generic unqualified product misses compatibility; its uncertain prime notation is not decoded.|Scan033:1–58, especially033:21; inherited Milne group-action context. No generic direct-product theorem is inferred from the valid isolated-circle case, and the canonical historical verdict is not a new proof event.
C-SA23-misc-073|claim|IV.B|cancelled-loop-coset-reconstruction-and-faithfulness-core|The entire loop branch is cancelled. Its modern reconstruction assumes H contained in H-prime, reversal given by a nontrivial order-two normalizer coset lying in H-prime, and trivial core of H for faithfulness. These conditions make the loop model precise but do not turn it into a live completed source proof.|Scan033:34–57; inherited Milne homogeneous-set framework. The nontrivial coset condition is distinct from literal order two of a chosen group representative, and source deletions remain unchanged.
C-SA23-misc-074|claim|IV.B|endpoint-injectivity-by-stabilizer-intersection|The full corrected typing uses darts G/H, vertices G/H-prime and a reversal representative normalizing H whose square lies in H. Pair-of-endpoints injectivity is equivalent to the stated stabilizer intersection being H; the reverse inclusion is automatic. Nonloops additionally require the representative outside H-prime.|Scan034:1–37; labels034:16–17 are reversed relative to the final quotient map. The general coset proof and old finite examples are distinct from the unresolved source labels. No new computation or whole-source correctness claim is added.
MP-SA23-260|problem|IV.B|deferred-cap-identities-and-unfinished-rotation-line|The complete independent problem asks for three elementary identities and an unfinished gamma-x1 calculation at the specified icosahedral angles. The canonical later solution gives all six rotation images and identifies the omitted gamma-w action. This is a settled finite verification and source-reading task; no reason for the author's omission is documented.|Current007:1–48 is explicitly only coarse whole-leaf context, not a newly exact issue locator. Preserve the live drafting status and old exact certificate separately; inherited SimoesPereira reference does not make the unfinished source line complete.
MP-SA23-261|problem|IV.B|answered-deferred-edge-face-and-frame-checks|The complete problem records checks deliberately postponed until vertex transitivity and then answered or noted, including independence of an ordered triangular frame. The global thirty-edge/twenty-face counts are separate from the false fourth family with i-minus-1 and its proposed i-minus-2 repair. Answered flags are not new open problems.|Current008:1–38 and009:1–23 are coarse whole-leaf bounds. The second occurrence records verifier deleted and replaced by noter. Preserve old enumeration and source drafting changes without new computation, ink correction or duplicate certification.
MP-SA23-262|problem|IV.B|cancelled-dual-graph-shortcut-versus-wrong-full-group-symbol|The whole independent problem records a questioned immediate implication struck out and replaced by incidence propagation. Fixing an ordered face propagates to the identity in the precise graph setting, while the claim that every graph automorphism is a rotation remains false because of inversion. A repaired local proof step does not repair the separate group symbol.|Current010:1–5 is coarse whole-leaf context. The source supplies no broader abandonment or motivation for deletion. Preserve the cancelled doubt and the later historical symmetry comparison, with no new computation.
MP-SA23-263|problem|II|unfinished-frame-cover-axiom-and-cancelled-join-proof|The complete independent problem tracks preservation of arbitrary suprema across three different drafting layers: an incomplete axiom, a wholly cancelled sheet and a later sheet whose finite-meet part survives. Generated successive factor coverage is the precise replacement; independent coordinate grids fail already in the real plane. Cancellation motivation is not known.|Current013:1–87,014:1–64,016:1–62 are coarse whole-leaf bounds, with their distinct drafting statuses. Inherited Lafforgue47–48 and D11-6201 identify the coverage framework and gap. Do not attribute deletion to that later counterexample or to local-compactness theory without evidence.
MP-SA23-264|problem|III.D|answered-inversion-fixed-cyclotomic-coefficient-question|The complete problem is answered on the same sheet by the coefficient constraints, giving the inversion-fixed quadratic algebra over every Z[1/5]-algebra, including characteristic two. Averaging by2 is unnecessary. The inconsistent earlier sign is an ink alarm, not a new unanswered algebra problem.|Current015:1–106 is coarse context; the exact historical comparison distinguishes expansion73 from predecessor71 and final coefficient equations. Preserve the answered status and old Stacks03PK context without current proof or archive-image credit.
MP-SA23-265|problem|III.D|unfinished-cyclotomic-norm-computation|The full independent problem is the trailing equals sign in the norm calculation after the trace has been computed. The quadratic relation gives conjugate minus-one-minus-gamma and norm minus one. The short later completion leaves the diplomatic trailing sign intact and supplies no motive for the author's omission.|Current015:1–106 is coarse context; the object itself gives the blank at015:103. Inherited exact quotient-ring certificate and Stacks03PK reference remain historical. This one-line completion is not a new open research question or newly executed computation.
MP-SA23-266|problem|IV.B|exploratory-angle-trials-without-unique-textual-repair|The complete problem contains unfinished inequalities and a sixty-degree trial. The actual nondegenerate cap angle settles that numerical trial, while incomplete endpoints and unattached theta choices admit no uniquely identified textual repair. These are calculation and reading notes rather than conjectures.|Current018:1–94 and020:1–103 are coarse whole-leaf contexts. The historical trigonometric certificates are not repeated; no motive for abandoning a trial or decision about ambiguous ink is inferred.
MP-SA23-267|problem|IV.B|faithfulness-assumption-and-unidentified-thirty-object-lift|The full independent question separates the expressly assumed faithfulness on a five-element quotient from the unnamed lift on a thirty-to-fifteen-object diagram. Removing faithfulness needs the actual action and a kernel proof; a lift needs the cover and equivariance data. The canonical cyclic-group obstruction does not identify the missing action or cover.|Current019:1–80 is coarse whole-leaf context. Preserve the conditional A5 conclusion, old C60-to-C15 counterexample and the unidentifiable alpha-prime lift separately. The compressed normalizer margin is not a proof of either missing condition.
MP-SA23-268|problem|II|cancelled-functor-topos-direct-image-adjunction|The complete direct-image question lies in a wholly cancelled sheet. For the precisely typed modern construction, pointwise direct image follows right Kan extension and may commute with it because direct image preserves limits. This settled adjunction statement remains separate from the product-site comparison and from the reason for cancellation, which is unknown.|Current023:1–59 is coarse whole-leaf context with entire-sheet cancellation. Inherited Lafforgue47 is the product comparison, not a fresh proof read here. Do not reinterpret cancelled verification as an active open theorem.
MP-SA23-269|problem|IV.B|ribbon-boundary-count-question-and-missing-genus-term|The complete question proposes a boundary count using graph Betti numbers alone. The corrected formula also uses total genus of the chosen oriented regular neighborhood, and the fixed-Betti-number bouquet examples distinguish different cyclic orders. The mathematical missing term is not evidence about the author's reason for stopping.|Current026:1–37 is coarse whole-leaf context; inherited Sage ribbon references and old exact examples retain their scope. The unresolved source question has a known precise correction, not a new current computation.
MP-SA23-270|problem|IV.B|combinatorial-boundary-cycles-and-scoped-genus-zero-test|The full independent problem asks for a boundary index set and a genus-zero criterion from cyclic dart order. The stated permutation cycles and Euler characteristic answer it with composition conventions fixed and connected components with edges treated explicitly. The first transcribed S1 remains a reading alarm and does not alter the intended mathematics by fiat.|Current027:1–35,029:1–39,030:1–6 are coarse whole-leaf contexts. Inherited Sage and Colin–de Mesmay references are preserved; no executable companion was newly run and isolated-component conventions are not suppressed.
MP-SA23-271|problem|IV.B|tentative-gluing-genus-sum-and-incidence-cycle-correction|The complete problem explicitly asks to check a tentative sum of genera. The corrected formula adds incidence-graph cycle rank; the two-annulus torus is a matching compact oriented witness against the simple sum. No correction appears on the supplied leaves, even though the mathematical question is settled in the canonical later record.|Current027:1–35 is coarse whole-leaf context. The request to verify, later mathematical repair and absent source correction remain distinct; inherited references and finite example are not newly checked here.
MP-SA23-272|problem|IV.B|resolved-graph-isotopy-question-with-separated-historical-retrospective|The complete problem asks whether componentwise outer fundamental-group agreement puts an orientation-preserving homeomorphism in the graph-embedding isotopy stabilizer. The later finite tame graph theorem applies to the interior of a compact oriented surface, including disconnected graphs with the given ambient congruence. Its hypotheses and attribution remain explicit.|Current028:1–35 crossed formulation,029:1–39 reformulation and030:1–6 live question are coarse bounds. Inherited Colin–de Mesmay arXiv Theorem14 is exact; Esquisse's publication-delay account does not date these leaves and is not neutral adjudication of the people involved. Ladegaillerie attribution is retained without falsely claiming the original paper was opened.
MP-SA23-273|problem|IV.B|surjectivity-trivial-stabilizer-versus-disc-complement-shorthand|The whole problem joins a positive closed oriented aspherical-surface stabilizer result with a questioned disc-complement shorthand. The open-annulus core defeats the unqualified extension of the shorthand to punctured surfaces, not the correctly scoped closed-surface statement. The source's doubt does not identify which exception the author had in mind.|Current029:1–39 is coarse whole-leaf context. Inherited Epstein6.3 provides the homotopy-to-isotopy comparison, with Yagasaki and boundary/peripheral conventions separate. No arbitrary exceptional-surface theorem is supplied.
MP-SA23-274|problem|IV.B|embedding-space-exact-sequence-needs-local-extension|The full question asks for an exact sequence from the stabilizer, homeomorphism group and embedding space. The precise later compact-subpolyhedron PL-surface theorem provides local extension and a principal bundle on the appropriate orbit, from which the sequence follows. A set-theoretic quotient G/H alone does not supply a fibration.|Current031:1–19 is coarse whole-leaf context. Inherited Yagasaki2000 Theorem1.1/Corollary1.1 and later2002/2005 component results with exceptions remain separate. The manuscript lacks its topology and extension proof, and no new source reading closes those historical omissions.
MP-SA23-275|problem|IV.B|endpoint-pair-injectivity-and-swapped-stabilizer-labels|The complete independent problem stops at the correct nontrivial stabilizer inclusion for endpoint-pair injectivity. With G/H darts, G/H-prime vertices and the stated normalizer reversal, equality of the intersection with H is equivalent to injectivity; the reverse inclusion is automatic. Nonloops need the further representative-outside-H-prime condition.|Current034:1–37 is coarse whole-leaf context; the full object preserves corrected H/H-prime typing and the source's short unfinished implication. Inherited Milne comparison and old finite examples do not determine why the author stopped or create a new proof event.
'''

def sha_obj(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,ensure_ascii=False).encode()).hexdigest()

def sha_file(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for part in iter(lambda:f.read(1024*1024),b''):h.update(part)
    return h.hexdigest()

def read_tsv(path):
    with path.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))

def write_tsv(path,rows):
    assert rows
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
        w.writeheader();w.writerows(rows)

def already_routed():
    """Use the fixed completed baseline, so later cohorts cannot alter this scope."""
    result=set()
    baseline=json.loads((RECORDS/'VOL_III_D_SCHEMES_dossier_cote161_2_summary_refresh.json').read_text())['authored_route_files']
    assert len(baseline)==38
    for item in baseline:
        path=BASE/'deliverables'/item['path']
        rows=read_tsv(path)
        if not rows:continue
        fields=set(rows[0])
        if {'eid','volume'}<=fields and {'routing_judgment','content_comparison'}&fields:
            for row in rows:
                assert row['canonical_id'] not in result
                result.add(row['canonical_id'])
    return result

def targets(docs):
    """Cote161-6 residual claim, item and problem objects, against the fixed38-table baseline.

    Occurrence cotes select problem objects. This selects sources only; every
    judgment below was written after reading the complete individual object.
    """
    previous=already_routed();selected={}
    for cid,r in docs.items():
        if cid in previous:continue
        kinds=[k for k in ('claim','item','problem') if k+'s.json' in r['entry']['statement_at']]
        if not kinds:continue
        assert len(kinds)==1
        d=r['dossier_record'];c=d.get('cote',[])
        if not isinstance(c,list):c=[c]
        cotes={part.strip() for x in c for part in str(x).split(';')}
        for occurrence in d.get('occurrences',[]):
            if not isinstance(occurrence,dict):continue
            c=occurrence.get('cote',[])
            if not isinstance(c,list):c=[c]
            cotes.update(part.strip() for x in c for part in str(x).split(';'))
        if '161-6' in cotes:selected[cid]=kinds[0]
    assert dict(collections.Counter(selected.values()))=={'item':8,'claim':34,'problem':16}
    assert len(selected)==58
    return selected

def source_loci(d):
    """Preserve physical transcription locators, including nested occurrences."""
    loci=d.get('current_lines') or d.get('lines') or d.get('occurrences') or []
    result=[]
    def add(x):
        if isinstance(x,str):
            if x and x not in result:result.append(x)
        elif isinstance(x,list):
            for value in x:add(value)
        elif isinstance(x,dict):
            if x.get('current_lines') or x.get('lines'):
                add(x.get('current_lines') or x.get('lines'))
            elif x.get('file') or x.get('path'):
                value=str(x.get('file',x.get('path')))
                if x.get('start') is not None:value+=':'+str(x['start'])+'-'+str(x.get('end',x['start']))
                add(value)
    add(loci)
    return '; '.join(result)

def build_cote161_6_routes(docs,dest=DEST,who=WHO,date=DATE):
    expected=targets(docs);out={}
    for line in ROUTES.strip().splitlines():
        cid,category,volume,cluster,judgment,gate=line.split('|')
        assert cid not in out and expected[cid]==category
        r=docs[cid];d=r['dossier_record']
        out[cid]={'eid':r['eid'],'canonical_id':cid,'category':category,'volume':volume,'cluster':cluster,
                  'role':'full-content routing and scoped comparison',
                  'routing_judgment':judgment,'proposed_known_locator_and_gate':gate,
                  'source_record':r['entry']['statement_at'],'source_locator':source_loci(d),
                  'canonical_object_sha256':sha_obj(d),
                  'review_scope':'All fields of this canonical object read separately, including formulations, argument/computation summaries, later assessments, attribution and historical-check qualifications. Routing is not mathematical certification.',
                  'literature_status':'Comparators read in the canonical source object; no new primary-publication or archive-image reading claimed and no historical check promoted.',
                  'reviewer':who,'date':date}
    if out:write_tsv(dest/(PREFIX+'_routes.tsv'),list(out.values()))
    queue=[]
    for cid,category in sorted(expected.items()):
        r=docs[cid]
        queue.append({'canonical_id':cid,'eid':r['eid'],'category':category,
                      'state':'full object read and routed; mathematical gates remain' if cid in out else 'full object read pending',
                      'canonical_object_sha256':sha_obj(r['dossier_record']),
                      'historical_canonical_locator':r['entry']['statement_at'],
                      'physical_ledger_path':r['ledger_file'],
                      'physical_ledger_first_line':r['ledger_first_line'],
                      'physical_ledger_last_line':r['ledger_last_line']})
    write_tsv(dest/(PREFIX+'_scope.tsv'),queue)
    status={'scope_counts':dict(collections.Counter(expected.values())),
            'read_counts':dict(collections.Counter(r['category'] for r in out.values())),
            'total_scope_records':len(expected),'total_read_records':len(out),
            'complete':set(out)==set(expected),'unread_records':sorted(set(expected)-set(out)),
            'volumes':dict(collections.Counter(r['volume'] for r in out.values())),
            'new_proof_checks':0,'new_mathematical_same_relations':0,'historical_checks_promoted':0,
            'central_tables_edited':False,'reviewer':who,'date':date}
    (dest/(PREFIX+'_status.json')).write_text(json.dumps(status,indent=2,ensure_ascii=False)+'\n')
    return out

def verify_source(docs,out):
    """Verify newly authored identities; preserve previous physical checks and dates."""
    evidence_path=DEST/(PREFIX+'_source_evidence.tsv')
    report_path=DEST/(PREFIX+'_source_verification.json')
    previous=read_tsv(evidence_path) if evidence_path.exists() else []
    old_report=json.loads(report_path.read_text()) if report_path.exists() else {}
    prior={row['canonical_id']:row for row in previous}
    assert len(prior)==len(previous) and set(prior)<=set(out)
    for cid,row in prior.items():
        # Cache/route consistency is not a new physical-source check.
        assert row['eid']==out[cid]['eid']==docs[cid]['eid']
        assert row['canonical_object_sha256']==out[cid]['canonical_object_sha256']==sha_obj(docs[cid]['dossier_record'])
        assert row['historical_canonical_locator']==out[cid]['source_record']
        row.setdefault('physical_verified_at_utc',old_report['verified_at_utc'])
    new={cid:row for cid,row in out.items() if cid not in prior}
    if not new:return
    rounds=old_report.get('verification_rounds',[])
    if previous and not rounds:
        rounds=[{'verified_at_utc':old_report['verified_at_utc'],
                 'newly_verified_count':len(previous),'canonical_ids':sorted(prior),
                 'scope':'Preserved original physical verification; no repeat check in subsequent rounds.'}]
    manifest={r['path']:r for r in read_tsv(SOURCE/'MANIFEST.tsv')}
    omitted={r['path'] for r in read_tsv(SOURCE/'NOT_ATTACHED.tsv')}
    files={docs[cid]['ledger_file'] for cid in new};verified=[];blocks={}
    wanted={r['eid'] for r in new.values()}
    for name in sorted(files):
        p=SOURCE/name;size=p.stat().st_size;digest=sha_file(p)
        assert size==int(manifest[name]['size']) and digest==manifest[name]['sha256']
        verified.append({'path':name,'size':size,'sha256':digest,'manifest_match':True})
        for block in parse_blocks(p,SOURCE):
            if block['eid'] in wanted:
                assert block['eid'] not in blocks
                blocks[block['eid']]=block
    assert set(blocks)==wanted
    physical={r['path']:r for r in verified};evidence=list(previous)
    verified_at=datetime.datetime.now(datetime.timezone.utc).isoformat()
    for cid,row in new.items():
        r=docs[cid];b=blocks[r['eid']];obj=json.loads(b['statement_text'].rstrip(','))
        assert obj==r['dossier_record'] and sha_obj(obj)==row['canonical_object_sha256']
        assert b['ledger_first_line']==r['ledger_first_line'] and b['ledger_last_line']==r['ledger_last_line']
        old,_,_=split_place(row['source_record'])
        assert 'notes/dossiers/DOSSIER_EGA_SGA/'+old.rsplit('/',1)[-1] in omitted
        evidence.append({'eid':r['eid'],'canonical_id':cid,'canonical_object_sha256':sha_obj(obj),
                         'physical_ledger_path':b['ledger_file'],'physical_first_line':b['ledger_first_line'],
                         'physical_last_line':b['ledger_last_line'],'physical_file_sha256':physical[b['ledger_file']]['sha256'],
                         'physical_file_size':physical[b['ledger_file']]['size'],
                         'historical_canonical_locator':row['source_record'],
                         'aggregate_attachment':'Explicitly listed in NOT_ATTACHED.tsv',
                         'verification':'Exact ledger/cache/route object equality; physical file matches MANIFEST size and SHA256',
                         'inherited_check_count':len(r.get('inherited_checks',[])),
                         'certification_boundary':'Mechanical identity and integrity only; no proof certification',
                         'physical_verified_at_utc':verified_at})
    assert {row['canonical_id'] for row in evidence}==set(out)
    write_tsv(evidence_path,evidence)
    rounds.append({'verified_at_utc':verified_at,'newly_verified_count':len(new),
                   'canonical_ids':sorted(new),
                   'scope':'Exact physical ledger object and line verification for these newly authored identities only; prior object checks retained without repetition.'})
    combined_files={row['path']:row for row in old_report.get('physical_files',[])}
    combined_files.update(physical)
    report={'verified_at_utc':verified_at,
            'authored_routes_source_verified':len(evidence),'physical_files':list(combined_files.values()),
            'preserved_previous_count':len(previous),'newly_verified_count':len(new),
            'verification_rounds':rounds,
            'source_manifest_sha256':sha_file(SOURCE/'MANIFEST.tsv'),
            'raw_source_text_exported':False,'new_proof_checks':0,'historical_checks_promoted':0}
    report_path.write_text(json.dumps(report,indent=2)+'\n')

def partial_receipt(docs,out):
    """Preserve a coherent partial boundary without editing the umbrella."""
    status=json.loads((DEST/(PREFIX+'_status.json')).read_text())
    verification=json.loads((DEST/(PREFIX+'_source_verification.json')).read_text())
    evidence=read_tsv(DEST/(PREFIX+'_source_evidence.tsv'))
    assert verification['authored_routes_source_verified']==len(out)==len(evidence)
    assert {r['canonical_id'] for r in evidence}==set(out)
    baseline=json.loads((RECORDS/'VOL_III_D_SCHEMES_dossier_cote161_2_summary_refresh.json').read_text())['authored_route_files']
    assert len(baseline)==38 and len(already_routed())==4446
    for r in baseline:assert sha_file(BASE/'deliverables'/r['path'])==r['sha256']
    assert not already_routed().intersection(out)
    receipt={'saved_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
             'status':'Own cohort audit; excluded from cumulative overlay until publish',
             'cohort_total':58,'authored_and_physically_verified':len(out),
             'authored_categories':status['read_counts'],'primary_volumes':status['volumes'],
             'unhandled_ids':status['unread_records'],'prior_complete_records':4446,
             'prior_complete_tables':38,'prior_table_hashes_unchanged':True,
             'protected_tables':baseline,'current_worker':WHO,
             'new_proof_checks':0,'new_same_relations':0,'historical_checks_promoted':0,
             'central_mutations':0,'source_manifest_sha256':verification['source_manifest_sha256']}
    (DEST/(PREFIX+'_partial_receipt.json')).write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
    return receipt


def publish_complete(docs,out):
    """Publish complete authored audit tables; never apply a central overlay."""
    status=json.loads((DEST/(PREFIX+'_status.json')).read_text())
    verification=json.loads((DEST/(PREFIX+'_source_verification.json')).read_text())
    evidence={r['canonical_id']:r for r in read_tsv(DEST/(PREFIX+'_source_evidence.tsv'))}
    assert status['complete'] and status['total_read_records']==len(out)==58
    assert set(out)==set(evidence)==set(targets(docs))
    assert verification['authored_routes_source_verified']==len(out)
    for cid,row in out.items():
        assert evidence[cid]['eid']==row['eid']==docs[cid]['eid']
        assert evidence[cid]['canonical_object_sha256']==row['canonical_object_sha256']==sha_obj(docs[cid]['dossier_record'])
    baseline=json.loads((RECORDS/'VOL_III_D_SCHEMES_dossier_cote161_2_summary_refresh.json').read_text())['authored_route_files']
    assert len(baseline)==38 and len(already_routed())==4446
    assert not already_routed().intersection(out)
    def protect_prior():
        for item in baseline:
            assert sha_file(BASE/'deliverables'/item['path'])==item['sha256'],item['path']
    protect_prior()
    suffixes=['_routes.tsv','_scope.tsv','_status.json','_source_evidence.tsv','_source_verification.json']
    for suffix in suffixes:
        (RECORDS/(PREFIX+suffix)).write_bytes((DEST/(PREFIX+suffix)).read_bytes())
    summary_path=RECORDS/'VOL_III_D_SCHEMES_dossier_route_summary.json'
    before_summary=sha_file(summary_path)
    route_paths=[BASE/'deliverables'/r['path'] for r in baseline]+[RECORDS/(PREFIX+'_routes.tsv')]
    cumulative_paths=route_paths+[summary_path,RECORDS/'VOL_III_D_SCHEMES_dossier_coverage.tsv',RECORDS/'VOL_III_D_SCHEMES_dossier_declared_relations.tsv']
    umbrella=BASE/'checks/code/VOL_III_D_SCHEMES_dossier_routes.py'
    def rebuild():
        subprocess.run([sys.executable,str(umbrella)],check=True,capture_output=True,text=True)
        protect_prior()
        assert sha_file(RECORDS/(PREFIX+'_routes.tsv'))==sha_file(DEST/(PREFIX+'_routes.tsv'))
        return {str(p.relative_to(BASE/'deliverables')):sha_file(p) for p in cumulative_paths}
    first=rebuild();second=rebuild()
    assert first==second,'Own audit builder is not idempotent'
    all_routes={};seen_eids=set();inputs=[]
    for path in sorted(RECORDS.glob('VOL_III_D_SCHEMES_dossier*.tsv')):
        rows=read_tsv(path)
        if not rows:continue
        fields=set(rows[0])
        if not {'eid','volume'}<=fields or not ({'routing_judgment','content_comparison'}&fields):continue
        inputs.append({'path':str(path.relative_to(BASE/'deliverables')),'rows':len(rows),'sha256':sha_file(path)})
        for row in rows:
            cid=row['canonical_id']
            assert cid not in all_routes and row['eid'] not in seen_eids
            assert cid in docs and docs[cid]['eid']==row['eid']
            assert sha_obj(docs[cid]['dossier_record'])==row['canonical_object_sha256']
            kinds=[kind for kind in ('claim','item','problem') if kind+'s.json' in docs[cid]['entry']['statement_at']]
            assert len(kinds)==1 and (not row.get('category') or row['category']==kinds[0])
            all_routes[cid]={**row,'category':kinds[0]};seen_eids.add(row['eid'])
    assert len(inputs)==39 and len(all_routes)==4504 and set(out)<=set(all_routes)
    counts=dict(collections.Counter(r['category'] for r in all_routes.values()))
    volumes=dict(collections.Counter(r['volume'] for r in all_routes.values()))
    assert counts=={'claim':2026,'item':1786,'problem':692}
    summary=json.loads(summary_path.read_text())
    assert summary['substantively_reviewed_records']==4504
    assert summary['substantively_routed_claims']==counts['claim']
    assert summary['substantively_compared_items']==counts['item']
    assert summary['substantively_compared_problems']==counts['problem']
    assert summary['reviewed_record_volumes']==volumes
    assert summary['mathematical_same_relations_created']==summary['proof_checks_created']==summary['historical_checks_promoted']==0
    remaining={kind:sum(kind+'s.json' in r['entry']['statement_at'] for cid,r in docs.items() if cid not in all_routes) for kind in ('claim','item','problem')}
    assert remaining=={'claim':0,'item':58,'problem':13}
    refreshed={'updated_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
               'summary_before_sha256':before_summary,'summary_after_sha256':sha_file(summary_path),
               'authored_route_files':inputs,'distinct_authored_records':len(all_routes),
               'categories':counts,'volumes':volumes,'new_family_records':len(out),
               'new_family_overlap_with_other_tables':0,'all_route_cache_object_hashes_match':True,
               'umbrella_two_run_idempotence':True,'all_prior_38_tables_byte_unchanged':True,
               'remaining_mathematical_objects':remaining,'separate_bibliographic_apparatus':908,
               'central_inventory_edited':False,'check_events_edited':False,
               'historical_checks_promoted':0,'new_mathematical_same_relations':0,
               'reviewer':WHO,
               'scope':'Recount and deterministic rebuild of individually authored full-object judgments; no central application or additional mathematical credit.'}
    (RECORDS/(PREFIX+'_summary_refresh.json')).write_text(json.dumps(refreshed,indent=2,ensure_ascii=False)+'\n')
    handoff="# Cote 161-6: complete residual claim, item and problem routing handoff\n\n## Exact cohort, source evidence and reading limits\n\nThis cohort contains **58 previously uncaptured canonical objects: 34 claims, 8 items and 16 problems**, selected against the sealed **38-table, 4,446-identity** boundary. The exact identities are **C-SA23-misc-040–060 and C-SA23-misc-062–074**, **SA23-1201–1208**, and **MP-SA23-260–275**. Claim 061 was already captured through the spaces001/EGA routing and is not recreated. Each complete item, claim and independent problem was read, including all quotations, cancellation states, earlier and revised fates, references and historical checking limits. A linked claim never substitutes for reading its item or problem.\n\nPrimary homes are **IV.B 42, III.D 10 and II 6**. The real polyhedral, ribbon-graph and surface-topology material belongs to IV.B; the cyclotomic algebra, finite-etale torsors and arithmetic configuration programme remain III.D; frame coproducts and functor-topos constructions belong to II. Supporting general group-set calculations remain identifiable within the explicit polyhedral or graph programme. No blanket subject decision is made from the folder name.\n\nAll **58 exact physical canonical blocks** were verified, in three incremental rounds of **25, 19 and 14**, ending **2026-11-30 05:18:01 UTC**. The source carrier is `RESULTS_LEDGER_20261128/results/OTHER_other_sources_notes_papers_outside_results.tex`, **123,860,097 bytes**, SHA256 **bf8eea38870b9e758f1eb264e77607cf8a951f283067f1c7873cdb78646e0b8b**; MANIFEST SHA256 is **94bb2e411b47b1ee9a7ca4abcd7e305844a9e9aedd350ce23a9dc87160785dd6**. The evidence table records each EID, canonical-object hash and exact ledger interval. Problem source coordinates explicitly described as coarse whole-leaf bounds remain coarse: physical canonical-block verification does not narrow the archival issue locator.\n\nThe current work verifies fidelity to the attached canonical ledger and authors scope judgments. It does not rerun the earlier quotient-field or permutation certificates, reopen every archive image, or read each original publication mentioned by the canonical objects. Historical claims that all 28 supplied leaves were read belong to that earlier worker and date. Source status such as proved-there, false-as-stated, or open-on-pages is preserved as historical source metadata. This cohort creates **zero proof events, zero mathematical same relations and zero promotions of historical checks**. Raw source extracts remain outside deliverables.\n\n## Euclidean caps, incidence and symmetry\n\nItem 1201 and claims 040–048 and 056 separate the real positive-definite dimension-three construction from unformulated non-Euclidean extensions. An ordered orthonormal pair extends uniquely to a positive frame. The full orthogonal stabilizer has two elements; the source's double-transitivity wording is not modern two-transitivity. Equal-chord equations retain their nondegenerate angular range, with the collapsed endpoint excluded.\n\nTwelve distinct icosahedral vertices can be correct while the stated latitude-circle centre and radius are wrong. The latitude centre is the axial projection and its radius is the tangent-plane radius; the displayed four-times-sine-squared expression is a squared chord length. The dihedral cap stabilizer and cyclic rotational stabilizer must likewise remain distinct. The semidirect notation needs the appropriate rotational subgroup.\n\nThe six-image neighboring-cap rotation has a later complete certificate, while the source calculation itself ends unfinished and omits the rotation acting on the final vector term. The exact place of a proof omission is preserved without guessing its historical cause. The fourth listed face family has a definitely transcribed i-minus-1 index that fails, with i-minus-2 an editorial repair; this is not an undecided i-minus-1 versus i-minus-2 ink reading. Correct global counts do not validate the incorrect local family.\n\nThe rotation subgroup has order 60 and the full group order 120. Simple transitivity on directed edges or ordered triangular frames is different from a claim about two-transitivity on vertices. Antipodal inversion is a graph automorphism, so all abstract graph automorphisms cannot lie in the rotation subgroup. The coherent cyclic-order condition recovers the orientation-preserving subgroup. The tangent-circle bundle quotient by C5 has fifth-power transition functions; that real circle-bundle observation is not automatically a group-scheme assertion at characteristic 5.\n\nProblems 260–262 and 266 independently preserve the deferred identities, answered edge/face/frame checks, a cancelled propagation shortcut, and exploratory angle trials. A deleted verify request replaced by a statement to note is an answered drafting flag. Repairing incidence propagation does not fix the wrong full-group symbol. The failed sixty-degree trial and impossible angle inequality are local arithmetic diagnostics, not newly open conjectures. No unique correction of every incomplete inequality or theta symbol is claimed.\n\n## III.D cyclotomic algebra and arithmetic configuration gates\n\nItem 1202, claims 049–052 and problems 264–265 concern the primitive fifth-root algebra over Z[1/5]. Its rank-four finite-etale torsor under C4 and its inversion-fixed rank-two quadratic subalgebra have distinct statements. The latter uses a coefficient calculation valid in characteristic 2; averaging by 2 is unnecessary. The radical formula, by contrast, requires 2 invertible. The correct later expansion and coefficient equations remain separate from an earlier inconsistent uncertain-sign display.\n\nThe trace, conjugate, norm and discriminant identities are ordinary algebraic consequences within the specified coefficient ring. The unfinished norm on scan 015 has a short later completion without changing the original trailing equals sign. The source question concerning invariants is answered on the same sheet and should not appear as a current open problem. Stacks tag 03PK and the inherited reference to the proof of 59.28.1 are retained as prior comparators, not represented as newly opened literature.\n\nAn ordinary faithfully flat form of mu_n cannot be etale at a prime dividing n. This exact obstruction does not identify the undefined symbol T or refute every alternative construction the author might have intended by twisting. The source's incomplete formulation remains explicit, with its medium confidence rather than a fabricated complete assertion.\n\nItem 1205 and claims 058–059 retain primary III.D placement for arithmetic existence, local SO-conjugacy and finite-etale A5 isotropy of an icosahedral configuration. The configuration functor, quadratic-form assumptions and base hypotheses are still missing. The displayed base Z[1/4] does not supply 1/5. Valid identities using the quadratic parameter do not repair that base automatically; polar factors also depend on whether the pairing is B or B/2 and on invertibility of 2.\n\nThe inherited literature comparisons have precise limits. Esquisse section 4 continues the programme. Ji's section 3.1 coordinate model excludes 2 and 5, while section 3.3 does not settle the singular cases. Liedtke–Satriano 4.7/5.2 concern specified linearly reductive or already locally conjugate group schemes. None is an exact proof of the whole unformulated arithmetic configuration claim. The real Euclidean construction remains IV.B support and cannot be used to suppress these scheme-theoretic gates.\n\n## Ordinary group actions and the graph-coset packets\n\nItem 1204 and claims 054–055 and 057 use ordinary homogeneous sets in the polyhedral programme. Evaluation at the identity coset identifies equivariant maps with fixed points without a finite-group hypothesis. The five-object action identifies the indicated group with A5 only under its explicit faithfulness assumption. The cyclic-group example shows that faithfulness cannot simply be removed. The separate lift on the thirty-to-fifteen-object diagram remains unidentified; the normalizer margin is not a proof of its existence.\n\nRight-translation well-definedness uses a subgroup inclusion; invertibility uses the normalizer condition. An unrestricted normalizer-intersection identity is false, but the nearby C2-in-V4-in-A5 specialization satisfies it. Because the intended H-prime is incompletely identified, the old unconditional refutation must remain qualified. Problem 267 preserves that distinction independently of the item and claims.\n\nItem 1208, claims 072–074 and problem 275 concern graph permutations, reversal and endpoints. Generic graph automorphisms are compatible vertex/dart permutations preserving incidence and reversal, not an unqualified product of permutation groups. The isolated-vertex and isolated-circular-edge case has the separate wreath-product formula. The uncertain prime in a generic product notation is not decoded.\n\nThe entire loop branch on scan 033:34–57 is cancelled. Its modern coset reconstruction needs H contained in H-prime, a nontrivial order-two normalizer coset lying in H-prime, and trivial core of H for faithfulness. Order two of the quotient coset is not necessarily order two of a chosen representative. The reconstructed result is not a live completed proof on the source page.\n\nFor the final endpoint map, dart and vertex stabilizers must be typed consistently. Injectivity is equivalent to the specified conjugate intersection being H; one inclusion is automatic, and the source stops at the nontrivial one. Nonloops need the further representative-outside-H-prime condition. The swapped local labels and the correct final quotient map remain separately visible.\n\n## II frame coproduct and functor-topos constructions\n\nItem 1203, claim 053 and problem 263 distinguish generated product-site coverage from a one-step independent-coordinate-grid refinement. The latter fails even for the real plane. The conditional frame universal map depends on separation and a sufficient coverage relation, but the transcribed axiom ends unfinished. A cancelled arbitrary-join argument cannot establish the unrestricted coproduct construction.\n\nThe three source layers differ: scan 013 contains the incomplete axiom; scan 014 is wholly cancelled, including its question and conclusion; scan 016 has a cancelled upper block but a surviving finite-meet portion. Lafforgue pages 47–48 supply the inherited generated-coverage framework, and D11-6201 identifies the local grid gap. Neither gives evidence why the author cancelled those passages, nor ties the deletion to later local-compactness theory.\n\nItem 1206, claim 060 and problem 268 concern small C, a Grothendieck topos E and the functor topos on C opposite. The inverse-image and direct-image operations retain their variance and adjunction. Right Kan extension and pointwise direct image commute under the stated limit-preservation argument. The generated product-site comparison is a precise later theorem. The source block on scan 023 is wholly deleted, and the merged old claim 061 remains captured elsewhere rather than duplicated. Cancelled verification is not a live open theorem or a proof printed on that sheet.\n\n## Ribbon neighborhoods, surface topology and exact later results\n\nItem 1207, claims 062–071 and problems 269–274 have IV.B scope. The oriented regular-neighborhood theorem assumes a finite tame graph, cyclic orders of darts and orientation-preserving extensions. The classification relative to a labeled graph retains finite type and requires every surface component to meet the graph. Complementary components require their incident boundary subsets, genus and punctures; abstract graph data alone do not determine the surface.\n\nThe boundary count uses b1 plus b0 minus twice total neighborhood genus. The two ribbon structures on a bouquet distinguish boundary counts at fixed graph Betti number. For gluing surface pieces, the total genus also includes the cycle rank of the incidence graph; two annuli glued along both boundaries give a matching obstruction to the tentative simple sum. These mathematical corrections do not explain why the author left a marginal question unresolved.\n\nA mapping-class orbit/stabilizer description is formal once conventions are fixed and does not identify the group with unrestricted Out of the fundamental group. Orientation matters even for a closed torus, while boundary and puncture versions need peripheral data. For a connected graph in a closed oriented aspherical surface, surjectivity on fundamental groups gives the recorded trivial-stabilizer conclusion through the homotopy-to-isotopy input. The disc-complement shorthand fails unchanged for an open-annulus core; that does not refute the correctly scoped closed-surface result.\n\nThe exact later graph-isotopy criterion cited in Colin–de Mesmay, arXiv Theorem 14 page 14, includes the finite graph, compact oriented ambient surface, componentwise homotopy and given orientation-preserving ambient congruence. Disconnected graphs remain included under those hypotheses. The original Ladegaillerie paper was not directly opened in the canonical run. Esquisse's retrospective publication-delay account does not date these individual leaves and is not treated as a neutral judgment of the people involved.\n\nThe boundary-permutation formula needs a composition convention. The problem object's genus-zero criterion explicitly treats connected components with edges; isolated-component conventions cannot be silently erased. The first transcribed S1 remains an ink-dependent target ambiguity, independently of the true later circle-isotopy parenthesis.\n\nThe embedding-space long exact sequence requires a local-extension/principal-bundle theorem, not merely a quotient of sets. The inherited Yagasaki 2000 Theorem 1.1 and Corollary 1.1 provide the compact-subpolyhedron, proper-embedding and compact-open framework; later component classifications have exceptions. The manuscript alone gives no fibration proof and retains an uncertain homotopy index. These are precise later resolutions with historical access limits, not newly proved results of this audit.\n\n## Reproduction and cumulative boundary\n\nAll **38 prior route tables and 4,446 identities** remain byte-identical. Two deterministic umbrella runs and an independent category/EID/object-hash recount establish **39 tables and 4,504 identities: 2,026 claims, 1,786 items and 692 problems**. This completes the canonical claim-object reading queue; it does not certify every mathematical statement inside those claims.\n\nCumulative primary homes are **III.D 3,079; III.C 478; III.A 206; II 446; III.B 181; IV.A 4; IV.B 98; outside the supplied series 12**. Remaining mathematical/editorial objects are **0 claims, 58 items and 13 problems**, total **71**, plus **908 separate bibliographic/apparatus identities**. No complete identity is dropped because a related broader container exists.\n\nReproduce with `python checks/code/VOL_III_D_SCHEMES_dossier_cote161_6_routes.py --verify-source --publish`. Parent alone reviews and applies `python checks/code/VOL_III_D_SCHEMES_apply_dossier_routes.py --apply`, coordinated with central paper integration. This worker has not changed central inventory, proof-check events or same relations. Later incomplete cohorts remain nested and excluded from the cumulative overlay until separately sealed.\n"+"\nCurrent worker: "+WHO+".\n"
    (RECORDS/(PREFIX+'_handoff.md')).write_text(handoff)
    files=[RECORDS/(PREFIX+s) for s in suffixes+['_handoff.md','_summary_refresh.json']]
    files.extend([summary_path,Path(__file__),umbrella])
    receipt={'completed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
             'complete_source_routing':True,'read_records':len(out),'read_categories':status['read_counts'],
             'primary_volumes':status['volumes'],'physical_blocks_verified':len(evidence),
             'verification_round_sizes':[r['newly_verified_count'] for r in verification['verification_rounds']],
             'remaining_family_reads':0,'prior_route_tables':38,'prior_routes_preserved':4446,
             'all_prior_route_tables_byte_unchanged':True,'cumulative_summary_updated':True,
             'cumulative_completed_routes':4504,'cumulative_categories':counts,'cumulative_primary_volumes':volumes,
             'remaining_mathematical_objects':remaining,'separate_bibliographic_apparatus':908,
             'umbrella_two_run_idempotence':True,'all_route_cache_object_hashes_match':True,
             'overlay_ready':True,'central_overlay_applied':False,'new_proof_events':0,
             'new_mathematical_same_relations':0,'historical_checks_promoted':0,'central_writes':False,
             'raw_source_exported':False,'current_worker':WHO,
             'source_manifest_sha256':verification['source_manifest_sha256'],
             'physical_files':verification['physical_files'],
             'artifacts':{str(p.relative_to(BASE/'deliverables')):sha_file(p) for p in files}}
    (RECORDS/(PREFIX+'_completion_receipt.json')).write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
    return receipt

def main():
    p=argparse.ArgumentParser();p.add_argument('--verify-source',action='store_true');p.add_argument('--receipt',action='store_true');p.add_argument('--publish',action='store_true',help='Publish the complete own audit; no central writes.');args=p.parse_args()
    DEST.mkdir(parents=True,exist_ok=True);docs={}
    for line in CACHE.open():
        r=json.loads(line)
        if 'dossier_record' in r:docs[r['dossier_record']['id']]=r
    out=build_cote161_6_routes(docs)
    if args.verify_source:verify_source(docs,out)
    if args.receipt:partial_receipt(docs,out)
    if args.publish:publish_complete(docs,out)
    print(json.dumps({'read_records':len(out),'categories':dict(collections.Counter(r['category'] for r in out.values())),'complete':len(out)==58,'partial_outputs_directory':str(DEST)}))

if __name__=='__main__':main()

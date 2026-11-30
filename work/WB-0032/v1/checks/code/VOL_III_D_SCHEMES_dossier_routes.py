#!/usr/bin/env python3
"""Rebuild original dossier-routing audits without exporting canonical source text.

The manual rows below are judgments after reading the actual canonical mathematical
fields, including later corrections.  The script performs joins only.  It never
infers mathematical equality, proof correctness, or a completed literature check.
Raw canonical records stay in work/ledger_cache, outside the deliverables.
"""
from __future__ import annotations

import argparse
import collections
import csv
import hashlib
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
DEST = BASE / 'records/inventory_work'
CACHE = BASE / 'work/ledger_cache/VOL_III_D_SCHEMES_source_records.jsonl'
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed by runtime'
DATE = '2026-11-29'

# number | volume | cluster | role | original routing judgment | exact proposed
# published locator (where available) | remaining gate.  A proposed locator is
# not represented as a fresh opening of its primary source.
MANUAL = r'''
001|III.D|Jouanolou differentials|published claim with reading gate|Keep the reduced quotient criterion distinct from its ill-typed differential argument; credit Jouanolou.|Jouanolou 1963 Etude, printed Tor criterion on cote22/002; Stacks 07EK is only a comparison|Recover the repeated quotient argument and compare all infinite-differential hypotheses with the original proof.
002|III.D|Jouanolou differentials|published background candidate|Keep the analytic, locality, and separated-module corollaries separate; their finiteness assumptions differ.|Jouanolou 1963 Etude, three corollaries on cote22/002|Open exact offprint and predecessor corollaries; neither an unrestricted freeness criterion nor a new theorem is certified.
003|III.D|Jouanolou differentials|compound unresolved comparison|Separate the finite-type Jacobian case from the unrestricted regular-group-scheme application; the later status corrects the marginal attribution.|Jouanolou 1963 Etude, Propositions 2 and 3; Stacks 07EK only supports a bounded comparison|Determine the group-scheme finiteness convention and compare the full regular-ring assertion.
004|III.D|Jouanolou differentials|published claim with reconstruction|The semifinite-module argument is a bounded completion statement; the missing differential symbol is a reading issue.|Jouanolou 1963 Etude, completion lemma and corollary on cote22/003|Verify extension of derivations into finite complete modules and the precise conormal map.
005|III.D|Jouanolou differentials|published background candidate|Retain separate analytic and power-series hypotheses; fraction fields mean fractions of the multivariable power-series ring.|Stacks 07EK and 07NQ; Jouanolou 1963 Etude on cote22/003|Compare each analytic case, rather than treating the geometric-regularity references as a blanket exact match.
006|III.C|Valued function fields|known claim and historical question|Place the one-variable C1 assertion with curves and function fields; the alleged gap in Lang is a different historical claim.|Lang 1952, Annals of Mathematics 55, pp.373-390|Find the exact theorem and alleged proof gap; modern truth of C1 does not settle the historical criticism.
007|III.D|Jouanolou differentials|compound unresolved comparison|The finite inclusion argument is a repair candidate; the source's general theorem has not been refuted under every printed hypothesis.|Jouanolou 1963 Etude on cote22/003-004|Check the whole theorem or exhibit a counterexample satisfying its actual hypotheses; do not retain the superseded blanket refutation.
008|III.D|Jouanolou differentials|published background with unresolved application|Credit the normalization criterion to Nagata; retain separability of the generic formal fibre and isolate the Hopf application.|Nagata, Local Rings (1962), exact locator still needed|Verify the exact Japanese criterion and determine the additional hypotheses for regular Hopf algebras.
009|III.D|Cotangent sequences|published background candidate|Keep the separable and characteristic-p cotangent sequences separate, including the finite-generation condition used for a converse.|Jouanolou 1963 Differentielles, cote22/006-007; Stacks 00TH comparison|Match both left-exact sequences and distinguish formal unramifiedness from finite-type unramifiedness.
010|III.D|Cotangent sequences|published background candidate|The characteristic-p residue conditions are indispensable; zero differentials alone do not imply algebraicity of a perfect extension.|Jouanolou 1963 Differentielles, cote22/007|Compare the full residue-field hypotheses and the reduction needed for absolute flatness.
011|III.D|Cotangent sequences|known algebraic deduction candidate|Separate the elementary equal-rank finite-module argument from its two differential dimension formulas.|Jouanolou 1963 Differentielles, cote22/007-008|Read the exact cotangent-sequence hypotheses before treating the whole compound assertion as established.
012|III.D|Cotangent sequences|published claim with reading gate|The residue extension is reversed in the supplied text; the intended projective-dimension bound is a reconstructed statement.|Jouanolou 1963 Differentielles, cote22/008|Match the corrected transitivity resolution and resolve the printed field-order anomaly without altering the transcription.
013|III.D|Cotangent sequences|known algebraic deduction candidate|Ordinary and separated differential modules share the required residue datum; they need not coincide as modules.|Jouanolou 1963 Differentielles, cote22/008; Stacks 07EK comparison|Compare the exact separability, finite residual rank, and regularity hypotheses.
014|III.D|Topological formal smoothness|archival result needing exact formulation|The inverse-limit criterion requires closed ideals and complete separated topologies; the missing opening cannot be invented.|Stacks 00DV, Lemma 10.20.1(9)-(11), supporting nilpotent devissage only|Recover the full surrounding hypotheses and write or match the complete topological criterion.
015|III.D|Products and flatness|known result candidate|This is the finitely presented tensor-to-product isomorphism; finite generation alone supplies only surjectivity.|Stacks 059H, Propositions 10.89.2-3|Read the exact proposition before a same relation; no documentary priority follows from its present publication.
016|III.D|Products and flatness|known result with elementary consequence|Chase's coherent-ring theorem supplies the product case; a countable split inverse limit is then a product of projective kernels.|Chase 1960, product-flatness theorem, exact theorem number pending|Match the exact Chase statement and preserve the countable cofinality and noncanonical splittings.
017|III.D|Topological formal smoothness|literal counterexample and unfinished repair|The dual-number quotient refutes the B/C version as written; replacing B by C remains a candidate reconstruction.|Stacks 07NQ is a neighboring formal-smoothness result|Compare all hypotheses of the proposed replacement and write a complete repaired theorem, not merely a symbol swap.
018|III.D|Topological formal smoothness|compound background and editorial history|The broad draft Cohen-algebra definition, uniqueness up to nonunique isomorphism, and local fibre criterion are distinct claims.|Stacks 07NQ; EGA 0_IV 19|Treat completed-base-change and broad topological uniqueness separately from the local noetherian theorem.
019|III.D|Topological formal smoothness|source question addressed by research|SA23 A16 addresses the noetherian complete adic lifting formulation; the undefined property P leaves the broader archival question separate.|Stacks, Lemma 15.41.6, complete-local existence|Read A16's full proof for publication and state the remaining nonlocal preadmissible and documentary limits.
020|III.D|Topological formal smoothness|known result candidate|The noetherian local equivalence uses maximal-ideal topologies; it is not an equivalence with discrete formal smoothness.|Stacks 07NQ and 07EK, Lemmas 15.41.1 and 15.41.5; EGA 0_IV 19|Read both exact primary statements and retain the topology in every use.
021|III.D|Power-series differentials|source question addressed by research|SA23 A04 and A08 distinguish characteristic-zero failure from the sharp characteristic-p criterion.|SA23 A04 and A08; Stacks 00TH and 0593 as inputs|Complete current proof and literature review of the research statements; do not call all noetherian regular algebras discretely smooth.
022|III.D|Power-series differentials|source formulation corrected by research|The later A08/A09 status corrects finite relative p-basis to the required absolute p-degree and separability conditions.|SA23 A08 and A09|Print the counterexample and exact repaired criterion; the earlier modern_statement field is not the final assessment.
023|III.D|Power-series differentials|archival result strengthened by research|The archival nonsplitting assertion is narrower than A06 nonprojectivity; preserve that distinction.|SA23 A06; Stacks 00TH as an input|Write the finite-support argument and compare the stronger conclusion without merging the two statements.
024|III.D|Bad loci|source question refuted in unrestricted form|The infinite-cusp example attacks the unrestricted noetherian openness assertion; it says nothing definitive about unspecified good rings.|SA23 A10-A11; Stacks 00R8 for finite-presentation repair|Recheck the noetherian example and publish the exact positive and negative hypotheses.
025|III.D|Bad loci|source question refuted in unrestricted form|Frobenius of the same cusp ring transfers its nonopen regular locus to a nonopen flat locus.|SA23 A10 and A12; Kunz's theorem, Stacks 0EC0; Stacks 00R8 repair|Recheck the example and the Kunz application; leave the undefined good-ring qualification separate.
026|III.D|Inseparable differential descent|archival counterexample needing comparison|The kernel can be nonzero and not descend even though the intersection of pth-power fields has the expected value.|EGA 0_IV 22.5.10(i)|Read the exact printed example and compare coefficient fields and both archival variants before deduplication.
027|III.C|Valued function fields|compound background with missing context|Trace, norm, divisor and idele formulas belong with function fields; no-defect hypotheses and the missing preceding formulas are retained.|Stacks, Section 31.18 and Lemma 31.18.2, norm-law clause only|Identify the reused typescript and verify its valuation hypotheses; the norm tag does not cover all repartition assertions.
028|III.D|Adjunction and discriminants|classical deduction needing exact conventions|The determinant formula is an adjunction calculation in the quotient projective-bundle convention; triviality over the base is an extra issue.|Stacks 06BB, conormal exactness; Euler sequence and determinant calculation|Match the complete bundle formula and distinguish the smooth differential line from the regular-immersion dualizing line.
029|III.C|Elliptic schemes|classical deduction candidate|The weight-six cubic equation belongs with elliptic schemes; the section is needed to descend the equality of pulled-back lines.|Stacks 072T, Lemma 105.6.1, weights 2 and 3|Compare the exact line-bundle convention; this is not the discriminant's weight-twelve assertion.
030|III.D|Adjunction and discriminants|archival error addressed by research|The coefficient degree and determinant character are different exponents; the integral discriminant is essential in small characteristic.|Buse-Jouanolou, arXiv:1210.4697, Propositions 4.7 and 4.13; Demazure 2012, section 5|Read the exact published integral normalization and recheck the geo-E examples and relative line formula.
031|III.D|Infinitesimal deformation context|unidentified source fragment|Keep the Maurer-Cartan linearization as deformation context; the unidentified reused page lacks the coordinate identity needed for its exact sign.|No exact source identified|Recover the omitted formula and author before making a claim of exact publication identity; adjacent derived/de Rham subject links do not make it a new theorem.
032|III.D|Infinitesimal algebra|elementary correction requiring complete statement|The commuting logarithm formula has an explicit dual-number refutation as printed; retain complete topological convergence conditions in its repair.|No exact full topological formulation identified|Print a complete convergence proof or find the exact formulation; finite coefficient checks alone do not prove it.
033|III.D|Infinitesimal algebra|compound classical result and correction|Primitive/group-like correspondence uses nilpotence and completion; exp(x)-1 need not itself be primitive.|Cartier 1956 Exposes 2 and 3, exact comparison needed|Separate the valid correspondence from the wrong target and compare every relative scalar-extension hypothesis.
034|III.D|Infinitesimal algebra|classical result with missing-hypothesis counterexample|Flat or pure base change of primitives and connected Hopf reconstruction are different claims; absence of rational group-likes does not imply connectedness.|Cartier Expose 2, HA3; Expose 3, Proposition 8; Loday 2008, Theorem 4.1.3, p.56|Read full reconstruction and preserve connected exhaustive filtration; Cartier Proposition 8 alone proves only injectivity.
035|III.D|Infinitesimal algebra|classical deduction candidate|Globally nilpotent operators over a rational algebra permit the polynomial exp/log argument; no characteristic-p extension is implicit.|van den Essen 2000, Proposition 2.1.3, proposed predecessor|Read the original predecessor or supply the short polynomial proof with its exact hypotheses.
036|III.D|Infinitesimal algebra|type correction and bounded base change|The special fibre is the original algebra; exchanging Hom with tensor needs the listed finiteness or projectivity assumptions.|Stacks 00RM, Lemma 10.131.12, and universal derivations|Check the coefficient ideal's finiteness and distinguish the current uncertain reading from the earlier unqualified transcription.
037|III.D|Jets and frames|missing-hypothesis counterexample|Finite locally free augmentation with free graded pieces need not be nilpotent, as the product algebra shows.|Stacks 04EW, Definition 37.2.1, definition only|Publish the counterexample and use nilpotence as an independent hypothesis in downstream constructions.
038|III.D|Jets and frames|archival construction needing precise representability|Local deformation identifications form a bitorsor; their local existence does not imply a global trivialization.|Stacks Weil restriction chapter; exact proposition pending|Specify the representing category and compare the local lifting argument under the corrected nilpotence assumption.
039|III.D|Jets and frames|classical construction with representability gate|Principal-parts evaluation and prolongation follow from restriction of scalars; formal limits are not automatically schemes.|EGA IV, principal parts; exact locator pending|Verify finite local freeness, graph orientation, and the scheme versus algebraic-space versus sheaf output.
040|III.D|Jets and frames|elementary action plus unfinished construction|The action on sections has a corrected source-target convention; cancelled algebra diagrams do not prove existence of a connection.|Explicit composition calculation; no exact published full construction matched|Use the corrected action and retain the unfinished global construction as an archival gate.
041|III.D|Jets and frames|elementary consequence|Compatibility with maps and products is a direct consequence of the defined section action.|No exact external publication claimed|Integrate the short naturality calculation into the jet statement rather than inventing a separate priority claim.
042|III.C|Inseparable curves|known example and unresolved overwritten question|The regular but geometrically singular curve is distinct from the overwritten two-coefficient constant-field question.|Stacks 038S, Example 33.12.7, specific field specialization|Compare arbitrary coefficient generality and resolve the first example's missing assumptions; do not merge the compound record with one example.
043|III.D|Infinitesimal algebra|compound corrections and known repairs|Formal unramifiedness, finite-type unramifiedness, etaleness, and faithfully flat equalizer descent require different hypotheses.|Stacks 023F, Amitsur exactness; Stacks 00RM, differentials|State each corrected clause and preserve the separate infinitesimal-diagonal counterexample.
044|III.D|Jets and frames|unidentified source fragment|Frame-change algebra survives, but the missing structure species and condition C prevent a unique representability theorem.|No exact source identified|Recover definitions or retain the bounded textual uncertainty; generic bundle citations do not resolve it.
045|III.D|Jets and frames|source question addressed by research|The geo-F results formulate pointed jets, effective descent, fixed order, and automatic finite order separately.|Kolar-Michor-Slovak 1993, sections 14.6 and 14.8, smooth-manifold analogue only; Palais-Terng 1977|Recheck all geo-F statements and proofs; do not equate the scheme theorem with the smooth-manifold analogue.
046|III.D|Paper II corrections|compound historical adjudication partly printed|Paper II treats local denominator and stalk failures, pullbacks, and Cartier coefficients; the record also includes a global total-fraction-ring assertion.|EGA IV 20.1.3-4, 20.1.8 and 21.2.9; Kleiman 1979, pp.203-204; Stacks 01X1 and 0EMG|Keep the global meromorphic-sections clause and the absence of a global downstream proof audit explicit; no whole-record same relation.
047|III.D|Unramified section descent|unresolved exact assertion|Dense-open plus thickening section gluing is not settled merely by invoking invariance of etale sites.|Stacks 00US and Rydh descent only provide neighboring frameworks|Prove or refute existence for the actual unramified and nonnoetherian scope; preserve schematic density and distinguish uniqueness.
048|III.D|Unramified section descent|unresolved exact assertion|A finite scheme epimorphism is stronger than a finite surjection; the integral/nonnoetherian extension is a separate question.|SGA 4 VIII 9.4 and Rydh descent are comparisons, not an exact match|Prove or refute the precise section equalizer and its proposed generalization; retain the source's epimorphism hypothesis.
049|III.D|Paper III regular immersions|compound source programme addressed by research|The positive Koszul replacement is Berthelot's published treatment; SA23 C1-C10 and D6 separate its valid content from overbroad filtered variants.|SGA 6 VII, Berthelot, pp.416-421: Definition 1.1, Proposition 1.3, Definition 1.4, 1.4.2-3, Proposition 1.5|Match Paper III's clauses without identifying the entire historical programme with one result; no attribution of Berthelot's publication to Grothendieck.
050|III.D|Paper II corrections|historical objection printed in precise parts|Paper II's subquotient example addresses both separation objections; the letter's chronology is additional historical content.|Paper II, example-nonseparated-subquotients|Retain the separate identity of the letter and its finite-B versus arbitrary-A distinction; no whole D6 equality.
051|III.D|Paper II corrections|historical objection printed in precise parts|The published immersion theorem survives; the unrestricted finitely presented algebra kernel assertion has a different counterexample.|EGA IV 16.1.5-6; Paper II immersion and infinite-kernel propositions|Keep the draft proof objection and final theorem distinct; no claim that Deligne refuted the final EGA proposition.
053|III.D|Paper I restoration|historical adjudication addressed by printed results|Paper I separates the nonlinear compactness failure from the restored lifting theorem; the historical record is not identical to either theorem.|EGA 0_IV 19.3.12; EGA IV4 corrections IV no.8, p.347; Paper I|Existing Paper I exact mapping is retained; no whole-record same relation or new proof event from this routing pass.
054|III.D|Homological algebra|known theorem with historical proof|Auslander-Buchsbaum is established background; Deligne's spectral-sequence proof is a distinct archived exposition with explicit predecessor credit.|Auslander-Buchsbaum formula; exact Stacks tag to be resolved|Read the precise known theorem and decide whether the alternate proof adds material warranting reproduction.
055|III.D|Pro-Tor and Cohen factorization|source assertion addressed by research|The relative two-module pro-Tor comparison is stronger than equality of inverse limits and broader than the cited single ingredient.|SA23 B1-1 to B1-3; Stacks 0911, Lemma 15.28.3; Stacks 07NN and 09Q9|Recheck the full relative proof, including uniform pro-zero indices and faithful-flat reflection.
056|III.D|Pro-Tor and Cohen factorization|known result candidate|Minimal Cohen factorization into a complete target is distinct from its comparison theorem, whose separable residue hypothesis must be retained.|Nasseh-Sather-Wagstaff, Fact 2.6(a); comparison clause (c); Avramov-Foxby-Herzog 1994|Open the exact publication and full parameter hypotheses; don't infer priority from the 1966 letter alone.
057|III.D|Algebraic field extensions|source question addressed by research|A chosen transfinite triangular presentation is the essential object; arbitrary presentations do not inherit its lifting property.|SA23 B2-1 to B2-3; Stacks 09Q9 as neighboring cotangent-complex background|Recheck the transfinite construction and compatible finite relations before printing the strongest statement.
058|III.D|Paper III regular immersions|known equivalences with source annotations|The noetherian local finite-module equivalences have proper-ideal and nonzero-module hypotheses; nonnoetherian versions split.|SA23 C7-C8; Stacks 0638 and 09Q9 comparisons|Match each Tor, graded, Ext and module clause separately to Paper III or an exact known theorem.
059|III.D|Prime avoidance|known variant candidate|The finite-family prime-avoidance variant carries Nagata credit; its auxiliary ideals and redundancy condition must remain.|Nagata, Local Rings (1962), exact locator pending|Locate the precise variant or give its short proof without a novelty claim.
060|III.D|Pro-Tor and Cohen factorization|source assertion addressed by research|Topological formal projectivity is not ordinary Ext vanishing; arbitrary test modules and uniform vanishing matter.|EGA 0_IV 19.2; SA23 B1-2 and B1-3|Match the topological definition and full equivalence, not merely the residue-field test.
061|III.D|Paper II corrections|compound historical adjudication partly printed|Paper II covers the sign, fraction-field differentials and completion inclusion; other dimension/locality corrections and Exalcotop suggestions remain distinct.|EGA IV4 corrections IV nos.6,9,12-14, pp.347-348; EGA III2 Liste 2 A|Recheck the dimension and local-prime-ring clauses and the unresolved 19.4.6-7 proof simplifications; preserve corrected page25 locator.
062|III.D|Scheme approximation|known theorem candidate|The global Zariski Main formulation includes the target hypotheses and finite-type meaning of quasi-finite.|EGA IV 8.12.3 and 18.12.13; Stacks, Lemma 37.43.3|Read the full qcqs-target theorem; 18.12.12 is a local step rather than the whole global statement.
063|III.D|Scheme approximation|unresolved exact comparison|The historical global approximation class differs from localization of a finitely presented algebra.|EGA IV limit methods; Rydh approximation, exact theorem pending|Match global algebra approximation and factorization, including qcqs and noetherian-base assumptions and the unfinished converse.
064|III.D|Scheme approximation|unresolved exact comparison|Normal approximation needs normality on the input side; geometric unibranchness is a different condition.|EGA IV and Rydh approximation, exact theorem pending|Recover the parenthetical statement and match the universally Japanese normalization argument globally.
065|III.D|Zero-dimensional schemes|classical compound statement|Affine Stone topology and reduced absolute flatness are local facts; a nonseparated global scheme need not be Hausdorff.|Stacks absolute-flatness results, exact tags pending|Match the locally ringed-space converse and quasi-separatedness qualifications; keep compact distinct from quasi-compact.
066|III.D|Etale comparison and descent|published theorem candidate|The four surjective covering classes act on all small-etale sheaves, a category distinct from arbitrary schemes or only finite covers.|SGA 4 VIII, Theorem 9.4, pp.410-412|Reopen the exact primary theorem and compare the four alternatives; the equalizer formula alone does not prove effectivity.
067|III.D|Etale comparison and descent|compound classical argument|Clopen detection and its field base-change invariance support comparison theory; the abelian-scheme extension diagram is conditional.|SGA 4 VIII, exact locator pending|Read the full h0 criterion and nonempty reflection condition; do not infer an unconditional abelian extension theorem.
068|III.D|Etale comparison and descent|classical criteria candidate|Faithfulness and full faithfulness of finite-etale pullback correspond to different clopen tests.|SGA 1 Galois categories; SGA 4 VIII, exact locators pending|Compare the internal-Hom proof and the locally noetherian component version; do not merge its two strengths.
069|III.D|Etale comparison and descent|unresolved exact comparison|For nonseparated etale schemes an equalizer may only be open, so finite-cover clopen criteria cannot be reused unchanged.|Rydh effective descent, exact universal-subtrusive theorem pending|Decide the proposed separatedness and submersiveness conditions in the actual all-etale category.
070|III.D|Etale comparison and descent|two known Artin results|The reused pages contain two distinct Artin results and separate handwriting; cancellation of a draft does not withdraw the published theorem.|SGA 4 IX 2.14(i), p.23; XII 6.2-6.3, pp.98-102|Read both full primary statements and retain bounded-below, nonnegative-cohomology, and degree-bound hypotheses; handwriting is claim097.
071|III.D|Dimension and normalization|literal counterexample with repair|The dimension-drop condition must avoid every relevant maximal-dimensional component, not merely one.|Principal ideal theorem and component dimension formula; exact tag pending|Print the ring counterexample and a precise corrected local criterion with all dimension hypotheses.
072|III.D|Dimension and normalization|textual error with incomplete repair|Elements in a prime vanish in the quotient, so the literal parameter claim fails; changing the ambient ring is a reconstruction.|System-of-parameters and prime-avoidance results, exact locator pending|Resolve the ambient-ring reading and the component/catenarity qualifications of the marginal equivalence.
073|II|Graded categorical fragments|unfinished definition|The cancelled shift-category draft contains no complete differential or triangulated theory.|No exact published formulation identified|Keep as historical notation context in the homotopy volume; do not turn it into a theorem or a modern open problem.
074|III.D|Dimension and normalization|known finite-map comparison candidate|Finite-map depth uses a minimum and support dimension a maximum; the converse Serre condition needs equal local dimensions.|Stacks 033P and depth under finite maps, exact lemma pending|Compare the full module statement and the equal-dimension converse; the cancelled unconditional converse is not retained.
075|III.D|Dimension and normalization|unresolved theorem with bad proof step|The cusp refutes the claimed codimension of the normalization quotient's support, but does not refute the normalization criterion itself.|S2-ification and finite normalization over quotients of regular rings; exact source pending|Find or prove the exact criterion and repair the open subset after controlling codimension one.
076|III.D|Local Lefschetz and parafactoriality|known core and unidentified margins|The dimension-four complete-intersection parafactorial core is identifiable; the broader pi1 and Picard arrows have missing qualifications.|SGA 2 XI 3.13, original p.132; XI 3.16-17, reprint pp.106-107|Match the exact core and retain the illegible locus/depth qualifications as separate gates.
077|III.D|Bad loci|conditional construction|The fibre-product calculation is not a completed example until a projective source with the required small non-CM locus is constructed.|Stacks 00RD gives neighboring CM-locus theory only|Supply an explicit suitable projective source and verify the complete geometry; normality alone does not close this gate.
078|III.D|Graded split extensions|source error addressed by research|Augmented composition is required for the kernel-generation equivalence; the identity-polynomial example detects its absence.|SA23 G3-G4; Stacks 00DV supplies only the nilpotent-generation mechanism|Recheck and print the corrected theorem; 027W was a discarded comparison, not a supporting result.
079|III.D|Graded split extensions|source assertion addressed by research|Section independence follows from a degree-lowering operator under augmented composition; flatness and projectivity use direct summands.|SA23 G3; Stacks 00H9 supplies module operations only|Keep the full arbitrary-module triangular proof and the missing-augmentation counterexample distinct from the supporting tags.
080|III.D|Graded split extensions|source error addressed by research|Equal Hilbert series detects an isomorphism only after the required surjectivity and finite-projective hypotheses.|SA23 G3-G4; Stacks 00NX and 00DV as inputs|Print both the omitted-surjectivity counterexample and the corrected finite-projective criterion.
081|III.D|Graded split extensions|three questions resolved by research|The exact classification has three separate arrows; quotient flatness occurs only when the positive graded augmentation vanishes.|SA23 G1-G2; Stacks 00H9 supports base change and transitivity|Recheck the strongest equivalences and preserve the false first arrow; no whole-record equality with either input lemma.
082|III.D|Graded split extensions|elementary consequence of research|Homogeneous lifts and the corrected section-independence result produce the polynomial extension.|SA23 G3; polynomial universal property|Integrate the algebra-section deduction into the main graded theorem without extending it to arbitrary nonhomogeneous choices.
083|III.D|Editorial and programme context|programme and notation|The folder's list of functors is an organizational plan, not a universal scheme-representability assertion.|FGA and SGA provide later developments, not a single matching theorem|Keep individual explicit questions separate; no mathematical proof obligation is manufactured from the entire contents list.
084|III.D|Etale topos foundations|published theorem candidate|The geometric-point reconstruction is known small-etale topos theory, with strict localization and sobriety in its proof.|SGA 4 VIII 7.9.1-7.9.3, pp.398-401|Reopen the exact primary text; the dossier's failed current opening does not erase its earlier reading or become our fresh verification.
085|III.D|Etale topos foundations|published theorem candidate|Slice-topos points are pairs of a point and an element of its value; the inverse constructions are explicit.|SGA 4 VIII 7.9.2, p.400|Read the primary statement and retain the phi/psi source-reading issue separately.
086|III.D|Quotients and moduli|source programme bounded by research|Trivial automorphisms yield uniqueness only with the required base-change condition; existence still requires descent hypotheses.|SA23 geo-Ka; FGA descent framework|Recheck the exact statement and distinguish the short programme heading from the full effective-descent theorem.
087|III.C|Picard and Hilbert moduli|known representability candidate|Keep this compound Hilbert/Picard entry with the existing geo-Kb comparison in III.C, while preserving its two representability statements.|Stacks 0D01 and 0D2C|Read both complete statements; no unconditional scheme representability follows from algebraic-space representability.
088|III.C|Abelian schemes|known result candidate|The dual exists without projectivity; the source itself records Raynaud's answer.|SGA 7 I VIII 3.2, pp.254-255; Faltings-Chai I.1.9|Reopen the exact arbitrary-base source; later locally noetherian expositions alone do not prove all that generality.
089|III.D|Quotients and moduli|source question refuted in unrestricted form|The geo-Kc quotient criterion and finite nonflat example address a precise version of the nonflat quotient hope.|SA23 geo-Kc; Stacks 06PH and 06PL|Recheck the exact if-and-only-if and counterexample; neighboring free-flat quotient theory does not settle arbitrary relations.
090|III.D|Quotients and moduli|known positive case and scope counterexample|Scheme-theoretic freeness yields the quotient torsor; absence of a global fixed point is a weaker statement.|Stacks 06PH; SA23 geo-Kd|Read the exact group/action hypotheses and print the stabilizer example without silently translating the archival phrase as free.
091|III.C|Abelian and variety moduli|source programme narrowed by research|The unpolarized abelian-stack obstruction and twisting of isomorphism classes answer different precise formulations.|SA23 geo-Ke-unpolarized and geo-Ke-twist|Recheck both proofs and retain the dimension restriction; neither settles every possible moduli problem in the short heading.
092|III.D|Quotients and moduli|known mapping-stack theorem candidate|The general proper-flat mapping-stack result is the in-volume statement; the reductive curve formula is a specific illustration.|Hall-Rydh 2019, Theorem 1.2 applied to BG; Heinloth-Schmitt 2010, Proposition 2.1.1, p.426|Read both full statements and distinguish algebraicity, smoothness, dimension, and coarse-moduli requirements.
093|III.D|Finite group-scheme torsors|mixed-volume source programme with an in-volume general framework|The arbitrary finite locally free Hopf-comodule and alpha_p clauses remain III.D. Only the finite constant-group classification by the etale fundamental group belongs in III.C; the archive does not restrict its finite G to etale groups.|SGA 1 finite-etale torsors for the III.C clause; Stacks 03P2 and SA23 geo-Kg for the distinct fppf framework|Recheck the full Hopf-comodule torsor data and alpha_p example; pi1 alone does not classify all finite flat groups. Preserve faithful flatness and the proper-clause split.
094|III.C|Vector bundles on curves|known field case and relative comparison|The two-chart groupoid uses projective chart modules; field splitting does not yield a fixed relative splitting type.|Grothendieck 1957 bundles; SA23 geo-Kh and geo-Kh-jump|Read the exact historical scope and recheck the family showing jumping; do not assume chart modules free over arbitrary rings.
095|III.C|Abelian deformations|known result candidate|The later canonical status uses Oort's general complete-noetherian base, extending beyond the earlier perfect-field formulation.|Oort 1971, Theorem 2.2.1, p.273, setup p.269, proof pp.277-280|Open the exact primary theorem; distinguish the general unpolarized power-series deformation space from the ordinary Serre-Tate torus.
096|III.C|Abelian schemes|known theorem with elementary restriction|The square formula is a restriction of the cube theorem and includes its base pullback and rigidifications.|Raynaud, Orsay 1967-1968, Expose VII, Theorem 3.1; SA23 geo-Kj and geo-Kj-base|Read the full primary cube theorem and the restriction map; the old contents-only comparison is superseded but preserved historically.
097|III.D|Editorial and programme context|unidentified handwritten fragment|The reused Artin typescript does not identify the separate handwritten R1 sketch or its missing hypotheses.|SGA 4 XII identifies only the underlying typescript|Keep textual uncertainty, not a purported modern open theorem; seek a better witness before reconstructing the formula.
098|III.A|Hard Lefschetz|known theorem and historical request|The deferred proof request belongs with cohomology and motives; its unstated quantifiers come from the separately identified later theorem.|SGA 7 II XVIII 5.2.2-5.2.2.1, pp.281-282; Deligne, Weil II, Theorem 4.1.1 and 4.1.2-4.1.4, pp.217-218|Reopen the exact primary sources; retain rational l-adic coefficients and smooth projectivity, and credit Deligne's proof and letter.
'''

# These are independent content comparisons, not consequences of matching IDs.
# number | role/relation to the linked claims | original comparison judgment
ITEM_MANUAL = r'''
101|editorial scope comparison|This is a limited inventory of local covers and questions, not the whole cote26 programme. Canonical lines now point to cote26 while its own scans refer to cotes22/23; retain that locator discrepancy for source-specific reconciliation.
102|bibliographic comparison|A published EGA contents list is not text on the archive cover. The canonical link to programme claim083 is thematic, not mathematical identity, and its cote26 lines do not resolve the original cote23 locator.
103|editorial thematic crosswalk|The earlier run assigned mathematical objects to planned EGA chapters. Those chapter assignments are not archival theorems or identical to programme claim083; reconcile its cotes22/23 scans with the canonical cote26 locator.
104|compound question container|The four questions split across claims020,021,024,025, with distinct positive, negative and undefined-good-ring outcomes. Preserve all subquestions and the limited OK annotation.
105|bibliographic comparison|Detailed printed contents and receipt dates are external-source assertions. They are not found on the archive cover, and the programme link does not justify the cote26 locator as a source for the cotes23 cover.
106|authorship and date apparatus|The two offprints and their date inscriptions belong to Jouanolou. This is essential authorship metadata, not a new mathematical result or evidence for the date of the handwritten annotations.
107|notation definition|The universal differential module is ordinary, not separated or completed. The identity on universal generators is a notation concordance rather than a new theorem.
108|reading of a claim|The incomplete quotient argument in the Tor display is narrower than claim001's proposed theorem. A type correction does not prove that theorem.
109|doubts concerning two claims|The formal-series and finite-separated-differential margin applies to the distinct corollaries and singular-locus assertions in002/003. No unrestricted formal-series theorem is obtained.
110|reading and additional proof gate|The missing differential symbol and the completion-kernel lemma are distinct issues. Claim004 gives a reconstruction; the actual continuous-derivation proof still needs comparison.
111|historical criticism plus mathematical input|The alleged Lang gap concerns the C1 theorem of006 and uses separability from005. Neither the truth of005 nor a modern C1 proof decides the historical criticism; place the criticism with valued function fields.
112|reading of contested theorem|The missing-injection annotation supports the bounded diagnosis in007, but an isolated faux is not a full counterexample or a retraction of all subsequent results.
113|known criterion and questioned application|The Nagata attribution and the Hopf-application question mark have different force. Claim008 contains both, and the latter remains a separate hypothesis gate.
114|terminology and bounded implications|Formal unramifiedness, finite-type unramifiedness and absolute flatness occupy different parts of009/010. Retain the residue-field hypotheses rather than declaring the whole item same as either claim.
115|compound cotangent statement|The two left-exact cotangent sequences and the rank criterion split between009 and011. The finite differential-module and local-domain assumptions remain part of the comparison.
116|reading of a claim|The reversed residue extension is a textual anomaly in012. An intended forward extension is a candidate correction, not an ink adjudication or a proof of projective dimension.
117|additional elementary observation|The separated-quotient injection into completion is an extra formal observation. Claim013's regularity criterion has additional hypotheses and is not identical to this item.
118|proper clauses of a compound claim|Local/global trace and norm compatibility are parts of027. Their decomposition into completions depends on absent preceding formulas and the actual valued-field setting.
119|proper clauses of a compound claim|The divisor pullback and norm identities in027 require the degree formula without defect. They are not a theorem for arbitrary valuations.
120|proper clauses of a compound claim|Projection and transitivity formulas are distinct clauses of027 and require the finite-degree context; a norm-of-pullback citation alone does not cover them all.
121|source-order and missing-text apparatus|The order of formulas supports a reading order for the reused leaves, but it does not reconstruct the unfinished topology paragraph. No mathematical topology theorem is extracted.
122|external context proposal|The proposed cotangent-complex Euler-characteristic comparison is not an archival assertion and is not established by the offprint. Retain it as an unproved contextual suggestion.
123|hypothesis correction|Closed quotient ideals are an explicit hypothesis repair for014. This item is not the whole adic isomorphism theorem.
124|proper proof ingredient|The associated-graded square is a bounded step in014; the tentative Chapter III reference still needs identification.
125|compound containing a known theorem|The tensor-to-product assertion matches015, while the flat-product deduction is only one part of016. Keep the finite-presentation and ring-coherence conditions separate.
126|proper clause of a compound claim|This is the countable split-inverse-limit part of016, with noncanonical choices. The product-flatness theorem is a separate ingredient.
127|literal refutation with candidate repair|The dual-number quotient attacks precisely017's repeated B conditions. Its repaired comparison theorem needs the conditions placed on C and cannot be asserted from a symbol substitution alone.
128|terminological and editorial history|The broad Cohen-algebra definition and proposed rewrite are not a withdrawal of all local results in018. Preserve the earlier overstatement as a corrected reading.
129|additional mathematical assertion|Completed-base-change stability is an extra assertion not exhausted by018's uniqueness and local fibre criteria. Noetherianity and closure under the intended completed tensor product need their own hypotheses and proof.
130|source question addressed in a bounded scope|The noetherian complete adic result linked by019 does not identify every broad topological qualifier or the undefined P condition.
131|proper proof ingredient|The cofinal powered-parameter ideals and flat/projective quotient step support018, but require their own regular-sequence flatness lemma and the I_n/J_n notation reconciliation.
132|cancelled bibliographic expectation|The cancelled MacLane/Serre report is neither an active theorem nor evidence that the cited paper proves the full intended generality.
133|restricted source proof versus later theorem|The draft imposes a finite-radicial or equal-maximal-ideal condition. The later theorem in020 is stronger; do not identify proof hypotheses merely because the broad conclusion agrees.
134|historical question with known answer|This is the field-base adic formal-smoothness question addressed by020; the short annotation does not supply a separate archive proof.
135|historical compound question|The adic/discrete question in021 has uncertain boundary and marginal readings; the infinite-coefficient obstruction does not by itself prove the rational-coefficient example.
136|historical question with undefined qualification|Claim024's unrestricted counterexample answers the broad hope, but does not refute an unspecified good-ring condition or prove the proposed resolution route.
137|proper localization consequence|Field-base geometric regularity localizes. This is a narrower result than024's openness question, with020 providing adjacent formal-smoothness context.
138|question plus an additional proposed reduction|Claim025 addresses the unrestricted flat-locus assertion. The proposed equivalence with a generic-flatness formulation is an additional proof obligation.
139|corrected overstatement|The finite-relative-p-basis version fails over an arbitrary imperfect base. Later A08/A09 correct022 and this item; keep the original formulation and its exact failure.
140|source result and separately supplied strengthening|The nonsplitting statement is023; nonprojectivity is the earlier run's additional argument. Preserve the stronger result's authorship and proof obligation.
141|explanatory construction|The completed vector explains the direct-sum obstruction in023. It is a supporting example rather than the whole nonsplitting theorem.
142|specific independently supplied example|The rational one-variable example is one case within021. Its two-rank proof is separate from the source's infinite coefficient-differential argument.
143|explicit realizations of archival construction|The characteristic-two and finite-field realizations supply concrete versions of026. Their chosen constants and calculations belong to the earlier run, not verbatim archival formulas.
144|separate allegation about printed EGA|The allegedly missing generator in EGA 0_IV22.5.10(i) is a separate published-text discrepancy. Neither026's valid archive examples nor a generic citation verifies it; reopen the exact printed source.
145|source-control allegation|The alleged errors in an absent earlier comparison edition are documentary reports. Correct current EGA maps cannot establish a byte comparison with files not supplied.
146|proper adjunction statement|The smooth complete-intersection determinant identity is the bounded formula in028. Its hypotheses and quotient projective-bundle convention remain explicit.
147|additional general morphism|The proposed map from top differentials to the determinant line with arbitrary equation generators is broader than028's smooth isomorphism. It needs a canonical construction and compatibility check; do not merge it with the isomorphism.
148|bounded elliptic consequence|This is029's weight-six calculation with tangent/cotangent convention and descent through the elliptic section, not the discriminant exponent.
149|reading of discriminant exponent|The repeated short degree formula in030 has the plane-cubic numerical contradiction. Source normalization and ink remain distinct questions.
150|proper discriminant clause|The invertible discriminant criterion is one part of030, requiring the integral normalization and a correctly specified hypersurface family.
151|additional twist-sign observation|The equation map has a negative twist; the projective-line test is distinct from030's discriminant degree and character. Preserve it as a separate bounded correction.
152|proper linearization and unidentified source|This is the first-order calculation in031; the missing next page and coordinate formula prevent exact sign and authorship identification.
153|narrower consolidated witnesses|The canonical item joins the finite nilpotent specialization across cotes23 and68. Claim032 also has topological variants; preserve their closedness and convergence conditions and both separate reading alarms.
154|proper complete-bialgebra assertion|The primitive/group-like and BCH statement is part of033 under an augmentation-adic topology. It does not remove convergence assumptions.
155|additional completion-versus-dual distinction|The completed multiplicative coordinate algebra is explicit, but an unspecified topological-dual identification is not established by033's exponential argument.
156|proper algebraic proof ingredient|The split augmentation-kernel intersection supports033 without flatness. It is a four-summand calculation, not the whole Hopf statement.
157|proper primitive base-change clause|Flatness or purity preserves the primitive kernel in034; arbitrary tensor products do not preserve kernels.
158|counterexample to one displayed target|The reduced coproduct shows the wrong exponential target in033. It does not refute primitive/group-like correspondence.
159|counterexample to shortened hypotheses|The real function Hopf algebra attacks034's abbreviated checklist, not Cartier's connected-filtration theorem or the earlier adic setting.
160|proper duality clause with reading gate|The complete dual of an enveloping algebra is the intended power-series object in034; the vector-space dual of the Lie algebra alone is not a ring.
161|additional classical theorem|Cartier smoothness for locally finite-type group schemes in characteristic zero is a separate statement. It is not identical to034's connected Hopf reconstruction and must receive its own exact known-source comparison.
162|consolidated finite algebraic theorem|The two archival witnesses agree on the uniformly nilpotent bilinear-product exp/derivation criterion. Claim035 has additional augmented scalar applications; topological and formal-parameter variants remain separate.
163|consolidated finite scalar-ideal consequence|The common nilpotent scalar-ideal bound gives the full endomorphism exp/log correspondence. It is not the false internal-ideal derivation assertion SA23-326;035 provides the related algebra-automorphism application.
164|proper derivation identities and type repair|The restriction/extension maps and corrected special fibre belong to036. They do not authorize an unrestricted Hom-tensor exchange.
165|additional earlier-run comparison|The square-zero conjugation calculation connects integrability and coordinate action, but the source makes no explicit cross-reference. It is distinct from031's archived linearization.
1301|subject container with conditional construction|The item points to077's proposed CM-locus example. The missing explicit projective source remains a mathematical gate, not mere packaging.
1302|compound subject container|This item contains jet construction, action, naturality, an unidentified reused fragment, and the fixed-order question in039-041,044-045. No one theorem represents the whole container.
1303|historical subject addressed by Paper I|The withdrawn proof and current restored theorem have different logical states. The Paper I relations already preserve this item without equating it to the theorem.
1304|historical subject partly addressed by Paper II|Local denominator, stalk, pullback and Cartier repairs are printed, but global section and downstream-proof assertions are not automatically closed by them.
1305|historical programme addressed by Paper III|The nonnoetherian definition and the corrected positive Koszul framework belong to049; keep Pierre Berthelot's published authorship explicit.
1306|compound subject addressed by Paper II|The separation counterexamples and finite-presentation-kernel counterexample are distinct, and the final immersion theorem remains valid.
1307|explicitly corrected compound identity|The separation-free filtered implication belongs to CL-SA12-675, while the noetherian regular-sequence equivalences remain058. The source already corrected an earlier erroneous whole-item merge.
1308|compound errata container|Locality, dimension, sign, differentials, completion and formal-projectivity suggestions have distinct outcomes. Paper II does not settle the whole061 container.
1309|compound published and handwritten material|Artin's two published results belong to070; the separate R1 handwriting remains097 and is not identified by the typescript beneath it.
1310|compound graded theorem sequence|The clauses078-082 are related but not identical: augmentation, section changes, ranks, three flatness arrows and polynomial sections need their exact respective hypotheses.
1311|programme heading versus formulated answer|The source question behind086 omits the descent data needed for geo-Ka. Preserve question and formulated sufficient theorem separately.
1312|compound moduli programme|The Hilbert and Picard clauses in087 have different assumptions and yield algebraic spaces, not unrestricted schemes.
1313|historical answered question|The Raynaud answer in088 needs an exact primary locator; the date of the source annotation is not the publication date or proof date.
1314|programme heading versus bounded refutation|The nonflat quotient hope in089 is broader than the specific GL_n/subgroup criterion and counterexample used to answer a precise version.
1315|ambiguous source phrase versus theorem|No fixed points and scheme-theoretic freeness are different conditions;090 gives the latter positive theorem and the scope distinction.
1316|programme heading versus two obstructions|The unpolarized abelian-stack and twisting results in091 address specified formulations; they do not replace an undefined moduli problem by an arbitrary one.
1317|mixed-volume compound subject|The general principal-bundle mapping-stack clause092 and arbitrary finite locally free Hopf/fppf clauses093 remain III.D. Only the finite constant-group etale-pi1 subclause goes to III.C. Preserve every clause within the source identity.
1318|relative problem and distinct field theorem|The relative classification in094 uses chart projective modules and jumping families, not a uniform splitting copied from the field case.
1319|answered source question with known theorem|The g-squared unpolarized formal deformation result in095 is distinct from polarized or ordinary deformation theory.
1320|historical question versus updated source evidence|The old item says the numbered proof was unread;096's later status names a fresh historical Raynaud theorem reading. Preserve chronology rather than choosing the older gate as current truth.
1321|dated request with later theorem identification|This is098's hard-Lefschetz request, not a local parafactorial assertion or a source of the later theorem's unstated quantifiers.
'''

PROBLEM_MANUAL = r'''
029|bounded hypothesis question|The two marginal applications are the object of the question; generic Cartier background is not a proof of either application.
030|bounded source-repair question|The missing-injection problem is distinct from proving or refuting the entire printed analytic-reducedness theorem.
031|partly answered general question|A16 answers a specified complete adic formulation. The undefined P and broad nonlocal topological wording remain separate.
032|partly answered general question|The power-series dichotomy answers precise cases; the source's question about every local noetherian algebra is not silently replaced by those cases.
033|refuted unrestricted question with remaining formulation issue|The nonopen locus example answers the unqualified question; the meaning of good rings remains to be specified.
034|refuted precise unrestricted question|The Frobenius example supplies the negative answer. The source's proposed generic-flatness reduction is a different assertion to check.
035|answered bounded proof gap|The coefficient choice completes the source's nonsplitting argument; A06 nonprojectivity is a separately credited strengthening.
036|formulated answer with scope distinctions|The fixed-order essential-image problem differs from automatic finite order. The geo-F hypotheses and negative variants need separate mappings.
037|unresolved textual and mathematical question|This asks only about the first overwritten constant-field example. The known second curve in042 does not answer it.
038|unidentified cancelled query|The exact differential/formal-diagonal formula is unreadable. The other counterexamples in043 do not establish the fate of this missing formula.
039|uncompleted downstream-proof audit|This specifically asks whether Lê's corrected definitions obstruct later associated-prime/depth proofs. Paper II's local repairs and counterexamples do not complete that requested audit.
040|unresolved extension question|The integral, nonnoetherian extension is stronger than048's finite locally noetherian assertion and different from etale-sheaf descent.
041|definition question addressed by published comparison|The positive Koszul definition is treated through Berthelot and Paper III; its separate overbroad filtered replacements retain their counterexamples.
042|two negative questions answered in Paper II|The arbitrary-subquotient separation claim and unrestricted finite-presentation kernel claim both have printed counterexamples. Retain their distinct identities and the intact final immersion theorem.
043|source doubt answered in its stated setting|The question-marked Koszul-resolution condition has the finite local proof under proper-ideal and nonzero-module hypotheses. It is not a still-open modern theorem.
044|bounded proof request addressed by research|The relative pro-Tor theorem must answer the pro-zero transition-index question. Equality of inverse limits would be insufficient.
045|unresolved exact proof-simplification question|Only the proposed EGA0_IV19.4.6 formal-projectivity weakening is asked here. D7,D8,D11,D17 concern other clauses of061 and do not answer this problem.
046|unresolved all-etale extension|Open rather than clopen equalizers are the obstruction. The desired separatedness/submersiveness criterion needs an exact theorem, not a nearby descent citation.
047|unidentified operation within a known context|The specific module operation at scan090 remains unreadable. The valid general finite-map depth comparison in074 does not identify this operation.
048|bounded question addressed by research|G3's triangular finite-degree argument answers independence under augmented composition; the missing-augmentation counterexample remains separate.
049|compound question addressed by research|The three flatness equivalences and polynomial consequence must retain their different hypotheses and the false literal first implication.
050|programme without a unique theorem|The excellent-functor and detached-pieces fragments remain unformulated. They are historical mathematics, not fabricated modern conjectures.
051|unidentified comparison target|The Greenberg case is not specified. Claim083's programme and038's Weil-restriction construction do not establish an exact SGAD/Greenberg concordance.
052|Picard programme outside this volume|The pencil-based Picard programme belongs to III.C; missing dimensions and base assumptions prevent a single precise theorem.
053|source heading bounded by a formulated theorem|The geo-Ka descent answer must state uniqueness and effectivity assumptions that the brief source heading does not supply.
054|compound known representability question|Separate Hilbert and Picard conditions and algebraic-space outputs; use III.C with the existing geo-Kb comparison.
055|answered historical question|The Raynaud annotation is preserved. Reopen the arbitrary-base duality source before promoting the inherited check to a current one.
056|broad programme with a precise negative answer|The GL_n/nonflat subgroup counterexample refutes a specific unrestricted hope; it does not classify every possible quotient category.
057|ambiguous phrase with positive and negative comparison|The free-action theorem and the stabilizer example clarify the meaning of sans point fixe without silently changing the source wording.
058|broad programme with distinct obstructions|Unpolarized abelian-stack nonalgebraicity and twisting of isomorphism classes answer different formulations, both belonging to III.C.
059|bounded mapping-stack answer|The proper-flat mapping-stack theorem is an III.D answer; the reductive curve dimension formula is a narrower illustration, with coarse-moduli questions separate.
060|finite-group subproblem in III.C|Finite etale pi1 classification and finite flat Hopf-comodule data must remain distinct, including the infinitesimal examples.
061|relative curve classification in III.C|The chart-gluing groupoid answers a precise version; fibrewise splitting does not give a constant family splitting type.
062|known unpolarized deformation theorem in III.C|The later canonical status uses the general complete-noetherian base of Oort; do not revert to the narrower earlier perfect-field formulation.
063|known cube theorem and restricted square consequence in III.C|The exact restriction must retain rigidifications and the base pullback. The eight-factor calculation is not a fresh proof of the whole cube theorem.
064|cancelled Picard programme in III.C|Cancellation supplies no chronology or modern negative answer. The theta-divisor question overlaps054 only in subject, not exact formulation.
065|historical hard-Lefschetz request in III.A|The letter gives the theorem name, not the later smooth-projective rational l-adic hypotheses. Deligne's published theorem answers the identified interpretation.
'''


def write_tsv(path: Path, rows: list[dict], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter='\t')
        w.writeheader()
        w.writerows(rows)


def canonical_records() -> dict[str, dict]:
    out = {}
    for line in CACHE.open():
        r = json.loads(line)
        d = r.get('dossier_record')
        if d:
            out[d['id']] = r
    assert len(out) == 5483
    return out


def related_results(d: dict) -> list[str]:
    return [x if isinstance(x, str) else x['id'] for x in d.get('our_results', [])]


def build() -> None:
    docs = canonical_records()
    reviewed = {}
    for line in MANUAL.strip().splitlines():
        n, volume, cluster, role, decision, locator, gate = line.split('|')
        cid = 'C-SA23-ega-' + n
        r = docs[cid]
        d = r['dossier_record']
        reviewed[cid] = {
            'eid': r['eid'], 'canonical_id': cid, 'volume': volume,
            'cluster': cluster, 'role': role, 'routing_judgment': decision,
            'proposed_known_locator': locator,
            'literature_status': 'Proposed from canonical dossier; no fresh primary opening asserted by this routing row. Existing current-paper checks remain in their separate records.',
            'related_research_ids': '; '.join(related_results(d)),
            'relation_to_research': 'addresses or supplies a bounded comparison; not automatically same',
            'unmet_gate': gate,
            'source_locator': '; '.join(d.get('lines', [])),
            'canonical_object_sha256': hashlib.sha256(json.dumps(d, sort_keys=True, ensure_ascii=False).encode()).hexdigest(),
            'review_scope': 'Read full mathematical statement, source status, present_check, later present_status, fate, author, references, linked results and refinements; bibliographic/round-history metadata preserved without promotion to a new proof check.',
            'reviewer': WHO, 'date': DATE,
        }
    expected = {k for k in docs if k.startswith('C-SA23-ega-')}
    assert set(reviewed) == expected, (expected-set(reviewed), set(reviewed)-expected)
    fields = list(next(iter(reviewed.values())))
    write_tsv(DEST/'VOL_III_D_SCHEMES_dossier_EGA_claim_routes.tsv', list(reviewed.values()), fields)

    item_to_claims = collections.defaultdict(list)
    for cid, r in docs.items():
        for item in r['dossier_record'].get('items', []):
            if isinstance(item, str):
                item_to_claims[item].append(cid)
    item_routes = {}
    for line in ITEM_MANUAL.strip().splitlines():
        number, role, judgment = line.split('|')
        cid = 'SA23-' + number
        r = docs[cid]
        d = r['dossier_record']
        vol = ('III.C' if int(number) in {111,118,119,120,121,148,1312,1313,1316,1318,1319,1320}
               else 'III.A' if number == '1321' else 'III.D')
        linked = item_to_claims[cid]
        if number == '1307' and 'CL-SA12-675' not in linked:
            linked = linked + ['CL-SA12-675']
        item_routes[cid] = {
            'eid': r['eid'], 'canonical_id': cid, 'volume': vol,
            'related_volume_clauses': 'III.C: finite constant-group etale-pi1 subclause only; arbitrary finite locally free Hopf/fppf clauses stay III.D' if number == '1317' else '',
            'role': role, 'content_comparison': judgment,
            'linked_claim_ids': '; '.join(linked),
            'mathematical_relation': 'Bounded content relationship specified in content_comparison; no whole-record same relation created.',
            'remaining_gate': 'Follow the precise clause and source-reading gates in content_comparison and the linked claim audit; no new proof or literature certification in this routing pass.',
            'source_record':r['entry']['statement_at'],
            'canonical_object_sha256':hashlib.sha256(json.dumps(d,sort_keys=True,ensure_ascii=False).encode()).hexdigest(),
            'review_scope':'Read statement, reconstruction, check, check_reason, source authorship, and compared the actual linked claim content; existing check verdicts remain historical.',
            'reviewer':WHO,'date':DATE,
        }
    assert len(item_routes) == 86
    write_tsv(DEST/'VOL_III_D_SCHEMES_dossier_EGA_item_comparisons.tsv',list(item_routes.values()),list(next(iter(item_routes.values()))))

    problem_routes = {}
    for line in PROBLEM_MANUAL.strip().splitlines():
        number, role, judgment = line.split('|')
        cid = 'MP-SA23-' + number
        r = docs[cid]
        d = r['dossier_record']
        vol = ('III.C' if int(number) in {37,52,54,55,58,60,61,62,63,64}
               else 'III.A' if number == '065' else 'III.D')
        problem_routes[cid] = {
            'eid':r['eid'],'canonical_id':cid,'volume':vol,'role':role,
            'content_comparison':judgment,
            'declared_claim_ids':'; '.join(d.get('claims',[])),
            'context_claim_ids':'; '.join(d.get('context_claims',[])),
            'mathematical_relation':'A question and its answer/context are distinct records; the exact question scope has been compared, without inferring whole-record equality.',
            'remaining_gate':'The exact residual question and its distinction from settled neighboring clauses are stated in content_comparison and the related claim audit.',
            'source_record':r['entry']['statement_at'],
            'canonical_object_sha256':hashlib.sha256(json.dumps(d,sort_keys=True,ensure_ascii=False).encode()).hexdigest(),
            'review_scope':'Read actual historical question, proposed modern formulation, state of the art, reason for source doubt, proposed task, references and linked research; not a fresh proof check.',
            'reviewer':WHO,'date':DATE,
        }
    assert len(problem_routes) == 37
    write_tsv(DEST/'VOL_III_D_SCHEMES_dossier_EGA_problem_comparisons.tsv',list(problem_routes.values()),list(next(iter(problem_routes.values()))))
    from VOL_III_D_SCHEMES_dossier_trace_routes import build_trace_routes, build_trace_containers
    trace_routes = build_trace_routes(docs, DEST, WHO, DATE)
    trace_containers = build_trace_containers(docs, DEST, WHO, DATE)
    from VOL_III_D_SCHEMES_dossier_cote2_routes import build_cote2_routes, build_cote2_containers
    cote2_routes = build_cote2_routes(docs, DEST, WHO, DATE)
    cote2_containers = build_cote2_containers(docs, DEST, WHO, DATE)
    from VOL_III_D_SCHEMES_dossier_scheme_routes import build_scheme_routes
    scheme_routes = build_scheme_routes(docs, DEST, WHO, DATE)
    from VOL_III_D_SCHEMES_dossier_sga3_routes import build_sga3_routes
    sga3_routes = build_sga3_routes(docs, DEST, WHO, DATE)
    from VOL_III_D_SCHEMES_dossier_duality_routes import build_duality_routes
    duality_routes = build_duality_routes(docs, DEST, WHO, DATE)
    from VOL_III_D_SCHEMES_dossier_cremona_routes import build_cremona_routes
    cremona_routes = build_cremona_routes(docs, DEST, WHO, DATE)
    from VOL_III_D_SCHEMES_dossier_supplement_routes import build_supplement_routes
    supplement_routes = build_supplement_routes(docs, DEST, WHO, DATE)
    from VOL_III_D_SCHEMES_dossier_cote37_routes import build_cote37_routes
    cote37_routes = build_cote37_routes(docs, DEST, WHO, DATE)
    from VOL_III_D_SCHEMES_dossier_groupes_routes import build_groupes_routes
    groupes_routes = build_groupes_routes(docs, DEST, WHO, DATE)
    from VOL_III_D_SCHEMES_dossier_bt_routes import build_bt_routes
    bt_routes = build_bt_routes(docs, DEST, WHO, DATE)
    from VOL_III_D_SCHEMES_dossier_hyp_routes import build_hyp_routes
    hyp_routes = build_hyp_routes(docs, DEST, WHO, DATE)
    from VOL_III_D_SCHEMES_dossier_hyp_problem_routes import build_hyp_problem_routes
    hyp_problem_routes = build_hyp_problem_routes(docs, DEST, WHO, DATE)
    from VOL_III_D_SCHEMES_dossier_sa13_c34_routes import build_sa13_c34_routes
    sa13_c34_routes = build_sa13_c34_routes(docs, DEST, WHO, DATE)
    from VOL_III_D_SCHEMES_dossier_cote33_routes import build_cote33_routes
    cote33_routes = build_cote33_routes(docs, DEST, WHO, DATE)
    from VOL_III_D_SCHEMES_dossier_cote31_routes import build_cote31_routes
    cote31_routes = build_cote31_routes(docs, DEST, WHO, DATE)
    from VOL_III_D_SCHEMES_dossier_cote29_routes import build_cote29_routes
    cote29_routes = build_cote29_routes(docs, DEST)
    from VOL_III_D_SCHEMES_dossier_cote36_routes import build_cote36_routes
    cote36_routes = build_cote36_routes(docs, DEST)
    from VOL_III_D_SCHEMES_dossier_cote39_routes import build_cote39_routes
    cote39_routes = build_cote39_routes(docs, DEST)
    from VOL_III_D_SCHEMES_dossier_cote33_residual_routes import build_cote33_residual_routes
    cote33_residual_routes = build_cote33_residual_routes(docs, DEST)
    from VOL_III_D_SCHEMES_dossier_cote36_residual_routes import build_cote36_residual_routes
    cote36_residual_routes = build_cote36_residual_routes(docs, DEST)
    from VOL_III_D_SCHEMES_dossier_cote29_residual_routes import build_cote29_residual_routes
    cote29_residual_routes = build_cote29_residual_routes(docs, DEST)
    from VOL_III_D_SCHEMES_dossier_cote31_residual_routes import build_cote31_residual_routes
    cote31_residual_routes = build_cote31_residual_routes(docs, DEST)
    from VOL_III_D_SCHEMES_dossier_cote37_residual_routes import build_cote37_residual_routes
    cote37_residual_routes = build_cote37_residual_routes(docs, DEST)
    from VOL_III_D_SCHEMES_dossier_cote34_residual_routes import build_cote34_residual_routes
    cote34_residual_routes = build_cote34_residual_routes(docs, DEST)
    from VOL_III_D_SCHEMES_dossier_cote23_residual_routes import build_cote23_residual_routes
    cote23_residual_routes = build_cote23_residual_routes(docs, DEST)
    from VOL_III_D_SCHEMES_dossier_cote32_residual_routes import build_cote32_residual_routes
    cote32_residual_routes = build_cote32_residual_routes(docs, DEST)
    from VOL_III_D_SCHEMES_dossier_cotes21_42_residual_routes import build_cotes21_42_residual_routes
    cotes21_42_residual_routes = build_cotes21_42_residual_routes(docs, DEST)
    from VOL_III_D_SCHEMES_dossier_cote161_4_routes import build_cote161_4_routes
    cote161_4_routes = build_cote161_4_routes(docs, DEST)
    from VOL_III_D_SCHEMES_dossier_cote162_5_routes import build_cote162_5_routes
    cote162_5_routes = build_cote162_5_routes(docs, DEST)
    from VOL_III_D_SCHEMES_dossier_cote161_3_routes import build_cote161_3_routes
    cote161_3_routes = build_cote161_3_routes(docs, DEST)
    from VOL_III_D_SCHEMES_dossier_cote68_routes import build_cote68_routes
    cote68_routes = build_cote68_routes(docs, DEST)
    from VOL_III_D_SCHEMES_dossier_cote161_5_routes import build_cote161_5_routes
    cote161_5_routes = build_cote161_5_routes(docs, DEST)
    from VOL_III_D_SCHEMES_dossier_cote161_2_routes import build_cote161_2_routes
    cote161_2_routes = build_cote161_2_routes(docs, DEST)
    from VOL_III_D_SCHEMES_dossier_cote161_6_routes import build_cote161_6_routes
    cote161_6_routes = build_cote161_6_routes(docs, DEST)
    from VOL_III_D_SCHEMES_dossier_cote93_routes import build_cote93_routes
    cote93_routes = build_cote93_routes(docs, DEST)
    from VOL_III_D_SCHEMES_dossier_cote123_routes import build_cote123_routes
    cote123_routes = build_cote123_routes(docs, DEST)
    from VOL_III_D_SCHEMES_dossier_cote161_1_routes import build_cote161_1_routes
    cote161_1_routes = build_cote161_1_routes(docs, DEST)
    from VOL_III_D_SCHEMES_dossier_cote162_1_routes import build_cote162_1_routes
    cote162_1_routes = build_cote162_1_routes(docs, DEST)
    from VOL_III_D_SCHEMES_dossier_core_residual_routes import build_core_residual_routes, WHO as latest_reviewer, DATE as latest_date
    core_residual_routes = build_core_residual_routes(docs, DEST)
    from VOL_III_D_SCHEMES_dossier_apparatus_routes import build_apparatus_routes
    apparatus_routes = build_apparatus_routes(docs, DEST)
    additional_routes = scheme_routes | sga3_routes | duality_routes | cremona_routes | supplement_routes | cote37_routes | groupes_routes | bt_routes | hyp_routes | hyp_problem_routes | sa13_c34_routes | cote33_routes | cote31_routes | cote29_routes | cote36_routes | cote39_routes | cote33_residual_routes | cote36_residual_routes | cote29_residual_routes | cote31_residual_routes | cote37_residual_routes | cote34_residual_routes | cote23_residual_routes | cote32_residual_routes | cotes21_42_residual_routes | cote161_4_routes | cote162_5_routes | cote161_3_routes | cote68_routes | cote161_5_routes | cote161_2_routes | cote161_6_routes | cote93_routes | cote123_routes | cote161_1_routes | cote162_1_routes | core_residual_routes | apparatus_routes
    all_reviewed = reviewed | item_routes | problem_routes | trace_routes | trace_containers | cote2_routes | cote2_containers | additional_routes

    coverage = []
    edges = []
    for cid, r in docs.items():
        d = r['dossier_record']
        loc = r['entry']['statement_at']
        category = ('claim' if 'claims.json' in loc else 'item' if 'items.json' in loc
                    else 'problem' if 'problems.json' in loc else 'bibliographic apparatus')
        if cid in all_reviewed:
            state = ('full bibliographic object read; source-access and identification limits preserved; no new proof check' if category == 'bibliographic apparatus' else 'substantive statement routing completed; proof and literature gates remain as specified')
            volume = all_reviewed[cid]['volume']
            role = all_reviewed[cid]['role']
        elif category == 'bibliographic apparatus':
            state = 'structurally identified as bibliographic apparatus; no mathematical result inferred'
            volume = 'apparatus'
            role = 'bibliographic identity'
        else:
            state = 'full substantive routing pending'
            volume = ''
            role = ''
        coverage.append({'eid':r['eid'], 'canonical_id':cid, 'category':category,
                         'volume':volume, 'state':state, 'role':role,
                         'canonical_record_locator':loc})
        for field in ('items','claims','context_claims'):
            for target in d.get(field, []):
                if isinstance(target, str):
                    edges.append({'a':r['eid'],'relation':'declared_'+field,'b':docs[target]['eid'] if target in docs else target,
                                  'mathematical_relation':'not inferred from identifier reference',
                                  'source_record':loc})
    write_tsv(DEST/'VOL_III_D_SCHEMES_dossier_coverage.tsv', coverage, list(coverage[0]))
    write_tsv(DEST/'VOL_III_D_SCHEMES_dossier_declared_relations.tsv', edges, list(edges[0]))
    summary = {'canonical_records':len(docs), 'categories':dict(collections.Counter(r['category'] for r in coverage)),
               'substantively_routed_claims':len(reviewed) + len(trace_routes) + len(cote2_routes)+sum(r['category']=='claim' for r in additional_routes.values()),
               'EGA_claims':len(reviewed), 'cote21_and_trace_claims':len(trace_routes), 'cote2_claims':len(cote2_routes),
               'substantively_compared_items':len(item_routes)+sum(r['category']=='item' for r in (trace_containers | cote2_containers | additional_routes).values()),
               'substantively_compared_problems':len(problem_routes)+sum(r['category']=='problem' for r in (trace_containers | cote2_containers | additional_routes).values()),
               'substantively_reviewed_records':len(all_reviewed),
               'substantively_reviewed_core_records':len(all_reviewed)-len(apparatus_routes),
               'bibliographic_objects_read':len(apparatus_routes),
               'bibliographic_reading_is_new_publication_access':False,
               'reviewed_core_record_volumes':dict(collections.Counter(r['volume'] for r in all_reviewed.values() if r.get('category')!='apparatus')),
               'reviewed_record_volumes':dict(collections.Counter(r['volume'] for r in all_reviewed.values())),
               'reviewed_claim_volumes':dict(collections.Counter(r['volume'] for r in (reviewed | trace_routes | cote2_routes | {k:v for k,v in additional_routes.items() if v['category']=='claim'}).values())),
               'reviewed_claim_clusters':dict(collections.Counter(r['cluster'] for r in (reviewed | trace_routes | cote2_routes | {k:v for k,v in additional_routes.items() if v['category']=='claim'}).values())),
               'machine_relation_rows':len(edges), 'mathematical_same_relations_created':0,
               'proof_checks_created':0, 'historical_checks_promoted':0,
               'raw_canonical_text_exported':False, 'reviewer':latest_reviewer, 'date':latest_date}
    (DEST/'VOL_III_D_SCHEMES_dossier_route_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))


if __name__ == '__main__':
    build()

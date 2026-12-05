# Referee: finite integral constant-coefficient Henselian gate

**Reviewer:** GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/additional_comparison_finish.  
**Fixed at:** 2026-12-03T04:26:09.928283+00:00.  
**Classification:** separate nonauthor source-aware mathematical referee. This is neither a fresh statement-only reconstruction nor human/different-model verification.

## 1. Verdict and separation of the two scopes

**PASS for the entire frozen report** finite_integral_constant_gate.md, SHA-256 **9fbc7cc93abb7d201be07486b03b5b01d5ee30f5dedc29bb88411c8cf0de4eb2**, frozen **2026-12-03T04:14:52Z**. Every line of the report, its exposure log, and its new freeze manifest was read. The proof establishes exactly the stated equivalence for Noetherian X with affine diagonal, an r-member affine cover, and universal H0.

It is enough to test **surjectivity**, in degrees 1 through r−1, for constant Z/n coefficients on every integral source finite over X. These finite maps may have proper lower-dimensional images. Neither normality of their source nor dominance over X is assumed. The report also correctly obtains a first-failure witness on a finite surjective integral cover of a minimal integral closed subexample.

**PASS also for the parent's later proposed sharpening as a mathematical route:** the test family can be restricted to integral finite maps which are finite étale over a nonempty open of their reduced closed image. This stronger statement uses the precise “Moreover” clause of Stacks Lemma 59.74.3, Tag 09Z6. It is a later source-aware deduction, not a claim already contained in the frozen report.

The corollary requires only **Noetherian X with affine diagonal**. Separatedness in the frozen Corollary 7.1 is sufficient but unnecessary. The first-failure witness can additionally be chosen generically étale over its minimal integral closed target. This strengthening is separately explained below.

No defect requiring a change to the frozen file was found. No manuscript or central table was edited. At the fixation of this referee, the parent's exact proposed TeX has not yet been supplied; its future literal statements and complete printed proof must receive a separate source binding and comparison.

These statements remain criteria and reductions. They do **not** prove the required constant-coefficient surjections from H0, and therefore do not settle the unrestricted Noetherian Henselian comparison question.

## 2. Provenance and current inputs

The frozen report is explicitly source-aware work by /root/goldman_independent, GPT-6 Astra (OpenAI), ChatGPT Pro mode. Its exposure log has SHA-256 **09106a37644ef3efb2a3b031c7b95b7aa647b10651169750c3fb6f3fa5be29aa**. The new freeze manifest records the exact clock above. The earlier source-aware boundary report, frozen at 03:30:36Z with SHA-256 **214115d27698497cbae0cebae58e570f9afd62dbbf9e1f1065998939c4fbff1b**, remains unchanged.

The author used that earlier proof, the supplied affine-closed-subscheme theorem, and fresh primary Stacks material. The original accidental target-domain snippets and later research access limitations remain part of the disclosed exposure history. This reviewer did not independently audit all exploratory Schröer, Rydh, or Alper–Hall–Rydh routes in the exposure log; none is used in the gate proof. Reading that log is not represented as fresh reading of those papers.

The current manuscript input is bound to Henselian source SHA-256 **aceda55d948d2887efd5bec9caf43ac7655ccdcdf7be77b2ede3f21471c32d13**. The four relevant literal statements and complete proof environments are captured in CURRENT_INPUTS.json:

| Input | Role |
|---|---|
| corollary-proper-or-affine-closed-fibre, part (2) | A quasi-separated H0-pair with affine closed subscheme has torsion comparison. This is used only for the geometric restrictions on a hypothetical failure. |
| lemma-henselian-finite-closed-descent | H0 and full torsion comparison transfer under finite morphisms; all intersections are included in closed-cover descent. |
| proposition-henselian-noetherian-reductions | Minimal reduced closed failure is integral; dimension at least two, non-Jacobson, and nonaffine proper nonempty closed subscheme. No separatedness is required. |
| proposition-henselian-finite-degree-criterion | The high-degree injective-restriction bound closes the finite range for quasi-compact X with affine diagonal. |

The three recently inserted complete proofs were reread in the current source during this audit. The affine-closed-subscheme input was already fully checked in the preceding referee and is rebound exactly here. The finite-type theorem for a chosen base closed fiber is not used.

## 3. Audit of every part of the frozen proof

### 3.1. Finite inheritance — PASS

For finite f:Y to X, exact finite direct image identifies the source cohomology on Y with that of f_*G on X. Finite base change identifies the closed-side sheaf. The set-valued version transfers H0; the abelian version transfers all comparison maps in a fixed degree.

Finite geometric fibers give finite sums on abelian stalks. Therefore torsion remains torsion, and a sheaf killed by n remains killed by the same n. The proof does not pass from a bounded coefficient category to an uncontrolled injective abelian sheaf.

### 3.2. Lower degrees imply next-degree injectivity — PASS

Fix Lambda=Z/n and q>=1. Embed F in an injective Lambda-module sheaf I with cokernel Q. Both I and Q stay in the same coefficient category. Module-sheaf cohomology agrees with the cohomology of the underlying abelian sheaf, so I is acyclic on the source.

The connecting map from H^(q−1)(Y,Q) surjects onto H^q(Y,F). If a connecting class vanishes after restriction, exactness on the closed side gives a lift from H^(q−1)(W,I). Lower-degree surjectivity lifts that class to Y, and lower-degree injectivity for Q identifies the two source representatives. The connecting class is zero. This includes q=1, where the lower groups are sections.

No acyclicity or injectivity of I restricted to W is assumed. Establishing this lemma first is what prevents circularity in the later cokernel argument.

### 3.3. Truncated closed-cover comparison — PASS

For a two-member closed cover Y=C union D and E=C times_Y D, the displayed constant-sheaf sequence is exact on every geometric stalk: one nonzero identity off the intersection, and the diagonal/difference sequence on it. Finite direct image and base change produce the corresponding sequence on W.

For each j<=q the five consecutive cohomology terms used in the report involve only degrees j−1 and j on C,D,E. The four surrounding isomorphisms imply the middle isomorphism; degree zero follows from the kernel sequence. No missing degree q+1 hypothesis is needed.

The intersection E may be nonreduced. In the Noetherian setting its reduction is a nilpotent closed immersion, as is its base change to W. Étale topological invariance applies on both sides. The report does not identify a nonreduced scheme-theoretic intersection with a reduced intersection without this step.

### 3.4. Simultaneous induction and constant sheaves — PASS

The frozen proof fixes n and proves comparison through q for every finite Y over X and every Lambda-module sheaf on Y. The H0 inheritance supplies q=0.

At the next degree, injectivity is obtained for all coefficients and all finite sources before trying to prove surjectivity. On an integral finite source, a finite Lambda-module splits as a finite direct sum of cyclic groups Z/d with d dividing n. The main hypothesis tests every integer d>=2, so it supplies the required surjectivity for each summand; the zero cyclic factor is harmless.

For an arbitrary finite source, Noetherianity supplies finitely many irreducible components and Noetherian induction on reduced closed subsets. Proper intersections are handled by their reductions and topological invariance before applying the truncated closed-cover lemma. All closed pieces remain finite over X, including pieces with lower-dimensional images. No dominant-image restriction is silently imposed.

### 3.5. Constructible coefficients and the cokernel chase — PASS

Stacks 09Z7(3) gives a Lambda-linear embedding of constructible F into a finite sum G of finite pushforwards of finite constant Lambda-modules. Its cokernel Q need not be constructible; it is nevertheless killed by n, and the preceding all-coefficient injectivity lemma applies to it.

A target F-class maps to a target G-class and lifts to a source G-class. Its source Q-image restricts to zero and hence is zero by the already proved q-injectivity. The source G-class therefore lifts to a source F-class.

The difference from the original target F-class lies in the connecting image of H^(q−1)(W,Q). The lower-degree comparison lifts that class, and adding its connecting image completes the lift. This is the correct long exact sequence argument. It uses q-injectivity of Q and (q−1)-surjectivity of Q, not the unproved q-surjectivity of Q.

In this frozen version, the finite maps used to form G are composed with Y to X. This is legitimate because the tested family consists of all integral finite sources after the preceding closed-cover reduction. The later generically étale sharpening requires a different induction, described in Section 4, to avoid an unjustified composition claim.

### 3.6. Arbitrary bounded coefficients — PASS

For Lambda=Z/n, the constructible-generation theorem applies because Lambda is Noetherian. Every Lambda-module sheaf is a filtered colimit of constructible ones. The transition maps need not be monomorphisms.

All schemes here and their closed subschemes are Noetherian, hence quasi-compact and quasi-separated. Cohomology and inverse image commute with the colimit in the precise way needed. This transfers the finite-range isomorphisms to every bounded torsion sheaf.

### 3.7. Closing all higher degrees — PASS

For finite Y to X, the inverse images of the r affine opens are affine. Its diagonal is a composite of the closed relative diagonal of a finite morphism and a base change of the affine diagonal of X; hence it is affine. A cover by at most r opens suffices for the bound.

For injective Z/n-module I on Y, the already established finite range makes H^q(Z_Y,I|) vanish for 1<=q<r. Tag 0A51 supplies the vanishing for q>=r. The restricted injective resolution is exact and consists of sheaves acyclic for the target section functor. It computes the target cohomology.

H0 identifies the two section complexes degree by degree. Thus comparison holds in every degree for bounded torsion sheaves. Passing to the filtered union of the subsheaves killed by m! gives arbitrary torsion. When r=1 the tested range is empty and the same high-degree argument starts immediately.

The converse implication transfers full comparison under finite morphisms and is immediate from the same exact finite pushforward input. This completes all parts of Theorem 1.1, including full comparison on every finite pair once the criterion holds.

### 3.8. The first-failure corollary — PASS

The minimal reduced closed support exists by Noetherian induction and is integral by the previously proved all-intersection descent argument. It carries H0. The dimension, Jacobson and affine-closed-subscheme positive cases yield exactly the exclusions stated for Y and W.

Let p be the first degree where some torsion coefficient comparison on Y fails. H0 excludes p=0. The finite-degree criterion ensures p<=r_Y−1: otherwise all coefficients would compare through that finite range and the criterion would force comparison in every degree. A failure occurs for some bounded coefficient, since otherwise filtered colimits would rule out the chosen failure.

All lower-degree comparisons transfer to every finite T over Y. If every integral finite constant cyclic test were surjective in degree p, the single induction step above would make all bounded coefficients compare in that degree, contradicting the definition of p. Hence a constant cyclic nonsurjectivity witness exists; lower-degree inheritance and the injectivity lemma make its degree-p map injective.

The finite image of T is closed. If it were a proper subset, reducedness of T factors the map through its reduced closed image C, and the resulting map T to C is finite. Minimality gives comparison on C; finite inheritance would give comparison on T, contradicting the witness. Thus T to Y is surjective.

The target closed subscheme W_T is nonempty and proper. An affine W_T, a one-dimensional T, or a Jacobson T would force comparison by the established positive cases. All stated geometric exclusions follow. Normality is not needed at any point.

## 4. The later generically étale sharpening

This section checks the parent's proposed route, communicated after the frozen report. Its scope and provenance are distinct from the old freeze.

### 4.1. Precise restricted family

For a Noetherian scheme X with affine diagonal and an r-member affine cover, retain H0. Consider only finite maps f:T to X with T integral, and with reduced closed image C such that
\[
T\times_C U\longrightarrow U
\]
is finite étale for some nonempty open U of C. The image C may be proper and lower-dimensional. No finiteness of normalization or normality of T is assumed.

Surjectivity for constant Z/n in degrees 1 through r−1 on just this family is sufficient for full torsion comparison on X. Necessity follows from finite inheritance. Full comparison on all finite pairs then follows from comparison on X; it does not need a stability assertion about the restricted family under composition.

### 4.2. The exact embedding input

The freshly read Stacks 09Z6(3), including its “Moreover” clause, directly supplies an embedding of a constructible Lambda-module on **X itself** into a finite sum of pushforwards from members of this restricted family. For Lambda=Z/n the finite modules in that lemma have finite underlying abelian groups.

The printed proof first uses normalization in a finite separable generic extension, then explicitly observes that this normalization need not be finite. It descends the sheaf map to a finite integral intermediate scheme. This is the step that permits arbitrary Noetherian X, without excellence or Nagata hypotheses.

The page gives the proof for sets and states that the abelian and module proofs are identical. The module adaptation respects the scalar action: one trivializes the finite generic module, takes the corresponding linear map, and descends it in the module category. The final generic-étale detail is omitted in the printed proof; it follows because the finite extension of generic fields is separable, the finite morphism is of finite presentation, and its étale locus contains the generic point. Removing the closed image of the non-étale locus gives the required nonempty open of C. Tag 07ND provides the generic smoothness/separability criterion; in relative dimension zero this is étaleness.

This source check is not a claim that a finite normalization was available or that every proof detail omitted by the source was printed there.

### 4.3. Induction only on coefficients on X

Fix Lambda=Z/n. Induct on q<=r−1, assuming comparison for all Lambda-module sheaves **on X** through q−1. The next-degree lemma gives q-injectivity for every such sheaf, including any cokernel below.

For constructible F on X, use 09Z6 to embed it into G, a finite sum of constant-module pushforwards from the restricted family. Decompose their finite modules into cyclic factors. The restricted hypothesis gives q-surjectivity for G directly. Exact finite direct image and base change identify these maps with the finite-source tests.

Use exactly the cokernel chase in Section 3.5: lift to G, kill its Q-image by q-injectivity, then correct the F-class by (q−1)-surjectivity for Q. This proves q-surjectivity for constructible F. The previously established q-injectivity and filtered colimits give comparison for all Lambda-module sheaves on X.

At no stage does this proof apply 09Z6 on an intermediate finite source and compose its generically étale map with another finite map. Therefore no unsupported preservation of generic separability under arbitrary composition enters. The finite-cover injective bound and acyclic-resolution argument finish all degrees on X. Finite inheritance is applied only after full comparison has been established.

### 4.4. Sharpened first-failure witness and geometric scope

Apply the same one-degree argument to a minimal integral closed failure Y. Let p be its first failing degree. If all restricted constant cyclic tests at p were surjective, the coefficient induction would remove that failure. A nonsurjective witness T to Y in the restricted family must therefore exist.

Lower-degree finite inheritance gives injectivity at p on T. Minimality forces its closed image to be all of Y, as in Section 3.8. The restricted-family property consequently says that T to Y is **finite, surjective and generically étale**, with T integral. It does not make T normal or everywhere étale.

The whole argument works for Noetherian X with affine diagonal. Closed subschemes and finite sources inherit affine diagonal. The minimal-integral-support theorem itself needs only Noetherianness; the affine-diagonal condition is used for the finite r_Y−1 bound. Thus separatedness can be dropped from the corollary while retaining affine diagonal.

The first failing degree p can be chosen once on Y. The finite-cover bound applies for any chosen finite affine cover of Y. For a two-open cover, p=1 and the witness is a finite constant cyclic torsor on the closed subscheme that does not extend to the ambient finite integral cover. This is a witness description, not a proof that such a witness exists.

## 5. Exact primary verification and attribution

Ten primary checks are recorded in SOURCE_CHECKS.tsv. The complete listed printed statements and proofs were read, with the following limitations kept explicit:

| Source | Verified scope | Limitation |
|---|---|---|
| Stacks 09Z6, Lemma 59.74.3 | All statements, “Moreover”, complete printed proof for sets, and its stated module adaptation; integral generically étale test family | Module proofs are declared identical; the generic-étale detail is omitted and separately checked here. No full SGA 4 Exposé IX rereading is claimed. |
| Stacks 09Z7, Lemma 59.74.4 | All statements and complete printed approximation proof; finite finitely presented pushforward embeddings on qcqs schemes | Absolute Noetherian approximation and constructible-limit theorems used there were not recursively reread. |
| Stacks 07ND, Lemma 10.140.9 | Complete statement and proof of generic separability/smoothness equivalence | Finite relative dimension zero supplies the étale specialization used here. |
| Stacks 03QP and 0959 | Exact finite direct image, finite geometric stalks, arbitrary finite base change for sets; complete printed proofs | Subsidiary strict-henselian vanishing results not recursively reread in this addendum. |
| Stacks 03SI | Complete topological-invariance statement and printed formal proof | The page explicitly omits the correspondence of coverings; no claim to have read an omitted proof. |
| Stacks 03SA | Complete constructible-generation statement and printed proof in all three categories | Colimit maps need not be monomorphisms. |
| Stacks 03Q5 | Complete statement and complete printed proof sketch | The full general continuity theorem is not newly audited. |
| Stacks 03FD | Complete module/underlying-abelian cohomology comparison and printed proof | Injective module sheaves are acyclic as abelian sheaves, not claimed injective there. |
| Stacks 0A51 | Complete affine-cover bound and induction proof | Gabber's affine theorem and the general continuity theorem remain identified classical dependencies, not freshly reread whole proofs in this addendum. |

The gate is a source-aware deduction from these credited results and the already accepted local comparison inputs. The parent proposed the restricted-family sharpening after its own exact 09Z6 reading; this reviewer checked its mathematical validity separately. No originality or historical-priority claim is made.

## 6. Records, preservation and next comparison

The old frozen report, new exposure log, freeze manifest and original boundary files remain unchanged. CURRENT_INPUTS.json binds the precise existing manuscript inputs, while SOURCE_BINDING.json binds the frozen objects and this referee. The later restricted-family route is recorded as source-aware strengthening, not as content silently inserted into an earlier freeze.

A future manuscript insertion should state the tested family precisely, keep the fixed Z/n coefficient category through the induction, establish next-degree injectivity before lifting constructible classes, and close higher degrees using 0A51. The first-failure statement should retain nondominant maps in the general criterion and obtain surjectivity of the witness only after minimal-support reduction.

No current manuscript statement or census row is promoted or created by this record. The exact future TeX and its complete proofs require their own comparison. The general H0 implication remains unresolved by this work.

## References

The Stacks Project Authors. (2026). The Stacks Project. Lemmas 59.74.3–4 (Tags 09Z6, 09Z7), Lemma 10.140.9 (07ND), Proposition 59.55.2 (03QP), Lemma 59.55.3 (0959), Proposition 59.45.4 (03SI), Lemma 59.73.2 (03SA), Lemma 59.51.4 (03Q5), Lemma 21.12.4 (03FD), and Lemma 59.82.8 (0A51). https://stacks.math.columbia.edu . Each exact page and actual reading extent is in SOURCE_CHECKS.tsv.

The source credit to SGA 4, Exposé IX, Proposition 2.14 is retained through the Stacks embedding lemmas. This audit reads those primary Stacks proofs and does not claim a new full reading of that SGA exposé.

The original boundary report and the later finite-integral constant gate are separately frozen primary project records with the hashes and exposure limits stated above.


# Exact proposed-text comparison: integral finite cyclic criterion

**Reviewer:** GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/additional_comparison_finish.  
**Date fixed:** 2026-12-03T04:30:17.052201+00:00.  
**Verdict:** PASS both complete proposed statements and proofs.

## Source binding

The entire proposed file research/stage2/root_checks/HENSELIAN_CYCLIC_CRITERION_PROPOSED.tex was read, SHA-256 **8aca3dee1d5c31fa0f0c7f1798948f1f7749b476a0aa5c3162a95fbedde40e65**. The exact normalized statement hashes, complete proof-environment hashes and full proof text are in PROPOSED_SOURCE_BINDING.json. This is a proposal comparison, not a claim that the statements have already been inserted or printed.

The author's proposed TeX is the parent's later source-aware sharpening of the frozen finite_integral_constant_gate.md. The frozen report proves the test over all integral finite sources. The proposal restricts the family to maps generically étale over their reduced closed image using Stacks 09Z6, and uses a different induction on coefficients solely on X. The stronger first-failure witness follows from the same restricted family. These changes are not retroactively attributed to the frozen worker.

The complete mathematical audit and ten exact primary checks are in REFEREE.md and SOURCE_CHECKS.tsv. No manuscript or central row was changed by this comparison.

## Proposition: every hypothesis and proof step

The proposition retains Noetherian X, affine diagonal, H0 for all sheaves of sets and a finite affine cover. It tests every n>=2 and only surjectivity in degrees 1<=q<r. The source Y is integral and finite over X, with generic étaleness relative to its **reduced closed image**. That image need not be X. Neither normalization finiteness nor normality of Y is imposed.

The proof fixes Lambda=Z/n throughout each induction. Its initial next-degree injectivity argument is valid, including q=1, by source injective acyclicity and lower-degree comparison. The 09Z6 embedding is Lambda-linear and has exactly the restricted integral-source property claimed. Its target modules are finite cyclic direct sums, and the test assumption quantifies over their orders d dividing n; d=1 contributes the zero sheaf.

Only degree-q surjectivity for the embedding target G is needed. The cokernel Q remains killed by n. Its degree-q injectivity was proved before using the embedding, and its degree-(q−1) comparison is the induction hypothesis. The two corrections of the chosen target F-class are therefore justified without circularity.

Constructible generation and colimit cohomology transfer the conclusion to every Lambda-module sheaf. The argument takes place solely on X. It never composes two maps from the generically étale test family or asserts that such compositions preserve separability.

A constructible torsion sheaf on this Noetherian scheme has bounded exponent: a finite constructible stratification has finite stalk groups, and one common multiple of their exponents kills the sheaf. The existing finite-degree criterion therefore applies. Its already complete proof supplies the restricted-injective vanishing and the acyclic resolution in all degrees at least r. The proposition's explicit reference to that proof is sufficient; it does not leave the high-degree implication unproved.

The r=1 clause is correct. The text does not explicitly write r>=1; for an empty X and a possible zero-member cover the asserted equivalence is trivial. Writing r>=1 would make the usual cover convention and the hypothesis of the cited finite-degree criterion explicit, but is not a mathematical repair needed for the nonempty case or for the assertion itself.

## Corollary: exact strengthened witness

The corollary correctly uses Noetherian X with affine diagonal, without requiring separatedness. The earlier minimal-support reduction requires only Noetherianness. A closed Y inherits affine diagonal, so the finite-cover bound applies to any selected finite affine cover of Y.

The first failing degree p exists, is positive, and is less than r_Y. A bounded coefficient already fails there by filtered-colimit cohomology. If every restricted constant cyclic test in degree p were surjective, the single degree-p argument in the proposition would eliminate that failure, using comparison in all lower degrees for all coefficients. Thus an integral finite generically étale test source T exists with a nonsurjective constant map.

Finite inheritance of the lower degrees makes that same map injective. If the reduced image of T were a proper closed C in Y, reducedness gives a finite factorization through C. Minimality of Y gives full comparison on C and hence on T, a contradiction. Therefore T to Y is surjective, and generic étaleness is now over a nonempty open of Y.

The nonempty, proper and nonaffine closed parts, dimension at least two and non-Jacobson conclusions follow from the previously proved positive cases. The affine-closed-subscheme citation refers to part (2) of corollary-proper-or-affine-closed-fibre; its actual quasi-separatedness hypothesis is satisfied because T is Noetherian. No normality of T or Y follows or is claimed. Inserting “(2)” into that citation would make the locator more precise without changing the argument.

## Decision

The proposed strengthening and both complete proofs are accepted as source-aware derived consequences. They may be inserted with their exact known inputs and subsequent source/PDF bindings. Any optional r>=1 or citation-locator clarification changes the proposal hash and should be separately recorded. The two harmless presentation suggestions are not mathematical objections.

This criterion still does not establish the constant-cyclic surjectivity tests from H0. The unrestricted Henselian question remains unresolved by these results.


# Final inserted-source comparison: constant cyclic Henselian tests

**PASS.** Both inserted statements and their complete proof environments were freshly read and match the accepted proposal with exactly the two approved precision changes. The source-aware derived classification is unchanged; neither result is counted as a new statement-only reconstruction.

Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; /root/additional_comparison_finish. Date: 2026-12-03 UTC.

The current source is papers/henselian/VOL_III_D_SCHEMES_papers_henselian.tex, SHA256 259cfa517313a21afcd2641a4b646e2d5b2ef020e789a73bd0db57c0f8d7881f. The complete inserted fragment has SHA256 c70c035094a58e736a94a533133385e9f66b72441081ddcaca4831f8b275dd27. The accepted proposal remains immutable at SHA256 8aca3dee1d5c31fa0f0c7f1798948f1f7749b476a0aa5c3162a95fbedde40e65; the fixed full mathematical referee remains 703519cc48d916ce3a22b2fd4648dfbce8bae59d1e063e168fbdd1be1f8fb154.

| Label | Exact change | Final statement SHA256 | Final complete proof SHA256 |
|---|---|---|---|
| proposition-henselian-integral-cyclic-criterion | Explicit r>=1 in statement only; complete proof unchanged | a57afb582ab7698e3e1c22d662eb2e082c3c436363e25f5867e418290cbfb6d2 | cccf468ca44694074f6f5c01bc5d7a5efb8caa7613a954edd811d0d2b5052def |
| corollary-henselian-first-integral-failure | Exact affine-clause citation (2) in proof only; literal statement unchanged | f11ee11bf321a25e8ca7ec12d974cdde3e239def80199bc1d3ec3ad135c26d73 | 91637833791709fa0eb3cc274f7225b18f80f7846b266feef7617dad17559b4d |

The explicit positive cover size makes the empty testing range at r=1 unambiguous and agrees with the inherited finite-degree criterion. Identifying part (2) of the affine closed-part corollary names the exact already reviewed input; it changes no argument.

The proposition still tests only constant cyclic surjectivity in degrees 1 through r−1 on integral finite maps that are finite étale over a nonempty open of their reduced closed image. Images may be proper closed subsets. Its proof uses the Noetherian embedding theorem directly on X, first establishes next-degree injectivity for all bounded coefficients, then obtains surjectivity by the exact-sequence chase, filtered colimits and the finite-degree closure. It never assumes that generically étale maps remain so after arbitrary finite composition.

The corollary retains affine diagonal, rather than separatedness, and gives a finite surjective generically étale integral first-failure witness. Minimal closed support, lower-degree finite inheritance and the preceding single induction step justify its injective but nonsurjective constant-cyclic map. The stated geometric restrictions follow from the inherited Noetherian boundary results and the exact affine clause.

All four earlier statement/proof inputs in CURRENT_INPUTS.json were rebound and match their earlier fully reviewed hashes. The parent insertion receipt separately records preservation of all 30 older statements and all 28 older proof environments. This comparison does not claim another complete reading of those untouched pages.

FINAL_INSERTED_SOURCE_BINDING.json contains the literal inserted statements, complete proof strings, exact hashes, proposal comparison, and inherited-input matches. No source or central table was edited. Build, printed-number/page binding and visual inspection remain separate root-owned steps; no PDF inspection is claimed here.

## Constant cyclic criterion and first failure, 3 December 2026

The Noetherian affine-diagonal criterion now tests only constant cyclic coefficients on integral finite schemes generically etale over their reduced closed images, in degrees1 through r-1. A first failure appears on an integral finite surjective generically etale cover of a minimal integral closed failure. Both complete source-aware proofs were separately compared before and after insertion. Stacks09Z6 supplies the exact integral embedding input; no normalization-finiteness hypothesis is inserted. The general H0 implication remains unresolved. The final28-page build has zero overfull boxes and no unresolved references; all28 pages were actually viewed. Exact artifact records: research/stage2/root_checks/HENSELIAN_CYCLIC_FINAL_BUILD.json and HENSELIAN_CYCLIC_FINAL_VISUAL.json.

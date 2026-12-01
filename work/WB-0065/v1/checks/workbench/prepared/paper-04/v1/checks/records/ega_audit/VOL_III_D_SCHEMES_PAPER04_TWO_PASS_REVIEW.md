# Paper IV: complete expert and newcomer readings

Date: 29 November 2026. Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed; agent `ega_audit`.

Reviewed manuscript: `paper/VOL_III_D_SCHEMES_04_henselian_comparison.tex`, SHA-256 `0b57a0328cd9491b90171ccc47198fea660e2ff9b34cd3f5af69a6dc8dd8b7f8`, 1,493 lines. Reviewed bibliography: `paper/VOL_III_D_SCHEMES_04_references.bib`, SHA-256 `ded59b58668b8a733bb15ca07884fff1947c3316adc01cbc948fb52ae70611de`, 76 lines.

Both passes covered the entire manuscript from title through the final records paragraph, and the entire bibliography. Pass 1 examined mathematical hypotheses, arguments, dependence on published results, and attribution. Pass 2 reread the complete text for a research reader meeting the construction for the first time. These are two same-model reading events, not formal verification, human review, or two independent re-proofs. This reviewer supplied the coefficient/descent fragment before the readings; that authorship is not concealed by the word “review.” The separate statement-only re-proofs of the two main theorems have their own earlier records.

## Decision

No blocking mathematical or credit error was found. The theorem statements and the proofs support the positive Noetherian finite-type conclusion and the unconditional nonseparated, non-Noetherian torsion counterexample. The explicit conditional dimension-two criterion remains conditional. The original known theorems are identified at their points of use. The corrections requested below concern statement independence, notation, and a small amount of explanatory precision; they do not change the mathematical conclusions.

The source hash was checked again between the two passes and was unchanged. Page-image inspection is not claimed by this review; the root worker owns that separate check.

## Pass 1: mathematical and source reading

### Positive comparison and known inputs

The affine criterion separates universal section comparison from the theorem with torsion abelian coefficients. Its additional test by all sheaves of (mathbb F_2)-vector spaces is valid: finite pushforward of the constant two-element sheaf and finite base change recover the finite-clopen criterion. This is not an assertion that a single constant coefficient sheaf suffices.

Proper comparison is now cited in the correct full scope: Stacks Tag 0A0C for all sheaves of sets, and Haine–Holzschuh–Wolf, Corollary 2.34, for the cohomological consequence. The Eilenberg–MacLane argument retains arbitrary torsion, not just sheaves with a common exponent. Stacks Tag 03SA gives the required constructible approximation. Pippi's proper-pair statement is separate: the original Noetherian base pair need not already be henselian, while the geometric pair must satisfy ((H_0)). The proper-closed-fibre and affine-closed-fibre deductions preserve their distinct hypotheses.

The local curve lemma uses only local finite dimension, a system of parameters modulo the avoided nonzero element, the height theorem, and the principal ideal theorem. It does not require a global dimension bound on the Noetherian base. In horizontal properness, the boundary point is chosen above a maximal ideal containing (I); the resulting curve avoids both the boundary and the closed fibre at its generic point. Its closed fibre is connected by proper henselian connectedness, while the selected point is isolated. The contradiction with the closed-point hypothesis is therefore valid.

The proper horizontal union is a finite union of proper closed components. Their universal closedness descends to that union, and the closed-cover sequence is exact on geometric stalks. The proper comparison on the intersection then gives exactly the restriction isomorphism claimed for (X). The corresponding fibre-product argument for sheaves of sets proves the converse in the closed-point criterion. The flat positive-dimensional local corollary correctly excludes vertical generic points and uses only a nilpotent thickening of the proper reduced horizontal union. The two boundary examples accurately explain the role of dimension and flatness.

### The unconditional negative construction

The Nagata input invokes the corrected published theorem, not the uncorrected proof. The chosen valued algebraic closure has value group (mathbb Q), and the endpoint valuations exclude each of the two selected fractions and its inverse. The localization identity follows from the one-dimensional local spectrum; faithful flatness under henselization preserves the exclusions. The argument that a domain ind-étale over a field is itself a field is sufficient and is applied after localization, where its hypothesis holds.

The two-branch lemma applies to every normal local domain with the stated excluded fractions. The conic closure has the required proper, reduced, generically dominant hypotheses for Tag 0AY8. The infinity-point argument forces both components of the special conic into its support. Normalization is allowed to be infinite. Its finite quasi-coherent subalgebras produce finite birational approximations, and idempotent descent through their special fibres proves connectedness of the inverse limit.

The remaining topological step is justified: the exceptional complement is a finite union of spectra integral over fields, hence is profinite. A hypothetical nonempty open outside the closures of the two branch opens contains a clopen piece of this complement; that piece is also clopen in the total special fibre, contradicting connectedness. The common node specialization yields the two strict branch primes in the normal local overring. No hidden finiteness of normalization or dimension-two assertion enters this argument.

The Goldman double proves ((H_0)) for every sheaf of sets using strict-local stalks and the open equality locus. The complement of the closed overlap is exactly the generic point, so equality on its nonempty closed part forces equality on the whole overlap. Mayer–Vietoris gives the two first-cohomology groups and the explicit direct-summand retraction. The broader Jacobson-overlap proposition is separately valid without a domain hypothesis: the symmetric difference of finite-cover clopen extensions misses a Jacobson ideal and must be empty. Its cohomology calculation has connected overlap and strictly local charts, as required.

Strict henselization preserves the two nonempty clopen pieces in the main construction, normality, and the field localization. The equalizer argument proves nonseparatedness. The principal-ideal and prime-avoidance argument proves non-Noetherianity. The dimension-two sufficient-input corollary is correct on its own stated assumptions, and the text explicitly declines to infer that dimension for the constructed ring.

### Supported cohomology and the cyclic test

The universal degree-zero condition gives full faithfulness on finite étale covers and injectivity on torsor (H^1), including nonabelian groups. Its use without quasi-compactness agrees with the stated SGA 4 qualification. Applying it to extension by zero proves the low-degree vanishing. The localization sequence then gives exactly the all-degree criterion in terms of (H^q(X,j_!\mathcal G)), (q\geq2).

The cyclic test retains quasi-compactness and quasi-separatedness where filtered colimits in cohomology are used. The construction of an acyclic torsion over-sheaf is valid: injectivity gives divisibility of every section group of the ambient injective sheaf, its (m)-torsion is acyclic, and the filtered union over (m=r!) remains acyclic on a qcqs scheme. This establishes the supported degree-two implication without assuming that an arbitrary torsion injective is injective in the category of all abelian sheaves.

The finite-presentation refinement uses the exact constructible embedding theorem, Stacks Tag 09Z7, finite direct-image exactness and base change, SGA 4's monomorphism transfer, and constructible approximation. The source assertions match the finite, finite-presentation, and cyclic prime-power quantifiers. The (H^2)-injectivity consequence is also part of the cited SGA 4 criterion.

### Descent, coefficients, and nonabelian scope

The henselized cover is fpqc and a (v)-cover for the reasons proved. The tensor-square idempotent has a unit denominator inherited from one factor; no Jacobson property of the tensor-product ideal is assumed. The two field embeddings and multiplication map show that the idempotent is neither zero nor one. Its disappearance under henselization establishes the claimed failure of coverage.

The one-sheaf Kummer example now cites the exact known computation. The nodal constant-integer example credits the AHHR/Česnavičius construction, uses SGA 4 IX 3.6(ii) for the normal vanishing, and supplies the explicit normalization calculation giving the entire group (mathbb Z). Tag 03QP is the correct finite direct-image citation. The additive example keeps (i^{-1}\mathcal O_X) in the category of abelian étale sheaves, proves the ind-étale structure-sheaf bridge, and cites the GKU nonzero class without re-proving the published theorem.

Bhatt–Mathew Theorem 6.11 is stated with arbitrary torsion abelian coefficients and a finitely generated ideal, with no added Noetherian assumption. The historical Fujiwara attribution is through the opened modern remark. The HHW statements retain truncated torsion spaces. Their full containing-open version is included, and the extension to non-quasi-compact opens is made precise by restriction to quasi-compact opens and descent. There is no unsupported nonabelian extension of Theorem A's nonproper case.

The bibliography now has the correct Duke metadata for Bhatt–Mathew and the checked GKU v2 reference. The version comparison did not find a mathematical change between GKU v1 and v2. No known example or modern theorem is presented as a new theorem of this paper.

## Pass 2: concrete statement and exposition fixes

| Priority | Location | Requested change and reason |
|---|---|---|
| Statement precision | `corollary-closed-point-criterion` | Replace the reference to objects “as in Theorem A” by the explicit ambient hypotheses: (A) Noetherian, ((A,I)) henselian, (X/A) separated and finite type, and (Z=X\times_A A/I). Otherwise the wording can import the very closed-point condition being characterized. This was also independently identified by the SA23 worker and is already queued by the root. |
| Statement precision | `proposition-cyclic-torsor-test` | Restate that (i:Z\hookrightarrow X) is closed and satisfies ((H_0)), with (j:U=X\setminus Z\hookrightarrow X), and that (X) is qcqs. The current “in addition” is understandable in sequence but makes the proposition depend on an unstated inherited hypothesis when cited alone. |
| Direction of a citation | Proof of `proposition-known-henselian-criteria` | Say explicitly that henselianity implies ((H_0)) by Tag 09ZH, and that Tag 09ZI gives the torsion conclusion. The present “forward affine implication” can point in the opposite direction from the order of the displayed equivalence. The converse via Tag 09XI remains unchanged. |
| First-use notation | Before the finite-clopen criterion | Define (operatorname{Clop}(T)) as the set of open-and-closed subsets of (T). The criterion is central and the notation currently appears without a definition. |
| First-use notation | Opening of the supported-cohomology section | After introducing (j), say that (j_!) denotes extension by zero. This makes the obstruction proposition immediately readable rather than requiring the reader to infer the notation from its proof. |
| Explicit calculated generator | End of the nodal normalization calculation | State that the image of (1\in H^0(\{o\},\mathbb Z)) under the connecting morphism is a generator of (H^1(Z,\mathbb Z)). The argument already proves this; the sentence fulfills the earlier promise to determine the generator. |

Two optional clarifications can be made without changing any result. Define “strictly local” once as the spectrum of a strictly henselian local ring, whose residue field is separably closed. In the Nagata witness, write “choose (d) with (d^4=t), and put (b=d^{-7}x)” if an entirely explicit convention for the fractional powers is desired. The current fractional-power notation has the usual consistent interpretation, so this is not a mathematical defect.

The proof overview and source-credit table are useful. The positive and negative arguments remain readable as distinct constructions, and the final scope section correctly leaves intermediate geometric classes undecided. No reorganization or additional example is required for the intended research readership.

## Additional primary-source passages opened during these readings

The complete local Stacks statement/proof units for **03SA** and **09Z7** were opened specifically to check the constructible approximation and finite-presentation refinement. The SGA 4 XII **6.5**, **6.6**, and **6.13** statements were read directly in the attached French TeX. The whole statement and proof of SGA 4 IX **3.6**, together with the opening of **3.7**, were read to check the constant-integer vanishing and its actual hypotheses. The root owns the separate complete-proof opening for XII 6.5–6.6; this review does not claim to have independently reread those lengthy proofs during the final two passes.

These readings supplement the already recorded Nagata, Stacks, Bhatt–Mathew, GKU, HHW, and AHHR source audits. They do not promote unrelated omnibus ledger items, unresolved archival readings, or novelty questions to checked status.

## Targeted confirmation after the requested edits

The root applied the requested statement and notation changes, together with both optional clarifications. The revised manuscript SHA-256 is **`debddae4100122a4f77d8bd134ae3da5acd971a8d95cf7eb958e46ee930ae324`**. The changed passages were directly reread on 29 November 2026: the closed-point criterion now states only the ambient assumptions; the cyclic-torsor criterion explicitly retains the closed immersion and ((H_0)); the affine citation direction is explicit; `Clop`, extension by zero, and “strictly local” are defined; the nodal generator is the image of (1) under the connecting map; and the Nagata fractions use one specified fourth root (d), with (a=d^8/x) and (b=d^{-7}x).

All requested changes are correctly implemented. No new mathematical issue was introduced. This is a targeted confirmation of the edits after the two complete readings, not a claim of two additional full readings of the revised source. The root retains responsibility for the fresh build and final page-image checks.

A final standalone-statement reader subsequently requested that the discrete-valuation-ring sentence explicitly retain the closed-point hypothesis. The final source SHA-256 is **`a2ced1637739165557fd45cc823d1004263f21e13d1a8d119dea3f22ba57f4e1`**. The corollary was directly reread: it now applies Theorem A to separated finite-type schemes over a henselian DVR **whose closed points lie in the closed fibre**, without a flatness hypothesis. This makes the necessary inherited condition explicit and is correct. This additional targeted confirmation does not constitute another whole-paper reading. The root reports that the changed page and all final page images have been inspected separately.

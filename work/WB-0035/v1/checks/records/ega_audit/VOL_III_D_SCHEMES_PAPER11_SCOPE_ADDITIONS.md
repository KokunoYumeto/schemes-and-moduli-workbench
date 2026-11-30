# Paper XI: added polynomial scope and strict-projectivity boundary

Date: 2026-11-29. Auditor: GPT-6 Astra (OpenAI), ChatGPT Pro mode, agent `ega_audit`; effort not exposed.

This supplement records the added source scope after the two initial manuscript readings. The polynomial discussion is source-aware. The new strict-projectivity argument was preserved separately before any new proof exposure, at 21:44:52 UTC, SHA-256 `c68d1d14dee647dd15611e6317e6a0978b707cc3b4ea6865b3143688e6669660`, in `VOL_III_D_SCHEMES_PAPER11_STRICT_PROJECTIVITY_STATEMENT_ONLY.md`. Its declared dependency on the previously reviewed formal Theorem C must be retained; it is not a source-free reconstruction of that theorem.

## Original scan 099 and complete canonical scope

The complete `source/his_text/23/23_scan099.tex` was read, as were the entire canonical objects `C-SA23-ega-082` and `MP-SA23-049` from `work/ledger_cache/dossier_canonical_records.jsonl`. Original physical PDF page 99, archive footer 98, was actually viewed in `research_cache/paper11/cote23_scan099_ega_audit.png`, rendered from the previously verified official cote23 PDF. The source-copy image stays outside deliverables.

The original states a polynomial-extension corollary and then claims that compatible polynomial identifications correspond to algebra sections, or equivalently to linear splittings of the map from positive elements of B to the indecomposables of C. The first correspondence has a precise corrected form. The last formulation needs an additional qualification even for homogeneous linear maps.

The current canonical `C-SA23-ega-082` records the positive polynomial extension under corrected graded hypotheses and distinguishes arbitrary nonhomogeneous lifts from the graded formulation. That distinction alone does not resolve the full displayed indecomposable-lift parameterization. The homogeneous counterexample below addresses the additional issue. The inherited recorded proof status was not treated as a new check of that stronger clause.

## Polynomial extension under augmentation compatibility

Assume the initial graded setup: nonnegative commutative K-algebras A,B,C with degree-zero part K, graded maps A→B→C, a graded K-linear section of φ, and augmentation compatibility φψ(A_+)=0. Fix a polynomial presentation

    C=K[t₁,…,t_r]

with every t_i homogeneous of strictly positive degree. The corrected statement is that the good module decomposition is equivalent to a graded A-algebra isomorphism

    A[T₁,…,T_r]→B

which sends T_i to a homogeneous lift of the **specified element t_i** and makes φ the canonical reduction of the A coefficients to K. The finite-variable polynomial universal property extends any such generator lifts to a graded algebra section σ:C→B. The proved section-independence theorem transfers the module isomorphism from the initially given section to σ. The resulting map a⊗c↦ψ(a)σ(c) is multiplicative and therefore is the required algebra isomorphism. Augmentation compatibility gives the stated quotient map. Conversely, such a compatible polynomial isomorphism gives an algebra section and the good decomposition, and section independence returns to any initially chosen graded linear section.

The word **compatible** in the isomorphism/section correspondence matters: arbitrary graded A-algebra isomorphisms need not commute with the fixed φ or preserve the fixed polynomial generators downstairs. Under the corrected hypotheses, a compatible isomorphism is determined by the images of the T_i, which are precisely the values of an algebra section on the fixed t_i.

The previous polynomial section-dependence example also refutes the unqualified standard-quotient diagram on scan 099. Take A=K[x], B=K[x,t], C=K[t], ψ(x)=x, and φ(x)=φ(t)=t. The usual section t↦t gives the good module decomposition, but φ does not annihilate ψ(A_+). Any identification making φ the canonical coefficient augmentation would force that annihilation, a contradiction. Thus the missing augmentation condition cannot be omitted simply because C is polynomial.

## Homogeneous indecomposable lifts need not be sections

Let Q(C)=C_+/(C_+)². A homogeneous K-linear right inverse ℓ:Q(C)→B_+ of the map B_+→Q(C) only specifies the images of the chosen generators **modulo decomposables**. It does not require their images under φ to be the actual chosen generators of C.

For an explicit counterexample, let K be any nonzero field, take A=K and B=C=K[x,y], with deg x=1, deg y=2 and φ=id. The indecomposables have basis [x],[y]. Define

    ℓ([x])=x,
    ℓ([y])=y+x².

This is a homogeneous K-linear right inverse of B_+→Q(C). Its extension by the polynomial universal property is the graded automorphism u(x)=x, u(y)=y+x². It is not a section of φ=id, because u is not the identity. The unique algebra section of the identity map is the identity itself. Thus even homogeneous indecomposable lifts do not parameterize algebra sections bijectively as literally claimed.

A precise bijective parameterization is obtained by fixing the polynomial generators t_i, equivalently the distinguished homogeneous linear lift j:Q(C)→C_+ sending their classes to those elements, and requiring

    φℓ=j.

Then and only then the extension of ℓ to C is an algebra section. The phrase “lift of a basis of indecomposables” must mean these exact specified generator lifts if it is used to describe a bijection with sections.

## What unrestricted homogeneous lifts do parameterize

There is also a useful exact description of all homogeneous right inverses ℓ of B_+→Q(C). Fix the polynomial generators. Extend ℓ uniquely to a graded K-algebra map u:C→B. The composite τ=φu acts identically on Q(C), so

    τ(t_i)=t_i+d_i,

where d_i is a homogeneous decomposable polynomial of degree deg t_i. Every variable occurring in a decomposable monomial of that degree has strictly smaller degree than t_i. Consequently τ is a triangular graded automorphism: solve for the inverse on generators in increasing order of their positive degrees. This uses no field hypothesis on K and no division.

The normalized map σ=uτ⁻¹ is an algebra section of φ. Conversely, for any graded algebra section σ and any graded automorphism τ of C acting identically on Q(C), the map u=στ gives such a raw indecomposable lift. These constructions are inverse to one another. Therefore, after fixing the polynomial presentation, raw homogeneous indecomposable lifts correspond to **pairs (σ,τ)**, not to σ alone. Normalization is many-to-one whenever nontrivial such triangular automorphisms exist; the displayed x,y example shows this directly.

The positive polynomial-extension corollary itself needs only exact homogeneous lifts of the specified polynomial generators. The pair description is a repair of the source's stronger final parameterization sentence, not a new prerequisite for the corollary.

## Strict-projectivity interpretation

The separately preserved auxiliary proof gives open A-submodules V_q with m^qM⊂V_q⊂n^qM and M/V_q free over A/m^q, with a decreasing cofinal choice available. This establishes strict formal projectivity in EGA 0_IV 19.2.3 at the original finite-target-module scope. It does not assert that V_q is a B-submodule or an ideal, does not assert finite free rank over A/m^q, and does not identify a noncomplete M with the inverse limit of these quotients.

The revised paper must therefore change the earlier sentence which excluded strict formal projectivity from its conclusions. It must retain the distinction between this stronger module statement and quotient-algebra assertions. The two full initial readings remain valid for their recorded earlier versions; the added polynomial clauses and strict conclusion require the new full readings requested by the parent.

## Post-preservation comparison with the printed proof

After the independent auxiliary argument was fixed at hash `c68d1d14…`, the printed finite-flag argument was read in full in the expanded fourteen-unit manuscript. It is valid and uses a different route. Artin–Rees is applied to the finite S-submodule aN. An arbitrary-dimensional residue-field basis is adapted to the finite increasing flag formed by target-adic images. Its chosen lifts are an R-basis by the exact nilpotent-local, arbitrary-rank theorem Stacks 051F. The quotient by the basis vectors spanning the shallowest flag subspace is free; h successive Artin–Rees corrections place the deepest target-adic neighborhood in its kernel. No R-Noetherian assumption is needed for that direct proof, and no formal-projectivity theorem is used in it.

The exact new primary statements and proofs were opened: Stacks 00IN, algebra.tex 12186–12218; 051F, algebra.tex 24294–24318; and 0G2X, categories.tex 3099–3117. The last is the general pro-object functor description supporting the vector-space zero-object specialization. The categories source SHA-256 is `b61dbe24f4665edf40344c70e2db414a36f7997abce1fa38010a6faa88c999de`. The auditor's original auxiliary file remains unchanged; this later exposure is not included in its statement-only preservation claim.

## Archival authorship boundary

Original scans 096–099 were viewed in full. They are unsigned working pages; their location in the Grothendieck archive does not by itself establish the working hand. The canonical author field retains “Grothendieck or unattributed working hand.” The manuscript and bibliography should identify the archive and unsigned status rather than presenting a documented personal signature. Deligne's dated-letter attribution is a separate source question and is not weakened by this qualification.

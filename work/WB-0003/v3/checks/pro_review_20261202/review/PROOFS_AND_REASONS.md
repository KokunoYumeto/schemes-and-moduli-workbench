# Complete reasons and proofs for the revision verdicts

Reader: GPT-6 Astra (OpenAI), ChatGPT Pro mode. Review date: 2 December 2026. The exact runtime actor is retained separately in the structured event records; the manuscript uses the supplement’s required model designation. The reasoning-effort level is inherited and not exposed. No independent or clean-room reconstruction is claimed for this review: the supplied posted proofs, current proofs and earlier referee records were available and read.

The verdicts concern the actual supplied two-hunk diff, which compares a complete assembled paper with only its original characteristic-two component. ASSEMBLY_MAP.json records exact passage reuse from the remaining original components. Thus an added line in that diff is not automatically a newly discovered theorem. The absent named branch_duality original component is not represented as opened; its assembled posted proof was read in full.

## Alpha-p

This is the complete replacement for the cited shortcut in posted lines 69, 114 and 540–545. The construction and its root-algebra theorem are proved earlier in the same paper, and are used here at their stated scope; the correction does not reprove those prepared inputs.

Let Y be the constructed smooth projective connected surface, L its very ample line bundle, and H a smooth connected member of its linear system. The seed theorem and the explicit root algebra give H¹(Y,L⁻¹)=k and H¹(Y,L⁻ᵖ)=0: every summand in the latter is H¹(S,Q⁻ʲ) with j≥p≥2. The divisor sequence 0→L⁻¹→O_Y→O_H→0, together with H⁰(O_Y)=H⁰(O_H)=k, identifies H¹(Y,L⁻¹) with the restriction kernel in H¹(Y,O_Y). Choose a nonzero class c there.

Taking pth powers maps the divisor sequence for H to that for pH. The resulting map from H¹(Y,L⁻¹) to H¹(Y,L⁻ᵖ) is zero, so F(c)=0 in H¹(Y,O_Y). In fppf cohomology the exact sequence 0→α_p→G_a→F G_a→0, and surjectivity of Frobenius on k, identify H¹(Y,α_p) with ker(F:H¹(Y,O_Y)→H¹(Y,O_Y)). Thus c lifts uniquely to a nonzero α_p-torsor T. The same injection for H and functoriality show that T restricted to H is trivial.

For coordinates t,u with t^p=u^p=0 define e(t,u)=Σ_{j=0}^{p−1}(tu)^j/j!. All denominators are units. The binomial theorem proves e(t,u+v)=e(t,u)e(t,v): terms with total degree at least p on the right vanish because of t^p=0, and the smaller-degree coefficients agree. Interchanging the roles of the variables proves e(t+s,u)=e(t,u)e(s,u), using u^p=0. The constant coefficient is one, so these are invertible functions. This is a character in both variables.

Choose an fppf cover trivializing T and its additive cocycle u_ij. The functions e(t,u_ij) satisfy the multiplicative cocycle identity, and hence descend a line bundle on Y×α_p. It is trivial at t=0, and multiplicativity in t gives a group-scheme homomorphism φ:α_p→Pic_{Y/k}. Modulo t² its transition functions are 1+t u_ij. Its tangent vector is precisely c, by the functorial Picard tangent formula H¹(O_Y); consequently φ is nonzero. The restricted torsor is trivial, so the associated line bundle on H×α_p is trivial and restriction composed with φ is the zero group homomorphism. This proves the exact theorem statement, without a smoothness assumption on Pic⁰ and without treating arbitrary Picard functor points as group homomorphisms. The one-dimensional tangent kernel already follows from the divisor sequence.

Kweon Theorem 7.6 and Question 7.7 retain their contextual role. The recorded source check identifies a higher-height Cartier-duality mismatch in the printed argument; this is not a claim that the theorem itself is false. Only the height-one direct construction above is used here. The separate 1 December referee checked this complete argument, and the parent completed a further targeted exposed check for this review; both local repairs passed, as recorded in records/continuation_p02_review_targeted_root_20261202.md and its companion JSON. The exact universal-character program was rerun, including its deliberately false truncated-character control, but finite cases do not prove the cohomological input.

## Zhang

The current remark is retained, with Zhang’s existence theorem credited. Its two repairs are local statements, not a replacement theorem.

In the local Frobenius algebra from arXiv:2210.00967v4 §2.2 the target has rank p^n and basis 1,w,…,w^(p^n−1). The symmetric-power source has rank a+1 and sends its monomial basis to 1,w,…,w^a. Therefore the displayed map is an isomorphism at a=p^n−1. It cannot be one at a=p^n, since the ranks differ. This verifies both the corrected endpoint and the failure of the printed endpoint.

In the final step of Theorem 4.2, let E=R¹φ_*H^(−p^m). The stated locally free quotient E^∨→O_C(p^m Q−N) is surjective. Dualizing this quotient of vector bundles gives an injection O_C(N−p^m Q)→E. Global sections preserve injectivity, so H⁰(O_C(N−p^m Q)) injects into H⁰(E). Taking the dual of H⁰ of the original quotient would be a different operation and does not give this conclusion.

For the example actually used, choose the homogeneous polynomial Y^ell, n=m m₀ with m₀ odd, ell=p^m+1 and Q=∞. Example 2.4 gives N=(p^n ell−3)∞. Hence N−p^m Q=(p^n(p^m+1)−3−p^m)∞. Since p≥2, m≥1 and n≥m, the coefficient is at least p^(2m)−3≥1; the smallest value is one when p=2 and m=n=1. This is an explicitly effective divisor, so its constant section is nonzero. The corrected injection therefore proves the required nonvanishing. The argument uses explicit effectivity; positive degree by itself would not suffice. The other construction inputs remain those of the cited version and are not newly certified by this local repair.

## Mukai

The corrected statement concerns a blowup f:X′→X of the smooth surface at the specified smooth center and an invertible sheaf L on X. The prepared birational comparison supplies f_*O_{X′}=O_X and R¹f_*O_{X′}=0 in this smooth blowup case. Projection formula then gives f_*f*L⁻¹=L⁻¹ and R¹f_*f*L⁻¹=0. The low-degree Leray sequence yields H¹(X,L⁻¹)≅H¹(X′,f*L⁻¹). Thus all three inverse signs in the source’s vanishing discussion are required. This proves the local correction, and explains why the current wording cites only the smooth blowup case rather than an unspecified general regular-target result. The prepared birational theorem is cited, not reproved.

## Comparisons

Lauritzen–Rao’s supplied original proof has n≥3 and p≥n−1, dimension 3n−3 and nonvanishing in degree 3n−4. Consequently that result is at least six-dimensional and does not assert the H¹ surface conclusion. Lauritzen’s §4.2 supplies a homogeneous embedding comparison. Bhatt’s Proposition 7.2 obtains generation by adjoining roots, while the present affine-coordinate argument supplies the separately proved embedding conclusion. The bounded primary receipts retain these distinctions.

Takayama arXiv:0805.0524v4 §5 defines the family used here. Its claimed nonvanishing for all positive a uses a direct-image expression subsequently corrected by Zheng. The complete proof here instead shows vanishing for every a≥ell using a small-symmetric-power argument at a=ell followed by divisor-sequence injections; for a<ell its exact index conditions produce the stated boundary correction. Thus the family is credited to Takayama, the earlier repair to Zheng, and neither erroneous source range is imported as a premise.

Bernasconi–Valloni Theorem 2.18 and Propositions 3.13–3.14 have the recorded Frobenius-power generation, field-of-definition and point-separation hypotheses. These do not imply very ampleness of the original nonvanishing bundle. The manuscript states no arithmetic consequence from those results. Zhang’s high-negative-power theorem concerns H¹(H^(−p^m)) for a chosen ample H; it does not assert that H is generated or very ample. These comparisons justify the narrower current wording and identify no new theorem.

## Credit

The complete posted fourth version contains Theorems A–C, their seed and root proofs, the family range, and the characteristic-two invariants. The supplied original root, embedding, family, restriction and source-correction components are exact contiguous passages in that posted text; the all-characteristic component matches on each side of its missing named branch input. The unchanged characteristic-two component also matches exactly. These literal comparisons, recorded with hashes and line locators in ASSEMBLY_MAP.json, are the evidence for attributing the constructions to the earlier public treatment. The reference to public v4 therefore replaces the older-v3 predecessor citation for this next version.

The integral weak Lefschetz work is separately cited for overlap and its distinct crystalline statements. The supplied overlap receipt reads its title, common explicit surface, Theorems A–C and overview only. No full crystalline-proof reading or independent novelty claim is inferred. The current paper proves its own coherent surface input in full.

## Abstract

The revised abstract changes order and length, not mathematical scope. Its first sentence is Theorem A. Its Picard sentence is the divisor sequence and the complete Alpha-p proof above. Its seed and root sentences are Proposition allp-Q and Theorem B; its numbers are Theorem C. Its final family statement is the exact range plus the cuspidal-fibre obstruction. Each has a complete proof in the included next-version source, whose 24 proof environments are byte-identical to the pre-review current source. The abstract is 161 whitespace-delimited words and preserves the attribution boundary explicitly. There is no new result requiring an additional mathematical insertion.

## Scope

A nonreduced group-scheme kernel can have only one geometric point. The tangent and alpha_p conclusions therefore leave the geometric-point injectivity problem open. Nothing in the root algebra minimizes cover degree, irregularity, embedding dimension, or finite field of definition. The good ordered basis is selected from a nonempty open; no specific coefficient matrix is claimed. The current open-problem paragraph retains these exact limitations and replaces only the relative process phrase about a following paper.

## Provenance

The title footnote, CC0 dedication and both workbench URLs are retained. The manuscript’s model designation follows the supplement’s exact naming requirement. The source exposes no numerical effort setting for this run, so the text says inherited and not exposed. The Claude Opus 5.5 effort-max check dated 30 November remains explicitly historical. The 1 December separate referee read all proofs, but its statement-only root reconstruction was complete, its all-characteristic attempt failed, and its characteristic-two attempt remained partial before exposure. This review does not upgrade those events. It is an additional complete exposed proof comparison, not a new clean reconstruction.

The current finite programs were actually rerun on 2 December in a separate temporary directory. Their unchanged outputs contain historical production text dated 1 December; the execution receipt records the new invocation date without silently rewriting that program provenance. Finite identities, 11,939 indexing cases and the 556-section linear system are controls; they do not verify global geometry by enumerating the enormous root cover. The revised closing sentence states exactly the present review’s date, model, compared versions and presentation changes. No blanket completeness, human verification or formal verification is claimed.

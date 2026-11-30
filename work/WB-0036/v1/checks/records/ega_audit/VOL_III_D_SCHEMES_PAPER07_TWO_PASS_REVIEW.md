# Paper VII: two complete reading passes

Date: 2026-11-29. Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed by the runtime; agent ega_audit.

## Material and event boundaries

The manuscript is papers/07_adic_cohen/VOL_III_D_SCHEMES_07_adic_cohen.tex. These are reading and proof-review events after exposure to the source proofs. They are not statement-only independent reconstructions. The reviewer has not read the other worker's independent reproof record.

Before the two final readings, the initial complete 763-line draft was read for source/proof comparison. Its SHA256 was 8be2b51cfda04b5f8e37567399f27c196d88d2910cb024638a155d8c0eaaaca4. Later mathematical additions received direct proof checks before the final readings.

The **expert pass** read the entire stabilized 908-line source, from title and abstract through every statement, proof, scope discussion, method statement and bibliography source. The manuscript SHA256 was 0c8af266e683e4c8f4afde96a86f93964fbe3e9ac9a308417184f089214ba3ec. The generated bibliography at that moment still preceded the two newly added references; the refreshed complete bibliography was read subsequently.

The **newcomer pass** separately reread the entire source in its printed order. It began at the same 0c8af266… version. While that reading proceeded, the parent made the small changes leading to SHA256 9b4f8c8ec4d871e2713206f91a7984222812fe9a1feff64a3f9c0bc14c9814f2. The concluding ranges of the newcomer pass read that newer version, including the fourth comparison equivalence, expanded finite-nilpotent iteration and explicit noncomplete-coefficient boundary. The newly inserted quotient-completeness sentence in B(ii) was then read separately. Thus this record distinguishes a full reading plus targeted changes from a claim to have read an unchanging file twice.

Subsequent wording changes and the additional inverse-continuity proof were read at manuscript SHA256 8ef4ad747bde7ed7c3ba2b7d1fa588d53c89a63cbd2eb2263f6e876dd0a3c42e. Bibliography source SHA256 at that targeted pass was 5aea4e846387fe74406dcf0d8c9438143476db0f53151470b50849eb572edcc8; generated bibliography SHA256 was 220292475b5db94f4908757916a9565ff4fa99dc908da5ecace6717fed8ca05c.

## Expert reading

No mathematical gap was found. The exact proof findings are recorded in VOL_III_D_SCHEMES_PAPER07_ADIC_COHEN_SOURCE_AUDIT.md. Particular attention was given to:

- Arbitrary-rank differential projectivity on each adic quotient, and the use of the nonpositive cotangent complex.
- The completion comparison on every residue fibre and the unrestricted Noetherian derived-category scope of Neeman's detection lemma.
- Derived Hom and countable inverse limits without a compactness assumption; surjectivity of the Hom tower.
- The prescribed infinitesimal-kernel map in the obstruction theorem, flatness of the constructed extension, exact completion, and the identification of the automorphism group.
- The Artin–Rees pro-zero Tor system in B(i).
- Cofinal projective quotients, arbitrary-rank projective lifts, finite generation of the base kernel, algebraic bijectivity and actual inverse continuity in B(ii).
- The complete adic comparison for a potentially noncountable basis of base ideals. Only an auxiliary sequence is chosen, and closedness recovers all other components.
- Uniform topological nilpotence, openness of powers of an open ideal in an adic target, and the flatness condition being on the target.
- The exact necessary and sufficient Noetherian quotient criterion for the completed tensor product.
- The characteristic-zero diagonal-ideal counterexample.
- The Artinian-base regular-sequence corollary, including unrestricted free rank and the empty-sequence boundary.

The known results are credited with exact source locators. EGA's complete-local theorem is distinguished from the nonlocal square-zero theorem in both directions of scope. Pérez Rodríguez's result is restricted by pseudo finite type. The classical tensor-product phenomenon is credited to Magarian–Mott, and the analogous local residual-tensor criterion is credited to Tabaâ.

## Newcomer reading

The paper supplies the required definitions before the main results. It distinguishes ordinary algebraic cotangent complexes from the adic lifting property, explains the two module conditions, and states precisely which topology belongs to each algebra. The overview gives a usable route through the cotangent argument before the technical proofs begin.

The proof of Theorem B before Theorem A is justified by their dependence. The change-of-rings calculation names the error term and explains why Artin–Rees eliminates it. The product construction makes the topology of the candidate lift visible. The comparison section states its uniform nilpotence convention rather than relying on an ambiguous use of “topologically nilpotent”.

The source discussion does not treat an undefined historical symbol as a mathematical hypothesis already understood. The elementary rational-number example correctly demonstrates that flat formal smoothness does not supply the module conclusion. The completed-base-change and regular-sequence additions have their own complete statements.

The boundary paragraph explains why finite nilpotent iteration is justified and why it does not supply infinite-tower effectivity or the noncomplete local result.

## Requested fixes and their confirmation

| Finding | Requested correction | Status at the targeted reading |
|---|---|---|
| B(ii) invokes completeness of the quotient without an explicit preceding sentence | State that $B_0$ is complete as a quotient of complete Noetherian $B$, citing 00MA | Applied and checked at 9b4f8c8… / 8ef4ad… |
| The bibliography had lowercased the mathematical $L$ in the Blickle–Fink title | Protect the capital in the BibTeX title | Applied; refreshed generated bibliography shows $L$ correctly |
| “The draft's two module conditions” could imply both are defined in the source | Say “the two module conditions relevant to the draft” | Applied and checked |
| The Pérez comparison changed her exact term to “finite-presentation portion” | Retain “pseudo-finite-type portion” | Applied and checked |
| The notation rad could be mistaken for a different radical | Identify it as the Jacobson radical | Applied and checked |
| Preservation of derived limits could leave a hidden compactness concern | Explain that derived Hom is a right adjoint in its second variable | Applied and checked |
| The added inverse-continuity proof reused $T$, already used for the kernel of $h$ | Rename its square-zero endomorphism, for example $\Delta$ | Applied as Delta in the final notation candidate and checked; see confirmation below |

## Targeted mathematical additions

The fourth equivalent condition in the comparison proposition is correct: algebraic bijectivity together with the reduced homeomorphism suffices by the inverse-topology part of the proof. The finite nilpotent iteration is justified because $I^r/I^{r+1}$ is square zero for $r\ge1$, and every intermediate application preserves the theorem's Noetherian, complete, flat and smooth hypotheses.

The added second inverse-continuity argument was read and checked in full. Strict projectivity of $B_0$ implies formal projectivity, so part (i) makes $B$ formally projective. Every coordinate $B\to D_{0,n}$ therefore lifts continuously to the discrete module $D_n$. Their product $U$ is continuous. Its composite with the previously constructed algebraic isomorphism $h$ is $1+\Delta$, where $\Delta(P)\subset IP$. By linearity $\Delta(IP)\subset I\Delta(P)\subset I^2P=0$, so $\Delta^2=0$. The displayed continuous inverse $(1-\Delta)U$ follows. The direct Artin–Rees proof remains independently valid.

The two new references were present in the refreshed generated bibliography, which was read in full. The reviewer also inspected the actual original images for all seven cote 22 leaves and the critical printed pages of Neeman and Magarian–Mott. These source-image inspections are distinct from whole-paper PDF layout review, which belongs to the root's page-inspection record.

## Review conclusion

The proof and exposition gates pass for the mathematical content reviewed here; the final notation and disclosure confirmations are recorded below against their exact hashes. No mathematical statement has been narrowed as a result of these two readings. No whole-paper visual-layout review or independent-model validation is claimed by this record.

## Targeted notation confirmation

The 929-line candidate with SHA256 a8fd1c0f0ad52b878d96326e82af8ea6b054bc1224cf950b92f1f565b97d7850 was inspected at the changed paragraph. The alternative inverse-continuity proof now consistently uses the endomorphism $\Delta$, without colliding with the earlier kernel notation. All requested mathematical, historical-scope, wording and notation fixes have passed. Only the final verification disclosure and its final-source hash remain to be appended; they do not change the proved statements.

## Final candidate confirmation

The final source SHA256 is **e7ca19202806ea5e9b494f91ec768a8576ccee43b11d440c9be0a00583dab6d6**. The abstract and complete closing verification disclosure were opened at this exact hash. The disclosure distinguishes the same-model statement-only reconstruction with independently consulted published inputs from this reviewer's after-exposure complete expert/newcomer readings and targeted corrections. It does not claim formal verification, a different model, or human checking. The root separately reviewed the independent worker's full reconstruction; this reviewer did not inspect it.

All requested corrections and final targeted checks are complete. **The mathematical and exposition review gate passes for this final candidate.** Whole-paper final PDF page inspection and deposit remain the root's separately recorded responsibilities.

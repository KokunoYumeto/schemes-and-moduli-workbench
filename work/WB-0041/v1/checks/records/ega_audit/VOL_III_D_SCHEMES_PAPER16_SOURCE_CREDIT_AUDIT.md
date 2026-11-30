# Paper XVI: bounded original-source audit

## Outcome and limits

The nine reserved TRACE bodies agree with the pinned original Lean declarations at the scopes recorded below. The signed Gram scalar is nonnegative under negative-vector hypotheses; normalized period maps produce positive rank-one operators; finite-target families and integrated normalization have different continuation requirements; and the source decay estimate supports the natural-boost obstruction.

**Credit correction:** balanced inertia is already explicit in the original proof of `gNonneg_of`. DET-10 should explain and credit that argument. The actual quantum highest-weight theorem and Bessel normalization/projector exports were also located and read, permitting precise theorem citations rather than citations only to proposition definitions.

This is a source-aware audit by GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort is not exposed. It is not a blind reconstruction, a local Lean run, a complete imported-proof-closure replay, or a manuscript review. No future blind proof has been opened. No central table or manuscript has been edited. Reading was complete by **2026-11-30 01:59:17 UTC**; the metadata gives the later sealing time.

All references below mean Alpöge (2026), original-source mirror at commit `40e56bab026552e089d7afcfeff08d2defb9c005`; paths are relative to `src/`. The earlier sealed TRACE primary-source audit established the announcement and external-verification provenance. Those reports were not rerun or freshly reread here, and do not imply personally checking the complete development.

The companion source table gives every cache SHA, URL, exact read range and limitation. It separates complete files, partial passages, discovery-only imports, unread cached files and one failed guessed path. All nine ledger bodies were read in full at zero-based indices 25–29, 31–33, 41 of `work/ledger_cache/TRACE_DET_source_records.jsonl`; its SHA is in the metadata.

## 1. Signed Gram scalar and existing balanced-inertia proof

The complete `Formalism/FormalDegreeBessel/StatementG.lean` uses `herm(H,v,w)=w*Hv`. In conjugate-first notation (h(v,w)=v^*Hw), its Gram matrix has entries (h(v_i,v_j)), requiring no extra transpose or conjugation correction. The ambient signature is ((r+k,r+1)). Middle support means vanishing outside coordinates (r,\ldots,r+k), and (T(z)=-h(z,z)).

Its identity is
\[
G_f=|D_{r+1}|^2-T(z)T(z')|D_r|^2=(-1)^{r+1}\det M.
\]
`GGram` 165–168 needs the two support conditions and (g^*Hg=H). `GNonneg` 170–172 adds (T(z),T(z')>0). The actual exports are `FinalG.lean` 21–22. Retain the printed hypotheses even where a proof does not use one argument.

The complete final theorem proof `gNonneg_of` in `FormalDegreeRatio/GNonneg.lean` 302–397 was read, together with its setup 290–301. It separates the singular case, bounds each inertia index by (r+1), obtains equality from matrix size (2r+2), and rewrites the scalar as (\prod_j|\lambda_j(M)|). Balanced inertia is already part of the primary proof. Auxiliary lemmas 29–289 were not all replayed.

The TRACE two-point counterexample uses (r=0,k=2) and source-admissible negative vectors, giving (K(s,t)=\sinh^2(t-s)). Its zero diagonal and positive off-diagonal refute kernel positivity without contradicting scalar nonnegativity. The determinant-line and Lorentz-projection arguments retain this distinction. For (k=0), the full Gram determinant vanishes by dimension; for (k=1), the ambient top exterior power is a line.

## 2. Quantum determinant, exterior operations and interlacing

`Formalism/RealPlaceAnalysis/StatementE.lean` 9–18 uses `List.ofFn(...).prod`, with factors in increasing column order. Only the identity permutation contributes leading coefficient (1_A), giving degree (n) in a nonzero complex algebra. The zero algebra needs the stated degree qualification; (n=0) gives the empty product (1_A). This is finite and algebra-valued, with no Hilbert-space or trace-ideal assumption.

`GlRel` is the matrix-unit commutator relation (`StatementA.lean` 10–12); `IsHW` gives diagonal eigenvalues and annihilation by (E_{ab}), (a<b) (`StatementB.lean` 16–18). The actual theorem `Formalism.REAL.quantumDetHighestWeight_holds`, in `RealPlaceTaylor/QuantumDetHighestWeightHolds.lean` 68–106, proves
\[
q\det_E(u)v=\prod_{j=0}^{n-1}(u-j+\nu_j)v.
\]
The entire 108-line file was read. The proof uses the largest moved column of a nonidentity permutation: later diagonal factors act first, then a raising operator kills the vector. The stated theorem retains `GlRel`, though the triangular proof does not use it. The centered substitution (u=Y+(n-1)/2) is exact.

`Development/AbelianVarietyTheory/Definitions/Jets/SumIoPrAlt.lean` 104–110 defines finite compound matrices and wedge coordinates. `CompanionTheory/AutomorphicTheory/BesselWaveGrids/ProductMoment.lean` 44–50 proves the exterior-pairing/leading-minor identity; its complete initial wedge subsection was read. The application in `FirstNormAddSubsetIndicatorLe.lean` 269–289 preserves the coefficient
\[
\epsilon_I\kappa_{1,I}\overline{\kappa_{0,I}}d_I.
\]
`TensH` explicitly allows (\epsilon_I=\pm 1). Coincident side maps do not eliminate that sign. The complete conditional `block_projection_bessel` export was read; its implementation and the full 687-line application file were not replayed.

`RelevantZeroGramTerms.lean` 256–259 confirms the strict `InterlaceS` inequalities, including the last-coordinate clause. STEP7-01's indicator determinant is a separate constructed encoding, not an export located in that unit. The decreasing-list and no-cross-equality assumptions must remain: equality can preserve the triangular indicator determinant while violating strict interlacing. At (k=0), the predicate is vacuous and the determinant is one.

## 3. Period families and continuation limits

`IsBeL` (`SumIoPrAlt.lean` 135–139) gives
\[
\operatorname{be}(x,v)\eta=\langle l(v),\eta\rangle l(x),\qquad x\in R.\mathrm{sm},\ v\in R.\mathrm{TK}.
\]
Using (x=v) requires both memberships. Zero vectors, zero maps and zero weights are allowed; positive formal degree does not establish a nonzero period vector.

`SideFam.lean` 36–45 gives a common target for shifts (n_1(\nu)\le q_0), and a positive degree agreeing with the formal degree at every nonzero vector. The actual existence export is `Gp 91.GlobalTheory.T.exists_family_functionals`, `ThetaBesselIsometries/ExistsFamilyFunctionalsStatement.lean` 17–18. Its complete 50-line implementation chooses admissible maps, zero outside the cutoff, and (d_\nu=c\,\mathrm{fdegHC}(\lambda+\nu)), (c>0). It retains `HypsG`, complete parameter/place data, `Num`, `IsFamG`, and finite-dimensional targets. The complete `IsDSOfIsDG.lean` definitions were read; their imported analytic assertions were not reconstructed afresh. Do not replace these bundles by generic unitary representations.

`bessel_functional_l 2_bound_and_isometry`, `FamilySetupBesselGrowthStatement.lean` 16–17, gives the smooth-vector bound
\[
d_\nu\int\|l_\nu(\sigma_\nu(g)w)\|^2d\nu_q\le\|w\|^2.
\]
Equality and the normalized isometry for (\sqrt{d_\nu}l_\nu) require `NzOn`. Its entire 88-line proof, including the zero-map branch, was read. An integrated bound does not alone bound a sum of point evaluations.

The literal `Num` conditions include (100(q_0+1)\le ga,h). Thus fixed finite (ga,h) preclude (q_0\to\infty) through this theorem. A varying-parameter limit needs compatible spaces/maps and a separate trace bound. A fixed finite target also bounds rank and determinant degree. These are exact hypothesis consequences, not global absence claims.

## 4. Exact Bessel analytic hypotheses

The complete 220-line `MatrixOfBesselTwoSidedAction.lean` was read. Put (n=2r+k+1), (G=\mathrm{UH}(H_{k,r})), and (D=\operatorname{span}\{\sigma(g)w:g\in G\}). `Std`, lines 53–55, requires (k\ge 1), a strongly continuous unitary irreducible representation on a complete Hilbert space, (\|w\|=1), a nonzero sigma-finite supported left-invariant measure, the full Schur integrability identity with (d>0), and
\[
a\ge 2n^5,\qquad \forall u,v\in D\ \exists C\in\mathbb R\ \forall g\in G:
|\langle v,\sigma(g)u\rangle|\le C\,\operatorname{opn}(g)^{-a}.
\]
`opn`, line 15, is the Euclidean operator norm. The constant depends on the pair. No uniform exponential estimate on all Hilbert-space vectors is asserted. `Side`, lines 60–62, includes middle support, (T(z)>0), the specified unitary side representation, a nonzero sigma-finite supported left-invariant subgroup measure, and finite-dimensional (W_p).

`IsBesselMapSm` in `RelevantZeroGramTerms.lean`, lines 281–295, is linear only on smooth vectors, with continuity controlled by finitely many smooth-vector seminorms. It does not say that the raw function (l:H\to W_p) is globally bounded or globally linear. `IsEll`, lines 119–121, additionally supplies nonvanishing on (D) and rank-one factorization on all pairs in (D).

Existence of `IsEll` is a separate export in `ExistsBesselMapRankOneFactorisationTranslateSpanStatement.lean`, lines 7–8. Beyond `Std` and `Side`, it requires smooth (w), `MultOne`, a quotient measure, and `NonVan`. Its full 154-line implementation was read. It obtains a nonzero kernel from the functional formula, then rescales a multiplicity-one Bessel map by a positive square root. These assumptions must remain whenever existence is asserted.

## 5. Normalization, integrability and the actual projector

The complete `Formalism/PeriodIntegrals/BesselPeriodGGP.lean` defines
\[
\operatorname{fdegH}(\mu_G,\sigma,u)=
\frac{\|u\|^4}{\int|\langle u,\sigma(g)u\rangle|^2d\mu_G(g)},
\quad e_u(g)=\operatorname{fdegH}(\mu_G,\sigma,u)\overline{\langle u,\sigma(g)u\rangle}.
\]
`BesselFormalDegreeEqOfSchurOrthogonality.lean`, lines 7–29, proves the degree equals (d) for every nonzero (u). The entire 31-line file was read. There is no extra normalization for the unit vectors in the projector construction.

The complete 102-line quotient norm proof gives the mixed inner-product identity. The complete 139-line projector proof gives, under `Std`, `Side`, `IsQuotMeas` and `IsEll`,
\[
\int\|l(\sigma(g)u)\|^2d\nu=\|u\|^2/d\quad(u\in D)
\]
and
\[
\operatorname{rconv}(e_w)W(y)=d\left(\int\langle l(\sigma(g)w),W(g)\rangle d\nu(g)\right)l(\sigma(y)w),\quad y\in G.
\]
The exact export is `GlobalTheory.T.besselModel_projector_on_line`, `BesselModelProjectorOnLineStatement.lean`, lines 7–8. Here (W) must be almost everywhere strongly measurable for **both** (\mu_G) and (\nu), equivariant, and of finite quotient (L^2) norm. The complete 84-line functional proof supplies integrability of the kernel.

The quotient-measure theorem gives sigma-finiteness and support with its closed-subgroup, Haar and unimodularity hypotheses. Its full 114-line proof was read, including the positive-integrable-weight argument for sigma-finiteness. In the Bessel application, the functional proof explicitly derives the group facts from `Side`. The continuity export and `LintegralBesselCoefficientCompactLe.lean`, lines 29–53, support measurable coefficient representatives on the closed group and zero extension. No density assertion in all ambient (L^2) is needed.

## 6. Compatibility and boost consequences

The mixed norm identity supports the isometry (u\mapsto\sqrt d\,[g\mapsto l(\sigma(g)u)]\) on (D). Replacing (w) by another unit vector in (D) preserves `Std`: the new orbit span lies in (D), and decay restricts. The source includes `Decay.mono`, lines 200–201. Nonvanishing on the new span follows from its positive integrated norm. This concerns one representation, not compatibility across unrelated representation families.

Summable selected weights on orthogonal projections give the stated trace-class sums. Choosing Xi-zero weights realizes a previously specified zero-based operator; it does not derive those weights arithmetically. The signed period expansion is not thereby identified with that diagonal sum.

For the boost on middle coordinates (r,r+k), `Std` gives (k\ge 1), so they are distinct. The source form is positive/negative on that plane and the Euclidean norm is (e^{|t|}). The exact source estimate gives exponential vanishing on (D); density and unitarity extend vanishing, without a uniform rate, to all pairs. Finite-rank approximation gives vanishing for trace-class coefficients. DET-19's no-eigenvector, no-finite-invariant-subspace and compact-commutant consequences retain these assumptions.

Right translation on the coefficient image follows from the representation law. It does not require a unitary action on arbitrary ambient (L^2(\nu;W_p)) classes. The arithmetic comparison depends on the separately established Xi/kernel results; it is not an additional theorem found in these Bessel files.

## 7. Handoff and remaining limits

The failed guessed `FinalE.lean` path was resolved by the actual quantum highest-weight implementation; it is not a source defect. No exhaustive claim about all original modules or any novelty conclusion is made. External certification remains attributed to its reports; this audit ran no Lean process. Only original analysis, URLs, hashes, read scopes, bibliography and scoped events enter deliverables. Downloaded source copies remain under `research_cache/paper16_ega/`.

## 8. Later statement-packet comparison

After the primary audit, the complete 210-line statement-only packet was read, without opening any blind reconstruction. Packet reading completed by 2026-11-30 02:10:17 UTC. Packet SHA256: `f2fcf00ecadf6ca30b17199ce80f8ca21125704e04d5926eb51b957ccfb6da13`.

The q=3 numerical example needs the canonical character qualification already communicated by root. There is one further precision issue in E/F: require the positive-negative coordinate plane to be H-orthogonal to its coordinate complement, or explicitly write H=diag(1,-1) direct-sum H_rest in those coordinates. A restriction of H to the two-plane alone is insufficient for a boost extended by the identity to preserve H. For example, the Hermitian matrix with rows (1,0,1/2), (0,-1,0), (1/2,0,1) has signature (2,1) and the stated restriction, but a nontrivial boost of its first two coordinates changes the cross terms with coordinate 3. The actual source Hpk has the required orthogonal-block property. If the packet's word orthogonal was intended to include the whole complement, this is a clarification of that intent.

No other source-hypothesis mismatch was identified in the audited clauses. Section E deliberately assumes the mixed norm and per-unit-vector convolution identities rather than deriving them from Schur orthogonality alone, and therefore does not suppress the separate original analytic hypotheses. This packet comparison is a separate later scope, not a new whole-manuscript reading.

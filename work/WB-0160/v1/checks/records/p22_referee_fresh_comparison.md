# Post-freeze referee comparison of the independent reconstruction

## Decision, identity, and scope

**Pass for the independent mathematical reconstruction gate.** I found no remaining gap in the frozen reconstruction's mathematical body, including its alternate quantitative parameter construction and its constancy argument. This closes the previously pending independent-proof condition on my mathematical approval of manuscript source c2bd3eacb7f1cbf8ef490423e92643f726cf3ac81d9ce455f5d59da483dff884. The later provenance/credit edit and the final PDF remain separate exact-version checks.

The frozen reconstruction is *records/p22_fresh_independent.md*: 154,193 bytes, 1,460 lines, SHA-256 6da85d1099800594cf2927597c875adcf75a2750feb21fd215500cc53c2fc3f2. Its file mode was 0444 when checked. Root reported a freeze at 01:41:58 UTC and explicitly authorized this comparison only afterwards.

This is a **post-freeze additional check** by the manuscript referee, not a second pre-freeze independent reconstruction. Before that authorization, I had neither read nor contacted the fresh reconstructor or read its output. I read the complete mathematical body, Sections 0–12 and its references, in bounded nontruncated blocks covering lines 1–786: 1–200, 201–398, 399–588, and 589–786. I then reread Sections 4.1–5.3, lines 161–398. Appendix C and Appendix D, lines 1426–1460, were read separately. The initial search-metadata limitation in Appendix A0, lines 787–810, was subsequently read directly when checking the final Method wording. A prior combined extraction of appended exposure material was truncated; that failed output is not counted as reading. I have not independently audited every search-snippet entry in Appendices A–B. Their inclusion and pre-freeze isolation are recorded by the reconstructor and root, not established here by a new surveillance claim.

Reviewer identity remains GPT-6 Astra, ChatGPT Pro mode; the reasoning-effort setting is not separately exposed by the runtime. This is AI mathematical review, not human or proof-assistant verification. I made no edits to the reconstruction or manuscript.

## 1. Structural comparison

The reconstruction proves the same three main statements, including the empty-boundary representation case and disconnected source covers. Its first two proofs use a substantially different quantitative construction.

| Task | Manuscript route | Frozen reconstruction route | Result |
|---|---|---|---|
| Bounded families | Separated partial resolutions and transferred finite Hom complexes | Fixed determinants and extensions of a line bundle by negative line bundles | Both avoid the full monodromy-cover degree in the count |
| Equations for maps | A terminating perturbation formula | Triangular Čech equations solved in a fixed order | Alternate equation degrees remain bounded only by p |
| One class per component | Proper Isom spaces and étale projections | Exact local gauges, trait purity, proper Künneth | Both justify constancy without assuming desired finiteness |
| Fixed field character | Cyclic Frobenius descent on its field cover | A fixed coefficient algebra and a twisted cycle on its connected cover | Both retain actual descent and the degree/phase cancellation |
| Covers | Explicit finite-algebra gluing and algebraization | Chosen local power-series lifts and Saïdi Proposition 1.6 | Both fix complete local algebras and avoid arbitrary discriminant fitting |

The common trace and finite-jet mechanisms are reproved in the fresh record. Their overlap does not identify the alternate extension/Čech and purity arguments with the manuscript's resolution/perturbation and Isom arguments. This is a structural mathematical comparison, not a claim about hidden mental provenance.

Every mathematical step in Sections 0–12 was examined: local trace and slope inequalities; determinant tuples; rank one; extension presentations; all three block equations; jets over arbitrary rings; invertibility; components; constancy; scalar obstruction and local count; coefficient-cover descent; differents; empty boundary; local cover lifts; discriminant; normalization; characteristic-zero count.

## 2. Quantitative construction

### Determinants and presentations

For an a-cycle closing under finite-order \(\sigma\), the determinant equation is
\(\sigma^*D_0\simeq D_0^{p^a}\otimes L\).
If \(\sigma^m=1\), the kernel of \([p^a]-\sigma^*\) is killed by \(p^{am}-1\), prime to p. It is consequently finite étale, and the endomorphism is an isogeny. Its Tate-module eigenvalue estimate gives at most \((p^a+1)^{2G}\le p^{4aG}\) choices. This allows p-divisible order of \(\sigma\). Rank-one scalar rescaling leaves only a solvable \((p^a-1)\)-power equation.

For \(m_0=4p(A+G+1)\), the lower slope bound gives global generation of \(E(m_0Q)\). Rank failure of \(r-1\) sections at one point has codimension two; the incidence over a curve therefore leaves an everywhere-independent choice. It gives
\[
0\longrightarrow\mathcal O_Y(-m_0Q)^{r-1}\longrightarrow E
\longrightarrow D((r-1)m_0Q)\longrightarrow0.
\]
Riemann–Roch bounds its extension space by \(r^2(m_0+G+1)\). Multiple presentations are harmless. Extensions split on both chosen affine charts even though their fixed line factors need not be trivial there. Fixed linear Čech representatives make their cocycles linear. Choosing charts by \(\sigma\)-orbits does not add parameter variables.

### Triangular map equations

Direct multiplication of the triangular transition matrices gives
\[
\delta B_{11}=e'C,\qquad
\delta B_{22}=-Ce^{[p]},\qquad
\delta B_{12}=e'B_{22,W}-B_{11,V}e^{[p]}.
\]
The lower-left block C is global; there is no hidden parameter-dependent matrix inverse. The asserted \(H^1\)-vanishing for \(\operatorname{Hom}(F^*S,S')\) and \(H^0\)-vanishings for the other two solved blocks follow from the displayed degree bounds. The worst inequality \(prA-(p-1)(r-1)m_0<0\) holds already at \(p=2,r=2\). Pullback under \(\sigma\) preserves the bounds.

Fixed linear cohomology projections and right inverses give \(B_{11}\) degree at most two, \(B_{22}\) degree at most \(p+1\), and \(B_{12}\) and its obstruction degree at most \(p+2\). Infinite-dimensional Čech spaces cause no infinite parameter set: every input ranges in a finite polynomial span and its fixed linear image is again such a span. These splittings persist over every k-algebra. The free variables satisfy the stated \(ar^2(2p+3)(m_0+G+1)\) bound, including both block multiplicities.

### Jets, invertibility, and components

With \(T_y=pa_y\), \(M_y=2T_y+2\), the jet matrices and constant inverses use exactly \(ar^2(2pA+3s)\) coordinates. Their equations have degree at most \(p+3\). The preliminary factorization proves the inverse-pole bound for B before it is used. The first correction has valuation \(T_y+2\); the recurrence \(v\mapsto pv-T_y\) then tends to infinity for every \(p\ge2\). Orbit-constant bounds allow the closing \(\sigma\)-pullback. This supplies exact gauges over the whole parameter ring, including nonreduced rings.

At every closed parameter point, the determinant degree and exact local gauges leave no room for an additional zero off the boundary. The universal noninvertibility locus would have a closed k-point if nonempty, so universal invertibility follows. No rank-dependent determinant equation is inserted.

The component argument retains components already inside the desired locus and cuts the others by generic linear combinations of defining equations. Each unfinished positive-dimensional component drops dimension; extraneous points can subsequently be removed without increasing degree. Bézout gives \(d^N\), hence the weaker \((p+4)^N\), independently of the number of equations.

Substitution of \(m_0\) gives coefficients \(8p^2+14p\) for A, \(8p^2+14p+3\) for \(G+1\), and 3 for s. Thus \(K_p=8p^2+16p+6\) suffices. The determinant factor is absorbed by \(B_p=K_p\log_p(p+4)+4\). The field-cover estimate, projective enlargement, and scalar/full-semilinear refinements give final exponent at most \(4B_p+2\), below \(C_p=100(p+1)^2\log_p(p+4)\). No field-cover degree survives uncancelled.

## 3. Constancy and the finite-type Isom detail

The fixed splitting cover Z is used only to prove constancy; its potentially large degree has no quantitative cost. Over a regular connected curve or excellent DVR T, normalization of \(Z\times T\) in the pulled-back finite étale algebra is finite. The base is regular. Uniform exact local gauges trivialize the system after the fixed completed extension at each missing point, removing ramification at every generic boundary divisor. Away from the boundary it was already étale. Purity therefore makes the normalization finite étale everywhere.

Galois descent maps and finite vector-space/algebra operations extend uniquely to the normalizations. Products of finite étale covers are normal, justifying the operations as well. Proper Künneth kills finite parameter monodromy after a connected finite étale base change of T. Under that trivialization, all maps between constant covers are constant equivariant maps of finite fibres. This includes descent maps with a fixed base automorphism of Z and the extra algebra/module structure.

For every closed point of an irreducible finite-type S, a codimension-one branch of the normalized blow-up supplies an excellent DVR with fraction field k(S), generic point mapping to the common generic point and closed point to the chosen point. In dimension one normalization suffices. Its residue field need not be k: the argument compares geometric fibres. Reduction removes irrelevant nilpotents.

The final descent of a geometric isomorphism to algebraically closed k can be made explicit. Normalize the smooth proper X in the two finite étale U-algebras. The resulting normal compactifications are finite flat over X because their modules are torsion-free over its DVRs. Their algebra sheaves \(\mathcal B_1,\mathcal B_2\) are finite locally free. An algebra map has underlying global linear map in the finite-dimensional space
\[
H^0(X,\mathcal Hom(\mathcal B_2,\mathcal B_1)).
\]
Multiplication, unit, and two-sided inverse conditions are polynomial equations in two such finite-dimensional spaces. They define a finite-type Isom scheme. Normalization uniquely extends each isomorphism from U, so this detects the original isomorphisms. Preserving finitely many specified operations imposes further equalities and remains a finite-type condition. A point over an algebraically closed extension implies nonemptiness and a k-point. The fresh proof's compressed sentence is therefore justified; this explanation adds no hypothesis.

## 4. Remaining theorem checks

The scalar obstruction uses the actual field-character action on its prime-to-p kernel. In the local count, the wild group is allowed to act: its higher cohomology vanishes on prime-to-p modules, and the tame procyclic quotient gives the required bound. No centrality is assumed.

The coefficient algebra has \(a=f/m\) connected factors of degree m. Frobenius shifts factors and the closing arrow includes the deck transformation. Finite étale pushforward recovers the original module local system over its fixed algebra, retaining linear-subgroup conjugation without choosing a fundamental-group section. The different tower and Riemann–Hurwitz give
\[
1+G+s_Y+A_Y\le2m(1+g+s+\sum d_x).
\]
Multiplication by \(a=f/m\) cancels m, including p-divisible m. For empty boundary, the \(2g\)-generator bound for the proper curve is a valid alternative to the manuscript's one-puncture reduction.

The cover proof's local finite-free lifts, completed-boundary étaleness, Saïdi application, common horizontal discriminant, normalization injection, and characteristic-zero permutation count pass. Disconnected sources require no extra step. Cases \(n=1\), \(D=0\), empty branch set, and genus-zero target are consistent. The characteristic-zero comparison descends a finite proposed counterexample collection; it does not claim that infinitely many formal coefficients descend to a finitely generated field.

## 5. Source scope and release limits

This review verifies the mathematical use of the fresh proof's imports. It does **not** claim a new complete primary-proof reading of every purity, proper Künneth, Mumford, or Heintz input. Root separately recorded its exact verification and acceptance. Mumford and Heintz are fresh-reconstruction imports, **not additional inputs or citations of the current manuscript**. My previous SGA 1 and Saïdi source readings retain their precise scopes.

The Isom explanation is an additional referee argument; the frozen file was not modified. No new computation was needed. The independent mathematical gate is satisfied, while the final provenance/credit delta, exact final source hash, and actual final PDF pages remain to be checked.

# Statement-only reconstruction: ordinary infinitesimal crystals

GPT-6 Astra (OpenAI), ChatGPT Pro mode, 30 November 2026.

## Exposure and status

This reconstruction starts from the seven assertions A–G in the pure statement packet, SHA-256 `c5d74e0c7bbf0851289cafad989d72d62f0d3bf1cfac7dcc9d9ca5e998472d64`. The inherited manuscript, its source-exposed proof audit, and its proof-bearing Stacks extension have not been opened for this reconstruction. Prior exposure includes the seven preceding papers of this series and their sources, in particular Ogus's integral crystalline comparison and the ordinary infinitesimal discussion of Grammatica, §3.3. Those concern different comparison questions. The separate initial-exposure record records the starting state.

Published sources may be used as established inputs. Independently found sources are Grothendieck, *Crystals and the de Rham cohomology of schemes*, §4.2; Tonini–Zhang, *Algebraic and Nori fundamental gerbes*, §6.2; and Ben-Zvi–Nevins, *Cusps and D-modules*. After the initial attempts at A/B, the source-exposed auditor supplied only the bibliographic names Andy Jiang, *The derived ring of differential operators* (arXiv:2303.16083v1), and the Stacks Project. No theorem locator or proof mechanism was supplied. Jiang's original §§2, 6 and Appendix B were then opened independently. The proof below is a reconstruction using Jiang's published derived comparison, not a new proof of that comparison. The elementary Frobenius construction and the two counterexamples were obtained before reading Jiang.

This file contains full reconstructed proofs of A–G, using the published inputs identified below. Its separate freeze receipt records the exact completed text and primary-source checks before any inherited proof is opened. Nothing in this file asserts novelty or a second model's verification.

## 1. Conventions and the derived input

All ordinary crystals in this file use ordinary tensor pullback on the classical, Zariski infinitesimal site. A test is a nilpotent closed immersion \(U\hookrightarrow T\) with a map \(U\to X\); the small version requires that map to be an open immersion. A stratification is compatible descent on every finite ordinary diagonal neighborhood, with identity and cocycle. Derived tensor products occur only in the auxiliary argument establishing A/B.

Write \(D^{\leq0}(B)\) for complexes with no positive cohomology. In this convention an ordinary module is in degree zero. The established derived input needed here is the following precise combination of Jiang, Theorem 2.1, Remark 2.4, Proposition 6.2, Theorem 6.3 and Theorem B.5. If \(R\) is Noetherian and \(A\) is a flat finite-type \(R\)-algebra, derived quasi-coherent crystals on finite-type classical tests are equivalent to derived quasi-coherent descent data on the formal diagonal nerve of \(X=\operatorname{Spec}A\) over \(\operatorname{Spec}R\). The comparison is restriction, is natural in \(X\), and identifies the small and big derived categories. Quasi-coherent modules on a formal completion are interpreted as derived complete modules, with derived completed pullback. The ordinary tensor products \(A^{\otimes_R(q+1)}\) compute the derived products because \(A/R\) is flat. The hypotheses required by Jiang are met: finite type over a Noetherian base is finite presentation, flatness gives finite Tor-amplitude, and affine \(X/S\) is separated.

We also use the formal-ambient presentation occurring in the proof of Jiang's Theorem 6.3. If \(X\hookrightarrow P=\mathbb A_R^d\), the formal completion of \(P\) along \(X\) covers the de Rham prestack, and its Čech nerve is the completion of (P^{q+1}) along the diagonal copy of \(X\). Derived descent on that nerve therefore gives a derived crystal. This presentation follows directly from the lifting property of the polynomial algebra on affine nilpotent tests and descent for a sheaf of categories. It does not identify an ordinary pullback with a derived one.

Every further conversion between ordinary and derived objects is proved below; it is not silently included in the cited input. We use Stacks Tag 0H0L for the formal-spectrum interpretation and Tag 091T to regard an ordinary adically complete module as a derived complete object.

## 2. Three elementary completion and nilpotence facts

### 2.1. Completion preserves the flat maps used here

Let \(P\to B\) be a flat finite-type homomorphism of Noetherian rings, with ideals \(I\subset P\), \(J\subset B\) and \(IB\subset J\). Put \(Q=\widehat P_I\). Then \(\widehat B_J\) is flat over \(Q\). Indeed \(C=Q\otimes_P B\) is Noetherian and flat over \(Q\). Since \(I^nB\subset J^n\),

\[
 C/J^nC=Q\otimes_P(B/J^n)=B/J^n.
\]

Consequently \(\widehat C_{JC}=\widehat B_J\). Noetherian completion is flat (Stacks, Tag 00MB), so the composite \(Q\to C\to\widehat C\) is flat. This proof is useful because the two completion ideals need not define an adic morphism.

### 2.2. A finite nilpotent filtration detects connectivity and flatness

Let \(B\to C=B/J\), with \(J^r=0\), and let \(K\in D(B)\). If \(C\otimes_B^L K\in D^{\leq0}(C)\), then \(K\in D^{\leq0}(B)\). Filter \(B\) by the powers of \(J\). Every quotient \(J^i/J^{i+1}\) is a \(C\)-module, and

\[
 (J^i/J^{i+1})\otimes_B^L K
 =(J^i/J^{i+1})\otimes_C^L(C\otimes_B^L K)
\]

is connective. The finite filtration proves the assertion by successive triangles. No boundedness of \(K\) was assumed.

If instead \(C\otimes_B^L K\) is a flat \(C\)-module in degree zero, then \(K\) is a flat \(B\)-module in degree zero. For any \(B\)-module \(L\), filter \(L\) by \(J^iL\). Its successive quotients are \(C\)-modules, so their derived tensor products with \(K\) are all concentrated in degree zero. The finite filtration proves that \(L\otimes_B^L K\) is in degree zero for every \(L\), including \(L=B\). Thus \(K\) is a module and its first Tor with every module vanishes.

For a connective complex \(K\) and a ring map \(B\to B'\), there is moreover a natural equality

\[
 H^0(B'\otimes_B^L K)=B'\otimes_B H^0(K).
\]

This follows from a connective free resolution, or from the usual tensor spectral sequence. Thus \(H^0\) of a connective derived crystal is an ordinary crystal.

### 2.3. Coherent compatible systems

If \(P\) is Noetherian, \(I\subset P\), and finite \(P/I^n\)-modules \(N_n\) satisfy \(N_{n+1}/I^nN_{n+1}=N_n\), their limit \(N\) is a finite module over \(Q=\widehat P_I\), and \(N/I^nN=N_n\). The quotient and completeness assertion is Stacks Tag 09B8; finite generation is Tag 031D, the complete Nakayama lemma. Morphisms are recovered by the same inverse limit. Exactness and compatibility of completion for finite Noetherian modules are Tags 00MA and 00MB. These are ordinary statements, not assertions that all derived reductions of \(N\) are discrete.

## 3. From coherent ordinary stratifications to crystals

Work affinely with \(R\) Noetherian, \(A/R\) flat and finite presentation. For each \(q\geq0\), let \(B_q=A^{\otimes_R(q+1)}\), let \(J_q\subset B_q\) cut out the small diagonal, and put \(\widehat B_q=(B_q)^{\wedge}_{J_q}\). Every projection \(A\to B_q\) is flat; therefore \(A\to\widehat B_q\) is flat. If \(M\) is finite over \(A\), its derived completed pullback to this formal neighborhood is the finite ordinary module \(\widehat B_q\otimes_A M\). An ordinary stratification on \(M\) identifies these modules: the finite-neighborhood isomorphisms pass to the limit by §2.3. Identity and cocycle pass to the limit as well.

This gives a derived descent object on the formal nerve. To check all its structure maps, including degeneracies, write each module as the derived pullback of \(M\) along one vertex projection. Composition of derived pullbacks identifies any further pullback with the module at the target vertex. The latter is discrete by flatness. Thus the given ordinary cocycle supplies the derived cocycle, with no additional higher obstruction: the relevant mapping spaces between these degree-zero modules have no positive homotopy groups.

Jiang's comparison gives a derived crystal \(K_M\) whose value on \(X\) is (M[0]). On a test \(U\hookrightarrow T\), its reduction to \(U\) is the derived pullback of \(M\), hence is connective. Section 2.2 makes (K_{M,T}) connective. Consequently (E(M)=H^0K_M) is an ordinary crystal and has precisely the original stratification on \(M\).

On a Noetherian affine test \(T=\operatorname{Spec}B\) with nilpotent ideal \(J\), its value \(N\) satisfies \(N/JN=\mathcal E_U\), a finite module. Choose finitely many lifts of generators. Their quotient (Q') satisfies (Q'=JQ'), hence (Q'=J^rQ'=0). Thus \(N\) is finite, and over the Noetherian ring \(B\) it is coherent. Notice that this argument does not require \(M\) flat.

The construction is functorial on stratified morphisms. Its full faithfulness and uniqueness among ordinary coherent crystals require an additional argument, supplied next.

## 4. Every coherent ordinary crystal has the required derived enhancement

Embed \(X=\operatorname{Spec}A\hookrightarrow P=\operatorname{Spec}R[t_1,\ldots,t_d]\), with ideal \(I\), and set \(Q=\widehat P_I\). For an ordinary crystal \(\mathcal E\) whose value on \(X\) is coherent, the values on \(\operatorname{Spec}(P/I^n)\) are coherent by nilpotent Nakayama. They form a compatible system. Section 2.3 gives a finite \(Q\)-module \(N\).

Apply the same construction to the completions of all (P^{q+1}) along the diagonal \(X\). Write \(Q_q\) for the completed coordinate ring. In polynomial coordinates it is \(Q[[z_1,\ldots,z_{dq}]]\), where the \(z\)'s are coordinate differences. Each vertex map \(Q\to Q_q\) is flat. The ordinary crystal isomorphisms give ordinary modules \(N_q=Q_q\otimes_QN\) and their compatible descent maps. Since these vertex maps are flat, the same equations are derived equations. The formal-ambient presentation in §1 gives a derived crystal \(K_{\mathcal E}\).

The crucial claim is

\[
 A\otimes_Q^L N\simeq\mathcal E_X[0].
\tag{4.1}
\]

It is not a consequence of Nakayama alone. Here is the missing Tor calculation. Let

\[
 C=\widehat{P\otimes_RP}_{\Delta X},\qquad
 D=C/I_{p_1}C\simeq A[[z_1,\ldots,z_d]].
\]

The crystal supplies

\[
 C\otimes_{Q,p_1}N\simeq C\otimes_{Q,p_2}N.
\]

Both sides are also their derived pullbacks, since \(C\) is flat over \(Q\) for both vertex maps. Tensor this isomorphism derivedly with \(D\). Its first side becomes

\[
 D\otimes_A^L(A\otimes_Q^L N).
\]

Its second side is \(D\otimes_{Q,p_2}^L N\), which is concentrated in degree zero. Indeed \(D\) is the completion, along the graph \(X\to X\times_RP\), of \(A\otimes_RP\), with \(P\) acting through its second factor. The map \(P\to A\otimes_RP\) is flat because \(A/R\) is flat. Section 2.1 therefore proves that \(Q\to D\) through \(p_2\) is flat. Finally \(A\to D=A[[z]]\) through \(p_1\) is faithfully flat. Faithful flatness detects vanishing of every nonzero cohomology group, proving (4.1); its degree-zero value is the known quotient \(N/IN=\mathcal E_X\).

By construction, \(H^0K_{\mathcal E}\) is the original ordinary crystal. To see this on every test, lift its map to the polynomial ambient space locally. Nilpotence makes the lift factor through \(P/I^n\) for some \(n\). The derived value there is \(P/I^n\otimes_Q^LN\), which is connective and has degree-zero value \(N/I^nN\). Section 2.2 identifies degree zero after further pullback with the ordinary crystal pullback. This also proves the assertion on morphisms. Different ambient choices give canonically the same enhancement: (4.1) identifies its restriction with the derived formal stratification constructed directly from \(\mathcal E_X\), and Jiang's restriction equivalence identifies the enhancements uniquely.

Thus the construction in §3 and restriction are quasi-inverse on coherent ordinary crystals and coherent ordinary stratifications. This proves A on finite-type affine tests, in all characteristics. The exact role of flatness is the map \(P\to A\otimes_RP\) in (4.1), together with flat vertex projections in §3. The exact role of Noetherianity is coherent formal completion and its flatness.

## 5. Flat coefficients, with no rank bound

Let \(M\) be an arbitrary flat \(A\)-module with ordinary stratification. At every finite diagonal neighborhood, its ordinary pullback is flat and hence is also its derived pullback. These objects, with their ordinary stratification maps, are therefore a compatible derived object on the formal nerve. No interchange of an infinite-rank tensor product and an inverse limit is being made. Jiang's comparison gives a derived crystal \(K_M\).

For a nilpotent test \(U\hookrightarrow T\), its derived restriction to \(U\) is the flat module obtained by pulling back \(M\). The flat version of §2.2 shows that its value on \(T\) is a flat module in degree zero. Hence it is already an ordinary testwise-flat crystal.

Conversely a testwise-flat ordinary crystal is a derived crystal without alteration: every derived pullback of each flat value agrees with its ordinary pullback. Restriction and Jiang's equivalence are inverse on these objects and their morphisms. This proves B on finite-type tests. Finite locally free modules are exactly the finite-presentation flat modules; the coherent assertion A and flat assertion B together show that their subcategories correspond.

## 6. Arbitrary classical tests, small sites and gluing

All assertions above are local on \(X\) and \(S\). Affine local results glue by their natural restriction equivalences. In particular they impose no global separatedness hypothesis.

For a Noetherian affine base \(R\), every affine big test \(B\twoheadrightarrow C=B/J\), \(J^r=0\), with a map \(A\to C\), is a filtered colimit of finite-type \(R\)-algebra tests. Choose lifts in \(B\) of finitely many algebra generators of \(A\), and take the directed family of finitely generated \(R\)-subalgebras containing those lifts. Their intersections with \(J\) are nilpotent, and the induced quotients contain the image of \(A\); the finitely many relations of \(A\) vanish there. These give finite-type tests whose colimit is the original one. For small affine tests with \(C=A\), the chosen subalgebras surject onto \(A\), so the same construction keeps \(U=X\) fixed. Morphisms and finitely many compatibilities descend after enlargement, using finite presentation.

Any ordinary crystal on all tests is the ordinary pullback of its value on each such finite-type model. Conversely, compatible values on models extend by ordinary pullback; common models and common refinements make this independent of choice, and the crystal identity gives its functoriality. Consequently the equivalences already proved extend to arbitrary classical tests. Coherent values on Noetherian models pull back to finitely presented values, and flat values remain flat.

For completeness, small and big ordinary crystals can also be compared without a finiteness assumption on the base. Locally embed \(X\) in an affine space over \(S\). Any affine big test maps to some nilpotent thickening of \(X\) in that affine space, since its finitely many coordinate functions lift and the defining ideal becomes nilpotent. Two such maps admit a common target thickening in the product of the ambient tests; the diagonal ideal vanishes to finite order on the given test. Parallel maps can be equalized by the closed equalizer containing \(X\). Thus choices form the cofiltered comparison category of Jiang's Appendix B, and pullback of a small crystal extends it uniquely to a big crystal. This elementary proof uses only finite local presentations and nilpotence, not Noetherianity or coefficient flatness. It justifies using big tests in the Frobenius construction below.

## 7. One-sided finiteness for faithfulness

Let \(\phi:\mathcal E\to\mathcal F\) restrict to zero on \(X\), and assume only \(\mathcal F_X\) coherent. Work first on a finite-type affine test \(U=\operatorname{Spec}C\hookrightarrow T=\operatorname{Spec}B\), over \(\operatorname{Spec}R\), with \(X=\operatorname{Spec}A\). The \(B\)-module \(N=\mathcal F_T\) is finite by nilpotent Nakayama. Set \(H=B\otimes_RA\), and let \(L\) be the kernel of its graph map to \(C\). Then \(H\) is Noetherian and flat over \(B\), and \(\widehat H_L\) is faithfully flat over \(B\). Flatness follows from Tag 00MB; faithfulness follows because its quotient \(C\) maps surjectively on the spectrum of \(B\).

The tests \(\operatorname{Spec}(H/L^n)\) retract to \(X\), and their copies of \(U\) are nilpotent. The restriction of \(\phi\) to each is zero. Therefore every element in the image of \(\phi_T\) maps to zero in all

\[
 N\otimes_BH/L^n.
\]

Since \(N\) is finite, their inverse limit is \(N\otimes_B\widehat H_L\). Faithful flatness gives \(\phi_T=0\). The source module was never assumed finite. Finite-type approximation from §6 gives the result on arbitrary tests. This proves G for both sites.

## 8. Relative Frobenius-divided crystals over an arbitrary base

Now let \(R\) be any ring of characteristic \(p>0\), and let \(A\) be a finitely presented \(R\)-algebra. Choose \(P=R[t_1,\ldots,t_d]\twoheadrightarrow A\) with finitely generated kernel \(I\). Write \(q=p^n\), \(X^{(n)}=X\times_{S,F_S^n}S\), and

\[
 T_n=P\times_{P^{(n)}}X^{(n)}
     =\operatorname{Spec}(P/I^{[q]}).
\]

The relative Frobenius of affine space is finite free with basis the monomials having each exponent less than \(q\). Thus \(T_n\to X^{(n)}\) is faithfully flat. The inclusion \(X\hookrightarrow T_n\) is nilpotent: if \(I\) has \(r\) generators, then \(I^{r(q-1)+1}\subset I^{[q]}\). Every finite Čech fiber power of \(T_n\) over (X^{(n)}) is likewise a nilpotent thickening of the diagonal \(X\); coordinate differences have \(q\)-th power zero, and finitely many such differences and generators suffice.

An ordinary crystal evaluated on this Čech nerve gives effective faithfully flat descent data. It descends to a quasi-coherent module \(M_n\) on (X^{(n)}). The inclusion \(T_n\hookrightarrow T_{n+1}\), together with relative Frobenius \(X^{(n)}\to X^{(n+1)}\), identifies the two pulled-back modules. Faithful flat descent gives

\[
 F_{X^{(n)}/S}^*M_{n+1}\simeq M_n.
\]

Conversely, given such a system, take a test \(B\twoheadrightarrow C\) with nilpotent kernel \(J\), and \(A\to C\). For sufficiently large \(q=p^n\), every \(j\in J\) has \(j^q=0\). There is a canonical relative Frobenius lift

\[
 A\otimes_{R,F_R^n}R\longrightarrow B,
 \qquad a\otimes r\longmapsto\widetilde a^{,q}r,
\]

where \(\widetilde a\) is any lift of the image of \(a\). Additivity, multiplicativity, balancing and independence of the lift follow from the characteristic-\(p\) power identity. Pull back \(M_n\) along this map. The divided-system isomorphisms identify the answers for increasing \(n\); a common sufficiently large \(n\) proves functoriality on test morphisms. The result is an ordinary crystal.

These constructions are inverse. For the system-to-crystal direction, evaluate at \(T_n\): every element of (I/I^{[q]}) has \(q\)-th power zero, so the canonical lift at level \(n\) is precisely \(T_n\to X^{(n)}\). The descended module is \(M_n\). For the other direction, on an arbitrary test \(T\), pull back the faithfully flat cover \(T_n\to X^{(n)}\) along its canonical Frobenius lift. In the resulting (T'), intersect the pullbacks of \(U\) and \(X\); this is still a nilpotent closed subscheme of (T') and gives a big test mapping both to \(T\) and \(T_n\). The crystal identity identifies the original value with the constructed value after the faithfully flat cover \(T'\to T\), and the two Čech pullbacks agree by the crystal cocycle. Descent gives the identification on \(T\). This also proves independence of the chosen polynomial embedding and permits Zariski gluing. Section 6 identifies the small and big versions.

No step used a Noetherian base, flatness of \(X/S\), or a condition on the coefficient modules. This proves the first assertion of E.

For the second assertion, assume every relative Frobenius is pure. Pure ring maps are effective descent morphisms for all modules (Stacks, Tag 08XA). Restrict a stratification on \(M\) to the Čech groupoid of \(X\to X^{(n)}\). Its diagonal is nilpotent, so the stratification supplies descent data; pure descent gives \(M_n\). Uniqueness gives all Frobenius compatibilities. Conversely the Frobenius-kernel neighborhoods are cofinal among ordinary diagonal neighborhoods: if \(J\) is generated by \(r\) coordinate differences, then

\[
 J^{r(q-1)+1}\subset J^{[q]}\subset J^q.
\]

Consequently this reconstruction recovers the full original stratification, including its morphisms and cocycle. Combined with the first assertion, it proves the pure-Frobenius assertion of E.

## 9. Two explicit failures of faithfulness

Let \(R_0=\mathbf F_p[t]\), and let

\[
 V=R_0[t^{-1}]/R_0,\qquad
 e_n=1+p+\cdots+p^{n-1}\quad(n\geq1),\quad e_0=0,
 \qquad v_n=t^{-e_n}\bmod R_0.
\]

Thus \(v_0=0\), every \(v_n\) for \(n>0\) is nonzero, and \(t^{p^n}v_{n+1}=v_n\). The module \(V\) is not finitely generated: a finite list has bounded pole order, whereas \(V\) contains arbitrarily large negative powers. It has nonzero \(t\)-torsion.

Over any of the bases below consider

\[
 A=R[x]/(x^p-tx),\qquad
 A_n=R[x_n]/(x_n^p-t^{p^n}x_n).
\]

Each is free of rank \(p\), with basis \(1,x_n,\ldots,x_n^{p-1}\). Every fiber is a hypersurface, hence a complete intersection. The relative Frobenius map is

\[
 A_{n+1}\longrightarrow A_n,
 \qquad x_{n+1}\longmapsto x_n^p=t^{p^n}x_n.
\tag{9.1}
\]

For C take the square-zero algebra \(R=R_0\oplus V\). It is non-Noetherian, because its ideal \(V\) is not finite over \(R_0\), and multiplication on that ideal factors through \(R_0\). The elements

\[
 u_n=1+v_nx_n\in A_n^{\times}
\]

are units, since ((v_nx_n)^2=0), and are compatible under (9.1). They define an automorphism of the Frobenius-divided structure module and hence, by E, of the rank-one free structure crystal. It is nonidentity at every positive level, but \(u_0=1\). Its restriction as a stratified morphism is therefore the identity. This proves C with the asserted rank and fiber properties.

For D retain the regular Noetherian base \(R=R_0\), and put \(N_n=A_n\otimes_{R_0}V\). There are canonical isomorphisms (F^*N_{n+1}=N_n). The elements \(v_nx_n\in N_n\) are compatible by (9.1), so they define a morphism from the structure divided module to \(N_\bullet\). It is nonzero because \(v_1x_1\ne0\), but its level-zero value is zero. E converts it into the required nonzero crystal morphism with zero restriction. The level-zero target is not finite: as an \(R_0\)-module it is \(V^{\oplus p}\), which cannot be finite. It is not flat over \(A\): multiplication by \(t\) is injective on the \(R_0\)-free algebra \(A\), but it kills the nonzero element \(v_1x\) of the target. Thus the example respects exactly the boundaries of A and B.

The nonzero map in each example is already visible on the small test
\[
 X\hookrightarrow T_1=\operatorname{Spec}R[x]/((x^p-tx)^p).
\]
The level-one Frobenius cover sends \(x_1\) to \(x^p\), so the nonidentity difference, or the nonzero morphism respectively, is multiplication by \(v_1x^p\). This element is nonzero: the defining polynomial is monic of degree \(p^2\), so \(x^p\) is one of its free basis monomials and \(v_1\ne0\). This verifies the asserted small-site failure without relying only on an abstract detection statement.

## 10. Smooth cuspidal covers and the non-pure cusp

The needed established geometric inputs are Ben-Zvi–Nevins, Convention 2.1, Definition 2.3, Proposition 2.11, Theorem 3.11 and Theorem 4.3/Corollary 4.4(1). They apply over any field: a finite universal homeomorphism from a smooth variety to a Cohen–Macaulay variety is a good cuspidal quotient; ordinary stratifications are identified with left differential-operator modules; and ordinary pullback along the quotient is the resulting Morita equivalence. This is not the separate assertion about right modules and !-crystals in their Corollary 4.4(2).

For a finite universal homeomorphism \(f:Y\to X\) of finite-type schemes in characteristic \(p\), a sufficiently high relative Frobenius factors through \(f\). The exact input is Kollár, Quotient spaces modulo algebraic groups, Proposition 6.6, with the relative Frobenius convention in §6.2. Its original arXiv TeX statement and complete proof have been opened: the injective case uses generic purely inseparable powers followed by Noetherian induction on the conductor, and the surjective case kills the nilpotent kernel by a sufficiently high power. Applied also to the compatible map to the identity universal homeomorphism, its functorial factorization gives both identities needed here. Thus, for some \(r\), there is \(h:X\to Y^{(r)}\) with (h f=F_{Y/S}^{r}) and (f^{(r)}h=F_{X/S}^{r}). Pullback of Frobenius-divided systems along \(f\) is an equivalence: its inverse sends \(N_\bullet\) on \(Y\) to the system with \(n\)-th term ((h^{(n)})^*N_{n+r}). The displayed identities and the divided-system transition maps identify both composites with the identity, naturally on morphisms.

By E, ordinary crystals are therefore invariant under \(f\). The square comparing crystals and stratifications on \(X\) and \(Y\) commutes. Its two horizontal pullback functors are equivalences by the preceding paragraph and Ben-Zvi–Nevins, and its comparison on the smooth scheme \(Y\) is the usual infinitesimal lifting equivalence. Consequently its comparison on \(X\) is an equivalence. This proves F, with no coefficient finiteness or flatness restriction.

For the example (A=k[t^2,t^3]), the finite map \(\operatorname{Spec}k[t]\to\operatorname{Spec}A\) is a universal homeomorphism: on any field-valued point, \(t\) is determined by (t^2,t^3), and the integral map is surjective. The cusp is an integral hypersurface curve and hence Cohen–Macaulay. Frobenius is not pure for any prime \(p\). Indeed \(t^3\notin(t^2)A\), whereas

\[
 (t^3)^p=t^{2p}\,t^p\in (t^{2p})A=( (t^2)^p )A
\]

because \(t^p\in A\) for all \(p\geq2\). Tensoring Frobenius with (A/(t^2)) therefore kills the nonzero class of \(t^3\). Since \(k\) is perfect, the same failure holds for relative Frobenius.

## 11. Scope of this reconstruction

The principal assertions A–D have full reconstructed proofs using the explicitly stated published derived comparison and standard completion/descent results. E and G have direct proofs as above, with faithful-flat or pure module descent cited precisely. F has a proof using the opened exact results of Ben-Zvi–Nevins and Kollár. No assertion about weak-formal structural-sheaf cohomology, arbitrary pro-coefficients, or universal equivalence for unrestricted coefficients over a Noetherian base is made. The two counterexamples show why such a blanket ordinary comparison is false.

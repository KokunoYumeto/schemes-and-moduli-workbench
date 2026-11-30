# Adic Cohen lifting: preserved independent attempt

## 0. Check identity and preservation status

- Date: 29 November 2026 (2026-11-29).
- Model: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
- Effort setting: not exposed by the runtime.
- Type: same-model independent mathematical reconstruction; not formal verification.
- Human review: none.
- Worker: /root/power_series_blind.
- Target proof supplied: none.
- Target-material exposure before this preservation: none. The worker did not open root_A3.tex, previous Cohen proofs, manuscript text, reviews, central proof descriptions, or another agent's mathematical material.
- Additional statement exposure: the parent supplied the standalone module Statement B while this worker was already analyzing the module-preservation assertions. That statement, reproduced below, supplied no proof.
- Delegation: one attempted fresh-worker delegation was rejected by the thread limit; no subordinate mathematical findings were received.

**Status at this first preservation:** standalone Statement B is proved in full below, without locality, finite-type, or formal-smoothness assumptions. For Statement A, the uniqueness-up-to-isomorphism assertion, the exact automorphism group, and the two module-preservation consequences are proved conditional on existence of the asserted flat formally smooth lift. Existence of that lift, including its formal smoothness over A, remains an explicitly identified open step in this first independent attempt. No counterexample has been found.

This status must not be reported as a complete independent reproof of Statement A.

## 1. Exact supplied statements

### 1.1. Initial target, here called Statement A

> Target: A→A0=A/I is a Noetherian ring surjection, I²=0. B0 is a Noetherian A0-algebra, complete separated J-adic, formally smooth over discrete A0 (all continuous maps to discrete square-zero quotients lift continuously). Prove existence of a Noetherian flat A-algebra B with specified B/IB≅B0, complete separated and formally smooth for Q=preimage(J) and discrete A. Such lifts are isomorphic inducing identity on B0; identity-reduction automorphisms form additive Der_A0(B0,I⊗A0 B0). Isomorphism need not be unique. Further, B preserves each of these additional hypotheses on B0: (1) topological formal projectivity as module, meaning continuous linear maps to discrete modules lift through arbitrary surjections of discrete modules; (2) a basis of open module subspaces with projective quotients (strict formal projectivity). No locality or finite-type hypothesis. Prove or locate gap/counterexample.

### 1.2. Subsequently supplied standalone Statement B

> Let A be Noetherian, I²=0, A0=A/I, and B a Noetherian flat A-algebra with Q-adic topology. Give B0=B/IB its quotient topology. If B0 is formally projective as a topological A0-module (continuous lifting to discrete modules as already defined), then B is formally projective as topological A-module. If additionally B is complete separated Q-adic and B0 has a basis of open A0-submodules with projective quotients, then B has such a basis over A. No formal smoothness is assumed in this standalone Statement B.

## 2. Exposure log

The following chronology distinguishes independently reconstructed arguments from public-source exposure.

1. Before any mathematical source retrieval, this worker reconstructed:
   - the Artin–Rees/pro-Tor argument for topological formal projectivity;
   - the product-of-projectives construction for strict formal projectivity;
   - the complete-target square-zero lifting argument;
   - uniqueness of flat lifts and the derivation automorphism group.
2. The worker then searched public mathematical sources while investigating the unresolved existence assertion. Search snippets exposed titles and fragments concerning formal smoothness, EGA paragraphs 19.7–19.8, SGA I Exposé III, smooth finite-presentation lifting, and Cohen structure results. No retrieved snippet supplied a complete proof of the target existence assertion in its stated generality.
3. The only full mathematical webpage opened before this preservation was The Stacks Project, Section 15.38, “Formally smooth maps of topological rings,” stable tag 07EA, https://stacks.math.columbia.edu/tag/07EA. It was opened through the public web tool. Specifically, Definition 15.38.1 matches the discrete-target definition, and Lemma 15.38.5, stable tag accessible through that section, gives lifting to complete adic targets through a closed topologically nilpotent ideal. Its proof confirmed the complete-target lifting argument already reconstructed. The present proof below uses the simpler square-zero specialization and gives its own details.
4. No public source was used to reconstruct the module arguments in Sections 3–6. No local target proof was consulted.
5. This document preserves the completed module proof and the precise existence gap before any further source comparison. Any later comparison or completion must be explicitly labeled post-preservation and must not alter this chronology.

The independence claim is same-model statement-only reconstruction with the expressly logged public-source exposure. It is not a claim of independence from the model's training, independent-model review, human review, or formal proof checking.

## 3. Elementary preliminary lemmas

Throughout, \(I^2=0\), \(A_0=A/I\), and an \(A_0\)-module is regarded as an \(A\)-module annihilated by \(I\).

### 3.1. A flat target and an isomorphism modulo \(I\)

Let \(f:M\to N\) be an \(A\)-linear map. If \(N\) is flat over \(A\) and
\[
\bar f:M/IM\longrightarrow N/IN
\]
is an isomorphism, then \(f\) is an isomorphism.

First, \(N=f(M)+IN\). Multiplying this equality by \(I\), and using \(I^2=0\), gives \(IN\subset f(M)\); hence \(f\) is surjective. Let \(K=\ker f\). Tensor the exact sequence
\[
0\longrightarrow K\longrightarrow M\longrightarrow N\longrightarrow0
\]
with \(A_0\). Since \(\operatorname{Tor}_1^A(N,A_0)=0\), the map \(K/IK\to M/IM\) is injective. Its image is the kernel of \(\bar f\), so \(K/IK=0\). Thus \(K=IK=I^2K=0\).

No finite-generation assumption on \(M,N,K\) is needed.

### 3.2. Lifting arbitrary-rank projective modules

Every projective \(A_0\)-module \(P_0\) has a projective \(A\)-module lift \(P\) with \(P/IP\cong P_0\).

Write \(P_0\) as the image of an idempotent \(e_0\) on a possibly infinite-rank free module \(F_0=A_0^{(\Lambda)}\). Lift its matrix column by column to an endomorphism \(f\) of \(F=A^{(\Lambda)}\); each column remains finitely supported. Put \(q=f^2-f\). Then \(q(F)\subset IF\), \(q^2=0\), and \(f\) commutes with \(q\). The endomorphism
\[
e=f+(1-2f)q
\]
is idempotent: indeed
\[
e^2-e=q-(2f-1)^2q
=q-(1+4q)q=0.
\]
Its reduction is \(e_0\). The direct summand \(P=eF\) therefore lifts \(P_0\).

### 3.3. The Artin–Rees inclusion used below

For a Noetherian ring \(B\), an ideal \(Q\), and a finitely generated \(B\)-submodule \(L\subset M\) of a finite \(B\)-module \(M\), there is \(c\) such that
\[
Q^nM\cap L\subset Q^{n-c}L\qquad(n\ge c).
\tag{3.1}
\]
The special case needed first is \(M=B\), \(L=IB\).

For completeness, form the Noetherian Rees algebra
\[
\mathcal R=\bigoplus_{n\ge0}Q^nt^n.
\]
It is a finite-type \(B\)-algebra because \(Q\) is finitely generated. The graded module
\[
\bigoplus_{n\ge0}(Q^nM\cap L)t^n
\]
is a submodule of the finite graded \(\mathcal R\)-module \(\bigoplus Q^nMt^n\), hence has homogeneous generators in bounded degrees, say at most \(c\). Their expressions in degree \(n\) give (3.1). This proves the exact Artin–Rees consequence used here.

### 3.4. Completeness of finite modules over a complete Noetherian ring

If \(B\) is complete and separated for \(Q\), then \(Q\subset\operatorname{Jac}(B)\): for every \(q\in Q\), the series \(\sum_{n\ge0}q^n\) converges and is an inverse of \(1-q\).

Every finite \(B\)-module \(M\) is \(Q\)-adically separated. Indeed, \(N=\bigcap_nQ^nM\) is finite, and (3.1) applied to \(N\subset M\) gives \(N=QN\); finite Nakayama gives \(N=0\).

It is also complete. Present it as \(B^r/L\). Given compatible elements modulo \(Q^nM\), choose representatives in \(B^r\); at each step subtract an element of \(L\) to make successive representatives agree modulo \(Q^nB^r\). They are then Cauchy, so converge in \(B^r\). Their limit represents the given compatible system. Separatedness gives injectivity. In particular \(B/IB\) is complete and separated in its quotient \(Q\)-adic topology whenever \(B\) is.

## 4. Topological formal projectivity as eventual splitting

Write
\[
M_n=B/Q^n,\qquad
J=(Q+IB)/IB\subset B_0,\qquad
M_n/IM_n=B_0/J^n.
\]

For an \(A\)-module \(T\), let
\[
\mathcal E^1_B(T)=
\varinjlim_n\operatorname{Ext}^1_A(M_n,T),
\tag{4.1}
\]
where the transition maps are pullback along \(M_m\to M_n\), \(m\ge n\). All Ext groups here are ordinary module Ext groups. The topology enters only through the directed system of quotients.

The following characterization is exact:
\[
B\text{ is topologically formally projective}
\quad\Longleftrightarrow\quad
\mathcal E^1_B(T)=0\text{ for every }A\text{-module }T.
\tag{4.2}
\]

To prove the forward direction, take an extension
\[
0\longrightarrow T\longrightarrow E\longrightarrow M_n\longrightarrow0.
\]
The continuous quotient map \(B\to M_n\) lifts continuously to the discrete module \(E\). That lift factors through \(B/Q^m\) for some \(m\ge n\), so the pulled-back extension splits and its class vanishes in (4.1).

Conversely, let \(f:B\to N\) be continuous, with \(N\) discrete, and \(E\twoheadrightarrow N\) any surjection of discrete \(A\)-modules. The map \(f\) factors through \(M_n\). Pulling back \(E\to N\) gives an extension of \(M_n\) by its kernel. Its class vanishes after passing to some \(M_m\) by (4.1). A splitting there gives the requested continuous lift \(B\to E\). This proves (4.2).

The same characterization applies to \(B_0\) over \(A_0\).

## 5. Proof of standalone Statement B, first assertion

Assume that \(B\) is Noetherian and flat over \(A\), and that \(B_0\) is topologically formally projective over \(A_0\). No completeness is assumed in this section.

### 5.1. The relevant Tor system is pro-zero

From
\[
0\longrightarrow Q^n\longrightarrow B\longrightarrow M_n\longrightarrow0
\]
and flatness of \(B/A\), one gets
\[
\operatorname{Tor}_1^A(M_n,A_0)
\cong (Q^n\cap IB)/(IQ^n).
\tag{5.1}
\]
The transition maps are induced by inclusions \(Q^m\subset Q^n\).

Apply (3.1) to \(IB\subset B\). For fixed \(n\), every sufficiently large \(m\), for example \(m\ge n+c\), satisfies
\[
Q^m\cap IB\subset Q^{m-c}IB
=IQ^{m-c}\subset IQ^n.
\]
Thus
\[
\operatorname{Tor}_1^A(M_m,A_0)
\longrightarrow\operatorname{Tor}_1^A(M_n,A_0)
\]
is zero. This proves pro-zeroness with the needed transition direction.

### 5.2. Extensions by modules annihilated by \(I\)

Let \(T\) be annihilated by \(I\), and consider an \(A\)-module extension
\[
0\longrightarrow T\longrightarrow E\longrightarrow M_n\longrightarrow0.
\tag{5.2}
\]
Tensoring with \(A_0\) gives a connecting map
\[
\delta:\operatorname{Tor}_1^A(M_n,A_0)\longrightarrow T.
\]
After pulling (5.2) back to \(M_m\) for sufficiently large \(m\), this connecting map is zero by Section 5.1.

We spell out what zero connecting map means. It is equivalent to \(T\cap IE=0\). In that case
\[
0\longrightarrow T\longrightarrow E/IE
\longrightarrow M_m/IM_m\longrightarrow0
\tag{5.3}
\]
is an extension of \(A_0\)-modules, and (5.2), after pullback, is exactly its pullback along \(M_m\to M_m/IM_m\).

The latter assertion can be checked without a spectral sequence. The natural map
\[
E\longrightarrow M_m\times_{M_m/IM_m}(E/IE)
\]
is injective because \(T\cap IE=0\). It is surjective because, after lifting the \(M_m\)-coordinate, any discrepancy in the second coordinate lies in \(T\) and can be corrected by an element of \(T\).

Now \(M_m/IM_m=B_0/J^m\). By topological formal projectivity of \(B_0/A_0\), extension (5.3) splits after pullback to \(B_0/J^r\) for some \(r\ge m\). Therefore (5.2) splits after pullback to \(M_r\). We have proved
\[
\mathcal E^1_B(T)=0\qquad\text{whenever }IT=0.
\tag{5.4}
\]

### 5.3. Arbitrary target kernels

For an arbitrary \(A\)-module \(T\), both \(IT\) and \(T/IT\) are annihilated by \(I\). The ordinary Ext long exact sequence of
\[
0\longrightarrow IT\longrightarrow T\longrightarrow T/IT\longrightarrow0
\]
contains, for each \(n\),
\[
\operatorname{Ext}^1_A(M_n,IT)
\longrightarrow\operatorname{Ext}^1_A(M_n,T)
\longrightarrow\operatorname{Ext}^1_A(M_n,T/IT).
\]
Filtered direct limits of module groups are exact. Taking the direct limit and applying (5.4) to both outer terms gives
\[
\mathcal E^1_B(T)=0.
\]

Equivalently, in Yoneda language: push an extension out to \(T/IT\); its class eventually vanishes, so the resulting pulled-back extension class comes from an extension by \(IT\), which also eventually vanishes. Thus no derived-topology convention is concealed in this step.

By (4.2), \(B\) is topologically formally projective over \(A\). This proves the first assertion of standalone B in its full nonlocal generality.

## 6. Proof of standalone Statement B, strict assertion

Assume additionally that \(B\) is complete and separated for \(Q\), and that \(B_0\) has a basis of open \(A_0\)-submodules with projective quotients.

### 6.1. A product decomposition of the special-fiber module

By Section 3.4, \(B_0\) is complete and separated. Choose successively a decreasing basis of open \(A_0\)-submodules
\[
B_0=N_0\supset N_1\supset N_2\supset\cdots,
\qquad N_m\subset J^m,
\]
such that every \(P_m=B_0/N_m\) is projective over \(A_0\). At each stage the basis hypothesis permits a choice inside both the preceding submodule and \(J^m\).

The surjection \(P_{m+1}\to P_m\) splits because \(P_m\) is projective. Its kernel
\[
E_m=N_m/N_{m+1}
\]
is therefore projective as a direct summand of \(P_{m+1}\). Chosen splittings identify the inverse limit with a topological product:
\[
B_0\cong\prod_{m\ge0}E_m.
\tag{6.1}
\]
The image of the \(m\)-th factor is contained in \(N_m\subset J^m\). Completeness and cofinality of the \(N_m\) justify the inverse-limit identification, and the quotient topology is the product topology of discrete factors.

This strict hypothesis already implies topological formal projectivity: a continuous map to a discrete module factors through some projective \(P_m\). Consequently Section 5 applies to \(B\).

### 6.2. Lift the factors and construct a convergent map

By Section 3.2, choose a projective \(A\)-module \(L_m\) with \(L_m/IL_m\cong E_m\). The composite
\[
L_m\longrightarrow E_m\longrightarrow J^mB_0
\]
lifts through the surjection \(Q^mB\twoheadrightarrow J^mB_0\), because \(L_m\) is projective. Choose such a map \(h_m:L_m\to Q^mB\).

Set \(F=\prod_{m\ge0}L_m\) with the product topology of discrete factors. Completeness of \(B\) defines an \(A\)-linear map
\[
H:F\longrightarrow B,\qquad
H((x_m)_m)=\sum_{m\ge0}h_m(x_m).
\tag{6.2}
\]
The sum converges because its \(m\)-th term lies in \(Q^mB\). The map is continuous: a sufficiently far tail maps into any prescribed \(Q^nB\).

Since \(A\) is Noetherian, \(I\) is finitely generated. Therefore
\[
I\prod_mL_m=\prod_mIL_m,
\qquad
F/IF\cong\prod_mE_m.
\tag{6.3}
\]
For the first equality, choose a fixed finite generating set \(i_1,\ldots,i_r\) of \(I\), write each coordinate as \(\sum_ji_jy_{j,m}\), and group the coefficients into \(r\) product vectors.

The reduction of (6.2) is precisely the isomorphism (6.1). Section 3.1, with the flat target \(B\), shows that \(H\) is an algebraic \(A\)-module isomorphism. No claim that an arbitrary product of projectives is projective is needed.

### 6.3. Prove the inverse is continuous

A continuous bijection between these topological modules is not automatically a homeomorphism. The following separate step establishes what is needed.

For each \(m\), the coordinate projection
\[
B\longrightarrow B_0\longrightarrow E_m
\]
is continuous. The first assertion of standalone B, already proved, lifts it through the discrete surjection \(L_m\twoheadrightarrow E_m\) to a continuous \(A\)-linear map \(u_m:B\to L_m\).

Their product gives a continuous map \(U:B\to F\). Its reduction modulo \(I\) is inverse to the reduction of \(H\). Hence
\[
UH=\operatorname{id}_F+T,\qquad T(F)\subset IF.
\]
Since \(T\) is \(A\)-linear and \(I^2=0\), \(T^2=0\). Thus \(\operatorname{id}_F+T\) has the continuous inverse \(\operatorname{id}_F-T\), and
\[
H^{-1}=(\operatorname{id}_F-T)U
\]
is continuous.

Therefore (6.2) is a topological module isomorphism. The product tails form a basis of open submodules of \(F\), with quotients the finite direct sums
\[
L_0\oplus\cdots\oplus L_{n-1},
\]
which are projective over \(A\). Transporting these submodules by \(H\) proves the strict assertion.

**Conclusion for standalone B:** both assertions are proved exactly as stated. Formal smoothness, locality, and a finite-type hypothesis were not used.

## 7. The completed-target lifting lemma for Statement A

Let \(S\) be topologically formally smooth over a discrete ring \(A\), in the discrete-target square-zero sense. Let \(C\) be a complete separated adic \(A\)-algebra with ideal of definition \(H\), and let \(N\subset C\) be a closed square-zero ideal such that \(C/N\) has its quotient topology. Any continuous \(A\)-algebra map
\[
\phi:S\longrightarrow C/N
\]
has a continuous \(A\)-algebra lift \(S\to C\).

Here is the square-zero proof. Write
\[
D_r=C/H^r,\qquad E_r=C/(N+H^r).
\]
Lift \(\phi\bmod(N+H)\) to \(D_1\) by formal smoothness. Suppose a continuous lift to \(D_r\) compatible with \(\phi\bmod(N+H^r)\) has been chosen. The map
\[
D_{r+1}\longrightarrow D_r\times_{E_r}E_{r+1}
\tag{7.1}
\]
is surjective by the elementary fiber-product formula for two quotient ideals. Its kernel is
\[
\frac{H^r\cap(N+H^{r+1})}{H^{r+1}}
=\frac{(N\cap H^r)+H^{r+1}}{H^{r+1}},
\]
which has square zero because it is contained in the image of \(N\).

The already chosen map and \(\phi\bmod(N+H^{r+1})\) give a continuous map into the discrete fiber product. Formal smoothness lifts it through (7.1). Induction gives compatible continuous maps \(S\to D_r\); their inverse limit is a continuous map \(S\to C\). It reduces to \(\phi\), because \(N\) is closed and the quotient is complete in the application below.

This argument was reconstructed before the public-source opening logged in Section 2; that opening confirmed the more general standard adic-target version.

## 8. Statement A: uniqueness and automorphisms, assuming existence

### 8.1. Isomorphism lifting the specified identity

Suppose \(B\) and \(B'\) satisfy the asserted existence conclusion, with their specified identifications modulo \(I\). The ideal \(IB'\) is closed because \(B'\) is complete Noetherian and \(B'/IB'\) is a finite \(B'\)-module; Section 3.4 applies.

Apply Section 7 to the continuous map
\[
B\longrightarrow B/IB=B_0=B'/IB'.
\]
Formal smoothness of \(B/A\) gives a continuous \(A\)-algebra map \(f:B\to B'\) inducing the specified identity modulo \(I\). Its target \(B'\) is flat, so Section 3.1 makes it an algebraic isomorphism. Since it induces the identity on \(B_0\), it maps the preimage \(Q\) of \(J\) onto the corresponding ideal \(Q'\); hence the inverse is continuous. This proves isomorphism, not uniqueness of isomorphism.

### 8.2. The automorphism group

Flatness gives the canonical identification
\[
IB\cong I\otimes_A B
\cong I\otimes_{A_0}B_0.
\tag{8.1}
\]
Let \(\sigma\) be an \(A\)-algebra automorphism of \(B\) reducing to the identity on \(B_0\). Its difference from the identity has values in \(IB\). For \(i\in I\),
\[
(\sigma-\operatorname{id})(ib)
=i(\sigma-\operatorname{id})(b)=0,
\]
so it factors through a map
\[
D:B_0\longrightarrow IB.
\]
Since \((IB)^2=0\), the product identity for \(\sigma\) is precisely the derivation rule for \(D\), and \(D\) vanishes on \(A_0\). Thus \(D\in\operatorname{Der}_{A_0}(B_0,IB)\).

Conversely, any ordinary \(A_0\)-derivation \(D:B_0\to IB\) gives
\[
\sigma_D(b)=b+D(\bar b).
\]
It is an \(A\)-algebra automorphism, with inverse \(\sigma_{-D}\). These maps preserve \(Q\), because they induce the identity modulo \(IB\), and are therefore continuous. No restriction to an unspecified subclass of continuous derivations is necessary.

Composition is addition:
\[
\sigma_D\sigma_E=\sigma_{D+E},
\]
because \(D\) and \(E\) vanish on the reduction of \(IB\). Combining this with (8.1) gives the exact asserted additive group
\[
\operatorname{Aut}_{A,B_0}(B)
\cong
\operatorname{Der}_{A_0}
\bigl(B_0,I\otimes_{A_0}B_0\bigr).
\]

As an additional continuity check, every derivation satisfies \(D(J^{m+1})\subset J^mIB\) by the product rule. Thus the ordinary derivations here are automatically continuous for the relevant adic module topologies.

### 8.3. Module-property preservation

Once a Noetherian flat lift \(B\) with the required topology exists, both additional module assertions in Statement A follow from the already completed proof of standalone B. They do not require any new formal-smoothness argument.

## 9. Precise unresolved step in the independent attempt

The first preservation does not contain a construction of the asserted flat formally smooth \(A\)-algebra lift of \(B_0\).

The following tempting shortcuts were considered and rejected:

1. **Apply the lifting property directly to a polynomial presentation.** An \(A\)-algebra presenting \(B_0\) is generally not an \(A_0\)-algebra, so formal smoothness of \(B_0/A_0\) cannot directly lift its identity into that ring.
2. **Use a finite polynomial or finite formal-power-series presentation.** No finite-type hypothesis on \(B_0\) over \(A_0\) is supplied, so such a presentation cannot be assumed.
3. **Complete an arbitrary infinite polynomial presentation along the full relation ideal and call the result flat.** That ideal need not be finitely generated, and the usual Noetherian exactness and flatness properties of completion do not automatically apply.
4. **Infer algebra-lifting existence solely from projectivity of differentials.** The required deformation obstruction and the relevant completed or continuous cotangent object have not been justified by that statement alone.
5. **Prove only the local or finite-residue-extension Cohen theorem.** That would not establish the stated global, nonlocal, arbitrary-algebra assertion.

An independent proof of existence must overcome this exact gap, for example by proving an appropriate global adic deformation theorem with all required hypotheses checked. An appeal to such a theorem would need a precise primary-source locator and an explicit source-assisted classification.

## 10. Actual checks performed

| Item checked | Result |
|---|---|
| Tor transition direction and Artin–Rees bound | For \(m\ge n+c\), \(Q^m\cap IB\subset IQ^n\), so the required map from level \(m\) to level \(n\) is zero. |
| Ordinary Ext versus continuity | Continuous lifting is exactly eventual splitting after passage to a finer quotient; no topological Ext convention is assumed. |
| Arbitrary module kernels | The filtration \(IT\subset T\) and exactness of filtered colimits reduce to kernels annihilated by \(I\). |
| Infinite-rank projective modules | Lifted by a column-finite free-module idempotent correction; no finite rank is assumed. |
| Product modulo \(I\) | Verified using one fixed finite generating set of \(I\), justified by Noetherianity of \(A\). |
| Infinite sums into \(B\) | The \(m\)-th summand lies in \(Q^mB\); completeness is used explicitly. |
| Algebraic bijection versus topological isomorphism | The inverse is constructed using formal projectivity and a continuous square-zero correction. |
| Strict quotients | Finite products of lifted projective factors are projective; transported tails are cofinal open submodules. |
| Absence of locality and finite-type assumptions in B | Neither is used anywhere in Sections 3–6. |
| Complete-target lifting compatibility | At each stage the fiber product enforces both the preceding lift and the prescribed reduction. |
| Ordinary derivations in the automorphism group | All yield continuous automorphisms; the group law is addition. |
| Existence in A | Not established by this first independent attempt; explicitly recorded as unresolved. |

## 11. Bibliographic locator for the sole opened general source

The Stacks Project Authors. (2026). *Formally smooth maps of topological rings* (Section 15.38; stable tag 07EA, especially Definition 15.38.1 and Lemma 15.38.5). The Stacks Project. https://stacks.math.columbia.edu/tag/07EA

This reference was used only as logged in Section 2. No claim is made here that this section proves the unresolved existence assertion.

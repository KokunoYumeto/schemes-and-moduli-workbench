# Adic Cohen lifting: completed source-assisted independent reconstruction

## 0. Identity, scope, and preservation status

- Date: 29 November 2026 (2026-11-29).
- Model: GPT-6 Astra (OpenAI), ChatGPT Pro mode.
- Effort setting: not exposed by the runtime.
- Worker: /root/power_series_blind.
- Check type: same-model statement-only independent mathematical reconstruction, using independently consulted published inputs after a preserved partial attempt.
- Human review: none.
- Formal verification: none; no proof assistant was used.
- Target proof supplied: none.
- Central target-material exposure: none. The worker has not opened root_A3.tex, the central manuscript, previous workspace Cohen proofs, reviews, central proof descriptions, or another agent's mathematical material. The published local EGA lifting theorem and proof were read after the first checkpoint; this exposure is explicitly logged below.
- Outcome: Statements A and B below are proved as stated, with no locality or finite-type assumption. The existence proof of A explicitly imports general published theorems listed in Section 2. The connecting arguments, including the Noetherian fiber lemma, complete-coefficient Ext calculation, topology checks, and the standalone module proof, are written out.

This is a **post-preservation completion**, not a revision of the first checkpoint. The first checkpoint remains:

VOL_III_D_SCHEMES_ADIC_COHEN_INDEPENDENT_ATTEMPT.md

Its SHA-256 at first preservation was:

c0fe07132a372c48b9b1ebb532ccf213d8ed3c659abb2f30a224f0e549ebed89

That checkpoint accurately recorded a complete proof of B and a partial proof of A with existence unresolved. This document records how the remaining existence argument was subsequently completed. The earlier partial result must not retrospectively be described as a source-free complete proof.

The independence claim concerns reconstruction from the supplied statements without the target proof. It does not mean independence from model training, from the general theorems explicitly cited here, from the model family used elsewhere, or from the statement itself.

## 1. Exact supplied statements and conventions

### 1.1. Initial target: Statement A

> Target: A→A0=A/I is a Noetherian ring surjection, I²=0. B0 is a Noetherian A0-algebra, complete separated J-adic, formally smooth over discrete A0 (all continuous maps to discrete square-zero quotients lift continuously). Prove existence of a Noetherian flat A-algebra B with specified B/IB≅B0, complete separated and formally smooth for Q=preimage(J) and discrete A. Such lifts are isomorphic inducing identity on B0; identity-reduction automorphisms form additive Der_A0(B0,I⊗A0 B0). Isomorphism need not be unique. Further, B preserves each of these additional hypotheses on B0: (1) topological formal projectivity as module, meaning continuous linear maps to discrete modules lift through arbitrary surjections of discrete modules; (2) a basis of open module subspaces with projective quotients (strict formal projectivity). No locality or finite-type hypothesis. Prove or locate gap/counterexample.

### 1.2. Subsequently supplied standalone Statement B

> Let A be Noetherian, I²=0, A0=A/I, and B a Noetherian flat A-algebra with Q-adic topology. Give B0=B/IB its quotient topology. If B0 is formally projective as a topological A0-module (continuous lifting to discrete modules as already defined), then B is formally projective as topological A-module. If additionally B is complete separated Q-adic and B0 has a basis of open A0-submodules with projective quotients, then B has such a basis over A. No formal smoothness is assumed in this standalone Statement B.

### 1.3. Definitions and notation

All rings are commutative with identity. A base ring mentioned as discrete has no additional continuity constraint on its algebra structure maps.

For a ring \(S\) with its \(H\)-adic topology, formal smoothness over a discrete base \(T\) means that every continuous \(T\)-algebra map
\[
S\longrightarrow D/N,\qquad N^2=0,
\]
with \(D\) discrete, lifts to a continuous \(T\)-algebra map \(S\to D\). No finiteness assumption is imposed on \(D\), \(N\), or the map.

For a topological \(T\)-module \(P\), formal projectivity means that every continuous linear map \(P\to V\), with \(V\) discrete, lifts continuously through every surjection \(U\to V\) of discrete \(T\)-modules. Strict formal projectivity means that \(P\) has a basis of open \(T\)-submodules \(W\) such that \(P/W\) is projective as an ordinary \(T\)-module.

For the proof of A, abbreviate
\[
C=A_0,\qquad R=B_0,\qquad L=L_{R/C}.
\]
Here \(L\) is the **ordinary full cotangent complex**, in cohomological degrees at most zero. Its degree-zero cohomology is the ordinary module \(\Omega_{R/C}\). No completed or continuous differential module is substituted for it.

For a complex \(K\), write
\[
\operatorname{Ext}^i_S(K,N)=H^i\operatorname{RHom}_S(K,N).
\]
A complex in \(D^{\leq0}(S)\) can be represented by a bounded-above complex of free \(S\)-modules, with no rank restriction. We use such representatives when taking tensor products and inverse limits.

## 2. Explicit published inputs

The proof is complete relative to the following standard general results. These inputs are not themselves reproved here. Their exact official locators were opened and checked. This is a source-assisted reconstruction, and in particular the use of Popescu's theorem is a substantial imported theorem.

| Label | Result used | Exact source locator |
|---|---|---|
| T1 | Completion of a Noetherian ring is Noetherian; completion is flat; completion of a Noetherian local ring at its maximal ideal is faithfully flat and has the same residue field. | The Stacks Project Authors (2026), Section 10.97, [Tag 0BNH](https://stacks.math.columbia.edu/tag/0BNH); Lemmas 10.97.2 and 10.97.3, [Tag 00MB](https://stacks.math.columbia.edu/tag/00MB), [Tag 00MC](https://stacks.math.columbia.edu/tag/00MC). |
| T2 | For a local map of Noetherian local rings, formal smoothness for the maximal-adic topology is preserved when both rings are completed. The equivalent definition permits a discrete base. | The Stacks Project Authors (2026), Lemmas 15.38.2 and 15.38.4, [Tag 07EA](https://stacks.math.columbia.edu/tag/07EA), [Tag 07ED](https://stacks.math.columbia.edu/tag/07ED). |
| T3 | A local map of complete Noetherian local rings which is formally smooth for the target maximal-adic topology is a regular ring map, in particular flat. | The Stacks Project Authors (2026), Proposition 15.50.2, implication (4) to (1), [Tag 07PM](https://stacks.math.columbia.edu/tag/07PM). |
| T4 | A regular map of Noetherian rings is a filtered colimit of smooth maps. | The Stacks Project Authors (2026), Popescu's theorem, Theorem 16.12.1, [Tag 07GC](https://stacks.math.columbia.edu/tag/07GC). |
| T5 | Cotangent complexes commute with filtered colimits; a smooth map has cotangent complex equal to its projective differential module in degree zero. | The Stacks Project Authors (2026), Lemmas 92.3.4 and 92.9.1, [Tag 08S9](https://stacks.math.columbia.edu/tag/08S9), [Tag 08R5](https://stacks.math.columbia.edu/tag/08R5), together with the usual projectivity of differentials for a smooth algebra. |
| T6 | Tor-independent base change for the full cotangent complex; the transitivity distinguished triangle; localization compatibility. | The Stacks Project Authors (2026), Lemma 92.6.2, [Tag 08QQ](https://stacks.math.columbia.edu/tag/08QQ); Proposition 92.7.4, [Tag 08QX](https://stacks.math.columbia.edu/tag/08QX). Localization is the corresponding flat-base-change/transitivity specialization. |
| T7 | Given a square-zero base extension \(A\to C\), a \(C\)-algebra \(R\), an \(R\)-module \(M\), and a specified map \(I\to M\), existence of a compatible square-zero \(A\)-algebra extension of \(R\) by \(M\) is obstructed by a class in \(\operatorname{Ext}^2_R(L_{R/C},M)\). If it exists, its isomorphism classes form a torsor under \(\operatorname{Ext}^1_R(L_{R/C},M)\). | The Stacks Project Authors (2026), setup of Section 92.16 and Lemma 92.16.1, [Tag 08SM](https://stacks.math.columbia.edu/tag/08SM), [Tag 08SP](https://stacks.math.columbia.edu/tag/08SP). |
| T8 | Square-zero extensions of an algebra \(S\) by an \(S\)-module \(N\), with fixed base and fixed quotient, are classified by \(\operatorname{Ext}^1_S(L_{S/T},N)\); the zero class is the split extension. | The Stacks Project Authors (2026), Lemma 91.2.3, [Tag 0GPT](https://stacks.math.columbia.edu/tag/0GPT), and the identification of the naive cotangent complex with \(\tau_{\geq-1}L\) stated in the proof of [Tag 08SP](https://stacks.math.columbia.edu/tag/08SP). |

The local theorem EGA \(0_{\mathrm{IV}}\), 19.7.2 was also inspected during the investigation, but **is not being treated as a theorem in the required nonlocal generality**. The argument below constructs one global affine extension by the cotangent obstruction theorem after proving a global vanishing statement.

## 3. Elementary adic facts used in the proof

### 3.1. The ideal of definition is in the Jacobson radical

If \(S\) is complete and separated for the \(H\)-adic topology, then \(H\subset\operatorname{Jac}(S)\). For \(h\in H\) and \(s\in S\), the geometric series
\[
\sum_{m\geq0}(sh)^m
\]
converges and is an inverse of \(1-sh\). Consequently every maximal ideal of \(R\) contains \(J\).

### 3.2. The Artin–Rees inclusion

If \(S\) is Noetherian, \(H\subset S\) an ideal, and \(N\subset M\) finite \(S\)-modules, then for some \(c\)
\[
H^mM\cap N\subset H^{m-c}N\qquad(m\geq c).
\tag{3.1}
\]
Here is the needed proof. The Rees algebra
\[
\mathcal R=\bigoplus_{m\geq0}H^mt^m
\]
is a finite-type \(S\)-algebra, hence Noetherian. The graded module
\[
\bigoplus_{m\geq0}(H^mM\cap N)t^m
\]
is a submodule of the finite graded \(\mathcal R\)-module \(\bigoplus H^mMt^m\). Choose homogeneous generators of degrees at most \(c\). Their expressions in degree \(m\) give (3.1).

In particular, the filtration \(N\cap H^mM\) and the filtration \(H^mN\) are cofinal.

### 3.3. Finite modules over a complete Noetherian ring

If \(S\) is Noetherian and complete separated \(H\)-adically, every finite \(S\)-module \(M\) is complete separated \(H\)-adically.

For separatedness, \(N=\bigcap_mH^mM\) is a finite submodule. Apply (3.1) to \(N\subset M\). Since \(N\subset H^mM\) for every \(m\), taking \(m\geq c+1\) gives \(N\subset HN\); hence \(N=HN\). By 3.1 and Nakayama's lemma, \(N=0\).

For completeness, write \(M=S^r/K\). A compatible sequence modulo \(H^mM\) can be represented by elements \(x_m\in S^r\). Recursively subtract elements of \(K\) so that
\[
x_{m+1}-x_m\in H^mS^r.
\]
This is possible because compatibility says the difference lies in \(K+H^mS^r\). The resulting sequence converges in \(S^r\), and its image in \(M\) realizes the prescribed compatible sequence. Thus the completion map of \(M\) is surjective, and the separatedness just proved makes it an isomorphism.

These arguments also show that finite submodules of finite modules are closed, since the corresponding finite quotient is separated.

## 4. Local cotangent fibers and flatness of \(R\) over \(C\)

We prove
\[
R\text{ is flat over }C
\tag{4.1}
\]
and, for every prime \(\mathfrak p\supset J\),
\[
L\otimes_R^{\mathbf L}\kappa(\mathfrak p)
\text{ is concentrated in degree }0.
\tag{4.2}
\]

### 4.1. Localization preserves the required formal smoothness

Fix \(\mathfrak p\supset J\), and let \(\mathfrak q\) be its inverse image in \(C\). Put
\[
T=C_{\mathfrak q},\qquad S=R_{\mathfrak p}.
\]
The local map \(T\to S\) is formally smooth for the maximal-adic topology on \(S\).

Indeed, take a continuous \(T\)-algebra map \(S\to D/N\) with \(D\) discrete and \(N^2=0\). It kills \((\mathfrak pS)^a\) for some \(a\). Its restriction to \(R\) therefore kills \(J^a\), so the given formal smoothness of \(C\to R\) gives a \(C\)-algebra lift \(R\to D\). Every element of \(R\setminus\mathfrak p\) has invertible image modulo \(N\). Invertibility lifts across a square-zero ideal: if \(uv=1+n\), then \(v(1-n)\) is an inverse of \(u\). Hence the lift extends to \(S\to D\), and is a \(T\)-algebra map.

The resulting lift is continuous for the maximal-adic topology: its image of \((\mathfrak pS)^a\) lies in \(N\), so it kills \((\mathfrak pS)^{2a}\). This checks the localization argument for every discrete target, not just local or Noetherian ones.

### 4.2. Complete local rings

Let \(\widehat T\) and \(\widehat S\) be the maximal-adic completions. By T1 they are complete Noetherian local rings. By T2, \(\widehat T\to\widehat S\) is formally smooth for the target maximal-adic topology. By T3 it is regular and flat.

Applying T4 and T5, its ordinary cotangent complex satisfies
\[
L_{\widehat S/\widehat T}\simeq
\Omega_{\widehat S/\widehat T}[0],
\quad
\Omega_{\widehat S/\widehat T}
\text{ is a flat }\widehat S\text{-module}.
\tag{4.3}
\]
For clarity about the last assertion, write the regular map as a filtered colimit of smooth \(\widehat T\)-algebras \(S_\lambda\). The cotangent colimit statement gives the vanishing of negative cohomology. Moreover,
\[
\Omega_{\widehat S/\widehat T}
\simeq\varinjlim_\lambda
\left(\Omega_{S_\lambda/\widehat T}
\otimes_{S_\lambda}\widehat S\right).
\]
Each module in parentheses is projective over \(\widehat S\); a filtered colimit of flat modules is flat. Thus tensoring (4.3) with any residue field remains concentrated in degree zero.

### 4.3. Comparison with the original residue fiber

For any Noetherian local ring \(U\) with residue field \(k_U\), T1 and T6 give
\[
L_{\widehat U/U}\otimes_{\widehat U}^{\mathbf L}k_U
\simeq L_{k_U/k_U}=0.
\tag{4.4}
\]
In fact the square with \(U\to\widehat U\), \(U\to k_U\), and \(\widehat U\to k_U\) is Tor-independent because completion is flat, and \(\widehat U\otimes_U k_U=k_U\).

Apply (4.4) first to \(T\), then extend scalars from its residue field to \(\kappa(\mathfrak p)\); apply it also to \(S\). The transitivity triangles for
\[
T\longrightarrow S\longrightarrow\widehat S
\quad\text{and}\quad
T\longrightarrow\widehat T\longrightarrow\widehat S
\]
then give
\[
L_{S/T}\otimes_S^{\mathbf L}\kappa(\mathfrak p)
\simeq
L_{\widehat S/\widehat T}
\otimes_{\widehat S}^{\mathbf L}\kappa(\mathfrak p).
\tag{4.5}
\]
To spell out why the first outer term in the second triangle vanishes: its tensor with \(\kappa(\mathfrak p)\) is
\[
L_{\widehat T/T}
\otimes_{\widehat T}^{\mathbf L}\kappa(\mathfrak p)
\simeq
\left(
L_{\widehat T/T}\otimes_{\widehat T}^{\mathbf L}\kappa(\mathfrak q)
\right)
\otimes_{\kappa(\mathfrak q)}\kappa(\mathfrak p)=0.
\]
The corresponding term for \(S\to\widehat S\) vanishes by the same argument.

By localization compatibility, the left side of (4.5) is \(L\otimes_R^{\mathbf L}\kappa(\mathfrak p)\). Equation (4.3) proves (4.2).

Only residue fibers have been compared. The proof does **not** assert that an arbitrary topologically formally smooth map \(C\to R\) is an ordinary regular map.

### 4.4. Flatness

The composite \(T\to\widehat T\to\widehat S\) is flat. The map \(S\to\widehat S\) is faithfully flat. Therefore \(S\) is flat over \(T\): after tensoring an injective map of \(T\)-modules with \(S\), its kernel becomes zero after the faithfully flat base change \(S\to\widehat S\), and hence was already zero.

Every maximal ideal \(\mathfrak p\) of \(R\) contains \(J\), by 3.1. Thus the preceding argument applies to every maximal localization of \(R\). Since \(C_{\mathfrak q}\) is flat over \(C\), every such \(R_{\mathfrak p}\) is flat over \(C\). Flatness is local on the target: a kernel of a tensor-product map is an \(R\)-module, and vanishes if it vanishes at every maximal ideal. This proves (4.1).

## 5. A Noetherian derived fiber lemma, with full induction

### 5.1. Statement

Let \(S\) be Noetherian and let \(K\in D^{\leq0}(S)\). Suppose that for every prime \(\mathfrak p\) of \(S\),
\[
K\otimes_S^{\mathbf L}\kappa(\mathfrak p)
\]
has no negative cohomology. Then
\[
K\simeq F[0]
\]
for a flat \(S\)-module \(F\).

No finite-generation or boundedness-below assumption on the cohomology of \(K\) is needed. The assumption concerns **all negative derived residue fibers**, not merely a single \(\operatorname{Tor}_1\) group.

### 5.2. Closure properties

Let \(\mathcal C\) be the class of \(S\)-modules \(N\) such that \(K\otimes_S^{\mathbf L}N\) has no negative cohomology. A bounded-above free representative of \(K\) shows that its derived tensor product with a module is always in \(D^{\leq0}(S)\). Thus members of \(\mathcal C\) give a complex concentrated in degree zero.

The class \(\mathcal C\) has these properties:

1. It contains every residue field \(\kappa(\mathfrak p)\), by assumption.
2. It is closed under filtered colimits. Tensoring the chosen free representative commutes term by term with filtered colimits, and filtered colimits of modules are exact, so cohomology commutes with these colimits.
3. It is closed under extensions. Apply \(K\otimes_S^{\mathbf L}-\) to a short exact sequence and use its cohomology long exact sequence.
4. If \(0\to U\to V\to W\to0\) is exact and \(V,W\in\mathcal C\), then \(U\in\mathcal C\). For \(i<0\), the relevant exact segment is
\[
H^{i-1}(K\otimes_S^{\mathbf L}W)
\longrightarrow
H^i(K\otimes_S^{\mathbf L}U)
\longrightarrow
H^i(K\otimes_S^{\mathbf L}V).
\]
Both outer terms are zero.

### 5.3. Prime filtrations

Every finite \(S\)-module has a finite filtration with successive quotients \(S/\mathfrak p\).

One standard proof is short enough to include. A nonzero finite module has an element whose annihilator is maximal among annihilators of nonzero elements, since \(S\) is Noetherian. That annihilator is prime: if \(abx=0\) but \(bx\ne0\), then maximality applied to \(bx\) gives \(\operatorname{Ann}(bx)=\operatorname{Ann}(x)\), hence \(a\in\operatorname{Ann}(x)\). The cyclic submodule generated by \(x\) is therefore \(S/\mathfrak p\). Apply the same argument to the quotient and continue. An infinite continuation would give an infinite strictly increasing sequence of submodules of a Noetherian module, so the process terminates.

If the original finite module is supported on a closed subset \(Z\), every prime factor in this filtration belongs to \(Z\).

### 5.4. Noetherian induction

We prove \(S/\mathfrak p\in\mathcal C\) for every prime \(\mathfrak p\), by Noetherian induction on the closed subset \(V(\mathfrak p)\). This is a legitimate induction because the topological space \(\operatorname{Spec}(S)\) is Noetherian: descending chains of closed subsets stabilize.

Assume \(S/\mathfrak q\in\mathcal C\) whenever
\[
V(\mathfrak q)\subsetneq V(\mathfrak p).
\]
Let \(D=S/\mathfrak p\), a domain, and let \(F=\operatorname{Frac}(D)=\kappa(\mathfrak p)\). Consider
\[
0\longrightarrow D\longrightarrow F\longrightarrow F/D\longrightarrow0.
\tag{5.1}
\]

Every finite \(S\)-submodule \(T\) of \(F/D\) is annihilated by a nonzero element of \(D\): choose representatives of finitely many generators as fractions and multiply their nonzero denominators. Therefore the support of \(T\) is contained in
\[
V(\mathfrak p)\cap V(a)
\subsetneq V(\mathfrak p)
\]
for some \(a\notin\mathfrak p\). By 5.3, \(T\) has a prime filtration all of whose factors satisfy the induction hypothesis. Closure under extensions gives \(T\in\mathcal C\).

The module \(F/D\) is the filtered union of its finite submodules. Closure under filtered colimits gives \(F/D\in\mathcal C\). Since \(F=\kappa(\mathfrak p)\in\mathcal C\), closure under kernels in (5.1) now gives \(D=S/\mathfrak p\in\mathcal C\). This completes the induction.

### 5.5. Conclusion

Prime filtrations and extension closure now put every finite \(S\)-module in \(\mathcal C\). Every \(S\)-module is the filtered union of its finite submodules, so every \(S\)-module belongs to \(\mathcal C\).

Taking \(N=S\), the complex \(K\) has no negative cohomology; it already has no positive cohomology. Hence \(K\simeq H^0(K)[0]\). Taking arbitrary \(N\), we have
\[
\operatorname{Tor}_i^S(H^0(K),N)=0\qquad(i>0).
\]
In particular the \(\operatorname{Tor}_1\) criterion for flatness gives that \(H^0(K)\) is flat. This proves the lemma.

## 6. Projective reductions and Ext with complete coefficients

### 6.1. Derived reduction modulo \(J^n\)

Set
\[
S_n=R/J^n,\qquad K_n=L\otimes_R^{\mathbf L}S_n,\qquad n\geq1.
\]
The ring \(S_n\) is Noetherian. Its prime ideals correspond to the primes \(\mathfrak p\supset J\) of \(R\), with the same residue fields. By associativity of derived tensor products and (4.2),
\[
K_n\otimes_{S_n}^{\mathbf L}\kappa(\mathfrak p)
\simeq L\otimes_R^{\mathbf L}\kappa(\mathfrak p)
\]
is concentrated in degree zero. Section 5 therefore applies and gives
\[
K_n\simeq P_n[0],\qquad
P_n=H^0(K_n)=\Omega_{R/C}/J^n\Omega_{R/C},
\tag{6.1}
\]
where \(P_n\) is flat over \(S_n\).

The equality for \(H^0\) follows by taking a free representative of \(L\) in degrees at most zero: its degree-zero cokernel commutes with tensor product. No assertion about completeness or finite generation of \(\Omega_{R/C}\) is used.

### 6.2. Formal smoothness makes \(P_n\) projective

Take an arbitrary surjection \(V\to W\) of \(S_n\)-modules, and any \(S_n\)-linear map \(P_n\to W\). It corresponds to an ordinary \(C\)-derivation
\[
d:R\to W.
\]
Because \(J^nW=0\), the Leibniz rule shows
\[
d(J^{n+1})=0.
\tag{6.2}
\]
Indeed, differentiating a product of \(n+1\) elements of \(J\) leaves a product of \(n\) such elements multiplying each derivative.

Give the modules \(V,W\) their \(R/J^{n+1}\)-module structures through \(S_n\). Form the discrete split square-zero algebras
\[
(R/J^{n+1})\ltimes V
\longrightarrow
(R/J^{n+1})\ltimes W.
\]
Its kernel is square zero. The map
\[
R\longrightarrow (R/J^{n+1})\ltimes W,\qquad
r\longmapsto(\bar r,d(r))
\]
is a continuous \(C\)-algebra map by (6.2). Formal smoothness gives a lift to the left-hand algebra. Its first component must still be \(r\mapsto\bar r\), so its second component is a \(C\)-derivation \(R\to V\) lifting \(d\). The induced map on \(\Omega_{R/C}\) factors through \(P_n\), since \(J^nV=0\).

Thus every map \(P_n\to W\) lifts through every module surjection \(V\to W\), proving that \(P_n\) is projective. Combining this with (6.1),
\[
\boxed{
L\otimes_R^{\mathbf L}R/J^n
\simeq
\bigl(\Omega_{R/C}/J^n\Omega_{R/C}\bigr)[0],
\quad
\Omega_{R/C}/J^n\Omega_{R/C}
\text{ is projective over }R/J^n.
}
\tag{6.3}
\]

### 6.3. Modules killed by a power of \(J\)

If \(N\) is any \(R\)-module with \(J^nN=0\), derived adjunction and (6.3) give
\[
\operatorname{RHom}_R(L,N)
\simeq
\operatorname{RHom}_{S_n}(P_n,N).
\]
Consequently
\[
\operatorname{Ext}^i_R(L,N)=0\qquad(i>0).
\tag{6.4}
\]
The module \(N\) is arbitrary; it need not be finite.

### 6.4. The inverse-limit calculation

Let \(M\) be an \(R\)-module which is complete and separated for its \(J\)-adic topology, and put
\[
M_n=M/J^nM.
\]
Choose a free representative \(F^\bullet\) of \(L\), with \(F^i=0\) for \(i>0\), and define cochain complexes
\[
C_n^\bullet=\operatorname{Hom}_R^\bullet(F^\bullet,M_n).
\]
The maps \(M_{n+1}\to M_n\) are surjective. Every term of \(F^\bullet\) is free, of possibly infinite rank, so every map
\[
C_{n+1}^j\longrightarrow C_n^j
\]
is surjective. This is termwise lifting of a family of images of free generators; it does not require a finite-rank free module.

Completeness of \(M\), and commutation of \(\operatorname{Hom}\) with limits, give
\[
\operatorname{Hom}_R^\bullet(F^\bullet,M)
=\varprojlim_n C_n^\bullet.
\tag{6.5}
\]
For these countable inverse systems of complexes there is an exact sequence of complexes
\[
0\longrightarrow\varprojlim C_n^\bullet
\longrightarrow\prod_n C_n^\bullet
\xrightarrow{\,1-\mathrm{shift}\,}
\prod_n C_n^\bullet
\longrightarrow0.
\tag{6.6}
\]
Surjectivity on the right is precisely where termwise surjectivity is used: given a sequence \(y_n\), solve recursively \(x_n-f_{n+1,n}(x_{n+1})=y_n\), choosing a lift at each stage. Products of modules are exact, so taking cohomology of (6.6) gives
\[
0\longrightarrow
\varprojlim\nolimits^1 H^{i-1}(C_n^\bullet)
\longrightarrow
H^i(\varprojlim C_n^\bullet)
\longrightarrow
\varprojlim H^i(C_n^\bullet)
\longrightarrow0.
\tag{6.7}
\]
Here \(\varprojlim^1\) is the cokernel of \(1-\mathrm{shift}\) on the corresponding product of cohomology modules.

By (6.4),
\[
H^i(C_n^\bullet)=\operatorname{Ext}^i_R(L,M_n)=0
\qquad(i>0).
\]
Thus (6.7) immediately gives \(\operatorname{Ext}^i_R(L,M)=0\) for \(i\geq2\).

For \(i=1\), we must also check surjectivity of the transition maps on \(H^0\). We have
\[
H^0(C_n^\bullet)=\operatorname{Hom}_R(\Omega_{R/C},M_n).
\]
Both \(M_{n+1}\) and \(M_n\) are modules over \(R/J^{n+1}\), and
\[
\operatorname{Hom}_R(\Omega_{R/C},M_j)
=
\operatorname{Hom}_{R/J^{n+1}}(P_{n+1},M_j)
\quad (j=n,n+1).
\]
The projectivity of \(P_{n+1}\) therefore makes
\[
H^0(C_{n+1}^\bullet)\longrightarrow H^0(C_n^\bullet)
\]
surjective. Consequently \(\varprojlim^1 H^0(C_n^\bullet)=0\).

We have proved the full assertion needed later:
\[
\boxed{
\operatorname{Ext}^i_R(L,M)=0\quad(i>0)
\quad\text{for every complete separated \(J\)-adic \(R\)-module \(M\).}
}
\tag{6.8}
\]
In the application, completeness follows from finite generation and Section 3.3.

## 7. Existence, flatness, Noetherianity, and completeness of the lift

### 7.1. The obstruction vanishes

Let
\[
M=I\otimes_C R.
\]
Since \(A\) is Noetherian, the ideal \(I\) is finite as an \(A\)-module, hence finite as a \(C\)-module. Thus \(M\) is finite over \(R\), and is complete separated \(J\)-adically by Section 3.3.

Use the specified \(C\)-linear map
\[
c:I\longrightarrow M,\qquad i\longmapsto i\otimes1.
\]
The square-zero obstruction theorem T7 places the obstruction to a compatible \(A\)-algebra extension in
\[
\operatorname{Ext}^2_R(L_{R/C},M).
\]
This group is zero by (6.8). Therefore there exists a commutative \(A\)-algebra \(B\) and an exact sequence
\[
0\longrightarrow M\longrightarrow B
\xrightarrow{\pi}R\longrightarrow0
\tag{7.1}
\]
whose kernel has square zero, whose induced module structure on \(M\) is the prescribed \(R\)-module structure, and for which the image of \(i\in I\) is \(i\otimes1\).

The image of \(I\) generates \(M\) as an \(R\)-module. Hence
\[
IB=M,\qquad B/IB=R
\tag{7.2}
\]
with the specified quotient map. In particular this construction supplies the required specified reduction, not merely an abstractly isomorphic quotient.

### 7.2. Flatness over \(A\)

The natural multiplication map
\[
I\otimes_A B
\simeq I\otimes_C(B/IB)
=I\otimes_C R=M
\longrightarrow B
\]
is the injection in (7.1). Tensoring \(0\to I\to A\to C\to0\) with \(B\) therefore gives
\[
\operatorname{Tor}_1^A(B,C)=0.
\tag{7.3}
\]
Also \(B/IB=R\) is flat over \(C\), by (4.1).

Here is an elementary proof that these two assertions imply flatness of \(B\) over \(A\), with no finite-generation assumption on \(B\) as an \(A\)-module.

First let \(N\) be any \(C\)-module. Choose an exact sequence of \(C\)-modules
\[
0\longrightarrow K\longrightarrow P\longrightarrow N\longrightarrow0
\]
with \(P\) free over \(C\). Equation (7.3) and commutation of Tor with direct sums give \(\operatorname{Tor}_1^A(B,P)=0\). The map
\[
B\otimes_AK=R\otimes_CK
\longrightarrow
B\otimes_AP=R\otimes_CP
\]
is injective because \(R\) is flat over \(C\). The Tor long exact sequence now gives \(\operatorname{Tor}_1^A(B,N)=0\).

For an arbitrary \(A\)-module \(N\), the modules \(IN\) and \(N/IN\) are annihilated by \(I\), since \(I^2=0\). Apply the preceding result to the ends of
\[
0\longrightarrow IN\longrightarrow N\longrightarrow N/IN\longrightarrow0.
\]
The Tor long exact sequence gives \(\operatorname{Tor}_1^A(B,N)=0\). Thus \(B\) is flat over \(A\).

### 7.3. Noetherianity

The quotient \(R\) is Noetherian and the square-zero ideal \(M\) is finite over \(R\). Every ideal \(K\subset B\) is finitely generated: its image in \(R\) has finitely many generators, which can be lifted to \(K\), and \(K\cap M\) is a finite \(R\)-submodule of \(M\). The lifted generators together with generators of \(K\cap M\) generate \(K\) over \(B\). Hence \(B\) is Noetherian.

### 7.4. Completeness for \(Q=\pi^{-1}(J)\)

Define \(Q=\pi^{-1}(J)\). Its image in \(R\) is \(J\), and its action on \(M\) is through \(J\), so
\[
Q^nM=J^nM.
\tag{7.4}
\]
The sequences
\[
0\longrightarrow M/(M\cap Q^n)
\longrightarrow B/Q^n
\longrightarrow R/J^n
\longrightarrow0
\tag{7.5}
\]
are exact. The left-hand transition maps are surjective, so inverse limit preserves exactness here.

Now \(B\) is known to be Noetherian, independently of any completeness claim. Apply Artin–Rees to \(M\subset B\). In view of (7.4), the filtration \(M\cap Q^n\) is cofinal with \(J^nM\). Therefore
\[
\varprojlim_n M/(M\cap Q^n)=M.
\]
The right-hand limit in (7.5) is \(R\), by the given completeness of \(R\). Comparing the inverse limit of (7.5) with (7.1), the natural maps on both end terms are isomorphisms. The middle map is consequently an isomorphism:
\[
B\xrightarrow{\sim}\varprojlim_n B/Q^n.
\tag{7.6}
\]
This proves completeness and separatedness for the required \(Q\)-adic topology.

## 8. Formal smoothness of the constructed lift for all discrete targets

By flatness of \(B\) over \(A\), the square
\[
A\longrightarrow B,\qquad
A\longrightarrow C,\qquad
B\longrightarrow R=B\otimes_A C
\]
is Tor-independent. Thus T6 gives
\[
L_{B/A}\otimes_B^{\mathbf L}R
\simeq L_{R/C}.
\tag{8.1}
\]

Let \(N\) be an arbitrary \(B\)-module with \(Q^nN=0\). Filter it by
\[
0\longrightarrow IN\longrightarrow N\longrightarrow N/IN\longrightarrow0.
\tag{8.2}
\]
Both end modules are annihilated by \(I\), and hence are \(R\)-modules; both are annihilated by \(J^n\). Derived adjunction, (8.1), and (6.4) give
\[
\operatorname{Ext}^i_B(L_{B/A},IN)=
\operatorname{Ext}^i_B(L_{B/A},N/IN)=0
\qquad(i>0).
\]
The Ext long exact sequence of (8.2) yields, in particular,
\[
\operatorname{Ext}^1_B(L_{B/A},N)=0.
\tag{8.3}
\]

Now take **any** discrete \(A\)-algebra \(D\), **any** square-zero ideal \(N\subset D\), and **any** continuous \(A\)-algebra homomorphism
\[
\varphi:B\longrightarrow D/N.
\]
Choose \(n\geq1\) such that \(\varphi(Q^n)=0\). Give \(N\) its \(B\)-module structure through \(\varphi\); then \(Q^nN=0\).

The pullback ring
\[
E=B\times_{D/N}D
\]
is an \(A\)-algebra square-zero extension of \(B\) by \(N\). By T8 and (8.3), its extension class is zero, so it has an \(A\)-algebra section \(B\to E\). Composing with \(E\to D\) gives an \(A\)-algebra lift \(\psi:B\to D\) of \(\varphi\).

Continuity is automatic at this point and is checked explicitly:
\[
\psi(Q^n)\subset N
\quad\Longrightarrow\quad
\psi(Q^{2n})=0
\]
because \(N^2=0\). Therefore \(\psi\) is continuous to the discrete target.

This proves the stated formal smoothness without any restriction on the target ring, its ideal, its module ranks, or its finite generation.

## 9. Uniqueness, automorphisms, and the module consequences in A

### 9.1. Isomorphism inducing the identity on \(R\)

Let \(B_1,B_2\) be two lifts as in Statement A, each equipped with its specified identification of reduction with \(R\). Flatness over \(A\) gives canonical identifications
\[
IB_j\simeq I\otimes_C R=M.
\]
Indeed, tensoring \(0\to I\to A\to C\to0\) with \(B_j\) is exact. Both rings are therefore solutions of the same square-zero extension problem with the same map \(c:I\to M\).

By T7 their isomorphism classes form a torsor under
\[
\operatorname{Ext}^1_R(L_{R/C},M),
\]
which is zero by (6.8). Hence there exists an \(A\)-algebra isomorphism
\[
B_1\xrightarrow{\sim}B_2
\]
inducing the identity on \(R\). It carries \(\pi_1^{-1}(J)\) to \(\pi_2^{-1}(J)\), so it and its inverse are continuous for the specified adic topologies.

The first checkpoint also contains an independently reconstructed proof of this uniqueness assertion by lifting to a complete target and applying the flat-target lemma. The present argument is shorter because the Ext vanishing has now been established.

### 9.2. The exact automorphism group

Fix a lift \(B\), and identify \(IB=M=I\otimes_C R\). If \(\sigma\) is an \(A\)-algebra automorphism of \(B\) inducing the identity on \(R\), put
\[
\delta=\sigma-\operatorname{id}_B:B\to M.
\]
It is zero on \(IB\): for \(i\in I\), \(b\in B\),
\[
\sigma(ib)-ib=i(\sigma(b)-b)=0
\]
because \(\sigma(b)-b\in IB\) and \(I^2=0\). Thus \(\delta\) factors through an additive map \(d:R\to M\). Expanding \(\sigma(xy)\) and using \(M^2=0\) gives
\[
d(rs)=r\,d(s)+s\,d(r).
\]
It vanishes on \(C\), because \(\sigma\) fixes \(A\). Hence
\[
d\in\operatorname{Der}_C(R,M).
\]

Conversely, any such derivation defines
\[
\sigma_d(b)=b+d(\pi(b)).
\]
The Leibniz rule and \(M^2=0\) make this an \(A\)-algebra endomorphism. Its inverse is \(\sigma_{-d}\), since \(\pi\circ d=0\). Composition satisfies
\[
\sigma_d\circ\sigma_e=\sigma_{d+e}.
\]
Therefore
\[
\boxed{
\operatorname{Aut}_{A,R}(B)
\simeq
\bigl(\operatorname{Der}_{A_0}(B_0,I\otimes_{A_0}B_0),+\bigr).
}
\tag{9.1}
\]

These are ordinary derivations. No hidden continuity restriction changes the group. Each resulting automorphism preserves \(Q=\pi^{-1}(J)\), and is therefore continuous with continuous inverse. Also, directly from Leibniz,
\[
d(J^{m+1})\subset J^mM,
\]
so each derivation is continuous for the natural adic module topology as well.

Isomorphisms need not be unique. For example, with \(A=k[\epsilon]/(\epsilon^2)\), \(R=k[[t]]\), and \(B=A[[t]]\), the map \(t\mapsto t+\epsilon\) is a nonidentity \(A\)-algebra automorphism reducing to the identity on \(R\). It acts by
\[
f(t)\longmapsto f(t)+\epsilon f'(t)
\]
on coefficients in \(k\), and its inverse is obtained by replacing \(\epsilon\) by \(-\epsilon\). The finite-dimensionality of \(A\) over \(k\) gives \(A[[t]]\simeq A\otimes_k k[[t]]\), hence flatness over \(A\); its usual power-series topology agrees with the \((t,\epsilon)\)-adic topology.

### 9.3. Module preservation

The ring \(B\) constructed in Sections 7–8 is a Noetherian flat \(A\)-algebra with the required topology. Therefore Statement B applies:

- if \(R\) is formally projective over \(C\), then \(B\) is formally projective over \(A\);
- if \(R\) has a basis of open \(C\)-submodules with projective quotients, then the complete separated ring \(B\) has such a basis over \(A\).

A complete proof of Statement B was already preserved before the existence argument and before the post-preservation source exposures. It appears in Sections 3–6 of the immutable first checkpoint, identified by its filename and SHA-256 in Section 0. Its proof is independent of formal smoothness. For a single-file proof record, those arguments are reproduced in Section 10 below.

At this point the existence, specified reduction, flatness, Noetherianity, completeness, formal smoothness, uniqueness up to isomorphism, and exact automorphism group in Statement A have all been proved.

## 10. Complete proof of standalone Statement B: preserved argument

The following is a mechanical reproduction of Sections 3–6 of the immutable first checkpoint. The original section and equation numbers are retained within this excerpt, so references to Sections 3–6 in the excerpt refer to that original numbering. Only heading depth has been increased to place the excerpt inside this section. No mathematical text has been changed. This proof was reconstructed before the post-preservation published-source investigation; its complete argument is available here without requiring another file.

### 3. Elementary preliminary lemmas

Throughout, \(I^2=0\), \(A_0=A/I\), and an \(A_0\)-module is regarded as an \(A\)-module annihilated by \(I\).

#### 3.1. A flat target and an isomorphism modulo \(I\)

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

#### 3.2. Lifting arbitrary-rank projective modules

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

#### 3.3. The Artin–Rees inclusion used below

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

#### 3.4. Completeness of finite modules over a complete Noetherian ring

If \(B\) is complete and separated for \(Q\), then \(Q\subset\operatorname{Jac}(B)\): for every \(q\in Q\), the series \(\sum_{n\ge0}q^n\) converges and is an inverse of \(1-q\).

Every finite \(B\)-module \(M\) is \(Q\)-adically separated. Indeed, \(N=\bigcap_nQ^nM\) is finite, and (3.1) applied to \(N\subset M\) gives \(N=QN\); finite Nakayama gives \(N=0\).

It is also complete. Present it as \(B^r/L\). Given compatible elements modulo \(Q^nM\), choose representatives in \(B^r\); at each step subtract an element of \(L\) to make successive representatives agree modulo \(Q^nB^r\). They are then Cauchy, so converge in \(B^r\). Their limit represents the given compatible system. Separatedness gives injectivity. In particular \(B/IB\) is complete and separated in its quotient \(Q\)-adic topology whenever \(B\) is.

### 4. Topological formal projectivity as eventual splitting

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

### 5. Proof of standalone Statement B, first assertion

Assume that \(B\) is Noetherian and flat over \(A\), and that \(B_0\) is topologically formally projective over \(A_0\). No completeness is assumed in this section.

#### 5.1. The relevant Tor system is pro-zero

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

#### 5.2. Extensions by modules annihilated by \(I\)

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

#### 5.3. Arbitrary target kernels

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

### 6. Proof of standalone Statement B, strict assertion

Assume additionally that \(B\) is complete and separated for \(Q\), and that \(B_0\) has a basis of open \(A_0\)-submodules with projective quotients.

#### 6.1. A product decomposition of the special-fiber module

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

#### 6.2. Lift the factors and construct a convergent map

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

#### 6.3. Prove the inverse is continuous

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

## 11. Exposure chronology and rejected approaches

### 11.1. Before the first preservation

1. The parent supplied only the two statements reproduced in Section 1. No target proof was supplied.
2. The worker reconstructed the Artin–Rees/pro-Tor proof of formal projectivity, the product construction for strict formal projectivity, a complete-target square-zero lifting argument, and uniqueness and automorphisms conditional on existence. One attempted fresh-worker delegation was rejected by the thread limit; no subordinate mathematical findings were received.
3. Public searches then exposed snippets about formal smoothness, Cohen structure theorems, EGA paragraphs 19.7–19.8, and smooth finite-presentation lifting. These snippets did not supply a complete proof of the nonlocal target.
4. The only full mathematical webpage opened before the first preservation was the official Stacks Project Section 15.38, Tag 07EA. Its complete-target lifting lemma, 15.38.5, confirmed the square-zero specialization already reconstructed. The individual stable tag was later resolved as 07NJ.
5. The partial attempt was preserved with the exact status and hash given in Section 0: B complete; A existence unresolved. Its two original check-event rows are retained unchanged.

### 11.2. After the first preservation: local literature and failed routes

6. The parent supplied the external French EGA source locator:
   
   source/latex_sources/EGA_FR/source/ega4/ega0-19-fr.tex

   This was identified as a transcription of published literature, not as the central manuscript or a previous workspace target proof. The worker opened relevant portions of EGA \(0_{\mathrm{IV}}\), Section 19:
   
   - 19.3.3–19.3.4, on polynomial and power-series formal smoothness;
   - material in 19.5.6.7–19.5.6.8 and 19.5.7–19.5.8, concerning normal/conormal criteria;
   - 19.7.1, on formal smoothness and flatness for local Noetherian maps;
   - 19.7.2 and 19.7.3, including the proof of the local lifting theorem and its remarks.

   The precise useful scope check is that 19.7.2 assumes local rings and a complete local target. The surrounding 19.7.3 remarks were also read. The local published proof was exposed after the preserved attempt; no claim is made that this source remained unseen. It did not by itself prove the requested nonlocal statement.

7. The primary publication metadata was checked at [NUMDAM](https://www.numdam.org/item/PMIHES_1964__20__5_0/). Attempts to retrieve the large PDF directly failed or timed out, so the supplied external TeX transcription was used for the relevant theorem text. The relevant printed locations are EGA \(0_{\mathrm{IV}}\), 19.7.1, pp. 104–105, and 19.7.2–19.7.3, pp. 108–109.

8. The following shortcuts were considered and rejected, and are not used:
   
   - applying the \(C\)-algebra lifting property to an arbitrary \(A\)-algebra target which has no compatible \(C\)-algebra structure;
   - assuming a finite polynomial presentation for \(R\);
   - assuming an infinite polynomial completion is Noetherian or flat without proof;
   - inferring existence of a lift merely from projectivity of a differential module;
   - treating EGA's local lifting result as the required global affine result;
   - assuming topological formal smoothness makes the original ordinary map regular;
   - using only degree-one residue-field Tor vanishing as a flatness criterion for an arbitrary module or complex;
   - commuting Ext with inverse limits without proving the needed transition-map conditions;
   - treating a product of projective modules as projective;
   - treating an algebraic bijection of complete topological modules as a homeomorphism without proving inverse continuity.

   In particular, ordinary regularity is only asserted for the map between the two complete local rings in Section 4.2. The comparison back to the original ring is made only after derived tensoring with the relevant residue field.

### 11.3. After the first preservation: cotangent-complex route

9. Further general searches exposed snippets on André–Quillen criteria, derived residue-fiber flatness, and related discussions. Full proofs from secondary discussions were not adopted as authorities. The Noetherian prime-filtration argument in Section 5 was reconstructed and written out directly.

10. The worker opened the official Stacks Project Section 15.50, Tag 07PK, and Proposition 15.50.2, Tag 07PM. This supplied the complete-local regularity input and materially shaped the eventual argument.

11. The worker then opened Popescu's theorem, Tag 07GC; the cotangent-complex and deformation sections and individual results listed below were consulted in successive batches:
   
   - Tag 08QH, Lemma 92.4.7, was opened during exploration of polynomial cotangent complexes, but is not needed in the final argument.
   - Tag 08S3, Section 91.2, supplied the general square-zero extension framework.
   - Tags 08SM and 08SP supplied the full-cotangent Ext-squared obstruction theorem.
   - Tag 08R5 supplied the smooth cotangent-complex statement.
   - Tags 08PL and 08S9 supplied the cotangent-complex construction and filtered-colimit compatibility.
   - Tags 00MD and 051C, Section 10.99 and Lemma 10.99.8, were consulted for nilpotent flatness criteria. Section 7.2 above gives the required square-zero module argument explicitly instead of leaving it as an imported criterion.
   - Tags 08QR and 08QX supplied the transitivity triangle.
   - Tag 08QL, Lemma 92.6.2, supplied Tor-independent base change; its individual tag was later resolved as 08QQ.

   These general sources influenced the completed reconstruction. The full existence proof is therefore explicitly source-assisted.

12. During final checking, the worker reopened Tags 07PM, 08SP, 08QL, 07EA, 08S3, 08SM, 07GC, 08S9, and 08R5 to verify hypotheses and exact statements. Section 10.97, Tag 0BNH, was opened for Noetherian completion facts. The individual locators 08QQ, 07ED, 0GPT, 00MB, 00MC, and 07NJ were resolved and opened. The original partial checkpoint was read solely to preserve and mechanically reproduce this worker's own proof.

13. The complete A argument was saved incrementally in the present file. Sections 6–9 were on disk at 19:06:46 UTC on 29 November 2026; the B excerpt and this exposure record were then added. No central manuscript or previous workspace proof was opened before or during this reconstruction.

This chronology records the relative sequence and the substantive batches of exposure. It is not a claim that every search snippet had an individually retained timestamp. The imported mathematical assertions used in the finished proof all have exact official locators in Section 2.

## 12. Actual checks and statement outcomes

### 12.1. Statement A

**Outcome:** proved as stated by a same-model, source-assisted independent reconstruction, relative to the explicit general published inputs T1–T8.

The worker checked the following points directly in the argument:

- Localization lifts invertible elements across square-zero ideals, and the localized lift kills the doubled maximal-ideal power.
- Both local rings are completed before applying the complete-local regularity theorem.
- Completion contributes zero to the cotangent complex only after the indicated residue-field tensor product; ordinary regularity of the uncompleted global map is not presumed.
- The derived fiber lemma uses all negative residue-fiber cohomology, Noetherian induction, finite prime filtrations, and filtered unions.
- The projectivity test for \(P_n\) uses arbitrary module surjections and a continuous map to a discrete square-zero algebra.
- Cochain transition maps in the inverse-limit calculation are surjective because the chosen resolution is termwise free.
- Degree-zero cohomology transitions are separately surjective because \(P_{n+1}\) is projective.
- The obstruction theorem is applied with the specified map \(i\mapsto i\otimes1\), so the kernel is exactly \(IB\) and the reduction is the specified \(R\).
- Flatness uses both \(\operatorname{Tor}_1^A(B,C)=0\) and flatness of \(R\) over \(C\), then checks arbitrary modules by the \(I\)-filtration.
- Noetherianity is proved before Artin–Rees is used to prove completeness of the new ring.
- Formal smoothness is checked for arbitrary discrete targets and arbitrary square-zero ideals; the lifted homomorphism kills \(Q^{2n}\).
- Uniqueness is uniqueness of isomorphism class with fixed reduction, while the automorphism group is exactly the stated additive group of ordinary derivations.

No counterexample or unresolved gap remains in this reconstruction, conditional on the standard imported theorems as stated. This is a mathematical check by the same model, not machine-checked proof.

### 12.2. Statement B

**Outcome:** independently reproved as stated in the immutable first checkpoint; rechecked and reproduced in this completed record.

The worker checked, without importing formal smoothness:

- the equivalence between topological module projectivity and eventual splitting of extensions of the discrete quotients;
- the exact Tor formula
  \[
  \operatorname{Tor}_1^A(B/Q^n,A_0)
  \simeq (Q^n\cap IB)/(IQ^n);
  \]
- Artin–Rees vanishing of the transition maps in this Tor system;
- reduction of extensions with coefficients killed by \(I\), including the fiber-product reconstruction;
- passage to arbitrary coefficients through \(0\to IT\to T\to T/IT\to0\);
- lifting projective modules of arbitrary rank by idempotents;
- the identity \(I\prod L_m=\prod IL_m\), using finite generation of \(I\);
- convergence of the product-to-\(B\) map and the separate proof of continuity of its inverse;
- projectivity only of the finite-prefix quotients, with no projectivity assumption on the infinite product.

The recheck in this document is not a second independent reviewer or an additional independent-model check. It is this same worker's later examination of the preserved proof.

### 12.3. Scope of verification and files

The original partial record is unchanged. Its original A and B check events remain unchanged. New completion/recheck events are appended to:

VOL_III_D_SCHEMES_ADIC_COHEN_CHECK_EVENTS.tsv

No central table, manuscript, or paper file was edited. No human review occurred. No proof assistant, formal checker, or computation establishes the mathematical claims; the recorded checks are explicit mathematical reasoning and source-statement verification.

## 13. References

Grothendieck, A. (1964). *Éléments de géométrie algébrique: IV. Étude locale des schémas et des morphismes de schémas (première partie)* (with the collaboration of J. Dieudonné). *Publications Mathématiques de l'IHÉS, 20*, 5–259. https://doi.org/10.1007/BF02684747. Primary digital record: https://www.numdam.org/item/PMIHES_1964__20__5_0/. Consulted locations: \(0_{\mathrm{IV}}\), 19.3.3–19.3.4; selected material in 19.5.6–19.5.8; 19.7.1–19.7.3.

The Stacks Project Authors. (2026). *The Stacks Project*. Retrieved November 29, 2026, from https://stacks.math.columbia.edu/. Exact theorem, lemma, and stable-tag locators are supplied in Section 2. Additional consulted exploratory or scope-check locators are enumerated in Section 11.

The result called Popescu's theorem is used in the precise form in The Stacks Project, Theorem 16.12.1, Tag 07GC. The worker consulted that official theorem and proof; this record does not claim to have independently read Popescu's original journal papers.

**End of completed reconstruction.**




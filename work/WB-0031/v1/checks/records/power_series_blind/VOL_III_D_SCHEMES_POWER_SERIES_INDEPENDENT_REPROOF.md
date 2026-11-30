# Independent reproof: discrete formal power-series algebras

## 0. Identity, scope, and exposure record

- **Record date:** 29 November 2026 (2026-11-29).
- **Model description required for this record:** GPT-6 Astra (OpenAI), ChatGPT Pro mode.
- **Effort setting:** not exposed by the runtime.
- **Check type:** same-model independent reproof; not formal verification.
- **Human review:** none.
- **Worker:** `/root/power_series_blind`.
- **Initial exposure:** only Statements A and B reproduced verbatim in Section 1, the requested protocol, and general session instructions. No previous proof of either target statement was supplied.
- **Target-material access:** no workspace source papers, old proof files, prior reviews, central tables, manuscript files, or other agents' mathematical materials were opened before this reconstruction was preserved. This worker created only its own requested record files.
- **External-source exposure before preservation:** none. No web search, published proof, textbook statement, or external mathematical source was consulted. All auxiliary facts used below are proved to the extent needed. Consequently this record contains no claim of literature verification or of independence from the model's general mathematical training.
- **Communication exposure:** the worker sent the parent progress reports describing its own reconstruction; it received no mathematical hints or target-proof text before preserving this record.
- **Scope of the independence claim:** an independent reconstruction within the same model family, from the supplied statements. This is neither independent-model review, human review, proof-assistant verification, nor a claim that the model had never encountered related mathematics during training.

The first response to the parent explicitly confirmed: “no previous target proof was supplied.” The proofs below concern ordinary algebraic Kähler differentials and the stated unrestricted square-zero lifting property throughout. Every ring has the discrete topology. Termwise manipulations of formal series establish identities in rings; they do not change the meaning of the differential module or the lifting problem.

**Outcome:** both statements, including the absence of a finite-dimensionality assumption in A and the absolute rather than relative imperfection condition in B, are proved below.

## 1. Exact initial statements

> STATEMENT A. Let k⊂K be fields of characteristic zero, let n≥1, and set A=K[[t1,...,tn]]. With ALL rings given the discrete topology, the ordinary Kähler differential A-module Ω_(A/k) is not projective (hence is not free). Consequently A is not formally smooth over k. No finite-dimensionality restriction on Ω_(K/k) is imposed. Formal smoothness means lifting every k-algebra homomorphism A→C/J for arbitrary commutative unital k-algebra C and square-zero ideal J⊂C to A→C, with no continuity or finite-generation restriction.

> STATEMENT B. Let k⊂K be fields of characteristic p>0 and n≥1. The discrete k-algebra A=K[[t1,...,tn]] is formally smooth over k if and only if K/k is separable and [K:K^p] is finite. 'Separable' for an arbitrary extension means all finitely generated intermediate extensions are separably generated. If the conditions hold, a finite absolute p-basis c1,...,cr of k extends to a finite absolute p-basis c1,...,cr,b1,...,bs of K, and Ω_(A/k) is free on db1,...,dbs,dt1,...,dtn. A finite absolute p-basis is a finite set whose monomials with exponents0,...,p−1 form a basis over the pth-power subfield.

The stable provisional identifiers supplied with the task are:

- `E:VOL_III_D_SCHEMES:theorem-characteristic-zero-power-series-obstruction`.
- `E:VOL_III_D_SCHEMES:theorem-positive-characteristic-power-series-criterion`.

## 2. Two general module and lifting facts

### 2.1. Discrete formal smoothness implies projectivity of ordinary differentials

Let \(R\) be a formally smooth \(k\)-algebra in the stated square-zero sense. Let \(q:M\twoheadrightarrow N\) be any surjective homomorphism of \(R\)-modules. The square-zero extension

\[
R\ltimes M=R\oplus M,\qquad
(a,m)(b,n)=(ab,an+bm)
\]

is a commutative unital \(k\)-algebra, with \(k\to R\ltimes M\) given by \(a\mapsto(a,0)\). The ideal \(0\oplus\ker q\) is square-zero, and its quotient is \(R\ltimes N\).

Given an \(R\)-linear map \([external-host-path] N\), write \(D=u\circ d_{R/k}\). Then

\[
a\longmapsto(a,D(a))
\]

is a \(k\)-algebra homomorphism \(R\to R\ltimes N\). A formal-smoothness lift to \(R\ltimes M\) necessarily has first coordinate \(a\), so it is \(a\mapsto(a,\widetilde D(a))\), where \(\widetilde D:R\to M\) is a \(k\)-derivation and \(q\widetilde D=D\). Universality of ordinary differentials gives an \(R\)-linear lift \(\widetilde [external-host-path] M\) of \(u\).

Thus \(\operatorname{Hom}_R(\Omega_{R/k},-)\) carries every surjection to a surjection. This is precisely projectivity. No continuity, finite generation, or finiteness of any module has been used.

### 2.2. Projective modules over a separated ring are separated

Suppose \(x\in R\) and \(\bigcap_{N\geq 1}x^N R=0\). If \(P\) is projective, choose a split injection

\[
\iota:P\hookrightarrow F=\bigoplus_{\lambda\in\Lambda}R.
\]

Every coordinate of an element in \(\bigcap_N x^N F\) lies in \(\bigcap_Nx^NR=0\), so this intersection is zero. If \(v\in\bigcap_Nx^NP\), then \(\iota(v)\in\bigcap_Nx^NF=0\), whence \(v=0\). Therefore

\[
\boxed{P\text{ projective}\quad\Longrightarrow\quad
\bigcap_{N\geq1}x^NP=0.}
\]

This argument applies to free modules of arbitrary rank and avoids any finite-generation assumption or use of Nakayama's lemma.

### 2.3. Formal smoothness descends to algebra retracts

If \(B\xrightarrow{i}R\xrightarrow{r}B\) are \(k\)-algebra maps with \(ri=\operatorname{id}_B\), then formal smoothness of \(R/k\) implies formal smoothness of \(B/k\). Indeed, for \(\phi:B\to C/J\), lift \(\phi r:R\to C/J\), then restrict that lift along \(i\).

This applies both to \(K\subset K[[t]]\to K\) and to

\[
K[[t_1]]\subset K[[t_1,\ldots,t_n]]
\xrightarrow{t_2=\cdots=t_n=0}K[[t_1]].
\]

## 3. Proof of A: a nonzero infinitely divisible ordinary differential

Write \(t=t_1\), \(A=K[[t_1,\ldots,t_n]]\), and

\[
e(t)=\sum_{j=0}^{\infty}\frac{t^j}{j!}\in\mathbb Q[[t]]\subset A.
\]

The inclusion \(\mathbb Q\subset k\) follows from characteristic zero. We prove that

\[
\omega=d_{A/k}e-e\,d_{A/k}t
\]

is nonzero and belongs to every \(t^NA\)-multiple of \(\Omega_{A/k}\).

### 3.1. Formal exponential transcendence over \(K(t)\)

The element \(e(t)\) is transcendental over \(K(t)\), for every characteristic-zero field \(K\). To prove this algebraically, suppose its monic minimal polynomial is

\[
P(Y)=Y^d+\sum_{j=0}^{d-1}a_j(t)Y^j\in K(t)[Y],
\qquad d\geq1.
\]

Its constant coefficient \(a_0\) is nonzero, since \(e\neq0\). The ordinary termwise derivative on \(K((t))\) satisfies \(e'=e\). Differentiating \(P(e)=0\) gives \(Q(e)=0\), where

\[
Q(Y)=dY^d+\sum_{j=0}^{d-1}\bigl(a'_j+ja_j\bigr)Y^j.
\]

Minimality of \(P\) implies \(P\mid Q\). The two have the same degree and the leading coefficient of \(Q\) is \(d\neq0\); hence \(Q=dP\). In particular \(a'_0=da_0\).

No nonzero rational function \(a=u/v\in K(t)\) can satisfy \(a'=da\) with nonzero constant \(d\): the equation becomes

\[
u'v-uv'=duv,
\]

whose left-hand side has degree at most \(\deg u+\deg v-1\), while the right-hand side has degree \(\deg u+\deg v\). This is impossible. Thus \(e\) is transcendental over \(K(t)\).

### 3.2. Nonzeroness in the ordinary differential module

Let \(L=\operatorname{Frac}(A)\). Since \(t,e\) are algebraically independent over \(K\), there is a \(K\)-derivation on \(K(t,e)\) with

\[
\delta(t)=0,\qquad \delta(e)=1.
\]

Choose a transcendence basis of \(L/K(t,e)\), set its derivatives equal to zero, and extend over the remaining algebraic extension. In characteristic zero every algebraic extension is separable, and derivations extend uniquely over separable algebraic extensions: if \(\alpha\) has minimal polynomial \(P\), the forced and valid value is

\[
\delta(\alpha)=-\frac{\delta(P)(\alpha)}{P'(\alpha)}.
\]

This construction is compatible across finite algebraic subextensions and so works for an arbitrary algebraic extension.

Restricting \(\delta\) to \(A\) gives a \(k\)-derivation \(A\to L\), and the induced \(A\)-linear map \(\Omega_{A/k}\to L\) takes \(\omega\) to \(1\). Consequently \(\omega\neq0\). This proves nonzeroness in ordinary differentials without any hypothesis on \(\dim_K\Omega_{K/k}\).

### 3.3. Divisibility by every power of \(t\)

For each \(N\geq1\), write

\[
e=P_N(t)+t^Nh_N(t),\qquad
P_N(t)=\sum_{j=0}^{N-1}\frac{t^j}{j!},\qquad h_N\in k[[t]].
\]

The formal series identity \(e'=e\) gives

\[
e=P'_N+Nt^{N-1}h_N+t^Nh'_N.
\]

Applying the universal derivation to the finite ring identity \(e=P_N+t^Nh_N\), and using that the coefficients of \(P_N\) lie in \(k\), therefore gives

\[
\begin{aligned}
\omega
&=d e-e\,dt\\
&=P'_Ndt+Nt^{N-1}h_Ndt+t^Ndh_N
  -(P'_N+Nt^{N-1}h_N+t^Nh'_N)dt\\
&=t^N\bigl(dh_N-h'_Ndt\bigr).
\end{aligned}
\]

Hence \(\omega\in\bigcap_{N\geq1}t^N\Omega_{A/k}\).

Finally \(\bigcap_Nt^NA=0\): a nonzero formal power series has a monomial with a finite exponent of \(t=t_1\). Section 2.2 now proves that \(\Omega_{A/k}\) is not projective, and in particular not free. Section 2.1 proves that \(A/k\) is not formally smooth. This completes A for every \(n\geq1\).

## 4. Characteristic-\(p\) field facts, with proofs

The following details establish exactly the field-theoretic meaning of “separable” required in B.

### 4.1. Absolute and relative \(p\)-bases

In characteristic \(p\), a set \(S\subset F\) is \(p\)-independent if its monomials of finite support with exponents \(0,\ldots,p-1\) are linearly independent over \(F^p\). An absolute \(p\)-basis is a \(p\)-independent set that generates \(F\) over \(F^p\).

Such bases exist, and any \(p\)-independent subset extends to one. Indeed, apply Zorn's lemma. If a maximal \(p\)-independent set \(S\) did not generate \(F\), choose \(x\notin F^p(S)\). Since \(x^p\in F^p\), the minimal polynomial of \(x\) over \(F^p(S)\) has degree \(p\), so adjoining \(x\) preserves \(p\)-independence, a contradiction. The monomials span the field \(F^p(S)\), since any finite collection of generators gives a purely inseparable extension of exponent one.

More generally, if \(E\subset F\) contains \(F^p\), the same argument gives a relative \(p\)-basis \(T\) of \(F/E\). Every element has a unique finite \(E\)-linear expansion in the truncated monomials \(T^\alpha\).

The coordinate assignments \(\partial_s(s)=1\), \(\partial_s(s')=0\) for \(s'\neq s\), and \(\partial_s(E)=0\) define derivations: in the presentation by these generators, the relations are \(X_s^p-s^p\), whose derivatives are zero. Thus

\[
\Omega_{F/E}=\bigoplus_{s\in T}F\,ds.
\]

For arbitrary subfields \(k\subset F\), every \(k\)-derivation annihilates \(F^p\), and hence annihilates the compositum \(kF^p\). Taking a \(p\)-basis over \(kF^p\) proves

\[
\boxed{\ker(d_{F/k}:F\to\Omega_{F/k})=kF^p.}
\tag{4.1}
\]

For clarity, if all coordinate derivatives of a finite truncated-monomial expansion vanish, no monomial involving any basis element with positive exponent can occur: differentiating with respect to that element and using the independence of the resulting monomials gives zero for each such coefficient. This proves the asserted kernel equality, not merely one inclusion.

### 4.2. Finite algebraic extensions and differentials

For a finite algebraic extension \(E/F\),

\[
\Omega_{E/F}=0\quad\Longleftrightarrow\quad E/F\text{ is separable}.
\tag{4.2}
\]

If the extension is separable, the derivative of every minimal polynomial is nonzero at its root; differentiating that polynomial gives \(dx=0\) for every \(x\in E\).

Conversely, let \(S\subset E\) be the subfield of elements separable over \(F\). Then \(S/F\) is finite separable and \(E/S\) is finite purely inseparable. To see the latter assertion, remove the maximal common \(p\)-power from the exponents in a minimal polynomial: some \(p\)-power of every algebraic element is separable over \(F\). A finite generating set of \(E/F\) gives a common exponent \(q=p^e\) with \(E^q\subset S\).

Since \(\Omega_{S/F}=0\), transitivity gives \(\Omega_{E/F}\cong\Omega_{E/S}\). If this module were zero, (4.1) would give \(E=SE^p\), and iteration would give \(E=SE^{p^e}=S\). Thus a nontrivial purely inseparable remainder forces nonzero differentials, proving (4.2).

### 4.3. Separable and purely inseparable extensions are linearly disjoint

If \(E/F\) is algebraic separable and \(P/F\) is purely inseparable, the two are linearly disjoint over \(F\). Here is a proof sufficient for every use below. For a simple purely inseparable adjunction \(a^{p^e}\in F\) of degree \(p^e\), a smaller degree over \(E\) would put some \(a^{p^j}\), \(j<e\), in \(E\). That element would be both separable and purely inseparable over \(F\), hence would lie in \(F\), contradicting the original degree. Degrees therefore persist. Repeat this argument for a finite tower of purely inseparable adjunctions, noting that a separable algebraic extension remains separable after a field extension; the latter follows from the separability of the generating polynomials. Arbitrary purely inseparable extensions follow by restricting any proposed finite linear relation to a finite subextension.

In particular, an absolute \(p\)-basis of \(F\) remains an absolute \(p\)-basis in a separable algebraic extension \(E/F\). Independence follows by applying the preceding disjointness to \(E^p/F^p\) and \(F/F^p\). For spanning, \(E/E^pF\) is both purely inseparable of exponent one and separable, so \(E=E^pF\).

### 4.4. Equivalence of separability and preservation of a base \(p\)-basis

Let \(C\) be an absolute \(p\)-basis of \(k\). For any extension \(K/k\), the following are equivalent:

1. Every finitely generated intermediate extension \(E/k\) is separably generated.
2. \(C\) is \(p\)-independent in \(K\).
3. \(k\) and \(K^p\) are linearly disjoint over \(k^p\).

Equivalence of 2 and 3 follows by writing the \(k^p\)-basis of \(k\) as the truncated monomials \(C^\alpha\). The multiplication map \(k\otimes_{k^p}K^p\to K\) is injective exactly when these monomials remain independent over \(K^p\).

To prove \(1\Rightarrow2\), first observe that if \(T\) is algebraically independent over \(k\), then \(C\cup T\) is an absolute \(p\)-basis of \(k(T)\). Spanning is immediate, and independence follows by clearing rational denominators and using algebraic independence of \(T\) together with \(p\)-independence of \(C\). Section 4.3 preserves this basis through a finite separable algebraic extension. Thus \(C\) remains independent in every separably generated \(E/k\). Any failure of independence over \(K^p\) uses finitely many coefficients, whose \(p\)-th roots lie in a finitely generated intermediate field, a contradiction.

For \(2\Rightarrow1\), take a finitely generated intermediate field \(E/k\). Put \(d=\operatorname{trdeg}_kE\), choose any transcendence basis \(T\) of length \(d\), and set \(F=k(T)\). Let \(N=[E:F]\). Frobenius gives

\[
[E^p:F^p]=N,\qquad kF^p=k(T^p),\qquad [F:kF^p]=p^d.
\]

The assumed linear disjointness of \(k\) and \(E^p\) over \(k^p\) implies

\[
[kE^p:kF^p]=[E^p:F^p]=N.
\]

For a direct justification of this degree equality, tensor an \(F^p\)-basis of \(E^p\) with \(k\) over \(k^p\). The injective multiplication tensor products are domains. Localizing the \(k\otimes_{k^p}F^p\)-module at its nonzero elements gives a vector space of dimension \(N\) over \(kF^p\); the resulting finite-dimensional domain is the field \(kE^p\). Consequently

\[
[E:kE^p]
=\frac{[E:kF^p]}{[kE^p:kF^p]}
=\frac{Np^d}{N}=p^d.
\]

Choose a relative \(p\)-basis \(z_1,\ldots,z_d\) of \(E/kE^p\). Its differentials form an \(E\)-basis of \(\Omega_{E/k}\). We claim that the \(z_i\) are algebraically independent over \(k\). If not, choose a nonzero polynomial \(P\in k[X_1,\ldots,X_d]\) of minimum total degree vanishing at \(z\). Differentiating its relation and using independence of \(dz_i\) shows that every nonzero partial derivative of \(P\) would be a relation of smaller degree. Hence all partial derivatives of \(P\) are identically zero. Every monomial of \(P\) therefore has all exponents divisible by \(p\).

Expand its finitely many coefficients in the absolute \(p\)-basis of \(k\). This writes

\[
P(X)=\sum_\alpha C^\alpha Q_\alpha(X)^p
\]

with finitely many terms and \(\deg Q_\alpha<\deg P\) whenever \(Q_\alpha\neq0\). Evaluating at \(z\) and using independence of the \(C^\alpha\) over \(E^p\) gives \(Q_\alpha(z)=0\) for every \(\alpha\), contradicting minimality. The claim follows.

Thus \(E/k(z_1,\ldots,z_d)\) is finite algebraic. Its differential module is zero, since the \(dz_i\) already span \(\Omega_{E/k}\). By (4.2), it is separable. This proves separable generation and establishes the equivalence.

In particular, if \(K/k\) is separable, \(C\) extends to an absolute \(p\)-basis \(C\sqcup B\) of \(K\), and

\[
\boxed{\Omega_{K/k}=\bigoplus_{b\in B}K\,db.}
\tag{4.3}
\]

### 4.5. Formal smoothness of a field extension forces this separability

Suppose \(K/k\) is formally smooth. For any \(\mathbb F_p\)-derivation \(\delta:k\to K\), give \(K[\varepsilon]/(\varepsilon^2)\) the \(k\)-algebra structure

\[
a\longmapsto a+\delta(a)\varepsilon.
\]

Its reduction modulo \(\varepsilon\) is the ordinary \(k\)-algebra \(K\). A formal-smoothness lift of \(\operatorname{id}_K\) has the form

\[
x\longmapsto x+D(x)\varepsilon,
\]

where \(D:K\to K\) is an \(\mathbb F_p\)-derivation extending \(\delta\). Thus every such derivation on \(k\) must extend.

If an absolute \(p\)-basis \(C\) of \(k\) failed to remain \(p\)-independent in \(K\), some finite minimally dependent subset would contain \(c\) with

\[
c\in K^p(c_1,\ldots,c_m),\qquad
c,c_1,\ldots,c_m\in C.
\]

Here the earlier elements can be taken independent, and adjoining the dependent element to an exponent-one extension has degree one. Take the coordinate derivation of \(k\) satisfying \(\delta(c)=1\) and \(\delta(c')=0\) for every other \(c'\in C\). Any extension \(D\) to \(K\) annihilates \(K^p\) and the \(c_i\), so it must annihilate \(c\in K^p(c_1,\ldots,c_m)\), contrary to \(D(c)=1\).

Thus \(C\) remains independent, and Section 4.4 proves separability in exactly the definition required in B. This argument is an explicit unrestricted square-zero obstruction; it does not infer separability merely from projectivity of the field's differential module.

## 5. An explicit universal lift from an extending ring \(p\)-basis

We use the following algebraic construction. Let \(R\) be a reduced characteristic-\(p\) \(k\)-algebra. Suppose \(S\subset R\) has truncated monomials forming an \(R^p\)-module basis of \(R\), and suppose an absolute \(p\)-basis \(C\) of \(k\) is a subset of \(S\). These sets may be infinite, but every expansion is a finite sum.

Then \(R/k\) is formally smooth. To prove the full lifting property, let \(\phi:R\to D/J\) be any \(k\)-algebra homomorphism, with \(D\) any commutative unital \(k\)-algebra and \(J^2=0\).

There is a well-defined ring homomorphism

\[
F_J:D/J\longrightarrow D,\qquad
\bar x\longmapsto x^p.
\]

Indeed, another lift is \(x+j\), and \((x+j)^p=x^p+j^p=x^p\), since \(j^p=0\) for \(p\geq2\) and \(J^2=0\). Additivity and multiplicativity follow from Frobenius in characteristic \(p\).

Since \(R\) is reduced, define a ring homomorphism

\[
\theta:R^p\longrightarrow D,\qquad
\theta(a^p)=F_J(\phi(a)).
\]

The root \(a\) in \(R\) is unique. Reduction of \(\theta(a^p)\) modulo \(J\) is \(\phi(a^p)\). Moreover, for \(a\in k\), \(\theta(a^p)\) equals the prescribed image of \(a^p\) in \(D\), because the prescribed image of \(a\) is a lift of \(\phi(a)\).

Choose a lift \(\widetilde s\in D\) of \(\phi(s)\) for each \(s\in S\setminus C\), and for \(c\in C\) choose its prescribed \(k\)-algebra image. These choices satisfy

\[
\widetilde s^{\,p}=\theta(s^p).
\]

The assumed basis property gives the presentation

\[
R\cong R^p[X_s:s\in S]/(X_s^p-s^p:s\in S).
\tag{5.1}
\]

To verify it, reduce exponents modulo \(p\) in every polynomial; the reduced monomials are independent by assumption, so the displayed relations give the entire kernel. Therefore \(\theta\) and the chosen \(\widetilde s\) define a unital ring map \(\widetilde\phi:R\to D\) reducing to \(\phi\).

Finally, it is a \(k\)-algebra map. Every \(a\in k\) has a finite expression \(a=\sum_\alpha a_\alpha^p C^\alpha\), with \(a_\alpha\in k\); both its coefficient images and its \(C\)-images are the prescribed ones, so \(\widetilde\phi(a)\) is the prescribed image of \(a\).

This proves the lift for every target algebra \(D\), every square-zero ideal \(J\), and every map \(\phi\), with no topological restriction or finite-generation assumption on these objects. In particular, together with Section 4.5, it also proves the usual field equivalence: \(K/k\) is formally smooth if and only if it is separable in the stated sense.

## 6. B, sufficiency: finite absolute \(p\)-rank gives lifts and the stated free basis

Assume \(K/k\) is separable and \([K:K^p]<\infty\). Choose an absolute \(p\)-basis \(C\) of \(k\). Section 4.4 makes it \(p\)-independent in \(K\), and Section 4.1 extends it to an absolute \(p\)-basis of \(K\). Every such basis is finite because \([K:K^p]\) is finite. We may write it as

\[
C\sqcup B=\{c_1,\ldots,c_r,b_1,\ldots,b_s\}.
\]

Thus the existence of the asserted finite absolute \(p\)-basis of \(k\) is a consequence of the assumptions, not an extra assumption.

Let \(A=K[[t_1,\ldots,t_n]]\). Frobenius gives

\[
A^p=K^p[[t_1^p,\ldots,t_n^p]].
\]

The finite absolute \(p\)-basis of \(K\), together with the residue classes of exponents of each \(t_i\) modulo \(p\), gives a unique expansion

\[
A=
\bigoplus_{\substack{0\leq\gamma_i,\beta_j<p\\0\leq\alpha_\ell<p}}
A^p\,c^\gamma b^\beta t^\alpha.
\tag{6.1}
\]

For explicit spanning, expand every coefficient of a formal series in the finite \(K^p\)-basis \(c^\gamma b^\beta\), group variable exponents modulo \(p\), and take the unique \(p\)-th root of each resulting coefficient series. Only finitely many types \((\gamma,\beta,\alpha)\) occur. Uniqueness follows by comparing coefficients and using independence of the coefficient-field basis.

Thus \(C\sqcup B\sqcup\{t_1,\ldots,t_n\}\) is a ring \(p\)-basis of \(A\). Section 5 applies and proves its unrestricted discrete formal smoothness over \(k\).

For the ordinary differential module, every derivation in characteristic \(p\) kills \(A^p\), and a \(k\)-derivation also kills the \(c_i\). Differentiating the finite normal form (6.1) therefore shows that

\[
db_1,\ldots,db_s,dt_1,\ldots,dt_n
\]

generate \(\Omega_{A/k}\). They are independent because the presentation (5.1) permits coordinate \(k\)-derivations that take any one of the \(b_j,t_i\) to \(1\) and all the other displayed generators to \(0\), and annihilate \(A^p\) and the \(c_i\). The relations have zero derivative, and these derivations kill all of \(k\) by its finite \(p\)-basis expansion. Applying them to a proposed linear relation kills each coefficient separately. Consequently

\[
\boxed{\Omega_{A/k}\cong
\bigoplus_{j=1}^s A\,db_j\ \oplus\ \bigoplus_{i=1}^n A\,dt_i.}
\]

This computes ordinary, rather than continuous or completed, differentials.

## 7. B, necessity: infinite absolute \(p\)-rank obstructs projectivity in one variable

Assume \(A_n=K[[t_1,\ldots,t_n]]\) is formally smooth over \(k\). By Section 2.3, both \(K/k\) and \(A_1=K[[t]]/k\) are formally smooth. Section 4.5 proves that \(K/k\) is separable. Let

\[
C\sqcup B
\]

be an absolute \(p\)-basis of \(K\) extending an absolute \(p\)-basis \(C\) of \(k\). By Section 2.1,

\[
P=\Omega_{K[[t]]/k}
\]

would be projective. We show that \(C\sqcup B\) cannot be infinite. The two cases below are needed because nonprojectivity of the quotient \(\Omega_{K[[t]]/K}\) alone would not imply nonprojectivity of \(P\).

### 7.1. If the base \(p\)-basis \(C\) is infinite

Choose distinct \(c_1,c_2,\ldots\in C\), and put

\[
f(t)=\sum_{i=1}^{\infty}c_i t^{pi}\in K[[t]],\qquad L=K((t)).
\]

For every \(N\geq1\), write

\[
f=\sum_{i=1}^{N-1}c_it^{pi}+t^{pN}h_N.
\]

The finite polynomial sum has zero \(k\)-differential, because \(c_i\in k\) and \(d(t^{pi})=0\). Hence

\[
d_{A_1/k}f=t^{pN}d_{A_1/k}h_N,
\]

so \(df\in\bigcap_{m\geq1}t^mP\).

It remains essential to prove \(df\neq0\). We do this by showing

\[
f\notin KL^p.
\tag{7.1}
\]

Every element of the compositum \(KL^p\) is a finite sum

\[
\sum_{j=1}^q a_jg_j^p,\qquad a_j\in K,\quad g_j\in L.
\tag{7.2}
\]

Indeed, the finite sums form a subring. If \(x\) is a nonzero such sum, then \(x^p\in L^p\), so \(x^{-1}=x^{p-1}/x^p\) lies in the same subring. It is therefore already the compositum field.

Each \(g_j^p\) is a Laurent series in \(t^p\) whose coefficients lie in \(K^p\). Consequently every coefficient of (7.2) lies in the single finite-dimensional \(K^p\)-vector space \(\sum_{j=1}^qK^pa_j\). But the coefficients \(c_i\) of \(f\) are linearly independent over \(K^p\), since \(C\) remains \(p\)-independent in \(K\). They cannot all lie in such a finite-dimensional space. This proves (7.1).

By the kernel formula (4.1), \(d_{L/K}f\neq0\). The natural \(k\)-derivation \(A_1\to\Omega_{L/K}\) sends \(d_{A_1/k}f\) to this nonzero element, so \(df\neq0\) already in \(P\). Section 2.2 contradicts projectivity.

### 7.2. If the relative \(p\)-basis \(B\) is infinite

This case addresses infinite \(\dim_K\Omega_{K/k}\), without quotienting away the coefficient differentials. Suppose for contradiction that \(P\) is projective. Fix a split injection

\[
\iota:P\hookrightarrow F=\bigoplus_{\lambda\in\Lambda}A_1.
\]

First observe the exact identification

\[
P/tP\cong\Omega_{K/k}\oplus K\,dt.
\tag{7.3}
\]

For a direct verification, any series \(a=a_0+a_1t+t^2h\) has

\[
da\equiv da_0+a_1dt\pmod{tP}.
\]

Conversely, the map

\[
a\longmapsto(d_{K/k}a_0,a_1)
\]

is a \(k\)-derivation into \(\Omega_{K/k}\oplus K\), regarded as an \(A_1\)-module through evaluation at \(t=0\). The product rule follows from the constant and linear coefficients of a product. It inverts the map given by coefficient differentials and \(dt\), proving (7.3).

Because \(\iota\) is split, its reduction modulo \(t\) is injective. Equations (4.3) and (7.3) show that the vectors

\[
v_b=\iota(db)\in F,\qquad b\in B,
\]

have linearly independent reductions in \(F/tF=\bigoplus_\lambda K\).

Choose inductively \(b_i\in B\) and distinct coordinates \(\lambda_i\in\Lambda\) as follows. The union of the actual supports of \(v_{b_1},\ldots,v_{b_{i-1}}\) is finite. Infinitely many linearly independent reductions cannot all lie in the finite-dimensional coordinate space supported on that union. Hence choose \(b_i\) whose reduction has a nonzero coordinate \(\lambda_i\) outside the union. Then

\[
(v_{b_h})_{\lambda_i}=0\quad(h<i),\qquad
u_i:=(v_{b_i})_{\lambda_i}\in A_1^\times.
\tag{7.4}
\]

The coordinates \(\lambda_i\) are distinct because each newly chosen coordinate belongs to the current vector's support and is excluded at subsequent steps.

Now form the single series

\[
g(t)=\sum_{i=1}^{\infty}b_i t^{pi}\in A_1.
\]

For each fixed \(i\), its finite truncation gives

\[
dg=\sum_{h=1}^{i}t^{ph}db_h+t^{p(i+1)}dq_i
\]

for some \(q_i\in A_1\); again the powers of \(t\) have zero derivative. Apply \(\iota\) and take the \(\lambda_i\)-coordinate. By (7.4),

\[
\bigl(\iota(dg)\bigr)_{\lambda_i}
=t^{pi}u_i+t^{p(i+1)}a_i
=t^{pi}(u_i+t^pa_i)
\neq0
\]

for some \(a_i\in A_1\), since \(u_i\) is a unit. Thus the single element \(\iota(dg)\in F\) has a nonzero coordinate at every \(\lambda_i\). This contradicts the finite support of every element of a direct-sum free module.

Therefore \(P\) is not projective when \(B\) is infinite. This argument does not assume a finite rank for \(P\), and does not invoke the invalid implication “a quotient of a projective module is projective.”

### 7.3. Completion of necessity and the multivariable case

If \([K:K^p]\) were infinite, its absolute \(p\)-basis \(C\sqcup B\) would be infinite, so at least one of the two preceding cases would apply. Both contradict projectivity of \(\Omega_{A_1/k}\), which follows from formal smoothness. Therefore \([K:K^p]<\infty\).

Together with separability already proved, this gives both necessary conditions. The reduction from \(n\) variables to one variable was an explicit algebra retract, so it is valid for all \(n\geq1\) under the precise unrestricted lifting definition. Section 6 supplied sufficiency and the displayed differential basis directly in \(n\) variables. This completes B.

## 8. Universal-step and edge-case audit

| Issue | Where resolved | Result |
|---|---|---|
| Ordinary versus continuous differentials | Sections 2, 3, 5–7 | Every differential is universal for all algebraic derivations; series identities are used only as ring identities. |
| Arbitrary square-zero targets | Sections 2.1 and 5 | No topology, finite generation, completeness, or nilpotence beyond \(J^2=0\) is imposed on the target. |
| Formal smoothness versus projective differentials | Sections 2.1 and 5 | Projectivity is used only as a necessary condition; sufficiency is established by an explicit lift. |
| Infinite \(\Omega_{K/k}\) in characteristic zero | Section 3.2 | The exponential derivation is chosen over \(K\), so all of \(K\), of any size, is annihilated. |
| Infinite relative \(p\)-rank | Section 7.2 | The support-diagonal argument contradicts finite support in an arbitrary-rank free module. |
| Infinite base \(p\)-rank | Section 7.1 | A nonzero differential is divisible by every \(t^N\). |
| Absolute, not merely relative, finiteness in B | Sections 7.1–7.3 | Both sources of infinite \(p\)-rank are separately obstructed. |
| Inseparable \(K/k\) | Sections 2.3 and 4.5 | An explicit twisted dual-number lifting obstruction applies to the field retract. |
| Arbitrary extension meaning of separability | Section 4.4 | Equivalence is proved with “every finitely generated intermediate extension is separably generated.” |
| Finite absolute \(p\)-basis of \(k\) | Section 6 | It follows from preservation of \(p\)-independence and finite \(p\)-rank of \(K\). |
| Perfect coefficient fields | Sections 5–6 | Empty coefficient \(p\)-bases are allowed; the differential basis is \(dt_1,\ldots,dt_n\). |
| Characteristic \(2\) | Sections 5 and 7 | \(J^p=0\) follows from \(J^2=0\), and all chosen exponents are multiples of \(p\). |
| Multiple variables | Sections 3, 6, and 7.3 | A is proved directly; B has direct multivariable sufficiency and retract-based necessity. |
| Infinite projective rank | Sections 2.2 and 7.2 | Only a split embedding into a direct-sum free module is needed. |
| Nonzero infinitely divisible elements | Sections 3.2 and 7.1 | Nonzeroness is established by genuine field derivations or the proved differential kernel formula. |
| No hidden use of summing module elements | Sections 3.3 and 7 | Only finite truncation identities are differentiated; no infinite sum is asserted to exist in \(\Omega\). |

## 9. Approaches considered and rejected during reconstruction

The characteristic-zero proof was reconstructed directly through the exponential differential; no previous target proof was consulted.

For B, an initially tempting reduction was to prove \(\Omega_{K[[t]]/K}\) nonprojective and conclude that \(\Omega_{K[[t]]/k}\) is nonprojective. That inference is invalid in general: the former is a quotient of the latter, and a quotient of a projective module need not be projective. It was not used. The two-part argument in Section 7 was developed to retain all coefficient differentials and cover every separable base extension.

A second tempting shortcut was to claim that the classes of infinitely many coefficient differentials can automatically be completed to a basis of a hypothetical free \(\Omega\). That completion is not justified for an arbitrary infinite family over a local ring. Section 7.2 instead chooses coordinates inductively inside a free module containing \(\Omega\) as a direct summand, using only residue-field independence and finite support.

A third possible shortcut was to infer formal smoothness merely from the computed free differential module in the finite-\(p\)-rank case. Projective differentials alone do not supply the required general sufficiency statement. Section 5 instead constructs a lift in every requested square-zero problem.

## 10. Final check outcomes and limits

1. **A:** independently reproved exactly as stated. The ordinary differential module has the explicit nonzero element \(d\exp(t_1)-\exp(t_1)dt_1\) in every \(t_1^N\Omega\). It is therefore not projective and the discrete algebra is not formally smooth.
2. **B:** independently reproved exactly as stated. Necessity includes arbitrary separable field extensions and both sources of infinite absolute \(p\)-rank. Sufficiency gives the explicit universal Frobenius lift and the required free basis of ordinary differentials.
3. **Sources:** none consulted before this record was preserved. No source citation is fabricated. The present record is a self-contained mathematical reconstruction, not a literature audit.
4. **Review limits:** same-model independent reproof only; no human reviewed the proof; no formal verification was performed. Any subsequent comparison with a manuscript or older proof must be logged as post-preservation exposure and must not be retroactively described as blind reconstruction.


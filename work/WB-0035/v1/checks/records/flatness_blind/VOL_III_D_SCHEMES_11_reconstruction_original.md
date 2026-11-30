# Paper XI: first preserved statement-only reconstruction

## Identity, scope, and access declaration

This is a fresh **same-model reconstruction by GPT-6 Astra (OpenAI), ChatGPT Pro mode, dated 29 November 2026**. The runtime does not expose an effort setting. This is model-generated mathematical reasoning, not a human verification, an independent-model verification, or a formal verification.

The only mathematical input opened before preservation of this document was:

`checks/records/VOL_III_D_SCHEMES_11_statement_packet.md`

No paper, source proof, literature, other reconstruction, central record, or source file was inspected. Administrative messages about a checkpoint and file-write timing supplied no mathematics. The arguments below were reconstructed from the statement packet and retained mathematical knowledge. Basic tensor-product and module facts used in the reconstruction are either justified in place or recorded in the auxiliary lemmas below. This document is the original reconstruction; subsequent internal audit findings belong in a separate record. Its accompanying receipt records the SHA-256 digest and preservation time.

Throughout, rings and algebra homomorphisms are unital, modules are unital, and all gradings in Theorems A and B are direct-sum, nonnegative gradings. A tensor product without a displayed subscript in those two theorems is over K.

## 1. Preliminary graded facts

For a connected graded K-algebra D, the inclusion K=D_0 into D has the K-linear retraction that takes the degree-zero component. The latter is also an algebra homomorphism because the grading is nonnegative. Thus

\[
D=K\oplus D_+
\]

as K-modules. For two such algebras,

\[
(A\otimes_K C)_n=\bigoplus_{i+j=n}A_i\otimes_K C_j.
\tag{1}
\]

The displayed sum has only n+1 terms, although its individual modules need not be finitely generated. In particular, for n>0 it contains A_n=A_n\otimes C_0 and C_n=A_0\otimes C_n as distinct direct summands. In degree zero all three relevant modules are K.

Since phi and u are graded K-linear maps and phi u is the identity, their degree-zero maps are the identity of K. Consequently u(1)=1. If v is injective, the composite

\[
A\longrightarrow A\otimes C\xrightarrow{v}B,\qquad
a\longmapsto a\otimes1\longmapsto\psi(a),
\]

is injective: the first arrow is split by the augmentation of C.

We will also use two elementary facts about graded objects.

* If a homogeneous ideal I in a nonnegatively graded ring has I_0=0 and I=I^2, then I=0. Indeed, assuming I_i=0 for i<n, every homogeneous degree-n element of I^2 is a sum of products of elements of I_i and I_j with positive i,j and i+j=n; every such product is zero. Induction begins with I_0=0.
* An endomorphism N of a graded tensor module that lowers the C-degree strictly is locally nilpotent. Every element has only finitely many nonzero graded components, so on that element the series \(\sum_{r\ge0}(-N)^r\) is finite and provides an inverse to 1+N. This statement does not require finite-dimensional or finitely generated graded pieces.

## 2. Theorem A

Assume the hypotheses of Theorem A, including the isomorphism

\[
v:A\otimes_K C\overset\sim\longrightarrow B.
\]

It is an isomorphism of graded A-modules, with A acting on the first tensor factor. The preliminary argument already proves that psi is injective.

### A.1. Flatness over A

If C is K-flat, then A\otimes_K C is A-flat. Explicitly, for every A-module X there is a natural isomorphism

\[
X\otimes_A(A\otimes_K C)\simeq X\otimes_K C,
\]

and the expression on the right preserves exact sequences of A-modules because such sequences are also exact sequences of K-modules. The isomorphism v gives A-flatness of B.

Conversely, use the augmentation A\to K. Base change of an A-flat module is K-flat, and

\[
K\otimes_A B\simeq K\otimes_A(A\otimes_K C)\simeq C
\]

as K-modules. Therefore C is K-flat. This use of the augmentation of A is independent of the composite phi psi; it imposes no augmentation compatibility on that composite.

### A.2. Flatness over K

If A and C are K-flat, then their tensor product is K-flat: its tensor functor is the composite of the two exact tensor functors. Hence B is K-flat.

Conversely, A and C are each K-module direct summands of A\otimes C, using the degree-zero retraction on the opposite factor. Through v, each is therefore a K-module direct summand of B. A direct summand of a flat module is flat, since tensoring an injection with that summand is a direct summand of tensoring it with the whole module. Thus K-flatness of B implies K-flatness of both A and C.

### A.3. Flatness of C over B

The map phi is surjective because it has a section. Write I=ker(phi), so C=B/I as a B-module. If C is B-flat, tensoring

\[
0\longrightarrow I\longrightarrow B\longrightarrow C\longrightarrow0
\]

with C preserves injectivity at its left. The map

\[
I\otimes_B C\longrightarrow B\otimes_B C=C
\]

is zero, since every element of I acts as zero on C. It must therefore have zero source. Since I\otimes_B C=I/I^2, we obtain I=I^2. The kernel I is homogeneous and I_0=0, so the preliminary degree induction gives I=0. Thus phi is an isomorphism and u is its inverse as a K-linear map.

Put theta=phi psi. For a homogeneous a\in A_n with n>0,

\[
v(a\otimes1)=\psi(a)
=u(\theta(a))=v(1\otimes\theta(a)).
\]

Injectivity of v implies

\[
a\otimes1=1\otimes\theta(a).
\]

The two sides lie in the distinct summands A_n\otimes C_0 and A_0\otimes C_n of (1). Projection to A_n\otimes C_0 gives a=0. Consequently A_+=0 and A=K.

Conversely, if A=K, the map v is precisely u after identifying K\otimes C with C. Thus u is an isomorphism, and phi u=1 implies phi=u^{-1}. The module C is then isomorphic to B as a B-module and is free of rank one, hence flat.

This argument explains why no condition on phi psi(A_+) is needed for A.3. The graded purity argument first forces phi itself to be an isomorphism, after which the two tensor summands force A_+=0.

### A.4. Properties of all homogeneous components

For each n, v identifies B_n with the right side of (1).

If every A_i and C_j is flat, every tensor factor A_i\otimes C_j is flat, and a finite direct sum of flat modules is flat. If every A_i and C_j is projective, their tensor products are projective: if P is a direct summand of K^{(S)} and Q is a direct summand of K^{(T)}, then P\otimes Q is a direct summand of the free module

\[
K^{(S)}\otimes K^{(T)}\simeq K^{(S\times T)}.
\]

Finite direct sums preserve projectivity. If both factors are finite projective, choose finite S,T; tensor products and finite direct sums are then finite projective. These arguments prove each forward implication.

For the converse, when n>0, A_n and C_n are direct summands of B_n by (1). Flatness, projectivity, and finite projectivity each pass to direct summands. For finite projectivity, finite generation of a summand follows by projecting a finite generating set. At n=0 the assertion is automatic because A_0=B_0=C_0=K, a free module of rank one. This proves all three equivalences.

### A.5. The dual-number example

Let K=F_2 and D=K[e]/(e^2), with deg(e)=1. Set A=B=D and C=K, take psi=1_D, phi the augmentation, and u the constants. These are graded algebra maps where appropriate; u is a graded K-linear section. The map

\[
A\otimes_K K\longrightarrow B
\]

is the canonical identity isomorphism. Every homogeneous piece is finite free: ranks are 1 in degrees zero and one for A and B, 1 only in degree zero for C, and 0 otherwise.

Nevertheless C is not B-flat. The injection (e)\hookrightarrow B becomes, after tensoring with B/(e)=K, the zero map

\[
(e)\otimes_B K=(e)/(e)^2\simeq K\longrightarrow K.
\]

Its source is nonzero. Thus it fails to preserve injectivity. This also agrees with A.3 because A_+\ne0.

## 3. Theorem B

Now retain the section but do not initially assume v is an isomorphism. Assume theta(A_+)=0, where theta=phi psi, and put

\[
I=\ker(\phi),\qquad J=\psi(A_+)B.
\]

Augmentation compatibility gives J\subseteq I.

### B.1. Kernel generation and surjectivity

Suppose v is surjective. Decompose A=K\oplus A_+. Every b\in B can then be written

\[
b=u(c)+j,\qquad c\in C,\quad j\in J.
\]

Applying phi gives phi(b)=c because phi u=1 and phi(J)=0. If b\in I, then c=0 and b\in J. Hence I=J.

Conversely, suppose I=J. We show by induction on n that every b\in B_n belongs to im(v). The case n=0 follows from u_0=1_K. For n>0,

\[
b-u(\phi(b))\in I_n=J_n.
\]

Every element of J_n is a finite sum of terms psi(a)b' with a homogeneous of degree i>0 and b' homogeneous of degree n-i. This follows by decomposing a finite expression in the ideal into homogeneous components. By induction each b' is in im(v). The image of v is an A-submodule, so psi(a)b' also lies in im(v). The element u(phi(b)) is v(1\otimes phi(b)). Thus b lies in im(v), completing the induction. No finite generation is used.

### B.2. Independence of the section

Suppose u gives an isomorphism v, and let u' be another graded K-linear section. Set d=u'-u. Then phi d=0, so d(C)\subseteq I. Part B.1 gives I=J, and A-linearity and surjectivity of v give

\[
v(A_+\otimes C)=J.
\tag{2}
\]

Indeed, one inclusion is immediate. Conversely, write b=v(x); then psi(a)b=v(ax), and if a\in A_+, the first tensor factor of ax lies in A_+.

Let v' be the map associated to u'. Under v define

\[
F=v^{-1}v'=1+N.
\]

The map N is A-linear and graded. By (2), for c\in C_n,

\[
N(1\otimes c)=v^{-1}(d(c))
\in\bigoplus_{i=1}^{n} A_i\otimes C_{n-i}.
\tag{3}
\]

Thus N lowers C-degree strictly. If

\[
E_r=A\otimes\bigoplus_{j\le r}C_j,
\]

then N(E_r)\subseteq E_{r-1}, with E_{-1}=0. Consequently

\[
F^{-1}=\sum_{q\ge0}(-N)^q
\]

is a well-defined graded A-linear map: each element requires only finitely many terms. The geometric-series identity holds on each element. Hence F and then v' are isomorphisms. Infinite ranks create no obstruction because it is degree, rather than module rank, that bounds the required number of terms.

### B.3. Fibrewise Hilbert inequality and equality

Assume all the stated pieces are finite projective over K, and v is surjective. Let

\[
E_n=\bigoplus_{i+j=n}A_i\otimes_K C_j.
\]

It is finite projective. The map v_n:E_n\twoheadrightarrow B_n splits because B_n is projective, so

\[
E_n\simeq B_n\oplus L_n,
\tag{4}
\]

where L_n=ker(v_n) is finite projective. After tensoring with a residue field kappa(x), (4) remains a direct sum. Moreover,

\[
\dim_{\kappa(x)}(E_n\otimes_K\kappa(x))
=\sum_{i+j=n}
\dim(A_i\otimes_K\kappa(x))\,
\dim(C_j\otimes_K\kappa(x)).
\]

This proves the coefficientwise inequality

\[
P_{B,x}(T)\le P_{A,x}(T)P_{C,x}(T).
\]

If v is an isomorphism, equality is immediate. Conversely, equality at every x means L_n\otimes_K kappa(x)=0 for every n and x. A finite K-module with all residue fibres zero is zero: after localization at any maximal ideal, Nakayama's lemma makes that localization zero, and a nonzero module has a nonzero localization at some maximal ideal. Therefore L_n=0 for every n and v is an isomorphism.

If K is local, equality at its closed point already gives L_n/\mathfrak m L_n=0. Nakayama applies directly to the finite K-module L_n and gives L_n=0. This is done one degree at a time; there is no claim that the entire graded module is finitely generated.

If K is the zero ring, every unital K-algebra here is zero, so the conclusions hold trivially even though Spec(K) is empty. No reducedness, connectedness, or Noetherian hypothesis on a nonzero K was used.

## 4. Full checks of the four failures in Theorem B

### B(a). Surjectivity without the kernel equality

Take K=F_2 and A=B=C=D=K[e]/(e^2), with psi, phi, and u all identities. They are graded, and u is a section. The map v:D\otimes_K D\to D is multiplication and is surjective, since v(1\otimes b)=b. But

\[
\ker(\phi)=0,
\qquad
\psi(A_+)B=(e)\ne0.
\]

The omitted condition fails precisely because phi psi(e)=e\ne0. Thus this example has the claimed surjectivity and failed kernel identity.

### B(b). Different algebra sections give different answers

Let A=K[X], B=K[x,t], and C=K[T], with all displayed polynomial generators of degree one. Define psi(X)=x and phi(x)=phi(t)=T. Define u(T)=t and u'(T)=x. Both u and u' extend to graded K-algebra maps and satisfy phi u=phi u'=1_C.

Identify A\otimes_K C with K[X,T]. For u, the map v sends X to x and T to t, and is the standard polynomial-ring isomorphism. For u', the map v' sends both X and T to x. Its kernel contains the nonzero polynomial X-T and its image is K[x], which does not contain t. Hence v' is neither injective nor surjective.

The omitted condition fails because phi psi(X)=T\ne0. The homogeneous pieces are finite free: A_n and C_n have rank 1, while B_n has basis x^i t^{n-i}, 0\le i\le n, of rank n+1. The argument works in every characteristic, including characteristic two, since X-T is still a nonzero polynomial in two independent variables.

### B(c). A section does not imply the Hilbert bound

Let A=C=K=F_2, concentrated in degree zero, and let B=K[e]/(e^2). The maps psi and u are constants, and phi is the augmentation. These satisfy the section and compatibility conditions, since A_+=0. The map v has image the constant subspace of B and is not surjective. At the unique point of Spec(K),

\[
P_A=P_C=1,\qquad P_B=1+T.
\]

The coefficient of T would require 1\le0 in the asserted bound, which is false. All pieces are nevertheless finite free.

### B(d). Hilbert equality without surjectivity

Let A=B=K[e]/(e^2), C=K, and K=F_2. The map psi sends e to zero and is the identity on K; phi is the augmentation; u is constants. These are graded maps, u is a section, and phi psi(A_+)=0.

Under A\otimes_K C\simeq A, the map v is psi. It has image K and nonzero kernel (e), so it is not an isomorphism and is not surjective. Yet

\[
P_A=1+T=P_B,
\qquad P_C=1,
\]

so Hilbert equality holds at every point of Spec(K), which here has one point. Every piece is finite free. This checks both that augmentation compatibility is retained and that the missing surjectivity condition is material.

## 5. Auxiliary algebra for Theorem C

The next lemmas provide the algebra needed to handle the target-adic topology. No completion or topological identification is introduced.

### Lemma 5.1. Artin–Rees in the form needed here

Let R be Noetherian, q an ideal, E a finite R-module, and L\subseteq E. There exists c\ge0 such that, for r\ge c,

\[
q^rE\cap L=q^{r-c}(q^cE\cap L)
\subseteq q^{r-c}L.
\tag{5}
\]

To reconstruct the proof, the Rees algebra

\[
\mathcal R=\bigoplus_{r\ge0}q^r t^r
\]

is a finite-type R-algebra, because q is finitely generated, and is therefore Noetherian by the Hilbert basis theorem. The Rees module \(\mathcal E=\bigoplus q^rE t^r\) is finite over it, generated by finitely many generators of E in degree zero. Its graded submodule

\[
\mathcal L=\bigoplus_{r\ge0}(q^rE\cap L)t^r
\]

is finite. Choose homogeneous generators in degrees at most c. For r\ge c its degree-r part is a sum of q^{r-d} times degree-d parts with d\le c. Since

\[
q^{c-d}(q^dE\cap L)\subseteq q^cE\cap L,
\]

these sums are contained in the right side of (5). The reverse inclusion is immediate. This proves the formula.

### Lemma 5.2. Separation of finite modules over a Noetherian local ring

If (R,q) is Noetherian local and E is finite, then

\[
\bigcap_{r\ge0}q^rE=0.
\tag{6}
\]

Let L be this intersection. It is finite because E is Noetherian. Applying (5) to L\subseteq E and taking r=c+1 gives L=qL. Nakayama gives L=0. In this use, Nakayama follows directly from the determinant argument: write a finite generating column for L as a matrix with entries in q times itself; the determinant of one minus that matrix annihilates L and is a unit because its residue is 1.

### Lemma 5.3. Ideal criterion for flatness over a Noetherian ring

For a Noetherian ring R, an R-module N is flat if and only if the natural multiplication map

\[
I\otimes_R N\longrightarrow N
\tag{7}
\]

is injective for every ideal I\subseteq R. The forward direction is the definition applied to I\hookrightarrow R.

For the converse, first prove that tensoring every submodule L\subseteq R^d with N preserves its injection, by induction on d. For d=1 this is (7). For larger d, project L to the first coordinate, obtaining an ideal I, with kernel L'\subseteq R^{d-1}. If z\in L\otimes N maps to zero in R^d\otimes N, its image in I\otimes N is zero by (7). Right exactness therefore lifts z from L'\otimes N. The induction hypothesis makes that lift zero. The ring is Noetherian, so all submodules appearing in this finite-rank argument are finite, although no finiteness is imposed on N.

For L in an arbitrary free module, every candidate kernel element uses finitely many elements of L, each with finite support. Put their supports inside one finite free direct summand and apply the finite-rank conclusion to the intersection with that summand. Thus tensoring preserves injections of all submodules of free modules.

Finally, for an arbitrary injection U\hookrightarrow V, choose a free surjection F\twoheadrightarrow V, let L be its kernel and E the inverse image of U. Lift an element of ker(U\otimes N\to V\otimes N) to E\otimes N. Its image in F\otimes N comes from L\otimes N by right exactness. Subtract that lift. The resulting element has zero image in F\otimes N and is zero because E\otimes N\to F\otimes N is injective. The original element in U\otimes N is therefore zero. This proves flatness.

### Lemma 5.4. A flat module over a local ring with nilpotent maximal ideal has any lifted residue basis as a basis

Let (R,a) be local with a^h=0, let k=R/a, and let N be R-flat, with no finite-generation hypothesis. Choose a k-basis of N/aN and arbitrary lifts of those basis elements in N. Let F be the free R-module on that index set and f:F\to N the map given by the lifts.

For every i, flatness identifies

\[
a^iN/a^{i+1}N
\simeq (a^i/a^{i+1})\otimes_R N
\simeq (a^i/a^{i+1})\otimes_k(N/aN).
\tag{8}
\]

The first identification follows by tensoring the inclusions of a^{i+1} and a^i in R and their short exact quotient sequence with N. The same identification holds for F. Because f modulo a is an isomorphism, (8) shows that f induces an isomorphism on every associated graded piece. The filtrations have only h nonzero steps. Downward induction using their short exact sequences therefore gives that f is an isomorphism. In particular, the chosen lifts form a free basis. No finite form of Nakayama is being applied to an infinite module.

### Lemma 5.5. Free quotients between prescribed adic neighborhoods

Let (R,a) be local with a^h=0, let (S,t) be a Noetherian local R-algebra, and let N be a finite S-module that is flat over R. For every r\ge1, there exists an R-submodule G and an integer s\ge r with

\[
t^sN\subseteq G\subseteq t^rN,
\qquad N/G\text{ free over }R.
\tag{9}
\]

In particular, the projection N\to N/G is continuous when N has its t-adic topology and N/G is discrete.

Apply Artin–Rees to the finite S-submodule aN of N. Choose c\ge0 such that

\[
t^jN\cap aN\subseteq a\,t^{j-c}N\qquad(j\ge c).
\tag{10}
\]

Here t^{j-c}(aN)=a(t^{j-c}N) because the scalar actions commute. Set r_h=r and r_i=r_{i+1}+c for i=h-1,\ldots,0. Let

\[
V_i=(t^{r_i}N+aN)/aN\subseteq N/aN.
\]

These form a finite increasing flag V_0\subseteq V_1\subseteq\cdots\subseteq V_h. Choose a k-basis of N/aN adapted to this entire finite flag. For a basis vector in V_h, choose its lift in t^{r_i}N for the smallest index i whose V_i contains that vector. Then the lifts of the basis vectors spanning each V_i all lie in t^{r_i}N. Lift the remaining basis vectors arbitrarily. Lemma 5.4 shows that all these lifts together form a free R-basis of N.

Let G be the span of the lifted basis vectors belonging to V_h, and let pi:N\to F=N/G be the projection. The module F is free and G\subseteq t^rN. If z\in t^{r_i}N for i<h, choose an R-linear combination g of the lifted basis vectors for V_i that has the same residue as z modulo aN. Then

\[
g\in G\cap t^{r_i}N,
\quad
z-g\in t^{r_i}N\cap aN\subseteq a\,t^{r_{i+1}}N.
\]

It follows that

\[
\pi(t^{r_i}N)\subseteq a\,\pi(t^{r_{i+1}}N).
\]

Iterating h times gives pi(t^{r_0}N)\subseteq a^hF=0. Thus t^{r_0}N\subseteq G, proving (9) with s=r_0. The construction uses a basis adapted to only finitely many filtration levels; it does not assume that an arbitrary infinite filtration admits a simultaneously adapted basis.

## 6. Theorem C: flatness implies formal projectivity

Let (A,m)\to(B,n) be local with A and B Noetherian, and let M be finite over B. Suppose M is flat over A.

Take an arbitrary open ideal J of A, a surjection p:P\twoheadrightarrow Q of discrete A/J-modules, and a continuous A-linear map f:M\to Q. If J=A, all these target modules are zero and the assertion is immediate. Otherwise put

\[
R=A/J,\qquad a=m/J,\qquad
S=B/JB,\qquad t=n/JB,\qquad N=M/JM.
\]

The ideal J contains m^q for some q, so a is nilpotent. Localness gives JB\subseteq n; thus S is a Noetherian local ring. The module N is finite over S and flat over R by base change. Give N its quotient n-adic topology, equivalently the t-adic topology.

Since J annihilates Q, f factors as an R-linear map \(\bar f:N\to Q\). Continuity supplies an r\ge1 with f(n^rM)=0, so \(\bar f(t^rN)=0\). Apply Lemma 5.5 to find G with t^sN\subseteq G\subseteq t^rN and F=N/G free over R. The map \(\bar f\) annihilates G and therefore factors as

\[
N\overset\pi\longrightarrow F\overset f_F\longrightarrow Q.
\]

Because F is free, choose an R-linear lift \(\ell:F\to P\) of f_F along p. Regard F as discrete; then pi is continuous because it kills t^sN, and every map from the discrete module F to the discrete module P is continuous. The composite

\[
M\longrightarrow N\overset\pi\longrightarrow F
\overset\ell\longrightarrow P
\]

is the required A-linear lift of f. It kills n^sM and is continuous. This verifies the definition for every open J and every indicated surjection, including targets and free intermediate modules of arbitrary cardinality.

## 7. Theorem C: formal projectivity implies flatness

Assume the formal lifting property in the statement.

### Step 1. Every Artinian base reduction is flat

Fix s\ge1 and set

\[
R=A/m^s,\quad S=B/m^sB,\quad
t=n/m^sB,\quad N=M/m^sM.
\]

The ring S is Noetherian local, and N is finite over S. For every r\ge1, put Q_r=N/t^rN. Choose a free R-module F_r and a surjection F_r\twoheadrightarrow Q_r. The natural map M\to Q_r is continuous because it kills n^rM, and Q_r is a discrete R-module. The assumed property gives an A-linear lift M\to F_r. It factors through N because F_r is killed by m^s. Consequently the natural quotient map q_r:N\to Q_r factors algebraically as

\[
N\longrightarrow F_r\longrightarrow Q_r.
\tag{11}
\]

Let H\subseteq R be any ideal, and let

\[
z\in\ker(H\otimes_RN\longrightarrow N).
\]

The image of z in H\otimes_R F_r is zero: its product in F_r is zero by naturality, and H\otimes_R F_r\to F_r is injective because F_r is free. Equation (11) then shows that z has zero image in H\otimes_R Q_r. Right exactness of tensor products gives

\[
z\in\operatorname{im}(H\otimes_Rt^rN\to H\otimes_RN)
=t^r(H\otimes_RN).
\]

The equality follows from the S-action on the second tensor factor. Since R is Noetherian, H is finite over R; hence H\otimes_RN is a finite S-module. Separation (6) therefore forces z=0. The ideal criterion proves that N is R-flat. We have proved

\[
M/m^sM\text{ is flat over }A/m^s\quad\text{for every }s\ge1.
\tag{12}
\]

### Step 2. Flat reductions force flatness of M in the present finite target setting

Let I be any ideal of A and put E=I\otimes_A M. It is finite over B, since I is finite over the Noetherian ring A. Let z\in E have zero image in M.

For every s, write

\[
I_s=(I+m^s)/m^s\simeq I/(I\cap m^s),
\qquad N_s=M/m^sM.
\]

By (12), the map I_s\otimes_{A/m^s}N_s\to N_s is injective. Thus z maps to zero in this tensor product. There is a natural identification

\[
I_s\otimes_{A/m^s}N_s
\simeq (I/(I\cap m^s))\otimes_A M,
\]

because I_s is annihilated by m^s. Tensoring the quotient map I\to I/(I\cap m^s) shows that

\[
z\in\operatorname{im}((I\cap m^s)\otimes_A M\longrightarrow E).
\tag{13}
\]

Artin–Rees applied over A to I\subseteq A gives c with

\[
I\cap m^s\subseteq m^{s-c}I\qquad(s\ge c).
\]

Together with (13), this gives

\[
z\in m^{s-c}E\subseteq n^{s-c}E
\qquad(s\ge c).
\]

The second inclusion uses that the homomorphism is local. Since E is finite over the Noetherian local ring B, (6) gives z=0. Thus I\otimes_A M\to M is injective for every ideal I. Lemma 5.3 proves that M is A-flat.

Combining Sections 6 and 7 proves exactly the asserted equivalence for the n-adic topology on M.

## 8. Hypothesis accounting and boundary tests

### 8.1. The graded assertions

Nonnegative grading and the identifications of degree zero with K are used to obtain the augmentations, to identify u(1), to split off the endpoint tensor factors, and to perform the degree inductions. Sectionhood gives surjectivity of phi and the identity phi u=1. The isomorphism assumption on v is used throughout Theorem A but only where stated in Theorem B. Augmentation compatibility is used in B.1 and B.2; neither the proof nor the statement of Theorem A needs it. Finite generation enters B.3 through finite projective kernels and Nakayama, while A and B.1–B.2 permit arbitrarily large components. All four explicit failure examples have been checked with their retained hypotheses, failed hypotheses, and asserted conclusions.

### 8.2. The topological assertion

The forward proof uses A/J only for an actual open ideal J; its maximal ideal is nilpotent. It uses B being Noetherian and M finite to apply Artin–Rees to aN\subseteq N. The reverse proof first uses finite S-modules to separate H\otimes_RN and then uses Noetherian A to control I\cap m^s and finite B-modules to separate I\otimes_A M. Localness gives mB\subseteq n and makes the relevant target quotients local. No step passes to a completion. No step needs B to be finite over A. No step compares the mB-adic and n-adic topologies by a cofinality assertion. No step assumes anything about the regularity of B/mB.

For an explicit simultaneous test of the omitted extra assumptions, take

\[
A=\mathbf Q[z]_{(z)},\qquad
B=(A[t,w]/(w^2))_{(z,t,w)},\qquad M=B.
\tag{14}
\]

The map is local and both rings are Noetherian. Before localization, A[t,w]/(w^2) is A-free on the monomials t^i and t^iw, i\ge0; localization preserves A-flatness. Hence M is A-flat and the proved implication makes it formally projective in the stated target-adic sense.

Here B is not finite over A: its fibre at (z) contains the linearly independent elements 1,t,t^2,\ldots over Q. The closed fibre is \(\mathbf Q[t,w]_{(t,w)}/(w^2)\); its dimension is 1 and its cotangent-space dimension is 2, so it is not regular. The two topologies are not equivalent because t^r\in n^r has nonzero image modulo z for every r, so no n^r is contained in mB=(z). The ring A is not complete: the formal power series \(\sum_{j\ge2}z^{j!}\) is not rational and hence does not belong to Q[z]_(z). To see nonrationality, coefficients of a rational series with denominator having nonzero constant term satisfy a fixed-length linear recurrence eventually; the displayed coefficients contain arbitrarily long strings of zeros followed by a nonzero coefficient, contradicting such a recurrence. Its partial sums are Cauchy. The same sequence cannot acquire a limit in B, since the homomorphism B\to A given by t=w=0 is continuous and would send a limit to a limit in A. Thus (14) also supplies a noncomplete target and module.

Two additional tests identify genuine limitations when stated hypotheses are removed; they are not needed for the proof of the theorem.

1. **Dropping finiteness of M can make the lifting condition vacuous.** Let A=B=k[x]_(x) and M=k(x)/A. Then xM=M, so n^rM=M for every r. Any continuous map from M to a discrete module must be zero, and the stated formal lifting condition holds with the zero lift. But x kills the nonzero class of x^{-1}; tensoring the injection A\xrightarrow{x}A with M is not injective. Thus M is not flat.
2. **Dropping localness of the homomorphism can also make it vacuous.** Let A=k[x,y]_(x,y) and B=M=k(x), with y sent to zero and x sent to its nonzero rational-function class. This homomorphism is well defined but not local. For every open J\subseteq A, some x^s belongs to J. Since x is invertible on M, every A-linear map M\to Q to an A/J-module Q is zero. Hence the lifting condition holds. Nevertheless M is not A-flat: the injection A\xrightarrow{y}A becomes the zero map on the nonzero module M. Both rings are Noetherian local and M is finite over B, so this isolates localness.

The zero module causes no exception in any argument. In the case A is a field, the forward argument reduces to choosing a vector-space complement to the open kernel of the given map, which is consistent with every A-module being flat.

## 9. End of original reconstruction

The proofs above reconstruct all assertions A.1–A.4, injectivity of psi, B.1–B.3, the equivalence in C, the dual-number example attached to A, and the four failures attached to B. This is the first preserved proof text. Any verdict after an internal audit, corrections, source comparisons, or later changes must be recorded separately and must not silently modify this original.

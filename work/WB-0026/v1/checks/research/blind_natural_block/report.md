# Independent reconstruction: a natural GL8 block in every cubic-theta degree

## Provenance, exposure, and verdict

**Model:** GPT-6 Astra Pro. **Reasoning effort:** not exposed. **Human verification:** none.

The statement-only input is return/research/root/BLIND_NATURAL_BLOCK_STATEMENT.md, SHA-256

    e9dd450cbecb149be2e6256773b0292f63cdf8267eb029ff083d01b787a6108e

Its hash was verified. The first recorded read completed at approximately 2026-11-27 07:56:03 UTC. This report is to be frozen before any access to the coordinating agent’s natural-block proof, source Paper 21’s natural-block proof, or associated author notes.

**Prior related exposure.** Earlier in this session I independently reconstructed the graph-family, bidegree \((5,2)\), and ambient-root-coset statements, froze that report, and then read the author’s template manuscript for comparison. That manuscript discussed ordinary cohomology, relative Frobenius, and a remaining abelian-surface question. It did not supply a natural-block proof. During this task I read the new statement-only packet and ledger metadata; the metadata exposed existing natural-block identifiers and proof locators, but their source statements/proofs were not opened. The argument below was reconstructed independently. Published background used is identified in §10.

**Verdict: the statement is proved, conditional on its explicitly supplied degree-one input.** A degeneration to \(d\) ordinary cubic-theta curves gives the required block. Two finite covers control node permutations and a constant-factor extension. An elementary cocycle calculation then produces an actual subgroup acting on an eight-dimensional complement, rather than merely a quotient isomorphic to \(\mathrm{GL}_8(\mathbf F_2)\).

The word “natural” in the conclusion means the natural eight-dimensional representation of the subgroup. The resulting subspace and its complement are not asserted to be canonical, stable under the entire higher-degree monodromy group, or defined over the original nonclosed field.

## 1. Statement, input, and ledger linkage

Let \(k\) be algebraically closed of characteristic two and let \((A,\Theta)\) be an ordinary principally polarized abelian surface. Put

\[
L_d=\mathcal O_A(3d\Theta),\qquad
P_d=\mathbf P H^0(A,L_d).
\]

For the smooth ordinary locus \(U_d\subset P_d\), let \(\mathcal C_d\to U_d\) be the universal family and let

\[
\mathcal V_d=
(R^1p_*\mathbf F_2)/K_{U_d},\qquad
K=H^1_{\acute et}(A,\mathbf F_2).
\]

The **sole special monodromy input** is:

> For every such ordinary principally polarized surface, \(U_1\neq\varnothing\), and the image on the rank-eight local system \(\mathcal V_1\) is all of \(\mathrm{GL}_8(\mathbf F_2)\).

This input is assumed, not re-proved or independently certified here.

The ledger tables were searched for natural block, cubic theta, degree one, GL8, and ordinary principally polarized surfaces. Relevant existing identifiers are:

| Identifier | Use in this report |
|---|---|
| E:POLISH_CRISTAUX:thm:natural-block | Existing record for the natural-block problem. This report is an independent reconstruction of the stated assertion, not a new priority label. |
| E:RESEARCH_SA15:lem:ordinary-ppav-isogeny-block | Related existing record; only its identifier and locator were seen. |
| E:RESEARCH_SA15:lem:ordinary-ppav-GL8-open | Related degree-one record; the current packet explicitly supplies the stronger input for every ordinary ppav surface. |
| E:POLISH_CRISTAUX:thm:ppav-open | Related parameter-open record, not used as a replacement for the packet’s every-surface hypothesis. |
| O:abelian-varieties; O:monodromy; O:picard-scheme | Existing object identifiers. |

The argument uses no isogeny-block proof from these records. A result holding merely over a dense open of the moduli of ppav surfaces would not suffice for the quantifier “every surface.”

## 2. Two elementary finite-group lemmas

These lemmas address the distinction between a large quotient and a subgroup fixing a complement.

### 2.1. Simplicity and preservation under the covers used below

Write \(Q=\mathrm{GL}_8(\mathbf F_2)\). This is a nonabelian simple group. An elementary justification sufficient here is as follows.

For \(n\geq3\), \(\mathrm{GL}_n(\mathbf F_2)\) acts faithfully and doubly transitively on the nonzero vectors: two different nonzero vectors are independent and can be completed to a basis. Hence the action is primitive. For a fixed nonzero vector \(v\), the subgroup

\[
U_v=\{1+v\phi:\ \phi(v)=0\}
\]

is abelian and normal in the stabilizer of \(v\). Its conjugates contain all elementary transvections and generate the whole group. The group is perfect, since for distinct \(i,j,k\),

\[
[1+E_{ik},1+E_{kj}]=1+E_{ij},
\]

and elementary transvections generate \(\mathrm{GL}_n(\mathbf F_2)\) by Gaussian elimination.

If \(N\) is a nontrivial normal subgroup, its orbits are blocks; faithfulness and primitivity force \(N\) to be transitive. Consequently \(G=NG_v\). In \(G/N\), the images of all conjugates of \(U_v\) coincide, since \(U_v\) is normal in \(G_v\). They generate \(G/N\), making it abelian. Perfectness gives \(G=N\), proving simplicity.

Moreover,

\[
|Q|=2^{28}\prod_{i=1}^8(2^i-1)
=5348063769211699200,
\]

so \(127=2^7-1\) divides \(|Q|\).

If \(\Gamma\to Q\) is surjective and \(\Gamma\to P\) is a finite quotient whose order is not divisible by \(127\), then

\[
\operatorname{im}(\ker(\Gamma\to P)\to Q)=Q.
\tag{2.1}
\]

Indeed this image is normal in \(Q\). If trivial, \(Q\) would be a quotient of \(P\), contradicting its order. Simplicity leaves only the full image. We use (2.1) with a subgroup of a product of \(S_{18}\)'s and then with a 2-group.

### 2.2. Vanishing of natural-module first cohomology

Let \(G_n=\mathrm{GL}_n(\mathbf F_2)\) and \(S=\mathbf F_2^n\), with \(n\geq4\). Then

\[
H^1(G_n,S)=H^1(G_n,S^\vee)=0.
\tag{2.2}
\]

For a direct proof, let \(c:G_n\to S\) satisfy \(c(gh)=c(g)+g c(h)\). Put \(t_{ij}=1+E_{ij}\) and \(c_{ij}=c(t_{ij})\). The relation \(t_{ij}^2=1\) gives \((c_{ij})_j=0\). If \(t_{ij}\) and \(t_{kl}\) commute, the cocycle relation gives

\[
E_{ij}c_{kl}=E_{kl}c_{ij}.
\tag{2.3}
\]

Fix \(l\neq i,j\) and choose \(k\) outside \(\{i,j,l\}\), possible since \(n\geq4\). The transvections \(t_{ij}\) and \(t_{kl}\) commute, and the two sides of (2.3) lie on the distinct coordinate lines \(e_i,e_k\). Hence \((c_{ij})_l=0\). Thus

\[
c_{ij}=a_{ij}e_i.
\]

For distinct \(i,j,k\), use \(t_{ij}t_{jk}=t_{jk}t_{ik}t_{ij}\). Applying the cocycle identity to both sides gives \(a_{jk}=a_{ik}\). Therefore \(a_{ij}\) depends only on \(j\), say \(a_{ij}=b_j\). For \(v=\sum b_je_j\),

\[
c(t_{ij})=(t_{ij}-1)v.
\]

The generators determine the cocycle, so \(c(g)=(g-1)v\) for every \(g\). Twisting by the automorphism \(g\mapsto(g^{-1})^{\mathsf T}\) proves the dual-module assertion.

### 2.3. An actual natural block from a fixed kernel

**Block lemma.** Suppose \(G\subset\mathrm{GL}(E)\) fixes \(K_0\subset E\) pointwise and induces all of \(\mathrm{GL}(E/K_0)\), where \(\dim(E/K_0)=n\geq4\). Then \(G\) contains a subgroup \(H\), and there is a decomposition \(E=S\oplus K_0\), such that \(H\) acts as \(\mathrm{GL}(S)\) on \(S\) and identically on \(K_0\).

**Proof.** Choose an initial complement and put \(S_0=E/K_0\). Then

\[
G\subset M\rtimes\mathrm{GL}(S_0),\qquad
M=\operatorname{Hom}(S_0,K_0).
\]

Set \(N=G\cap M\). It is a \(\mathrm{GL}(S_0)\)-submodule. The module \(M\) is a direct sum of copies of the simple natural dual module \(S_0^\vee\), so its quotient \(M/N\) is again a direct sum of copies of \(S_0^\vee\). This is semisimplicity of this particular module, not an application of Maschke’s theorem in characteristic two.

The subgroup \(G/N\) is the graph of a 1-cocycle with values in \(M/N\). By (2.2), conjugating by a lift of a coboundary in \(M\) makes

\[
G\subset N\rtimes\mathrm{GL}(S_0).
\]

For each \(g\), multiply a lift \((n_g,g)\in G\) by a suitable element of \(N\subset G\) to obtain \((0,g)\in G\). Thus \(G\) contains the standard Levi subgroup. Undoing the conjugation changes the complement \(S_0\) to \(S\) and still fixes \(K_0\) pointwise. This proves the lemma and the required upgrade from quotient to subgroup.

## 3. Geometry of the cubic-theta systems

Set \(L=L_1=\mathcal O_A(3\Theta)\). Standard abelian-variety facts give

\[
\omega_A\simeq\mathcal O_A,\quad
\Theta^2=2,\quad L^2=18,\quad
h^0(A,L_d)=9d^2.
\tag{3.1}
\]

The principal polarization has Euler characteristic one, and abelian Riemann–Roch gives the intersection calculation. The cube of an ample line bundle is very ample, so \(L\) and all \(L_d=L^{\otimes d}\) are very ample. These facts include decomposable principally polarized surfaces. Milne (1986, corrected author version 2022, Remark 7.3 and Theorem 13.3) records the required facts.

Since \(L_d\) is ample and effective on an abelian variety, \(H^i(A,L_d)=0\) for \(i>0\). Serre duality gives

\[
H^1(A,L_d^{-1})=0.
\tag{3.2}
\]

For any effective \(X\in|L_d|\), the divisor sequence implies \(H^0(X,\mathcal O_X)=k\) and a Frobenius-compatible injection

\[
H^1(A,\mathcal O_A)\hookrightarrow H^1(X,\mathcal O_X).
\tag{3.3}
\]

Thus a reduced such divisor is connected. Artin–Schreier identifies \(H^1_{\acute et}(-,\mathbf F_2)\) with the Frobenius-fixed part of \(H^1(\mathcal O)\) for these proper connected schemes over \(k\). Consequently

\[
K=H^1_{\acute et}(A,\mathbf F_2)
\hookrightarrow H^1_{\acute et}(X,\mathbf F_2).
\tag{3.4}
\]

Ordinariness of \(A\) gives \(\dim_{\mathbf F_2}K=2\). This proves ambient injectivity without applying a prime-to-characteristic Lefschetz theorem to characteristic-primary coefficients.

Adjunction gives

\[
g(C)=1+\frac{L_d^2}{2}=1+9d^2
\tag{3.5}
\]

for smooth members, and the same arithmetic genus for every divisor in the system.

## 4. An ordinary nodal boundary with one moving component

Fix \(d\geq2\). Choose smooth ordinary curves \(D_2,\ldots,D_d\in|L|\) meeting pairwise transversely, without triple intersections. This is possible inductively: ordinariness is the given nonempty open \(U_1\); transversality to previously chosen curves and avoidance of their finite intersection points are additional nonempty opens for the very ample system. Bertini on the surface and on each fixed curve gives these opens, whose intersection in projective space is nonempty.

Let \(B\subset U_1\) consist of moving curves \(D_1\) transverse to all \(D_j\), avoiding the fixed pairwise intersection points, and distinct from the fixed curves. It is nonempty and open. The map

\[
\pi_1(B)\longrightarrow\pi_1(U_1)
\]

is surjective: a connected finite étale cover of a normal integral scheme is integral, and remains connected on a nonempty open. Hence the full degree-one image survives over \(B\).

Form

\[
X_b=D_{1,b}\cup D_2\cup\cdots\cup D_d\in|L_d|.
\tag{4.1}
\]

Every pair meets at \(18=L^2\) distinct points, and all singularities are nodes. Multiplication by the fixed product of the defining sections of \(D_2,\ldots,D_d\) injects \(H^0(A,L)\) into \(H^0(A,L_d)\). It defines a morphism \(B\to P_d\) whose universal divisor is (4.1), scheme-theoretically.

The dual graph \(\Gamma_d\) has \(d\) labeled vertices and 18 edges between each pair. Therefore

\[
e_d=18\binom d2,\qquad
b_d=e_d-d+1=9d^2-10d+1.
\tag{4.2}
\]

Every normalization component is ordinary of genus ten. The coherent normalization sequence gives a Frobenius-compatible exact sequence

\[
0\to H^1(\Gamma_d,k)
\to H^1(X_b,\mathcal O_{X_b})
\to\bigoplus_{i=1}^dH^1(D_{i,b},\mathcal O_{D_{i,b}})
\to0.
\tag{4.3}
\]

Frobenius on the graph term is coordinatewise squaring in a basis defined over \(\mathbf F_2\); it is bijective. It is bijective on every component term. Hence it is bijective on the middle term, whose dimension is

\[
b_d+10d=9d^2+1.
\tag{4.4}
\]

Here “ordinary nodal” means precisely this Frobenius-bijectivity property. One must not substitute geometric \(p\)-torsion of the generalized Jacobian for the displayed cohomology; that would overlook the graph contribution.

## 5. Extending the local system through the nodal boundary

This section supplies the characteristic-primary specialization bridge.

### 5.1. The parameter open and nonemptiness

Let \(P_d^{\mathrm{nod}}\subset P_d\) be the open locus of reduced divisors with at worst nodes. They are connected by §3. Openness follows from the open at-worst-nodal locus in a flat family and properness of the universal divisor. The universal divisor is flat: it is the relative effective Cartier divisor of the universal section, nonzero on every fiber.

On this open, \(\mathcal E=R^1f_*\mathcal O_{\mathcal X}\) is locally free of rank \(g_d=9d^2+1\), with arbitrary base change, by cohomology and base change for geometrically reduced connected curves (Stacks Project, Lemma 109.11.2). Frobenius linearizes to

\[
\Phi:F_{P_d^{\mathrm{nod}}}^*\mathcal E\to\mathcal E.
\]

Let \(W_d\) be the open where \(\Phi\) is invertible. All divisors (4.1) belong to it, so \(W_d\neq\varnothing\). Bertini gives a nonempty smooth locus in \(P_d\), since \(L_d\) is very ample. This smooth open intersects \(W_d\), as \(P_d\) is irreducible. Its intersection with \(W_d\) is exactly \(U_d\), since smooth ordinariness is equivalent to Frobenius bijectivity on \(H^1(\mathcal O)\). Hence \(U_d\neq\varnothing\).

Independent smoothability of all nodes is not assumed or needed; intersection of two nonempty opens in the complete linear system suffices.

### 5.2. A direct lissity calculation

On \(W_d\), pushing forward Artin–Schreier gives

\[
R^1f_*\mathbf F_2
=\ker(F-1:\mathcal E\to\mathcal E).
\tag{5.1}
\]

Indeed \(f_*\mathcal O_{\mathcal X}=\mathcal O_{W_d}\), and \(F-1\) on the latter is surjective as an étale sheaf.

The right side is a finite étale \(\mathbf F_2\)-local system of rank \(g_d\). Trivialize \(\mathcal E\), writing \(F(x)=M x^{[2]}\) with \(M\) invertible. The fixed-vector scheme has equations

\[
x_i^2-\sum_j(M^{-1})_{ij}x_j=0.
\]

Its algebra is finite free of rank \(2^{g_d}\): the monic relations with leading terms \(x_i^2\) reduce to the monomials with all exponents zero or one. Their pairwise overlap reductions commute. Its Jacobian is \(-M^{-1}\), so it is étale. It is an additive group killed by two, hence its étale sheaf is locally \(\mathbf F_2^{g_d}\).

Call this sheaf \(\mathcal H_d\). Restriction from the fixed surface gives \(K_{W_d}\hookrightarrow\mathcal H_d\), injective by (3.4), and the quotient

\[
\mathcal V_{W_d}=\mathcal H_d/K_{W_d}
\tag{5.2}
\]

is lisse of rank

\[
g_d-2=9d^2-1.
\tag{5.3}
\]

It restricts to the required system on \(U_d\).

Finally \(W_d\) is normal and integral, and \(U_d\subset W_d\) is nonempty open, so

\[
\pi_1(U_d)\twoheadrightarrow\pi_1(W_d).
\tag{5.4}
\]

After transport of base points, the image of every family mapping to \(W_d\), including the boundary family and its finite covers, is therefore a subgroup of the smooth ordinary monodromy image. This checks the needed direction of containment without invoking prime-to-\(p\) smooth proper base change.

## 6. Labeling nodes without losing GL8

For each \(j=2,\ldots,d\), the moving intersections \(D_{1,b}\cap D_j\) form a finite étale degree-18 cover of \(B\). Properness and absence of common components give finiteness; transversality gives étaleness. The permutation actions define

\[
\beta:\pi_1(B)\to(S_{18})^{d-1}.
\]

Take the connected finite étale Galois cover \(B'\to B\) corresponding to \(\ker\beta\). Its group is a subgroup of the displayed product, with order not divisible by \(127\). By (2.1), the moving component’s \(\mathcal V_1\) still has full \(Q\)-monodromy.

All moving intersections are now labeled. The intersections between fixed components were already fixed \(k\)-points. Thus all nodes and component labels are constant, giving the fixed graph \(\Gamma_d\).

Retaining the separate degree-18 covers matters. Replacing the fixed union by one smooth degree-\(d-1\) curve would yield a degree-\(18(d-1)\) permutation cover, whose order could contain \(127\). That route would not justify persistence by this argument.

## 7. The exact boundary representation

Write \(\mathcal H_1\) for the cohomology of the moving component over \(B'\), and put

\[
F_{\mathrm{fix}}=\bigoplus_{j=2}^d H^1_{\acute et}(D_j,\mathbf F_2),
\qquad
G_{\mathrm{graph}}=H^1(\Gamma_d,\mathbf F_2).
\]

These give constant local systems of ranks \(10(d-1)\) and \(b_d\).

The constant-sheaf normalization sequence is

\[
0\to\mathbf F_{2,\mathcal X}
\to\nu_*\mathbf F_{2,\widetilde{\mathcal X}}
\to\bigoplus_{\mathrm{nodes}}\mathbf F_2
\to0.
\]

On strict étale local stalks at a node, this is the diagonal map to the two branches followed by their difference. Finite normalization has no higher direct images of these torsion sheaves: proper base change reduces this to its zero-dimensional geometric fibers. Proper base change applies to arbitrary torsion coefficients, including characteristic two (Stacks Project, Theorem 59.91.11); it is the lissity statement that required the separate argument in section 5. Relative cohomology therefore gives

\[
0\to(G_{\mathrm{graph}})_{B'}
\to\mathcal H_d|_{B'}
\to\mathcal H_1\oplus(F_{\mathrm{fix}})_{B'}
\to0.
\tag{7.1}
\]

The graph term is the cokernel of the constant incidence map \(\mathbf F_2^d\to\mathbf F_2^{e_d}\). The node schemes are finite étale over the base, hence have no relative \(R^1\). This also verifies base-change and monodromy compatibility of (7.1).

The ambient \(K\) restricts diagonally to the components. Projection to the first component and then quotient by its ambient \(K\) induces

\[
\mathcal V_{W_d}|_{B'}\twoheadrightarrow\mathcal V_1|_{B'}.
\]

Its kernel \(\mathcal K_0\) fits into

\[
0\to(G_{\mathrm{graph}})_{B'}
\to\mathcal K_0
\to(F_{\mathrm{fix}})_{B'}
\to0.
\tag{7.2}
\]

To verify this quotient, an element mapping to zero in \(\mathcal V_1\) has first normalization component equal to the restriction of a unique \(a\in K\). Subtracting its diagonal restriction sets the first component to zero and leaves arbitrary classes on the fixed components. Uniqueness follows from ambient injectivity. No splitting of \(\mathcal H_1\) into ambient and relative terms is assumed.

Its rank is

\[
\dim\mathcal K_0=b_d+10(d-1)=9d^2-9.
\tag{7.3}
\]

Although both ends of (7.2) are constant, the extension need not be. Choose a splitting at one fiber. Its monodromy has matrices

\[
\begin{pmatrix}1&u\\0&1\end{pmatrix},
\qquad u\in\operatorname{Hom}(F_{\mathrm{fix}},G_{\mathrm{graph}}).
\]

The image is therefore an elementary abelian 2-group. Pass to the connected finite étale Galois cover \(B''\to B'\) killing this image. Now \(\mathcal K_0\) is pointwise fixed. The \(\mathcal V_1\)-image remains \(Q\) by (2.1), since the second cover has 2-group Galois group.

We obtain

\[
0\to(\mathcal K_0)_{\mathrm{const}}
\to\mathcal V_{W_d}|_{B''}
\to\mathcal V_1|_{B''}
\to0,
\tag{7.4}
\]

with fixed kernel and full natural \(\mathrm{GL}_8(\mathbf F_2)\) quotient.

## 8. The subgroup on the smooth generic fiber

Let \(E\) be a geometric fiber of (7.4) and \(G_{B''}\subset\mathrm{GL}(E)\) its image. The block lemma of §2.3 gives \(H\subset G_{B''}\) and

\[
E=S\oplus T,\qquad \dim S=8,\qquad \dim T=9d^2-9,
\]

with full \(\mathrm{GL}(S)\) on \(S\) and identity on \(T\).

The map \(B''\to W_d\) and (5.4) place \(G_{B''}\), up to conjugacy, inside the geometric image on \(\mathcal V_d\). Transporting to a geometric generic point gives

\[
H\simeq\mathrm{GL}_8(\mathbf F_2)
\subset\operatorname{im}\bigl(\pi_1(U_d)\to
\mathrm{GL}_{9d^2-1}(\mathbf F_2)\bigr)
\]

with exactly the decomposition required.

For a ppav surface over a perfect characteristic-two field, apply the proof after algebraic closure. The components, labels, covers, and complement need not descend. No rational-point existence or arithmetic stability follows or is claimed.

## 9. Adversarial checks and limits

### 9.1. Geometric and covering risks

- **A moduli-open seed would be insufficient.** The proof uses the packet’s every-surface input.
- **A smooth high-degree residual component would enlarge the labeling group.** Separate cubic-theta components keep each cover degree at 18.
- **Coincident components, tangencies, and triple points** are excluded by nonempty open conditions before forming the boundary.
- **Boundary ordinariness** is verified by (4.3), including Frobenius on the graph contribution.
- **Characteristic-primary specialization** is handled directly through \(\ker(F-1)\); no incorrect coefficient restriction is imported from smooth proper base change.
- **Independent smoothing of the nodes** is unnecessary; openness inside the full linear system proves the smooth ordinary locus nonempty.
- **Ambient restriction** is injective by coherent vanishing and Artin–Schreier.
- **Loss of seed image under covers** is excluded for each Galois cover separately by simplicity and the prime \(127\).

### 9.2. Representation risks

- A full \(\mathrm{GL}_8\) quotient is not itself the asserted subgroup. The block lemma supplies the subgroup.
- An extension of constant systems is not assumed constant. Its finite 2-group action is killed explicitly.
- No ambient splitting of the moving component’s cohomology is used.
- Maschke’s theorem in characteristic two is not used; only an explicitly semisimple module consisting of copies of a simple module occurs.
- No general Levi theorem is assumed. The transvection calculation proves the precise first-cohomology vanishing needed.
- The complement is fixed by \(H\), not asserted stable under the whole monodromy image.

### 9.3. Exact numerical corroboration

| \(d\) | Nodes \(e_d\) | Graph rank \(b_d\) | Genus | Relative rank | Fixed complement rank |
|---:|---:|---:|---:|---:|---:|
| 2 | 18 | 17 | 37 | 35 | 27 |
| 3 | 54 | 52 | 82 | 80 | 72 |
| 4 | 108 | 105 | 145 | 143 | 135 |
| 10 | 810 | 801 | 901 | 899 | 891 |

The block rank is eight in every row. Exact arithmetic verified the displayed order of \(\mathrm{GL}_8(\mathbf F_2)\), its divisibility by \(127\), and nondivisibility of \(18!\) by \(127\). These checks corroborate the symbolic proof. The accompanying checks.py also imposed the necessary cocycle equations from involutions, commuting transvections, and the displayed three-index relation. For n=4 the 48 variables had constraint rank 44, and for n=8 the 448 variables had constraint rank 440. The resulting nullities 4 and 8 agree with the coboundary dimensions. This is a check of the equations used in the proof, not an assumed presentation or an enumeration of the full group.

### 9.4. Limits

This proves nonemptiness, rank, and the specified natural subgroup for every \(d\geq2\), conditional on the seed. It does not prove full higher-degree monodromy, irreducibility of the common kernel of invariant covectors, arithmetic descent of the subgroup, or a canonical complement. Those require separate arguments. No mathematical-priority claim or human-check certification is made.

## 10. Dependencies and primary sources

The sole special monodromy dependency is the supplied degree-one theorem. Other inputs are standard abelian geometry, Bertini, coherent cohomology and base change, Artin–Schreier, and finite étale covers of normal schemes. The finite-group and splitting arguments are supplied completely above.

Milne, J. S. (1986). Abelian varieties. In G. Cornell & J. H. Silverman (Eds.), *Arithmetic geometry* (pp. 103–150). Springer. Corrected author version dated January 2, 2022, checked at https://www.jmilne.org/math/xnotes/AVs.pdf. Relevant scope: Remark 7.3 (very ampleness of the cube) and Theorem 13.3 (Riemann–Roch and cohomology index theorem). Together with effectivity, the latter gives the ample-bundle vanishing used in (3.2).

The Stacks Project Authors. (2026). *The Stacks Project*. https://stacks.math.columbia.edu. Specific primary pages checked:

- Tag 0FD4, §33.47, especially Lemma 33.47.3: Bertini for a system defining an immersion.
- Tag 0C58, §53.20, especially Lemma 53.20.5: open at-worst-nodal locus and base change.
- Tag 0E1H, §109.11, especially Lemma 109.11.2: local freeness and arbitrary base change for \(R^1f_*\mathcal O\) of geometrically reduced connected curves.
- Tag 0A3J, §59.63: Artin–Schreier and the semilinear fixed-vector calculation.
- Tag 0BQJ, §58.11: finite étale covers of normal integral schemes.
- Tag 095T, Theorem 59.91.11: proper base change for arbitrary torsion sheaves, used for normalization and fiber identification; this does not by itself assert lissity.

The family finite étale calculation in §5.2 is explicit. Lang’s 1956 paper was also located and opened as background for semilinear descent, but is not needed as a separate dependency because that calculation was supplied.

## Freeze instruction

This is the pre-comparison reconstruction. Its UTC freeze time and SHA-256, together with the statement and check-record hashes, are recorded in freeze.txt. Later author-proof comparison must be a separate file and must preserve this report unchanged.


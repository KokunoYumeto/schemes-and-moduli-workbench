# Statement-only reconstruction of the all-prime saturation assertion

**Worker identity:** GPT-6 Astra (OpenAI), ChatGPT Pro mode, 30 November 2026.

**Status:** Complete proof from the approved statement packet and the explicitly identified classical inputs below. This document was written before any exposure to the candidate manuscript, its proof, other project audits, or prior worker reconstructions. The separately written freeze record binds the exact bytes of this proof and its exposure record.

## 1. Assertion and scope

Use exactly the geometric construction and notation of the statement packet. Thus \(p\) is any prime, \(k\) is algebraically closed of characteristic \(p\), \(W=W(k)\), \(\ell=p+1\), \(T=N^\ell\), \(P=\mathbf P_C(V)\) uses the quotient convention, \(S\to P\) is the cyclic cover of degree \(\ell\), and

\[
L=\mathcal O_S(pE)\otimes f^*N,\qquad
A=\rho^*L,\qquad
Z=X\times\mathbf P^1,\qquad
B=A\boxtimes\mathcal O_{\mathbf P^1}(m).
\]

All the smoothness, ampleness, and branch-divisor conditions explicitly granted in packet §2.3 are treated as given. No vanishing statement for this polarization is assumed.

Put

\[
d_*=p^2-p=p(p-1).
\]

We prove that for every integer \(d\ge d_*\) and every smooth \(Y\in|B^d|\), the map

\[
H^2_{\mathrm{cris}}(Z/W)\longrightarrow H^2_{\mathrm{cris}}(Y/W)
\tag{1.1}
\]

has torsion-free cokernel, with the torsion in both source and target retained throughout. In fact, the same proof shows that (1.1) is injective and that its cokernel is finite free over \(W\). Only \(m>0\) is used, so the prescribed, much larger, positive value of \(m\) satisfies everything needed here. These are immediate additional conclusions of this reconstruction; no optimality assertion is made.

The proof has four parts: compute negative line-bundle cohomology on \(S\) and \(X\); bound negatively twisted one-forms; prove a relative de Rham vanishing without assuming degeneration; and apply a derived reduction argument to the full integral modules.

## 2. Classical inputs and conventions

The only specialized crystalline input is the functorial comparison and perfectness granted in packet §4.1:

\[
\mathsf C(U):=R\Gamma_{\mathrm{cris}}(U/W)
\quad\text{is perfect},\qquad
\mathsf C(U)\otimes_W^{\mathbf L}k
\simeq R\Gamma(U,\Omega^\bullet_{U/k})
\tag{2.1}
\]

for smooth proper \(U/k\). The source is Berthelot–Ogus [BO], Corollary 7.9, printed p. 7.15, and Theorem 7.24.2–3, printed pp. 7-31–7-32. Naturality is used for restriction \(Y\hookrightarrow Z\).

The remaining ingredients are ordinary coherent cohomology and homological algebra:

1. Cohomology of projective bundles in the quotient convention, including
   \[
   \pi_*\mathcal O_P(-a)=0,\qquad
   R^1\pi_*\mathcal O_P(-a)
   =(\operatorname{Sym}^{a-2}V)^\vee\otimes(\det V)^{-1}
   \quad(a\ge2).
   \tag{2.2}
   \]
   This is [SP1], Lemma 30.8.4, specialized to rank two. The dual in (2.2) is the dual of the symmetric power. We do not replace it by a symmetric power of \(V^\vee\), an identification that is unsafe in positive characteristic.

2. Finite pushforward, the projection formula, and Leray; these are applied only to the explicitly finite locally free covers and the projective-line bundle. The coherent Künneth formula over a field is [SP2], Lemma 33.29.1. All schemes to which it is applied are projective, hence quasi-compact and separated.

3. The conormal sequence for a smooth Cartier divisor in a smooth scheme, as in [SP3], §37.63(2). The logarithmic residue sequences used below are checked in local coordinates in the proof.

4. The first-quadrant spectral sequence of the Čech double complex, with
   \(E_1^{a,b}=H^b(K^a)\), as in [SP4], Lemmas 12.25.1 and 12.25.3. A finite affine cover and its intersections compute the coherent sheaf cohomology here; the differential may be merely \(k\)-linear. Equivalently, apply the construction to sheaves of \(k\)-vector spaces. This does not require an \(\mathcal O\)-linear de Rham differential.

5. Exact sequences of cohomology and the elementary fact that a negative-degree line bundle on an integral proper curve has no nonzero section. The corresponding statement for a negative power of an ample line bundle on a positive-dimensional integral projective variety follows by restriction to an ample curve; the same reasoning applies separately to the smooth components encountered here. The two-term free resolution of \(k=W/(p)\) gives the reduction triangle used in §7.

Canonical-bundle and tame-cover formulas needed in §4 are derived from the relative Euler sequence and the displayed local equations. No rational weak Lefschetz theorem, Hodge-to-de Rham degeneration, integral weak Lefschetz theorem, or construction-specific vanishing is used as an input.

## 3. The line-bundle vanishing that supplies the stated bound

### 3.1. Positive degree of \(N\)

The integer \(n\) in the packet equals \(2\) for \(p=2\) and \(p(p-2)\) for odd \(p\). In particular,

\[
\deg N=n>0.
\tag{3.1}
\]

### 3.2. Pushforward from the cyclic cover

For an integer \(t\ge d_*\), set

\[
c_i(t)=\left\lceil\frac{pt-i}{\ell}\right\rceil,
\qquad
a_i(t)=i+c_i(t)
=\left\lceil\frac{p(t+i)}{\ell}\right\rceil,
\qquad 0\le i\le p.
\]

Then

\[
\psi_*L^{-t}
=\bigoplus_{i=0}^{p}
\left(\mathcal O_P(-a_i(t))\otimes\pi^*N^{pi-t}\right).
\tag{3.2}
\]

Here is the local verification, including the rounding. Along \(E_0\), write the tame cyclic cover as \(w^\ell=u\), where \(u=0\) defines \(E_0\) and \(w=0\) defines \(E\). The \(i\)-th graded summand of \(\psi_*\mathcal O_S\) is \(M^i\), locally represented by \(w^i\). The condition that \(w^i h\) vanish to order at least \(pt\) along \(E\) is that \(h\) be divisible by \(u^{c_i(t)}\). Away from \(E_0\) there is no additional condition. Therefore

\[
\psi_*\mathcal O_S(-ptE)
=\bigoplus_{i=0}^{p}M^i\otimes\mathcal O_P(-c_i(t)E_0).
\]

Use \(M=\mathcal O_P(-1)\otimes\pi^*N^p\), \(\mathcal O_P(E_0)=\mathcal O_P(1)\), and the projection formula with \(f^*N^{-t}\) to obtain (3.2). The decomposition is valid globally because the grading, equivalently the tame cyclic action, preserves the ideal of \(E\).

For \(t\ge d_*\), every \(a_i(t)\ge2\). Thus (2.2), Leray, and finiteness of \(\psi\) identify the \(i\)-th contribution to \(H^1(S,L^{-t})\) with

\[
H^0\!\left(C,
(\operatorname{Sym}^{a_i(t)-2}V)^\vee
\otimes T^{-1}\otimes N^{pi-t}\right).
\tag{3.3}
\]

The extension \(0\to\mathcal O_C\to V\to T\to0\) gives a filtration of \(\operatorname{Sym}^{b}V\) with line-bundle quotients \(T^j\), for \(0\le j\le b\). This follows directly from the locally split extension and the filtration by the number of factors in its line subbundle; it is valid in every characteristic. Dualizing reverses the filtration and gives quotients \(T^{-j}\). Consequently the bundle in (3.3) has a filtration with quotients

\[
N^{,pi-t-\ell(j+1)},\qquad 0\le j\le a_i(t)-2.
\tag{3.4}
\]

Every exponent in (3.4) is at most

\[
p^2-d_*-\ell
=p^2-(p^2-p)-(p+1)=-1.
\tag{3.5}
\]

By (3.1), each quotient has negative degree. A filtration whose successive quotients have no global sections has no global sections. Equations (3.3)–(3.5) therefore prove

\[
\boxed{H^1(S,L^{-t})=0\quad\text{for every integer }t\ge d_*.}
\tag{3.6}
\]

This calculation is the source of the bound \(p^2-p\).

### 3.3. Transfer through the simultaneous root cover

For a tuple \(\mathbf a=(a_1,\ldots,a_r)\in\{0,\ldots,q-1\}^r\), put \(|\mathbf a|=a_1+\cdots+a_r\). The defining algebra in the packet gives

\[
\rho_*\mathcal O_X
=\bigoplus_{\mathbf a}L^{-|\mathbf a|}.
\]

This is an actual finite locally free direct sum, regardless of the subsequent multiplication. Hence

\[
H^1(X,A^{-t})
=\bigoplus_{\mathbf a}H^1(S,L^{-(t+|\mathbf a|)}).
\]

All exponents on the right are at least \(d_*\) if \(t\ge d_*\). We obtain

\[
\boxed{H^1(X,A^{-t})=0\quad(t\ge d_*).}
\tag{3.7}
\]

## 4. A uniform bound for negatively twisted one-forms

We next prove

\[
\boxed{H^0(X,\Omega^1_X\otimes A^{-e})=0\quad(e>p).}
\tag{4.1}
\]

The strict inequality will matter: the proof does not claim vanishing at \(e=p\).

### 4.1. The canonical bundle of the curve

The affine equation \(y^p-y=x^{m_0}\), with \(m_0=hp-1\), has differential

\[
dy=x^{m_0-1}dx.
\]

On the affine curve, \(dx\) generates \(\Omega^1_C\), because the derivative of the defining equation with respect to \(y\) is \(-1\). The only possible zero or pole of \(dx\) on the completion is therefore at \(P_\infty\).

The valuations there are

\[
v_\infty(x)=-p,\qquad v_\infty(y)=-m_0.
\]

For completeness, the equation is an Artin–Schreier extension of degree \(p\): a rational solution of \(u^p-u=x^{m_0}\) cannot exist because its pole at infinity would give a pole order divisible by \(p\), whereas \(p\nmid m_0\). The pole-degree of \(x\), together with the unique point at infinity granted in the packet, then gives \(v_\infty(x)=-p\); the equation gives the second valuation. In particular

\[
v:=yx^{-h}
\]

has valuation \(1\), so it is a uniformizer. Differentiating gives

\[
dv=x^{-h-1}\bigl(y^p-(h+1)y\bigr)dx.
\]

The coefficient has valuation

\[
p(h+1)-pm_0
=p(2-h(p-1))=-pd_0.
\]

Since \(dv\) is a local generator of the canonical bundle at a smooth \(k\)-rational point, \(dx\) has order \(pd_0\) there. We have proved

\[
\Omega^1_C\simeq\mathcal O_C(pd_0P_\infty)
=N^{p\ell}=T^p.
\tag{4.2}
\]

### 4.2. The saturated differential line on \(S\)

Write \(R\) for the reduced inverse image of \(G\) on \(S\). The tautological root section of \(\psi^*M^{-1}\) has divisor \(E+R\). Since \(\psi^*E_0=\ell E\),

\[
\mathcal O_S(E+R)=\psi^*M^{-1}
=\mathcal O_S(\ell E)\otimes f^*N^{-p},
\]

and thus

\[
\mathcal O_S(R)=\mathcal O_S(pE)\otimes f^*N^{-p}.
\tag{4.3}
\]

We claim that the saturation of the differential map

\[
f^*\Omega^1_C\longrightarrow\Omega^1_S
\]

is a line subbundle, with the original map vanishing exactly to order \(p\) along \(R\) and nowhere else.

This can be checked étale locally. Near a point of \(G\), choose a base parameter \(t\) and a relative affine coordinate \(u\) on \(P\). Because \(G\) is an inverse image of a section under relative Frobenius, its equation has the form

\[
g(t,u)=a(t)u^p+b(t)=0
\]

after choosing the appropriate affine chart. In particular its relative derivative with respect to \(u\) is zero. Smoothness of \(G\), which is granted, implies that \(g_t\) is a unit along \(G\). Since \(E_0\) and \(G\) are disjoint, a local unit may be removed from the cyclic-cover equation after an étale extension, giving

\[
w^{p+1}=g(t,u).
\]

The relation on differentials is

\[
g_t\,dt=(p+1)w^p\,dw=w^p\,dw.
\tag{4.4}
\]

Here \(u,w\) are local smooth coordinates on \(S\). Thus the differential line is generated by \(w^p\,dw\), with saturation generated by \(dw\). Away from \(E\cup R\), the cover is étale and \(\pi\) is smooth, so the differential of \(f\) does not vanish. Near \(E\), the branch is a horizontal section and the local equations are \(u=w^{p+1}\) and a free base parameter \(t\); again \(dt\) does not vanish. This proves the claim everywhere.

Using (4.2) and (4.3), the resulting line subbundle is

\[
f^*\Omega^1_C\otimes\mathcal O_S(pR)
=\mathcal O_S(p^2E)\otimes f^*N^{p\ell-p^2}
=L^p.
\]

Consequently there is an exact sequence of vector bundles

\[
0\longrightarrow L^p\longrightarrow\Omega^1_S
\longrightarrow Q\longrightarrow0,
\tag{4.5}
\]

where \(Q\) is a line bundle.

### 4.3. The quotient in (4.5) has negative fiber degree

The relative Euler sequence in the quotient convention gives

\[
\omega_P=\mathcal O_P(-2)\otimes\pi^*(\omega_C\otimes T).
\]

The local tame-cover equation has differential determinant vanishing to order \(p=\ell-1\) along each of \(E\) and \(R\), so

\[
\omega_S=\psi^*\omega_P\otimes\mathcal O_S(p(E+R))
=\psi^*(\omega_P\otimes M^{-p}).
\]

Substituting (4.2), \(T=N^\ell\), and the expression for \(M\) yields

\[
\omega_S
=\mathcal O_S((p^2-p-2)E)\otimes f^*N^{2p+1}.
\]

Taking determinants in (4.5), we find

\[
Q=\mathcal O_S(-(p+2)E)\otimes f^*N^{p+1}.
\tag{4.6}
\]

The smooth connected surface \(S\) is integral. Its generic fiber \(F\) over \(C\) is an integral proper curve. Since \(E\to C\) is a section, \(E|_F\) has degree \(1\). Pullbacks from \(C\) have degree zero on \(F\), so

\[
\deg((Q\otimes L^{-e})|_F)=-(p+2)-pe<0
\quad(e\ge0).
\]

A global section of a line bundle on integral \(S\), if nonzero, stays nonzero at the generic fiber. Therefore

\[
H^0(S,Q\otimes L^{-e})=0\quad(e\ge0).
\]

For \(e>p\), ampleness of \(L\) also gives \(H^0(S,L^{p-e})=0\). Twist (4.5) by \(L^{-e}\) to conclude

\[
H^0(S,\Omega^1_S\otimes L^{-e})=0\quad(e>p).
\tag{4.7}
\]

### 4.4. Transfer of (4.7) to the root cover

Let \(D_i=(b_i=0)\) and \(D=\sum_iD_i\) on \(S\). The assumptions make \(D\) a simple normal crossings divisor. Put \(R_X=(\rho^{-1}D)_{\mathrm{red}}\). Since \(q=(p+1)^2\) is prime to \(p\), the root equations give

\[
\rho^*\Omega^1_S(\log D)
\simeq\Omega^1_X(\log R_X),
\qquad
\Omega^1_X\hookrightarrow\rho^*\Omega^1_S(\log D).
\tag{4.8}
\]

Indeed, at a branch crossing the equations are \(z_1^q=u\), \(z_2^q=v\), together with étale factors, and \(d\log u=q\,d\log z_1\), \(d\log v=q\,d\log z_2\). At a single branch the identical one-variable calculation applies. The coefficient \(q\) is a unit.

By the local bases \(du/u,dv/v\), the residue sequence on \(S\) is

\[
0\longrightarrow\Omega^1_S
\longrightarrow\Omega^1_S(\log D)
\longrightarrow\bigoplus_i\mathcal O_{D_i}\longrightarrow0.
\tag{4.9}
\]

Every component of each smooth \(D_i\) is a proper curve on which \(L\) has positive degree. Hence \(H^0(D_i,L^{-v}|_{D_i})=0\) for \(v>0\). Equations (4.7) and (4.9) give

\[
H^0(S,\Omega^1_S(\log D)\otimes L^{-v})=0\quad(v>p).
\]

Finally use (4.8), finite pushforward, and the same direct sum as in §3.3:

\[
H^0(X,\Omega^1_X\otimes A^{-e})
\hookrightarrow
\bigoplus_{\mathbf a}
H^0(S,\Omega^1_S(\log D)\otimes L^{-(e+|\mathbf a|)}).
\]

For \(e>p\), every summand is zero. This proves (4.1).

## 5. Coherent vanishings on \(Z\) and its smooth divisor

Fix \(d\ge d_*\) and a smooth \(Y\in|B^d|\). Write \(\mathcal O_Z(-jY)=B^{-jd}\). Since \(m>0\), Künneth and ampleness give

\[
H^1(Z,B^{-s})=0\quad(s>0),
\qquad
H^2(Z,B^{-s})=0\quad(s\ge d_*).
\tag{5.1}
\]

Explicitly, \(H^0(\mathbf P^1,\mathcal O(-ms))=0\) and \(H^0(X,A^{-s})=0\). The only potentially nonzero summand for \(H^2\) is

\[
H^1(X,A^{-s})\otimes H^1(\mathbf P^1,\mathcal O(-ms)),
\]

which vanishes by (3.7).

The product decompositions of \(\Omega^1_Z\) and \(\Omega^2_Z\) likewise give

\[
H^0(Z,\Omega^a_Z(-jY))=0
\quad(a=1,2;\ j\ge1).
\tag{5.2}
\]

Every summand has on the \(\mathbf P^1\) factor either \(\mathcal O(-mjd)\) or \(\Omega^1_{\mathbf P^1}(-mjd)=\mathcal O(-mjd-2)\), each with no global sections.

For \(H^1(Z,\Omega^1_Z(-2Y))\), the only potentially nonzero summand is

\[
H^0(X,\Omega^1_X\otimes A^{-2d})
\otimes H^1(\mathbf P^1,\mathcal O(-2md)).
\]

It is zero by (4.1), since \(2d\ge2p(p-1)>p\), including \(p=2,d=2\). Thus

\[
H^1(Z,\Omega^1_Z(-2Y))=0.
\tag{5.3}
\]

The divisor sequences

\[
0\to\mathcal O_Z(-(j+1)Y)\to\mathcal O_Z(-jY)
\to\mathcal O_Y(-jY)\to0
\]

and (5.1) imply

\[
H^1(Y,\mathcal O_Y(-Y))
=H^1(Y,\mathcal O_Y(-2Y))=0.
\tag{5.4}
\]

Their zeroth cohomology groups also vanish by ampleness. Restriction of \(\Omega^1_Z(-Y)\), using (5.2)–(5.3), gives

\[
H^0\bigl(Y,\Omega^1_Z|_Y\otimes\mathcal O_Y(-Y)\bigr)=0
\tag{5.5}
\]

and an injection

\[
H^1(Z,\Omega^1_Z(-Y))
\hookrightarrow
H^1\bigl(Y,\Omega^1_Z|_Y\otimes\mathcal O_Y(-Y)\bigr).
\tag{5.6}
\]

The twisted conormal sequence is

\[
0\to\mathcal O_Y(-2Y)
\to\Omega^1_Z|_Y\otimes\mathcal O_Y(-Y)
\to\Omega^1_Y\otimes\mathcal O_Y(-Y)\to0.
\]

Combining (5.4)–(5.6) proves both

\[
H^0(Y,\Omega^1_Y(-Y))=0
\tag{5.7}
\]

and the injectivity of the ordinary restriction map

\[
H^1(Z,\Omega^1_Z(-Y))
\longrightarrow H^1(Y,\Omega^1_Y(-Y)).
\tag{5.8}
\]

Notice that this argument requires the vanishing of \(H^1(Z,\Omega^1_Z(-2Y))\), not the potentially false vanishing of \(H^1(Z,\Omega^1_Z(-Y))\).

## 6. The relative de Rham complex and its differential

Let \(i:Y\hookrightarrow Z\) and let

\[
\mathcal K^\bullet
=\ker\bigl(\Omega^\bullet_Z\longrightarrow i_*\Omega^\bullet_Y\bigr).
\]

Pullback commutes with the exterior differential, so this is a complex of sheaves of \(k\)-vector spaces. Since \(Y\) is a smooth divisor, pullback is surjective in every degree and

\[
\mathcal K^a=\Omega^a_Z(\log Y)(-Y),\qquad
\mathcal K^0=\mathcal O_Z(-Y).
\tag{6.1}
\]

For \(a\ge1\), there is an exact sequence

\[
0\to\Omega^a_Z(-Y)\to\mathcal K^a
\xrightarrow{\mathrm{res}}i_*\Omega^{a-1}_Y(-Y)\to0.
\tag{6.2}
\]

To verify (6.1)–(6.2), choose smooth local coordinates \(u,x_1,x_2\) with \(Y=(u=0)\). The kernel is generated by forms containing \(du\), together with \(u\) times forms not containing \(du\). The quotient by \(u\Omega^a_Z\) sends

\[
du\wedge\beta
\longmapsto (u\bmod u^2)\otimes i^*\beta.
\tag{6.3}
\]

This is precisely the right-hand term of (6.2), and the description respects changes of the local equation.

Use the convergent spectral sequence

\[
E_1^{a,b}=H^b(Z,\mathcal K^a)
\Longrightarrow\mathbb H^{a+b}(Z,\mathcal K^\bullet).
\tag{6.4}
\]

Two terms on its total-degree-two diagonal vanish immediately:

\[
E_1^{0,2}=H^2(Z,\mathcal O_Z(-Y))=0,
\qquad E_1^{2,0}=H^0(Z,\mathcal K^2)=0.
\tag{6.5}
\]

The first is (5.1). For the second, use (6.2), (5.2), and (5.7). For the remaining term, (6.2) with \(a=1\), the vanishing of \(H^0(Y,\mathcal O_Y(-Y))\), and (5.4) give an isomorphism

\[
H^1(Z,\Omega^1_Z(-Y))
\xrightarrow{\sim}H^1(Z,\mathcal K^1).
\tag{6.6}
\]

We now check the first differential rather than discard this term. Consider

\[
H^1(Z,\Omega^1_Z(-Y))
\xrightarrow{\ (6.6)\ }
H^1(Z,\mathcal K^1)
\xrightarrow{d_1}
H^1(Z,\mathcal K^2)
\xrightarrow{\mathrm{res}}
H^1(Y,\Omega^1_Y(-Y)).
\tag{6.7}
\]

This composite is the restriction map in (5.8), up to a harmless global sign convention. Indeed, a local section of \(\Omega^1_Z(-Y)\) has the form \(u\alpha\), and

\[
d(u\alpha)=du\wedge\alpha+u\,d\alpha.
\]

The residue (6.3) is \((u\bmod u^2)\otimes i^*\alpha\), exactly ordinary restriction to \(\Omega^1_Y(-Y)\). This verification also shows why no division by \(d\) or by the characteristic occurs.

Since (5.8) is injective and (6.6) is an isomorphism, the differential

\[
d_1:E_1^{1,1}\longrightarrow E_1^{2,1}
\]

is injective. Therefore \(E_2^{1,1}=0\). Together with (6.5), every total-degree-two term is zero at \(E_2\), and hence at \(E_\infty\). The bounded first-quadrant filtration gives

\[
\boxed{\mathbb H^2(Z,\mathcal K^\bullet)=0.}
\tag{6.8}
\]

This is the step that also covers \(p=2,d=2\). At that endpoint, (4.5) contains the subline \(L^2\subset\Omega^1_S\), so a purported general proof using \(H^0(S,\Omega^1_S\otimes L^{-2})=0\) would be invalid. Our argument uses only the valid twist \(2d=4>2\) and kills the possible \(E_1^{1,1}\) contribution by its differential.

For clarity, the same calculations give \(\mathbb H^1(Z,\mathcal K^\bullet)=0\): its two possible \(E_1\)-terms are \(H^1(Z,\mathcal O_Z(-Y))=0\) and \(H^0(Z,\mathcal K^1)=0\). Thus restriction is an isomorphism on \(H^1_{\mathrm{dR}}\) and injective on \(H^2_{\mathrm{dR}}\). The argument has not asserted degeneration of either the Hodge or conjugate spectral sequence.

## 7. Passing to the full integral crystalline cokernel

Define the perfect \(W\)-complex

\[
\mathsf R
=\operatorname{Cone}\bigl(\mathsf C(Z)\longrightarrow\mathsf C(Y)\bigr).
\]

The naturality of (2.1), and the short exact sequence of de Rham complexes defining \(\mathcal K^\bullet\), give

\[
\mathsf R\otimes_W^{\mathbf L}k
\simeq
\operatorname{Cone}\bigl(R\Gamma(Z,\Omega^\bullet_Z)
\to R\Gamma(Y,\Omega^\bullet_Y)\bigr)
\simeq R\Gamma(Z,\mathcal K^\bullet)[1].
\tag{7.1}
\]

By (6.8),

\[
H^1(\mathsf R\otimes_W^{\mathbf L}k)=0.
\tag{7.2}
\]

Apply cohomology to the reduction triangle

\[
\mathsf R\xrightarrow{p}\mathsf R
\longrightarrow\mathsf R\otimes_W^{\mathbf L}k
\longrightarrow\mathsf R[1].
\]

Its exact sequence shows that multiplication by \(p\) on \(H^2(\mathsf R)\) is injective, because the preceding group is the zero group in (7.2). Since \(W\) is a discrete valuation ring with uniformizer \(p\), every nonzero torsion element in a finite \(W\)-module generates a nonzero element killed by \(p\) after multiplication by a suitable power of \(p\). Thus

\[
H^2(\mathsf R)\text{ is torsion-free.}
\tag{7.3}
\]

The long exact cohomology sequence of the defining cone contains

\[
H^2_{\mathrm{cris}}(Z/W)
\longrightarrow H^2_{\mathrm{cris}}(Y/W)
\longrightarrow H^2(\mathsf R).
\]

Exactness induces an injection of the **full** cokernel

\[
\operatorname{coker}\bigl(H^2_{\mathrm{cris}}(Z/W)
\to H^2_{\mathrm{cris}}(Y/W)\bigr)
\hookrightarrow H^2(\mathsf R).
\tag{7.4}
\]

A submodule of a torsion-free module is torsion-free. This proves the assigned assertion for every smooth member and every \(d\ge p^2-p\).

For the additional injectivity stated at the start, the same reduction sequence shows \(H^1(\mathsf R)/p=0\). This module is finitely generated because \(\mathsf R\) is perfect, so Nakayama's lemma gives \(H^1(\mathsf R)=0\). The cone sequence then makes (1.1) injective. Its cokernel is finitely generated and torsion-free over the DVR \(W\), hence finite free. In particular, restriction identifies the complete torsion submodules, including every \(p^n\)-torsion layer. No comparison of dimensions of \(p\)-torsion alone has been substituted for (7.4).

## 8. Dependency boundary and source locators

The proof is conditional on precisely the geometric data granted by packet §2; it does not independently reconstruct the existence, smoothness, very ampleness, or root-section choices that the packet grants. The extension and branch identities are used as given. The needed cohomology and differential estimates are proved in §§3–6.

**[BO]** P. Berthelot and A. Ogus, *Notes on Crystalline Cohomology*, Princeton University Press, 1978: Corollary 7.9, printed p. 7.15 (PDF page 150); Theorem 7.24.2–3, printed pp. 7-31–7-32 (PDF pages 166–167). Actual local source identity, SHA-256, inspected excerpts, and page-render hashes are recorded in the companion exposure record.

**[SP1]** The Stacks Project, [§30.8, Cohomology of projective space](https://stacks.math.columbia.edu/tag/01XS), especially Lemma 30.8.4, the projective-bundle direct-image formula in the quotient convention. The \(\mathbf P^1\) line-bundle cohomology is also contained in Lemma 30.8.1.

**[SP2]** The Stacks Project, [Lemma 33.29.1, Tag 0BED](https://stacks.math.columbia.edu/tag/0BED), coherent Künneth over a field.

**[SP3]** The Stacks Project, [§37.63, Tag 06BB](https://stacks.math.columbia.edu/tag/06BB), especially item (2), conormal differentials and left exactness when the immersed scheme is smooth over the base.

**[SP4]** The Stacks Project, [§12.25, Tag 012X](https://stacks.math.columbia.edu/tag/012X), Lemmas 12.25.1 and 12.25.3, the terms and convergence of double-complex spectral sequences. [§20.25, Tag 01FP](https://stacks.math.columbia.edu/tag/01FP), Lemma 20.25.2, was also consulted for the acyclic-cover realization of hypercohomology; it is used in the category of sheaves of \(k\)-vector spaces.

The permitted Nakkajima–Yobuko source was not opened and rational crystalline weak Lefschetz was not used. No candidate or project-proof source was consulted. The exact, broader exposure trail, including incidental search snippets and one irrelevant Berthelot–Ogus search hit, is disclosed separately.

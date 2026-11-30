# VOL_III_D_SCHEMES — Paper XII — preserved statement-only reconstruction

**Worker:** fresh statement-only reconstruction worker, `discriminant_blind`.

**Model and mode:** GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed by the runtime.

**Reconstruction date:** 29 November 2026. Preparation clock reading: 2026-11-29 22:26:06 UTC. The separate preservation manifest records the completed file's sealing time and SHA-256 digest.

## 0. Scope, exposure, and status of the inputs

I read only the supplied `VOL_III_D_SCHEMES_12_statement_only_packet.md` before constructing this record. I have not opened the target manuscript, `source/returns`, source-auditor proofs, or any existing generated proof. I have not consulted an external proof or source page. The integral discriminant theorem and its normalization, degree, covariance, arbitrary-base-change property, and field-valued vanishing criterion are **granted known inputs**, exactly as stated in the packet. The computations and arguments below are my independent reconstruction from those inputs. This is a private verification event, not a claim of originality or of priority for any theorem.

The principal conclusions reconstructed below are:

1. Statement A is correct with the positive exponent `(det E)^w` for the specified quotient convention and with the stated nonzero-fibre hypothesis in the reverse smoothness implication.
2. Statement B is correct, including over arbitrary base rings and without a section of the cubic family.
3. The stated conic and cubic calculations are correct.
4. The degree-one statement must be treated as a separate conventional extension of the discriminant, not as a consequence of inserting `d=1` into formulas whose stated domain is `d>=2`.

These are provisional conclusions of the reconstruction. A separately written audit will revisit every assertion after this original file is preserved. This original will not be retrospectively altered to agree with that audit.

## 1. Conventions and exponents

All rings are commutative with identity. Put

\[
P=\mathbf P(E)=\operatorname{Proj}(\operatorname{Sym}E),\qquad
\pi:P\longrightarrow S,
\]

with the tautological **quotient** `pi^* E -> O_P(1)`. The rank of `E` is the constant integer `N>=1`, and `d>=2`. We write

\[
a=\frac{(d-1)^N-(-1)^N}{d},\qquad
D=N(d-1)^{N-1},\qquad
w=d(d-1)^{N-1}.
\]

The numerator defining `a` is divisible by `d`, since `d-1` is congruent to `-1` modulo `d`. For the present range, `D` and `w` are positive. The integral polynomial `Disc` has coefficient degree `D`, so

\[
\operatorname{Disc}(u f)=u^D\operatorname{Disc}(f)
\]

over any coefficient ring. Its granted covariance is

\[
\operatorname{Disc}(f\circ G)
=\det(G)^w\operatorname{Disc}(f).
\]

Only invertible `G` are needed to glue coordinate descriptions. The granted polynomial identity for all matrices is stronger than needed for that purpose.

## 2. The equation and the elementary regularity issue

Let `phi:M -> Sym^d E` be any morphism from an invertible sheaf. Evaluation gives

\[
\pi^*M\longrightarrow\pi^*\operatorname{Sym}^dE
\longrightarrow\mathcal O_P(d).
\]

Thus the equation is a section of `O_P(d) tensor pi^* M^{-1}`, and its ideal is the image of

\[
\mathcal O_P(-d)\otimes\pi^*M\longrightarrow\mathcal O_P.
\tag{2.1}
\]

The equation locus `X` is defined by that image. This definition does not require injectivity. In contrast, to use (2.1) as a short exact sequence on the left one must prove regularity of the equation.

### 2.1. Nonzero fibres and split inclusions

On an affine open where `E` and `M` are framed, write `phi(m)=f(e_1,...,e_N)`. The coefficients of `f` are the coordinates of a vector in the finite free module `Sym^d E`. Every fibre form is nonzero if and only if these coefficients generate the unit ideal. Indeed, an ideal contained in no prime ideal is the unit ideal. Equivalently, near every point at least one coefficient is a unit. Projecting onto that coefficient and rescaling gives a local retraction of `phi`. Therefore the nonzero-fibre condition is equivalent to an invertible subbundle inclusion, including over rings with nilpotents.

### 2.2. A module-valued primitive-polynomial lemma

**Lemma.** Let `A` be a ring, let `f` be a polynomial in finitely many variables whose coefficients generate `A`, and let `Q` be any `A`-module. Multiplication by `f` on `Q[T_1,...,T_r]` is injective.

**Proof in one variable.** Suppose that some nonzero polynomial `h` with coefficients in `Q` is annihilated by `f`. Among all such nonzero polynomials choose one of least degree, say `m`, with leading coefficient `b!=0`. Write `f=sum_{i=0}^n a_i T^i`. The leading coefficient equation gives `a_n b=0`. The polynomial `a_n h` is also killed by `f` and has degree less than `m`, unless it is zero. Minimality therefore implies `a_n h=0`.

Proceed downward. If `a_j h=0` for all `j>i`, then the highest potentially nonzero coefficient of `fh` gives `a_i b=0`. Again `a_i h` is killed by `f` and has degree less than `m`; hence `a_i h=0`. Consequently every `a_i` annihilates `b`. A linear combination of the `a_i` is `1`, so `b=0`, a contradiction.

For several variables, apply a Kronecker substitution `T_j -> T^{B^{j-1}}`, choosing `B` larger than every relevant coordinate exponent in the finite supports of `f`, `h`, and their possible products. Distinct relevant monomials remain distinct. The substituted `f` has the same coefficients and is primitive; the substituted `h` is nonzero. Their product is zero, contradicting the one-variable argument. This proves the lemma.

### 2.3. Consequences for the hypersurface

On a standard projective chart `X_j!=0`, dehomogenizing a degree-`d` homogeneous polynomial does not merge distinct monomials: the exponent of `X_j` is determined by the other exponents and the fixed total degree. The dehomogenized equation `F` therefore has the same coefficient set. Under the subbundle hypothesis it is primitive.

The lemma, first with `Q=A`, proves that `F` is a non-zero-divisor in the affine polynomial algebra. Hence `X` is an effective Cartier divisor in `P`, and (2.1) is injective. Applying the lemma to every `Q` gives universal injectivity of

\[
0\longrightarrow A[T_1,\ldots,T_{N-1}]
\xrightarrow{\,F\,} A[T_1,\ldots,T_{N-1}]
\longrightarrow A[T_1,\ldots,T_{N-1}]/(F)
\longrightarrow0.
\]

The two polynomial-algebra terms are flat over `A`. The resulting `Tor_1^A` calculation shows that the quotient is flat over `A`. Thus `X -> S` is flat and locally of finite presentation, and the Cartier assertion remains true after arbitrary base change. These arguments need no noetherian hypothesis.

This flatness proof is useful for understanding the family, but the forward smoothness implication in Statement A will also have a direct local Jacobian proof.

## 3. Statement A: construction, determinant sign, and base change

Set

\[
\mathcal D=M^{-D}\otimes(\det E)^w.
\]

Choose frames `m` for `M` and `e_1,...,e_N` for `E` on an open set. Let `f` be the representing homogeneous form, so `phi(m)=f(e_1,...,e_N)`. In the frame

\[
b=m^{-D}\otimes(e_1\wedge\cdots\wedge e_N)^w
\]

of `D`, define the candidate section by the scalar `Disc(f)`.

To check gluing without concealing the determinant sign, put the basis vectors in a column and write a change of frames as

\[
e'=G e,\qquad m'=u m,
\]

where `G` is invertible and `u` is a unit. Expressed in the new basis, the same morphism has representing form

\[
f'(T)=u f(G^{-1}T).
\]

Consequently

\[
\operatorname{Disc}(f')
=u^D\det(G)^{-w}\operatorname{Disc}(f).
\tag{3.1}
\]

On the other hand the frame of `D` changes by

\[
b'=u^{-D}\det(G)^w b.
\tag{3.2}
\]

Multiplying (3.1) and (3.2) proves invariance. The positive power of `det E` is therefore forced by the quotient convention and the stated definition of `phi`. No dual determinant occurs here.

These local sections glue uniquely to a canonical section

\[
\delta_\phi\in\Gamma(S,M^{-D}\otimes(\det E)^w).
\]

The construction uses a universal integral polynomial in the coefficients. Pullback of `E`, `M`, and `phi` pulls back those coefficients and the displayed frame. The granted coefficient-ring functoriality of `Disc` gives

\[
\delta_{g^*\phi}=g^*\delta_\phi
\]

for every morphism `g:S' -> S`. This establishes arbitrary base change, including nonflat base change and changes to residue characteristic dividing `d`.

The construction is valid for every morphism `phi`, including the zero morphism. The subbundle condition is used only for the indicated geometric assertions and for regularity of the equation.

## 4. Statement A: the exact smoothness scope

### 4.1. The field criterion and the projective Jacobian

Let `k` be a field and let `f` be a nonzero homogeneous form of degree `d`. For `N>=2`, its hypersurface is smooth over `k` if and only if there is no geometric projective point at which `f` and all homogeneous partial derivatives vanish.

Here is the relevant local argument, with its characteristic issue explicit. On the chart `X_j=1`, put `F=f|_{X_j=1}`. For `i!=j`, the derivative of `F` with respect to the corresponding affine coordinate is the dehomogenization of `partial_i f`. Euler's identity is

\[
\sum_{i=1}^N X_i\partial_i f=d f.
\tag{4.1}
\]

At a point of `f=0` with `X_j!=0`, if every partial with `i!=j` vanishes, (4.1) says that `X_j partial_j f=0`; hence the remaining partial vanishes as well. This uses invertibility of `X_j`, **not invertibility of `d`**. Conversely, vanishing of every homogeneous partial implies vanishing of every affine partial.

Over a geometric residue field, a nonzero affine hypersurface equation has local dimension `N-2`. If all affine partials vanish, its Zariski cotangent space at a rational geometric point has dimension `N-1`; it is not smooth. If some partial is nonzero, the one-equation Jacobian presentation is smooth of relative dimension `N-2`. This proves the claimed criterion, including over imperfect ground fields by testing after algebraic closure.

A common zero over an arbitrary extension field is equivalent here to nonemptiness of a finite-type projective zero scheme. A nonempty affine chart of that scheme has a closed point with finite residue extension. Thus the packet's formulation using a finite extension is equivalent to the geometric-point formulation used above.

For `N=1`, a nonzero form is `cX^d`; its projective equation locus is empty, and the granted discriminant is `c!=0`. This case is handled separately rather than forcing the preceding dimension count to apply.

### 4.2. Unit discriminant implies smoothness over an arbitrary scheme

Suppose `delta_phi` generates its invertible sheaf everywhere. Its image in every residue field is nonzero. The granted field-valued discriminant criterion therefore excludes every common geometric projective zero of the form and its partials.

For `N>=2`, consider any point `x` of `X`, and work in a projective affine chart over an affine base neighbourhood. The preceding Euler-identity argument shows that some affine partial derivative of the local equation has nonzero image in `kappa(x)`. Localizing where that partial is a unit produces a standard smooth presentation

\[
\big(A[T_1,\ldots,T_{N-1}]/(F)\big)_g
\]

with a one-by-one Jacobian minor invertible. Thus `X -> S` is smooth near `x`. Since every point is covered, the morphism is smooth.

For `N=1`, unit discriminant means that the local scalar `c` is a unit, so the equation locus is empty, which is smooth over `S`.

This direction in fact does not require the subbundle hypothesis as an additional assumption: a unit discriminant already excludes a zero fibre form, because the homogeneous coefficient polynomial has positive degree.

### 4.3. Smoothness implies unit discriminant under the subbundle hypothesis

Now suppose `phi` is a subbundle inclusion and `X -> S` is smooth. Each residue-field form is nonzero. Smoothness is preserved by every field extension. A vanishing residue of `delta_phi` would, by the granted discriminant criterion, give a finite-extension projective point at which the form and all partials vanish. The nonzero-form hypersurface Jacobian argument shows that this point is not smooth, contradicting base change of the smooth family. Hence every residue of `delta_phi` is nonzero.

A section of an invertible sheaf generates at a point exactly when its scalar in a local frame is a unit in the local ring, equivalently when its image in the residue field is nonzero. Therefore `delta_phi` generates everywhere.

Combining the two directions gives the requested equivalence. All local arguments are valid over arbitrary rings. In particular, neither a noetherian condition nor an inversion of `d` has entered the proof.

### 4.4. Why the nonzero-fibre qualification cannot be suppressed

Take a nonempty base, for example the spectrum of a field, and let `phi=0`. Then `X=P(E)`, a smooth projective bundle. Since `D>0`, `Disc(0)=0`, so `delta_phi=0` cannot generate its line. The failed implication is precisely the converse just proved under the subbundle hypothesis: smoothness of the zero equation locus does not give a unit discriminant.

The issue is not a subtle distinction between geometric and rational points. The zero equation has ceased to be a hypersurface of the expected relative codimension, so the nonzero-form Jacobian singularity argument is inapplicable.

## 5. The projective cohomology needed for plane cubics

This section checks the cohomological range directly over an arbitrary ring, rather than importing a field-only calculation.

Let `A` be any ring and let `P_A^r=Proj A[X_0,...,X_r]`, with `r>=1`. Cover it by the standard affine opens `D_+(X_i)`. All finite intersections are affine, so the Čech complex computes the cohomology of the quasi-coherent sheaf `O(n)`.

On an intersection indexed by a nonempty set `J`, its sections are the homogeneous Laurent polynomials of total degree `n` in which negative exponents are allowed only for indices in `J`. Decompose the Čech complex by the Laurent monomials `X^alpha`, where `sum alpha_i=n` and `alpha_i` are integers. Put

\[
I_-(\alpha)=\{[external-host-path]<0\}.
\]

For a fixed `alpha`, the contributing intersections are precisely the nonempty `J` containing `I_-(alpha)`.

* If `I_-(alpha)` is empty, the ordinary simplex cochain complex contributes one copy of `A` in degree zero and no higher cohomology.
* If `I_-(alpha)` is nonempty and proper, the complex is exact: adjoining or removing a fixed vertex outside `I_-(alpha)` gives the usual contracting homotopy, with the Čech signs.
* If all indices lie in `I_-(alpha)`, the monomial appears only on the full intersection, in degree `r`, giving one copy of `A` there.

The monomial decomposition and these contractions are valid over every ring; no division is involved. Thus

\[
H^i(\mathbf P_A^r,\mathcal O(n))=0\quad(0<i<r),
\]

`H^0` has the usual nonnegative-exponent monomial basis, and `H^r` has the all-negative-exponent Laurent monomial basis of total degree `n`. In particular, for the specific rank-three calculation,

\[
H^0(\mathbf P_A^2,\mathcal O)=A,
\qquad H^i(\mathbf P_A^2,\mathcal O)=0\quad(i>0),
\]

and

\[
H^0(\mathbf P_A^2,\mathcal O(-3))
=H^1(\mathbf P_A^2,\mathcal O(-3))=0.
\tag{5.1}
\]

The only nonzero cohomology of `O(-3)` is in degree two, with local basis `(X_0 X_1 X_2)^{-1}`. Only (5.1) is needed to prove `p_* O_X=O_S`. The rank-three assumption is essential to that use of `H^1`: on `P^1`, `H^1(O(-d))` does not generally vanish when `d>=2`.

Because these calculations use explicit complexes of free `A`-modules and the indicated contractions, the relevant cohomology identifications and vanishings are compatible with arbitrary changes of `A`. Local trivializations of a projective bundle reduce the required direct-image statements to these calculations.

## 6. Statement B: connectedness and the Hodge line

Now put `N=d=3`, retain the subbundle hypothesis, let `i:X -> P(E)` be the closed immersion, and write `p=pi i`. By Section 2 there is a short exact sequence

\[
0\longrightarrow\mathcal O_P(-3)\otimes\pi^*M
\longrightarrow\mathcal O_P
\longrightarrow i_*\mathcal O_X
\longrightarrow0.
\tag{6.1}
\]

On each affine base open trivializing `E` and `M`, apply (5.1). The first and the first-higher direct images of the left term in (6.1) vanish. Since `pi_* O_P=O_S`, the natural unit map gives a canonical isomorphism

\[
\mathcal O_S\xrightarrow{\sim}p_*\mathcal O_X.
\tag{6.2}
\]

This statement does not require smoothness. It holds for every cubic subbundle equation and remains true after arbitrary base change. In particular, it is not obtained by merely asserting that a smooth cubic is geometrically connected; it follows from a relative cohomology calculation with the correct vanishing range.

### 6.1. Adjunction with the quotient-convention determinant

Assume now that `p` is smooth. A nonzero plane cubic over an algebraic closure is a nonempty divisor of dimension one; hence this smooth morphism has relative dimension one. The Euler sequence for the specified quotient convention is

\[
0\longrightarrow\Omega^1_{P/S}(1)
\longrightarrow\pi^*E
\longrightarrow\mathcal O_P(1)
\longrightarrow0.
\]

Taking determinants, remembering that `Omega^1_{P/S}` has rank two, gives

\[
\det\Omega^1_{P/S}
\simeq\mathcal O_P(-3)\otimes\pi^*\det E.
\tag{6.3}
\]

Since the equation is a Cartier divisor,

\[
I/I^2\simeq\mathcal O_X(-3)\otimes p^*M.
\tag{6.4}
\]

Smoothness makes the conormal sequence a short exact sequence of locally free sheaves:

\[
0\longrightarrow I/I^2
\longrightarrow\Omega^1_{P/S}|_X
\longrightarrow\Omega^1_{X/S}
\longrightarrow0.
\]

Indeed, locally one affine partial is a unit, so the conormal inclusion is a split rank-one inclusion. Taking determinants and using (6.3)–(6.4) gives the canonical adjunction isomorphism

\[
\Omega^1_{X/S}
\simeq p^*(\det E\otimes M^{-1}).
\tag{6.5}
\]

For comparison, the same calculation for a smooth degree-`d` hypersurface in rank `N` yields

\[
\omega_{X/S}\simeq
\mathcal O_X(d-N)\otimes p^*(\det E\otimes M^{-1});
\]

the cancellation of the projective twist in (6.5) uses `d=N=3`.

### 6.2. Pushforward and canonicity

Put `B=det E tensor M^{-1}`. The projection formula for an invertible sheaf follows locally by trivializing it, so it requires no noetherian or extra cohomology-and-base-change hypothesis here. Equations (6.2) and (6.5) give

\[
\Lambda:=p_*\Omega^1_{X/S}
\simeq p_*p^*B
\simeq B\otimes p_*\mathcal O_X
\simeq B.
\tag{6.6}
\]

Thus `Lambda` is invertible, canonically identified with `det E tensor M^{-1}`. The canonicity is relative to the given embedded equation data; it is the composition of the Euler/conormal determinant identifications, the projection formula, and the canonical unit map (6.2).

For ternary cubics the exponents are

\[
D=3\cdot2^2=12,
\qquad w=3\cdot2^2=12.
\]

Hence

\[
M^{-12}\otimes(\det E)^{12}
\simeq(\det E\otimes M^{-1})^{12}
\simeq\Lambda^{12}.
\tag{6.7}
\]

This identifies the discriminant line itself, not merely its class in a numerical group.

### 6.3. Descent in the filtered case; no section is needed

Suppose the filtration has specified successive invertible quotients `O_S`, `L^2`, and `L^3`. Multiplicativity of determinant in each short exact sequence gives

\[
\det E\simeq L^5.
\tag{6.8}
\]

No splitting of the filtration is required. Suppose also that a specified isomorphism

\[
\theta:\Omega^1_{X/S}\xrightarrow{\sim}p^*L^{-1}
\tag{6.9}
\]

is given. Combining (6.5) and (6.9) produces an isomorphism `p^*B -> p^*L^{-1}`. Push it forward. The projection formula and (6.2) turn it into an isomorphism

\[
B\xrightarrow{\sim}L^{-1}.
\]

Equivalently, for invertible sheaves `B` and `C` on `S`,

\[
\operatorname{Hom}_X(p^*B,p^*C)
\simeq\operatorname{Hom}_S(B,C)
\]

when `p_*O_X=O_S`, by adjunction and the projection formula. Thus the isomorphism descends, rather than merely implying equality after pullback. Pushing forward its inverse shows that the descended morphism is an isomorphism. There is no need to choose or assume a section of `p`.

Using (6.8) now gives

\[
L^5\otimes M^{-1}\simeq L^{-1},
\qquad M\simeq L^6,
\]

and consequently

\[
\Lambda\simeq L^{-1},
\qquad M^{-12}\otimes(\det E)^{12}\simeq L^{-12}.
\]

The adjective “canonical” in these consequences is relative to the specified quotient identifications and to the specified isomorphism `theta`. Without those identifications one obtains the corresponding isomorphism classes.

The “in particular” clause naturally retains the smoothness hypothesis. Even if it were read as specifying only (6.9) in the cubic subbundle situation, it would not introduce a counterexample: (6.9) itself forces smoothness. On an affine plane chart the presentation is

\[
\mathcal O_X\xrightarrow{(F_x,F_y)}\mathcal O_X^2
\longrightarrow\Omega^1_{X/S}\longrightarrow0.
\]

If the last sheaf is invertible, locally the surjection onto it splits and its kernel is free of rank one. The displayed derivative vector generates that kernel. Its coefficient in a generator of the kernel must therefore be a unit. A split rank-one summand of a free rank-two module is generated by a unimodular vector, so at least one of `F_x,F_y` is a unit locally. This is the standard smooth presentation criterion. Thus the additional isomorphism has enough force to recover the needed smoothness in this particular one-equation, two-variable setting.

## 7. Supporting calculation: the integral ternary quadratic

Let

\[
q=ax^2+by^2+cz^2+u xy+v xz+t yz.
\]

Its three partial derivatives are the linear forms with coefficient matrix

\[
H=\begin{pmatrix}
2a&u&v\\
u&2b&t\\
v&t&2c
\end{pmatrix}.
\]

With the stated resultant normalization, the resultant of three linear forms is their determinant. Direct expansion gives

\[
\det H
=8abc-2at^2-2bv^2-2cu^2+2uvt.
\]

Here `N=3`, `d=2`, and

\[
a=\frac{1^3-(-1)^3}{2}=1.
\]

The granted integral theorem therefore divides this universal determinant by exactly `2`, in the integral coefficient ring, and yields

\[
\operatorname{Disc}(q)
=4abc-at^2-bv^2-cu^2+uvt.
\tag{7.1}
\]

The polynomial is primitive, as is also visible from the coefficients `-1` and `1`. The division precedes specialization; it is not a division operation performed in characteristic two.

Over `F_2`, take `q=x^2+yz`. Formula (7.1) specializes to `-1=1`. Its derivatives are `0,z,y`. Over **every** extension field `K/F_2`, a point at which all three derivatives vanish has `y=z=0`. If it also lies on the conic, then `x^2=0`, hence `x=0` because `K` is a field. There is no nonzero common zero over any extension. The conic is therefore smooth by the same chart/Jacobian argument as above. This is a geometric argument, not a count of `F_2`-rational points.

The resultant of the three partials is zero after specialization, since one partial is the zero form. Thus the specialized derivative resultant loses the nonvanishing information retained by the integral discriminant. This example directly checks why the universal integer division must be performed before reduction modulo a prime dividing `d`.

## 8. Supporting calculation: the ternary cubic degree diagnostic

Over `Q[lambda]`, let

\[
f=\lambda(x^3+y^3+z^3).
\]

The partials are `3 lambda x^2`, `3 lambda y^2`, and `3 lambda z^2`. The resultant of three quadrics has degree `2*2=4` in the coefficients of each argument. Normalization therefore gives

\[
\operatorname{Res}(3\lambda x^2,3\lambda y^2,3\lambda z^2)
=(3\lambda)^{4+4+4}=3^{12}\lambda^{12}.
\]

Here

\[
a=\frac{2^3-(-1)^3}{3}=3.
\]

Dividing by `3^3` gives

\[
\operatorname{Disc}\bigl(\lambda(x^3+y^3+z^3)\bigr)
=3^9\lambda^{12}.
\tag{8.1}
\]

The coefficient `3^9` is nonzero in `Q`. A coefficient polynomial of homogeneous degree six would restrict along this scaling line to a scalar multiple of `lambda^6`, whereas (8.1) has degree twelve. Thus (8.1) refutes the proposed degree `(d-1)N=6` for the normalized ternary-cubic discriminant. The correct degree is `N(d-1)^{N-1}=12`.

At `lambda=0`, the fibre form is zero. Accordingly, this family is used only to diagnose the degree of a polynomial in its coefficients. It is not used as a family satisfying the nonzero-fibre hypothesis, nor as an application of the biconditional in Statement A.

## 9. The twist correction and the small-rank boundaries

### 9.1. The negative ideal twist

The map in (2.1) is forced by the evaluation pairing. The assertion is mathematical and does not attempt to decide the appearance of an ambiguous source glyph. As a minimal test, on `P^1_k`,

\[
\operatorname{Hom}(\mathcal O(1),\mathcal O)
=H^0(\mathbf P^1_k,\mathcal O(-1))=0.
\]

So a positive twist cannot be substituted for the ideal's negative twist. The equality follows either from the standard two-chart calculation or from the absence of degree `-1` homogeneous polynomials. In general, a degree-`d` equation is a map `O(-d) -> O` after the coefficient line is trivialized.

### 9.2. Degree one

Degree one lies outside the granted theorem's stated range. For a nonzero-fibre map `M -> E`, the cokernel `Q` is locally free of rank `N-1`, and the equation locus is canonically `P(Q)`: the tautological line quotient of `E` must kill the image of `M`. If `N>=2`, it is a smooth relative hyperplane bundle of relative dimension `N-2`; if `N=1`, it is empty.

One may use the conventional constant invariant `Disc_1=1` for linear equations. In that convention the invariant is a canonical unit in the trivial line, consistent with smoothness of every nonzero linear hyperplane. This is a separate normalization statement. It is not justified by substituting `d=1` into the displayed `d>=2` exponents, and it should not be presented as retaining the stated common-zero detection property at the zero form.

In particular, for `N>=2` the zero form has all partials zero and has common projective zeros, while the constant invariant `1` does not vanish. For `N=1`, the granted unary formula is explicitly a `d>=2` statement; the packet does not prescribe an extension of that formula to degree one. There is no conflict in adopting a separate linear invariant, but the domain and normalization should remain explicit.

### 9.3. Rank one with degree at least two

When `N=1`, `P(E)` is canonically `S` and the tautological quotient identifies `O_P(1)` with `E`. The exponents are

\[
D=1,\qquad w=d,\qquad a=1.
\]

The discriminant line is `M^{-1} tensor E^d`, and the granted formula `Disc(cX^d)=c` identifies `delta_phi` with `phi` viewed as a section of that line. A subbundle inclusion between the two line bundles `M` and `E^d` is an isomorphism. The equation is therefore a unit, its zero locus is empty, and its discriminant is a generating section. All parts of Statement A are consistent at this endpoint.

## 10. Original reconstruction conclusion and dependencies

Subject to the granted integral discriminant theorem, the reconstructed proofs establish both main statements as written. The determinant sign, equation twist, coefficient degree, characteristic-two example, arbitrary-base-change assertion, and arbitrary-ring projective-cohomology range all withstand this reconstruction.

The smoothness scope is exact in the following useful sense: a unit discriminant always implies smoothness, while the reverse implication needs the nonzero-fibre hypothesis used to ensure a hypersurface of the expected codimension. The zero equation supplies an explicit counterexample without it.

The descent in the cubic statement is justified by the canonical identity `p_* O_X=O_S`, proved before smoothness is imposed. The resulting full faithfulness on pulled-back invertible sheaves explains why no section is needed. The equation-line conclusion `M=L^6` depends on the specified differential-line isomorphism as well as on the filtered determinant `det E=L^5`.

The only qualification attached in this original record is the domain/normalization qualification for degree one. No failure of Statements A or B has been found. The next record will independently revisit the arguments and computations and will explicitly record any correction discovered there.

### Attribution boundary

The packet attributes the integral discriminant theorem to Demazure and the formation theorem to Mordant, Definition and Proposition 6.2.7(1), and identifies the cubic statement as classical adjunction. These attributions are accepted as supplied; I have not independently opened or checked those sources. I do not supply invented bibliographic particulars. No proof below should be presented as an independent new theorem or as a verification of the contents of an unseen cited publication.

# Source-aware comparison of the sealed reconstruction with manuscript XIX

## 1. Identity, chronology, and verdict

This is a separate post-seal audit by `/root/coinduction_blind`, the
same-model GPT-6 Astra worker in ChatGPT Pro mode identified in the
original exposure record. The runtime developer identity is GPT-6 Astra
Pro; a numerical effort setting is not exposed. This is not human,
different-model, or formal proof-checker verification.

The statement-only original and its exposure/administrative records
were sealed at **2026-11-30 07:10:05 UTC**. The parent subsequently
confirmed their inclusion in checkpoint 21 and authorized inspection
of precisely the target manuscript and its bibliography. The clock
read immediately before the first target-content read was
**2026-11-30 07:14:12 UTC**. No target proof had been read before the
original was sealed. The sealed original and its three companion
files have not been altered during this audit.

The inspected target is the following fixed version:

| Item | SHA-256 |
|---|---|
| `VOL_III_D_SCHEMES_19_equivariant_cohomology.tex` | `0e332da7eca58b0c50930c7ab4cfc09e97c7b3300cd1624ee665afad6be8919b` |
| `VOL_III_D_SCHEMES_19_references.bib` | `1f86f68706688fd32f6f2e415fc1e8a6d88464da55803557861da462d958ff9a` |
| Sealed statement-only original | `3efdb63e49ca056f15f8ada5ff0b6c171d91a5a12a67d76dd2c6329636ac86c3` |
| Sealed original manifest | `785e00dbe598effaec8afeca42142484e747791e81965b0b7598d3a132e7cc18` |

The two target hashes were checked against the authorized values.
The complete manuscript and bibliography were read. A first large
tool response was truncated in its presentation; subsequent scoped
reads supplied all omitted proof sections, and the proof overview
and essential-image section were also read separately. No other
source solution, audit record, proof file, external publication,
website, or Library item was read.

**Verdict:** the proofs of A–E and their substantive auxiliary results
are sound under the stated hypotheses. The target's truncation-telescope
argument is valid and provides a different, complete route to the
arbitrary-first-argument conclusion from the sealed original's complete
filtration by target degree. The canonical maps, infinite products,
Hom-cone sign, augmented contraction, and bounded essential-image sign
all check. No post-exposure correction to the sealed original was
identified.

One **minor exposition correction** is needed in the constant
one-object example: its final sentence says that this example explains
why the homotopy sign cannot be discarded. In fact that example does
not detect the odd-degree homotopy signs. The signed formula and the
general proof remain correct. Section 10 below states the exact issue,
the minimal repair, and a completely calculated nonconstant example
that does detect the sign.

All references to target labels below refer only to the fixed manuscript
hash recorded above. No central or target file was edited by this worker.

## 2. Coverage of the full proof

| Target result or argument | Sealed-original counterpart | Audit disposition |
|---|---|---|
| `lemma-exact-nerves`: abelian category, exact U, nerves, coproducts and filtered colimits | Original 2.5 and 3.1; the target adds the colimit facts needed for its own telescope route | Valid; colimit creation follows from preservation by inverse images |
| `lemma-coinduction`: last-edge evaluation, action, adjunction | Original 2.1–2.2 | Valid, including repeated vertices and use of the actual mate |
| `lemma-injectives`: enough injectives, underlying injectivity, adjoint criterion | Original 1.2 and 2.5 | Valid; the converse adjoint criterion uses enough injectives in A_0 |
| `lemma-contraction`: augmented signed contraction | Original 2.3–2.4 | Valid in every degree, including -1 |
| `example-point` | No corresponding example in the sealed original | Displayed contraction valid; final sign-necessity inference needs rephrasing |
| `lemma-evaluation-adjoints` | Original 3.2 and 3.4 | Both adjunction directions and finite-product qualification valid |
| `proposition-first-resolution` | Original 3.3 and 4.1 | Valid relative source resolution and signed Hom identification |
| `proposition-second-resolution` | Original 3.5 and 4.1 | Valid globally injective target resolution for injective I |
| `corollary-Ext` | Original 4.1 | Valid consequence of the actual augmentation identifications |
| `lemma-relative-comparison` | Original 6 uses direct resolutions instead | Valid bounded-above/bounded-below Ext-to-complex criterion |
| `lemma-derived-limit` | Original 4.2 | Valid unbounded derived-limit model; sign conventions are equivalent |
| `lemma-mixed-model` | Original 5.1–5.2 | Valid objectwise invariance; no compatible levelwise homotopies presumed |
| `proposition-mixed-bounded` | Original 5.3 proves the stronger arbitrary-E case directly | Valid finite-diagonal proof with its stated bound |
| `lemma-telescope` | Original 1.1, 5.3, and 6 use a different completion argument | Valid; the contravariant Hom-cone sign was calculated explicitly |
| `proposition-unbounded-first` | Original 5.3–5.4 and 6 | Valid preservation of all three canonical maps under homotopy inverse limits |
| Theorem B full faithfulness and Theorem C spectral sequence | Original 6.3 and 7 | Valid, with the claimed range and differential sign |
| `lemma-essential-image`, Theorem D | Original 1.3 and 8 | Valid; the positive connecting map uses off-diagonal differential -g |
| `lemma-slice-mates`, Theorem E | Original 9 | Valid for slice modules without flatness of G |
| Scope restrictions and nonclaims | Original 10 | Correctly retained; no unbounded-target or quasicoherent identification is inferred |

## 3. A: coinduction, repeated vertices, and the augmented contraction

### 3.1 The actual base-change mate determines evaluation

The target's `eq-evaluation` is the correct use of the one-sided
axiom. Applying the canonical transformation to t^*J identifies
v_n^*s_*t^*J with d_(n+1)*v_(n+1)^*J. Its adjunction bijection sends
phi to epsilon_(n,n+1)d_(n+1)^*phi because the transformation is
the mate of the pulled-back s-counit. This verifies the map, not
merely the existence of an unspecified isomorphism of Hom groups.
At n=0 the assertion is exactly s^* left-adjoint to s_*.

The action c is uniquely defined by taking P=s^*V and n=1. The
unit proof uses the repeated triple (0,0,1) and injectivity of the
n=0 adjunction bijection. The cocycle proof evaluates the two maps
on X_3 and then uses injectivity of the n=2 evaluation bijection
to obtain equality back on X_2. Thus equality after pullback is
not being asserted to imply equality merely because it is a
pullback. It is detected by the stated adjunction bijection.

The repeated triple (0,1,1) gives t^*rho c=epsilon and supplies the
reverse direction of the Hom bijection. Pullback of the forward
adjoint formula along sigma returns u by the action's unit. The
two composites are identities, so the construction is a genuine
right adjoint to U. No two-sided base change enters.

### 3.2 Injectives and the precise enough-injectives hypothesis

Embedding UM into an injective J and passing to its adjoint gives
a monomorphism M->QJ because composition with rho is the original
underlying monomorphism. Since U is exact, Q sends injectives to
injectives. An injective I is a retract of QJ by its own injectivity.
The target correctly avoids an unjustified assertion that rho splits
for every J.

Under (I), t^*J is injective by its n=1 instance, and s_* preserves
injectives because s^* is exact. It follows that UI is injective,
then all last-vertex pullbacks of UI are injective. This includes
degree zero, which is needed by both resolution constructions.

For v_(n)! left-adjoint to v_n^*, the target's converse criterion
uses enough injectives in A_0, the codomain of the left adjoint.
Embedding v_(n)!L in an injective J and extending that embedding
over v_(n)!P does force v_(n)!L->v_(n)!P to be monic: a composite
of that map is already a monomorphism. Right exactness is automatic
for the left adjoint. The forward direction follows directly by
adjunction. Neither enough injectives of the equivariant category
nor a flatness condition on the left adjoint is needed for this
criterion itself.

### 3.3 Transported cofaces and signs

The target's functor Psi on last-vertex-preserving ordinal maps is
the same transported object denoted D^r in the original. Its
formula is functorial because source endpoint actions compose.
For alpha^+, the identity

    epsilon_(n,n+1)c_(alpha(m),n)
      = epsilon_(alpha(m),n+1)

proves the transport formula with the correct source endpoint
factor. The cofaces in the augmented complex exclude deletion of
the new terminal vertex. This exclusion is the reason the final
repetition supplies an extra contracting map.

The target writes h^n=(-1)^n Psi(sigma^n) on its augmented degree
n. The original writes h_r=(-1)^(r-1) on D^r; r=n+1 makes them
identical. The two displayed ordinal identities yield cancellation
of all nonidentity terms. At n=0 the formula uses D_(-1), so it
includes the augmentation rather than silently starting at positive
degrees. Separately, h^0D_(-1)=1 verifies augmented degree -1.
The argument uses repeated vertices exactly where they are needed.

The retract argument is applied only to infer exactness for an
injective coefficient. The target's bounded proof requires exact
rows and does not assume the contractions commute with arbitrary
maps between different coefficient injectives. The original's
stronger direct proof explicitly chooses contractions separately
for each coefficient degree and avoids that compatibility by
filtration. Both uses are legitimate.

## 4. B at the module level: the two resolutions and their directions

### 4.1 Evaluation adjoints

For B the object r_(n)!L has one summand for each [n]->[m]. Its
transition is postcomposition on the index, and its map out is
determined by the identity summand. It is left adjoint to evaluation.
Exact inverse images make this left adjoint exact, so evaluation
preserves injectives.

For B^o the object r_(n)*^o L has the corresponding product, and
its transition selects the components indexed by composites.
There are finitely many order maps between fixed finite ordinals.
Thus the relevant inverse image commutes with these products, a
fact that would require care for an infinite product. The target
gives the correct adjunction formula

    A_m -> X(alpha)^*A_n -> X(alpha)^*L.

This functor is right adjoint to exact evaluation and preserves
injectives. The proof does not claim evaluation in B^o preserves
injectives; that different assertion is not supplied by this
adjunction. The distinction is maintained later.

### 4.2 First nerve: an exact source resolution with relative acyclicity

In P_n(M)_m the coefficient is M_(j_0). Deleting the first vertex
therefore requires the action to M_(j_1); other deletions keep the
coefficient. Repetitions, including repetitions of the initial
vertex, are compatible by the unit identity. The augmentation from
the j-summand is a_(j,m), the correct map to the last-endpoint nerve.

Appending m with the sign (-1)^(n+1) contracts the augmented
resolution at fixed m. The n=0 boundary has the first-face action
a_(j,m); it exactly matches the augmentation term. These contractions
need not be natural in m, but their existence proves levelwise
exactness, which is exactly enough for exactness in B.

The Ext calculation uses evaluation of an injective resolution
of NI. Evaluation preserves injectives by its exact left adjoint,
and its evaluated target is v_n^*UI, injective under (I). Thus the
displayed Ext vanishing is justified without declaring NI injective.

For signs, the target replaces the ordinary source differential by

    d^(-n)=(-1)^n partial_n.

Then Hom into a module in degree zero has coface coefficient
-(-1)^n(-1)^(n+1)=1. This really gives the unmodified alternating
cosimplicial differential. The original instead keeps the ordinary
boundary and rescales the Hom components by
lambda_n=(-1)^(n(n+1)/2). The chain isomorphism between the two
source resolutions has the same lambda_n because
lambda_n=(-1)^n lambda_(n-1). These are equivalent conventions,
and both are identity on augmented degree zero.

The two comparisons through Hom(tilde P,J) use first-quadrant
double complexes with n,q>=0. These diagonals are genuinely finite.
The explicit degree-zero augmentation check identifies the map
with the nerve-induced comparison, rather than only identifying
its source and target abstractly.

### 4.3 Second nerve: a globally injective target resolution

The target coresolution has coefficient I_(j_n), so its last
coface applies the action and all earlier cofaces merely select
components. Prepending 0 gives the displayed unsigned contraction.
At degree zero it yields the two terms c_j-a_(0,j)c_0 and
a_(0,j)c_0; their sum is c_j. Its terms are globally injective
because they are right evaluation adjoints applied to the
injective last-endpoint coefficients. This is stronger than the
relative source-term acyclicity used for the first nerve and is
proved by a different mechanism.

Evaluating the adjoint family at the identity simplex produces
the first endpoint action from M and last endpoint action from I.
Consequently its actual Hom differential is C's differential.
The augmentation agrees at level zero. Corollary `corollary-Ext`
then follows with precisely the stated relative vanishings.

## 5. B for bounded-above first arguments: the comparison cone

The target proves a useful general criterion instead of extending
module Ext assertions without justification. With C=Cone(Phi I->J),
every term J^q direct-sum Phi I^(q+1) is Ext-acyclic from Phi M.
Because C is exact and bounded below, its cycles start at zero.
In each exact sequence

    0 -> Z^q -> C^q -> Z^(q+1) -> 0,

the long exact sequence gives positive Ext vanishing for Z^(q+1)
from that for Z^q and C^q. Ext^1(Phi M,Z^q)=0 also supplies the
surjectivity needed to keep this short sequence exact after Hom.
Thus Hom(Phi M,C) is acyclic for every module M.

For E^p=0 above p_0 and C^q=0 below q_0, a total-degree-r term
has q=p+r and q_0-r<=p<=p_0. The indices are finite. Replacing
p by p_0-p puts the double complex in a first quadrant after
shifting total degree. This proves Hom(Phi E,C) acyclic with a
valid bounded filtration. The assertion would not follow by this
particular finite-diagonal argument for E arbitrary, and the
target does not use it outside its stated range.

For the covariant second variable, the identity

    Hom(E,Cone(f)) = Cone(Hom(E,f))

has the given cone convention with no additional rescaling of
components. Indeed its second component differential is
-d_Xa-(-1)^r a d_E=-d_Hom a when a has Hom degree r+1.
Thus the target is correct that this exact Hom complex is the
cone of the actual second arrow of `eq-canonical-ordinary`.
Full faithfulness supplies the first arrow as an isomorphism of
complexes. Bounded-below injective targets are K-injective, so the
displayed complexes compute derived Hom. This proves the specified
map, with independence from choices.

## 6. C: the product model, mixed invariance, and bounded comparison

### 6.1 Unbounded derived limit and its sign

The projective T_n represents evaluation at [n]. The augmented
complex is pointwise the simplex chain resolution, and the
append-terminal contraction proves exactness. The scalar changes
in its differential preserve exactness and the augmentation.
It is a bounded-above projective resolution of the constant group.
The K-projectivity input is therefore exactly applicable even
when the internal target complex is unbounded.

At bidegree (a,n), the Hom degree is r=a+n. With the target's
differential on T, the source contribution is

    -(-1)^(a+n)(-1)^(n+1)=(-1)^a.

This verifies the total sign without a hidden normalization.
The original uses the ordinary simplex boundary and the equivalent
lambda_n rescaling described in Section 4.2 above. Both models
put the canonical limit-to-derived-limit augmentation in n=0.

The product in degree r is forced by internal Hom from a complex
with terms in all degrees -n. The manuscript does not replace it
with a sum for an unbounded internal target. Products and their
interchange occur here in Ab and Fun(Delta,Ab), where they are
exact. Consequently termwise products preserve quasi-isomorphisms
and compute the derived products used in the homotopy-limit model.
No exactness of products in a sheaf-module category is invoked.

### 6.2 Levelwise injective replacement and first-variable invariance

Evaluation of a bounded-below injective complex J in B gives a
bounded-below injective complex in A_n, using the first evaluation
adjunction. Hom into it preserves quasi-isomorphisms from arbitrary
first arguments. Thus invariance is objectwise and gives invariance
in D(Fun(Delta,Ab)). Different global injective replacements have
comparison homotopies that are morphisms in B, so applying mixed
Hom preserves their cosimplicial compatibility.

For the preferred target NI, each level is already a bounded-below
injective complex under (I). A global replacement NI->J is therefore
a homotopy equivalence at each level. The resulting mixed morphism
is a cosimplicial morphism from its definition, and is a
quasi-isomorphism because each level is one. The manuscript
explicitly does not require the individual levelwise inverse
homotopies to be cosimplicial. That distinction closes a common
gap in this argument.

The resulting internal complex is exactly the product over p of
the displayed Hom groups. Pullback of a family of module maps is
performed one component at a time; there is no assertion that a
topos inverse image commutes with an infinite product of modules.

### 6.3 The actual augmentation for bounded-above E

The compatible cosimplicial family is determined by degree zero,
and its two degree-one cofaces differ by
t^*u a^M-a^F s^*u. Thus its ordinary limit is exactly the
equivariant internal Hom complex. Precomposition with the fixed
augmentation T->constant Z places that family in n=0 and zero
above. This is the specified kappa chain map.

For bounded-above E and bounded-below I, the internal degree a
is bounded below by q_0-p_0. For fixed a its product over p is
finite. The augmented horizontal row is the finite product of
the exact rows for (E^p,I^(p+a)). The double complex is a shifted
first quadrant, so its row cohomology calculation proves this
actual augmentation a quasi-isomorphism. No comparison is inferred
merely from equality of Ext groups.

### 6.4 The spectral sequence

For modules the injective resolution I can start at degree zero.
The last-vertex pullback of that resolution is exact and has
injective terms by A. Hence vertical cohomology is the claimed
level Ext, with no missing injectivity hypothesis on the resolution.
Both indices are nonnegative, so the filtration is finite in each
total degree and converges. The horizontal differential on vertical
degree q is (-1)^q times the alternating endpoint cofaces. This
is exactly the stated first differential. Endpoint maps on Ext
are induced by exact pullback and source/target action maps; no
unstated preservation of all injectives by every face is needed.

## 7. Arbitrary first arguments: direct audit of the target's telescope

This is the main proof-strategy difference from the sealed original.
The following verifies the target's route on its own terms.

### 7.1 The correct truncations and exact telescope

The smart upper truncation E_N=tau_(<=N)E has E^p below N,
ker(d_E^N) at N, and zero above N. Its natural maps to E_(N+1)
and to E are chain maps. For each fixed degree p the sequence
is constantly E^p once N>p, including when p is negative. Thus
its degreewise colimit is E. Starting the sequence at N=0 loses
no part of an arbitrary complex.

The target first proves that U creates coproducts and filtered
colimits, and that these are exact. This follows because the
inverse images defining the action preserve those colimits, and
their exactness can be checked in A_0. On the direct sum D of
the truncations, 1-S is monic and has cokernel E. The coordinate
argument for injectivity is valid in the underlying sheaf module
category: locally a section of a coproduct is a finite sum, and
the first coordinate followed by induction kills each possible
kernel coordinate. Alternatively it follows from the standard
exact direct-sum presentation of a sequential colimit in this
Grothendieck underlying category. Exact/conservative U detects
the resulting monomorphism and cokernel in A.

Consequently

    0 -> D --(1-S)--> D -> E -> 0

is a short exact sequence of complexes, and its cone maps
quasi-isomorphically to E. Both nerves preserve its direct sums,
cones, and quasi-isomorphism. This is a homotopy-colimit argument,
not an appeal to a possibly unavailable left-completeness property
for an inverse system of lower truncations.

### 7.2 The contravariant Hom-cone sign, calculated

Let f:A->B and write an element of Hom(Cone(f),I)^r as (b,a),
where b has degree r in Hom(B,I) and a has degree r-1 in
Hom(A,I). From the packet's differentials one obtains

    d(b,a) = (d b, d a - (-1)^r b f).              (7.1)

For example, at source component A^p, the second expression is
d_I a^p + (-1)^r a^(p+1)d_A^p - (-1)^r b^p f^p,
whose first two terms are exactly d_Hom a because a has degree
r-1.

The shifted cone of Hom(f,I):Hom(B,I)->Hom(A,I) has variables
x in Hom(A,I)^(r-1), y in Hom(B,I)^r and differential

    d(x,y)=(-d x-Hom(f,I)y, d y).                 (7.2)

The target map sets x=(-1)^(r-1)a and y=b. Applying (7.2) gives

    ((-1)^r d a-b f, d b).

Applying (7.1) first, then the rescaling in degree r+1, gives
the identical pair. Thus `eq-Hom-cone-sign` is a chain isomorphism
with exactly its printed exponent. There is no missing minus
sign from switching the two cone summands.

### 7.3 The holim transition and simultaneous resolutions

Under Hom(D,I)=product_N Hom(E_N,I), precomposition with S has
coordinate N equal to restriction of the N+1 component along
E_N->E_(N+1). It is exactly the tower operator in `eq-holim`.
Thus the above cone calculation identifies Hom of the telescope
with that holim, with the correct transition direction.

For the ordinary comparisons the manuscript fixes I and fixes
one replacement Phi I->J once for all N. K-injectivity of I and
J identifies Hom(E,I) and Hom(Phi E,J) with the holims of their
truncated counterparts. It is not necessary for the intervening
complex Phi I to be globally K-injective. Naturality of the
composite comparison in E and use of the same Hom-cone isomorphism
on the two ends make the resulting comparison square commute.
Every truncated comparison is a quasi-isomorphism by the bounded
criterion. Products of such maps in Ab are quasi-isomorphisms,
and taking the shifted cone therefore proves the comparison for E.

### 7.4 Mixed holim and the fixed augmentation

At every level (NI)_n is K-injective. Hence applying the mixed
model to the same telescope gives G(E)->holim_N G(E_N) as a
quasi-isomorphism in Fun(Delta,Ab). All maps used, including the
Hom-cone identification, are natural in the endpoint data and
have internal-degree signs independent of the cosimplicial
coordinate. Therefore this is a morphism in the cosimplicial
complex category, not merely an unrelated family of level maps.

Hom(T,-) commutes with products by its actual internal Hom formula:
the two independent product indices are simply interchanged. It
also commutes with the shifted cone. Consequently it takes this
holim to the holim of the Rlim models. Its augmentation T->constant
Z is fixed throughout. Precomposition with that fixed augmentation
commutes with products, cones, and the degree-dependent Hom-cone
identification, so it preserves the actual kappa maps. This
justifies the asserted extension of the canonical comparison,
not just an abstract objectwise isomorphism.

No unbounded spectral sequence is invoked here. No infinite
product of sheaf modules is assumed exact. No compatible choices
of coefficient contractions are needed. These are the three
principal potential failure points, and the target avoids each.

## 8. D and E, including the exact connecting sign

### 8.1 Finite cohomology extensions

The bounded essential-image lemma uses full faithfulness to lift
the connecting morphism, not merely the two end objects. With
g:C->A[1], the complex E=Cone(g)[-1] has differential

    d_E(a,c)=(d_Aa-g c,d_Cc).

The target's explicit section of Cone(A->E)->C is
c |-> ((0,c),g c). Its differential agrees with the section of
d_Cc because d_Ag+g d_C=0. The last cone projection sends this
section to g c. Thus the connecting morphism is +g. The kernel
of the cone projection is Cone(id_A), so that projection is a
quasi-isomorphism. This fully checks the positive connecting sign.

It agrees with the sealed original's identity

    Cone(g)[-1] = Cone(-g[-1]),

whose cone triangle rotates to connecting map +g. The original's
pre-seal working sign correction is already documented in its
sealed exposure log; the target inspection did not prompt a new
correction. Both finalized records have the same sign.

The object E has bounded cohomology even when an injective chain
representative for A has unbounded terms to the right. Applying
Phi to its triangle and comparing with the truncation triangle
of K gives an isomorphism on middle objects, since the end objects
and connecting map agree. The induction is finite. The manuscript
correctly declines to infer an unbounded essential-image criterion.

### 8.2 Slice exactness and canonical base change

For a map of topos objects U->V, the left adjoint on slice sets
is composition, so goodness is immediate. For modules restricted
from a fixed ring, its left adjoint is a dependent direct sum and
is exact. The target cites this standard fact; the sealed original
supplies a self-contained verification: on a site for T/V, form
the presheaf C |-> direct-sum_(u in U(C)) M(C,u), then sheafify.
It has the required adjunction and preserves monomorphisms;
right exactness follows from adjunction. Thus the target's standard
input is mathematically justified independently of any inspection
of its cited external source.

Dependent products along a cartesian square reindex the same
family of sections. Evaluation is the counit, so the induced
isomorphism is precisely the canonical base-change mate. For
module families the operations are coordinatewise over the
restricted ring. This proves both set and module assertions and
does not assume that the topos has enough points or that products
of sheaf modules are exact.

The last-edge and first-edge squares are genuine pullbacks for
the composable-arrow nerve of any internal category. Their slice
mates are the two displayed axioms. The action groupoid of a
group scheme is such an internal groupoid in the big fppf topos,
and representability as a sheaf does not require G->S to be flat.
Since the rings are restrictions from that topos, there is no
nonflat tensor change of rings hidden in the inverse-image
notation. Consequently E needs no additional geometric hypothesis.

The target's restriction to these slice-module categories is
essential and is retained throughout its conclusions. It does
not silently identify a separately defined quasicoherent,
constructible, Bernstein–Lunts, or cotangent-complex category.

## 9. Status of the sealed original after source exposure

No flaw in the sealed original was identified in this comparison.
The two proofs have substantial common constructions forced by
the stated definitions, notably coinduction and the two module
resolutions. Their arbitrary-first-argument routes differ:

- The target first proves bounded comparisons, then uses upper
  smart truncations, exact coproducts, the contravariant Hom-cone
  isomorphism, and products in Ab/Fun(Delta,Ab).
- The sealed original builds the actual mixed comparison cone
  for arbitrary E and contracts its associated pieces in a
  complete product filtration by target degree q. Naturality of
  each chosen contraction in E cancels the source differential;
  the target differential raises q. A recursive solution of
  cycles proves acyclicity without requiring the coefficient
  contractions to commute with d_I. Explicit resolutions then
  identify both ordinary comparisons with that same actual map.

The latter proof uses the uniform lower bound on q exactly where
required; a component at a fixed q has only previously solved
lower-q contributions in the recursion. The products are the
actual total products, so there is no hidden passage from a sum
to a product. Its source bar totalization and target coresolution
sign conversions were checked again during this audit:
lambda_n=(-1)^(n(n+1)/2) for the first construction, and
(-1)^(np) for the second. Both rescalings are 1 in n=0, preserving
the canonical augmentation.

The only pre-seal correction mentioned in the original exposure
log concerned a working cone sign. The sealed text already has
the correct Cone(g)[-1] convention. This audit does not retroactively
describe that working correction as a source-derived improvement,
nor does it alter any sealed original artifact.

## 10. The isolated example issue and a fully calculated witness

### 10.1 What the constant example does and does not show

For the constant one-object example the displayed augmented
complex is

    H --1--> H --0--> H --1--> H --0--> H --1--> ...,

starting with H in degree -1. The proposed h^n=(-1)^n is indeed
a contraction. However, the identity h^(n+1)D_n+D_(n-1)h^n=1
uses only even-indexed h: the odd-indexed h is always multiplied
by a zero differential. Consequently the completely unsigned
choice h^n=1 is also a contraction of this particular complex.

Therefore the final claim that this smallest example explains
why the sign cannot be discarded is unsupported by the example
and, read as a sign-detection assertion, false. This does not
affect the general ordinal-cancellation proof, where the signs
do matter. The narrow repair is to say that the example checks
the augmented endpoint and alternating differential pattern,
while the general cancellation identity determines the signs.

Suggested replacement sentence:

> This case checks the augmented endpoint and the alternating
> differentials; the cancellation identities in the general
> proof fix the homotopy signs.

### 10.2 A nonconstant [1]-category example that detects the sign

This calculation is new post-seal audit material and is separate
from the original reconstruction. It is entirely by hand; no
program or finite computation is offered as a proof of the
general theorem.

Take the internal category [1] in sets, with objects 0,1 and
arrows id_0, u:0->1, id_1. Let X_n be the slice topos of sets
over its nerve, with constant ring Z. An equivariant module is
a diagram of abelian groups M_0->M_1. Choose

    M = (Z --id--> Z),
    J_0=0, J_1=Z

as an underlying coefficient family J on the object set.
Coinduction gives

    (QJ)_0 = J_0 times J_1 = Z,
    (QJ)_1 = J_1 = Z,
    a^(QJ)_u = id_Z.

The rho map at object 0 is zero, and at object 1 is the identity.
With the indicated coordinate order, the beginning of the
augmented mixed complex and the transported contraction are:

| Object or map | Explicit formula |
|---|---|
| Hom_A(M,QJ) | Z |
| C^0(M,QJ), ordered by objects (0,1) | Z^2 with coordinates (x,y) |
| C^1(M,QJ), ordered by (id_0,u,id_1) | Z^3 with coordinates (a,b,c) |
| Augmentation | z ↦ (z,z) |
| delta^0 | (x,y) ↦ (0,y-x,0) |
| h^0 | (x,y) ↦ y |
| Correct signed h^1 | (a,b,c) ↦ (-b,-c) |
| Unsigned final-repetition h^1_+ | (a,b,c) ↦ (b,c) |

Here the formula for h^1 follows directly from the transported
last-vertex repetition. Identifying QJ at either object with Z
uses its unique outgoing arrow to 1. Thus repeating the final
vertex in the transported D-complex evaluates the old C^1
cochain at u for object 0 and at id_1 for object 1. The sign in
degree n=1 is -1, giving (-b,-c).

For a general (x,y), the signed identity at C^0 is

    h^1 delta^0(x,y) + augmentation h^0(x,y)
      = (x-y,0) + (y,y)
      = (x,y).

Dropping the sign gives instead

    h^1_+ delta^0(x,y) + augmentation h^0(x,y)
      = (y-x,0) + (y,y)
      = (2y-x,y).

At (x,y)=(1,0), this is (-1,0), not (1,0). Thus the unsigned
homotopy fails for an actual example satisfying all the slice
hypotheses, with actual coinduced coefficients.

For an additional direct sign check in degree one, order the
2-simplices by (000,001,011,111). Since M and QJ have identity
actions, one computes

    delta^1(a,b,c) = (a,a,c,c).

The transported h^2 has positive sign and takes a 2-cochain to
its values on (001,011,111). Hence

    h^2 delta^1(a,b,c) = (a,c,c),
    delta^0 h^1(a,b,c) = (0,b-c,0),

whose sum is (a,b,c). Also h^0 augmentation=1. These calculations
verify the displayed low-degree signs directly and exhibit why
the nonconstant category detects what the constant case cannot.

### 10.3 Classification and provenance of the finding

This is an exposition/example-inference issue, not a counterexample
to A, a failure of the signed homotopy, or a gap in the comparison
theorems. It was found from the target's displayed constant complex
and reported to the parent before any report from another reader
was received. The parent later stated that another reader had
independently identified the same sentence and that its correction
was queued. No other reader's proof or audit record was opened.
The nonconstant witness above was then developed in response to
the parent's request for a compact, directly calculated example.

## 11. Bibliography scope and final disposition

The bibliography file was read as authorized target material. Its
verification annotations and statements about external works are
records supplied by the manuscript, not source checks performed
by this worker. I did not open the cited Open Maths accounts,
Stacks pages, Spaltenstein paper, SGA text, Illusie chapter, or
their source-audit records. Thus this audit independently checks
the mathematical arguments and applicability of the standard
inputs, but does not certify exact external quotation, authorship,
date, pagination, historical attachment identity, or the claimed
novelty relative to those unread publications.

The target appropriately distinguishes historical credit from an
unchecked stronger printed statement and confines its claims to
the relevant module categories. No inconsistency in the target's
stated proof dependencies was found. The usual homological facts
invoked in the target are sufficient for the exact uses made of
them; the sealed reconstruction additionally supplies direct
arguments for the complete-product lemma, derived-limit model,
and slice-module exact left adjoints.

**Disposition:** accept the proof of A–E and all substantive
auxiliary results at the inspected hash; correct the single
constant-example inference. Preserve the sealed original unchanged.
This source-aware record makes no claim of human, different-model,
or formal verification, and no claim that finite checks establish
the unbounded assertions.

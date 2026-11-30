# Statement-only reconstruction packet: equivariant cohomology

This packet contains definitions and proposed statements, not their proofs.
The recipient must not open any other manuscript, source solution, existing
proof, audit, or external source before sealing an original reconstruction.
Identify any failed statement precisely and supply its strongest justified
repair. Record the actual exposure and model/mode; no human or different-model
verification is implied. A fresh same-model worker is required. The complete
original must be immutable before any later target-proof exposure.

## Ambient conventions

All topoi are Grothendieck topoi. Rings are unital and may be noncommutative;
modules are left modules. Write Delta for the category of nonempty finite
ordered sets [n]={0,...,n} and order-preserving maps. A simplicial topos has
geometric morphisms X(alpha):X_n -> X_m for alpha:[m]->[n]. All standard
coherence isomorphisms are understood and must be respected in the proof.

Write v_i:[0]->[n] for vertex i and e_ij:[1]->[n] for the weakly increasing
edge (i,j), allowing i=j. Put s=X(v_0):X_1->X_0 and
t=X(v_1):X_1->X_0. Let d_i=X(delta^i):X_n->X_(n-1), with delta^i omitting i,
and let sigma=X([1]->[0]):X_0->X_1 be the identity degeneracy.

Fix a ring O_0 on X_0 and an invertible equivariant ring structure
omega:s^*O_0 -> t^*O_0, satisfying the unit and cocycle identities. Its
pullbacks identify all vertex rings on X_n with a cartesian ring O_n. Thus
all module inverse images X(alpha)^*:A_m->A_n are exact, where
A_n=Mod(O_n on X_n). All adjoints and base-change maps below use these ring
identifications; an arbitrary change-of-ring tensor functor is not intended.

The one-sided base-change axiom is invertibility, for every n>=1, of the
canonical transformation

    X(v_n)^* s_* -> d_(n+1)* X(e_(n,n+1))^* : A_1 -> A_n,

and of the corresponding transformation on sheaves of sets. Its adjoint is
the pullback of the counit of s^* left-adjoint-to s_*. It refers to the
commutative last-edge square in the simplicial diagram, not to a selected
isomorphism unrelated to the mate. A one-sided pseudo-category means this
axiom and the displayed simplicial structure.

The extra, two-sided base-change axiom would assert invertibility of

    t^* X(v_0)_* -> X(e_01)_* d_0^* : A_n -> A_1,

where X(v_0):X_n->X_0 and d_0,e_01 have source X_(n+1), for every n>=1,
and likewise for sets. It is NOT assumed in A-D.

Goodness means every topos inverse image X(alpha)^* has a set left adjoint.
For the cartesian rings above the associated module inverse images have
left adjoints as well. Whenever B or B^o below is used, assume goodness and
use the resulting total-topos module categories, with enough injectives and
levelwise exactness. Do not silently drop goodness in the main comparisons.

Let A be the category of equivariant modules: its objects are M_0 in A_0 and
a^M:s^*M_0->t^*M_0 satisfying the unit and cocycle identities. The action
need not be invertible. Let U:A->A_0 be the forgetful functor. For n and
0<=i<=j<=n write M_i^(n)=X(v_i)^*UM and a^M_ij=X(e_ij)^*a^M. These satisfy

    a_ii=1,  a_jk a_ij=a_ik,
    X(alpha)^*a_ij=a_(alpha(i),alpha(j)).

Their validity includes maps with repeated vertices. Kernels and cokernels
are formed on underlying modules, so U is exact and conservative.

An object of B has A_n in each degree with transitions
X(alpha)^*A_m->A_n for alpha:[m]->[n]. An object of B^o has transitions
A_n->X(alpha)^*A_m. Composition coherence is imposed in both cases.
Define nerves N:A->B and N^o:A->B^o by

    (NM)_n=M_n^(n),       (NM)_alpha=a^M_(alpha(m),n),
    (N^o M)_n=M_0^(n),    (N^o M)_alpha=a^M_(0,alpha(0)).

Prove, when needed, their exactness and full faithfulness rather than treating
derived full faithfulness as part of this definition.

Condition (I) is: X(v_n)^*:A_0->A_n preserves injectives for every n>=1.
No hypothesis about preservation of flat modules or flat exact sequences by
left adjoints is imposed in the proposed comparisons.

Complexes are cohomological, with

    Hom^r(E,F)=product_p Hom(E^p,F^(p+r)),
    (d phi)^p=d_F phi^p-(-1)^r phi^(p+1)d_E,
    E[1]^r=E^(r+1), d_(E[1])=-d_E,
    Cone(f)^r=F^r direct-sum E^(r+1),
    d(y,x)=(d_F y+f(x),-d_E x).

Derived Hom means an object of D(Ab), not just a collection of Ext groups.
The target F will be bounded below unless a more restrictive assertion is
explicitly stated. No result for an arbitrary unbounded target is proposed.

## Main A: coinduction and the augmented mixed complex

For a one-sided pseudo-category, without requiring goodness or (I), the
functor U has a right adjoint Q with UQ(J)=s_*t^*J. Its equivariant action
c:s^*UQ(J)->t^*UQ(J) is characterized using the counit
epsilon:s^*UQ(J)->t^*J by the identities

    epsilon_jk c_ij=epsilon_ik

on every X_r, for 0<=i<=j<=k<=r, where epsilon_ij is pulled back along e_ij.
The adjunction sends u:UM->J to the map UM->s_*t^*J whose s-adjoint is
t^*u composed with a^M. Pulling epsilon back along sigma gives the canonical map
rho:UQ(J)->J used in the reverse direction of this Hom bijection.

For M,F in A define a cosimplicial abelian group by

    C^n(M,F)=Hom_(A_n)(M_0^(n),F_n^(n)),
    C(alpha)(phi)=a^F_(alpha(m),n) X(alpha)^*phi a^M_(0,alpha(0)).

Its cochain differential is delta=sum_i(-1)^i d^i. The augmentation
Hom_A(M,F)->C^0(M,F) forgets equivariance; its degree-zero equalizer is
Hom_A(M,F). For every J in A_0 the augmented complex

    Hom_A(M,QJ) -> C^0(M,QJ) -> C^1(M,QJ) -> ...

is contractible, with the augmented term in degree -1. Construct a correctly
signed contraction and prove every identity, including augmentation degree.
No chosen contraction is assumed compatible across all possible coefficients.

The category A has enough injectives. Every injective I in A is a direct
summand of QJ for some injective J in A_0, and the same augmented complex
with F=I is exact. Under (I), UI and all X(v_n)^*UI are injective.
For good X, condition (I) is equivalent to exactness of all module left
adjoints X(v_n)_!, n>=1. State precisely the enough-injectives hypotheses
used in this equivalence.

## Main B: the two ordinary derived Hom comparisons

Assume goodness and (I), in addition to the one-sided axiom. For every
E in D(A) and F in D^+(A), both canonical maps

    RHom_A(E,F) -> RHom_B(NE,NF),
    RHom_A(E,F) -> RHom_(B^o)(N^o E,N^o F)

are isomorphisms in D(Ab). They are the maps induced by the exact nerve
functors: choose a bounded-below injective representative I of F, apply the
nerve to Hom(E,I), then compare its second argument with a bounded-below
injective replacement in the target category. Show that the maps agree
with these canonical constructions, independently of choices.

In particular, for every module M and injective I of A, the two groups
Ext^k_B(NM,NI) and Ext^k_(B^o)(N^o M,N^o I) vanish for k>0, while degree
zero is Hom_A(M,I). The functors on D^+(A), and hence on D^b(A), are fully
faithful. This does not assert full faithfulness on two arbitrary unbounded
arguments.

The proof must justify passage from module Ext assertions to actual Hom
complexes and then the arbitrary first argument. Finite diagonals may be
used only in the bounded-above-first-argument case. The images of injective
objects are not assumed injective in the total categories.

## Main C: mixed derived Hom and its spectral sequence

Keep the assumptions of B. For a complex A' of B^o and a bounded-below
complex B' of B, mixed Hom is the cosimplicial complex with level n
Hom^bullet_(A_n)(A'_n,B'_n) and transition

    phi -> B'_alpha X(alpha)^*phi A'_alpha.

Its right-derived version RHom^!(A',B') is defined by a bounded-below
injective replacement of B' in B, and belongs to D(Fun(Delta,Ab)). Establish
the needed independence and contravariant invariance in the first argument.

For E in D(A) and F in D^+(A), the canonical augmentation is an isomorphism

    kappa:RHom_A(E,F) -> Rlim_Delta RHom^!(N^o E,NF)

in D(Ab). Rlim denotes the unbounded right-derived limit of cosimplicial
abelian groups, not an underived limit of a collection of Ext groups.

For a representative E and a bounded-below injective representative I of F,
the cosimplicial internal complex can be represented by

    G^(a,n)=product_p Hom_(A_n)(X(v_0)^*UE^p,
                                      X(v_n)^*UI^(p+a)).

The product total complex has degree r equal to product_(n>=0) G^(r-n,n),
with differential d_internal+(-1)^a delta on bidegree (a,n). This computes
the displayed Rlim. In this model kappa puts an equivariant Hom family
in cosimplicial degree zero and puts zero in the higher cosimplicial degrees.
Show that this actual map is the comparison isomorphism. For arbitrary E,
the products and convergence cannot be justified by a bounded spectral
sequence unless the required boundedness has first been established.

For modules M,F in A there is a natural convergent first-quadrant sequence

    E_1^(n,q)=Ext^q_(A_n)(X(v_0)^*UM,X(v_n)^*UF)
         => Ext^(n+q)_A(M,F).

Its first differential is (-1)^q sum_(i=0)^(n+1)(-1)^i(d^i)_*, using the
endpoint actions and inverse images defining C. Explain all hypotheses,
the precise source of the injective level resolution and the total signs.

## Main D: the bounded essential images

Under B's hypotheses, the essential image of N:D^b(A)->D^b(B) consists
exactly of K such that every H^r(K) belongs to the abelian essential image
N(A). The identical criterion holds for N^o and B^o. Prove the converse
with compatible connecting morphisms, shifts and cone signs. Only the
bounded criterion is proposed; do not silently assert an unbounded image
criterion.

## Main E: group-action slice presentations

Let S be a scheme, G a group scheme over S acting on an S-scheme Y, and T
the big fppf topos of S. Regard the action groupoid as an internal groupoid
of T, and set X_n=T/(G^n times_S Y), with the ordinary action-nerve faces
and degeneracies. Let R be a ring of T and use its restriction as the ring
on every slice.

Then this simplicial topos is good and satisfies both base-change axioms.
Every module inverse image of a transition has an exact left adjoint, and
(I) holds. Consequently B-D apply to its category of equivariant modules,
with the explicit spectral sequence of C on the slices G^n times_S Y.

The statement concerns modules in these slice topoi. It does not assert an
identification with a separately defined quasi-coherent derived category,
constructible derived category, Bernstein-Lunts category or cotangent
complex. No flatness or smoothness of G is assumed beyond being a group
scheme and defining the stated internal groupoid; check whether any hidden
hypothesis is needed for the actual slice-topos formulation.

## Required reconstruction record

Reconstruct A-E and the auxiliary arguments required to prove them, with
particular attention to canonical map directions, repeated vertices,
augmentation signs, levelwise versus global homotopies, injective versus
relative-acyclic objects, boundedness and infinite products. State any
needed correction separately. Do not read the target proof, citations,
source manuscript or another worker's record to supply missing arguments.
Mathematical computation is optional; if performed, preserve exact code,
inputs and output and distinguish finite checks from proofs.

Seal the complete original reconstruction, exposure log and all owned
computation artifacts with hashes and read-only permissions before asking
for source-aware exposure. Keep the original unchanged after that point.

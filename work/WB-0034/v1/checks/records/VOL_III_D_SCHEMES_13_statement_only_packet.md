# Paper XIII — statements supplied for a fresh reconstruction

Date: 29 November 2026. Model: GPT-6 Astra (OpenAI), ChatGPT Pro mode;
effort setting not exposed by the runtime.

This packet contains definitions and proposed statements, with no target
proof, source argument or manuscript. Reconstruct the main results from
these statements alone and attack all boundary hypotheses. Before any
external proof lookup, preserve the complete original argument and send
its exact path, hash and timestamp to the parent. Then independently
revisit the argument, preserving the original unchanged and disclosing
every later exposure. You may use standard mathematical facts but must
identify which facts are assumed and which steps you establish. Do not
open any target manuscript, source/returns file, source-auditor record,
or other worker's proof. Save only your own records under
records/jets_blind/.

## Definitions and conventions

Let S be an arbitrary scheme and d,n nonnegative integers. Set

R_(d,n)=O_S[t_1,...,t_d]/(t_1,...,t_d)^(n+1),
G_n=Aut_(aug,O_S)(R_(d,n)).

The augmentation sends every t_i to zero. Group multiplication is
composition of algebra automorphisms. For d=0 or n=0, G_n is trivial.
For a smooth X→T of pure relative dimension d, with T an S-scheme, let
P^n_(X/T) be its augmented principal-parts algebra, over X through the
first projection. For a nonseparated morphism the construction is made
on neighborhoods where the diagonal is closed and glued along it. Write

F_n(X/T)=Isom_aug(R_(d,n) tensor O_X, P^n_(X/T)).

It has the right action p·g=p∘g. For a left G_n-action on an S-object xi,
the associated object uses (p g,v)~(p,g v).

A natural bundle assigns to every smooth X/T of pure relative dimension d
an affine finitely presented X-scheme F_(X/T), with specified cartesian
comparison isomorphisms for every étale T-morphism in X and every change
T'→T of S-schemes. These comparisons satisfy identity, composition and
interchange laws. In particular, restriction to an open subset is the
restriction of the assigned scheme. Morphisms between natural bundles
are compatible families of X-morphisms.

Call such a bundle n-local at pointed germs if the following condition
holds after every base change. Let x:T→X and y:T→Y be sections of smooth
T-schemes of relative dimension d. Let f,g be étale maps from a common
neighborhood of x to Y, carrying x to y. If their maps of nth infinitesimal
neighborhoods along the sections agree, then their comparison isomorphisms
between x^*F_(X/T) and y^*F_(Y/T) agree. This means equality of morphisms
of T-schemes, not merely equality on geometric points. A smaller common
neighborhood may be used.

## Main statement A: fixed-order classification

The assignment

(xi, algebraic left G_n-action) ↦
{F_n(X/T) ×^(G_n) xi_T}_(X/T)

is an equivalence from affine finitely presented S-schemes with G_n-action
and equivariant maps to n-local natural bundles and natural transformations.
Its inverse recovers xi=0^*F_(A^d_S/S). The algebraic action, as well as
the comparison with the associated bundle, must be obtained from the
specified naturality data. Resolve algebra-automorphism versus geometric
composition conventions explicitly.

For n=0, this says that the bundle is the pullback of an S-object.
For d=0, every natural bundle has order zero and is determined by F_(S/S).
No separatedness, reducedness or noetherian hypothesis is imposed.

## Main statement B: a general categorical target

Let Phi be a category fibred in categories over Sch/S, with effective
Zariski descent for objects and morphisms. Replace affine scheme values
by cartesian assignments F_(X/T) in Phi(X), and interpret pointed
n-locality as equality of comparison morphisms in Phi(T).

Then the same construction is an equivalence between G_n-equivariant
objects of Phi(S) and these n-local assignments. An equivariant object
means a universal automorphism of the pulled-back object over G_n,
with identity and multiplication compatibility; morphisms commute with
that action. No affineness or finite-presentation restriction on objects
of Phi is assumed. Coherent pullback identifications are understood.

## Main statement C: a sufficient condition for finite order

Put G_infinity=lim_n G_n. A formally local natural bundle additionally
has a base-change-compatible functor on the groupoids of pointed formal
d-disks over every T/S, with all continuous augmented isomorphisms. Such
disks are locally isomorphic to Spf O_T[[t_1,...,t_d]]. Values are affine
finitely presented schemes over the parameter base. Evaluating this
functor on the formal completion of X×_T X along its diagonal, viewed
over X, recovers F_(X/T), compatibly with its naturality data.

If S is quasi-compact, there is one finite n such that F has order n in
the sense of A. The same assertion holds for finite locally free module
values with linear actions. Formal locality is an additional hypothesis;
it is not asserted to follow from bare étale naturality. Determine whether
the stated finite-presentation hypothesis is sufficient and whether any
quasi-separatedness or noetherian condition is concealed.

## Supporting assertions and counterexamples to test

1. For d,n≥1, G_n is an affine finitely presented group scheme with
underlying scheme GL_d times an affine space of higher coefficients.
For m≥n≥1, G_m→G_n is faithfully flat with affine-space fibres. The map
G_m→G_0 is faithfully flat but its fibre is GL_d times an affine space
when d,m>0. The frame object F_n(X/T) is Zariski locally trivial, formed
using étale coordinates, and is compatible with arbitrary base change
and étale pullback.

2. Over F_2, the unaugmented automorphism group H of the dual-number
algebra has geometric transformations v↦a v+b, a invertible, b²=0.
Its subgroup preserving the marked point is G=G_m. The two actions on
A^1 given by (a,b)·v=a v+b and (a,b)·v=a v have the same restriction to G
but are not H-equivariantly isomorphic. Extension of the augmented frame
torsor to H therefore loses full faithfulness in the proposed unaugmented
classification. Check this scheme-theoretically over nonreduced tests.

3. Effective descent cannot be omitted from B. Over Q, let Phi(T) be
the full category of T-schemes isomorphic to A^1_T. The standard weight-one
G_1=G_m-action on A^1 gives, on X=P^1, the total space of Omega^1_X=O(-2).
That X-scheme is not isomorphic to the trivial affine line. Thus the
associated construction need not remain inside this fibred category.

4. Without finite presentation, the full formal coordinate torsor
F_infinity(X/T)=lim_n F_n(X/T), for d=1 over Q, is an affine natural bundle
that is not n-local for any finite n. The same coefficient construction
defines its formal-disk extension. Check both its representability and
its failure of finite order; geometric-point tests alone do not suffice.

5. A quasi-compactness or other global boundedness condition cannot simply
be discarded from C. On S=disjoint union_(m≥1) Spec Q, prescribe the
order-m coordinate-frame bundle on component m. It is formally local
and its values are affine and locally of finite presentation (indeed
finite presentation as a morphism should be checked carefully), but it
has no common finite order on S.

6. No automatic algebraic finite-order theorem is claimed from the smooth
manifold analogue. If an obstruction or counterexample forces a change
to any statement above, formulate the smallest precise correction and
prove it. Distinguish a mathematical failure from a convention change.

# Independent statement-only reconstruction: equivariant cohomology

## Record and scope

This is an original reconstruction from the single supplied statement-only
packet `VOL_III_D_SCHEMES_19_statement_only_packet.md`. No source proof,
manuscript, audit, other worker's proof, Library item, or external publication
was read in preparing it. The argument below uses the packet and internally
available mathematical knowledge. There was no mathematical computation or
computer-assisted proof. File creation and checksums are administrative
operations, not mathematical verification.

The assignment identifies this worker as the same-model GPT-6 Astra (OpenAI)
worker in ChatGPT Pro mode. The runtime's developer identity is GPT-6 Astra
Pro. A numerical reasoning-effort setting is not exposed to this worker.
This is neither a human check nor verification by a different model.

**Conclusion.** With all the packet's assumptions retained, A–E hold. In
particular goodness is retained in B–D; the one-sided mate is the actual
base-change mate; the target is bounded below; and E concerns modules on
slice topoi. No correction to those statements is needed. The two delicate
points are different resolutions for the two ordinary nerves and a complete
filtration by the target-complex degree for an arbitrary first argument.
No unbounded-target assertion is proved here.

Throughout, canonical identifications of cartesian rings and inverse-image
functors are used. Formulas written strictly are formulas after these
identifications; equivalently they are coherent formulas in the associated
pseudofunctor. All sums and products of Hom groups below are in abelian
groups. A complex of equivariant modules is denoted by the same letter as
its underlying representative when no confusion is possible.

## 1. Elementary homological facts used below

### 1.1 Complete product-filtration lemma

Suppose a complex T has, degree by degree, a decomposition

    T^r = product_{j >= c} V_j^r,

and its differential is d_0+d_+, where d_0 preserves j and d_+ increases j
by one. If every (V_j,d_0) is acyclic, then T is acyclic. Indeed, for a cycle
z, construct y successively. At j=c choose y_c with d_0 y_c=z_c. Having
solved the equation through j-1, the residual

    z_j - d_+ y_{j-1}

is d_0-closed, by d^2=0 and the previously solved equation. Choose y_j
mapping to this residual. The product y=(y_j) exists and dy=z. This is a
degreewise construction; it does not require a spectral sequence, a
uniform boundedness assertion about the V_j, or a compatible collection
of contractions. The same proof works when d_+ has finitely many positive
filtration shifts in each component. We need only the shift-one case.

If a contraction H_j is available for each (V_j,d_0), the choices can be
made explicitly as y_j=H_j(z_j-d_+y_{j-1}). Products may be regrouped:
product_j product_k W_{j,k}=product_{(j,k)} W_{j,k}. This is an actual
isomorphism of abelian groups and involves no exchange of limits with
cohomology.

One useful consequence is that the product total of a bicomplex with
columns indexed by n>=0 is acyclic if every vertical column is acyclic
and the other differential increases n. There is no required bound on
the vertical grading. Another consequence is the usual K-injectivity
of a bounded-below complex J of injective objects: if E is acyclic,
filter Hom(E,J) by the target degree q. The associated complex at fixed q
is a shift of Hom(E,J^q), hence acyclic because J^q is injective. The
decomposition is a product over q bounded below, so the lemma applies.

### 1.2 Exactness and injectives under adjunction

If L:C->D is left adjoint to R:D->C, with C,D abelian, and L is exact,
then R preserves injective objects. Conversely, if L is a left adjoint,
R preserves injectives, and D has enough injectives, then L is exact.
It is already right exact. For a monomorphism x:A->B in C and injective
J in D, surjectivity of

    Hom_D(LB,J) -> Hom_D(LA,J)

follows by adjunction from injectivity of RJ. If ker(Lx) were nonzero,
embed it in an injective object J and extend that nonzero map from
ker(Lx) to LA, using injectivity. It could not factor through Lx,
contradicting the displayed surjectivity. Thus L preserves monomorphisms.
Only enough injectives in D is needed for this converse.

### 1.3 Cones and exact functors

All cone and shift signs are those in the packet. We use the standard
cone triangle with the positive projection Cone(f)->source(f)[1].
In particular, if g:H->L[1] is a chain map, then

    X = Cone(g)[-1] = Cone(-g[-1])

has underlying graded object L^r direct-sum H^r and differential

    d_X(l,h) = (d_L l - g h, d_H h).

Its inclusion and projection give a triangle

    L -> X -> H ->[g] L[1].

To check the connecting sign without relying on an implicit convention
for shifting triangles, start with the cone triangle of
-g[-1]:H[-1]->L. Its cone is exactly the displayed X, with the
identity on both summands. Rotate this triangle once: the last map
is -(-g[-1])[1]=g. An exact additive functor commutes with these
shift and cone constructions with exactly these signs. In particular
Cone(-g)[-1], with its ordinary inclusion and projection instead,
has connecting morphism -g.

## 2. A: coinduction from the one-sided mate

Write p_i:X_r->X_0 for the i-th vertex morphism and q_ij:X_r->X_1
for an edge. Put

    V=s_*t^*J,
    epsilon:s^*V -> t^*J.

The given base-change mate, applied to t^*J, identifies

    p_n^*V = d_{n+1,*} p_{n+1}^*J                   (2.1)

on X_n for n>=1. The same formula for n=0 is just the definition
V=s_*t^*J, with d_1=s. Under (2.1), the adjunction counit is exactly

    epsilon_{n,n+1}: p_n^*V -> p_{n+1}^*J

on X_{n+1}. This statement about the counit is essential: it uses the
specified canonical mate, rather than an arbitrary isomorphism of
functors.

### 2.1 Construction and identities for the coinduced action

For n=1, (2.1) gives t^*V=d_{2,*}p_2^*J. Define

    c:s^*V -> t^*V

as the d_2-adjoint of epsilon_02:p_0^*V->p_2^*J. Equivalently,

    epsilon_12 c_01 = epsilon_02                    (2.2)

on X_2. Pulling (2.2) back along every weakly increasing map
[2]->[r] proves

    epsilon_jk c_ij = epsilon_ik,   0<=i<=j<=k<=r.  (2.3)

This includes repeated vertices. In particular, pull back (2.2) along
the map [2]->[1] taking (0,1,2) to (0,0,1). It gives
epsilon_01 s^*(sigma^*c)=epsilon_01. The s-adjunction makes
sigma^*c=1. Thus the unit identity holds.

For associativity on X_2, compare c_12 c_01 and c_02. The adjunction
(2.1) for n=2 detects equality of maps into p_2^*V by pulling to X_3
and composing with epsilon_23. Equation (2.3) gives

    epsilon_23 c_12 c_01
      = epsilon_13 c_01
      = epsilon_03
      = epsilon_23 c_02.

Hence c_12 c_01=c_02. Pullback gives all higher and repeated-vertex
identities. This constructs QJ=(V,c), and also proves uniqueness under
the characterization in the question: (2.2) already determines c.

Put rho=sigma^*epsilon:V->J. Pullback along (0,1,1) in (2.2) gives

    t^*rho c = epsilon.                             (2.4)

### 2.2 The adjunction and its direction

Given u:UM->J, let f:UM->V be the s-adjoint of

    s^*UM --a^M--> t^*UM --t^*u--> t^*J.            (2.5)

To check equivariance of f, use (2.1) for n=1. After composition with
epsilon_12, the two proposed maps s^*UM->t^*V have adjoints

    epsilon_12 c_01 f_0 = u_2 a^M_02,
    epsilon_12 f_1 a^M_01 = u_2 a^M_12 a^M_01.

They agree by the cocycle identity for M. Thus f:M->QJ is equivariant.
Pulling (2.5) back along sigma yields rho f=u.

Conversely, if f:M->QJ is equivariant, set u=rho f. Its s-adjoint is

    epsilon s^*f
      = t^*rho c s^*f
      = t^*rho t^*f a^M
      = t^*u a^M,

using (2.4). These two constructions are mutually inverse and natural.
Thus U is left adjoint to Q, with the precise formula required in A.

### 2.3 The mixed cosimplicial complex

For M,F in A put C^n(M,F)=Hom_{A_n}(M_0^(n),F_n^(n)). The formula in
the packet is functorial because the two endpoint actions compose by
the cocycle identities. More explicitly, for alpha:[l]->[m] and
beta:[m]->[n], the target factors multiply to
a^F_{beta(alpha(l)),n}, while the source factors multiply to
a^M_{0,beta(alpha(0))}; inverse images compose coherently. Identity
maps give identities, including in the presence of repeated vertices.
Consequently the alternating coface differential squares to zero.

For f in C^0 one has

    delta f = t^*f a^M - a^F s^*f.

Thus its kernel is exactly Hom_A(M,F), and the specified augmentation
is the degree-zero equalizer.

### 2.4 A signed contraction for coinduced coefficients

Define, for r>=0,

    D^r = Hom_{A_r}(M_0^(r),J_r^(r)).

By (2.1), the isomorphism

    C^n(M,QJ) -> D^(n+1)

sends phi to epsilon_{n,n+1} d_{n+1}^*phi. The augmented term
Hom_A(M,QJ) is D^0 through the adjunction just proved. These
isomorphisms are natural in M and J.

Under them the augmented differential D^r->D^(r+1) is

    partial_r = sum_{i=0}^r (-1)^i b_i,
    b_0(phi)=d_0^*phi a^M_01,
    b_i(phi)=d_i^*phi  for 1<=i<=r.                 (2.6)

There is deliberately no face that deletes the new terminal vertex.
For r=0 this is u |-> t^*u a^M, exactly the augmented adjunction map.
To verify transport of the differential, extend a map
alpha:[m]->[n] to alpha^+:[m+1]->[n+1] by sending m+1 to n+1.
Equation (2.3) turns the target action in C(alpha) into evaluation on
the edge (alpha(m),n+1). This is precisely the pullback along alpha^+
of epsilon_{m,m+1}, with the source endpoint action. For a coface
this gives (2.6), including both endpoint cases.

Let tau_{r-1}:[r]->[r-1] repeat the terminal vertex: tau(k)=k for
k<r and tau(r)=r-1. For r>=1 put

    h_r = (-1)^(r-1) X(tau_{r-1})^*:D^r->D^(r-1).

These pullbacks make sense also for r=1. The identities needed are

    X(tau_r)^* b_i = b_i X(tau_{r-1})^*  (i<r),
    X(tau_r)^* b_r = 1.                            (2.7)

They are the ordinal equalities for deleting a nonterminal vertex
and repeating the terminal one; for i=0 their module versions use
the pullback identity for a^M. For r=0 the last identity is
sigma^*(t^*u a^M)=u and uses the unit action. Thus repeated vertices
are part of the proof, not an omitted exceptional case.

Using (2.7), for every r>=1,

    h_(r+1) partial_r
      = 1 + (-1)^r sum_{i=0}^{r-1} (-1)^i
                            b_i X(tau_{r-1})^*,
    partial_(r-1) h_r
      = (-1)^(r-1) sum_{i=0}^{r-1} (-1)^i
                            b_i X(tau_{r-1})^*.

Their sum is 1. At the augmented end h_1 partial_0=1. Translating
back to C, the degree-n homotopy C^n->C^(n-1), for n>=0 and
C^(-1)=Hom_A(M,QJ), has the sign (-1)^n under the D-identification.
In degree zero it is phi |-> rho phi. This proves contractibility
of the whole augmented complex, including augmentation degree -1.

### 2.5 Enough injectives and condition (I)

The module category A_0 has enough injectives, as does the module
category of any ring in a Grothendieck topos. Since U is exact, Q
sends injectives to injectives by adjunction. Embed UM into an
injective J of A_0. Its adjoint M->QJ is monic: after applying U,
composition with rho is the chosen monomorphism. Exactness and
conservativity of U then detect the monomorphism in A. This proves
that A has enough injectives without goodness or (I).

If I is injective in A, this monomorphism I->QJ splits in A. Hence
I is a direct summand of QJ with J injective. The augmented C-complex
for I is a direct summand of a contractible one and is exact. In
fact it admits a contraction natural in M: choose a splitting
I->QJ->I and compose the contraction just constructed with these
two coefficient maps. No compatibility of the chosen splittings
or contractions with maps between different injectives is claimed.

Under (I), t^*J is injective (the n=1 instance). Since s^* is exact,
s_* preserves injectives. Therefore UQJ=s_*t^*J is injective, UI is
injective as a direct summand, and X(v_n)^*UI is injective by (I).

If X is good, let L_n=X(v_n)_! be the module left adjoint of
X(v_n)^*. By 1.2, L_n exact implies that X(v_n)^* preserves
injectives. Conversely, preservation of injectives implies L_n
exact, using enough injectives in A_0. The module categories in
question have enough injectives because they are module categories
in Grothendieck topoi; no enough-injectives assertion about A is
needed for this particular equivalence. No preservation-of-flats
assumption has entered.

## 3. The nerves and the two total-category constructions

From now on goodness and (I) are assumed, in addition to the
one-sided base-change axiom. In particular B and B^o are the
specified abelian total-topos module categories, with enough
injectives and levelwise exactness.

### 3.1 Abelian exactness and full faithfulness

Both nerves are exact because their degree-n components are exact
vertex inverse images of U. For N, naturality along v_n determines
a morphism NM->NF in degree n as p_n^*f_0: the transition for v_n
is the identity. Naturality along the two vertices in degree one
then says t^*f_0 a^M=a^F s^*f_0. Conversely this equation and the
cocycle identities give all naturality equations. Thus N is fully
faithful. For N^o the same argument uses v_0, whose transition is
the identity, and then v_1 in degree one. This proves full
faithfulness of N^o as well. It proves only an abelian assertion at
this stage.

### 3.2 A left adjoint to evaluation in B

Let ev_n:B->A_n be evaluation. Define

    (L_n H)_m = direct-sum_{alpha:[n]->[m]} X(alpha)^*H.

The transition for beta:[m]->[l] sends the alpha summand to the
beta alpha summand by the coherence identification. Then

    Hom_B(L_n H,A)=Hom_{A_n}(H,A_n).

The adjunction follows by evaluating at the identity summand at n;
the other components are forced by transitions. All sets of ordinal
maps here are finite. Exact inverse images make L_n exact, so ev_n
preserves injectives. In particular a bounded-below injective
complex in B evaluates to a bounded-below injective complex in A_n.

### 3.3 The source bar resolution for N

For M in A put P_n(M)=L_n(M_0^(n)). At level m its summands are
indexed by chains i_0<=...<=i_n in [m], with summand M_{i_0}^(m).
The face deleting i_0 uses a^M_{i_0,i_1}; every other face is the
identity on the coefficient, with the shorter chain as index.
The alternating sum is a differential partial:P_n->P_(n-1).
Its square is zero by the action identities, including repetitions.
The augmentation P_0(M)->NM sends the i-th summand by a^M_{i,m}.
These are morphisms in B because pullback of all actions agrees
with the corresponding action after applying an ordinal map.

At fixed m the augmented chain complex is contractible: append m
to each chain and multiply in degree n by (-1)^(n+1). At augmented
degree -1 the section inserts the single chain (m). Directly,
deleting the appended terminal vertex supplies the identity term,
and all other deletion terms cancel against the appended boundary.
In degree zero the formula is partial h=id-j epsilon, where j is
the section at (m). Thus P_*(M)->NM is a resolution. Its contraction
is natural in M but generally is not a morphism of B; only its
levelwise existence is asserted or needed.

For an arbitrary complex E of A, form the direct-sum total

    P(E)^k = direct-sum_{n>=0} P_n(E^(k+n)),
    d_P = partial + (-1)^n d_E

on the summand P_n(E^p), which has degree p-n. The cross terms
cancel because partial lowers n. The preceding contraction
commutes with d_E before insertion of the signs, so it gives a
levelwise chain homotopy retract P(E)->NE. Hence this augmentation
is a quasi-isomorphism for every E, without any boundedness on E.
The contraction shifts a summand to one summand, so the use of
direct sums causes no convergence issue.

### 3.4 A right adjoint to evaluation in B^o

For H in A_n define

    (R_n H)_m = product_{alpha:[n]->[m]} X(alpha)^*H.

For beta:[l]->[m], its B^o transition to X(beta)^*(R_nH)_l
projects onto the components alpha=beta gamma. Exact inverse
images preserve these finite products. Evaluation at the identity
component gives

    Hom_{B^o}(A,R_nH)=Hom_{A_n}(A_n,H).

Thus R_n is right adjoint to exact evaluation and sends injectives
to injectives. This construction is different from L_n and its
adjunction direction is different. In particular, we do not claim
that arbitrary evaluations in B^o preserve injectives; that claim
would require hypotheses not used here.

### 3.5 The target coresolution for N^o

For I in A put V^n(I)=R_n(I_n^(n)). Its level-m components are

    product_{i_0<=...<=i_n in [m]} I_{i_n}^(m).

The augmentation N^oI->V^0(I) has components a^I_{0,i}. Define
the cochain differential on a family z by

    (delta z)_(i_0,...,i_(n+1))
       = sum_{j=0}^n (-1)^j
           z_(i_0,...,omit i_j,...,i_(n+1))
         + (-1)^(n+1) a^I_(i_n,i_(n+1))
           z_(i_0,...,i_n).                       (3.1)

The ordinal and action identities prove delta^2=0 and compatibility
with the B^o transitions. At each level m there is an augmented
contraction obtained by prepending 0:

    (h z)_(i_0,...,i_(n-1))=z_(0,i_0,...,i_(n-1)),

and at degree zero h(z)=z_(0). The term deleting the newly prepended
0 is z; every other term cancels the corresponding term of delta h.
At degree zero the equality reads h delta+augmentation h=1, and
h augmentation=1. Thus this is an exact augmented coresolution.
The contraction is levelwise and natural in I; it is not claimed
to be a morphism of B^o.

When I is injective in A, each I_n^(n) is injective by A, so each
V^n(I) is injective in B^o. Therefore this is an actual injective
resolution of N^oI. For a bounded-below injective complex I of A,
form the total target complex

    J^o = Tot_{q,n}(V^n(I^q)),
    d = d_I + (-1)^q delta,
    (J^o)^t = direct-sum_{q+n=t, n>=0} V^n(I^q).  (3.2)

Every sum in (3.2) is finite since I^q=0 below a fixed bound.
Thus J^o is a bounded-below complex of injectives in B^o. The
augmentation N^oI->J^o is a quasi-isomorphism: the levelwise
unaugmented contraction h above, multiplied on target degree q by
(-1)^q, satisfies d h+h d=1-j epsilon. The cross terms involving
d_I cancel because h is natural in I. The levelwise maps epsilon
and j are evaluation at vertex 0 and the augmentation. This proof
does not make any finite-diagonal assertion after applying
Hom(N^oE,-) with E arbitrary.

## 4. Module Ext and an honest unbounded Rlim model

### 4.1 Module Ext in the two total categories

Let M be a module and I injective in A. In B, take an injective
resolution NI->J. By 3.2 and adjunction,

    Ext_B^q(P_n(M),NI)
      = Ext_{A_n}^q(M_0^(n),I_n^(n)) = 0  (q>0).

The equality is obtained by applying Hom to J and using that
evaluation sends its injective terms to injectives. Use the double
complex Hom_B(P_n(M),J^q). Its indices n,q are nonnegative, so its
diagonals are genuinely finite. In one direction the exact source
resolution and injectivity of J^q identify its cohomology with
Ext_B^*(NM,NI); in the other direction the displayed vanishing
identifies it with the cohomology of C^*(M,I). The identification
of its coface maps is exactly the first-face source action and the
last-face target transition in 3.3. By A this cohomology is
Hom_A(M,I) in degree zero and zero in positive degrees.

In B^o, the actual injective resolution 3.5 gives directly

    Hom_{B^o}(N^oM,V^n(I))
       = Hom_{A_n}(M_0^(n),I_n^(n))=C^n(M,I).

Formula (3.1), evaluated on the identity chain, is exactly the
cosimplicial differential in C. The same vanishing follows. These
are relative Ext vanishings; neither NI nor N^oI is being declared
injective in its total category.

### 4.2 Product totalization computes unbounded Rlim

In the category Fun(Delta,Ab), let

    W_n([m]) = Z[Hom_Delta([n],[m])].

These are projective: Hom(W_n,H)=H^n and evaluation is exact.
Their alternating face boundary and the augmentation sending
every generator to 1 give a projective resolution W_*->constant Z.
At [m] this is the augmented chain complex of the ordered simplex
[m]; appending m with sign (-1)^(n+1), exactly as in 3.3 with
constant coefficients, contracts it. Thus its exactness is proved
pointwise. Viewed in cohomological degrees -n, W is a bounded-above
complex of projectives. It is K-projective: for an acyclic complex
H of cosimplicial abelian groups, each Hom(W_n,H) is acyclic, and
the complete filtration by n of Hom(W,H) proves acyclicity by 1.1.

Since lim_Delta H=Hom(constant Z,H), this resolution computes its
unbounded right-derived functor. For a cosimplicial internal
complex G^{a,n}, the resulting complex is naturally isomorphic to

    T^r = product_{n>=0} G^(r-n,n),
    d = d_internal + (-1)^a delta.                (4.1)

For clarity about signs, the unmodified Hom(W,G) differential has
coface coefficient (-1)^(a+n+1). Multiplying its n-th component by

    lambda_n = (-1)^(n(n+1)/2)

changes that coefficient to (-1)^a and leaves d_internal unchanged.
This proves (4.1) at the level of complexes, rather than only at the
level of Ext groups. It applies to an arbitrary internal complex;
in particular no boundedness of G is silently imposed.

The canonical map from an underived limit into this derived-limit
model sends a compatible family to its component in cosimplicial
degree zero and to zero in positive cosimplicial degrees. Indeed,
it is precomposition with the augmentation W->constant Z. A map
from a complex H to the constant cosimplicial complex H gives the
same degree-zero inclusion; its quasi-isomorphism follows also by
contracting the constant cosimplicial direction. These descriptions
fix the direction and normalization of the augmentation used below.

## 5. C: mixed derived Hom, with arbitrary first argument

### 5.1 Definition and invariance

For complexes A' of B^o and B' of B, the levelwise internal Hom and
the transitions in the packet form a cosimplicial complex. The
composition identities in B and B^o imply cosimplicial functoriality,
and the transition maps commute with the internal differential.

When B' is bounded below, take a bounded-below injective replacement
B'->J in B and define RHom^!(A',B') by Hom^!(A',J). By 3.2 every
J_n is a bounded-below injective complex in A_n and is K-injective
by 1.1. Consequently a quasi-isomorphism in A' induces a
quasi-isomorphism in every cosimplicial degree. Exactness in the
functor category is objectwise, so this is a quasi-isomorphism of
complexes in Fun(Delta,Ab).

Two bounded-below injective replacements are homotopy equivalent
over B' in the derived sense. Comparison maps are constructed
using their injectivity and are unique up to homotopy; equivalently
use their K-injectivity to lift the identity represented by the
two quasi-isomorphisms. Applying internal Hom preserves these
homotopies, and the homotopies remain cosimplicial because they
are morphisms in B. This proves independence, covariance in the
derived second variable, and contravariant invariance in the
arbitrary derived first variable. A quasi-isomorphism of
bounded-below targets can be treated by the same comparison
construction. Thus the indicated object is well-defined in
D(Fun(Delta,Ab)).

### 5.2 The concrete mixed complex from injectives of A

Choose a bounded-below injective complex I representing F, with
I^q=0 for q<c. Its image NI need not be injective in B. Nevertheless
every (NI)_n=X(v_n)^*UI is a bounded-below injective complex in A_n,
by A. If NI->J is a bounded-below injective replacement in B, it is
a quasi-isomorphism between such injective complexes after every
evaluation. Hence applying Hom_{A_n}(X(v_0)^*UE,-), for E arbitrary,
gives a quasi-isomorphism at every n. This proves that the mixed
derived object is represented by

    G^(a,n) = product_p Hom_{A_n}(X(v_0)^*UE^p,
                                X(v_n)^*UI^(p+a)). (5.1)

The levelwise homotopy equivalences used to justify this step need
not be compatible across n. Objectwise quasi-isomorphisms are all
that is required here. Applying 4.2 then gives the asserted product
total complex (4.1) as a model of Rlim RHom^!.

### 5.3 The actual augmentation map is a quasi-isomorphism

Full faithfulness of the abelian nerve identifies each equivariant
Hom family with its underlying family in cosimplicial degree zero.
Define

    kappa_0:Hom_A(E,I)->Tot_product G

by this inclusion in degree n=0 and zero in n>0. It is a chain map:
the internal differential respects equivariance and delta of an
equivariant family is zero. We now prove that this actual map is a
quasi-isomorphism for every E, not just a map with isomorphic
cohomology groups by an unspecified comparison.

For every q choose an equivariant splitting I^q->QJ_q->I^q, as in
A. It supplies a contraction, natural in the module M, of

    Hom_A(M,I^q) -> C^0(M,I^q) -> C^1(M,I^q) -> ... . (5.2)

Let n=-1 denote the augmented term of (5.2). Form its product total
for M=E^p, with total degree

    r = q-p+n,

and differential d_internal+(-1)^(q-p)delta, also at n=-1. Call
this augmented total T_aug. The internal differential on Hom is
the one in the packet, including its minus sign for precomposition
by d_E.

There is an explicit isomorphism Cone(kappa_0)->T_aug: it is the
identity on the terms n>=0 and, on the source-cone summand
Hom_A^(r+1)(E,I), it multiplies by (-1)^(r+1). The source-cone
differential is -d_Hom, which agrees after this rescaling with the
internal differential in augmented degree n=-1. The cross term
is also correct, because the horizontal sign there is
(-1)^(q-p)=(-1)^(r+1), giving kappa_0 with coefficient +1.

Regroup T_aug degreewise as a product over target degrees q>=c,
and within each q over n>=-1, with p=q+n-r. The differential from
d_I raises q by one. The remaining differential d_0 preserves q
and consists of source precomposition together with the signed
cosimplicial differential. Let h be the contraction of (5.2). On
bidegree a=q-p,n put

    H = (-1)^a h.

Then d_0H+Hd_0=1. For the cosimplicial part this is exactly
delta h+h delta=1. For the source differential the cross terms
cancel: precomposition changes a to a+1, so the sign in H changes,
and naturality of h in M=E^p identifies the two underlying maps.
For example the two scalar products are
(-1)^(a+1)[-(-1)^a]=+1 and
[-(-1)^a](-1)^a=-1. No naturality with respect to d_I is used.

Every fixed-q associated complex is therefore contractible. The
target degree is bounded below, and the total is the complete
product over those q. Apply 1.1 to conclude that T_aug is acyclic.
Thus kappa_0 is a quasi-isomorphism. This is precisely the point
where the boundedness of the target is used for arbitrary E.
Neither diagonals of Hom(E,I) nor diagonals of (5.1) are assumed
finite. A bounded spectral-sequence argument has not been used
to justify this step.

### 5.4 Identification with the canonical derived augmentation

The equivariant family of maps provides a compatible cosimplicial
family by pulling it back and using either endpoint action; the
two expressions agree by equivariance. Apply the canonical
underived-limit-to-derived-limit map. By the augmented projective
resolution description in 4.2 this is exactly kappa_0. Replacing
NI by J gives the commutative comparison with the mixed derived
definition, and (5.1)->Hom^!(N^oE,J) is a quasi-isomorphism in the
cosimplicial derived category. Therefore the quasi-isomorphism
just proved is the specified canonical

    RHom_A(E,F) -> Rlim_Delta RHom^!(N^oE,NF).

Its independence from representatives follows from 5.1, K-injectivity
of I, and naturality of the canonical augmentation. Splittings were
used solely to prove acyclicity of its cone; they do not define or
alter the comparison morphism.

## 6. B: ordinary derived Hom, including canonical maps

The module Ext assertions in 4.1 alone are not used as an unsupported
extension principle for unbounded complexes. The following actual
complex calculations supply that extension.

### 6.1 The ordinary nerve N

Choose I and J as in 5.2. Since P(E)->NE is a quasi-isomorphism
and J is K-injective in B, precomposition induces a
quasi-isomorphism

    Hom_B(NE,J) -> Hom_B(P(E),J).                  (6.1)

Adjunction 3.2 and the direct sums in P(E) identify the latter with
the product total of Hom^!(N^oE,J). The signs are as follows. A
component Hom_{A_n}(E_0^p,J_n^q) has internal degree a=q-p and
total degree r=a+n. Precomposition with (-1)^n d_E in P(E)
has coefficient -(-1)^(r+n)=-(-1)^a, as required for the
internal Hom differential. Precomposition with partial has
coefficient (-1)^(a+n+1). Multiplication in degree n by
lambda_n=(-1)^(n(n+1)/2) changes this to (-1)^a. Thus we obtain
an actual chain isomorphism to the total convention in C.

This identification is valid for E arbitrary: Hom takes the direct
sums in P(E) to products, and the resulting products are exactly
the ones in 4.1 and 5.1. No finite-diagonal assumption is made.

The canonical nerve comparison is the composite

    Hom_A(E,I) = Hom_B(NE,NI) -> Hom_B(NE,J).

After (6.1) and the chain isomorphism, it becomes the canonical
augmentation into the product total mixed complex. Indeed the
augmentation P(E)->NE is zero in n>0 and in n=0 is the action
augmentation, which under adjunction at level zero is just the
underlying Hom family. Also lambda_0=1. This is exactly the map
proved a quasi-isomorphism in 5.3–5.4. Since (6.1) is a
quasi-isomorphism, the ordinary nerve comparison is one as well.

### 6.2 The ordinary nerve N^o

Use the explicit bounded-below injective replacement
N^oI->J^o from (3.2). Full faithfulness gives

    Hom_A(E,I)=Hom_{B^o}(N^oE,N^oI).

Apply Hom_{B^o}(N^oE,-) to the replacement. In total degree r,
adjunction and the finite sums inside each fixed term of J^o
identify the target graded group with

    product_{n>=0, q>=c}
        Hom_{A_n}(E_0^(q+n-r),I_n^q),

which is exactly the product total of (5.1). This equality is
obtained by reindexing products; it does not replace an infinite
product with a sum. The sign conversion is multiplication of the
component Hom(E_0^p,I_n^q) by

    (-1)^(np).

Indeed the target totalization (3.2) gives horizontal sign
(-1)^q, which after increasing n becomes (-1)^(q+p)=(-1)^(q-p).
Source precomposition in Hom has sign -(-1)^(q+n-p); decreasing
p changes the rescaling by (-1)^n, yielding -(-1)^(q-p).
The target differential d_I is unchanged. These are precisely
the differential signs of (5.1) and (4.1).

Under this chain isomorphism the nerve comparison is again kappa_0:
the augmentation N^oI->J^o lies in n=0, and the rescaling is 1
there. Therefore it is a quasi-isomorphism by 5.3. Since J^o is
K-injective, this proves the required ordinary derived Hom
comparison for N^o.

### 6.3 Choices, arbitrary representatives, and full faithfulness

For any bounded-below injective representative I of F, the
construction prescribed in the question is exactly the map
identified in 6.1 or 6.2. Any other bounded-below injective
replacement in the target category is homotopy equivalent to the
one used here, with the same derived comparison. Likewise,
bounded-below injective representatives of F in A are connected
by comparison maps representing the identity of F, unique in
the homotopy category. All squares of the nerve and mixed maps
commute there because their defining maps are induced by exact
functors and the adjunction augmentations. K-injectivity ensures
invariance under an arbitrary quasi-isomorphism in E. Thus these
are well-defined canonical isomorphisms in D(Ab), independent of
the resolutions, the source representative, and the contractions
used in the proof.

In particular, for E,F in D^+(A), applying H^0, and then applying
the same assertion to every shift of F, identifies all morphism
groups. This proves full faithfulness of the two functors on
D^+(A), hence on D^b(A). More generally the Hom-complex comparisons
hold for E in D(A) and F in D^+(A), as stated. Nothing here proves
full faithfulness for two arbitrary unbounded arguments.

## 7. The first-quadrant spectral sequence in C

For modules M,F choose an injective resolution F->I concentrated
in q>=0. Exactness of the vertex pullbacks gives a resolution

    X(v_n)^*UF -> X(v_n)^*UI,

and its terms are injective in A_n by A. Therefore the vertical
cohomology of

    G^(q,n)=Hom_{A_n}(X(v_0)^*UM,X(v_n)^*UI^q)

is

    E_1^(n,q)=Ext_{A_n}^q(X(v_0)^*UM,X(v_n)^*UF).

Both n and q are nonnegative; hence each total degree has finitely
many terms and a finite filtration. The usual filtration by n of
the total complex therefore gives a convergent first-quadrant
spectral sequence, with no completion ambiguity, abutting by C
to Ext_A^(n+q)(M,F). For each total cohomological degree the
induced filtration is finite and exhaustive, so convergence is
the ordinary strong convergence appropriate to a first-quadrant
double complex.

The total differential is d_I+(-1)^q delta. Consequently

    d_1 = (-1)^q sum_{i=0}^{n+1} (-1)^i (d^i)_*.

For precision, the first coface is pullback along d_0 followed
by precomposition with a^M_01. The last coface is pullback along
d_(n+1) followed by postcomposition with a^F_(n,n+1). The
intermediate cofaces are inverse-image maps with the canonical
endpoint identifications. On Ext these are the maps induced by
the exact inverse images and the endpoint action morphisms. They
can be represented by the chosen injective level resolutions and
their action maps; no assertion that every simplicial inverse
image preserves every injective is required for their definition.
Their canonical nature also follows directly by applying an exact
inverse-image functor to extensions and then the endpoint maps.
All resolution comparisons respect the filtered construction, so
the sequence is natural in M and F.

## 8. D: the bounded essential images and the cone sign

Let T be either nerve, with target category C equal to B or B^o.
Exactness gives H^r(TL)=T H^r(L); thus every object in the bounded
essential image satisfies the stated condition.

Conversely, suppose K in D^b(C) has all H^r(K) in T(A). Induct on
the finite number of possibly nonzero cohomological degrees. A
single cohomology object in degree b is isomorphic to TM[-b],
so is in the image. For the induction step use the truncation
triangle

    tau_{<=b-1}K -> K -> H^b(K)[-b]
                      ->[gamma] (tau_{<=b-1}K)[1].

By induction choose L in D^b(A) and an isomorphism
TL=tau_{<=b-1}K, and choose M with TM=H^b(K). Transport gamma to
a morphism TM[-b]->TL[1]. Full faithfulness on D^b, already proved
in B, gives a unique morphism

    g:M[-b]->L[1]

whose image is that transported gamma. Set H=M[-b] and
X=Cone(g)[-1], interpreting g by a chain-map representative,
for example after a bounded-below injective replacement of L.
By 1.3 the triangle is

    L -> X -> H ->[g] L[1],

with the positive connecting morphism g. The object X is bounded
in cohomology by the long exact sequence, so lies in D^b(A), even
if an injective chain representative has terms arbitrarily far
to the right. The exact functor T carries this triangle to one
whose end terms and connecting morphism agree with the truncation
triangle of K. The triangle comparison axiom then gives an
isomorphism TX->K: its maps on the two end objects are the chosen
isomorphisms, so the middle map is an isomorphism by the long
exact cohomology sequences. This proves the converse.

The use of the connecting morphism and of Cone(g)[-1] makes the
shift and rotation sign explicit. In the direct-sum presentation
L direct-sum H the off-diagonal differential is -g. Replacing
it by +g, while retaining the ordinary inclusion and projection,
would give the opposite connecting map.
The argument is a finite induction and gives no unbounded
essential-image criterion.

## 9. E: internal group-action nerves on slice topoi

The following facts hold for any Grothendieck topos T and any
internal category with a genuine composable-arrow nerve; a group
object action is a special case.

### 9.1 Slice transitions and their adjoints

For a map f:U->V of objects of T, the induced slice geometric
morphism T/U->T/V has inverse image given by pullback over V.
Its left adjoint on objects sends (A->U) to the composite A->V.
Thus every such transition is good.

Fix a ring R of T and restrict it to the slices. A module on T/U
is an internal family of R-modules indexed by U. Pullback along
f reindexes this family and is exact. Its module left adjoint
f_! takes the dependent direct sum over the fiber of f. Its
universal property is

    Hom_{R|V}(f_!M,N)=Hom_{R|U}(M,f^*N).

It is exact. Here is a site-level verification that avoids any
assumption about points of the topos or decidable equality of
internal indices. Work in T/V and choose a site C for it. Regard
U as a sheaf on C; its slice is presented by the category of
elements, with objects (C,u), u in U(C). The dependent sum of a
module M is the sheafification of the module presheaf

    C |-> direct-sum_{u in U(C)} M(C,u).

Restriction sends the u-summand to the restricted-u summand.
The displayed universal property follows from the sheafification
adjunction. A monomorphism of sheaves is injective on every
section module M(C,u), so the displayed direct-sum presheaf map
is a monomorphism. Exactness of module sheafification preserves
that monomorphism. Since a left adjoint is right exact, f_! is
therefore exact. All rings in this construction are restrictions
of R; there is no tensor change of rings. This proves exactness
for arbitrary f, with no geometric flatness assumption. By
adjunction, every such pullback preserves injectives. In
particular (I) holds.

### 9.2 Canonical base change for slices

For a cartesian square of objects of T, reindexing a dependent
product along its base is canonically the dependent product over
the pulled-back family. This is the Beck–Chevalley isomorphism
g^* f_* = f'_* g'^* for slice topoi. Its map is the adjoint of
the pulled-back evaluation/counit map, so it is precisely the
canonical mate required in the question. For sets this follows
from the universal property of pullback and dependent product
in the locally cartesian closed topos. For R-module families the
same description equips the products with their coordinatewise
module operations and gives the same mate on modules. These
statements are about dependent products and their universal
properties; exactness of arbitrary products is not being assumed.

### 9.3 The two squares for the action nerve

Take O=Y and A_1=G times_S Y as objects of the big fppf topos T,
with source y and target gy. Write U_n=G^n times_S Y, interpreting
it as the object of composable n-tuples of arrows. The nerve
identifications are

    U_(n+1) = U_n times_{p_n,O,s} A_1,
    U_(n+1) = A_1 times_{t,O,p_0} U_n.

The first square has maps d_(n+1), q_(n,n+1), p_n, s and is
cartesian; the second has maps q_01, d_0, t, p_0 and is
cartesian. Applying 9.2 proves both specified base-change mates
are isomorphisms for sets and modules. All faces and degeneracies
are slice morphisms, so 9.1 proves goodness, exactness of every
module left adjoint, and (I).

Representable functors of schemes are fppf sheaves, so the group
scheme and its action supply the required internal groupoid for
any group scheme G over S. No flatness or smoothness of G or of
its structural morphism has been used. The nerve pullback squares
are formal composability squares, not assertions about flat
base change for quasicoherent modules on schemes. Thus no hidden
flatness hypothesis is required for the actual slice-topos
statement. As usual a universe may be fixed to form the big site;
that set-theoretic convention is independent of G's geometry.

For coordinates (g_1,...,g_n,y), let

    y_0=y,  y_i=g_i ... g_1 y.

Then p_0 selects y and p_n selects y_n. The first face drops g_1
and changes the starting object to g_1y; an interior face composes
g_(i+1)g_i; the last face drops g_n; degeneracies insert the group
identity. The spectral sequence therefore reads

    E_1^(n,q) = Ext^q_{Mod(R|_(G^n times_S Y))}
                    (p_0^*UM,p_n^*UF)
                => Ext_A^(n+q)(M,F),

with the first/last action maps and sign (-1)^q specified in
Section 7. Sections 5, 6, and 8 apply verbatim to these slices.
This concludes E and does not identify the category with a
separately defined quasicoherent, constructible, Bernstein–Lunts,
or cotangent-complex category.

## 10. Dependency and limitation check

1. Coinduction, enough injectives in A, and the coinduced augmented
   contraction use the one-sided canonical module mate, exact
   inverse images, and enough injectives of A_0. They do not use
   goodness or (I).
2. The last-vertex injectivity assertion uses (I), including its
   n=1 case for t^*. Goodness is retained for the specified total
   categories and their enough-injectives and exactness properties.
3. The B resolution is a source resolution with exact left
   evaluation adjoints. The B^o resolution is a target injective
   resolution with right evaluation adjoints. No two-sided
   base-change axiom or preservation-of-flats hypothesis is
   used in A–D.
4. The mixed target model is levelwise injective, whereas the
   ordinary nerve images need not be globally injective. The
   distinction is used explicitly in every replacement step.
5. The unbounded Rlim is computed by a projective resolution of
   the constant cosimplicial group and an actual product total.
   The arbitrary-first-argument assertion is proved using the
   complete bounded-below target-degree filtration; it is not
   inferred from module Ext vanishing alone.
6. Coinduced contractions are natural in the first module. The
   chosen contractions of different injective coefficient terms
   need not commute with their differential. The complete
   filtration proof was designed to avoid that unjustified
   compatibility assumption.
7. The essential-image proof is bounded and its cone is
   Cone(g)[-1]=Cone(-g[-1]), with positive connecting morphism g. No
   unbounded image criterion follows from this finite induction.
8. All group-action conclusions are statements on the slices of
   the fppf topos with a ring restricted from that topos. No
   separate geometric derived-category identification is made.

This completes the original, statement-only reconstruction of A–E.

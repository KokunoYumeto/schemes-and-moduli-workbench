# Independent re-proof: lifting to a pro-Artinian target

Date: 29 November 2026. Checker: GPT-6 Astra (OpenAI), ChatGPT Pro mode,
effort setting inherited and not exposed, worker `/root/inventory`, this run.

## Scope and independence

This is a same-model independent re-proof from the statement supplied by the
parent worker. It is not a check by another model family and not a human check.
Before this derivation I had read the inventory schema, ledger metadata, the
first 120 lines of the unrelated SA14 portion of the ledger, and the metadata
of two SA23 entries. An automated parser had processed statement blocks. I had
not opened or read the earlier proof of this restoration, nor another worker's
proof or mathematical notes on it. The proof below was derived from the
statement, including the parent's clarification that A and B may have
arbitrary ring topologies.

## Statement checked

Let A and B be commutative topological rings, and let A -> B be continuous.
Assume B is formally smooth over A in the following topological sense: every
continuous A-algebra map from B to a discrete A-algebra lifts continuously
through every square-zero surjection of discrete A-algebras. Assume also that
the square H^2 of every open ideal H of B is open.

Let C be a commutative topological A-algebra with a directed basis (U_lambda)
of open ideals. Assume C/U_lambda is Artinian and that the canonical map

    C -> lim_lambda C/U_lambda

is an isomorphism of topological rings. Let J be a closed ideal of C whose
image in every C/U_lambda is nilpotent. Then every continuous A-algebra map

    f : B -> C/J

has a continuous A-algebra lift B -> C.

The conclusion holds. Here and throughout, C/J has its quotient topology, and
the inverse limit hypothesis in particular says that C is Hausdorff and
complete. Rings and maps preserve the identity. The ordinary axiom of choice
is used in the compactness argument and the countable induction.

## 1. Algebraic compactness of Artinian modules

**Lemma 1.** Let R be a ring and (M_i) an arbitrarily indexed family of
Artinian R-modules. Consider any family of affine R-linear equations, each of
which depends on only finitely many variables x_i in M_i and takes its values
in some R-module. If every finite subsystem has a solution, then the whole
family has a solution.

**Proof.** First, an Artinian R-module M has the following property: every
family of cosets of submodules with the finite intersection property has
nonempty total intersection. Each finite intersection is a nonempty coset of
a submodule. Among the underlying submodules of these finite intersections
choose a minimal one; such a choice is possible by the descending chain
condition. Let a+N be the corresponding finite intersection. Intersecting it
with any further coset gives a nonempty coset whose underlying submodule is
contained in N and still belongs to the family of finite intersections.
Minimality makes that submodule N, and the intersection is therefore all of
a+N. Thus a+N lies in every coset.

Well-order the variable indices. Choose values by transfinite induction,
maintaining the invariant that every finite subsystem of the original
equations together with any finite collection of already prescribed variable
values has a solution. At the next coordinate i, take all sets of possible
values of x_i arising from these finite systems. They are nonempty cosets of
submodules of M_i: the finite systems have affine linear solution sets, and
projection to coordinate i is linear. They have the finite intersection
property because any finite list of systems can be replaced by their union.
The preceding paragraph gives a value of x_i belonging to every such set.
That choice preserves the invariant. At a limit ordinal the invariant still
holds because any finite list of already prescribed coordinates occurred
before some earlier stage. After all coordinates have been chosen, any one
original equation, together with the values of its finitely many variables,
is solvable by the invariant, so those chosen values satisfy it. This proves
the lemma. No countability or surjectivity of transition maps is used. QED.

## 2. Closed quotients are complete

**Lemma 2.** If C satisfies the hypotheses on the target above and K is any
closed ideal, then C/K, with its quotient topology, is canonically
isomorphic to

    lim_U C/(K+U).

Every quotient C/(K+U) is Artinian. Thus C/K again has a basis of open ideals
with Artinian quotients and is Hausdorff and complete.

**Proof.** The ideals (K+U)/K form a neighborhood basis of zero in C/K.
They are open, and their corresponding quotients are quotients of the
Artinian rings C/U, hence Artinian. Closedness gives

    intersection_U (K+U) = K,

which proves injectivity of the canonical map.

For surjectivity, let (t_U) be a compatible element of the displayed inverse
limit. Introduce variables x_U in the C-modules C/U. Impose the compatibility
equations for the x_U and the equations saying that the image of x_U in
C/(K+U) is t_U. All these equations are affine C-linear and involve finitely
many variables. Each C/U is Artinian as a C-module: its C-submodules are
exactly the ideals of the Artinian ring C/U.

Every finite subsystem has a solution. Choose an open basis ideal W
contained in the finitely many U appearing in that subsystem, choose a
representative c in C of t_W, and put x_U=c mod U at the required
coordinates. Compatibility of the t_U gives all required equations. Lemma 1
therefore produces a simultaneous solution (x_U). Completeness of C supplies
the corresponding c in C, which maps to (t_U). Finally, the canonical map is
a topological isomorphism because on both sides the displayed quotient maps
define the same neighborhood basis. QED.

## 3. Lifting across a square-zero pro-Artinian extension

**Lemma 3.** Let D be a complete Hausdorff linearly topologized A-algebra with
Artinian discrete quotients D/U. Let I be a closed ideal with I^2=0. Under the
assumptions on A and B in the checked statement, every continuous A-algebra
map f:B -> D/I lifts continuously to D.

**Proof.** For each open basis ideal U, compose f with

    D/I -> D/(I+U).

The resulting continuous map f_U has a continuous A-algebra lift

    g_U : B -> D/U

by formal smoothness, since D/U -> D/(I+U) is a surjection of discrete
A-algebras with square-zero kernel I_U=(I+U)/U. Choose one g_U for each U.
The chosen g_U need not be compatible.

We correct them by derivations. For every U and b in B introduce a variable
d_{U,b} in the D-module I_U. This module is Artinian because it is an ideal
of the Artinian ring D/U. Impose the equations

    d_{U,b+c} = d_{U,b} + d_{U,c},
    d_{U,bc} = g_U(b)d_{U,c} + g_U(c)d_{U,b},
    d_{U,a} = 0  for every a in the image of A,

and, whenever V is contained in U,

    d_{U,b} - image(d_{V,b}) = image(g_V(b)) - g_U(b).

The right side of the last equation lies in I_U because both maps become
f_U in D/(I+U). Multiplication by g_U(b) is a D-linear endomorphism of I_U;
the quotient maps I_V -> I_U are D-linear. Thus every equation is affine
D-linear, involving finitely many variables. The notation d_{U,a} in the
third equation means d evaluated at the image of a under A -> B.

Every finite subsystem is solvable. Choose W contained in all the finitely
many U that occur and take a formal-smoothness lift g_W:B -> D/W. For each
participating U, the map

    b |-> image(g_W(b)) - g_U(b)

is an A-derivation into I_U. Indeed it is the difference of two ring maps
that agree modulo a square-zero ideal; expanding a product makes the product
of the two differences vanish. These derivations satisfy every compatibility
equation because they all come from the same map g_W. Lemma 1 now gives a
simultaneous solution to all the equations.

Set h_U(b)=g_U(b)+d_{U,b}. The derivation identities and I_U^2=0 show that
h_U is an A-algebra map; preservation of 1 follows from d_{U,1}=0. The
compatibility equations make the h_U compatible. Consequently completeness
of D gives an A-algebra map

    h : B -> lim_U D/U = D.

It remains to prove continuity; merely constructing an algebraic inverse
limit map would not suffice. The kernel H_U=ker(f_U) is an open ideal of B
because f_U is continuous and its target is discrete. Any algebraic lift of
f_U to D/U sends H_U into the square-zero ideal I_U, and therefore kills
H_U^2. The assumed openness of H_U^2 makes that algebraic lift continuous.
In particular every h_U is continuous. Since D has its inverse limit
topology, h is continuous. Finally h agrees with f modulo I: they agree
modulo I+U for every U, and intersection_U(I+U)=I because I is closed.
This proves the lemma. QED.

This proof explicitly avoids the false inference that an arbitrary inverse
system of nonempty sets, or even one with some surjective transition maps,
automatically has an inverse limit. The inverse limit here exists because
the compatibility problem is affine linear over Artinian modules, and its
finite subsystems have been proved solvable.

## 4. The nilpotent-image filtration

Put K_n=closure(J^n) in C for n>=1. Then K_1=J. For positive r,s one has

    K_r K_s contained in K_{r+s}.

To see this, work modulo any open ideal U: an element of K_r has the same
residue as an element of J^r, and similarly for K_s. Their product modulo U
therefore belongs to the image of J^{r+s}. Since this holds for every U,
the product belongs to its closure. In particular K_n^2 is contained in
K_{n+1} for every n>=1.

For every open U the image of J in C/U is nilpotent, so J^n is contained in
U for some n. An open additive subgroup is closed; consequently K_n is also
contained in U. Thus the descending sequence K_n tends to zero in the
original topology, even though its members need not be open.

By Lemma 2 each C/K_n is a complete Hausdorff ring with Artinian discrete
quotients. The maps

    C/K_{n+1} -> C/K_n

are continuous surjections with closed square-zero kernels K_n/K_{n+1}.
Starting with f_1=f, Lemma 3 inductively gives compatible continuous maps

    f_n : B -> C/K_n.

We finally verify the identification C=lim_n C/K_n, which must not be
silently inferred from ordinary adic completeness. For a compatible tuple,
choose representatives c_n in C. For m>=n, compatibility gives
c_m-c_n in K_n. Since K_n tends to zero, (c_n) is Cauchy in the original
topology and hence has a limit c in C. Closedness of K_n gives
c-c_n in K_n for every n, so c represents the tuple. Uniqueness follows
from intersection_n K_n=0, which in turn follows from Hausdorffness and the
fact that K_n tends to zero.

The resulting algebraic map h:B -> C is continuous. For any open basis
ideal U choose n with K_n contained in U. Its composition with C -> C/U
is the continuous map f_n followed by the continuous quotient
C/K_n -> C/U. Hence every finite-quotient component of h is continuous,
which is continuity in the topology of C. The first component of h is f,
so h lifts f. This completes the proof of the checked statement.

## Hypothesis audit

* No ideal basis for A or B was used. An open ideal H_U of B arises as the
  kernel of the particular discrete quotient map f_U.
* Formal smoothness was used only for discrete square-zero extensions.
* Openness of open-ideal squares was used exactly to make the algebraic
  compatible corrections continuous. It is not replaced by an unstated
  finite-generation assumption.
* Artinianness was used as the descending chain condition on the modules
  D/U and I_U, enabling affine compactness. Finite underlying sets, finite
  residue fields, or a countable ideal basis were not assumed.
* Closedness of J gives K_1=J and equality from all quotient congruences.
* Nilpotence of the image of J in each quotient ensures that K_n tends to
  zero. It need not have a uniform exponent as U varies.
* Completeness and Hausdorffness of C were used to recover maps and elements
  from compatible residue data. Quotient completeness was proved rather
  than assumed.

## Outcome

Confirmed with a complete same-model independent re-proof of the full
statement. The argument handles arbitrary directed index sets, constructs
compatible lifts through a justified affine compactness principle, proves
completeness of closed quotients, and checks continuity at both lifting
stages. No computation or formal certificate was performed.

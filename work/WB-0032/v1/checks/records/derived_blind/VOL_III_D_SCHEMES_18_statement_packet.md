# Paper XVIII: statement-only reconstruction packet

This packet contains definitions, proposed conclusions, and explicit example data. It contains no proof. Reconstruct the six main results A–F independently. Record failed attempts and unresolved steps. Before any target or supplied-source proof is opened, save an immutable complete original reconstruction, its SHA256, an exposure record, and a seal. Do not read source returns, source-audit reports, other workers' notes, or a manuscript before that seal. Standard general background may be used, but disclose any external theorem actually opened and do not search for this particular problem's solution. State the same-model limitation. A later source-aware self-audit must be a separate artifact; never rewrite the original.

## Common conventions

Index categories are small in a fixed universe; topoi are Grothendieck topoi. Rings are unital, possibly noncommutative, and modules are left modules, with flatness tested against right modules. A geometric inverse image is denoted a^{-1}. An essential geometric morphism has a left adjoint to a^{-1} on sheaves of sets. For a ring map R→a^{-1}S, write a^* for inverse image followed by scalar restriction, an exact functor from S-modules to R-modules, and a_! for its module left adjoint when it exists. A free module R[T] is free on an object T of the topos, not necessarily an external sum of copies of R.

Complexes have cohomological grading, V[r] is concentrated in degree −r, d_{C[r]}=(-1)^r d_C, and Cone(f)^m=Q^m⊕P^{m+1} with differential (y,x)↦(d_Q y+f x,−d_P x). A chain complex in degree r≥0 is placed in cohomological degree −r. For Hom, d(h)=d_target h−(−1)^{deg h}h d_source. The total of a bar with chain degree r and internal cochain degree m has degree m−r and differential ∂+(−1)^r d_internal. Any alternative convention must be accompanied by its explicit change of signs.

## A. Second-total derived adjoints without transition flatness preservation

Let X over I and Y over J be good fibred topoi: every transition inverse image on sheaves of sets is essential. For g:i→i', the source ring has a map A_i→g^{-1}A_{i'}, and g^*:Mod(A_{i'})→Mod(A_i) is the exact scalar-restriction inverse image. A second-total module E consists of E_i and compatible maps E_i→g^*E_{i'}, equivalently g_!E_i→E_{i'}. Define the target category similarly. These categories are denoted A and B; evaluation R:A→∏_i Mod(A_i) is exact and conservative.

Let v:I→J and u_i:X_i→Y_{v(i)} give a coherent morphism of fibred topoi, with ring maps A_i→u_i^{-1}B_{v(i)}. The resulting u^*:B→A is levelwise inverse image with scalar restriction and is exact. Assume (L): every u_i is essential on sheaves of sets. For j∈J let I/j have objects (i,f:v(i)→j) and arrows g with f'v(g)=f. Assume (H): every composite f_!u_{i!} preserves short exact sequences all of whose three terms are flat. No condition that g_! preserve arbitrary flat objects or exact sequences of flat objects is imposed.

The assertions to reconstruct are these.

1. The module left adjoints exist; the mate isomorphisms u_{i'!}g_!≅v(g)_!u_{i!} are coherent; u_! exists with (u_!E)_j=colim_{I/j}f_!u_{i!}E_i, including the transports determined by the mates and the E structure maps. If F⊣R is induction from levels, then (FP)_j=⊕_{g:i→j}g_!P_i.
2. Let C be the class F(P), where each P_i is a sum of free modules A_i[T]. Every bounded-above complex admits a quasi-isomorphism from a complex whose terms are in C. Every such complex computes an everywhere-defined Lu_!:D^−(A)→D^−(B), with arbitrary differentials between the induced terms. No compatibility of the differentials with a chosen inducing family is assumed.
3. For E∈D^−(A), K∈D^+(B), the canonical adjunction lifts to an isomorphism of actual derived-Hom objects in D(Ab): RHom_B(Lu_!E,K)≅RHom_A(E,u^*K). Do not identify a Hom-group adjunction with this stronger assertion without justification.
4. Put T=FR, and let B_r(E)=T^{r+1}E, with faces T^a ε T^{r−a}, a=0,…,r. For a bounded-above complex E with levelwise-flat terms, Lu_!E is the total of u_!B_•(E). Its j-th level in bar degree r has the natural expansion

   ⊕_{i_0→…→i_r, f:v(i_r)→j} (f v(g_r)…v(g_1))_!u_{i_0!}E_{i_0}.

   If H holds on all short exact sequences, the same bar formula holds for arbitrary bounded-above E. If v=id_I, then (Lu_!E)_i≅Lu_{i!}(E_i) for every E∈D^−(A), without a flatness hypothesis on E itself.
5. For levelwise-flat bounded-above E, define D_j(E)(i,f)=f_!u_{i!}E_i with its stated mate transports. Then (Lu_!E)_j≅L colim_{I/j}D_j(E). Specify the sign relating the comonad face order to the source-indexed usual category bar. This claim does not extend to unbounded complexes without an additional argument.

Also reconstruct or refute the following concrete ancillary assertions, retaining their distinct scopes.

* On B C_2→Set with constant Z, the module left adjoint is coinvariants and fails to preserve both flat objects and flat short exact sequences. Use Z with the sign action and the exact sequence 0→Z_sign→Z[C_2]→Z_triv→0, where 1↦1−s. Over the two-object source index a→b, either rationalize into the same fibred target (levels B C_2 and Set with Q), or into the punctual Q target by the structure morphisms. These supply (L),(H), while source transition condition (F) fails. Check each variant's actual total adjoint.
* For a constant-Z example with a nonzero exact total adjoint, let C_0 have a,t, End(a)=Z, a unique h:a→t with hz^n=h, and terminal t. Let C_1=[0→1]. The functor q sends a↦0,t↦1,z^n↦id_0,h↦(0→1). Use X_i=Set^{C_i}, the transition with inverse image precomposition by q, and structural maps to Set. The three diagrams supported at a with values Ze_1, Z^2, Ze_2, and unipotent action z(e_1)=e_1,z(e_2)=e_1+e_2, give a flat short exact sequence whose left Kan extension is not exact. The total u_! is evaluation at the terminal object of the last level.
* The structural essential morphism Sh(S^1)→Set with constant Z also has a module left adjoint that fails exactness on flat local systems: use the same unipotent rank-two monodromy. No uniform nilpotence or assertion about global freeness is implicit.

## B. A first-total obstruction and precise repairs

For first-total modules the ring transition has the other orientation g^{-1}A_{i'}→A_i, and g^*N=A_i⊗_{g^{-1}A_{i'}}g^{-1}N. An object has maps g^*E_{i'}→E_i. Evaluation is exact and conservative, and induction from levels is (E_!P)_j=⊕_{g:j→i}g^*P_i. For a morphism u as above with compatible scalar-restriction u^*, the level adjoints exist under (L), and

(u_!E_!P)_j=⊕_{i, f:j→v(i)} f^*u_{i!}P_i.

Even exactness of every outer f^*u_{i!} on all modules does not in general make the standard bar on an arbitrary module compute Lu_!.

Here are explicit data for the failure. Let k be any field, A=k[t], q:A→k send t to 0, I={a→b}, J a point. Let X_a=Set, X_b=Set^{c→d}, Y=Set. The transition inverse image is evaluation at c. The level u_b inverse image is the constant-diagram functor, and u_a=id. The ring at X_b is (A→k), at X_a is k, and at Y is k; all compatibilities use q and identities. A first-total module is a tuple

(V,W,Z; α:k⊗_A V→W, β:k⊗_A V→Z).

Here V is an A-module and W,Z are k-vector spaces. The exact inverse image takes N to (N,N,N;1,1), with A acting through q. Its left adjoint is the cokernel of (α,−β):k⊗_A V→W⊕Z. Let M=(k,0,0;0,0).

The proposed conclusions are Lu_!M≅k[2]⊕k[1], whereas applying u_! to the ordinary normalized standard bar gives k[1]. The comparison can be identified with the projection k[2]⊕k[1]→k[1], with coefficient +1 after an explicit consistent choice of isomorphisms. Reconstruct a resolution and the actual chain comparison, not just the dimensions of cohomology. The noninvertible first-total transition mate must also be identified.

A sufficient repair for arbitrary bounded-above inputs is exactness on all modules of every composite

f^*u_{i_0!}g_1^*…g_r^*,

where i_0→…→i_r is a source path and f:j→v(i_0), including r=0. Under this hypothesis the first-total left derived functor exists and the standard induced bar computes it. If all source and target topoi are punctual, with arbitrary index categories, exactness of the outer f^*u_{i!} alone implies this path condition. This last assertion is about arbitrary target J, not merely a punctual target index.

## C. One-sided pseudo-categories and the exact nerve obstruction

Let X be a simplicial topos, with X(α):X_n→X_m for α:[m]→[n]. Write v_i for a vertex, e_{ij} for an edge, d_i for a face, and s=X(v_0),t=X(v_1):X_1→X_0. Assume goodness. Assume the first pseudo-category axiom: for every n≥1 the canonical right base-change map

v_n^*s_*→d_{n+1*}e_{n,n+1}^*

is an isomorphism on sheaves of sets. Do not assume the second axiom t^*v_{0*}→e_{01*}d_0^*. Fix a ring on X_0 with invertible equivariance, providing cartesian identified rings on all levels. All module inverse images here are ordinary sheaf inverse images and are exact and flatness preserving.

An equivariant module (M,b) has b:s^*M→t^*M, unit restriction id and e_{12}^*b e_{01}^*b=e_{02}^*b. Its first nerve has level v_n^*M and transition e_{α(m),n}^*b. Its second nerve has level v_0^*M and transition e_{0,α(0)}^*b.

For any module L on X_0, put M=t_!s^*L, with unit η:s^*L→t^*M. The conclusions are:

1. There is an induced equivariant action b characterized by e_{12}^*b e_{01}^*η=e_{02}^*η, and M is left adjoint induction from the underlying module. This uses only the first axiom, in all dimensions needed for associativity.
2. Let Y=Dec_1 X, so Y_n=X_{n+1} and Y(β)=X(β̂), β̂(0)=0, β̂(k+1)=β(k)+1. Let q':Y→X have levels d_0 and let π:Y→X_0 be the first vertices. Write r_n=v_0:X_n→X_0 and A_n=d_{0,n!}r_{n+1}^*L. Define ψ_n:A_n→r_n^*M to be adjoint to e_{01}^*η. The left mates b'_β:A_i→X(β)^*A_m satisfy

   X(β)^*ψ_m b'_β=e_{0,β(0)}^*b ψ_i

   for every β:[m]→[i], including repeated vertices. Thus ψ defines q'^o_!π^{o*}L→ner^o(M); it is not asserted invertible.
3. Nevertheless q'_!π^*L≅ner(M) on the first total topos, without the second axiom. To specify the actual coefficient diagram, let J_n=(Δ/[n])^op, and put G_{n,L}(α:[i]→[n])=X(α)^*A_i. Its arrows are the left mates b'_γ. Let F_{n,L}:[n]→Mod(X_n) have values v_j^*M and arrows e_{jk}^*b. There is a natural θ:G→F∘inf with θ_α=X(α)^*ψ_i. Both colimits are F(n), although G and F∘inf need not be isomorphic as diagrams.
4. If every d_{0,i!} preserves flat short exact sequences, Lq'_! exists on bounded-above complexes. For flat L, its value on π^*L, at level n, is the category bar C_•(J_n,G_{n,L}) with source-indexed coefficients: C_r=⊕_{α_0→…→α_r}G(α_0), the first face uses the coefficient map, and the remaining faces delete objects or compose arrows. The augmentation is the map to F(n) of part3. Prove adaptedness for arbitrary differentials, not only a single-object bar.
5. For specified L, the necessary and sufficient extra condition for the canonical second-total comparison to be an isomorphism is BC_L: every ψ_n is an isomorphism. This condition also gives an explicit levelwise chain contraction of the augmented first-total bar; with the flatness and exactness conditions in part4 it gives the derived first-total identity. The assertion uniform in L is equivalent to BC_L for every module L. Full two-sidedness implies it.
6. Without BC_L, define the homological cone T_{n,L}=Cone(C(θ)) by T_r=C_r(J_n,F inf)⊕C_{r−1}(J_n,G), differential (y,x)↦(∂y+C(θ)x,−∂x). The first-total augmentation is a levelwise chain homotopy equivalence exactly when every T_{n,L} is contractible. Under part4's hypotheses, its derived comparison is an isomorphism exactly when every T_{n,L} is acyclic. Do not infer a global contraction in the category of total modules from levelwise contractions.

## D. Explicit failures in every prescribed degree

Fix d≥2. Let K=Δ[d+1]/sk_{d−1}Δ[d+1] as a pointed simplicial set. Its nonbasepoint n-simplices are the nondecreasing maps [n]→[d+1] having at least d+1 distinct values. Operators act by restriction, with an image of at most d values replaced by the basepoint *. Let C_n have these simplices as objects, identities, and one arrow a→* for each a≠*, with no other nonidentity arrows. Let X_n=Set^{C_n}, with inverse images by precomposition, and constant ring Z. Then X_0=X_1=Set and s=t=id.

Proposed assertions: this is good and satisfies the first pseudo-category axiom in every degree; every transition module left adjoint is exact and preserves flat modules; all vertex inverse images preserve injectives. Thus the additional condition (I) does not repair the failures. It is not two-sided, and these transitions are not all localization morphisms.

For L=Z, at level d and x=(1,2,…,d+1), the canonical ψ_d is the fold Z²→Z. More generally A_n(*)=L, and at a nonbasepoint simplex φ the value is ⊕_{a=0}^{φ(0)}L, with its fold to *. The simplicial transport keeps an extension label a when the restricted simplex remains nonbasepoint, and folds when it becomes *. Induction and both nerves of L are constant.

At level d, the first-total derived image has H^0 equal to the constant Z module and H^{−d} equal to the module supported only at x, with value Z and zero arrow to *. Every other cohomology module vanishes. The same statements hold over any field k, replacing Z by k. The underlying augmented first-total complex is not acyclic and hence not contractible.

For d=2, a finite model is the face poset of two distinct triangles glued along their entire boundary: three vertices, three edges, two maximal triangles. Its opposite poset has strict-chain counts 8,18,12 in degrees0,1,2 and none higher. Prove its integral homology and specify an oriented primitive degree2 generator. If finite computation is used, author and run a new reproducible exact certificate; finite simplicial checks must not replace the all-degree proof. No old certificate program or output is provided.

## E. Uniform restricted base change is strictly weaker

The following defines another good simplicial presheaf topos over constant Z. Let M={1,a}, a²=a, ordered a<1, and let B=N(M), B_n=M^n with coordinatewise order and basepoint all1. Attach to this simplicial set a nondegenerate2-simplex x with all faces *, a3-simplex y with faces (x,x,*,*), and a3-simplex z with faces (x,s_1a,s_1a,s_1a). Let K be the resulting simplicial set. Define a simplicial map ℓ:K→B, identity on B, by ℓ(x)=(1,1), ℓ(y)=(1,1,1), ℓ(z)=(a,1,1).

Let C_n be the preorder on K_n generated by:

* the coordinatewise base order on B_n;
* k≤ℓ(k) for every k;
* zα≤(s_0x)α and zα≤yα for every simplicial operator α:[n]→[3].

Set X_n=Set^{C_n}. The assertions are that these data define simplicial categories in all degrees; every C_n has terminal object *; C_0 is a point and C_1=[a→1]; the first pseudo-category axiom holds in all degrees; and ψ_n(L) is an isomorphism for every abelian group L and every n. Nevertheless full two-sidedness fails. At n=2 take the flat diagram Q on C_1 with Q(a)=0,Q(1)=Z. The second-square left base-change map

d_{0!}e_{01}^*Q→v_0^*t_!Q

at x is the fold Z²→Z. Verify the cell attachments, all-degree axioms, and the actual comma category determining that map. Do not add a claim that every left adjoint here is exact; that stronger property belongs to example D.

## F. Localization transitions force Segal and two-sidedness

Let T be a topos and A→C, A→B, B→D, C→D a commutative square, denoting the maps g,p,h,q respectively. For a map of objects use r^*:T/V→T/U for pullback, r_! for composition and r_* for dependent product. The canonical right base-change map h^*q_*→p_*g^* is invertible if and only if (p,g):A→B×_D C is an isomorphism. Give the correctly typed conjugate transformation and justify the equivalence; arbitrary partial mates need not preserve invertibility.

Now let N:Δ^op→T be a simplicial object and X_n=T/N_n with its localization transitions. Goodness is automatic. The first pseudo-category axiom is equivalent to every right Segal map

(d_{n+1},e_{n,n+1}):N_{n+1}→N_n×_{N_0}N_1

being invertible, and equivalent to every adjacent-edge map N_n→N_1×_{N_0}…×_{N_0}N_1 being invertible. Under these conditions all left Segal maps (e_{01},d_0):N_{n+1}→N_1×_{N_0}N_n are invertible, so the second pseudo-category axiom follows. No points, enough-points hypothesis, or Boolean logic is assumed.

## Delivery boundary for the reconstruction

Produce a coherent proof or precisely identify any false statement or remaining gap for each A–F. Keep exactness on all modules separate from exactness on flat short exact sequences. Keep first and second ring orientations and total categories separate. Seal the original before asking for target/source exposure. This packet is a candidate statement collection, not a certification that every assertion is correct.

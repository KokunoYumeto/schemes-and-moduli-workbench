# Paper XX: statement-only reconstruction packet

Created30November2026 after Paper XIX completed. This packet contains proposed statements and declared standard background, without their proposed proofs. It is not a manuscript and claims no novelty. All rings are commutative with identity; all group actions and torsors are right actions unless specified. Algebraic spaces and stacks use the fppf topology. A torsor means a sheaf with a group action which becomes equivariantly isomorphic to that group on an fppf covering.

## Proposed main theorem A: the homogeneous quotient and flatness

Let S be a scheme, n a positive integer, H=GL(n,S), and G a closed subgroup scheme of H which is of finite presentation over S. Form the fppf sheaf quotient Q=H/G for the right multiplication action. Then Q is an algebraic space if and only if G is flat over S. When these equivalent conditions hold, H→Q is a G-torsor and is faithfully flat and locally of finite presentation.

There is a counterexample to dropping flatness over the dual-number base: for k=F₂ and A=k[ε]/(ε²), the affine A-group G=Spec(A[x]/(εx,x²)) with additive comultiplication x↦x⊗1+1⊗x embeds as the upper-unitriangular subgroup in GL(2,A), is finitely presented but not flat, and GL(2,A)/G is not an algebraic space.

## Proposed main theorem B: effective descent with universal rigidity

Let F be a stack in groupoids on the fppf site of schemes over a base, let U→S be an fppf cover, and let ξ∈F(U). Suppose its automorphism sheaf is trivial: every pullback ξ_T to a U-scheme T has only the identity automorphism. Suppose p₁*ξ and p₂*ξ over U×_S U are isomorphic fppf locally. Then ξ has a unique descent datum, that datum is effective, and the groupoid of its descents with a specified isomorphism after pullback to ξ is equivalent to the terminal groupoid. The descended object has a trivial automorphism sheaf.

In particular, for a finite Galois extension L/k and an object ξ over L of an fppf stack, universal rigidity together with an isomorphism σ*ξ≅ξ for every σ∈Gal(L/k) implies effective descent to k, unique up to unique isomorphism with the specified pullback. This is a descent statement for a chosen cover; it asserts no existence of a least field of definition among arbitrary subfields.

## Proposed main theorem C: finite locally free torsors in Hopf-algebra language

Let R be a ring and B a commutative Hopf R-algebra that is finite locally free as an R-module. Write G=Spec(B). The groupoid of fppf G-torsors over Spec(R) is equivalent, contravariantly on coordinate algebras, to the groupoid of commutative R-algebras C with a coassociative counital coaction ρ:C→C⊗_R B such that C is finite locally free and faithfully flat over R and

β:C⊗_R C→C⊗_R B,  c⊗d↦(c⊗1)ρ(d),

is an isomorphism. Morphisms on the algebra side are R-algebra homomorphisms commuting with the coactions, with direction opposite to the corresponding equivariant maps of schemes. Every such morphism between the displayed objects is an isomorphism. The rank of C equals the rank of B at every point of Spec(R), and C^G=R under the structure map. This description is compatible with base change and with gluing over an arbitrary base scheme.

Faithful flatness cannot be omitted from this criterion: C=0 satisfies the displayed canonical-map isomorphism but defines no torsor over a nonempty base. The theorem makes no finite-locally-free assertion for torsors under a nonflat group scheme.

## Proposed main theorem D: the complete affine α_p torsor groupoid

Let p be a prime and R an F_p-algebra. Let α_p=Spec(R[t]/(t^p)) with additive comultiplication. Define a groupoid whose objects are elements a∈R, whose morphisms a→a' are elements b∈R with a'=a+b^p, whose composition is addition, and whose inverse is negation. The assignment

a↦T_a=Spec(R[z]/(z^p−a)),  ρ(z)=z⊗1+1⊗t,

and b↦the map T_a→T_a' with coordinate pullback z'↦z+b is an equivalence to the groupoid of fppf α_p-torsors over Spec(R). Thus the isomorphism classes are the additive quotient R/{b^p:b∈R}; the automorphism group of each object is {b∈R:b^p=0}. For R=k[u] with k a perfect field of characteristic p, the quotient has k-basis the classes of u^m for positive integers m not divisible by p.

## Declared known background

These standard facts may be used with their exact scope rather than re-proved. An independent reconstruction must state which ones it uses.

* A free action of a flat, locally finitely presented group algebraic space on an algebraic space has an algebraic-space fppf quotient, and the quotient map is an fppf torsor (Stacks Project, Tag06PH).
* For a group algebraic space G→S, the fppf classifying stack BG is an algebraic stack if and only if G→S is flat and locally of finite presentation (Stacks Project, Tag06PL).
* Quotient stacks by flat, locally finitely presented group algebraic spaces acting on algebraic spaces are algebraic.
* Affine schemes, finite locally free morphisms, algebraic spaces, and quasi-coherent algebras satisfy the standard effective fpqc descent statements.
* On an affine scheme, H¹_fppf(G_a)=0; Frobenius G_a→G_a is an epimorphism of fppf sheaves, with kernel α_p.

## Reconstruction boundary

Work only from these statements, basic definitions, and the declared standard facts. Do not open the target manuscript, any source proof in the supplied archive, another worker's output, or a source containing a proof of these proposed assertions before sealing your original reconstruction. No target manuscript exists at packet creation. Attack hidden assumptions, empty-base and zero-algebra cases, morphism directions, topology, representability and base change. If a proposed statement is false, give the precise counterexample and strongest repair supported by your argument. Record all assumptions and imported results. Do not label a reconstruction as a different model or a formal proof.

Write a complete argument, not an outline. Seal the original reconstruction, its input SHA256 and an exposure log with UTC timestamps and0444permissions before requesting any source exposure. Later comparison must be a separate immutable document. Model: GPT-6 Astra(OpenAI),ChatGPT Pro mode; effort not exposed by runtime.

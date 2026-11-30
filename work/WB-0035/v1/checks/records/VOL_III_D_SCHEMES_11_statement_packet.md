# Paper XI: statements for a fresh reconstruction

These are statements only. No proof or source is included. The worker must reconstruct and attack every assertion, preserve the resulting proof before inspecting any literature or another proof, and report every needed correction. The reconstruction is by the same model, not a human check or formal verification.

## Theorem A: graded flatness classification

Let K be a commutative ring. Let A, B and C be nonnegatively graded commutative K-algebras with A_0=B_0=C_0=K and graded K-algebra maps psi:A→B and phi:B→C. Let u:C→B be a graded K-linear section of phi. Suppose the graded A-linear map

v:A⊗_K C→B,  a⊗c↦psi(a)u(c),

is an isomorphism. No component is assumed finitely generated, and phi psi is not assumed to annihilate A_+=⊕_{n>0}A_n. Then psi is injective and

1. B is flat over A if and only if C is flat over K.
2. B is flat over K if and only if A and C are flat over K.
3. C is flat over B if and only if A=K (equivalently A_+=0).
4. For each of the three properties flat, projective and finite projective, all B_n have that property over K if and only if all A_n and all C_n have that property over K.

In particular, K=F_2, A=B=K[e]/(e²) with e of degree one, C=K, psi the identity, phi the augmentation and u the constant section satisfy every hypothesis and have finite free graded pieces, but C is not flat over B.

## Theorem B: section independence and Hilbert series, with their necessary hypotheses

Keep the graded algebras, maps and section of Theorem A, but do not initially assume v is an isomorphism. Assume additionally phi psi(A_+)=0. Then:

1. ker(phi)=psi(A_+)B if and only if v is surjective.
2. If v is an isomorphism for one graded K-linear section of phi, it is an isomorphism for every such section, without finite generation assumptions.
3. Suppose every A_n, B_n and C_n is finite projective over K. For x∈Spec(K), write P_{D,x}(T)=Σ_{n≥0}dim_{κ(x)}(D_n⊗_Kκ(x))T^n for D=A,B,C. If v is surjective, then P_{B,x}≤P_{A,x}P_{C,x} coefficientwise. Under this surjectivity hypothesis, v is an isomorphism if and only if equality holds for every x. If K is local, equality at its closed point suffices.

The following failures must also be checked in full:

(a) Without phi psi(A_+)=0, take K=F_2, A=B=C=K[e]/(e²), with both algebra maps and u the identity. Then v is surjective but ker(phi)≠psi(A_+)B.

(b) Without phi psi(A_+)=0, let K be a field, A=K[x], B=K[x,t], C=K[t], all generators in degree one. Define psi(x)=x and phi(x)=phi(t)=t. The algebra section u(t)=t makes v an isomorphism. The algebra section u'(t)=x does not. All graded components are finite free.

(c) Splitting alone gives no stated Hilbert bound: take K=F_2, A=C=K, B=K[e]/(e²), phi the augmentation, psi and u the constant inclusions.

(d) Hilbert equality alone gives no isomorphism even with augmentation compatibility: take K=F_2, A=B=K[e]/(e²), C=K, psi(e)=0, phi(e)=0 and u the constant inclusion.

## Theorem C: formal projectivity for the target-adic topology

Let (A,m)→(B,n) be a local homomorphism of Noetherian local rings, and let M be a finite B-module. Give A its m-adic topology and M its n-adic topology. Define M to be formally projective over A as follows: for every open ideal J of A, every surjection P→Q of discrete A/J-modules, and every continuous A-linear map M→Q, there is a continuous A-linear lift M→P.

Then M is formally projective over A if and only if M is flat over A. No completeness of A, B or M, no finiteness of B over A, no regularity of the closed fibre, and no equality between the mB-adic and n-adic topologies is assumed.

Please test every hypothesis and every claimed implication, including all assertions about the examples.

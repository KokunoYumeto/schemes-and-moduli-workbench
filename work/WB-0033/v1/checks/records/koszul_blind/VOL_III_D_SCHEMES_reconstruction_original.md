# Preserved original statement-only reconstruction

**Volume prefix:** `VOL_III_D_SCHEMES`  
**Worker:** `/root/koszul_blind`  
**Date:** 2026-11-29  
**Input boundary:** the four assigned statements A–D only; no target proof or mathematical literature consulted.  
**Status of this record:** original complete reconstruction, to be preserved unchanged.

## 0. Verdict, conventions, and identified background

All four proposed statements are correct with the conventions in the task. The arguments below address the arbitrary-module hypothesis in B, the absence of a finite-projective-dimension hypothesis in A, the non-Noetherian local example C, and the completeness requirement in D.

Write `S = R/I`. Koszul complexes have homological differential determined by `d(e_i)=f_i`. All tensor products and modules are unital. A regular sequence includes the requirement that its final quotient module be nonzero. Koszul regularity does not include that requirement.

The following are used as standard elementary homological-algebra background: projective resolutions and their comparison theorem; the long exact sequences for Tor, Ext, and homology; the convergent spectral sequences of a first-quadrant double complex; the canonical algebra structure on a derived tensor product of commutative algebras; and exactness of localization. The finite-presentation criterion saying that a finite module locally free at every prime is projective, and the fact that finite projective modules over a local ring are free, are standard commutative-algebra background. The specific spectral-sequence detection, multiplicative resolution, Nakayama argument, associated-graded argument, and filtered convergence needed here are proved below rather than inferred from these background items.

We also use Nakayama's lemma in its elementary form: if a finite module `L` over a local ring satisfies `L=JL` with `J` contained in the maximal ideal, then `L=0`. The determinant trick proves this: a finite generating vector satisfying a matrix equation with entries in `J` is annihilated by an element congruent to `1` modulo `J`, and that element is a unit.

## 1. Three lemmas for Koszul complexes

### 1.1. Koszul self-duality and annihilation

Let `E=R^r` with its specified ordered basis. The pairing

`Λ^q E × Λ^(r−q) E → Λ^r E ≅ R`

identifies `Hom_R(K_R(f),M)^q` with `K_(r−q)(f;M)`, with the harmless degree signs `(-1)^(q(q−1)/2)`. To verify compatibility, for `a` of exterior degree `q+1` and `b` of exterior degree `r−q`, use

`0=d(a∧b)=d(a)∧b+(-1)^(q+1)a∧d(b)`.

Thus the unsigned pairing introduces the factor `(-1)^q` in the differential, which is exactly removed by those signs. Consequently

`H^q(Hom_R(K_R(f),M)) ≅ H_(r−q)(K_R(f)⊗_R M)`.

Wedge multiplication by `e_i` satisfies `d h_i+h_i d=f_i id` on the Koszul complex. Dualizing gives the corresponding nullhomotopy on Koszul cochains. Therefore every Koszul homology and cohomology module is annihilated by `I`.

### 1.2. Ext detection without finiteness assumptions

**Lemma.** For any ring `R`, finite family `f=(f_1,…,f_r)`, and module `M`, if

`Ext_R^j(R/I,M)=0` for `0≤j<r`,

then `H^q(Hom_R(K_R(f),M))=0` for `0≤q<r`.

**Proof.** Choose any projective resolution `P_•→S`. Form the first-quadrant double cochain complex

`C^(p,q)=Hom_R(P_p,Hom_R(K_q,M))`,

with the usual totalization sign. The `q` index lies between `0` and `r`, so each total degree has finitely many summands and the standard first-quadrant spectral sequences converge to its total cohomology.

Taking cohomology in the `p` direction first gives, in bidegree `(p,q)`, finite direct sums of `Ext_R^p(S,M)`, since `K_q` is finite free. These groups vanish for `p<r`. It follows that total cohomology vanishes in every degree less than `r`.

Taking cohomology in the `q` direction first is legitimate because `P_p` is projective and `Hom_R(P_p,−)` is exact. The second page is

`E_2^(p,q)=Ext_R^p(S,H^q(Hom_R(K_R(f),M)))`.

If some Koszul cohomology below degree `r` were nonzero, choose its least degree `t`. Section 1.1 says `I` annihilates that module, so

`E_2^(0,t)=Hom_R(S,H^t)=H^t ≠0`.

For every page index `a≥2`, an outgoing differential from this term lands in `(a,t−a+1)`, whose second coordinate is less than `t` and whose group is zero. Every incoming differential would have negative first coordinate. Hence `E_∞^(0,t)=E_2^(0,t)≠0`, contradicting the vanishing of total cohomology in degree `t<r`. This proves the lemma. No finite generation, Noetherianity, or bound on the resolution `P` was used. ∎

### 1.3. Koszul regularity implies quasi-regularity for arbitrary modules

**Lemma.** If `H_j(K_R(f)⊗M)=0` for every `j>0`, then the canonical graded map

`(M/IM)[T_1,…,T_r] → ⊕_(n≥0) I^nM/I^(n+1)M`

is an isomorphism.

**Proof.** Put `Q=R[X_1,…,X_r]` and `J=(X_1,…,X_r)`. Regard `M` as a `Q`-module `N` by letting `X_i` act as `f_i`. In particular, `J^nN=I^nM` for every `n`.

Polynomial variables form a Koszul-acyclic sequence on `Q`: multiplication by the next variable is injective on the polynomial ring in the remaining variables, and induction using the mapping-cone description of a Koszul complex proves that `K_Q(X)` is a free resolution of `Q/J`. Tensoring it with `N` gives exactly `K_R(f)⊗M`. Therefore

`Tor_j^Q(Q/J,N)=0` for all `j>0`.

For every `n≥0`, `G_n=J^n/J^(n+1)` is a finite free `Q/J`-module, with its monomial basis of degree `n`. It follows that `Tor_j^Q(G_n,N)=0` for `j>0`.

Starting with `Q/J`, induct on `n` in the exact sequences

`0 → G_n → Q/J^(n+1) → Q/J^n → 0`, for `n≥1`.

The Tor long exact sequence shows both that `Tor_j^Q(Q/J^n,N)=0` for every `j>0,n≥1` and that tensoring each displayed sequence with `N` remains exact on the left. Its resulting kernel identification is

`G_n⊗_Q N ≅ J^nN/J^(n+1)N`.

The left side identifies with the homogeneous degree-`n` polynomials with coefficients in `M/IM`, and the map sends `X^α⊗m` to `f^αm`. Degree zero is the identity of `M/IM`. These degreewise maps are exactly the asserted canonical graded map, so it is an isomorphism. For `r=0`, `I=0` and this conclusion is simply the identity in degree zero, with every positive degree zero. ∎

### 1.4. Ordinary versus Koszul regularity in the finite local situation

For any ring and module, an ordinary regular sequence is Koszul-regular. Induct on its length using the description of `K(f_1,…,f_r;M)` as the mapping cone of multiplication by `f_r` on `K(f_1,…,f_(r−1);M)`. The inductive acyclicity and the injectivity of `f_r` on the previous quotient make all positive homology vanish.

Conversely, let `(R,𝔪)` be Noetherian local, let `M` be finite nonzero, and assume every `f_i∈𝔪`. If the full Koszul complex is acyclic in positive degrees, its mapping-cone long exact sequence makes multiplication by `f_r` surjective on every positive homology module of the prefix complex. Each such module is finite. Nakayama therefore makes every one of them zero. The same exact sequence in degree one says that multiplication by `f_r` is injective on the degree-zero homology of the prefix complex, namely `M/(f_1,…,f_(r−1))M`.

Induction makes the prefix ordinary regular, and then the last injectivity gives regularity of the full sequence. Every quotient needed to be nonzero is nonzero by Nakayama, since it is the quotient of the finite nonzero module `M` by an ideal contained in `𝔪`. For the empty sequence, the positive-homology assertion is vacuous and the ordinary-regular convention holds because `M≠0`.

## 2. Main B: the arbitrary-module Ext criterion

Apply the Ext-detection lemma in Section 1.2 and then the self-duality in Section 1.1. Vanishing in cohomological degrees below `r` gives vanishing in all positive homological degrees of `K_R(f)⊗M`. Thus `f` is `M`-Koszul-regular. Section 1.3 gives precisely the required natural associated-graded isomorphism.

If `R` is additionally Noetherian local, `I` is proper, and `M` is finite nonzero, then every `f_i` lies in the maximal ideal, so Section 1.4 proves ordinary `M`-regularity.

**Quantifiers and degenerate cases.** If `r=0`, the Ext hypothesis is empty, the Koszul complex is `M` in degree zero, and the graded map is the identity. If `M=0`, all hypotheses and both unrestricted conclusions hold, but the ordinary-regular convention does not hold because the quotient is zero; the restricted conclusion expressly assumes `M≠0`. No minimality of the chosen generating family was used. In the finite nonzero local proper-ideal setting, a redundant family cannot satisfy the Ext hypothesis: the conclusion would make it ordinary regular, which in particular precludes that redundancy. Outside that setting, even a unit among the `f_i` is allowed; then `R/I=0`, the Ext hypothesis is automatic, the Koszul complex is contractible, and both sides of the graded map are zero. No unrestricted ordinary-regular conclusion has been asserted.

## 3. Two local algebra lemmas for Main A

### 3.1. Separation of the ideal-adic filtration in a finite local module

Let `R` be Noetherian local, `I⊂𝔪`, and `L` a finite module. Then `∩_(n≥0)I^nL=0`.

Here is a proof of the exact form needed. The Rees algebra `⊕ I^nt^n` is a finite-type `R`-algebra and is Noetherian. The Rees module `⊕ I^nLt^n` is finite over it. For a submodule `N⊂L`, its graded submodule `⊕(N∩I^nL)t^n` is therefore generated in finitely many degrees, at most some `c`. Comparing homogeneous components gives the Artin–Rees equality

`N∩I^nL=I^(n−c)(N∩I^cL)` for `n≥c`.

Indeed, a generator of degree `d≤c` contributes `I^(n−d)(N∩I^dL)`, which is contained in `I^(n−c)(N∩I^cL)`, and the reverse inclusion follows from containment in `N` and `I^nL`. Now let `N=∩I^nL`; it is finite because `L` is Noetherian. The equality at `n=c+1` becomes `N=IN`, and Nakayama gives `N=0`.

### 3.2. A quasi-regular family is ordinary regular over a Noetherian local ring

Suppose `R` is Noetherian local, `I=(f_1,…,f_r)` is proper, and

`(R/I)[T_1,…,T_r] ≅ gr_I R`, with `T_i↦in(f_i)`.

For `r>0`, multiplication by `T_1` is injective on the polynomial module. If `f_1a=0`, the induced graded statement successively forces `a∈I^n` for every `n`, starting with `a∈R`; Section 3.1 then gives `a=0`. Thus `f_1` is a nonzerodivisor.

Furthermore, for every `n≥1`,

`(f_1)∩I^n=f_1 I^(n−1)`.

To prove the nontrivial inclusion, write `f_1a∈I^n`. If `a∉I^(n−1)`, take the largest `m<n−1` with `a∈I^m`; then its nonzero degree-`m` initial class has nonzero product with `T_1`, so `f_1a∉I^(m+2)`, contradicting `n≥m+2`. Hence `a∈I^(n−1)`.

This intersection equality identifies the kernel of

`gr_I R → gr_(I/(f_1))(R/(f_1))`

with the homogeneous ideal generated by `T_1`. The new graded algebra is therefore `(R/I)[T_2,…,T_r]`. Apply the same argument to the Noetherian local quotient `R/(f_1)`, and induct. The final quotient `R/I` is nonzero because `I` is proper. The empty case is immediate.

## 4. The canonical exterior-to-Tor map and its multiplicativity

The construction in this section also supplies the resolution used for the difficult direction of Main A.

### 4.1. A degreewise finite multiplicative free resolution

Let `R` be Noetherian and `I=(f_1,…,f_r)`. Start with the Koszul differential graded algebra `T^(1)=K_R(f)`. It is strongly graded-commutative: odd elements square to zero. Inductively, after the homology in degrees `1,…,n−1` has been killed, choose finitely many cycles representing generators of its degree-`n` homology, and adjoin variables of degree `n+1` whose differentials are those cycles. Use exterior variables in odd degree and divided-power variables in even degree.

The homology generators can be chosen finitely because the ring is Noetherian and the components constructed so far are finite free. A variable of degree `n+1` changes no component of degree at most `n` and adds the selected boundaries into degree `n`; it kills precisely the required homology there without changing lower homology.

For an even variable `z` with `dz=c`, the divided-power differential is `d(γ_a(z))=c γ_(a−1)(z)`. The divided-power multiplication identities and Pascal's identity verify the Leibniz rule. Also `d²=0` because `dc=0` and `c`, being odd, has square zero. For an odd exterior variable, the relation `z²=0` is preserved because `c` is even and `d(z²)=cz−zc=0`. The resulting algebras remain strongly graded-commutative: in the square of an odd element all cross terms cancel and every monomial square contains the square of an odd exterior variable.

The union `T` is a strongly graded-commutative differential graded `R`-algebra with a multiplicative augmentation `T→S`, zero positive homology, and `H_0(T)=S`. Its components are finite free: in any fixed degree only finitely many variables of bounded positive degrees and finitely many monomials can occur. Thus it is an unbounded-above free resolution of `S`, containing `K_R(f)` as a differential graded subalgebra. No assertion that this resolution is finite has been made or used.

### 4.2. The algebra structure and the degree-one identification

Because `T` is a bounded-below complex of free modules, it computes the derived tensor product. The algebra `H_*(T⊗_R S)` is the canonical Tor algebra `Tor_*^R(S,S)`. To see explicitly why the multiplication is the canonical one, `T⊗_R T` represents `S⊗_R^L S`; the algebra map `T⊗T→T⊗S` is a quasi-isomorphism because tensoring the resolution map with the bounded-below free complex `T` preserves quasi-isomorphisms. Tensor-product multiplication in `T⊗T` represents the multiplication obtained from that of `S` in the derived category, and the indicated quasi-isomorphism preserves it.

The exact sequence `0→I→R→S→0` gives the canonical isomorphism

`Tor_1^R(S,S) ≅ I/I²`.

Concretely, the class of `e_i` in `T_1⊗S` maps, by lifting and taking its differential, to the class of `f_i` in `I/I²`. Every degree-one class is represented by a linear combination of the `e_i`, since `T_1=R^r`, and every such class has square zero in the strongly graded-commutative algebra. The inverse of the displayed canonical isomorphism therefore extends, by the universal property of the exterior algebra, to a canonical algebra map

`Λ_S(I/I²) → Tor_*^R(S,S)`.

This description is independent of the chosen family and resolution: degree one is the intrinsic connecting-map identification, the target multiplication is the intrinsic derived-tensor multiplication, and exterior-algebra extension is unique. In particular, the map induced by the differential graded inclusion `K_R(f)→T`, after tensoring with `S`, is precisely this exterior map after passage from `S^r` to the conormal module. This justifies multiplicativity, not merely a degreewise module identification.

### 4.3. A finite free Nakayama lemma for complexes

Let `(R,𝔪)` be local and `C_•` a bounded-below complex of finite free modules. If `C⊗_R k` is acyclic, then `C` is acyclic, indeed split contractible.

After shifting, start in degree zero. Exactness modulo `𝔪` makes `d_1:C_1→C_0` surjective modulo `𝔪`; its finite cokernel is zero by Nakayama, so `d_1` is surjective and splits. Its kernel is a finite projective, hence free, module. Remove the resulting contractible summand and repeat in the next degree. The induction provides a split exact complex in every degree. This argument remains valid for an infinite complex because every individual step involves only two adjacent finite modules.

Also, a bounded-below acyclic complex of projective modules is split contractible without local or finiteness assumptions: the same induction starts with a surjection onto its projective lowest component and successively splits. Consequently, if `C⊗_R S` is acyclic, it stays acyclic on tensoring with any `S`-module, in particular the residue field.

## 5. Main A: the Noetherian regular-ideal characterization

### 5.1. Localization conventions

All three global conditions can be checked at primes containing `I`. Localization commutes with ideal powers, conormal modules, symmetric and exterior powers, and the canonical maps in question. Tor commutes with localization by applying localization to a free resolution. The conormal module is finite over the Noetherian ring `S`; if all its localizations at primes of `S` are free, it is projective by the standard finite-presentation local criterion. A map of modules is an isomorphism when it is so at every prime. These observations allow the following local arguments to be globalized degree by degree.

### 5.2. (iii) implies (i) and (ii)

Work at a prime containing `I`, so the ring is local and `I` is generated by a regular sequence `f_1,…,f_r`. Section 1.4 shows the Koszul complex resolves `S`. Section 1.3 with `M=R` gives

`S[T_1,…,T_r] ≅ gr_I R`.

Its degree-one component identifies `I/I²` with the free module having basis the classes of the `f_i`, and the full map is the canonical symmetric-algebra map in (i).

Tensoring the Koszul differential graded algebra resolution with `S` makes its differential zero. Its homology algebra is `Λ_S(S^r)`, and Section 4.2 identifies its algebra map with the canonical exterior-to-Tor map. Thus (ii) holds locally. Globalizing by Section 5.1 yields both stated global conditions, including projectivity of the conormal module.

### 5.3. (i) implies (iii)

Localize at a prime containing `I`, giving a Noetherian local ring `(R,𝔪)` and a proper ideal. Choose a minimal generating family `f_1,…,f_r`. The conormal module `E=I/I²` is finite free over the local ring `S`. The images of this family form an `S`-basis of `E`: indeed,

`E⊗_S k = I/(I²+𝔪 I)=I/𝔪 I`,

because `I²⊂𝔪 I`. Thus its free rank equals the number `r` of minimal generators; the surjection `S^r→E` is a square matrix invertible modulo the maximal ideal, hence invertible over `S`.

Condition (i) is therefore the isomorphism `S[T_1,…,T_r]≅gr_I R` for this family. Section 3.2 proves it ordinary regular. This gives (iii) at every required prime.

### 5.4. (ii) implies (iii), with no projective-dimension hypothesis

Again work in a Noetherian local ring with proper `I`, and choose a minimal generating family `f` of length `r`. The same conormal argument as in Section 5.3 makes its classes an `S`-basis of `I/I²`.

Use the degreewise finite free differential graded resolution `T` from Section 4.1, with its inclusion `u:K_R(f)→T`. After tensoring with `S`, the source has zero differential and is `Λ_S(S^r)`. Section 4.2 identifies the map on homology with the canonical exterior-to-Tor map in (ii). The hypothesis therefore says `u⊗S` is a quasi-isomorphism.

Let `C=cone(u)`. It is a bounded-below, degreewise finite free complex, and `C⊗S` is acyclic. By the final observation in Section 4.3 it is split contractible, so `C⊗k` is acyclic. The finite free Nakayama lemma of that section makes `C` acyclic. Thus `u` is a quasi-isomorphism. Since `T` resolves `S`, the Koszul complex itself resolves `S`. Section 1.4 now makes `f` ordinary regular. This argument neither assumed nor deduced a finite projective dimension until after the Koszul resolution had been obtained.

### 5.5. The additional local equivalences

Let `R` be local, `I` proper, and `f_1,…,f_r` any minimal generating family. Under any of (i)–(iii), the preceding arguments show that this family is ordinary regular and its Koszul complex resolves `S`. Conversely, if its Koszul complex resolves `S`, Section 1.4 gives ordinary regularity; regularity persists after localization at primes containing `I`, so (iii) follows.

If the Koszul complex resolves `S`, applying `Hom_R(−,R)` and the self-duality in Section 1.1 gives

`Ext_R^q(S,R)=0` for every `0≤q<r`.

Conversely, those Ext vanishings imply Koszul regularity by Main B, with `M=R`, hence the Koszul complex resolves `S` and all the equivalent conditions follow. This converse does not require minimality, although the characterization states it for a minimal family so that `r` is the intrinsic minimal number of generators.

### 5.6. The zero and unit ideals

For `I=0`, the conormal module is zero, `gr_0 R` is `R` in degree zero, and `Tor_*^R(R,R)` is also `R` in degree zero. Both canonical maps are identities of these degree-zero algebras, and the local generating sequence is empty. In the proper local case `r=0`, the Koszul complex is `R` in degree zero and the indicated range of Ext vanishings is empty.

For `I=R`, interpret the global statements over the zero quotient ring `S=0`: the conormal module, the symmetric and exterior algebras as unital `S`-algebras, the associated graded ring, and all Tor modules are zero. Both canonical maps are isomorphisms, projectivity holds for the zero module, and there are no primes containing `I`, so (iii) is vacuous. The additional local formulation expressly assumes `I` proper and makes no assertion about a unit-ideal generating family. These conventions also cover the zero ring in the global list.

## 6. Main C: the local idealization counterexample

Let `k` be an arbitrary field, `D=k[x,y]_(x,y)`, `𝔪_D=(x,y)D`, and `V=k(x)`. The map `D→k(x)` that kills `y` is well-defined: a denominator inverted in `D` has nonzero constant term, so its image at `y=0` is a nonzero polynomial and is invertible in `k(x)`. On `V`, multiplication by `x` is bijective and multiplication by `y` is zero. Let `R=D⋉V`, with the specified idealization multiplication.

### 6.1. Locality and properness

An element `(a,u)` of `R` is a unit exactly when `a` is a unit of `D`. In the forward direction, project to `D`. In the reverse direction its inverse is `(a^(-1),−a^(-2)u)`. Hence `R` is local with unique maximal ideal

`𝔪_R=𝔪_D⊕V`, and `R/𝔪_R≅k`.

The summand `0⊕V` is a nonzero square-zero ideal.

### 6.2. The two orders of the generating family

Multiplication by `x` sends `(a,u)` to `(xa,xu)` and is injective, since `D` is a domain and `x` is invertible on `V`. Also

`(x)=xD⊕V`,

so `R/(x)≅D/xD≅k[y]_(y)`. Multiplication by `y` is injective on this quotient, and its final quotient is `k≠0`. Thus `(x,y)` is ordinary `R`-regular, and hence Koszul-regular.

Exchanging the two exterior basis vectors gives a chain isomorphism between the Koszul complexes for `(x,y)` and `(y,x)`; the sign in degree two is the usual determinant sign, valid also in characteristic two. Consequently `(y,x)` is Koszul-regular. It is not ordinary regular because

`ann_R(y)=0⊕V≠0`.

Indeed, `y(a,u)=(ya,0)`, and `ya=0` forces `a=0` in the domain `D`.

### 6.3. The ideals and quotient immersion

Set `I=(y)` and `J=(x,y)`. Direct multiplication gives

`I=yD⊕0`,

`J=𝔪_D⊕V=𝔪_R`,

`I²=y²D⊕0`,

`IJ=y𝔪_D⊕0`,

`J²=𝔪_D²⊕V`.

For the last equality, every product has its first component in `𝔪_D²`; its second component lies in `𝔪_D V=V` because multiplication by `x` is surjective. Conversely `𝔪_D²⊕0` is generated by the products of `x,y`, and every `(0,v)` is `(x,0)(0,x^(-1)v)` with both factors in `J`. The other formulas follow similarly, using `yV=0`.

Both `I` and `J` are proper, since they are contained in `𝔪_R`, and `R/J=k`. There is a ring identification

`R/I ≅ (D/yD)⋉V ≅ k[x]_(x)⋉k(x)`.

Here `J/I` is the principal ideal generated by `x`. Multiplication by `x` is injective on both summands, and the quotient by this ideal is `k≠0`. Thus `J/I` is generated by an ordinary regular, hence Koszul-regular, length-one sequence. The ideal `J` is Koszul-regular by the length-two sequence already proved regular. In contrast, `I` is not Koszul-regular: for its principal generator `y`, the degree-one Koszul homology is `ann_R(y)=0⊕V`.

### 6.4. The split conormal sequence

Modulo `𝔪_D²`, the ring `D` has the `k`-basis `1,x,y`; thus `𝔪_D/𝔪_D²` has basis `x,y`. In particular,

`yD∩𝔪_D²=y𝔪_D`:

if `ya∈𝔪_D²`, its class is the residue of `a` times the nonzero basis vector `y`, so that residue is zero and `a∈𝔪_D`. This proves

`I∩J²=IJ`.

The conormal map is therefore injective, and all its terms can be written explicitly as `R/J=k` vector spaces:

`I/IJ = yD/y𝔪_D ≅ k·[y]`,

`J/J² ≅ 𝔪_D/𝔪_D² ≅ k·[x] ⊕ k·[y]`,

`J/(I+J²) ≅ 𝔪_D/(yD+𝔪_D²) ≅ k·[x]`.

The sequence in the question is consequently

`0 → k·[y] → k·[x]⊕k·[y] → k·[x] → 0`,

with its evident injection and projection. The map sending the last `[x]` to the middle `[x]` is a `k`-linear, equivalently `R/J`-linear, splitting. Every assertion used only polynomial algebra and field properties, so the example works for every field, without a characteristic restriction.

Thus Koszul regularity of the quotient ideal `J/I` and of the composite ideal `J`, even with this split exact conormal sequence, does not imply Koszul regularity of `I` in the unrestricted setting.

## 7. Main D: separated filtered failure

Let `A=k[s,t]`, `N=A/(s)=k[t]`, `M=N⊕A`, and `u=1−t`. The filtration is

`F^0M=M`, and `F^nM=t^nN⊕0` for `n≥1`.

These are decreasing `A`-submodules because the first summand is annihilated by `s` and stable under all polynomial multiplication.

### 7.1. Separation on the module and the first quotient

A polynomial in `k[t]` divisible by every power of `t` is zero. Hence

`∩_(n≥0)F^nM=0`.

Since `sM=0⊕sA`, the quotient is

`M/sM ≅ N⊕N`.

Its induced filtration is all of `N⊕N` in degree zero and `t^nN⊕0` for `n≥1`, and its intersection is again zero. Both required filtrations are therefore separated.

### 7.2. The associated graded module and its Koszul homology

The degree-zero graded component is

`gr_F^0 M=(N/tN)⊕A ≅ k⊕A`.

For `n≥1`,

`gr_F^n M=t^nN/t^(n+1)N ≅ k`.

On each of the displayed `k` summands, both `s` and `t` act as zero; in particular `u=1−t` acts as the identity. Thus, as a graded `A`-module,

`gr_F M ≅ A in degree 0 ⊕ ⊕_(n≥0) k·ε_n`,

where the copy `k·ε_n` has filtration degree `n` and is an `A/(s,t)`-module. It is essential here that the filtration is by `A`-submodules: the action of `t` under consideration preserves the filtration degree and is zero on these quotients.

The Koszul complex for `(s,u)` on each `k·ε_n` is contractible, since one of its operators, `u`, is the identity. Explicitly, wedge multiplication by the basis vector for `u` gives a contracting homotopy. On the summand `A`, the sequence `(s,u)` is ordinary regular: `s` is a nonzerodivisor in `A`, and `u` is a nonzerodivisor on `A/(s)=k[t]`, with quotient `k`. Its positive Koszul homology vanishes and its degree-zero homology is `k`.

Koszul complexes commute with these direct sums, and homology of modules commutes with direct sums. Consequently

`H_q(K_A(s,u)⊗gr_F M)=0` for `q>0`,

`H_0(K_A(s,u)⊗gr_F M)≅k`, concentrated in filtration degree zero.

This verifies both graded Koszul regularity and the nonzero final graded quotient.

### 7.3. The actual Koszul homology

The Koszul complex on `M=N⊕A` is the direct sum of the complexes on `N` and on `A`. The latter has no positive homology. On `N`, `s=0` and `u` is injective. With the ordered degree-one basis `e_s,e_u`, the complex is

`0 → N → N e_s⊕N e_u → N → 0`,

where `d_2(n)=−un·e_s` and `d_1(ae_s+be_u)=ub`. Therefore

`ker d_1=N e_s`, `im d_2=uN e_s`, and `ker d_2=0`.

It follows that

`H_1(K_A(s,u)⊗N)=N/uN≅k`,

`H_2(K_A(s,u)⊗N)=0`, and `H_0(K_A(s,u)⊗N)≅k`.

Adding the `A` summand gives, in particular,

`H_1(K_A(s,1−t)⊗M)≅k≠0`.

For completeness, its degree-zero homology is `k⊕k`, and its degree-two homology is zero. The asserted failure is thus a positive-homology failure, not merely failure of the convention requiring a nonzero final quotient.

The module `M` is finite over the Noetherian ring `A`. Its filtration is not complete: for `n≥1`,

`M/F^nM ≅ (k[t]/t^n)⊕A`,

so its completion is `k[[t]]⊕A`, and the canonical map is the strict inclusion `k[t]⊕A→k[[t]]⊕A`. For example, the compatible residues of `1+t+⋯+t^(n−1)` have no polynomial limit. This identifies the missing hypothesis repaired next.

## 8. Main D: complete filtered lifting without finiteness assumptions

Let `A` be any ring and let `F^0M=M⊃F^1M⊃⋯` be a filtration by `A`-submodules such that

`M → lim_n M/F^nM`

is an isomorphism. It is injective exactly when the filtration is separated, so separation is included in this hypothesis. Let `f` be any finite family and assume it is Koszul-regular on `gr_F M`.

Write `C_q=K_q(f;M)`. Since the family is finite,

`C_q ≅ M^(binomial(r,q))`.

Give it the filtration `F^nC_q=(F^nM)^(binomial(r,q))`. Finite products commute with inverse limits, so each `C_q→lim C_q/F^nC_q` is an isomorphism; every term is complete and separated. The differential is a finite matrix with entries among the `f_i` and their negatives. Because each `F^nM` is an `A`-submodule, it preserves every filtration level. In particular it is continuous, with no topology or finiteness assumption imposed on `A`.

There is a canonical identification of graded complexes

`gr_F C ≅ K_A(f)⊗_A gr_F M`.

The hypothesis says its positive homology is zero. Since the differential preserves the filtration degree, this is equivalent to acyclicity in every separate filtration degree and every positive homological degree.

Fix `q>0` and a cycle `z∈C_q`. We construct corrections `b_n∈F^nC_(q+1)` inductively. Suppose corrections for `j<n` have been chosen so that

`z_n=z−d(∑_(j<n)b_j) ∈ F^nC_q`.

For `n=0`, this holds with the empty sum. The element `z_n` is a cycle. Its image in `F^nC_q/F^(n+1)C_q` is consequently a graded cycle. Graded acyclicity supplies a class in `F^nC_(q+1)/F^(n+1)C_(q+1)` whose differential is that class. Choose any lift `b_n∈F^nC_(q+1)`. The new residual `z_(n+1)=z_n−db_n` then belongs to `F^(n+1)C_q`.

Let `B_N=∑_(0≤j<N)b_j`. For `N'≥N`, `B_(N')−B_N∈F^NC_(q+1)`. These partial sums therefore determine compatible residues modulo all filtration levels. Completeness gives a unique `b∈C_(q+1)` with

`b−B_N∈F^NC_(q+1)` for every `N`.

The continuity already checked implies `d(b−B_N)∈F^NC_q`, and the construction gives `z−dB_N∈F^NC_q`. Hence `z−db∈F^NC_q` for every `N`. Separation forces `z=db`.

Every positive-degree cycle is thus a boundary. If `q` is the top Koszul degree, the next term is zero, and the same induction simply forces the cycle into every filtration level, giving zero; degrees beyond it are trivial. For an empty family or the zero module the conclusion is also immediate. This proves Koszul regularity on `M` for arbitrary modules and rings under the stated completeness isomorphism, with all convergence and continuity requirements accounted for.

## 9. Independent-attack conclusions

1. The arbitrary-module assertion in B does not conceal an ordinary-regular conclusion. Koszul self-duality, the lowest-degree spectral-sequence argument, and the polynomial-ring Tor filtration prove exactly the claims stated.
2. The exterior-Tor criterion in A is stronger than a numerical vanishing or a count of Betti numbers. Its multiplicative canonical map supplies a quasi-isomorphism after reduction modulo `I`; a degreewise finite resolution and two elementary splitting arguments then recover the Koszul resolution without assuming finite projective dimension.
3. C verifies locality, properness, regularity in both orders, failure for the first ideal, and every term and map of the split conormal sequence over an arbitrary field.
4. D has a nonzero graded final quotient while actual degree-one Koszul homology is nonzero. The positive repair is a complete separated lifting argument on each finite direct-sum term of the Koszul complex; no finite generation of the module, filtration, or ring is required.

No source-assisted change is part of this record.

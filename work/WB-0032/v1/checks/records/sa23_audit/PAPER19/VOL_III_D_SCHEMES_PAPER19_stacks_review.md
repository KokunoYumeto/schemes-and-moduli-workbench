# Paper XIX — complete-unit Stacks comparisons

All statements below were compared with the whole pinned unit and its proof (when a proof is printed). These are background/dependency comparisons, not finalized native placement rows. The source statements do not imply whole equality with the Q28 pseudo-category theorems.

## 1. 013R — Null homotopy of an acyclic complex into bounded-below injectives

Pinned source: `derived.tex:6307–6348`; `derived-lemma-acyclic-is-zero`.

Let $\mathcal{A}$ be an abelian category. Let $K^\bullet$ be an acyclic complex. Let $I^\bullet$ be bounded below and consisting of injective objects. Any morphism $K^\bullet \to I^\bullet$ is homotopic to zero.

Standard K-injectivity input only. The source proof has local indexing slips recorded separately; the theorem is valid.

## 2. 05TG — Hom into bounded-below injectives computes derived morphisms

Pinned source: `derived.tex:6540–6568`; `derived-lemma-morphisms-into-injective-complex`.

Let $\mathcal{A}$ be an abelian category. Let $I^\bullet$ be bounded below complex consisting of injective objects. Let $L^\bullet \in K(\mathcal{A})$. Then $$ \Mor_{K(\mathcal{A})}(L^\bullet, I^\bullet) = \Mor_{D(\mathcal{A})}(L^\bullet, I^\bullet). $$

Supports the injective-level mixed model and ordinary comparison; does not identify either nerve or supply one-sided Beck–Chevalley.

## 3. 0647 — Null homotopy out of bounded-above projectives

Pinned source: `derived.tex:6748–6759`; `derived-lemma-projective-into-acyclic-is-zero`.

Let $\mathcal{A}$ be an abelian category. Let $K^\bullet$ be an acyclic complex. Let $P^\bullet$ be bounded above and consisting of projective objects. Any morphism $P^\bullet \to K^\bullet$ is homotopic to zero.

Gives K-projectivity of the representable resolution of the constant cosimplicial functor; the explicit resolution and its augmentation still require their own proof.

## 4. 064B — Derived morphisms out of bounded-above projectives

Pinned source: `derived.tex:6821–6836`; `derived-lemma-morphisms-from-projective-complex`.

Let $\mathcal{A}$ be an abelian category. Let $P^\bullet$ be bounded above complex consisting of projective objects. Let $L^\bullet \in K(\mathcal{A})$. Then $$ \Mor_{K(\mathcal{A})}(P^\bullet, L^\bullet) = \Mor_{D(\mathcal{A})}(P^\bullet, L^\bullet). $$

Supports the unbounded product model Rlim=Hom(T,-). No finite-dimensionality, boundedness of the target, or sheaf-projectivity claim is inferred.

## 5. 070H — Definition of K-injectivity

Pinned source: `derived.tex:9619–9624`; `derived-definition-K-injective`.

Let $\mathcal{A}$ be an abelian category. A complex $I^\bullet$ is {\it K-injective} if for every acyclic complex $M^\bullet$ we have $\Hom_{K(\mathcal{A})}(M^\bullet, I^\bullet) = 0$.

Terminological foundation; not an existence theorem or a pseudo-category comparison.

## 6. 070I — Equivalent K-injective Hom tests

Pinned source: `derived.tex:9631–9671`; `derived-lemma-K-injective`.

Let $\mathcal{A}$ be an abelian category. Let $I^\bullet$ be a complex. The following are equivalent \begin{enumerate} \item $I^\bullet$ is K-injective, \item for every quasi-isomorphism $M^\bullet \to N^\bullet$ the map $$ \Hom_{K(\mathcal{A})}(N^\bullet, I^\bullet) \to \Hom_{K(\mathcal{A})}(M^\bullet, I^\bullet) $$ is bijective, and \item for every complex $N^\bullet$ the map $$ \Hom_{K(\mathcal{A})}(N^\bullet, I^\bullet) \to \Hom_{D(\mathcal{A})}(N^\bullet, I^\bullet) $$ is an isomorphism. \end{enumerate}

Supports computations with a fixed K-injective target. Does not imply exact products in arbitrary sheaf categories.

## 7. 070J — Bounded-below injective complexes are K-injective

Pinned source: `derived.tex:9687–9697`; `derived-lemma-bounded-below-injectives-K-injective`.

Let $\mathcal{A}$ be an abelian category. A bounded below complex of injectives is K-injective.

Used both in the equivariant category and level categories. The preservation of injectives by last-vertex pullback is separately supplied by (I).

## 8. 0BK6 — Products of K-injectives compute derived products

Pinned source: `derived.tex:9699–9744`; `derived-lemma-product-K-injective`.

Let $\mathcal{A}$ be an abelian category. Let $T$ be a set and for each $t \in T$ let $I_t^\bullet$ be a K-injective complex. If $I^n = \prod_t I_t^n$ exists for all $n$, then $I^\bullet$ is a K-injective complex. Moreover, $I^\bullet$ represents the product of the objects $I_t^\bullet$ in $D(\mathcal{A})$.

Applies when the specified termwise products exist. It is a separate route to derived products; the product-total limit model here is used in Ab and its functor category.

## 9. 015Z — Exact left adjoints preserve injectives through their right adjoints

Pinned source: `homology.tex:7269–7312`; `homology-lemma-adjoint-preserve-injectives`.

\begin{slogan} A functor with an exact left adjoint preserves injectives \end{slogan} Let $\mathcal{A}$ and $\mathcal{B}$ be abelian categories. Let $u : \mathcal{A} \to \mathcal{B}$ and $v : \mathcal{B} \to \mathcal{A}$ be additive functors with $u$ right adjoint to $v$. Consider the following conditions: \begin{enumerate} \item[(a)] $v$ transforms injective maps into injective maps, \item[(b)] $v$ is exact, and \item[(c)] $u$ transforms injectives into injectives. \end{enumerate} Then (a) $\Leftrightarrow$ (b) $\Rightarrow$ (c). If $\mathcal{A}$ has enough injectives, then all three conditions are equivalent.

Right adjoint u preserves injectives if its LEFT adjoint v is exact; converse with enough injectives. Exact known input to Remark2.3 and slice-topos application. No reversal of adjunction orientation.

## 10. 0133 — Finite-diagonal exact-column comparison of a double total

Pinned source: `homology.tex:6698–6743`; `homology-lemma-double-complex-gives-resolution`.

Let $\mathcal{A}$ be an abelian category. Let $K^\bullet$ be a complex. Let $A^{\bullet, \bullet}$ be a double complex. Let $\alpha^p : K^p \to A^{p, 0}$ be morphisms. Assume that \begin{enumerate} \item For every $n \in \mathbf{Z}$ there are only finitely many nonzero $A^{p, q}$ with $p + q = n$. \item We have $A^{p, q} = 0$ if $q < 0$. \item The morphisms $\alpha^p$ give rise to a morphism of complexes $\alpha : K^\bullet \to A^{\bullet, 0}$. \item The complex $A^{p, \bullet}$ is exact in all degrees $q \not = 0$ and the morphism $K^p \to A^{p, 0}$ induces an isomorphism $K^p \to \Ker(d_2^{p, 0})$. \end{enumerate} Then $\alpha$ induces a quasi-isomorphism $$ K^\bullet \longrightarrow \text{Tot}(A^{\bullet, \bullet}) $$ of complexes. Moreover, there is a variant of this lemma involving the second variable $q$ instead of $p$.

Known totalization criterion. The bounded E/F inequalities give finite diagonals; this lemma is not used directly for an arbitrary unbounded first argument.

## 11. 0A5L — Termwise countable sums compute derived sums under exactness

Pinned source: `derived.tex:10299–10323`; `derived-lemma-direct-sums`.

Let $\mathcal{A}$ be an abelian category. If $\mathcal{A}$ has exact countable direct sums, then $D(\mathcal{A})$ has countable direct sums. In fact given a collection of complexes $K_i^\bullet$ indexed by a countable index set $I$ the termwise direct sum $\bigoplus K_i^\bullet$ is the direct sum of $K_i^\bullet$ in $D(\mathcal{A})$.

Known telescope input; exact sums in the source abelian category are established from the exact forgetful functor and level-zero colimits.

## 12. 093W — Exact sequential colimits have the telescope short exact sequence

Pinned source: `derived.tex:10325–10349`; `derived-lemma-compute-colimit`.

Let $\mathcal{A}$ be an abelian category. Assume colimits over $\mathbf{N}$ exist and are exact. Then countable direct sums exists and are exact. Moreover, if $(A_n, f_n)$ is a system over $\mathbf{N}$, then there is a short exact sequence $$ 0 \to \bigoplus A_n \to \bigoplus A_n \to \colim A_n \to 0 $$ where the first map in degree $n$ is given by $1 - f_n$.

Known input to the smart-truncation passage; its hypothesis is exact sequential colimits, not arbitrary exact inverse limits.

## 13. 0949 — Sequential colimit equals homotopy colimit under exactness

Pinned source: `derived.tex:10351–10375`; `derived-lemma-colim-hocolim`.

Let $\mathcal{A}$ be an abelian category. Let $L_n^\bullet$ be a system of complexes of $\mathcal{A}$. Assume colimits over $\mathbf{N}$ exist and are exact in $\mathcal{A}$. Then the termwise colimit $L^\bullet = \colim L_n^\bullet$ is a homotopy colimit of the system in $D(\mathcal{A})$.

Known telescope theorem applied to smart truncations. It does not by itself prove the mixed comparison or the identification of its canonical map.

## 14. 0CRK — Cohomological functor commuting with countable sums and hocolim

Pinned source: `derived.tex:10377–10399`; `derived-lemma-cohomology-of-hocolim`.

Let $\mathcal{D}$ be a triangulated category having countable direct sums. Let $\mathcal{A}$ be an abelian category with exact colimits over $\mathbf{N}$. Let $H : \mathcal{D} \to \mathcal{A}$ be a homological functor commuting with countable direct sums. Then $H(\text{hocolim} K_n) = \colim H(K_n)$ for any system of objects of $\mathcal{D}$.

Related background only. The proof in Q28 uses the explicit telescope and product Hom, so this is not required as a separate theorem dependency.

## 15. 094A — Compactness-type Hom condition and hocolim

Pinned source: `derived.tex:10405–10426`; `derived-lemma-commutes-with-countable-sums`.

Let $\mathcal{D}$ be a triangulated category with countable direct sums. Let $K \in \mathcal{D}$ be an object such that for every countable set of objects $E_n \in \mathcal{D}$ the canonical map $$ \bigoplus \Hom_\mathcal{D}(K, E_n) \longrightarrow \Hom_\mathcal{D}(K, \bigoplus E_n) $$ is a bijection. Then, given any system $L_n$ of $\mathcal{D}$ over $\mathbf{N}$ whose derived colimit $L = \text{hocolim} L_n$ exists we have that $$ \colim \Hom_\mathcal{D}(K, L_n) \longrightarrow \Hom_\mathcal{D}(K, L) $$ is a bijection.

Related but not the Hom statement used in Q28. Q28 takes contravariant Hom from the telescope into a fixed K-injective; it does not assert this compactness hypothesis.

## 16. 08TC — Definition of the product-triangle homotopy limit

Pinned source: `derived.tex:10441–10461`; `derived-definition-derived-limit`.

Let $\mathcal{D}$ be a triangulated category. Let $(K_n, f_n)$ be an inverse system of objects of $\mathcal{D}$. We say an object $K$ is a {\it derived limit}, or a {\it homotopy limit} of the system $(K_n)$ if the product $\prod K_n$ exists and there is a distinguished triangle $$ K \to \prod K_n \to \prod K_n \to K[1] $$ where the map $\prod K_n \to \prod K_n$ is given by $(k_n) \mapsto (k_n - f_{n + 1}(k_{n + 1}))$. If this is the case, then we sometimes indicate this by the notation $K = R\lim K_n$.

Exact definition for the telescope/Hom passage. The source comparison preserves the stated cone shift and signs.

## 17. 07KC — Termwise derived products under exact countable products

Pinned source: `derived.tex:10474–10500`; `derived-lemma-products`.

Let $\mathcal{A}$ be an abelian category with exact countable products. Then \begin{enumerate} \item $D(\mathcal{A})$ has countable products, \item countable products $\prod K_i$ in $D(\mathcal{A})$ are obtained by taking termwise products of any complexes representing the $K_i$, and \item $H^p(\prod K_i) = \prod H^p(K_i)$. \end{enumerate}

Used in Ab and Fun(Delta,Ab), where products are exact. No AB4-star assertion is made for arbitrary module sheaves or equivariant topoi.

## 18. 0BK7 — Existence of homotopy limits of inverse D-plus systems

Pinned source: `derived.tex:10509–10522`; `derived-lemma-inverse-limit-bounded-below`.

Let $\mathcal{A}$ be an abelian category with countable products and enough injectives. Let $(K_n)$ be an inverse system of $D^+(\mathcal{A})$. Then $R\lim K_n$ exists.

Related known existence statement. For Q28 the explicit Hom product model and exact-product categories carry the actual construction.

## 19. 03DI — Explicit module left adjoint to localization restriction

Pinned source: `sites-modules.tex:2057–2143`; `sites-modules-lemma-extension-by-zero`.

Let $(\mathcal{C}, \mathcal{O})$ be a ringed site. Let $U \in \Ob(\mathcal{C})$. The restriction functor $j_U^* : \textit{Mod}(\mathcal{O}) \to \textit{Mod}(\mathcal{O}_U)$ has a left adjoint $j_{U!} : \textit{Mod}(\mathcal{O}_U) \to \textit{Mod}(\mathcal{O})$. So $$ \Mor_{\textit{Mod}(\mathcal{O}_U)}(\mathcal{G}, j_U^*\mathcal{F}) = \Mor_{\textit{Mod}(\mathcal{O})}(j_{U!}\mathcal{G}, \mathcal{F}) $$ for $\mathcal{F} \in \Ob(\textit{Mod}(\mathcal{O}))$ and $\mathcal{G} \in \Ob(\textit{Mod}(\mathcal{O}_U))$. Moreover, the extension by zero $j_{U!}\mathcal{G}$ of $\mathcal{G}$ is the sheaf associated to the presheaf $$ V \longmapsto \bigoplus\nolimits_{\varphi \in \Mor_\mathcal{C}(V, U)} \mathcal{G}(V \xrightarrow{\varphi} U) $$ with obvious restriction mappings and an obvious $\mathcal{O}$-module structure.

Known module extension-by-zero formula. Together with the slice set-adjunction it supplies the group-action application; not an equivalence with quasi-coherent objects.

## 20. 03DJ — Exactness of module extension by zero

Pinned source: `sites-modules.tex:2159–2190`; `sites-modules-lemma-extension-by-zero-exact`.

Let $(\mathcal{C}, \mathcal{O})$ be a ringed site. Let $U \in \Ob(\mathcal{C})$. The functor $j_{U!} : \textit{Mod}(\mathcal{O}_U) \to \textit{Mod}(\mathcal{O})$ is exact.

Known input proving (I) for slice-topos nerves, via015Z. Set-level forgetful slice left adjoints need not preserve terminal objects; that does not contradict module exactness.

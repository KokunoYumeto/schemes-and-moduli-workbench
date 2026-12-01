# Henselian comparison under the closed-point condition

## Independence and decision

Date: 29 November 2026. Worker: GPT-6 Astra (OpenAI), ChatGPT Pro mode; the runtime does not expose a separate effort setting.

Existing item: `E:RESEARCH_SA22_run2:C:henselian-noetherian-pair-comparison`.

This proof was developed from `VOL_III_D_SCHEMES_statement_packet_henselian_comparison.md`. No earlier SA22 or SA22_run2 proof, proof outline, or checking outcome was read. Published background was consulted as logged below. The coordinating worker subsequently reported reading the original argument but did not transmit it. The independent route was communicated before this record was finalized.

**Decision: the full statement is proved.** The check covers arbitrary Noetherian henselian pairs, separated schemes of finite type, and all torsion abelian sheaves, without a fixed global exponent. No locality, excellence, catenarity, completeness, flatness, properness of X, or uniform finite dimension of A is added. This is a same-model re-proof, not a human check or a novelty claim.

## Statement

Let (A,I) be a henselian pair, with A Noetherian. Let X be separated and of finite type over S = Spec(A), and set

\[
Z=X\times_S\operatorname{Spec}(A/I).
\]

Suppose every closed point of X belongs to Z. Then restriction induces

\[
H^q(X_{\mathrm{et}},F)\xrightarrow{\sim}
H^q(Z_{\mathrm{et}},F|_Z)
\qquad(q\geq0)
\]

for every torsion abelian étale sheaf F. The hypothesis follows from bijectivity of restriction in degree zero for every étale sheaf of sets on X.

## 1. A local curve through a specified closed point

We first isolate the precise local algebra needed in the geometric argument.

**Local lemma.** Let (B,n) be a Noetherian local domain, and let h be a nonzero element of n. There is a prime p contained in n such that h is not in p, dim(B/p)=1, and the radical of (p,h) is n.

**Proof.** Put d = dim(B). This is a finite integer: a Noetherian local ring has finitely generated maximal ideal and finite dimension, by Stacks Tag 00KQ. Since B is a domain and h is nonzero, every chain of primes in B/h can be extended at its lower end by the zero prime of B. Thus dim(B/h) <= d-1. By the system-of-parameters characterization in Tag 00KQ, choose d-1 elements b_1,...,b_{d-1} in n such that

\[
\sqrt{(b_1,\ldots,b_{d-1},h)}=n.
\]

If fewer elements are needed, append zeros. Let p be a prime minimal over J=(b_1,...,b_{d-1}). Krull's height bound, Stacks Tag 0BBZ, gives ht(p) <= d-1; hence p differs from n. If h belonged to p, the displayed radical equality would give p=n, a contradiction. Therefore h is not in p and the radical of (p,h) is n. The local domain B/p has the nonzero nonunit h as an ideal of definition. The principal ideal height theorem, Tag 00KV, gives dim(B/p) <= 1, and the strict chain (0) contained in n/p gives equality. This proves the lemma.

This proof uses a single finite-dimensional local ring. It does not require a uniform dimension bound on the original Noetherian ring A.

## 2. The horizontal closure is proper

The key reduction is stronger than the required comparison.

**Geometric lemma.** Under the hypotheses on (A,I) and X, the reduced closure of X minus Z in any proper compactification of X is contained in X. In particular there is a reduced closed subscheme W of X, proper over A, such that

\[
|X|=|Z|\cup|W|.
\tag{1}
\]

**Proof.** Nagata compactification, Stacks Tag 0F41, supplies an open immersion X into a scheme Y proper over S. The base S is affine and therefore quasi-compact and quasi-separated, and X to S is separated and of finite type, exactly as required by that theorem. Since A is Noetherian, Y is Noetherian. Put D=Y minus X, viewed as a reduced closed subscheme, and let W be the reduced closed subscheme with support the closure of X minus Z in Y.

Suppose that D intersects W. Choose a closed point b of this intersection. It is a closed point of Y. Properness of Y over S makes its image a closed point of S. Since I is contained in the Jacobson radical of A, b lies in

\[
Y_0=Y\times_S\operatorname{Spec}(A/I).
\]

Choose an irreducible component Y' of W containing b, with its reduced structure. Each component of W is the closure of an irreducible component of the open subset X minus Z. Thus Y' is not contained in Y_0 or in D. Its local ring B=O_{Y',b} is a Noetherian local domain. Choose a nonzero element f in the ideal I B and a nonzero element g in the ideal of D intersect Y' in B. Both belong to the maximal ideal of B. The product h=fg is nonzero.

Apply the local lemma to h. The resulting prime p defines, after taking its reduced global closure in Y', an integral closed subscheme C of Y' containing b. It has

\[
\mathcal O_{C,b}=B/p,\qquad
\sqrt{h\mathcal O_{C,b}}=\mathfrak m_{C,b},
\qquad h\ne0\text{ in }\mathcal O_{C,b}.
\]

In particular g is nonzero on the integral scheme C. Its generic point is therefore outside D, so C intersects X. Since f belongs to I and the radical of (h) is the maximal ideal, the closed fiber C_0=C times_S Spec(A/I) is zero-dimensional at b. The point b is consequently isolated in C_0. To spell out this topological step, C_0 is Noetherian and has finitely many irreducible components; local dimension zero at the closed point b says that every component containing b is the singleton {b}. Removing the other components gives an open neighborhood consisting just of b. The singleton is also closed.

The scheme C is proper over A because it is closed in Y, and it is integral. Proper henselian connectedness, in the precise form of Stacks Tag 0A0B, implies that C_0 is connected. One may apply that lemma to the constant two-element sheaf on the connected topological space C; its full proof also states directly that the closed fiber of an irreducible proper scheme over a henselian pair is connected. Since C_0 contains the isolated point b, connectedness gives

\[
|C_0|=\{b\}.
\]

Now C intersect X is a nonempty closed subset of X, whereas its intersection with Z is empty because b is outside X. A nonempty closed subset of a Noetherian scheme contains a closed point of that scheme. This contradicts the assumption on the closed points of X.

Therefore D and W are disjoint. The closed subscheme W of Y is proper over A and factors as a closed subscheme of X. Since it contains X minus Z, equality (1) follows. No normalization, finiteness of normalization, alteration, or excellence hypothesis entered the argument.

## 3. Proper comparison over the henselian pair

We use the following consequence of two published theorems, with its reduction stated explicitly.

**Proper comparison.** If p:T to S is proper and E is a torsion abelian étale sheaf on T, then

\[
H^q(T,E)\xrightarrow{\sim}H^q(T_0,E|_{T_0})
\tag{2}
\]

for T_0=T times_S Spec(A/I).

First suppose E is killed by a fixed positive integer n. Every higher direct image R^b p_*E is then killed by n. Proper base change, Stacks Tag 095T, identifies its restriction to S_0 with R^b p_{0,*}(E|_{T_0}). Gabber's affine henselian comparison, Tag 09ZI, applies to each torsion sheaf R^b p_*E on S. It identifies the E_2 pages of the two Leray spectral sequences

\[
H^a(S,R^bp_*E)\Longrightarrow H^{a+b}(T,E)
\]

and the corresponding sequence on S_0. These first-quadrant spectral sequences have finite filtrations in each fixed total degree. Their comparison gives (2), without a uniform bound on cohomological dimension.

For arbitrary torsion E, write E as the filtered colimit of its subsheaves E[n!] annihilated by n!. This is an equality of sheaves, checked on stalks, and it does not assert a single global exponent. The schemes T and T_0 are quasi-compact and quasi-separated. Étale cohomology therefore commutes with this filtered colimit by Stacks Tag 03Q5. Applying the bounded-exponent result and passing to the colimit proves (2) in the full stated scope.

## 4. The closed-cover exact sequence

Take W as in the geometric lemma and put C=W times_X Z. Let i:Z to X, j:W to X, and k:C to X be the closed immersions. For any abelian étale sheaf F on X there is an exact sequence

\[
0\longrightarrow F\longrightarrow
i_*F|_Z\oplus j_*F|_W
\longrightarrow k_*F|_C\longrightarrow0,
\tag{3}
\]

where the first arrow is restriction into both factors and the second is the difference of the restrictions. Exactness follows on geometric stalks. Outside the intersection, exactly one factor contributes the original stalk; on the intersection the sequence is the diagonal map followed by subtraction. The cover (1) ensures that there is no point outside both closed subsets. The stalk formula for a closed immersion is Stacks Tag 04FX; its abelian version also proves exactness of the closed-immersion pushforward. That pushforward preserves injectives because its left adjoint is exact, so its cohomology on X equals cohomology on the closed subscheme. Equivalently one can use the closed-immersion formalism of Tag 04CA.

Suppose now F is torsion. Since W is proper over A and C is exactly its closed fiber over A/I, (2) gives isomorphisms H^q(W,F|_W) to H^q(C,F|_C) for every q. In the long exact sequence of (3), the arrow

\[
H^{q-1}(Z,F|_Z)\oplus H^{q-1}(W,F|_W)
\longrightarrow H^{q-1}(C,F|_C)
\]

is surjective. Consequently H^q(X,F) injects into
H^q(Z,F|_Z) direct-sum H^q(W,F|_W), with image the kernel of the difference map to H^q(C,F|_C). Because the W-to-C map is an isomorphism, projection of that kernel onto H^q(Z,F|_Z) is an isomorphism. This projection is exactly the original restriction map. The same argument in degree zero uses the beginning of the long exact sequence. The desired comparison is proved.

## 5. The universal degree-zero hypothesis

Suppose restriction on global sections is bijective for every étale sheaf of sets on X. If a closed point x were outside Z, the open immersion U=X minus {x} into X would define a representable étale sheaf h_U. It has no global section on X, because the identity of X cannot factor through that proper open subset. Its restriction to Z is represented by U times_X Z = Z, and therefore has the identity section. Restriction cannot be bijective. Thus every closed point lies in Z, and the theorem applies.

This argument uses only the stated degree-zero quantification. It does not replace it by a condition on finite locally constant sheaves.

## Exact published inputs read

All the units below were read in full from the pinned Stacks source; the four main online theorem pages were also opened. They are background inputs, not new claims of this record.

| Tag | Full relevant assumptions and conclusion | Local unit |
|---|---|---|
| 0F41 | A quasi-compact quasi-separated base S and a separated finite-type X to S admit a proper compactification | `flat.tex`, `theorem-nagata`, complete statement and proof |
| 0A0B | A proper scheme over any henselian pair has identical global sections of every Zariski sheaf before and after passage to the closed fiber; in particular an irreducible such scheme has connected closed fiber | `etale-cohomology.tex`, `lemma-zariski-h0-proper-over-henselian-pair`, complete statement and proof |
| 095T | Proper base change for every torsion abelian étale sheaf and every base-change morphism, with no invertibility assumption on the torsion | `etale-cohomology.tex`, `theorem-proper-base-change`, complete statement and proof |
| 09ZI | For every henselian pair (A,I), all degrees of torsion abelian étale cohomology of Spec(A) agree with Spec(A/I) | `etale-cohomology.tex`, `theorem-gabber`, complete statement and proof |
| 03Q5 | On a quasi-compact quasi-separated scheme, étale cohomology commutes with filtered colimits of abelian sheaves | `etale-cohomology.tex`, `lemma-colimit`, complete statement and proof; its stronger parent theorem `theorem-colimit` was also read |
| 04FX, 04CA | Closed-immersion stalk formula and fully faithful pushforward with the stated support description | `etale-cohomology.tex`, `lemma-stalk-pushforward-closed-immersion` and `proposition-closed-immersion-pushforward`, complete units |
| 00KQ | For a Noetherian local ring, dimension equals the minimal number of generators of an ideal of definition | `algebra.tex`, `proposition-dimension`, complete statement and proof |
| 0BBZ, 00KV | Height bound for primes minimal over finitely many elements; its principal-ideal case | `algebra.tex`, `lemma-minimal-over-r` and `lemma-minimal-over-1`, complete units |

The local-curve lemma in Section 1 is the precise consequence of these elementary dimension inputs that is used. Its complete proof is printed above, rather than replaced by an unspecified curve-selection assertion.

**Reference.** The Stacks Project Authors. (2026). *The Stacks Project*. https://stacks.math.columbia.edu/

## Search and independence log

Between approximately 16:16 and 16:29 UTC, published-background searches included the following literal queries:

- `site:stacks.math.columbia.edu henselian pair closed points torsion cohomology finite type`
- `SGA 2 comparaison couple hensélien points fermés cohomologie torsion séparé type fini`
- `henselian pair finite type B IB Jacobson radical henselian`
- `"henselian" "finite type" "closed points" cohomology`
- `"henselian" "closed points" "proper" scheme finite type`
- `"henselian pair" "proper" "closed points"`
- `"hensélien" "points fermés" "propre"`
- `"henselian pair" "finite type" "cohomology" "separated"`
- `"hensélien" "tous les points fermés"`
- `"henselian" "finite type algebra" "Jacobson radical" finite`
- `"Zariski" "henselian" "finite type" radical`
- `"hensélien" "radical" "type fini"`

These searches located the general henselian, proper, and affine comparison results, together with unrelated or narrower results. Only the primary Stacks units listed above carry the proof. Search snippets from secondary or AI-produced expositions were not adopted as evidence. No earlier research-return proof or exact proof of the supplied theorem was opened. The initial direct properness guess was rejected because components supported entirely over A/I need not be proper. The final argument instead proves properness of the closure of X minus Z, which is the exact reduction needed.

## Status and limits

The supplied theorem, including its implication from universal degree-zero comparison, has no remaining proof gap in this record. The separated finite-type and Noetherian hypotheses are used in the compactification and local-curve reduction and are not silently dropped. The argument does not assert the analogous statement for arbitrary quasi-compact quasi-separated schemes or for non-Noetherian bases. Comparison with the unread original proof and historical priority remain separate tasks.

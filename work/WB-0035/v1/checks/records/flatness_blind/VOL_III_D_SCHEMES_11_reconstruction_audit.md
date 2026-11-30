# Paper XI: audit of the preserved statement-only reconstruction

## Status and provenance

**Audit result: no mathematical correction to the supplied statements or to the preserved reconstruction was found.** This verdict covers all assertions and all examples in the statement packet. It is a same-model internal audit by GPT-6 Astra (OpenAI), ChatGPT Pro mode, on 29 November 2026. The effort setting is not exposed by the runtime. It is neither a human review nor a formal verification.

The original was preserved at **2026-11-29 21:32:15.730580 UTC** before this audit began. Its SHA-256 is:

`e73d168c015ab3fa4cb0bbe50cccfb309b0703b38673b3224698acb93635e1c0`

Original:

`VOL_III_D_SCHEMES_11_reconstruction_original.md`

The original is unchanged. Before original preservation, only the designated statement packet was opened as mathematical input. During this audit, I used that packet, my own preserved reconstruction, and a request from the parent worker to scrutinize Lemma 5.5. I did not open literature, another proof, a source paper, or another reconstruction. Consequently this audit does not certify the correctness of any unseen source proof.

## 1. Assertion-by-assertion findings

| Assertion | Audit finding | Main point checked |
|---|---|---|
| Injectivity of psi in A | Pass | The degree-zero summand of C splits A into A tensor C, and u(1)=1. |
| A.1 | Pass | A-flatness descends along the augmentation A to K; no compatibility of phi psi is used. |
| A.2 | Pass | A and C are K-module direct summands of the tensor module; both tensor-flatness and summand-flatness apply without finite generation. |
| A.3 | Pass | Flatness of the quotient B/I forces I/I squared to vanish; homogeneous positive idempotent ideals vanish by induction. The remaining tensor relation forces each positive A-degree to vanish. |
| A.4: flat | Pass | Each degree is a finite convolution of tensor products; endpoint summands recover A_n and C_n. |
| A.4: projective | Pass | Arbitrarily generated projective tensor products are summands of tensor products of free modules; no finite-rank assumption is inserted. |
| A.4: finite projective | Pass | The same argument with finite bases and projected finite generating sets proves both directions. |
| Example attached to A | Pass | The tensor of the inclusion (e) into B with B/(e) is a zero map with nonzero source. |
| B.1 | Pass | Compatibility gives one ideal inclusion; surjectivity gives the reverse. The converse uses degree induction, not a finite Nakayama argument. |
| B.2 | Pass | The change-of-section operator lowers C-degree and is locally nilpotent on every element, even with infinite pieces. |
| B.3 | Pass | Each surjection onto B_n splits; its finite projective kernel is detected by residue fibres. Local equality uses finite Nakayama on each kernel separately. |
| B(a) | Pass | Multiplication is surjective, whereas the kernel is zero and the indicated positive ideal is nonzero. |
| B(b) | Pass | The second map sends two independent variables to x, has nonzero kernel X minus T, and misses t. Both algebra sections really split phi. |
| B(c) | Pass | The degree-one coefficient is 1 on B and 0 on A tensor C. |
| B(d) | Pass | The series agree, while v has nonzero kernel and image only the constants; augmentation compatibility is retained. |
| C: flat implies formal projectivity | Pass | The free quotient in Lemma 5.5 supplies a continuous lift for arbitrary discrete targets. Its openness is proved, not assumed. |
| C: formal projectivity implies flat | Pass | Free factorizations of finite-adic quotient maps force flatness of every base reduction, and Artin–Rees plus finite B-module separation recover flatness over A. |

The proof covers arbitrary coefficient rings K, including non-Noetherian and nonreduced rings, in A and B. The zero-ring boundary of B.3 is explicitly harmless. No unmentioned finite-generation hypothesis is used in A or B.1–B.2.

## 2. Focused audit of Lemma 5.5

This was the principal audit target because it yields a useful strengthening of the requested lifting statement.

### 2.1. Exact conclusion

Let (R,a) be local with a^h=0 for a positive integer h. Let (S,t) be Noetherian local, and let N be a finite S-module flat over R. Then, for every r at least 1, there exists an **R-submodule** G such that

\[
t^{r+hc}N\subseteq G\subseteq t^rN,
\qquad N/G\text{ is free over }R,
\]

where c is any Artin–Rees constant with

\[
t^jN\cap aN\subseteq a\,t^{j-c}N\quad(j\ge c).
\]

Thus the t-adic neighborhoods have a cofinal family of R-submodule neighborhoods whose quotients are free over R. The submodule G need not be S-stable. This conclusion is valid at arbitrary free rank.

### 2.2. Artin–Rees is applied to an actual finite S-submodule

The module aN is stable under S because the R- and S-actions commute. It is finite over S because N is a finite module over the Noetherian ring S. Thus Artin–Rees applies to aN inside N. Its output is

\[
t^jN\cap aN
=t^{j-c}(t^cN\cap aN)
\subseteq t^{j-c}aN
=a\,t^{j-c}N.
\]

No finiteness of N over R is needed. No assertion that t or a generate the same topology is present.

### 2.3. The exponent direction is correct

The proof sets

\[
r_i=r+(h-i)c,\qquad 0\le i\le h.
\]

Consequently r_0 is the largest exponent and r_h=r is the smallest. Hence

\[
t^{r_0}N\subseteq t^{r_1}N\subseteq\cdots\subseteq t^{r_h}N.
\]

The corresponding residue subspaces V_i are increasing, as required. For every i<h, r_i is at least c because r is at least 1 and h-i is at least 1. Therefore every application of Artin–Rees is within its valid range. Moreover r_i-c=r_{i+1} exactly. The case c=0 merely repeats the same subspace and introduces no exception.

### 2.4. The basis construction needs only a finite flag

The spaces

\[
V_i=(t^{r_i}N+aN)/aN
\]

are vector subspaces over k=R/a. For a finite flag of vector subspaces, possibly of arbitrarily large dimension, choose a basis of V_0, extend it to a basis of V_1, and continue through V_h, then extend once more to N/aN. This is the ordinary vector-space basis extension argument. There is no need for a basis simultaneously adapted to the entire infinite t-adic filtration.

Each basis vector added at stage i has a representative in t^{r_i}N by the definition of V_i. A basis vector already chosen at a smaller index was lifted into a deeper power and therefore also belongs to t^{r_i}N. Thus every basis vector used to represent an element of V_i has an actual chosen lift in t^{r_i}N. This is the important compatibility; arbitrary lifts without this rule would not justify the proof.

### 2.5. Arbitrary-dimensional residue bases do lift to R-bases here

The maximal ideal a is nilpotent. Flatness gives the associated graded identification

\[
a^jN/a^{j+1}N
\simeq(a^j/a^{j+1})\otimes_k(N/aN).
\]

For a free module F on any chosen residue basis, the lifted map F to N is an isomorphism on every one of these graded pieces. Since a^h=0, the filtration is finite, and downward induction proves F is isomorphic to N. Neither a finite generating set for N over R nor an application of finite Nakayama to N is needed. This checks the arbitrary-rank issue in the basis argument.

### 2.6. The matching representative lies in both required submodules

Let G be the R-span of lifts for the basis of V_h. All those lifts lie in t^rN, so G is contained in t^rN. If z belongs to t^{r_i}N, express its residue as a finite k-linear combination of basis vectors in V_i. Lift the finitely many coefficients to R. Their corresponding combination g of the chosen lifts lies both in G and in t^{r_i}N. Thus

\[
z-g\in t^{r_i}N\cap aN\subseteq a\,t^{r_{i+1}}N.
\]

The finiteness of the linear combination follows from the definition of an algebraic vector-space basis, even when the basis set is infinite.

### 2.7. Projection and nilpotence iteration use only R-linearity

Let pi be the projection from N onto the free module N/G. It is R-linear, not generally S-linear. Since pi(g)=0, the preceding inclusion gives

\[
\pi(t^{r_i}N)\subseteq a\,\pi(t^{r_{i+1}}N).
\]

Each displayed image is an R-submodule. Repeated substitution is therefore legitimate and yields

\[
\pi(t^{r_0}N)\subseteq a^h\pi(t^{r_h}N)=0.
\]

Exactly h substitutions are used. The argument does not commute pi with an S-scalar; it commutes only with R-scalars in a, which its R-linearity permits.

It follows that t^{r_0}N lies in G. This establishes openness of G in the t-adic topology. The quotient N/G is free because G was spanned by a subset of an actual R-basis of N. Both parts of the conclusion are independently accounted for.

### 2.8. Scope of the strengthening in Theorem C

For every fixed open ideal J of A, take R=A/J and N=M/JM. If M is A-flat, Lemma 5.5 gives cofinal open R-submodules G of N such that N/G is R-free. Their preimages H in M satisfy

\[
JM+n^sM\subseteq H\subseteq JM+n^rM,
\qquad M/H\text{ free over }A/J.
\]

This is enough to prove the requested lifting condition for arbitrary P onto Q over A/J. It also establishes the indicated stronger cofinal-free-quotient statement for each base quotient separately.

It does **not** assert any of the following:

* that G or H is a B-submodule;
* that the ordinary B-module quotients M/n^rM are flat over A/J;
* that M/H is free or flat over A itself when J is nonzero;
* that the choices of G, bases, or splittings can be made compatible as J varies;
* that M or M/JM is complete.

For a concrete illustration of the first distinction, let

\[
R=k[\epsilon]/(\epsilon^2),\quad
S=k[x]/(x^4),\quad \epsilon\mapsto x^2,\quad N=S.
\]

Then N is R-free on 1,x. The R-submodule G=R x is the k-span of x and x^3. It lies in tN for t=(x) and contains t^3N, so it is open, and N/G is R-free on the class of 1. Yet G is not an S-submodule, since multiplication of x in G by x gives x^2, which is not in G. This shows that the submodule category in the lemma is meaningful, not merely a terminological detail.

**Focused verdict on Lemma 5.5: valid as written, including the cofinal free quotient conclusion. No repair is required.**

## 3. Audit of the reverse implication in C

There are two separation arguments, and both have the stated finiteness needed for them.

For the first, N=M/m^sM is finite over S=B/m^sB. Every ideal H of R=A/m^s is finite because R is Noetherian. Hence H tensor_R N is a quotient of a finite direct sum of copies of N and is finite over S. The kernel element lies in every t^r(H tensor_R N), and Krull intersection over S applies. The use of an arbitrary-rank free module F_r causes no finiteness issue because the separation argument concerns H tensor_R N, not F_r.

For the second, I is finite over A and therefore E=I tensor_A M is finite over B. The quotient

\[
(I/(I\cap m^s))\otimes_A M
\]

is canonically the tensor of the image ideal I_s in A/m^s with M/m^sM. Its kernel from E is exactly the image of (I cap m^s) tensor_A M by right exactness. No unjustified injectivity is assigned to that source tensor product. Artin–Rees puts this image inside m^{s-c}E, and localness puts it inside n^{s-c}E. Krull intersection applies to E over B. This proves A-flatness by the reconstructed ideal criterion without completion or an omitted local-flatness theorem.

## 4. Audit of the boundary checks

The additional example with A=Q[z]_(z) and B=(A[t,w]/(w squared))_(z,t,w) is A-flat because the unlocalized algebra is A-free and localization is flat. Its closed fibre has dimension 1 and embedding dimension 2. Its t-powers survive modulo z, so the two adic topologies are not cofinal. The exhibited factorial-gap series is not rational because an eventual finite linear recurrence cannot have arbitrarily long zero runs followed by a nonzero term. Evaluation at t=w=0 sends any putative limit in B to a limit in A. These statements justify the claimed simultaneous absence of the additional assumptions.

The two counterexamples after that boundary test are also sound. In k(x)/k[x]_(x), multiplication by x is surjective, making the topology indiscrete, but has nonzero kernel, obstructing flatness. In the nonlocal map k[x,y]_(x,y) to k(x), every open-ideal target is killed by a power of x while x is invertible on the source module, so every map is zero; multiplication by y still witnesses nonflatness.

## 5. Limits and final disposition

No correction to A, B, C, or their stated examples is required by this reconstruction and audit. The original proof has not been edited. The auxiliary cofinal-free-quotient statement is valid with its precise R-submodule scope and is available to strengthen the exposition if desired.

This is an independently reconstructed proof in the statement-only sense, followed by a same-model self-audit. It supplies no claim of human checking, formal verification, or correctness of an unseen source proof. No literature comparison has been performed.

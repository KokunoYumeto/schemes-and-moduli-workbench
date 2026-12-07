# Paper 22: the known p-group case and subgroup accounting

Model: GPT-6 Astra (ChatGPT Pro mode; reasoning-effort setting not exposed by runtime). Prepared on 7 December 2026 UTC by the source-review worker. This note is source-aware; it is not part of the isolated reconstruction. No target manuscript was edited.

## Primary statement and attribution

Katz (1986, Theorem 2.1.4, printed p. 93) explicitly attributes the theorem to Harbater. With fixed geometric base points and paths, a finite p-group G, and specified **actual** local homomorphisms at a nonempty finite set P on a smooth proper curve X over a separably closed field of characteristic p, there are exactly |G|^γ global homomorphisms inducing those local homomorphisms. Here γ is the p-rank, dim over F_p of H¹_et(X,F_p), not the genus. The source's interpolation subgroup is H={1}, so there are no additional local conjugating choices in this exact count.

The proof is in Katz, §§2.2–2.4, printed pp. 94–98; all those pages were read. It uses the free pro-p coproduct of the local groups and the free pro-p group π₁(X)(p) of rank γ. Katz refers to Harbater's original §2.7. Katz's §1.4.8, p. 82, also states the henselian-DVR/completion Galois equivalence; this reconciles his henselian local notation with completed local fields.

The actual printed theorem page was rendered and viewed, to verify the exponent γ despite imperfect PDF text extraction.

## Consequence for conjugacy classes in a fixed p-group

Let s=|P|≥1 and prescribe G-conjugacy classes of local homomorphisms τ_x into a fixed finite p-group G. Choose x₀ in P and an actual representative τ_x at every point. Every G-conjugacy class of global homomorphisms has a representative whose restriction at x₀ is exactly τ_x₀: conjugate that global homomorphism by a suitable element of G.

For x≠x₀, its actual restriction is one of the |Orb_G(τ_x)| homomorphisms in the prescribed G-conjugacy class. For each such tuple, the cited theorem supplies exactly |G|^γ global homomorphisms. Counting all these representatives, without dividing by the size of any orbit, proves

\[
N_G(\{[\tau_x]_G\})
\le |G|^\gamma\prod_{x\ne x_0}|\operatorname{Orb}_G(\tau_x)|
\le |G|^{\gamma+s-1}.
\]

The first inequality may be sharpened by choosing x₀ to maximize its local orbit. This does not claim that conjugation is free or that all global orbits have size |G|. For s=1 and γ=0, it gives one class, consistent with the exact local-to-global theorem. If s=0, the separate proper-curve argument gives N_G≤|G|^γ because π₁(X)(p) is free pro-p of rank γ.

These are deductions from Harbater's theorem, as stated and reproved by Katz; they are not new independent finiteness results.

## Ambient conjugacy versus conjugacy in a subgroup

Let A be a finite group and G≤A a fixed finite p-subgroup. Fix an A-conjugacy class of local homomorphisms. Its intersection with Hom(G_K,G) can split into several G-conjugacy classes. Denote the number by N_x. If the intersection is empty there are no relevant global maps. Otherwise

\[
N_x\le [A:G].
\]

Indeed, after choosing one homomorphism τ representing the A-class, the elements a∈A for which aτa⁻¹ lands in G form a G-stable subset of A under left multiplication. Elements in one left G-coset give G-conjugate homomorphisms. Thus the number of resulting G-classes is no larger than the total number of left G-cosets. Stabilizers can only reduce this number.

For s≥1, sum the preceding fixed-G estimate over all tuples of refinements. The number of G-conjugacy classes of maps into G satisfying the prescribed ambient A-classes is at most

\[
|G|^{\gamma+s-1}\prod_xN_x
\le [A:G]^s|G|^{\gamma+s-1}
=|A|^s|G|^{\gamma-1}.
\]

Passing from G-conjugacy to A-conjugacy can only decrease this count. The expression with γ−1 is a valid real bound; it is obtained from the preceding integer product. It should not be misread as dividing individual conjugacy orbits by |G|. A less sharp expression, which avoids a negative exponent and also covers s=0 uniformly, is

\[
N\le |A|^s|G|^\gamma.
\]

## All representations with p-group image in GL_r(F_q)

Take A=GL_r(F_q), q=p^f, and fix its upper-unitriangular Sylow p-subgroup S. Its order is q^{r(r−1)/2}. Every homomorphism with p-group image is A-conjugate to one with image in S. Therefore the union of the S-conjugacy classes counted above maps surjectively onto **all** A-conjugacy classes with p-group image. There is no additional factor counting subgroups or embeddings: Sylow conjugacy is exactly what removes that factor.

Since |A|≤q^{r²}, for s≥1 the sharper estimate is

\[
N_{p\text{-image}}
\le |\mathrm{GL}_r(\mathbf F_q)|^s
q^{(\gamma-1)r(r-1)/2}.
\]

For every s≥0, the simpler uniform consequence is

\[
N_{p\text{-image}}
\le q^{s r^2+\gamma r(r-1)/2}
\le q^{(s+g/2)r^2}.
\]

The last step uses γ≤g. No bound on a different appears. If any prescribed local type has non-p-group image, the fibre restricted to global p-group images is empty.

The same group-theoretic reasoning applies to a fixed finite ambient group A with a chosen Sylow p-subgroup. It does **not** extend this estimate to unrestricted finite images: the exact local-to-global theorem used above concerns p-groups. In particular, it does not prove paper 22's general linear or field-semilinear theorem by itself.

## Suggested concise manuscript credit

“For p-group targets, Harbater's local-to-global theorem already gives exactly |G|^γ extensions of prescribed local homomorphisms, where γ is the p-rank; see Katz (1986, Theorem 2.1.4 and §2.4). After allowing local conjugacy and conjugating a p-group image into a fixed Sylow subgroup, this yields q^{(|P|+g/2)r²} as a bound for the p-group-image part of a GL_r(F_q) fibre. The representation theorems below allow arbitrary finite images.”

This is a candidate wording for root review; the inequalities and refinement argument above must accompany any fuller claim. It is not a request to add a separate numbered theorem to the paper.

## Bibliography and retrieval

Katz, N. M. (1986). Local-to-global extensions of representations of fundamental groups. *Annales de l'Institut Fourier, 36*(4), 69–106. https://doi.org/10.5802/aif.1069

Harbater, D. (1980). Moduli of p-covers of curves. *Communications in Algebra, 8*(12), 1095–1122. https://doi.org/10.1080/00927878008822511

Harbater's original paper was identified bibliographically through Katz's bibliography and the journal record; it was not independently read here. The exact theorem and its complete nearest proof were read in Katz.

Primary PDF: https://aif.centre-mersenne.org/item/10.5802/aif.1069.pdf

Local verification copy: `tmp/p22_novelty_sources/Katz1986.pdf`; 2,317,297 bytes; SHA256 `dbac7cd174a34660994fec429c39ff8b05c6553016942350b132b21aa7de98f0`. Printed p. 93 is PDF page 26 (one-based). The external PDF and raster stay outside the deliverable tree.

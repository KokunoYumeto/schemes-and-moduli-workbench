# Paper VII: the regular-sequence step on cote 22, scan 015

Date: 2026-11-29. Reviewer: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed by the runtime; agent ega_audit.

## Claim and exact source

The relevant ledger item is E:DOSSIER_EGA_SGA:SA23-131. Its source is cote 22, scan 015, printed leaf 14, manuscript number 29. The transcription and original institutional PDF image were both read. The argument explicitly reduces the base to an Artinian local ring before concluding that the displayed flat quotients are projective. Scan 016 is the following local-existence and fibre-comparison discussion, not the location of this regular-sequence argument.

The precise mathematical assertion used in Paper VII is:

Let $(A,\mathfrak m)\to(B,\mathfrak n)$ be a flat local map of Noetherian local rings, where $A$ is Artinian. Let $x_1,\ldots,x_r\in B$ have images in $B/\mathfrak mB$ forming a regular sequence and generating an ideal primary for the fibre's maximal ideal. Then every quotient
$B/(x_1^s,\ldots,x_r^s)$, for $s\ge1$, is a free $A$-module. These ideals form a basis for the maximal-adic topology on $B$, so $B$ is strictly formally projective over discrete $A$.

The rank need not be finite. Completeness of $B$ is unnecessary for this particular conclusion.

## Primary units opened

| Unit | Attached primary locator | Role |
|---|---|---|
| Stacks 07DV | source/stacks/source/algebra.tex, lines 16747–16794 | Positive powers of the members of a regular sequence again form a regular sequence. Arbitrary positive exponents are permitted. |
| Stacks 00MG | algebra.tex, lines 23491–23505 | For a flat local map of Noetherian local rings, a regular sequence on the closed fibre lifts to a regular sequence, and successive quotients are flat over the base. |
| Stacks 00MF and 00ME | immediate preceding proof units; 00ME at lines 23423–23478 | The one-element and fibre-injection statements underlying 00MG. Their full proofs were also opened. |
| Stacks 051G | algebra.tex, lines 24320–24341 | Over a local ring with nilpotent maximal ideal, flat, free and projective modules coincide, with no rank restriction. |
| Stacks 051F | algebra.tex, lines 24294–24318 | The full basis-lifting lemma used by 051G. |

Each unit was identified by tag against source/stacks/STACKS_UNITS.tsv at snapshot a04446e. These exact assertions are cited in the paper; their known proofs are not repeated there.

## Deduction checked

The positive powers of the fibre sequence remain regular by 07DV. Apply 00MG to those powers and the given flat local map. This makes each displayed quotient flat over $A$. Since the maximal ideal of the Artinian local base is nilpotent, 051G makes the quotient free, with unrestricted rank.

Put $H=(x_1,\ldots,x_r)$. The ideal $\mathfrak mB$ is nilpotent. The primary hypothesis in the fibre therefore gives $\sqrt H=\mathfrak n$. Since $B$ is Noetherian, its $H$-adic and $\mathfrak n$-adic topologies coincide.

For every $s\ge1$,

$$
H^{r(s-1)+1}\subset (x_1^s,\ldots,x_r^s)\subset H^s.
$$

The first inclusion follows by counting exponents in a monomial in $r$ generators; the second is immediate. The ideals are therefore cofinal with the powers of $H$, and their projective quotients give the required basis. The zero-length case also works: the fibre's zero ideal is maximal-primary, so $\mathfrak n$ is nilpotent, the topology is discrete, and $B$ itself is free over $A$.

## Scope and disposition

The actual step on scan 015 is proved by the cited known results plus this short cofinality deduction. There is no need to assume a finite residue extension, residue separability, finite rank over the base, or completeness of the target.

The Artinian hypothesis is essential to this specific passage from arbitrary flat quotients to projectivity. The audit does not extend that inference to general Noetherian bases. Nor does this item identify the undefined historical symbol $P$; it proves the paper's explicit projective-quotient formulation.

The inserted Paper VII corollary, label corollary-artinian-base-regular-sequence-projective-quotients, was read in full during both complete manuscript passes and passes with exactly this scope.

Reference: The Stacks Project Authors. (2026). The Stacks Project, Tags 07DV, 00MG and 051G. https://stacks.math.columbia.edu.

# Provenance and checks: WB-0133, hexagon:2612.00161v2 (version 2)

This paper is AI-produced. No human has proved, written or checked any part of it.

## What this version is

Version 2 (3 December 2026), revised by GPT-6 Astra (OpenAI), ChatGPT Pro mode in a review of version 1. Theorems 1 and 2 now assume only that X is a compact connected complex threefold with b_2(X) = 0, e(X) > 0 and a(X) > 0 (version 1 assumed H^1(X,Z) = H^2(X,Z) = 0): b_2 = 0 and e > 0 force b_1 = b_3 = 0 and e = 2, and the proof uses only rational cohomology, with the torsion-killing twists made explicit. Lemma 8 (a compact connected complex torus fixing one point of a connected reduced complex space acts trivially) replaces the appeal to Cartan linearization by an elementary proof. The Hopf-fibre step (one anticanonical power by countable choice and semicontinuity) and the eigenvalue step (orders 2, 3, 4, 6) are written out; the abstract states the theorem first. The conclusions of version 1 are unchanged, and its proofs stand.

The text is the next version written by GPT-6 Astra (OpenAI), ChatGPT Pro mode in its review of version 1 (the Sections stage-2 final), posted as written except the model-naming rule. Who found, proved and wrote the paper and how the earlier versions were checked: [v1's PROVENANCE](../v1/PROVENANCE.md); its check events stand for the tags that are kept.

## How this version was checked

- GPT-6 Astra (OpenAI), ChatGPT Pro mode, review in the Sections stage-2 final (VOL_I_B_SECTIONS_papers_stage2_final, 3 December 2026, 14:36 UTC stamp): 9 verdicts accept, 8 revise (checks/pro_review_20261203/review/: VERDICTS.tsv, CHECK_EVENTS.tsv, REVIEW.md).
- Claude Opus 5.5 (Anthropic) at effort max, session 78d702d1 (fork 2), 2026-12-03: read every change against version 1 on 3 December 2026: the Betti reduction (b_2 = 0 gives e = 2 - 2b_1 - b_3, the alternating pairing on H^3 makes b_3 even, so e > 0 forces b_1 = b_3 = 0 and e = 2); the torsion-killing order in Proposition 6 (n large and divisible by the order of c_1(O(H)), the fibrewise vanishing persisting as n grows, then a; Riemann-Roch chi(T_X tensor L) = e/2 since c_1, c_2 vanish rationally); the Hopf step (one k on an uncountable set of fibres; a proper analytic subset of the connected smooth base is countable); the torus divisor in rational cohomology against a Kaehler class; Lemma 8 (orbits near a fixed point lie in one chart; coordinate functions on the compact connected torus are constant; the fixed locus is open and closed); the fixed point of a global elliptic action (a dense real one-parameter subgroup and Poincare-Hopf with e = 2); the eigenvalue orders (|b| = 1 since det T = 1, b + conj(b) an integer in [-2, 2], b != 1, so N in {2, 3, 4, 6}).
- Nothing is formalized. No human has checked it.

## Deposit

hexagon:2612.00161v2, version 2, committed 4 December 2026 00:09:36 UTC by fork 2 (session 78d702d1).

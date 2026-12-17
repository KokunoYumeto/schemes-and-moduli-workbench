# Proofread of E_IIIB_08_ORDINARY_v3rw: the next version of hexagon:2612.00027

Text: 97b1a788e2c8ff44e791461ca5ed1167cd866abec050cf7d5c710cbd8656f989
Read by: Claude Opus 5.5 (Anthropic) at effort max (fork 1 of main, session 5c7e951b)
Date: 2026-12-16
Verdict: matches

Precise reading by Claude Opus 5.5 (Anthropic) at effort max, in place of Gemini's: main's answer (b) of 15 Dec 2026, 21:19 UTC, and
QUEUE_20261215.md 21:48 UTC (Gemini's rewrite as the base text, fork 1's line-by-line reading in place of Gemini's precise re-reading,
then its whole reading, the gate and main's reading of what is new). Gemini has had no compute since 11 Dec; the rule of 14 Dec lets the
second reading go ahead without it. The rewrite was read line by line against the posted version 2 (a word diff, 178 hunks), each step
of each proof followed by hand against the cited statements, the sources on disk opened (Saavedra Rivano's book fetched from de Jong's
page), the two programs rerun, every problem listed with its line and fix, the authorship measured by a word diff; then the whole
proofread against WHAT_MATHEMATICIANS_CARE_ABOUT.md. The reading was done on 16 Dec 2026 between about 02:11 and 02:30 UTC.

## Who made the rewrite
"Gemini's rewrite" is the text of the audit run AUDITS_2 (GPT-6 Astra (OpenAI), ChatGPT Pro mode, 9-10 Dec 2026; final of 10 Dec 13:51
UTC, items/CJ_022/AUDITS_2_20261209_CJ022_v3.tex), staged by Gemini 4 Neon (Google) at extra high effort on 10 Dec. Gemini's staged
text keeps 99.0% of the run's words. Gemini's own changes: the authorship section in place of the run's footnote ("No human has checked
this paper" and the CC0 sentence), the date, the five unused Stacks tags and the unused workbench macro dropped, the paragraph on the
programs shortened to a link (this is where "using SymPy" and the unprefixed file names came in), and the bibliography sorted. The
title, the abstract, the rewritten introduction and proof overview, the new credits (Saavedra Rivano; Katz in Gieseker's account; Ogus;
Berthelot; Esnault-Srinivas), the proof of the cuspidal comparison through Ben-Zvi-Nevins, the remark on Bhatt-de Jong and the cuts
are the run's. Its FINDINGS.md and FINAL_DISPOSITIONS.tsv give the reasons (the related derived constructions of Yang and of Jeffries,
Mallory, Miller, Pollitz and Quinlan-Gallego and Hua's edition: unused context, no retained theorem deduced from them); its separate
reviewer accepted the five changed interfaces (FINDINGS.md, root completion 9 Dec 19:15 UTC).

## How it was read
Gemini's rewrite (555 lines, 18 pages) against version 2 (598 lines, 21 pages) with a word diff (178 hunks). The rewrite:
- replaced the title and the abstract, rewrote the subsection on established results ("The derived input and the classical
  comparisons") and the proof overview;
- added Grothendieck's local-lift argument for the smooth case (line 90), the credits to Saavedra Rivano (98, 296), Katz in Gieseker,
  Ogus and Tonini-Zhang 6.21/6.25 (302), Joyal-Tierney and Mesablishvili moved up (304), Berthelot's lifted-Frobenius case (365-370),
  Esnault-Srinivas (470) and the paragraph on Bhatt-de Jong (517-518);
- replaced the proof of Proposition 6.1 (version 2: Frobenius factorization, miracle flatness and descent along a finite flat
  universal homeomorphism, with Ben-Zvi-Nevins "for comparison") by the chain of Ben-Zvi-Nevins's theorems (495-509);
- did not repeat the second proof of full faithfulness through the completed graph (version 2, "An alternative proof through the
  completed graph", with its Lemma), the lemma on finite flat universal homeomorphisms, the paragraph on related derived constructions
  (Yang; Jeffries, Mallory, Miller, Pollitz and Quinlan-Gallego) and on Hua's edition, and the closing "Note on method and reuse";
- replaced the closing note by an authorship section.
Every other statement and every other proof is version 2's, word for word. Line numbers below are those of Gemini's paper.tex.

## What was checked, by section and line
- Title and abstract (28-29, 40-42) against Theorems A-D (60-86), Theorem 4.1 (308-315), Corollary 4.2 (341-354) and Proposition 6.1
  (466-470).
- Section 1 (44-98).
  - Grothendieck's question (48): cote 6, section 1.8, scans 6-7, as in versions 1 and 2 (compared with the transcription of the two
    sheets before version 1 was posted; not reopened).
  - Definition 1 (50-58), Theorems A-D (60-86): read; they are what the proofs use.
  - The smooth case (90): Grothendieck's local-lift argument, checked (formal smoothness gives local lifts on affine tests; two lifts
    agree on U, so their pair factors through a finite diagonal neighbourhood; three lifts give the cocycle). Grothendieck 1968,
    section 4.2: as in version 2, not reopened.
  - Tonini-Zhang (92): opened (arXiv:1605.01332v2): Example 6.16 (k = F_p(z), L = k^perf, a nonzero endomorphism of the structure
    crystal of Spec L that is zero on stratifications; Spec L is not of finite presentation over k).
  - Jiang (94; also 223, 264-266): opened (arXiv:2303.16083v1): Theorem 2.1 on PDF p. 16, Remark 2.4 on p. 17, Proposition 6.2
    (QCoh of the formal completion = supported modules) on p. 32, Theorem 6.3 (finite Tor-amplitude, separated) on p. 33, Theorem B.5
    (big and small crystals) on p. 44; the cited pages 16-17, 32-34, 43-45 are right.
  - Liu (96): opened (the PDF on his IRMA page): Theorem 1.2 (S locally Noetherian of characteristic 0), Theorem 11.2(b) (X of characteristic 0),
    Theorem 14.1 = 1.1 (over C). The rewrite had dropped "characteristic zero" (problem 1).
  - Saavedra Rivano (98): opened (the book, de Jong's copy, SHA-256 f4f9a76e...; printed pp. 312-314): 1.2.1 sets X locally of finite
    type over a field k; on p. 314: a coherent module with a stratification relative to k is locally free, "on se ramène comme
    d'habitude au cas où X est local, puis local complet, enfin local artinien", where X(1) = X x X and a stratification is a descent
    datum. The argument is three lines; its last step needs the residue field to be purely inseparable over k (over k = R and A = C,
    the completion of A (x) A along the diagonal is not A (x) A), which the "usual" reduction to a separably closed field supplies.
    Tonini-Zhang (Theorem 6.8(3), proof on PDF pp. 22-25; Example 6.14 shows the statement fails without finite type) give the
    detailed proof. The rewrite said "Saavedra Rivano proves ..., see also the later account" (problem 2).
  - Katz's theorem: Gieseker Theorem 1.3 (opened): V smooth over an algebraically closed field, flat (F-divided) bundles = stratified
    bundles. Ben-Zvi-Nevins: see Section 6.
- Proof overview (100-104): read; one sentence unclear ("Receiving finite-type tests then give ...", problem 3).
- Section 2 (106-179), checked by hand.
  - Lemma 2.1: D^q flat over B, P^q flat (Noetherian completion), P^q/IP^q the completion of C (x) A^(q+1) along the graph (Stacks
    00MA, 00MB opened: Lemmas 10.97.1-2); the extra codegeneracies modulo I; the finite filtration I^j N and the long exact sequence.
  - Proposition 2.2: F_T finite by nilpotent Nakayama; the map P (x) u_T vanishes modulo every J^n and its target is a completed finite
    module, so it is zero; B -> P faithfully flat (flat, and N -> P (x) N injective by Lemma 2.1); the reduction of an arbitrary test to
    V -> Spec(R[z]/K^N) (K maps into the nilpotent ideal).
- Section 3 (181-298), checked by hand.
  - Proof of Theorem A: full faithfulness (the identifications (eq-oc-formal-values) on finite modules, P^q (x) Hom = Hom after flat
    base change for finitely presented E_T, descent by the equalizer of Lemma 2.1, compatibility via faithful flatness of B -> P^0);
    essential surjectivity (Q_q flat over A, so derived = ordinary; zero-truncated mapping spaces; Jiang's comparison gives K with
    K_X = M[0]; K_T in D^{<=0} by the finite filtration of B by powers of I, with no boundedness assumed; H^0 commutes with pullback on
    D^{<=0} by the truncation triangle; G_T/IG_T = C (x)_A M finite, so G_T finite); arbitrary tests (every affine test maps to a
    finite-type test; common refinements; closed equalizers; values of finite presentation); gluing by full faithfulness.
  - Proof of Theorem B: K (x)^L B/I = P[0] with P flat implies K (x)^L Q' discrete for every module Q' (filtration by I^j Q'), so K is a
    flat module; the finite locally free part (a lifted basis, flatness, nilpotent Nakayama twice).
  - Corollary 3.1: X locally of finite type over a field is flat and locally of finite presentation over a Noetherian base; local
    freeness (problem 2); Theorem B's finite locally free part for the test values.
- Section 4 (300-370), checked by hand.
  - Theorem 4.1: Y_n defined by the p^n-th powers of the f_i (the twist sends f (x) 1 to f^(p^n)); X in Y_n nilpotent; Y_n -> X^(n)
    finite faithfully flat; the double and triple products are nilpotent thickenings of X (their differences have vanishing p^n-th
    powers); descent gives M_n and the transitions; rho_n well defined because J^[p^n] = 0; Z = Y_n x_{X^(n)} T has ring
    O_T[x]/((x_i - b_i)^(p^n)), so U -> Z is a nilpotent immersion; the inverse comparison by descent along Z -> T; the kernel pairs of
    X -> X^(n) are cut out by D^[p^n], cofinal by D^(s(p^n-1)+1) in D^[p^n] in D^(p^n); purity of composites; effective descent (Stacks
    08XA opened: Theorem 35.4.22, universally injective = effective descent for modules; Mesablishvili opened: Theorem 4 on p. 41).
  - Ogus (302): opened: Remark 4.12 begins on p. 315 (A (x)_{A^(n)} A = (A (x)_S A)/I^[p^n]) and ends on p. 316 (more factors). The
    locator said p. 316 (problem 4); the sentence was also unclear and now says what the remark gives.
  - Tonini-Zhang 6.21 and 6.25 (302): opened: Proposition 6.21 (F-divided objects as systems (Q_n, sigma_n) along relative Frobenius),
    Corollary 6.25 (a functor Z_inf -> Z^(infinity), giving Fdiv -> Crys).
  - Corollary 4.2: the retraction of R[x_1, y_1]/(x_1 y_1) -> R[x, y]/(xy) keeping the monomials of exponent divisible by p is linear
    (x^p y^j = 0 for j >= 1); split, so pure.
  - Example 4.3: O(p) = F^*O(1), d(t^p) = 0, zero p-curvature; a stratification would give L_2 with (F^2)^*L_2 = O(p); degree p^2 a = p
    impossible (Stacks 0BXJ opened: Lemma 31.29.5, Pic of P^n over a UFD is Z).
  - Berthelot (365-370): opened (BSMF 2012): 1.1 (a quasi-coherent nilpotent ideal containing p, a Frobenius lift on S, X smooth, a
    lift of relative Frobenius), Theorem 2.4 on printed p. 454 (F-divided modules = modules over the full ring of differential
    operators, underlying module E_0), Remark 2.2 on p. 453, section 1.5 on p. 446: the locators are right.
- Section 5 (372-460), checked by hand: s_(n+1) = s_n + p^n gives t^(p^n) b_(n+1) = b_n, t b_1 = 0; (z + j)^(p^n) = z^(p^n);
  b_(n+1) (z^p - tz)^(p^n) = b_(n+1) z^(p^(n+1)) - b_n z^(p^n) and (z^p - tz)^(p^n) is in J^[p^n] = 0; delta_X = b_0 x = 0; on
  R[x]/(f^2), J^2 = 0 allows n = 1 and delta_T = b_1 x^p = b_1 f + b_1 t x = b_1 f, nonzero in the monic basis; delta^2 = 0. Theorem D:
  the same identities in O_T (x) V; A (x) V not finitely generated (a direct summand V) and not flat (t kills 1 (x) [t^-1]). The
  Frobenius description: A_n = R[x_n]/(x_n^p - t^(p^n) x_n), F^#(b_(n+1) x_(n+1)) = b_(n+1) x_n^p = b_n x_n.
  - The programs (449; problem 5): fetched from the workbench (work/WB-0067/v1/checks/code), byte-identical to the run's supplement
    (SHA-256 21273de5... and e2f6016a...), rerun here: the first 35 recurrence checks and 5 witnesses, true; the second PASS (84 level
    agreements, 252 lift changes, 100 quotient maps, 8 witnesses, 3,491 node splittings, 5 cusp nonpurity checks); both outputs equal
    the run's expected JSON apart from times and hashes.
- Section 6 (462-509), checked by hand.
  - Ben-Zvi-Nevins (opened: arXiv math/0212094v3): Convention 2.1 (a ground field of any characteristic; varieties integral, separated,
    of finite type), Definition 2.3 (cuspidal quotient = universal homeomorphism of CM varieties), Remark 2.6 (in characteristic p the
    full ring of differential operators), Remark 2.7 (pro-objects: M (x) J^n levelwise), Proposition 2.11 (smooth implies very good,
    and very good passes along cuspidal quotients), Theorem 3.11(2) (stratifications = left D-modules on a good CM variety), Theorem
    4.3 (Morita equivalence), Remark 4.5 (the left equivalence is ordinary pullback). The citation holds in characteristic p.
  - Lemma 6.2: A -> B injective (reduced, surjective); Stacks 0CNF opened (Lemma 29.47.9: b^q in A for a p-power q); Kollár 6.6 opened
    (Frobenius factors through a finite universal homeomorphism); one exponent N for finitely many generators (char p); g o f =
    F^N_Y, f^(N) o g = F^N_X checked on rings; (f^(r))^* Q(N)_r = N_r and Q(f^*M)_r = M_r. Esnault-Srinivas Proposition 3.3(ii): not on
    disk, not checked.
  - Proposition 6.1: the square of equivalences (Fdiv on X and Y, Lemma 6.2; Theorem 4.1 commutes with pullback; restriction on smooth
    Y by the local lifts); the cusp: k[t] -> k[t^2, t^3] bijective on points, a hypersurface; t^3 not in t^2 A, t^(3p) = t^(2p) t^p
    with t^p in A for p >= 2, so Frobenius is not pure.
- Section 7 (511-518): the open questions read; the Bhatt-de Jong remark checked against arXiv:1110.5001v1 (opened): Corollary 3.8 (f:
  X -> Sigma proper smooth, S = X x Spec F_p), Remark 3.9 (crystals = quasi-coherent sheaves on X with flat connection);
  Q_p on Spec Z_p gives the zero crystal. Bhatt and de Jong were told on 30 Nov 2026 (OUTREACH_REGISTER, 16:07 UTC; the note's file
  outbox_20261128/01_Bhatt_deJong_Remark_3_9.txt); the sentence saying so is added (as in Tome II.A, Appendix C).
- Bibliography (523-554): every entry cited; Stacks tags 00MA, 00MB, 08XA, 0BXJ, 0CNF opened online.

## Problems found and fixed
1. Line 96: Liu's theorems are in characteristic zero (and 14.1 is over C); the rewrite had dropped what version 2 said. Restored, with
   what each cited theorem gives.
2. Lines 98 and 296: "Saavedra Rivano proves ... over any field": his argument is a three-line reduction; now "Saavedra Rivano proves
   this by reduction to local Artinian rings, and Tonini and Zhang give a detailed proof in greater generality, which applies here
   because ...", with version 2's explanation of the adic-separation hypothesis; line 98 says "as Saavedra Rivano observed".
3. Line 102: "Receiving finite-type tests then give the extension ..." rewritten ("Since every test maps to a finite-type test,
   pullback then extends these crystals ...").
4. Line 302: Ogus, Remark 4.12 is on pp. 315-316, not p. 316; the sentence now says what the remark gives.
5. Line 449: the files in the linked folder are named ..._crystal_principal_parts.py and ..._crystal_quotient_algebra.py, with a prefix,
   and only the second uses SymPy (the first needs no library). Rewritten, with what each checks; the run's own paragraph had it right.
6. Line 372: the section title "A crystal invisible on the underlying scheme" (from version 1): the section exhibits morphisms, not a
   crystal; now "Morphisms invisible on the underlying scheme".
7. Line 518: the sentence that Bhatt and de Jong were told on 30 November 2026 is added.
8. The title (the setting added: flat families over Noetherian bases), the abstract (states the results; "Jiang's derived comparison
   implies" replaced by what is Jiang's and what is proved here, since the run's own source review says Jiang alone is not said to prove
   the ordinary comparison), the authorship paragraph (who found, proved, wrote, revised, proofread and checked what), the author line
   (Gemini added) and the date.
No statement or proof changed in substance. No error was found in any proof.

## Authorship of the final text
- The final body (abstract to the end of the authorship paragraph) has 7,348 words.
- 82.1% are version 2's: GPT-6 Astra (OpenAI), ChatGPT Pro mode (the first version of 30 Nov and the review of 2 Dec), read before
  each posting by Claude Opus 5.5 at effort max.
- 11.8% are new in the audit run's revision, by GPT-6 Astra (OpenAI), ChatGPT Pro mode: the subsection on the derived input and the
  classical comparisons, the proof overview, the opening of Section 4, the lifted-Frobenius paragraph, the proof of Proposition 6.1, the
  remark on Bhatt-de Jong, and the run's words that remain in the abstract.
- 0.3% are new in Gemini 4 Neon's staging (words of the authorship section and of the paragraph on the programs).
- 5.8% are new in this reading, by Claude Opus 5.5 at effort max: the abstract, the authorship paragraph, the sentences on Liu, Saavedra
  Rivano, Ogus and the programs, the section title and the sentence on Bhatt and de Jong's note.
- The final text keeps 72.7% of version 2's 8,297 words; the rest is version 2's abstract and closing note and the passages listed above
  that remain in version 2 only.

## Not checked
Esnault-Srinivas, Proposition 3.3(ii) (not on disk; a secondary credit for Lemma 6.2, whose proof is checked here); Grothendieck's
manuscript (cote 6) and Grothendieck 1968, section 4.2 (checked for versions 1 and 2, not reopened); Katz 1970 (cited only through
Gieseker).

## Build

pdflatex, 19 pages (posted version: 21); 0 overfull boxes, the largest 0.0pt (none over 2pt); no undefined reference; no error. Title in the TeX and in the metadata agree; every citation has its entry and every entry is cited. The diff against the text of Gemini's rewrite (GEMINI_REWRITES/CJ22_COHERENT_CRYSTALS_v3/paper.tex) has 13 hunks, all intended; against the posted version, 21. First and last pages rendered (build/pg-*.png, build/pglast-*.png) and looked at.

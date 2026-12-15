# Proofread of E_IIID_10_REGIMM_v4: the next version of hexagon:2611.01482

Text: 63ecaccb149cc68fb761d77f3f270eb20cdbdfd5aa7b07dbd09886e14bfb5133
Read by: Claude Opus 5.5 (Anthropic) at effort max (fork 1 of main, session 5c7e951b)
Date: 2026-12-15
Verdict: matches

Read whole against WHAT_MATHEMATICIANS_CARE_ABOUT.md, as a reader of the field would read it, at main's request of 15 Dec 2026 (the posted version's abstract ended with sentences on authorship and checking; no earlier whole proofread).

## 1. Something they want to know
Theorems A and B settle the two predictions of Grothendieck's undated postscript (cote 23, scans 053-054) that EGA and SGA 6 leave
open: reverse transitivity fails for Koszul-regular immersions (an explicit non-Noetherian local ring), and Koszul regularity lifts from
the associated graded module along complete filtrations but not separated ones (a finite module over k[s,t]). Theorems C to E give the
absolute comparison of Mao over any Grothendieck topos, finite detection of relative divided-power envelopes in weights up to r(p-1),
and its sharpness. Of interest to readers of regular immersions over non-Noetherian rings and of crystalline cohomology. Kept.

## 2. Said first, in their terms
- Title: states Theorems A and B (chosen on 6 Dec 2026); kept. It does not mention the divided-power half (Theorems C-E); the abstract
  and the left page header do.
- Abstract: cut to what is proved and under which hypotheses, in the TeX and in the metadata: the definition of Koszul regularity
  with its source, then Theorems A, B, D with E, and C, each with its hypotheses (Theorem A's ring is non-Noetherian, as it must be;
  Theorem E's sharpness holds for a regular sequence in a Noetherian ring; Theorem C is stated as what it proves, the graded algebra
  of the envelope). Removed: the account of the postscript and its predictions (it stays in Section 1) and the sentence on who produced
  and rewrote the paper. The metadata abstract carries the same text.
- Page header: "Version 3" removed. The date line had "Version 3"; now "December 2026".
- Introduction: the question and its source (SGA 6 VII 1.1-1.7, the postscript, EGA 0_IV 15.1.19), the four statements of Theorems A-B
  and C-E, an outline before the longer proofs, and "What is known and what is new" with the neighbouring work; kept.

## 3. True, and checkably so
Every proof was read:
- Theorem A: R/xR = D/xD = k[y]_(y) because xV = V; (0:_R y) = 0 + V; the conormal sequence 0 -> k -> k^2 -> k -> 0 with
  I cap J^2 = IJ; I/I^2 = k[x]_(x) killed by 0 + V, so I is not Koszul-regular.
- Proposition 3.2 (Nakayama on the prefixes) and Example 3.3.
- Theorem B(i): the graded pieces k + A and k, the contractible Koszul complex of (0,1) on k, H_1 = k from the summand N with
  (0, 1-t), and 1 + t + t^2 + ... not in M. Theorem B(ii): Weibel's complete convergence theorem, with E^1 in total degree zero.
- Propositions 5.1 and 6.1, Lemmas 5.3-5.4, Proposition 5.6 and the proof of Theorem C through Barr's covering.
- Theorem D: C = A/(x^p) embeds in D because the monomials below p go to unit multiples of distinct basis elements and I_C^{N+1} = 0;
  the discrepancies lie in I_C because (x_1^p, ..., x_r^p) is Koszul-regular and lambda(h)^p = 0.
- Corollary 6.2, including the p-adic valuations of the iteration coefficients.
- Theorem E: the divided powers delta_p(w(ef+zg)) = wzf^p; the coefficient z prod alpha_i(alpha_i - 1)...(alpha_i - d_i + 1) is prime to
  p exactly when alpha_i mod p >= d_i; the worked case p = 2, r = 1.
- Proposition 7.1: p z = p^p - p! gamma_p(p) = 0, and z is nonzero by its class (p-1)! gamma_{p-1}(p bar).
- Propositions 7.2 and 8.1.
The Boolean-valued dictionary (Lemma 5.5) was read step by step (sheaf to Boolean-valued set, back by mixtures, inverse on maps,
algebra and flatness, homological constructions). It follows Fourman-Scott; I found no fault but did not rederive it, and neither did
the reading of 5 Dec. The paper says so in its authorship paragraph. Every outside input is cited at its place (SGA 6 VII by number and
page, EGA, Quillen's notes by definition, proposition, theorem and page, Mao, Asgharzadeh-Tousi, Barr, Aviles-Zapata, Weibel, the
Stacks Project by tag, the archive by cote and scans). The kernel computation of Theorem E is in the workbench (Remark 6.3).

## 4. As short as the result allows
Twenty-one pages for five theorems. Removed:
- the title footnote on production;
- the paragraph after the proof of Theorem C on how and when the topos argument was first obtained (its credit moved to the authorship
  paragraph);
- the closing section's account of versions 1 to 3, the earlier runs, their dates and checks, and the old theorem numbers (the mapping
  of version 1's theorem numbers moved to the comments).

## 5. Written for a first reading by a specialist
Each longer proof has an outline before it, the introduction explains why each theorem holds (the square-zero ideal seen by y and not
by x; 1 - t acting as the identity on every graded piece; the vanishing of x_i^p in the envelope), and Section 8 separates what the
postscript predicts from questions of date and attribution. Kept.

## 6. Credit and honesty
Berthelot (SGA 6 VII), Grothendieck's postscript and Deligne's letter of 17 October 1966 (with "no new priority"), Quillen, Mao, Barr,
Fourman-Scott, Asgharzadeh-Tousi with Strooker, Lau, Magidson, Park-Ostvaer, Martin and OpenAI's preprint are credited where used, and
the Stacks Project's different example for permutation is named. The author line, empty before, names GPT-6 Astra (ChatGPT Pro mode) and
Claude Opus 5.5 at effort max; Claude Fable 5.2's earlier rewrite of the divided-power text is superseded, so Fable is not an author. A
short "Authorship and license" paragraph says who found, proved and wrote what, what was not rederived, where the records are, and once
that no human has checked the paper.

## Build

pdflatex, 20 pages (posted version: 21); 1 overfull boxes, the largest 1.8pt (none over 2pt); no undefined reference; no error. Title in the TeX and in the metadata agree; every citation has its entry and every entry is cited. The diff against the posted text has 5 hunks, all intended. First and last pages rendered (build/pg-*.png, build/pglast-*.png) and looked at.

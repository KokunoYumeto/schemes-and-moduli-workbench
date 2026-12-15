# Proofread of E_IIID_13_NATBUN_v4: the next version of hexagon:2611.01483

Text: 118720ec8c90608b5b913b7115bd4798682270708540d3ea702ef6e8968cc01a
Read by: Claude Opus 5.5 (Anthropic) at effort max (fork 1 of main, session 5c7e951b)
Date: 2026-12-15
Verdict: matches

Read whole against WHAT_MATHEMATICIANS_CARE_ABOUT.md, as a reader of the field would read it, at main's request of 15 Dec 2026 (the posted version's abstract ended with sentences on authorship and checking; no earlier whole proofread).

## 1. Something they want to know
Theorem D extends Cliff's finite-order bound for natural modules (her ground field algebraically closed of characteristic zero) to
quasi-coherent modules of any rank over an arbitrary base scheme, sharply; Theorems A-B classify natural bundles at a fixed order over any
base, answering the fixed-order question of unsigned notes in Grothendieck's archive; Theorem C gives finite order under formal locality.
The paper also records a gap in the passage from polynomial coordinate changes to etale germs in Cliff's Theorem 5.2.1 (Step 2) and a
misprint after EGA IV 16.1.2. Of interest to readers of natural bundles, D-modules on stacks of germs and the EGA. Kept.

## 2. Said first, in their terms
- Title: was "Finite order for algebraic natural modules over an arbitrary base, after Cliff", with the subtitle "Coordinate frames in
  the Grothendieck archive" (a topic label). It now states Theorem D and keeps the credit: "Natural quasi-coherent modules with bounded
  dilation weights have finite order over any base, after Cliff". The source, the title page and the metadata agree.
- Abstract: cut to what is proved and under which hypotheses, in the TeX and in the metadata: Theorem D with its hypotheses (any S,
  d >= 1, weights in [a,b]) and sharpness, its relation to Cliff's theorem in one clause, Theorems A-B and Theorem C. Removed: the
  sentence on the method ("The proof contracts two coordinate charts") and the sentences on who produced, reconstructed and rewrote it.
- The page headers carried the series name ("Cohomology and motives IV: schemes"); removed. The right header "Natural bundles" stays.
- Introduction: the question, the definitions (natural bundle, pointed n-locality, effective Zariski descent, formal locality, natural
  quasi-coherent module and its weight grading), the four theorems and the comparison with the smooth, holomorphic and formal-coordinate
  theories are there. Removed from "Credit and context": the sentences on versions 2 and 3, and "No priority claim is made", which sat
  oddly beside the statement of what is new.

## 3. True, and checkably so
Every proof was read:
- Lemma 3.1, including the count q_{d,n} = d(binom(d+n,n) - 1 - d).
- Lemma 3.2 (the transition kernel; the example C = k[t], n = m = 1).
- Theorem A: the translation trivialization over the whole affine space, the action from the universal polynomial coordinate change with
  its law over G_n x G_n, the centered overlap comparison without a Zariski inverse of an etale chart, the cases n = 0 and d = 0, and
  morphisms.
- Theorem B, and Lemma 5.1 with Theorem C (faithful flatness of H_n -> H_infinity, the finite stage of the coaction, gluing over a
  finite cover).
- Theorem D, step by step. The pullback D of a centered chart along (t,z) -> tz; h*I inside (t) and t a nonzerodivisor, so
  f' = (f o h)/t is defined. f' is etale near the section, with linear part df (dp)^{-1} at t = 0. f - g in I^{n+1} gives
  f' - g' in (t^n). The conjugation formula A_{f'}(t) = C_{delta_{1/t}}^{-1} A_f C_{delta_{1/t}} from the composition law: the weight
  (i -> j) component is t^{j-i} times that of A_f - A_g, and it lies in t^n E_j(T)[t]. Since j - i <= b - a < n, the component
  vanishes; the Laurent coefficients are unique whatever the torsion or rank of E_j.
- The finite-type and finite locally free clauses of Theorem D, sharpness (z -> z + z^m is etale at 0 with the identity (m-1)-jet;
  the dilation for m = 1), and Corollary 6.1.
- Examples 7.1-7.4: over F_2, (b + at)^2 = b^2 in k[t]/(t^2), and alpha_2 acts trivially in one action only; Omega^1 on P^1 is O(-2);
  t -> t + t^{n+1}.
Every external input is cited at its place: the Stacks Project by tag, EGA IV by number, Kolar-Michor-Slovak by section and page,
Navarro-Navarro-Tejero Prieto by theorem, Cliff by theorem, step and proposition, and the archive by cote and scans. The finite
calculations are programs in the workbench, named in the authorship paragraph.

## 4. As short as the result allows
Twelve pages for five theorems, a lemma that corrects the EGA and four examples, each marking one hypothesis (thirteen before: the last reference line had a page to itself, and the space between references is now 1.5pt). Removed:
- the title footnote on production;
- the version sentences in Section 1;
- the closing "Method and availability" account of runs, dates, reconstructions and the scope of the finite calculations; the scope
  sentence is kept in short form in the authorship paragraph.

## 5. Written for a first reading by a specialist
Section 2 is a proof overview (translation trivialization, universal coordinate change, centered overlaps, the finite coefficient stage,
the contraction of two charts) before the proofs; Section 8 says what is and is not answered (general finite-type affine values remain
open). Kept.

## 6. Credit and honesty
Cliff's bound is credited in the title, the abstract and the theorem's name, and her proof's gap is stated with its exact place and with
how the present proof avoids it. The archive leaves are credited as the source of the question, with their unidentified hand.
Kolar-Michor-Slovak, Palais-Terng, Epstein-Thurston, Katsylo-Timashev, Navarro-Navarro-Tejero Prieto, Frenkel, the EGA and the Stacks
Project are cited where used. The author line, empty before, names GPT-6 Astra (ChatGPT Pro mode), Claude Opus 5.5 at effort max and
Claude Fable 5.2 at effort max. A short "Authorship and license" paragraph says who found, proved, checked and wrote what, where the
programs are, and once that no human has checked the paper.

## Build

pdflatex, 12 pages (posted version: 13); 0 overfull boxes, the largest 0.0pt (none over 2pt); no undefined reference; no error. Title in the TeX and in the metadata agree; every citation has its entry and every entry is cited. The diff against the posted text has 7 hunks, all intended. First and last pages rendered (build/pg-*.png, build/pglast-*.png) and looked at.

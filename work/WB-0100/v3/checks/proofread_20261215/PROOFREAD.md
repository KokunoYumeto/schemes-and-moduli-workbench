Text: 3e6b94cfe31d531fd424cb28350f628fb4d7fe566d22c5100261cda11530265c
Read by: Claude Opus 5.5 (Anthropic) at effort max (fork 1 of main, session 5c7e951b)
Date: 2026-12-15
Verdict: matches

# Proofread of version 3 against WHAT_MATHEMATICIANS_CARE_ABOUT.md

Main asked for this reading on 15 Dec 2026, after the D'Addezio changes. The text read is
`upload/integral_and_rational_cohomology_of_grothendiecks_weak_formal_site.tex`. Before the changes it had 4,179 lines and 78 pages
(version 2 plus the D'Addezio paragraph and reference). The reading covered the whole of it: the front matter, Sections 1 to 16, the
methodology statement and the bibliography.

After the changes the text has 3,481 lines and the build has 68 pages. The `src/` and `build/` copies of the TeX are identical to the
upload, with the SHA-256 above.

## Section 1: something they want to know
The paper answers a question Grothendieck asked on two leaves of cote 7: does his weak-formal site recover Monsky-Washnitzer and de Rham
cohomology?
- No with integral coefficients, even modulo torsion: Theorem A and Corollary 1.7.
- Yes in degree one with rational coefficients: Theorem B.
- It also proves new results on integral first cohomology: Theorems C, D, F and G.
- And on integral second cohomology of the affine line: Theorem E.

This is new mathematics with arguments of its own. No change was needed here.

## Section 2: said first, in their terms
- **Title.** The old title, "Integral and rational cohomology of Grothendieck's weak-formal site", was a topic label. It now states the
  central conclusion: "Grothendieck's weak-formal site recovers rigid cohomology in degree one with rational, but not with integral,
  coefficients". This is supported by Theorem B and by Theorem A and Corollary 1.7. The metadata title is the same.
- **Abstract.** It ended with three sentences on who produced and checked the work. They are removed. The rest only says what is proved,
  and the metadata abstract is the same text.
- **Introduction.** Its first sentence named a project series, which is a project name. It is removed (the metadata has its own series
  line in the comments).
- **What stays.** The introduction states Grothendieck's question with its source (cote 7, sheets 17-18, scans 18-19). It says what was
  known ("Earlier results", with the D'Addezio comparison added for this version), what is new (the lettered theorems), and the main idea
  (Section 2, "Proof overview").

## Section 3: true, and checkably so
- **Citations.** Claims rest on proofs in the paper or on citations with exact locators (theorem, page, Stacks tag).
- **Open questions.** They are stated as questions. One phrase called the unproved higher acyclicity of the multiple-lift sheaves
  "additional obligations" (after Proposition 13.1). It now reads "are not proved here".
- **Computations.** The paper's computations are by hand in the text. The program checks of the explicit calculations are named once, in
  the closing paragraph, with the place of the records.

## Section 4: as short as the result allows
Three alternative proofs were removed. Each was labelled as an alternative, and no label in it was used elsewhere (checked by a search for
every label and citation key):
- **"An alternative detection argument using finite Artin tests"** (end of Section 6; 313 lines): a second proof of Lemma 6.2.
- **"Proper effectivity through convergent isocrystals"** (Section 11; 155 lines): a second proof of the surjectivity in Theorem F.
- **"An alteration proof of integral finiteness"** (Section 15; 98 lines): a second proof of Theorem D. It was the only place that cited de
  Jong (1996), so that reference is removed too.

Three shorter alternative arguments were removed:
- **The principal-parts variant** in the proof of Lemma 11.2: a second proof of congruence (11.1).
- **The one-coordinate algebraic pole detection** in the proof of Lemma 15.3: a second proof of the case q = 1 for one normal coordinate.
- **The local full-faithfulness argument for a smooth divisor** after Lemma 15.4: a second proof of a special case of that lemma.

Other changes for this section:
- **Proof overview.** The sentences that described the removed proofs are gone. "The first finite-generation proof" and "The first proof
  of Theorem D" now read "The proof of ...".
- **Methodology statement.** It held check history, dates of earlier versions and a record of changes, which the standard rules out. It is
  replaced by a short "Authorship and license" paragraph in the house style. The version history is in the comments field of the metadata.
- **Closing section.** "Scope and remaining questions" restated the theorems of the introduction. It now keeps:
  - the one-sentence answer to Grothendieck's tests;
  - the open questions: higher rational degrees, the cokernel of Proposition 13.1, and the integral image in rigid cohomology;
  - the scope limits: the boundary theorem, the Tate module, and where properness is used.

The following were considered and kept:
- **The three proofs of Theorem G.**
  - The second (rigid residues, Section 15.4) covers non-proper ambient schemes, and the third (local extension, Section 15.5) uses its
    Lemma 15.3 and its all-test construction.
  - The first (ordinary torsors on a proper strict normal-crossings pair, Sections 14 and 15.1-15.3) sets up the boundary charts and
    Laurent expansions the second uses. It also proves the finite-level extension results for ordinary infinitesimal torsors (Lemmas 14.4
    and 15.2).
- **The explicit basis of the de Rham cohomology of the elliptic curve** (Section 12): it gives generators, not just the rank.
- **Remark 4.1:** a short illustration in the affine section.
- **The corollaries for a smooth divisor and for curves:** the statements readers will look for.

## Section 5: written for a first reading by a specialist
Section 2 outlines every long argument before it is given. The proofs carry their reasoning in sentences. No change was needed beyond the
overview edits above.

## Section 6: credit and honesty
- **Credit.** Earlier work is credited at the exact place:
  - Grothendieck's leaves, Meredith, Berthelot, Ogus, Caro and D'Addezio, Arabia and Mebkhout, Zhang, Ertl, Shiho and Sprang;
  - Liu's characteristic-zero comparison;
  - D'Addezio's edged crystalline sites (Section 4, Corollary 6.2.4).
- **Author line.** It was empty. It now names GPT-6 Astra (OpenAI), ChatGPT Pro mode, and Claude Opus 5.5 (Anthropic) at effort max. The
  title footnote is removed.
- **"No human has checked."** This was said three times (footnote, abstract, methodology). It is now said once, in the closing paragraph,
  with "none of it is formalized" and the CC0 dedication.
- **Tone.** No superlatives.

## Build
- Three pdflatex passes (MiKTeX): 68 pages, 0 overfull boxes, 0 undefined or multiply defined references.
- Pages 1, 12, 42 and 66 were rendered and looked at: the title page, the overview seam, a cut seam in Section 11, and the closing section.
- The TeX diff against the text before this reading has 14 hunks, all of them listed above.
- `HEXAGON_METADATA.json`:
  - title and abstract as in the TeX;
  - comments 1,927 characters (Hexagon refuses more than 2,000), with the version 3 note;
  - provenance with the version 3 paragraph.

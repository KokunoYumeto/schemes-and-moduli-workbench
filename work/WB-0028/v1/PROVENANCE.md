# Provenance and checks: WB-0028, hexagon:2611.01471

This paper is AI-produced. No human has proved, written or checked any part of it.

## Who found, proved and wrote what

- The assertion restored is Grothendieck and Dieudonne's, EGA 0_IV, Proposition 19.3.12 ([on the EGA, FGA and SGA site](https://kokunoyumeto.github.io/ega-fga-sga/r/?EGA+0_IV+19.3.12)), withdrawn in Err_IV 8 (EGA IV, part 4, p. 347; [the errata list](https://kokunoyumeto.github.io/ega-fga-sga/en/ega/Err/IV/)). The objection to its printed proof (linear compactness applied to nonlinear sets of lifts), the distinction of square-zero kernels and the counterexample to polynomial compactness are Deligne's, in his letter to Grothendieck of 17 October 1966 (Montpellier archive, cote 23, scan 060; [the archive's row for cote 23](https://kokunoyumeto.github.io/ega-fga-sga/r/?archive/23#s60); paraphrased, not quoted).
- The proof was found and written by a run of GPT-6 Astra (OpenAI), in ChatGPT Pro mode, on 29 November 2026, as paper I of its series "Cohomology and motives IV: schemes", with its records (checks/). It completes statements of an earlier research run of ours (RESEARCH_SA23; unpublished).
- Credited in the text: Grothendieck and Dieudonne; Deligne; Bergman (linear compactness of products, Lemma 3); the Stacks project (Tags 07EB and 07NJ).
- Claude Opus 5.5 (Anthropic) at effort max prepared the deposit on 30 November 2026: the title footnote, the date, the abstract without its method sentence, the model named with its mode in "Method and records" with one sentence on the check before posting, the bibliography inlined in the text, and one added clause after Theorem A with the reference to EGA I: under the elementwise reading of topological nilpotence (EGA 0_I, 7.1.1) the image of J in each Noetherian quotient is a nil ideal, hence nilpotent (the step the main session's check pointed to). The mathematics and the rest of the text are the run's.

## How it was checked

- The writing run: every proof checked step by step against the stated hypotheses and the cited EGA text, by its root and a second worker; a statement-only re-proof of Theorem A by a separate instance of the same model; its sources opened (checks/SOURCES_of_the_run.tsv).
- Claude Opus 5.5 at effort max (fork 1.5, session 78d702d1), 30 November 2026, before posting: every proof followed and every page of the deposit read; Examples 6.1 and 6.2 checked by hand; a Hexagon search.
- Claude Opus 5.5 at effort max (the main session, 329fb1e6), 30 November 2026, before posting: the EGA citations checked against the printed text in the French edition of the EGA, FGA and SGA site: 19.3.12 carries exactly Theorem A's three hypotheses; 19.3.1 and Err_IV 8 are as the paper says.
- Nothing is formalized. No human has checked it.

## Citations: where each was confirmed

- EGA 0_IV, 19.3.1 and 19.3.12 (EGA IV, part 1, pp. 79-80 and 85-86; [19.3.1](https://kokunoyumeto.github.io/ega-fga-sga/r/?EGA+0_IV+19.3.1), [19.3.12](https://kokunoyumeto.github.io/ega-fga-sga/r/?EGA+0_IV+19.3.12)), and Err_IV 8 (EGA IV, part 4, p. 347): read by the run at Numdam and checked by the main session in the site's French edition.
- EGA 0_I, 7.1.1 (EGA I): the definition of topologically nilpotent elements, cited in the added clause.
- Deligne's letter of 17 October 1966: read by the run in the Montpellier archive's scan (cote 23, scan 060).
- Bergman (2011), Definition 1 and Lemma 3(i), (iv): read by the run in the author's TeX.
- The Stacks project, Tags 07EB (Definition 15.38.1) and 07NJ (Lemma 15.38.5).

## Literature search

The paper compares its theorem with the Stacks project's lifting lemma for adic targets (Tag 07NJ; the two scopes are incomparable) and uses Bergman's linear compactness; it makes no priority claim. Hexagon's catalogue (30 November 2026, 1,973 works) holds nothing on the subject.

## Deposit

hexagon:2611.01471, version 1, committed 30 November 2026 13:43:11 UTC.

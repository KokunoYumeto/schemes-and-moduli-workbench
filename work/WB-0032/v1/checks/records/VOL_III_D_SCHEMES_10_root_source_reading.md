# Paper X: actual root source readings and scope decisions

Date: 29 November 2026. Actor: GPT-6 Astra (OpenAI), ChatGPT Pro mode;
effort not exposed by the runtime. These are source and argument readings,
not a final manuscript gate, a formal verification or a human check.

## Whole cluster and archive

The root read all442 lines of RESEARCH_SA23/sections/algebra_C.tex, including
C1–C10, before drafting Paper X. The transcription-of-record passages in
cote23 scans053–054 and063–065 were read in full. The original Montpellier
cote23 PDF, downloaded and hashed for Paper IX, was inspected at scans053,
054 and064 on this reading; scans063 and065 were actually viewed in Paper IX.
The failed/truncated tool output preceding these separate image calls does
not count as an image inspection.

The postscript on053–054 is unsigned and undated. The first-person seminar
and EGA editorial references are evidence for an inference of Grothendieck
authorship, but do not establish an explicit signature or date. The nearby
cover dates Deligne letters; it does not date this postscript. The paper will
identify it as the undated postscript in Grothendieck's archive and will not
call it Deligne's dated postscript. The original scan visibly has no positive
inequality sign before0. Interpreting its intended condition as vanishing of
positive Koszul homology is a mathematical correction, supported by EGA and
SGA6; it is not a confident transcription of an invisible mark.

The root read EGA0IV15.1.19, its entire proof and following examples, in
latex_sources/EGA_FR/source/ega4/ega0-15-fr.tex, lines614–665. It concerns
ordinary regularity and separation of successive quotients. The separated
Koszul counterexample refutes a blanket substitution, not that proposition.
The root separately read all of EGAIV19.1.8 in the attached aligned English
translation (ega4-19.tex192–198). It explicitly uses positive-degree homology
and points to Grothendieck's1966 seminar. Original French verification is
being preserved by the source auditor.

The root read SGA6, ExposeVII,1.1–1.7 in the attached French TeX through the
complete proof of1.7(iii), main.tex10504–10680, printed pages416–424. Credit
the expose to Pierre Berthelot. The source auditor also checked the original
printed Tor-base typo on p423 against the PDF. The root has not counted that
original page as personally viewed in this record.

## Exact prior results

The root viewed Quillen's original institutional notes at pages8.1–8.2,
Definition8.4, and pages8.5–8.7, full Proposition8.13 and proof. Cache images
Quillen8-51/52/55/56/57.png correspond to the MIT PDF. The Noetherian
projective-conormal/Sym/exterior-Tor/local-regular criterion is an exact
known theorem. Quillen even gives the degree-two surjectivity criterion.
His Definition8.4 distinguishes flat from projective conormal and uses
different quasi-regular terminology from EGA. No purported new Tate proof
will replace the exact citation in the manuscript.

The root read Asgharzadeh–Tousi arXiv0809.1228 original TeX definitions of
Koszul and Ext grade at lines307–366 and the full Proposition2.3 and proof,
with its immediately following sharpness examples, at lines461–535. Its
part(iii) gives equality of those grades for every finitely generated ideal
and arbitrary module, without a Noetherian assumption, and credits
Strooker Proposition6.1.6. The a/b variable slip in the printed assertion
does not change its meaning in context. The short self-duality application
to the requested Ext vanishing criterion is enough for Paper X.

The root read the full Stacks062I statement and proof, and09CC statement
and proof. Both module quasi-regularity and the Noetherian local equivalence
are known. Two narrowly scoped proof-text errors in062I were independently
confirmed in the official current text and recorded in STACKS_ERRATA.tsv;
the theorem is unaffected and no attached source was edited.

## Recent neighbouring preprint: qualified use only

The root opened Desiree Martin's2026 original TeX, arXiv2608.09010v1,
sections1–4 through the whole Theorem4.1 proof and Corollary4.2 (lines94–402).
The download receipt records original URL, size and SHA256. Its subject is
splitting of the conormal exterior map, a neighbouring question. Its claimed
main result is not used as a dependency here.

A specific proof defect occurs in the multi-special-cycle proposition
labelled `prop6 ext`: the proposed inverse uses only first contraction
terms. In A=Lambda_Q(s1,s2), with zero differential and the two standard
degree-minus-one contractions, let a=s1s2. The displayed expression
a+(-1)^|a| sum_i theta_i(a)s_i equals -s1s2 and is not in the common kernel.
The calculation uses theta1(a)=s2, theta2(a)=-s1, and s2s1=-s1s2. Higher
cross-terms are missing. This refutes that proof step, not by itself the
preprint's theorem. No priority claim, theorem refutation, or external
erratum submission follows. Any literature mention will explicitly remain
contextual; the paper's mathematics does not rely on it.

## Routing and publication boundary

Paper IX was fully integrated before the cumulative dossier overlay03.
That overlay applied292 newly read hyp-family routes, brought cumulative
routes to1494, and preserved52 rows with publication/check data. It created
zero proof events, zero mathematical same links and zero promoted historical
checks. Inventory row count remains7608. Paper X has no completed draft at
the time of this source record. Its independent statement-only worker has
not been exposed to source proofs or literature findings.


## Further complete permanence readings

The root subsequently opened the complete pinned statements and proofs of
066A,062H,068N,063N,067Q,068Z and0690, and the complete00LH example. The
adjacent ordinary-permutation lemma and proof were also read. The scope of
062H alone is flat ascent; faithful descent of fixed-module Koszul vanishing
uses the displayed complex identity and faithful-flat detection, while068N
is the exact ideal-level descent result. The root read the full source
auditor's PaperX source/proof audit and all its sixteen recorded events.

A third scoped Stacks text error was found in068Z: proof(1) invokes i where
it needs the stated finite-presentation hypothesis on j. The original pinned
text and the full current official page agree. STACKS_ERRATA.tsv now has11
rows. This does not change any theorem statement. The main source record's
earlier count10 describes its earlier increment.

The arXiv abstract page of0809.1228 was independently opened by root and
confirms authors Mohsen Asgharzadeh and Massoud Tousi, v2 dated22October2008.
The original machine source supports the exact mathematical citation;
journal publication metadata are being checked separately by the auditor.

## Complete convergence and contemporary field descent

Root opened the full original statement and proof of Weibel's Complete
Convergence Theorem5.5.10, printed pp139–140, in Chapter5 of An Introduction
to Homological Algebra (Cambridge University Press,1994, Cambridge Studies
in Advanced Mathematics38). The theorem and proof were first read through
the web text, then both original page images were actually viewed separately.
The earlier two-image tool result was truncated and is not counted as a
successful visual reading. Definitions5.2.9–5.2.11 and5.4.2–5.4.4 were also
read, including regularity, convergence, exhaustive/complete filtrations.
The Cambridge publisher's book record independently matched author,1994,
series38 and DOI10.1017/CBO9781139644136. The chapter DOI is
10.1017/CBO9781139644136.006; original MIT-hosted chapter URL and SHA256
are in VOL_III_D_SCHEMES_10_Weibel_download.json.

Exact application: for C=K(f)⊗M put G_pC=F_{−p}C when p≤0 and C when
p≥0. Finite direct sums preserve the given completeness. E1 is zero in
positive and negative total degrees and for p>0. Every subsequent
differential lowers total degree, so all differentials vanish: the sequence
is regular and bounded above. The known theorem supplies an exhaustive,
separated homology filtration. For positive homological degree all its
successive quotients vanish, forcing homology to vanish. This uses no
finiteness of M and no adic assumption. The same-model source auditor and
identity auditor separately checked this specialization.

The mathematically valid earlier successive-correction proof was replaced
by this short application to respect the instruction against reproving
known exact results. Abstract, main-statement explanation, credit table,
proof overview, proof, final scope and bibliography now credit the classical
complete convergence input consistently. The unchanged statement-only
reconstruction remains a separate audit record, not a published priority
claim or a substitute for this citation.

The complete original TeX of the OpenAI mathematics repository's section
“Arbitrary regular-sequence length and characteristic-zero fields” was read
on the web and again from the downloaded source. Its main TeX front matter
was opened in full and matched the title The Artinian Lex-Plus-Powers Betti
Theorem, author OpenAI and date23September2026. The read section uses
faithfully flat descent of an ordinary homogeneous regular sequence over a
finitely generated coefficient field and Koszul flat base change for graded
Tor. The manuscript cites only that contemporary methodological connection.
The other sections and principal theorem were not checked, are not endorsed
by this reading, and are not mathematical dependencies. Both original-file
URLs, byte sizes and SHA256 values are in the own download receipts.

## Additional source index slip and completed publication gate

The Weibel source auditor noticed a harmless index slip in the original
proof on printed p140: its displayed differential target has q+1−r,
where Definition5.2.1 on p122 requires q+r−1. Root actually viewed the
original p140 and opened the defining convention, which explicitly says
that total degree falls by one. The paper uses that correct invariant
description. The theorem statement and complete-convergence application
are unaffected. This is a source observation, not a Stacks erratum.

The full same-model statement-only reconstruction and its supplement were
read completely by root. Both whole-paper readings and final targeted
confirmation were read. All ten final pages were actually viewed, PDF
SHA256340809ae8195c42a9fc5274c702c4ad4ec37c0c5e79fdd1a86f9da4a309215b3. Every mathematical statement has a complete checked proof
or an exact opened known citation. The publication gate is passed at
source SHA2567a1f841f3478c62eeb347ca397e4fc2c1406aa4553777c17745eaa04b693618c. Central integration may now proceed.

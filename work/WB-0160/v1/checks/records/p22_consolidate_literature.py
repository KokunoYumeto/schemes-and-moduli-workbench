"""Append paper22 evidence, preserving every earlier global byte.

This program is intentionally not idempotent: a second invocation rejects the
already-present paper22 keys. It neither edits manuscripts nor opens frozen
independent reconstructions. Bibliography notes distinguish exact scopes read.
"""
from collections import Counter
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import csv
import io
import json
import re

BASE = Path(__file__).resolve().parents[2]
ROOT = BASE / "audit_work"
BIB = "AUDIT_WAITING_PAPERS_20261206_references.bib"
PAPER = "22_picard_covers"
DATE = "2026-12-07"
RECORD = "records/p22_literature_consolidation.json"
SOURCES = []


def add(key, local, kind, author, title, year, url, note, fields=None,
        role="manuscript-used", verification="verified at stated locator/scope; no whole-work audit",
        same_work=None, readers=None):
    SOURCES.append(dict(key=key, local=local, kind=kind, author=author, title=title,
                        year=year, url=url, note=note, fields=fields or {}, role=role,
                        verification=verification, normalized_work=same_work or key,
                        readers=readers or ["source worker"]))


add("picard-crainic2004", "Crainic", "misc", "Crainic, Marius",
    "On the perturbation lemma, and deformations", "2004",
    "https://arxiv.org/pdf/math/0403266v1",
    "Primary arXiv v1, Sections 2.1--2.4 and 3.2, pp. 1--4, including complete nearest proofs; Section 3.1 also read. Root and nonediting referee checked the terminating homological-perturbation input. Printed intermediate identities contain the ordered-factor/sign slips documented in records/p22_referee_source_receipt.json and the associated exact controls; the applicable perturbation statement survives with corrected computations. The target supplies its own finite-series and polynomial-degree argument. No claim to audit the rest of the paper.",
    {"eprint": "math/0403266", "archivePrefix": "arXiv", "version": "v1"}, readers=["root", "nonediting referee"])

add("picard-dejong-katz-curves", "deJongKatz", "misc", "de Jong, A. Johan and Katz, Nicholas M.",
    "Counting the number of curves over a finite field", "n.d.",
    "https://www.math.columbia.edu/~dejong/papers/curves.dvi",
    "Unpublished manuscript; the author's listing dates it approximately 1998--2000. Section 4.1, entire Proposition 4.2 proof pp. 4--6, and Section 4.3/Lemmas 4.4--4.5 with their proofs pp. 6--7 read in a local conversion of the primary DVI. Prior characteristic-zero lifting-and-counting strategy and stated fixed-discriminant/complete-wild-factor proposition are credited. Root and referee found Lemma 4.4's finite-flat discriminant assertion and Lemma 4.5's arbitrary prescribed-discriminant lifting false in residue characteristic 2 and tame degree 3. Thus Proposition 4.2's written general proof is not certified. The target instead fixes complete local algebras and proves compatible lifting; no disproof of the global Proposition 4.2 conclusion is claimed.",
    {"howpublished": "Unpublished manuscript, circa 1998--2000"},
    verification="verified statement/strategy and source defect; general written proof not verified",
    readers=["root", "nonediting referee"])

add("picard-sga1", "SGA1", "book", "Grothendieck, Alexander and others",
    r"Rev\^etements \'etales et groupe fondamental ({SGA} 1)", "2003",
    "https://arxiv.org/pdf/math/0206203v2",
    "Corrected reissue of the 1971 Lecture Notes in Mathematics 224 volume; same normalized work as SGAOneSurface, with paper22 locators. Expose III Sections 4.1--4.2 p. 58, 6.1--6.10 and 7.1--7.4 pp. 64--70, including the complete nearest smooth-curve lifting proof; Expose XIII Corollary 2.12 and full characteristic-zero proof pp. 290--292, with Section 2.11 context. These support the smooth proper lift and characteristic-zero fundamental-group presentation. No entire-volume proof audit.",
    {"series": r"Documents Math\'ematiques", "volume": "3", "publisher": r"Soci\'et\'e Math\'ematique de France", "origdate": "1971", "related": "SGAOneSurface", "relatedtype": "same-work"},
    same_work="SGAOneSurface", readers=["root", "nonediting referee"])

add("picard-luo2026", "Luo", "misc", "Luo, Yufan",
    "On the finiteness of geometric representations for varieties over finite fields", "2026",
    "https://arxiv.org/pdf/2606.31341v2",
    "Version 2, 7 July 2026; still latest listed at the bounded 7 December UTC check. The exact curve result is Theorem 1.3, not the incoming Theorem 1.2: item 1.2 is a remark. Theorem 1.3 concerns odd coefficient characteristic different from the finite ground-field characteristic, semisimple geometric representations over a discrete algebraic closure, and bounded ramification. Theorem 1.3 and its complete Section 2 proof pp. 4--5 were read, including Theorem 2.1 and Lemma 2.2; its imported global-function-field finiteness theorem was not re-proved. It is context, not a proof premise for the target defining-characteristic quadratic-rank count over an algebraically closed base.",
    {"eprint": "2606.31341", "archivePrefix": "arXiv", "version": "v2", "date": "2026-07-07"},
    readers=["source worker", "root"])

add("picard-milne-lec2013", "Milne", "misc", "Milne, James S.",
    r"Lectures on \'etale cohomology", "2013",
    "https://www.jmilne.org/math/CourseNotes/LEC.pdf",
    "Version 2.21. Root read Theorem 14.9 and Remark 14.10 with the nearest Cartan--Leray/cover-tower argument. They support descent through a finite cover and the low-degree injection from continuous group cohomology to etale cohomology while retaining the finite module action. The target separately proves the relevant H2 vanishing and the central/projective lifting application. No full-notes audit. This is a different work from the already recorded Arithmetic Duality Theorems and Class Field Theory.",
    {"version": "2.21"}, readers=["root"])

add("picard-mondal2021", "Mondal", "book", "Mondal, Pinaki",
    "How many zeroes? Counting solutions of systems of polynomials via toric geometry at infinity", "2021",
    "https://arxiv.org/pdf/1806.05346v5",
    "Published book metadata: Springer, 2021; exact numbered locators refer to arXiv v5, 5 November 2021. Root read Proposition VIII.1, Theorem VIII.2 and complete nearest proof including Claim VIII.2.1, pp. 143--144, and Corollary VIII.3 with its whole proof p. 144. The cited input is ordinary isolated-intersection Bezout; the target's separate slicing argument counts components in every dimension. Bernstein/mixed-volume/intersection-multiplicity inputs remain standard upstream inputs; no full-book audit.",
    {"publisher": "Springer", "doi": "10.1007/978-3-030-75174-6", "eprint": "1806.05346", "archivePrefix": "arXiv", "version": "v5"}, readers=["root"])

add("picard-stacks", "Stacks", "misc", "{The Stacks Project Authors}",
    "The {Stacks Project}", "2026", "https://stacks.math.columbia.edu/",
    "Paper22 locator record for the already normalized Stacks work. Exact primary tags opened by root: 0BW0, 0BWB, 08K6, 0BQB, 02HT, 02HM, 00UR, 03RQ, 03RR, 0DZQ, 0DZT, 0BP2, 0BNI and 09ZT; retrieval hashes in records/p22_root_source_fetches.json. Confirmed complete nearest reads include 02HT and 0BNI Theorem 15.92.16/Lemmas 15.92.18--19. In a second differential-module display of 02HT, the printed summation bound m should be n; the theorem is unaffected. Additional audit-only completion-bridge tags 09EJ/0EXQ were read by root and referee; missing completion hats are documented, and Katz Section 1.4.8 supplies the manuscript bridge. Specific theorem/proof scope is recorded; no whole-Stacks verification is claimed.",
    {"urldate": DATE, "related": "stacks", "relatedtype": "same-work"},
    same_work="stacks", readers=["root", "nonediting referee for 09EJ/0EXQ"])

add("picard-katz1986", "Katz", "article", "Katz, Nicholas M.",
    "Local-to-global extensions of representations of fundamental groups", "1986",
    "https://aif.centre-mersenne.org/item/10.5802/aif.1069.pdf",
    "Theorem 2.1.4, printed p. 93, is explicitly attributed to Harbater; its entire nearest proof in Sections 2.2--2.4, pp. 94--98, was read, with setup pp. 92--93. For a finite p-group G and specified actual local homomorphisms it gives exactly |G|^gamma global maps. The audit derives the passage to local conjugacy classes and a fixed Sylow subgroup, giving a prior p-group-image GL bound q^(s*r^2+gamma*r*(r-1)/2) without a different bound. Section 1.4.8, p. 82, supplies the henselian/completed local-field bridge. Correct credit is Harbater, as stated and reproved by Katz. The unrestricted finite-image and semilinear target is not wholly implied by this special case. Original Harbater proof was not read.",
    {"journal": "Annales de l'Institut Fourier", "volume": "36", "number": "4", "pages": "69--106", "doi": "10.5802/aif.1069"},
    readers=["source worker", "root", "nonediting referee"])

add("picard-pappas-rapoport2009", "PappasRapoport", "article", "Pappas, G. and Rapoport, M.",
    r"{$\Phi$}-modules and coefficient spaces", "2009", "https://arxiv.org/pdf/0811.1170v1",
    "ArXiv v1, 7 November 2008, remains the latest listed version; the served PDF has internal date 1 November 2018, without an inferred explanation. Read Section 2 setup, Proposition 2.2 and Lemma 2.3 with complete proofs pp. 8--9, Theorem 2.1 and quotient-stack construction pp. 9--11. Prior congruence-Frobenius contraction and finite-level quotient method works for arbitrary commutative Zp-algebras, including nonreduced bases; hence nonreduced bases alone are not new. It uses phi(u)=u^p and identity on the coefficient-ring factor. Target absolute coefficient Frobenius, cyclic integral comparison, fixed jets and uniform degree count require their stated arguments. A printed intermediate inverse-orientation slip is rejected by an exact scalar control; Proposition 2.2 itself is not refuted.",
    {"journal": "Moscow Mathematical Journal", "volume": "9", "number": "3", "pages": "625--663", "doi": "10.17323/1609-4514-2009-9-3-625-663", "eprint": "0811.1170", "archivePrefix": "arXiv", "version": "v1"},
    readers=["source worker", "root", "nonediting referee"])

add("picard-saidi2004", "Saidi", "article", r"Sa\"idi, Mohamed",
    "Wild ramification and a vanishing cycles formula", "2004",
    "https://empslocal.ex.ac.uk/people/staff/ms220/Site/Publications_files/algebra.pdf",
    "Root and source worker opened the primary author-hosted journal PDF. Section 1 setup and formal patching statement pp. 110--111, Proposition 1.6 and its whole nearest proof pp. 111--112 were read. It gives local-to-global lifting of a generically separable finite cover with prescribed local lifts, by etale lifting, patching and formal GAGA. This is method credit for the compatible cover-lifting route and a source used by the separately assigned cover reconstruction, as reported by root; this source worker did not read that reconstruction. The target separately establishes its complete-algebra/common-discriminant counting argument. The external formal-patching theorem behind Proposition 1.2 was not independently re-proved here.",
    {"journal": "Journal of Algebra", "volume": "273", "number": "1", "pages": "108--128", "doi": "10.1016/S0021-8693(03)00288-6"},
    readers=["root", "source worker"])

add("picard-hjelle2025", None, "misc", "Hjelle, Eivind Otto",
    "The moduli stack of Breuil--Kisin modules with descent data for reductive groups", "2025",
    "https://arxiv.org/pdf/2506.11910v1",
    "Audit-only method neighbor, not manuscript-cited. Version 1, 13 June 2025, remains the latest listed arXiv version; a reformatted/lightly edited August 2024 Northwestern thesis. Section 5.3 Lemmas 5.10--5.12 and Remark 5.13, pp. 71--72, with complete nearest proofs were read by source worker and root. Lemma 5.12 explicitly compares its Frobenius-contraction method with Pappas--Rapoport Proposition 2.2 and led the source search to that older primary proof. Its reductive Breuil--Kisin descent setting is a method predecessor, not the target global representation count. The entire thesis and its group-scheme inputs were not audited.",
    {"eprint": "2506.11910", "archivePrefix": "arXiv", "version": "v1", "date": "2025-06-13"},
    role="audit-only", readers=["source worker", "root"])

add("picard-viehmann-wedhorn2025", None, "misc", "Viehmann, Eva and Wedhorn, Torsten",
    "Moduli of truncated shtukas and displays", "2025", "https://arxiv.org/html/2506.01740v1",
    "Audit-only finite-cutoff neighbor, not manuscript-cited; appendix by Christopher Lang. Version 1, 2 June 2025, remains the latest listed arXiv version. Read Introduction (0.0.1), Theorem 6.31, Corollary 6.32 and complete nearest proof, including Corollary 6.34 and Lemma 6.35. Here coefficient Frobenius fixes the parameter z; the stated cutoff controls isomorphism classes over algebraically closed fields. This is not the target arbitrary-base specified-jet extension statement. The printed identity immediately before (6.4.1) has an incorrect second factor; independently checked exact scalar control and repaired identity are in records/p22_viehmann_wedhorn_control.json. The coset argument survives the correction; no counterexample to the theorem is claimed. External inputs in Theorem 6.33 and the display counterpart 7.14 were not audited.",
    {"eprint": "2506.01740", "archivePrefix": "arXiv", "version": "v1", "date": "2025-06-02"},
    role="audit-only", readers=["source worker", "root"])

add("picard-hiranouchi2017", None, "article", "Hiranouchi, Toshiro",
    "A Hermite--Minkowski type theorem of varieties over finite fields", "2017",
    "https://arxiv.org/pdf/1512.02348v3",
    "Audit-only finite-ground-field neighbor, not manuscript-cited. Read Theorem 3.4 and its whole proof, pp. 18--22 of arXiv v3 (9 December 2016), including reductions to the smooth case and the regular-characteristic-zero-representation use of Deligne finiteness. It gives smallness/finiteness for bounded-ramification covers over a finite field, not the target defining-characteristic quantitative count over an algebraically closed ground field. Definition 3.5 and Corollary 3.6 statement were also read; the corollary proof was not audited. Deligne's upstream proof was not re-proved.",
    {"journal": "Journal of Number Theory", "volume": "176", "pages": "473--499", "eprint": "1512.02348", "archivePrefix": "arXiv", "version": "v3"},
    role="audit-only")

add("picard-esnault-kerz2012", None, "article", "Esnault, Hélène and Kerz, Moritz",
    "A finiteness theorem for Galois representations of function fields over finite fields (after Deligne)", "2012",
    "https://page.mi.fu-berlin.de/esnault/preprints/helene/109-final.pdf",
    "Audit-only cross-characteristic l-adic neighbor, not manuscript-cited. Read Theorems 2.1 and 2.4 with surrounding overview pp. 5--7, and Section 9 opening pp. 30--31 in the author PDF internally dated 13 September 2012. Its finite-field irreducible-sheaf finiteness is up to twist; the fixed-local-monodromy geometric discussion includes Frobenius-fixed classes. No full finiteness proof or upstream Langlands proof audit, and no search for the current status of all conjectures in Section 9. The correct arXiv identifier is 1208.0128; the current record lists v3, but equality of this author PDF to arXiv v3 was not assumed or checked.",
    {"journal": "Acta Mathematica Vietnamica", "volume": "37", "number": "4", "pages": "531--562", "eprint": "1208.0128", "archivePrefix": "arXiv"},
    role="audit-only", verification="verified metadata, exact statements and comparison scope; main proof not audited")

add("picard-litt2018", None, "misc", "Litt, Daniel",
    "Arithmetic representations of fundamental groups {II}: Finiteness", "2018",
    "https://arxiv.org/pdf/1809.03524v1",
    "Audit-only arithmetic cross-characteristic l-adic neighbor, not manuscript-cited. Pinned to the primary arXiv v1 posted 10 September 2018. Read Definition 1.1.1, Theorem 1.1.3, Corollary 1.1.5 and Remarks 1.1.4--1.1.9, pp. 2--3: arithmetic semisimple representations with residual trace/congruence conditions, and finite coefficient-field consequences under the stated characteristic-zero or tame hypotheses. Its wild-character examples delimit scope. Main proofs and later publication/revision history were not audited; no quantitative defining-characteristic claim is inferred.",
    {"eprint": "1809.03524", "archivePrefix": "arXiv", "version": "v1", "date": "2018-09-10"},
    role="audit-only", verification="verified exact introductory statements and comparison scope; main proofs not audited")

add("picard-harbater1980", None, "article", "Harbater, David",
    "Moduli of p-covers of curves", "1980",
    "https://doi.org/10.1080/00927878008822511",
    "Audit-only original-priority reference, not directly manuscript-cited. Author/journal metadata and Katz's original reference were identified; Communications in Algebra 8(12), 1095--1122. Katz Theorem 2.1.4 explicitly credits Harbater and cites the original Section 2.7. The original paper's statement and proof were not read in this run and are unverified as direct proof support. Mathematical reliance is on the exact Katz statement and complete reproved argument actually read, not on this metadata-only entry.",
    {"journal": "Communications in Algebra", "volume": "8", "number": "12", "pages": "1095--1122", "doi": "10.1080/00927878008822511"},
    role="audit-only", verification="verified metadata/attribution only; original statement and proof unverified")


LITERATURE_TEXT = r"""

## 7 December 2026 UTC — paper22, 22_picard_covers

This append records all seven incoming cited works, the three newly cited works of Katz, Pappas–Rapoport and Saïdi, and six audit-only neighboring works. The current working manuscript uses ten keys; Hjelle and Viehmann–Wedhorn remain audit-only. These roles describe the captured working draft, not a release approval. The source worker read the complete incoming paper and extracted every formal item, proof, display and citation before doing the literature search. It did not receive or read the isolated fresh representation reconstruction or the separate cover reconstruction. Root/referee source reads are identified as such rather than attributed to this worker. Exact locators, source hashes and bounded queries are in records/p22_source_inventory.json, p22_novelty_search.md, p22_novelty_primary_locators.tsv and the source receipts.

### Prior results and method credits

**Harbater–Katz already gives a substantial p-group case.** Katz (1986), Theorem 2.1.4, printed p. 93, explicitly attributes the theorem to Harbater; §§2.2–2.4, pp. 94–98, reprove it and were read completely. For fixed actual local homomorphisms to a finite p-group G, the number of global maps is |G|^γ, where γ is the p-rank of the smooth completion. The audit separately handles local conjugacy classes, ambient GL-conjugacy versus G-conjugacy, and passage to one fixed Sylow subgroup. This yields the prior bound q^{s r²+γr(r−1)/2} for representations with p-group image, with no different bound. No extra factor counting all subgroup embeddings is needed. The target's unrestricted finite images, projective lifts and semilinear field characters require further arguments. The exact derivation is records/p22_known_p_group_case.md. Harbater (1980), *Moduli of p-covers of curves*, was identified from Katz's attribution and primary bibliographic metadata; its original §2.7 proof was not read. Credit is therefore “Harbater, as stated and reproved by Katz,” not an unsupported claim to have checked the original.

**The contraction method has a precise predecessor.** The Frobenius/finite-jet search found Hjelle's Lemma 5.12, whose explicit reference led to Pappas–Rapoport (2009), Proposition 2.2 and Lemma 2.3. Their complete nearest proofs, pp. 8–9 in arXiv v1, and surrounding quotient-stack construction were read. The older argument already allows arbitrary coefficient rings and nonreduced bases, uses φ(u)=u^p, and increases congruence depth by a contraction estimate. The target's absolute coefficient Frobenius, cyclic comparison, prescribed jet extension and uniform bounded-degree count are the points requiring its separate proof. The introductory method credit now cites Pappas–Rapoport. An intermediate inverse-orientation error in that printed proof is documented and exactly counterchecked; the proposition is not refuted. Hjelle's reductive descent setting remains an audit-only neighbor. Viehmann–Wedhorn, Theorem 6.31 and Corollary 6.32, provides a different cutoff for local shtukas over algebraically closed fields, with coefficient Frobenius fixing the uniformizer. The complete nearest argument was read, but its external Theorem 6.33 inputs and display analogue were not re-audited. A repairable identity error immediately before (6.4.1) is recorded in p22_viehmann_wedhorn_control.json; it does not refute the cutoff theorem.

**The cover strategy is old, and one proposed implementation is defective.** De Jong–Katz's unpublished *Counting the number of curves over a finite field* is dated approximately 1998–2000 by de Jong's own listing. Proposition 4.2 supplies the stated predecessor and characteristic-zero lifting/counting strategy. Root and referee read its entire proof and the proofs of Lemmas 4.4–4.5. The finite-flat discriminant-map assertion and arbitrary prescribed-discriminant fitting fail in residue characteristic 2 and tame degree 3. For the depressed cubic t=s³+a₁s+a₀, reduction leaves b₁=0 and b₀=a₀² with a₁ free; prescribing t(t+2) over W(k) forces an impossible a₀=−1 for a lift of the central cubic. These are defects in the written argument, not a counterexample to Proposition 4.2's global conclusion. The target fixes complete local algebras and proves compatible lifts with a common local discriminant. Saïdi (2004), Proposition 1.6 and its complete proof, pp. 111–112, explicitly supplies prior local-to-global lifting with prescribed local lifts; the §1 patching setup on pp. 110–111 was also read. Root reports that the separate cover reconstruction used this source, and the working manuscript now credits it twice. This worker did not inspect that reconstruction. Saïdi's external patching input is retained as a public theorem, not claimed to have been independently re-proved here.

### Exact incoming citation scopes

Crainic's homological perturbation statements and nearest proofs were checked by root/referee; the target's terminating formulas and degree bookkeeping are separately proved, with printed source algebra slips corrected. SGA1 Exposé III supplies smooth-curve lifting, and Exposé XIII Corollary 2.12 with its characteristic-zero proof supplies the presentation used in the cover count. Milne, Theorem 14.9 and Remark 14.10, supports Cartan–Leray and the continuous-cohomology injection with its module action. Mondal arXiv v5, Theorem VIII.2 including Claim VIII.2.1, pp. 143–144, and Corollary VIII.3, p. 144, were read with complete nearest proofs; the target adds the component-counting slicing argument. Their Bernstein/mixed-volume inputs were not all re-proved. Stacks tag reads and hashes are pinned in p22_root_source_fetches.json; specific nearest proofs, gluing and nilpotent-invariance uses are recorded. The index typo in one differential-module display of 02HT and missing completion hats in audit-only 09EJ do not change the cited theorems.

Luo arXiv:2606.31341v2 is corrected from “Theorem 1.2” to **Theorem 1.3**; item 1.2 is a remark. The curve theorem requires odd coefficient characteristic different from the finite ground-field characteristic and semisimple geometric representations. Its full Section 2 nearest proof was read, while the imported global-function-field theorem was not independently re-proved. This comparison does not imply the target defining-characteristic quadratic-rank estimate.

### Search boundary and current versions

The recorded search is bounded, not an exhaustive absence or priority proof. Hiranouchi's Theorem 3.4 with its complete nearest proof was checked as a finite-ground-field smallness result. Esnault–Kerz was read at the named finiteness statements and the opening fixed-local-monodromy/Frobenius discussion; Litt was read at the introductory arithmetic finiteness statements. Esnault–Kerz’s and Litt’s main proofs were not re-audited, and none of these three neighboring works is a target premise. No exact general target theorem was found within the recorded queries, and the stronger p-group predecessor and contraction predecessors are explicitly retained rather than hidden in that conclusion.

The live primary arXiv histories checked on 7 December 2026 UTC show **Luo v2, Hjelle v1, Viehmann–Wedhorn v1, and Pappas–Rapoport v1**, with no newer listed versions. Thus no newer arXiv statement replaces the compared versions. This is a version-history claim only, not a guarantee about unlisted author revisions. URLs, retrieval times, raw-page hashes and the exact history text are in records/p22_latest_version_check.json. The Pappas–Rapoport served PDF's internal 2018 date is distinguished from the 2008 arXiv v1 submission and 2009 journal publication without inventing a cause.

### Combined ledger counts after paper22 integration

There are now **162 BibTeX entries: 131 keys used in the captured manuscripts and 31 audit-only keys**. The TSV has **161 rows representing 149 normalized distinct works**: 118 manuscript-cited works and 31 audit-only works. Paper22 adds sixteen global picard-* keys, ten manuscript-used and six audit-only. SGA1 and the Stacks Project are new locator/use records for already represented works, so the sixteen entries add fourteen normalized works. Earlier paper01, paper08 and paper05 rows and bibliography entries are retained byte for byte as exact prefixes, including their historical count snapshots. The before/after hashes, exact draft snapshot, local-to-global key mapping, normalized aliases and validation are recorded in records/p22_literature_consolidation.json. These literature records neither approve release nor replace the separate mathematical proof gates.
"""

METHOD_TEXT = r"""

## Paper 22: source-led method credit and bounded comparisons

The source worker first read the entire incoming paper and inventoried its 24 formal items, 20 proof environments, 73 displays and 21 citation occurrences. Its later source comparisons are therefore manuscript-informed; they are not described as an independent fresh reconstruction. It did not read either isolated reconstruction. Root, the nonediting referee and the separate reconstruction workers retain their own exposure records.

Searching the exact finite-p-group/local-type problem led to Katz's 1986 Theorem 2.1.4, explicitly credited there to Harbater. Reading its whole proof in §§2.2–2.4 made a concrete prior special case visible. The additional counting work was to pass from actual local maps to conjugacy classes, distinguish a fixed subgroup from arbitrary ambient embeddings, and put every p-group image in one fixed Sylow subgroup. The resulting quadratic rank bound needs no different restriction. That finding changed the scope of the novelty claim and supplied the manuscript's Harbater–Katz credit. The original Harbater paper was identified bibliographically, but its proof was not read; the checked mathematical route is Katz's reproof.

The finite-jet/Frobenius search led through Hjelle's Lemma 5.12 to its explicit Pappas–Rapoport Proposition 2.2 reference. Reading that older proof showed that congruence contraction and arbitrary coefficient rings, including nonreduced rings, were already part of the method. The manuscript now credits that source while separately proving the absolute-Frobenius cyclic integral comparison and bounded polynomial complexity it needs. Viehmann–Wedhorn was useful for testing whether an apparently similar cutoff actually had the same hypotheses: its Frobenius fixes the uniformizer and its stated cutoff is on algebraically closed field points. It remains contextual. The four requested arXiv version histories were checked directly and no newer listed version was found.

Complete source reading also prevented a false proof certificate. The de Jong–Katz cover strategy remains the right historical credit, but its claimed finite-flat discriminant map and arbitrary-discriminant lifting fail for a tame cubic in residue characteristic two. Root and referee checked the explicit counterexample and the target's different fixed-complete-algebra route. Saïdi's Proposition 1.6 gives a precise public local-to-global lifting predecessor; root reported its use by the separate cover reconstruction, and root and source worker read the exact statement and whole nearest proof before adding the method citation. This does not claim that the source worker inspected the reconstruction or independently re-proved Saïdi's external patching theorem.

Two smaller source computations illustrate the distinction between an incorrect displayed identity and a false theorem. Pappas–Rapoport's intermediate inverse orientation and Viehmann–Wedhorn's second factor in the proof of Theorem 6.31 fail exact scalar controls, while their corrected contractions or congruence-coset arguments continue to work. The programs are input-free and were run from fresh temporary directories; their outputs establish only the stated algebraic counterchecks. They do not certify every external theorem used by those papers. Likewise, Mondal's complete nearest Bézout proof and Milne's precise cohomological statements were checked without upgrading that scope to a whole-book audit.

The literature consolidation appends exact paper22 locator records, separates the ten manuscript-used keys from six background works, and preserves earlier bytes. SGA1 and Stacks remain single normalized works despite new use-specific keys. The bounded-search log, live-version receipt, source-read scopes, corrected formula controls and the consolidation hashes make these distinctions reviewable. The current working citation snapshot is a provenance record and does not determine the manuscript's release status.
"""


def digest(raw):
    return {"bytes": len(raw), "sha256": sha256(raw).hexdigest()}


def bib_entries(text):
    """Return syntactically balanced brace-delimited top-level entries."""
    out = {}
    for match in re.finditer(r"(?m)^@(\w+)\s*\{([^,\s]+),", text):
        depth = 1
        index = match.end()
        while index < len(text) and depth:
            char = text[index]
            # An odd run of preceding backslashes escapes the brace.
            preceding = index - 1
            while preceding >= 0 and text[preceding] == "\\":
                preceding -= 1
            escaped = (index - 1 - preceding) % 2 == 1
            if not escaped:
                depth += (char == "{") - (char == "}")
            index += 1
        if depth:
            raise ValueError(f"Unbalanced BibTeX entry {match.group(2)}")
        key = match.group(2)
        if key in out:
            raise ValueError(f"Duplicate BibTeX key {key}")
        out[key] = text[match.start():index]
    return out


def main():
    paths = ["LITERATURE.tsv", "LITERATURE.md", BIB,
             "HOW_THE_RUN_WORKED.md", "records/HOW_THE_RUN_WORKED.md"]
    old = {name: (ROOT / name).read_bytes() for name in paths}
    previous_receipt = ROOT / "records/p05_literature_consolidation.json"
    previous = json.loads(previous_receipt.read_text())
    old_bib = bib_entries(old[BIB].decode())
    old_rows = list(csv.DictReader(io.StringIO(old["LITERATURE.tsv"].decode()), delimiter="\t"))
    assert len(old_bib) == 146
    assert len(old_rows) == 145
    assert previous["counts"]["normalized_distinct_works_after"] == 135
    assert previous["counts"]["manuscript_used_global_keys_after"] == 121
    assert previous["counts"]["audit_only_keys_after"] == 25
    assert not (set(old_bib) & {s["key"] for s in SOURCES}), "Paper22 already consolidated"
    assert len(SOURCES) == len({s["key"] for s in SOURCES}) == 16
    for source in SOURCES:
        if source["normalized_work"] != source["key"]:
            assert source["normalized_work"] in old_bib

    draft_path = ROOT / "drafts/22_picard_covers/paper.tex"
    draft_raw = draft_path.read_bytes()
    draft = draft_raw.decode()
    occurrences = []
    for m in re.finditer(r"\\cite\w*(?:\[[^]]*\])?\{([^}]+)\}", draft):
        for key in m.group(1).split(","):
            occurrences.append({"key": key.strip(), "line": 1 + draft.count("\n", 0, m.start()), "command": m.group()})
    used = {o["key"] for o in occurrences}
    mapping = {s["local"]: s["key"] for s in SOURCES if s["role"] == "manuscript-used"}
    assert used == set(mapping), (used, set(mapping))
    assert len(used) == 10
    bibliography_keys = re.findall(r"\\bibitem(?:\[[^]]*\])?\{([^}]+)\}", draft)
    assert set(bibliography_keys) == used

    bib_add = "\n% Paper22 source audit, 7 December 2026 UTC. Prior bytes retained.\n"
    output_tsv = io.StringIO(newline="")
    writer = csv.writer(output_tsv, delimiter="\t", lineterminator="\n")
    for source in SOURCES:
        fields = {"author": source["author"], "title": source["title"], "year": source["year"],
                  **source["fields"], "url": source["url"], "note": source["note"],
                  "auditrole": source["role"], "verification": source["verification"],
                  "verificationdate": DATE,
                  "verificationrecord": f"{RECORD}; records/p22_novelty_search.md; records/p22_source_inventory.json"}
        bib_add += "\n@" + source["kind"] + "{" + source["key"] + ",\n"
        bib_add += ",\n".join("  " + key + " = {" + str(value) + "}" for key, value in fields.items())
        bib_add += "\n}\n"
        identifier = source["url"]
        if source["fields"].get("doi"):
            doi_url = "https://doi.org/" + source["fields"]["doi"]
            if doi_url != identifier:
                identifier += " ; " + doi_url
        role = "Current working manuscript citation" if source["role"] == "manuscript-used" else "Audit-only background; not manuscript-cited"
        writer.writerow([identifier, source["author"], source["title"],
                         source["fields"].get("date", source["year"]), PAPER,
                         f"Verified 7 December 2026 UTC. {role}. {source['note']} Evidence: {RECORD}; global key {source['key']}. Readers: {', '.join(source['readers'])}.",
                         source["verification"]])
    additions = {"LITERATURE.tsv": output_tsv.getvalue().encode(),
                 "LITERATURE.md": LITERATURE_TEXT.encode(), BIB: bib_add.encode(),
                 "HOW_THE_RUN_WORKED.md": METHOD_TEXT.encode(),
                 "records/HOW_THE_RUN_WORKED.md": METHOD_TEXT.encode()}
    new = {name: old[name] + additions[name] for name in paths}
    new_bib = bib_entries(new[BIB].decode())
    new_rows = list(csv.DictReader(io.StringIO(new["LITERATURE.tsv"].decode()), delimiter="\t"))
    assert len(new_bib) == 162
    assert len(new_rows) == 161
    assert all(len(row) == 7 and None not in row for row in new_rows)
    assert all(new_bib[key] == value for key, value in old_bib.items())
    assert new_rows[:len(old_rows)] == old_rows
    assert len({s["normalized_work"] for s in SOURCES}) == 16
    aliases = {s["key"]: s["normalized_work"] for s in SOURCES if s["key"] != s["normalized_work"]}
    assert len(aliases) == 2
    for name in paths:
        assert (ROOT / name).read_bytes() == old[name], f"Concurrent modification of {name}"
    for name in paths:
        (ROOT / name).write_bytes(new[name])
    preservation = {name: (ROOT / name).read_bytes()[:len(old[name])] == old[name] for name in paths}
    assert all(preservation.values())
    receipt = {
        "paper": PAPER, "completed_utc": datetime.now(timezone.utc).isoformat(),
        "writer": "/root/p22_sources; GPT-6 Astra (ChatGPT Pro mode; reasoning effort not exposed)",
        "scope": "Authorized append of ten current-manuscript and six audit-only source-use records. The working manuscript was read for its citation snapshot but was not edited. No release gate was edited and no frozen reconstruction was opened.",
        "before": {name: digest(raw) for name, raw in old.items()},
        "after": {name: digest((ROOT / name).read_bytes()) for name in paths},
        "append_hashes": {name: digest(raw) for name, raw in additions.items()},
        "prefix_preservation": preservation,
        "previous_consolidation": {"path": str(previous_receipt.relative_to(ROOT)), **digest(previous_receipt.read_bytes())},
        "counts": {"bib_entries_before": 146, "bib_entries_after": 162,
                   "tsv_rows_before": 145, "tsv_rows_after": 161,
                   "normalized_distinct_works_before": 135, "normalized_distinct_works_after": 149,
                   "manuscript_used_global_keys_after": 131, "audit_only_keys_after": 31,
                   "normalized_cited_works_after": 118, "normalized_audit_only_works_after": 31,
                   "paper22_original_used_keys": 7, "paper22_original_citation_occurrences": 21,
                   "paper22_current_used_keys": len(used), "paper22_current_citation_occurrences": len(occurrences),
                   "paper22_added_bibkeys": 16, "paper22_added_normalized_works": 14},
        "normalization_basis": "Previous verified total 135 normalized works. SGA1 is the same work as SGAOneSurface; Stacks is the same work as stacks and the existing tag aliases. The remaining fourteen entries have distinct work identifiers and titles from the earlier ledger. No existing row or key was merged, deleted or modified.",
        "normalized_work_aliases": aliases, "new_key_mapping": mapping,
        "audit_only_keys": [s["key"] for s in SOURCES if s["role"] == "audit-only"],
        "changed_keys": [s["key"] for s in SOURCES], "removed_keys": [], "modified_existing_keys": [],
        "draft_snapshot": {"path": str(draft_path.relative_to(ROOT)), **digest(draft_raw),
                           "used_keys": sorted(used), "bibliography_keys": bibliography_keys,
                           "citation_key_occurrences": occurrences,
                           "role_status": "Ten keys actually cited in this working snapshot, including Saidi twice; Hjelle and Viehmann-Wedhorn are audit-only. This is not a release approval."},
        "sources": SOURCES,
        "validation": {"all_old_bytes_retained": all(preservation.values()), "all_old_bib_entries_identical": True,
                       "bib_entries_brace_balanced": True, "duplicate_bib_keys": [], "tsv_columns": 7,
                       "all_current_manuscript_keys_mapped": True, "all_ten_current_bibliography_keys_used": True,
                       "citation_counts": dict(Counter(o["key"] for o in occurrences)),
                       "no_newer_requested_arxiv_versions": True},
        "additional_primary_metadata": [
            {"url": "https://empslocal.ex.ac.uk/people/staff/ms220/Site/Publications_files/algebra.pdf", "web_refs": ["turn174566393view0", "turn155359672view0"], "read": "Title/metadata p. 108 and Section 1 pp. 110--112, including complete Proposition 1.6 proof."},
            {"url": "https://www.mathnet.ru/eng/mmj359", "web_refs": ["turn174566393search0", "turn155359672view1"], "read": "Primary journal metadata, DOI, volume, issue and pages."},
            {"url": "https://arxiv.org/html/2506.01740v1", "web_refs": ["turn173154983view0", "turn173154983view1"], "read": "Current version identity immediately before (6.4.1); exact same formula as independently reported by root."},
            {"url": "https://arxiv.org/abs/1512.02348", "web_ref": "turn683228380view0", "read": "Primary title/author/version metadata."},
            {"url": "https://arxiv.org/abs/1208.0128", "web_ref": "turn683228380view1", "read": "Primary title/author/version metadata; author-PDF equivalence to v3 not assumed."},
            {"url": "https://arxiv.org/abs/1809.03524v1", "web_ref": "turn683228380view2", "read": "Pinned v1 title/author/version metadata."}
        ],
        "primary_proof_scope_limit": "No whole-source certification. Exact statements, nearest proofs, metadata-only entries and external inputs are individually distinguished. de Jong-Katz's written general proof is explicitly not certified."
    }
    (ROOT / RECORD).write_text(json.dumps(receipt, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps({"receipt": RECORD, "counts": receipt["counts"], "prefix_preservation": preservation,
                      "draft_sha256": receipt["draft_snapshot"]["sha256"]}, indent=2))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Author Paper XX comparator and source-reading records, without central edits."""
from pathlib import Path
import csv
import hashlib
import json
import re
from datetime import datetime, timezone

ROOT = Path("[external-host-path]")
OUT = ROOT / "records/sa23_audit/PAPER20"
PFX = "VOL_III_D_SCHEMES_PAPER20_"
NOW = datetime.now(timezone.utc).isoformat()
WHO = "GPT-6 Astra (OpenAI), ChatGPT Pro mode, /root/sa23_audit; effort not exposed"


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def save_json(name, obj):
    p = OUT / (PFX + name + ".json")
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")
    return p


def save_tsv(name, rows):
    p = OUT / (PFX + name + ".tsv")
    with p.open("w", newline="") as f:
        w = csv.DictWriter(f, delimiter="\t", fieldnames=list(rows[0]),
                           lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    return p


COMPARISONS = {
 "06PH": (
  "S scheme, X→B algebraic spaces over S, G/B a group algebraic space, "
  "a free action G×_B X→X, G/B flat locally finitely presented. Then "
  "X/G is an algebraic space, X→X/G is surjective flat locally finitely "
  "presented, and X is an fppf G-torsor.",
  "Exact known general theorem containing geo-Kd as G=GL_n; proves the "
  "positive direction and torsor conclusion of proposed A. Does not "
  "supply the converse or the nonflat example.",
  "known ingredient / proper general source; no whole match to A"),
 "06PL": (
  "For a group algebraic space G/B, B an algebraic space over a scheme S, "
  "with the trivial action on B, [B/G] is algebraic iff G/B is flat "
  "and locally finitely presented.",
  "Known algebraicity criterion for BG. The converse in A additionally "
  "needs the verified equivalence [H/G / H]≃BG; that equivalence is not "
  "the conclusion of this source unit.",
  "known ingredient; not whole same"),
 "06FI": (
  "For a groupoid (U,R,s,t,c) in algebraic spaces over an allowed scheme "
  "S, flat locally finitely presented s and t imply [U/R] is algebraic.",
  "Applied to the smooth GL_n action on an assumed algebraic-space "
  "orbit sheaf. It does not assert algebraicity for nonflat groupoids.",
  "known ingredient; not whole same"),
 "06PK": (
  "For G/B acting on X/B, [X/G] is algebraic iff some X'→X has "
  "orbit-saturating G×_B X'→X surjective as a sheaf and both projections "
  "from triples (x1',g,x2') with φ(x1')=gφ(x2') are flat locally "
  "finitely presented.",
  "Full source unit read after root requested a bounded proof audit. "
  "Its two final displayed maps contain local projection defects; "
  "corrected maps and inverse-action identification are recorded "
  "separately. The statement is not refuted.",
  "known criterion/context; local proof errata only"),
 "02ZI": (
  "A stack in groupoids over a site is a category fibred in groupoids "
  "whose Isom presheaves are sheaves and all descent data on coverings "
  "are effective.",
  "These exact axioms supply uniqueness/gluing/effectivity in general "
  "rigid descent. The definition does not itself state the automatic "
  "unique-cocycle consequence or Galois application.",
  "known defining input; not whole same"),
 "04US": (
  "For B/S an algebraic space and G/B a group algebraic space, the "
  "category of fppf G-torsors over schemes mapping to B forms a stack "
  "in groupoids, up to the stated smallness replacement.",
  "Provides the torsor-stack framework for arbitrary G; it does not "
  "assert that this stack is algebraic without flatness and finite "
  "presentation.",
  "known ingredient; not whole same"),
 "04UT": (
  "For any group algebraic space G/B, the functor sending a "
  "representable fppf torsor to its fppf sheaf is an equivalence between "
  "the two indicated torsor stacks.",
  "No flatness hypothesis is imposed here. Affine G additionally "
  "makes torsors schemes by effective affine descent; that additional "
  "affineness assertion is a separate known input.",
  "known ingredient / representability comparison"),
 "0CQJ": (
  "For arbitrary G/B, [B/G], the explicitly defined quotient stack, "
  "representable fppf G-torsors, and sheaf torsors are canonically "
  "equivalent. With G/B flat locally finitely presented they also "
  "agree with the fpqc principal homogeneous-space category.",
  "This prevents substituting fpqc and fppf conventions silently. "
  "It provides BG identification, not a finite-flat Hopf algebra "
  "criterion or relative bundle-stack theorem.",
  "known ingredient; not whole same"),
 "03AJ": (
  "For a site C and an abelian sheaf H, H¹(C,H) is canonically in "
  "bijection with isomorphism classes of H-torsors.",
  "Use for commutative G and α_p. Noncommutative H¹ in geo-Kf is a "
  "pointed torsor-class set, not an application of this abelian "
  "derived-functor statement.",
  "known commutative classification; proper clause"),
 "03P2": (
  "For a scheme S and quasi-coherent O_S-module F, usual Zariski "
  "cohomology equals cohomology of F^a on the big fppf, syntomic, "
  "smooth, étale or Zariski site, or the small étale site, in every "
  "degree p≥0.",
  "Combined with 01XB this gives H¹_fppf(Spec R,G_a)=0. It does not "
  "state the Frobenius exact sequence, α_p class formula, or its "
  "complete morphism groupoid.",
  "known cohomological ingredient"),
 "01XB": (
  "For any scheme X, quasi-coherent O_X-module F and affine open "
  "U⊂X, H^p(U,F)=0 for every p>0.",
  "Use with 03P2 for affine additive-group torsors. The full source "
  "is stronger in cohomological degree but has no α_p classification.",
  "known cohomological ingredient"),
 "0BND": (
  "For connected X and geometric point x, finite étale X-schemes "
  "are equivalent via the fibre functor to finite continuous "
  "π₁(X,x)-sets. A change of point gives an isomorphism of groups "
  "well defined up to inner conjugacy; a morphism of connected "
  "schemes induces the compatible continuous homomorphism.",
  "The finite constant-group torsor clause follows by imposing "
  "simply transitive G-action and choosing a fibre point. This "
  "III.C comparison does not cover finite infinitesimal groups, "
  "general finite-flat Hopf algebras, or α_p.",
  "known proper-clause comparator; III.C boundary"),
 "0498": (
  "For a group scheme G/S acting on X/S, a pseudo torsor means "
  "G×_S X→X×_S X is an isomorphism; a trivial pseudo torsor has "
  "an equivariant isomorphism with G.",
  "This is the geometric content of the Hopf canonical-map "
  "condition. It omits local nonemptiness, which faithful flatness "
  "supplies in C. C=0 demonstrates the missing condition.",
  "known definition; not a complete torsor criterion"),
 "0499": (
  "A pseudo G-torsor is equivalently a scheme whose T-points are "
  "empty or a simply transitive G(T)-set for every T/S. Such a "
  "pseudo torsor is trivial iff X→S has a section.",
  "After the faithfully flat cover Spec C, the diagonal provides "
  "a section and trivializes the object of C.",
  "known ingredient"),
 "049A": (
  "A principal homogeneous space is a pseudo torsor with local "
  "sections in the fpqc topology by default; a τ-torsor uses "
  "a specified Zariski, étale, smooth, syntomic or fppf covering. "
  "The terminology quasi-isotrivial and locally trivial denotes "
  "étale and Zariski torsors respectively.",
  "Paper XX's fppf convention must remain explicit, especially "
  "for arbitrary nonflat affine groups.",
  "known terminology; no whole theorem match"),
 "049B": (
  "For a group scheme G/S acting on a scheme X/S and one of "
  "the stated topologies τ, X is a τ-torsor iff its represented "
  "sheaf is a torsor on the corresponding site.",
  "Identifies the algebraic criterion's represented torsor "
  "with the chosen fppf sheaf convention.",
  "known comparison ingredient"),
 "049C": (
  "The remark asks whether surjective pseudo torsors are torsors, "
  "whether fppf sheaf torsors are schemes, and whether fpqc torsors "
  "are torsors in finer topologies. General answers need extra "
  "conditions: over a field the first is positive; for affine G "
  "the second is positive by affine descent; for GL_n the third "
  "is positive, even Zariski locally.",
  "Records the precise affine representability input and warns "
  "against identifying a canonical isomorphism alone with a "
  "torsor under arbitrary nonflat G.",
  "known context and affine descent ingredient"),
 "0DNP": (
  "A smooth morphism of algebraic stacks is locally of finite presentation.",
  "Heinloth–Schmitt Proposition 2.1.1 prints locally finite type "
  "and smooth; this unit justifies the canonical lfp wording "
  "without pretending it is a literal quotation.",
  "known implication for the curve clause")
}

tagmap = dict(line.split(",", 1) for line in
              (ROOT / "source/stacks/source/tags/tags").read_text().splitlines()
              if "," in line and not line.startswith("#"))
texroot = ROOT / "source/stacks/source"
texfiles = list(texroot.glob("*.tex"))
rows = []
for tag, (statement, comparison, relation) in COMPARISONS.items():
    long = tagmap[tag]
    p = max((p for p in texfiles if long.startswith(p.stem + "-")),
            key=lambda p: len(p.stem))
    label = long[len(p.stem) + 1:]
    lines = p.read_text().splitlines()
    i = next(i for i, s in enumerate(lines) if "\\label{" + label + "}" in s)
    begin = max(j for j in range(i + 1)
                if re.match(r"\\begin\{(lemma|theorem|proposition|definition|remark)\}", lines[j]))
    env = re.match(r"\\begin\{([^}]+)\}", lines[begin]).group(1)
    end = next(j for j in range(i, len(lines))
               if "\\end{" + env + "}" in lines[j])
    pbegin = pend = None
    n = end + 1
    while n < len(lines) and not lines[n].strip():
        n += 1
    if n < len(lines) and lines[n].startswith("\\begin{proof}"):
        pbegin = n
        pend = next(j for j in range(n, len(lines))
                    if lines[j].startswith("\\end{proof}"))
    rows.append({
        "tag": tag, "long_label": long, "target_origin": "stacks a04446e",
        "source_file": str(p.relative_to(ROOT)),
        "statement_lines": f"{begin + 1}-{end + 1}",
        "proof_lines": "" if pbegin is None else f"{pbegin + 1}-{pend + 1}",
        "source_sha256": sha(p),
        "whole_statement_scope": statement,
        "comparison": comparison, "provisional_relation": relation,
        "actual_read": "Complete statement and its complete supplied proof, "
                       "if present, read in bounded source ranges",
        "final_native_home": "await frozen manuscript and complete target comparison",
        "same_as": ""
    })
save_tsv("stacks_comparisons_provisional", rows)
md = ["# Paper XX: complete pinned Stacks comparisons", "",
      f"Recorded {NOW}; {WHO}.", "",
      "Eighteen complete source units were read. These are precise known "
      "ingredients, definitions or proper-clause comparators. No standalone "
      "target has yet been exported; no proposed Stacks tag is minted and "
      "no same_as link is assigned.", ""]
for r in rows:
    md += ["## " + r["tag"] + " — " + r["long_label"], "",
           r["source_file"] + ", statement " + r["statement_lines"] +
           (", proof " + r["proof_lines"] if r["proof_lines"] else "") + ".", "",
           "**Whole source scope.** " + r["whole_statement_scope"], "",
           "**Comparison.** " + r["comparison"], "",
           "**Relation.** " + r["provisional_relation"] + ".", ""]
(OUT / (PFX + "stacks_review_provisional.md")).write_text("\n".join(md))

errata = [
 {
  "candidate_id": "P20-06PH-base", "tag": "06PH",
  "pinned_location": "source/stacks/source/bootstrap.tex:2016,2019",
  "current_url": "https://stacks.math.columbia.edu/tag/06PH",
  "current_html_sha256": sha(ROOT / "research_cache/paper20/Stacks06PH_current.html"),
  "actual_read": "Whole pinned unit and whole current official statement/proof",
  "defect": "Both final proof occurrences use G×_S X instead of G×_B X.",
  "repair": "Replace S by B in both source factors.",
  "typed_witness": "Take S=Spec k, B=A¹_k, G=B the trivial B-group, "
                   "and X=B. The hypotheses hold and X/G=B. The bad "
                   "left factor is A²_k, whereas X×_{X/G}X=A¹_k; "
                   "the stated action is only over B.",
  "status": "candidate independently confirmed; no central mutation",
  "mathematical_effect": "Local proof typing error, not a false lemma."
 },
 {
  "candidate_id": "P20-06PK-first-map", "tag": "06PK",
  "pinned_location": "source/stacks/source/criteria.tex:3202",
  "current_url": "https://stacks.math.columbia.edu/tag/06PK",
  "current_html_sha256": sha(ROOT / "research_cache/paper20/Stacks06PK_current.html"),
  "actual_read": "Whole pinned unit and whole current official statement/proof",
  "defect": "On X'×_{φ,X,a}(G×_B X), pr₁ lands in X', not X. "
            "The preceding h=s∘pr_R requires the X-coordinate of the second factor.",
  "repair": "Use s∘pr₂, equivalently pr_X∘pr₂, sending (x',g,x) to x.",
  "typed_witness": "With G=X=G_m over k, action multiplication and X'=Spec k "
                   "at 1, the fibre-product relation is gx=1. Correct h is "
                   "x=g⁻¹. The rejected tentative typing-only repair "
                   "φ∘pr₁ is the constant map 1, so it is not the intended h.",
  "status": "candidate independently confirmed; root tentative alternative rejected",
  "mathematical_effect": "Local proof map error; statement remains unchanged."
 },
 {
  "candidate_id": "P20-06PK-second-base", "tag": "06PK",
  "pinned_location": "source/stacks/source/criteria.tex:3207",
  "current_url": "https://stacks.math.columbia.edu/tag/06PK",
  "current_html_sha256": sha(ROOT / "research_cache/paper20/Stacks06PK_current.html"),
  "actual_read": "Whole pinned unit and whole current official statement/proof",
  "defect": "The next fibre product uses pr₁:G×_B X→X, but pr₁ lands in G.",
  "repair": "Use (G×_B X)×_{pr₂,X,φ}X' and action a on its first factor.",
  "typed_witness": "The inverse-action isomorphism sends "
                   "(x',g,x) to ((g⁻¹,φ(x')),x'). Its action value is "
                   "g⁻¹φ(x')=x, agreeing with the correctly typed first map.",
  "status": "candidate independently confirmed; no central mutation",
  "mathematical_effect": "Local proof fibre-product subscript error."
 }
]
# Bind actual line numbers from the present file, avoiding guessed locations.
c = (ROOT / "source/stacks/source/criteria.tex").read_text().splitlines()
for e, needle in [(errata[1], r"X' \times_{\varphi, X, a}"),
                  (errata[2], r"(G \times_B X) \times_{\text{pr}_1")]:
    n = next(i for i, s in enumerate(c, 1) if needle in s)
    e["pinned_location"] = f"source/stacks/source/criteria.tex:{n}"
save_json("candidate_errata", errata)
emd = ["# Paper XX: bounded source-error candidates", "",
       f"Recorded {NOW}; {WHO}.", "",
       "Three local corrections are staged; none is applied centrally. "
       "The full source statements and proof context, and the current official "
       "pages, were read. No theorem is refuted.", ""]
for e in errata:
    emd += ["## " + e["candidate_id"], "",
            e["pinned_location"] + "; " + e["current_url"] + ".", "",
            "**Defect.** " + e["defect"], "",
            "**Corrected map.** " + e["repair"], "",
            "**Witness/context.** " + e["typed_witness"], "",
            "**Scope.** " + e["mathematical_effect"], ""]
(OUT / (PFX + "candidate_errata.md")).write_text("\n".join(emd))

lit = """# Paper XX: primary-literature verification and bibliography recommendations

## Heinloth–Schmitt (2010)

Heinloth, J., & Schmitt, A. H. W. (2010). The cohomology rings of moduli
stacks of principal bundles over curves. Documenta Mathematica, 15,
423–488. https://doi.org/10.4171/DM/302

Opened the full published document, text-read the opening context through
Section 2.1, and separately displayed and read printed page 426. The exact
local standing hypotheses are: C/S a smooth projective curve of genus g,
S locally Noetherian, and G/S reductive. Proposition 2.1.1 says Bun_G is
an algebraic stack locally of finite type and smooth of relative dimension
(g−1)dim G. It does not prove an unrestricted coarse-moduli assertion.
The canonical source's locally finite presentation wording is a consequence
of smoothness, by the completely read Stacks 0DNP; it is not a literal
quotation of the printed proposition.

The paragraph immediately before the proposition attributes its proof to
Behrend [4], Proposition 4.4.6 and Corollary 4.5.2. The full bibliography
entry [4] on printed page 485 was text-read: Behrend's Berkeley PhD thesis,
The Lefschetz Trace Formula for the Moduli Space of Principal Bundles
(1990), 96 pages. This audit does not claim to have checked that thesis's
proof. Its author page was opened, but the linked thesis.ps returned 404.

Printed author order is Heinloth then Schmitt; the current EMS metadata
lists Schmitt then Heinloth. Use the printed order. The title, journal,
volume, year, pages and DOI were checked against the publisher page
https://ems.press/journals/dm/articles/8965232 and the published PDF
https://www.maths.tcd.ie/EMIS/journals/DMJDMV/vol-15/12.pdf.

Editable-source gate: bounded searches for the exact title, authors and
arXiv source, plus the author's publication list, found no usable TeX source.
The author-linked HS_v4.pdf timed out. This is a retrieval limit, not a
claim that editable source does not exist. The published PDF supplies the
precise known statement needed for C092 and MP059.

## Hall–Rydh (2019)

Hall, J., & Rydh, D. (2019). Coherent Tannaka duality and algebraicity of
Hom-stacks. Algebra & Number Theory, 13(7), 1633–1675.
https://doi.org/10.2140/ant.2019.13.1633

The complete Theorem 1.2 was read in the published text and visually on
printed page 1634. Its source is proper flat of finite presentation;
its target is locally of finite presentation, quasiseparated, with affine
stabilizers. The conclusion is algebraicity of Hom, locally finite
presentation/quasiseparation/affine stabilizers, and preservation of affine,
quasiaffine or separated diagonal. Applied to BG for affine flat finitely
presented G and a proper flat finitely presented source, it supplies the
entire known algebraicity/affine-diagonal clause of geo-Kf.

Also read the entire proof of Theorem 1.2 in the published PDF text,
printed pages 1661–1662, and its editable arXiv v3 source proof,
tannakian.tex lines 1944–2011. The source proof references Artin's
criterion, formal algebraization, deformation theory and boundedness;
those dependencies are cited imports, not independently reproved here.
Theorem 1.2's statement agrees between this source version and publication.
The published Theorem 1.1 allows a stack locally the spectrum of a G-ring,
where the earlier v3 formulation assumes the stronger locally excellent
condition. These distinct hypotheses are not interchanged. The v3 source
title/date and relevant theorem/proof are bound in
the read manifest.

Published PDF:
https://msp.org/ant/2019/13-7/ant-v13-n7-p04-p.pdf
The initial guessed p01 URL was a different article and was rejected.
The publisher XHTML entry could not be parsed by the web tool; the PDF
was downloaded successfully. These failures confer no verification credit.

## Stacks and archive credit

The 18 whole pinned source units and precise scope comparisons are in
the companion Stacks review. The current official 06PH and 06PK proofs
were additionally opened for the bounded errata. These are standard known
ingredients, not priority claims for the proposed paper.

The current transcription and historical ledger versions are distinguished
in the identity review. Their archive working hand is unconfirmed.
No original manuscript image was inspected in this audit. No authorship
attribution is strengthened.

## Deduplication and scope

An exact title/author/DOI search of the current volume bibliography found
no existing Heinloth–Schmitt 2010 or Hall–Rydh 2019 entry. The two supplied
candidate entries therefore use descriptive keys, but final integration
must repeat the DOI/title search against the then-current bibliography.
The Behrend thesis is a documentary predecessor named by the opened
paper; it is not proposed as a verified proof dependency. Root's separate
Open Maths lesson audit is not duplicated or represented as this
reviewer's source opening.

No original-priority claim, all-literature coverage claim, new
mathematical computation, or theorem novelty claim is made.
"""
(OUT / (PFX + "literature_audit.md")).write_text(lit)

bib = r"""@article{HeinlothSchmitt2010,
  author = {Heinloth, Jochen and Schmitt, Alexander H. W.},
  title = {The cohomology rings of moduli stacks of principal bundles over curves},
  journal = {Documenta Mathematica},
  volume = {15},
  year = {2010},
  pages = {423--488},
  doi = {10.4171/DM/302},
  url = {https://www.maths.tcd.ie/EMIS/journals/DMJDMV/vol-15/12.pdf},
  verification_status = {verified scoped},
  verification_scope = {Section 2.1 standing hypotheses and Proposition 2.1.1,
    printed p. 426, text-read and visually read; bibliography predecessor
    read on p. 485. Original Behrend thesis proof not opened.}
}

@article{HallRydh2019,
  author = {Hall, Jack and Rydh, David},
  title = {Coherent {Tannaka} duality and algebraicity of {Hom}-stacks},
  journal = {Algebra \& Number Theory},
  volume = {13},
  number = {7},
  year = {2019},
  pages = {1633--1675},
  doi = {10.2140/ant.2019.13.1633},
  url = {https://msp.org/ant/2019/13-7/ant-v13-n7-p04-p.pdf},
  verification_status = {verified scoped},
  verification_scope = {Theorem 1.2, printed p. 1634, complete statement
    text and image; complete proof pp. 1661--1662 text-read, also editable
    arXiv v3 statement and proof. Cited dependencies not independently
    reproved; published Theorem 1.1 not replaced by earlier v3 wording.}
}
"""
(OUT / (PFX + "bibliography_candidates.bib")).write_text(bib)

read_rows = [
 ("source/returns/RESEARCH_SA23/RESEARCH_SA23/sections/geometry_K.tex",
  "1–205 and 270–405, untruncated; selected Ka/Kc/Kd/Kf/Kg full statements and proofs",
  "source-aware proof/scope reading; no complete-file claim"),
 ("source/his_text/26/26_scan011.tex", "1–56 complete", "transcription reading; no ink inspection"),
 ("source/his_text/26/26_scan003.tex", "1–52 complete", "transcription reading and version locator comparison"),
 ("source/notes/dossiers/DOSSIER_EGA_SGA/shards/ega_research/reviews/cote26.md",
  "complete", "historical review read; its checks not inherited"),
 ("source/returns/RESEARCH_SA23/RESEARCH_SA23/CHECK_EVENTS.tsv",
  "header; rows 216,266,269,270,273,274,287,292,304,316,331,336",
  "original historical row reading, no rerun"),
 ("source/notes/sweep3/SA23/INTAKE_RESEARCH_SA23_20261120_CHECK_EVENTS.tsv",
  "header and row 36", "historical row reading"),
 ("source/notes/sweep3/SA23/INTAKE_RESEARCH_SA23_20261121_full_CHECK_EVENTS.tsv",
  "header and rows 66,69,71,72", "historical row reading"),
 ("source/notes/dossiers/DOSSIER_EGA_SGA/shards/ega_research/CHECK_EVENTS.tsv",
  "header; 165,168,169,171,172,176,2003,2006,2007,2009,2069,2072,2073,2075,2076",
  "historical row reading; one shared finite calculation remains one event"),
 ("source/notes/dossiers/DOSSIER_EGA_SGA/shards/root/CHECK_EVENTS.tsv",
  "row 4; adjacent selected grep matches are documentary only",
  "original geo-Kg historical source-comparison event"),
 ("research_cache/HallRydh2019/tannakian.tex",
  "139–166,172–241,1935–2038; complete Theorems 1.1/1.2 and the selected 1.2 proof",
  "editable source reading; no full-paper/dependency-proof claim"),
 ("research_cache/paper20/HallRydh2019_published.pdf",
  "printed p.1634 visually; full Theorem 1.2 statement and pp.1661–1662 proof text",
  "published primary scoped read"),
 ("research_cache/paper20/HeinlothSchmitt2010_published.pdf",
  "opening context through Section 2.1 text; printed p.426 visually; bibliography [4] p.485 text",
  "published primary scoped read; Behrend original proof unavailable"),
 ("checks/records/VOL_III_D_SCHEMES_20_statement_only_packet.md",
  "complete", "provisional statement comparison only; no blind-worker artifacts")
]
save_tsv("actual_source_read_manifest", [
    {"path": p, "sha256": sha(ROOT / p), "actual_scope": scope,
     "check_kind": kind, "recorded_utc": NOW, "reader": WHO}
    for p, scope, kind in read_rows
])
save_json("comparators_receipt", {
    "recorded_utc": NOW, "reviewer": WHO, "whole_pinned_units": len(rows),
    "primary_papers_scoped": 2, "official_erratum_units": 2,
    "staged_erratum_candidates": 3, "central_mutations": 0,
    "new_mathematical_program_executions": 0,
    "independent_reproofs_claimed": 0,
    "known_sources_not_new_priority": True,
    "outputs": {str(p.relative_to(ROOT)): sha(p)
                for p in sorted(OUT.glob(PFX + "*")) if p.is_file()
                and p.name != PFX + "comparators_receipt.json"}
})
print(json.dumps({"whole_pinned_units": len(rows),
                  "staged_erratum_candidates": len(errata),
                  "central_mutations": 0}))

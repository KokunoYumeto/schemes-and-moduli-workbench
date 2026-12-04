#!/usr/bin/env python3
"""Write the dated human-readable TSV record of checks made in this review.

This program serializes the reviewer's decisions. It does not execute or
certify proofs; the computational program is check_aut_numerics.py.
Run with the AUT review directory as the sole argument.
"""
from pathlib import Path
import csv
import sys

root = Path(sys.argv[1]).resolve()
root.mkdir(parents=True, exist_ok=True)
date = "2026-12-03"
reviewer = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; stage2/review_s6_45_aut"
separate = "GPT-6 Astra (OpenAI), ChatGPT Pro mode; stage2/root, separate worker"

def write(name, columns, rows):
    with (root/name).open("w", newline="") as handle:
        out = csv.writer(handle, delimiter="\t", lineterminator="\n")
        out.writerow(columns)
        out.writerows(rows)

verdicts = [
 ("E_S6_AUT-c01", "revise", "The no-gap verdict is supported given the named inputs, but the proof permits b2=0 in place of integral H2 vanishing; connectedness is explicit.", "PROOF_AUDIT.md sections 1-4; next_version/paper.tex Theorems 1-2"),
 ("E_S6_AUT-diff", "accept", "There is no supplied GPT original. Review is of the complete posted paper; the new diff is against that posted text.", "REVIEW.md; next_version/changes.diff"),
 ("E_S6_AUT-fullreview", "revise", "All nine numbered statements, proofs, numerical claims and cited uses checked; stronger Theorem 1 and Lemma 8 with complete proofs are supplied.", "PROOF_AUDIT.md; next_version/paper.tex"),
 ("Theorem 1 / theorem-s6aut-torus", "revise", "Rational Betti vanishing suffices. Poincare duality and e>0 imply b1=b3=0 and e=2; the final effective-divisor obstruction is rational.", "PROOF_AUDIT.md section 1; next_version/paper.tex Theorem 1 and its proof"),
 ("Theorem 2 / theorem-s6aut-automorphisms", "revise", "The same conclusion holds under strengthened Theorem 1; the eigenbundle proof is sound and its fixed-point and finite-order steps are explicit.", "PROOF_AUDIT.md sections 3-4; next_version/paper.tex proof of Theorem 2"),
 ("Corollary 3 / corollary-s6aut-not-almost-homogeneous", "accept", "For a=0, LRS Theorem 5.2 gives the exact HKP scope; for a>0, Theorem 2 excludes three-dimensional open orbits.", "PROOF_AUDIT.md section 5; next_version/paper.tex Corollary 3"),
 ("Corollary 4 / corollary-s6aut-blowups", "accept", "HKP Section 1 identifies blow-up isomorphisms with automorphism orbits without using a=0; countable components and measure-zero orbits imply uncountably many classes.", "PROOF_AUDIT.md section 5; next_version/paper.tex Corollary 4"),
 ("Lemma 5 / lemma-s6aut-divisor-vanishing", "accept", "Finite-dimensional stabilization, Krull intersection at a divisor point and irreducible analytic continuation prove the assertion, including singular reduced surfaces.", "PROOF_AUDIT.md section 2; next_version/paper.tex Lemma 5"),
 ("Proposition 6 / proposition-s6aut-horizontal", "revise", "The proof is valid; choose n to kill horizontal Chern torsion first, then a sufficiently large divisible base twist. This preserves the vanishing assertions.", "PROOF_AUDIT.md section 2, complete torsion correction; next_version/paper.tex Proposition 6"),
 ("Remark 7 / remark-s6aut-hopf-sign", "revise", "The Hopf-fibre sign statement also requires only b2=0 and connectedness. If e>0, the rational homology reduction gives the same contradiction.", "PROOF_AUDIT.md sections 1-2; next_version/paper.tex Remark 7"),
 ("Lemma 8 / lemma-s6aut-compact-fixed-point", "revise", "A compact connected complex torus fixing one point acts trivially on any connected reduced complex space; normality and a smooth point are unnecessary.", "PROOF_AUDIT.md section 3, complete elementary proof and adverse controls; next_version/paper.tex Lemma 8"),
 ("Remark 9 / remark-s6aut-two-fibre-components", "accept", "The fixed eigenspace has rational dimension two; the component formula with s=2 gives exactly three components, and flow transport makes smooth fibres isomorphic.", "PROOF_AUDIT.md sections 4-5; next_version/paper.tex Remark 9"),
 ("Equation (1) / equation-s6aut-component-count", "accept", "Alexander duality over Q and the degree-one Leray-Serre exact sequence use invariant dimension, not the full fibre Betti number.", "PROOF_AUDIT.md section 1; AC26 Section 10.5; S6 II Proposition 5.1"),
 ("Uniform anticanonical power on the Hopf branch", "revise", "A fixed positive integer k occurs on uncountably many Hopf fibres; the closed analytic jumping locus must be the whole connected smooth base.", "PROOF_AUDIT.md section 1; next_version/paper.tex proof of Theorem 1"),
 ("HKP Corollary 1.3 comparison", "accept", "The constancy-of-meromorphic-coefficients step needs a=0. S6 II Proposition 23.4 gives 2m+1 fields on combs, including 25 at m=12.", "PROOF_AUDIT.md section 6; CITATIONS.tsv; NUMERICAL_CHECK_OUTPUT.json"),
 ("Bibliography and 2026 constructions", "accept", "Every cited source opened at its used locator; existential constructions are cited as published results, not independently reconstructed in this review.", "CITATIONS.tsv; LITERATURE.md"),
 ("Provenance and title matter", "accept", "Historical authorship/check claims remain historical; this stage's method, model, date and actual changes are explicit, with title and records links preserved.", "REVIEW.md; next_version/paper.tex closing section; next_version/CHANGES.md"),
]
write("VERDICTS.tsv", ["change", "verdict", "reason", "proof_or_evidence"], verdicts)

checks = []
def event(identifier, statement, who, kind, outcome, locator):
    checks.append((identifier, statement, date, who, kind, outcome, locator))

statements = [
 ("T1", "theorem-s6aut-torus", "Full posted proof checked; strengthened b2 hypothesis proved; Hopf uniformity and rational divisor obstruction checked.", "PROOF_AUDIT.md section 1"),
 ("T2", "theorem-s6aut-automorphisms", "Full posted proof checked, including eigenbundle degrees, lifted flow on root normalization and compact period lattices.", "PROOF_AUDIT.md section 4"),
 ("C3", "corollary-s6aut-not-almost-homogeneous", "Both algebraic-dimension cases checked with precisely scoped HKP/LRS input.", "PROOF_AUDIT.md section 5"),
 ("C4", "corollary-s6aut-blowups", "Exceptional-divisor descent and measure-zero orbit argument checked.", "PROOF_AUDIT.md section 5"),
 ("L5", "lemma-s6aut-divisor-vanishing", "Stabilization, Krull intersection and reduced irreducible continuation checked.", "PROOF_AUDIT.md section 2"),
 ("P6", "proposition-s6aut-horizontal", "Full-fibre filtration, uniformity, Gorenstein duality, Pic0 variation and Riemann-Roch checked; torsion choice made explicit.", "PROOF_AUDIT.md section 2"),
 ("R7", "remark-s6aut-hopf-sign", "b2-only formulation proved by contradiction using positive Euler reduction.", "PROOF_AUDIT.md sections 1-2"),
 ("L8", "lemma-s6aut-compact-fixed-point", "Elementary proof on connected reduced spaces written and checked, with negative controls.", "PROOF_AUDIT.md section 3"),
 ("R9", "remark-s6aut-two-fibre-components", "Fixed-space rank and total component count checked.", "PROOF_AUDIT.md section 5"),
 ("E1", "equation-s6aut-component-count", "Rational exact sequences checked; no integral coinvariant-freeness claim used.", "PROOF_AUDIT.md section 1"),
]
for short, statement, outcome, locator in statements:
    event("S2-AUT-"+short, statement, reviewer, "targeted proof check", outcome, locator)
event("S2-AUT-SEP-BETTI", "theorem-s6aut-torus/Betti reduction", separate, "independent re-proof", "Statement-first derivation of b1=b3=0,e=2 from b2=0,e>0; this is a subargument, not the whole theorem.", "PROOF_AUDIT.md section 1; separate-worker messages")
event("S2-AUT-SEP-COUNT", "equation-s6aut-component-count", separate, "independent re-proof", "Statement-first reconstruction of the component-count argument; moving-base critical-value reduction also recovered.", "PROOF_AUDIT.md sections 1,4; separate-worker messages")
event("S2-AUT-SEP-T1", "theorem-s6aut-torus", separate, "targeted proof check", "Checked that b2 strengthening uses no integral torsion vanishing, including the final horizontal divisor restriction.", "PROOF_AUDIT.md section 1; separate-worker messages")
event("S2-AUT-SEP-T2", "theorem-s6aut-automorphisms", separate, "targeted proof check", "After partial statement-first reconstruction, read and checked the eigenbundle proof; no complete independent re-proof claimed.", "PROOF_AUDIT.md section 4; separate-worker messages")
event("S2-AUT-SEP-L8", "lemma-s6aut-compact-fixed-point", separate, "targeted proof check", "Checked the complete compactness/local-coordinate argument and compactness/connectedness controls before finalization.", "PROOF_AUDIT.md section 3; separate-worker messages")
event("S2-AUT-SEP-P6", "proposition-s6aut-horizontal/torsion twists", separate, "targeted proof check", "Confirmed the order: first kill torsion in n, then take a sufficiently large divisible a so vanishing persists.", "PROOF_AUDIT.md section 2; separate-worker messages")
event("S2-AUT-COMP", "Riemann-Roch; Betti reduction; eigenvalue orders; endpoint degrees; comb count", reviewer, "computation or formal certificate", "Finite computations PASS, not a formal certificate; rerun in a clean directory and exact JSON output compared.", "code/check_aut_numerics.py; NUMERICAL_CHECK_OUTPUT.json; BUILD_AND_VISUAL_QA.json")
event("S2-AUT-HKP", "HKP Corollary 1.3 without a=0", reviewer, "refuted, with the refined statement's id", "Checked comparison: unrestricted h0<=2 fails on cited m=12 comb; refined a=0 statement is LRS Corollary 5.3.", "PROOF_AUDIT.md section 6; S6 II Propositions 23.4 and 31.5")
event("S2-AUT-CITES", "cited inputs", reviewer, "used and rechecked in this run", "All bibliography sources opened at their used locators; no assertion of a whole-paper re-proof of the external sources.", "CITATIONS.tsv; LITERATURE.md")
event("S2-AUT-BUILD", "next_version/paper.pdf", reviewer, "used and rechecked in this run", "Clean three-pass build: seven pages, zero overfull boxes, zero undefined references; all seven pages visually inspected.", "BUILD_AND_VISUAL_QA.json; next_version/BUILD.md")
write("CHECK_EVENTS.tsv", ["check_id","statement_id","date","who","type","outcome","evidence"], checks)

sources = [
 ("AC26", "Claude and L. Alpoge", "The (3,4,infinity) modular family of 2-tori, completed at its three special points, is a complex structure on S6", "https://alpo.ge/s6.pdf", "283bba102dd1d5dc346af81b28145bdaaea6654398d5032e76e97bafb9a858f2", "PDF; 1113315 bytes", "front theorem (PDF p2); Sections 10.4-10.5, printed pp89-91, Lemma 10.7", "Existence and torus-fibration context; exact nonnormal-cotangent obstruction; monodromy component formula", "verified at cited locators; construction used as background, not independently rebuilt"),
 ("CDP98", "F. Campana; J.-P. Demailly; T. Peternell", "The algebraic dimension of compact complex threefolds with vanishing second Betti number", "https://arxiv.org/src/math/9607215v1", "037a42ab25bd626a08dc03f14f6e44234ae77c58cbc8ff2643594dc542ab2653", "arXiv source download; 14891 bytes", "Introduction, Main Theorem and corollary; Section 5 surface discussion; source lines180-224", "Historical scope and prior surface-fibration programme; the obsolete universal Euler assertion is not used as true", "verified attribution and scope; known false statement not a proof input"),
 ("CDP20", "F. Campana; J.-P. Demailly; T. Peternell", "The algebraic dimension of compact complex threefolds with vanishing second Betti number", "https://arxiv.org/src/1904.11179v2", "b25266219c94644b3ad08060d08e9905aee04e974ef9313f65a413ab5d879102", "arXiv source download; 17886 bytes", "Theorem 2.1 (MT1); Theorem 2.2 (MT2); Corollary 2.3; Section 5; Section 7 p692 reduction to (11)", "Nonholomorphic-map vanishing only; distinction from failed holomorphic-fibration obstruction", "verified at cited locators; Theorem 2.2 and Corollary 2.3 not used as valid obstructions"),
 ("Engel", "P. Engel", "Complex structures on S6", "https://arxiv.org/src/2609.38442v1", "0cb4ea056de248d741e0afd47b63eb21b5b521d3f26e8acfe3c441574d92d14a", "arXiv source archive; 335035 bytes", "Theorem 4.1 (main-thm), S6.tex lines882-909; Introduction torus fibration and Sections2-3", "2026 existence and torus-fibration context", "verified at cited scope; whole construction not independently reproduced"),
 ("HKP", "A. T. Huckleberry; S. Kebekus; T. Peternell", "Group actions on S6 and complex structures on P3", "https://arxiv.org/src/math/9812076v1", "fe28bedb0861bae2964dcf0606c4dbf3e97af1127c5f857837180fa5265d3024", "arXiv source download; 22307 bytes", "Section1 Theorem1.1, blow-up comparison before Corollary1.2, proof of Corollary1.3; Section2.2 meromorphic-functions assumption", "Nonhomogeneity for a=0; blow-ups and orbit equivalence; precise failure of unrestricted vector-field bound", "verified at cited locators; a=0 scope enforced"),
 ("LRS", "C. Lehn; S. Rollenske; C. Schinko", "The complex geometry of a hypothetical complex structure on S6", "https://arxiv.org/src/1912.09719v1", "26bb6e4d3ca743eaa9acd0c4a692ca84c860d224a372bb62a576a8ccdf8751e2", "revised arXiv source download; 25792 bytes", "Theorem3.1; Section5 Theorem5.2 (thm: almost_homogeneous), Corollary5.3 and Section5.2", "Nonholomorphic-map comparison and exact a=0 nonhomogeneity/vector-field scope", "verified at cited locators"),
 ("LR", "W. Liu; S. Rollenske", "Yet another family of complex structures on S6", "https://arxiv.org/src/2609.33826v2", "8ae2daeaebf5c61112fb5d44485ab19dd0dc036ade6f479ebfbb46e9357cf8f0", "arXiv source archive; 33929 bytes", "Theorem5.1 (thm: main), S6_arxiv.tex lines1702-1724; construction of Y(u)->P1", "2026 existence and torus-fibration context", "verified at cited scope; whole construction not independently reproduced"),
 ("S6II", "GPT-6 Astra (OpenAI), ChatGPT Pro mode; series provenance in source", "The (3,4,infinity) family of complex six-spheres. II. Torus-fibred threefolds and the sign theorem", "hexagon:2612.00159v1; attached REVIEW_LETTERS/S6/E_S6_II/ours/paper.tex", "5443245af31f36802110f565a59d00b53fbb36316c3fa7bed510807293712744", "attached TeX; 3311209 bytes", "Theorem A; Prop5.1 tag01G0 p32; Prop6.1 p42; Prop6.18 tag01F6 p62; Prop21.3 p314; Prop23.4 p331; Prop25.4 p343; Prop25.5 p344; Prop31.5 p382", "Fibre classification, trivial-monodromy sign, component count, horizontal-divisor proof and comb tangent calculation", "used locators and hypotheses rechecked; numbering confirmed by fresh aux, not whole 787-page verification"),
 ("ViaCombs", "J. Viaclovsky", "Combs and complex structures on the six-sphere", "https://arxiv.org/src/2610.10451v1", "788f0daa98527707e329f9a887e908cff82fc95c61d49d0a898dc366aab617cc", "arXiv source archive; 42192 bytes", "Theorem1.1, Viaclovsky_Comb_S6_Draft_October_7_2026.tex lines236-250", "Existence of comb families for m>=12; tangent h0 is cited separately from S6II Prop23.4", "verified at cited scope; tangent formula not misattributed to this theorem"),
 ("ViaTwo", "J. Viaclovsky", "A two-parameter family of complex structures on S6", "https://arxiv.org/src/2609.33785v1", "e35a25d4c061a007c8c1b077e1a7693937f47978a132f983af89a51078b022b7", "arXiv source archive; 25106 bytes", "Theorem1.1 (main), Viaclovsky_S6_September_26_2026.tex around line256", "2026 existence and torus-fibration context", "verified at cited scope; whole construction not independently reproduced"),
]
write("CITATIONS.tsv", ["key","authors","title","identifier_or_url","sha256","retrieved_object","locator","use","status","date_opened"], [row+(date,) for row in sources])
print(f"Wrote {len(verdicts)} verdicts, {len(checks)} check events and {len(sources)} citation records")

#!/usr/bin/env python3
"""Paper VI clause comparison. Does not change central identity tables."""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
D = ROOT / 'deliverables'
A = D / 'records/sa23_audit'
C = ROOT / 'work/ledger_cache'
P = 'paper/VOL_III_D_SCHEMES_06_power_series.tex'
paper_text = (D / P).read_text()
sha = hashlib.sha256(paper_text.encode()).hexdigest()
source = {r['eid']: r for r in map(json.loads, (C / 'VOL_III_D_SCHEMES_source_records.jsonl').read_text().splitlines())}
ACTOR = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed by the runtime; worker /root/sa23_audit'

TA = 'theorem-characteristic-zero-power-series-obstruction'
TB = 'theorem-positive-characteristic-power-series-criterion'
RET = 'lemma-formal-smoothness-retract'
SEP = 'lemma-projective-module-principal-separation'
COEF = 'proposition-coefficient-map-nonsplitting'
REL = 'corollary-relative-formal-smoothness-obstruction'
COMP = 'example-direct-sum-completion-vector'
INF = 'proposition-infinite-coefficient-differentials'
EXP = 'lemma-formal-exponential-transcendence'
FROB = 'lemma-frobenius-coefficient-obstruction'
ADJ = 'lemma-coefficient-field-lift-adjustment'
IMPF = 'corollary-imperfect-base-relative-basis-counterexample'
ZERO = 'proposition-zero-variable-boundary'

DATA = [
 ('E:RESEARCH_SA23:SA23-A-01', RET + '; known Stacks031J clause in section3', 'both clauses retained across a cited result and one unit; no whole same', 'The old lemma combines projectivity of ordinary differentials and inheritance of formal smoothness by an algebra retract. The new retract unit is exactly the latter proper clause. Stacks031J supplies the former proper clause, not the whole old lemma. No duplicate proof of the known general projectivity theorem is extracted.'),
 ('E:RESEARCH_SA23:SA23-A-02', SEP, 'same full statement', 'The ring is arbitrary, t is arbitrary, the ring is t-adically separated, and projective modules need not be finitely generated. The complete old statement and proof were read.'),
 ('E:RESEARCH_SA23:SA23-A-03', EXP, 'same full statement', 'Both statements assert transcendence of the formal exponential over K(t) for every characteristic-zero field K. The minimal-polynomial differentiation proof is retained.'),
 ('E:RESEARCH_SA23:SA23-A-04', TA, 'same full statement', 'The fields k subset K are arbitrary in characteristic zero and n>=1. Ordinary differentials are nonprojective, hence nonfree, and discrete formal smoothness fails. The old explicitly named Q[[t]] and finite-dimensional coefficient cases are proper instances of the same quantified assertion; the new text keeps the Q example and expressly has no finiteness restriction.'),
 ('E:RESEARCH_SA23:SA23-A-05', TA + ';' + ZERO, 'both interpretation clauses covered; no whole same', 'The indexed CSV remark distinguishes positive dimension from an uncertain sign that might include dimension zero. Current A proves the positive-dimensional assertion, while the separate known boundary proposition handles n=0 in all characteristics. The earlier visual-reading event remains historical; this worker has read the current transcription, not freshly resolved the doubtful ink.'),
 ('E:RESEARCH_SA23:SA23-A-06', INF, 'same full statement', 'Any characteristic, arbitrary field extension, infinitely dimensional coefficient differential space, and every positive number of variables. The split-free-embedding proof and reduction modulo the maximal ideal were read. This statement is not substituted for coefficient-map nonsplitting.'),
 ('E:RESEARCH_SA23:SA23-A-07', FROB, 'same full statement', 'The exact hypothesis is infinite [kK^p:K^p], not merely infinite [K:K^p]. The conclusion is a nonzero element in every t-power of the ordinary module for one variable. Both compositum containments and nonvanishing detection were checked.'),
 ('E:RESEARCH_SA23:SA23-A-08', TB, 'classification clause exact; basis existence made explicit; conservatively no whole same', 'Both have the exact discrete criterion K/k separable and finite absolute p-degree, for n>=1. The old displayed basis clause is conditional on an absolute p-basis of k extending to one of K; the new theorem explicitly asserts that extension under the criterion and gives the same differential basis. Its proof now transparently deduces the relative classification from Tanimoto1984 Theorem3.2 using the separate finite coefficient splitting and lift-adjustment lemma. Record a sharpening for the newly explicit basis-existence clause, not an unqualified identity or newness claim.'),
 ('E:RESEARCH_SA23:SA23-A-09', IMPF, 'same mathematical clauses after explicit p-basis-failure sentence', 'The same infinite rational function field over F_p has empty relative p-basis over itself, but no positive-dimensional power-series algebra is discretely formally smooth. The source also says adjoining the variables does not give a relative p-basis. Current proof explicitly detects this with the nonzero differential killed by all coordinate partial derivatives. Over a perfect base all extensions are separable, so removing the redundant old separability qualification changes no scope; the current iff retains the infinite-case negative assertion.'),
 ('E:grothendieck-cote22:scan022', TB + ';' + IMPF, 'revised source contains several clauses; no whole theorem identity', 'The full scan transcription contains a broad adic-to-discrete question, an initial perfect-base setting, a later inserted separable-extension setting, canceled alternatives, and an active finite-relative-p-basis construction. The perfect-base branch is valid; the arbitrary imperfect-base extension is refuted. The canceled finite-absolute-degree attempt is preserved as canceled text. Neither theorem is equated with the full leaf.'),
 ('E:DOSSIER_EGA_SGA:C-SA23-ega-020', 'known adic background only', 'different topology; not a discrete theorem', 'The local Noetherian adic criterion uses flatness and geometric regularity of the closed fibre. Its usual-topology formal smoothness is not discrete formal smoothness. P6 uses the distinction but does not replace this entire criterion with Theorem A or B.'),
 ('E:DOSSIER_EGA_SGA:C-SA23-ega-021', TA + ';' + TB, 'specified power-series branches settled; larger programme retained', 'The full question includes complete Noetherian local algebras and localizations of flat Noetherian maps. A negates the unrestricted implication and settles all characteristic-zero power-series examples. B gives the exact positive-characteristic power-series classification. No characterization of all topologically formally smooth Noetherian algebras is claimed.'),
 ('E:DOSSIER_EGA_SGA:C-SA23-ega-022', TB + ';' + IMPF, 'original assertion refuted in one branch; corrected branches covered', 'The full record preserves an overbroad modern_statement and a subsequently corrected statement/fate. The correction distinguishes perfect bases from arbitrary imperfect separable extensions. Preserve these source-versus-reconstruction fields rather than silently identifying the old false assertion with the new corollary. Tanimoto is current primary credit; the inherited priority-search status remains a historical record.'),
 ('E:DOSSIER_EGA_SGA:C-SA23-ega-023', COEF, 'sharpens the exact nonsplitting assertion', 'For infinite-dimensional Omega(K/k) and n>0 the old assertion is no A-linear left inverse. The new result adds injectivity for all coefficient extensions and the finite-dimensional positive direction, giving an iff. The source comments connecting A06 to nonsplitting are not used as a logical implication. The direct finite-support proof supplies the required result.'),
 ('E:DOSSIER_EGA_SGA:C-SA23-ega-024', 'outside P6', 'separate openness question', 'The complete statement concerns openness of geometrically regular fibres for Noetherian maps and the finite-presentation distinction. The power-series results do not settle this claim or its infinite-cusp counterexample variants.'),
 ('E:DOSSIER_EGA_SGA:MP-SA23-031', 'outside P6', 'separate Cohen-lifting programme', 'The full source problem asks for Cohen/lifting hypotheses beyond the separable-residue setting. A power-series algebra retract forces separability in the present discrete criterion, but this does not solve the larger adic Cohen-algebra programme.'),
 ('E:DOSSIER_EGA_SGA:MP-SA23-032', TA + ';' + TB, 'power-series branches covered; no whole problem closure', 'Historical alias MP-SA23-ega-06. The broad question includes usual-topology formally smooth complete local algebras and relative flat Noetherian maps. P6 supplies exact power-series answers and a counterexample to the unrestricted implication, not a classification of the full programme.'),
 ('E:DOSSIER_EGA_SGA:MP-SA23-033', 'outside P6', 'separate regular-locus openness programme', 'The source asks for openness of geometrically regular fibres with exact goodness and finiteness assumptions. No such openness criterion is asserted in P6.'),
 ('E:DOSSIER_EGA_SGA:MP-SA23-034', 'outside P6', 'separate flat-locus question', 'The full source concerns openness of a flat locus for Noetherian maps without finite presentation and is related to the later A10/A12 Frobenius examples. It is not the discrete power-series criterion.'),
 ('E:DOSSIER_EGA_SGA:MP-SA23-035', COEF + ';' + REL, 'coefficient-selection mathematical gate closed by direct proof', 'Historical alias MP-SA23-ega-09. The requested missing choice is supplied by recursively avoiding the finite support of D(t) and previous da, and choosing distinct coordinates detected by coefficient differentials. The precise uncertain superscript on scan025 remains a transcription issue; no ink choice is needed for the valid proof. The separate square-zero corollary also realizes the relative-to-k lifting failure stated on scan024.'),
 ('E:DOSSIER_EGA_SGA:SA23-104', TA + ';' + TB, 'one branch of four-question omnibus covered', 'The item combines universal regularity and usual-topology smoothness, adic-to-discrete smoothness, and two openness questions. Only the power-series branch of the second question is classified here. The other branches remain separate identities and gates.'),
 ('E:DOSSIER_EGA_SGA:SA23-133', 'background only', 'different local adic criterion', 'The draft local formal/geometric-regularity comparison has its own finite-radicial and maximal-ideal qualifications. These are not hypotheses of the discrete coefficient-field result and are not removed by P6.'),
 ('E:DOSSIER_EGA_SGA:SA23-134', 'outside P6', 'universal regularity question retained', 'The full scan020 question concerns universal regularity and formal smoothness for usual local topologies, with a relative local-map flatness qualification. It is not wholly answered by the discrete power-series classification.'),
 ('E:DOSSIER_EGA_SGA:SA23-135', TA + ';' + TB, 'power-series subquestion settled; broad implication refuted', 'The general usual-to-discrete hope is refuted by the complete regular characteristic-zero power-series example. The dimension-qualified characteristic-zero prediction and exact characteristic-p power-series cases are covered; the item remains a broader question identity.'),
 ('E:DOSSIER_EGA_SGA:SA23-136', 'outside P6', 'geometrically regular-fibre openness retained', 'The good-ring predicate and arbitrary Noetherian flat-map scope are not defined or settled by the two discrete formal-smoothness theorems.'),
 ('E:DOSSIER_EGA_SGA:SA23-137', 'outside P6', 'localization and openness scope retained', 'A field-base localization assertion and the larger relative openness question are distinct from the coefficient-map power-series results. No automatic same or solved link is made.'),
 ('E:DOSSIER_EGA_SGA:SA23-139', TB + ';' + IMPF, 'perfect branch valid; imperfect extension refuted', 'The finite-relative-p-basis claim on the revised scan022 must retain its drafting layers. Finite absolute degree gives the correct arbitrary separable-base construction; the empty-relative-basis example refutes the unrestricted inserted extension.'),
 ('E:DOSSIER_EGA_SGA:SA23-140', COEF + ';' + REL + ';' + INF, 'nonsplitting strengthened; separate related lifting and nonprojectivity clauses', 'The exact archival obstruction is the coefficient map lacking a retraction. The new coefficient proposition strengthens it to injectivity plus splitting iff finite dimension. The relative square-zero lifting failure is proved separately, and the nonprojectivity unit has its own split-free-embedding proof. The earlier-run explanatory claim is not attributed verbatim to the manuscript.'),
 ('E:DOSSIER_EGA_SGA:SA23-141', COMP, 'same contextual mathematical construction', 'In the power-series context of scan025, the vector (t^n) lies in the t-adic completion of a countable direct sum but not in that direct sum. Both the Cauchy partial-sum argument and finite-support exclusion appear explicitly in the new example. This is not a synonym for A06.'),
 ('E:DOSSIER_EGA_SGA:SA23-142', TA, 'strictly broader result supplies the named Q example', 'The old item supplies the Q[[t]]/Q counterexample through a fibre-rank argument. The new theorem proves all positive-dimensional power-series cases over all characteristic-zero coefficient-field extensions and nonprojectivity, with a different explicit exponential witness. Preserve the original special-case identity rather than equating whole statements.'),
 ('E:DOSSIER_EGA_SGA:SA23-109', 'ordinary/completed differential distinction in introduction', 'contextual distinction only; broader margin not settled', 'The source margin asks about finiteness of separated differentials and applicability of regularity/singular-locus criteria to formal series. P6 distinguishes ordinary and completed modules and cites EGA21.9.3, but does not settle the original complete margin or its openness assumptions.'),
 ('E:DOSSIER_EGA_SGA:D11-10006', 'cote22 context; Theorems A/B and coefficient section', 'packet-level overview; only specified clauses covered', 'The full item is an overview of cote22 scans017–030, not one theorem. P6 covers the explicitly isolated power-series and differential-coefficient discussion. Do not mark all the other local algebra, comparison and drafting questions settled.'),
]

EXCLUDED = [
 ('E:DOSSIER_EGA_SGA:SA23-19', 'Unrelated cote2 subgroup-induction assertion C3 subset S3. Bare SA23-19 in the sweep3 power-series note is a different local identifier.'),
 ('E:DOSSIER_EGA_SGA:C-SA23-root-019', 'The corresponding cote2 induction claim, not the power-series note.'),
 ('E:DOSSIER_EGA_SGA:C-SA23-root-019R', 'The finite-group Mackey-formula refinement, not the power-series note.'),
 ('E:DOSSIER_EGA_SGA:SA23-145', 'Reports errors in an absent earlier comparison edition around EGA0.20.5/20.7. Current archive nonsplitting does not verify the missing edition or those reported corrections.'),
 ('E:DOSSIER_EGA_SGA:SA23-166', 'Packet page-count and extent record. No mathematical theorem is represented.'),
 ('E:DOSSIER_EGA_SGA:SA23-167', 'Different pagination and source-witness documentary record, not a mathematical duplicate.'),
 ('E:DOSSIER_EGA_SGA:SA23-169', 'Historical review/provenance limits, not a newly proved statement or current check event.'),
 ('E:DOSSIER_EGA_SGA:C-SA23-ega-005', 'Fraction-field separability in analytically integral/local power-series situations; not the discrete lifting classification.'),
 ('E:DOSSIER_EGA_SGA:C-SA23-ega-017', 'Theorem4.6 source-versus-comparison-algebra error and flatness/Cohen comparison, outside this discrete power-series packet.'),
 ('E:DOSSIER_EGA_SGA:C-SA23-ega-032', 'Topological exponential/logarithm identities and a noncommutative/complete-topological correction; the exponential transcendence lemma does not cover this assertion.'),
 ('E:DOSSIER_EGA_SGA:C-SA23-ega-095', 'Formal deformation of abelian schemes and Oort prorepresentability. The relevant topology and moduli functor are different.'),
 ('E:DOSSIER_EGA_SGA:MP-SA23-029', 'Margins about formal-series regular-locus and Hopf applications retain their own finiteness and connectedness qualifications; not the scan022–025 discrete question.'),
 ('E:DOSSIER_EGA_SGA:SA23-160', 'Formal power-series description of a complete dual enveloping algebra in characteristic zero, not formal smoothness in the discrete topology.'),
]

def write(path, rows):
    with path.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

rows = []
for eid, target, relation, note in DATA:
    r = source[eid]
    m = r.get('metadata', {})
    def loc(x):
        return f"source/{x['path']}:{x['first']}-{x['last']}" if x.get('path') else ''
    rows.append(dict(existing_id=eid, source_kind=r['kind'], source_statement=r['statement_text'],
        statement_at=loc(r.get('physical_statement', {})) or m.get('place', ''),
        proof_at=loc(r.get('physical_proof', {})) or m.get('proof', ''),
        ledger_at=f"source/{r['ledger_file']}:{r['ledger_first_line']}-{r['ledger_last_line']}",
        aliases=m.get('ids', ''), target_coverage=target, relation=relation, comparison=note,
        paper_sha256=sha, reviewer=ACTOR, date='2026-11-29'))
write(A / 'VOL_III_D_SCHEMES_paper06_identity_map.tsv', rows)
write(A / 'VOL_III_D_SCHEMES_paper06_related_exclusions.tsv', [dict(existing_id=e, reason=n, full_available_statement=source[e]['statement_text']) for e,n in EXCLUDED])

occurrences = [
 dict(qualified_occurrence='sweep3/SA23/SA23-19 (H0D7)', source='source/notes/sweep3/SA23/readings/C_22_23_26_161-5.md:69-85',
      role='Primary note occurrence: coefficient-map nonsplitting and discrete formal-smoothness discussion',
      canonical_id='No matching E:RESEARCH_SA23:SA23-19 in the attached ENTRIES; do not substitute the unrelated DOSSIER_EGA_SGA:SA23-19',
      covered_by=COEF+';'+REL+';'+INF+';'+TA+';'+TB,
      comparison='Read in full; note-level identifier preserved with file/run qualifier. No whole-theorem equivalence invented.'),
 dict(qualified_occurrence='RESEARCH_SA23 CHECK_EVENTS target SA23-19', source='source/returns/RESEARCH_SA23/RESEARCH_SA23/CHECK_EVENTS.tsv:396',
      role='Historical check target; corroborated by notes/root_CHECK_EVENTS.tsv:25 and sweep3/SA23/DEPENDS.tsv:3',
      canonical_id='Historical target string retained as a local check reference', covered_by='current explicit checks, when made, are separate events',
      comparison='The old execution/check event is not represented as newly rerun or assigned to the cote2 dossier item.'),
]
write(A / 'VOL_III_D_SCHEMES_paper06_note_occurrences.tsv', occurrences)
summary = dict(identities=len(rows), core_research_identities=9, exclusions=len(EXCLUDED), qualified_note_occurrences=len(occurrences),
               manuscript_sha256=sha, current_status='coverage audit only; 14 units planned; no P6 central integration',
               whole_same_candidates=['SA23-A-02','SA23-A-03','SA23-A-04','SA23-A-06','SA23-A-07','SA23-A-09','SA23-141 (contextual completion example)'],
               date='2026-11-29')
(A / 'VOL_III_D_SCHEMES_paper06_identity_summary.json').write_text(json.dumps(summary, indent=2)+'\n')
print(json.dumps(summary, indent=2))

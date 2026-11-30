#!/usr/bin/env python3
"""Paper VIII full-clause source reconciliation; no central-table mutations."""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
D = ROOT / 'deliverables'
OUT = D / 'records/sa23_audit'
CACHE = ROOT / 'work/ledger_cache'
PAPER = 'paper/VOL_III_D_SCHEMES_08_nonopen_loci.tex'
paper_sha = hashlib.sha256((D / PAPER).read_bytes()).hexdigest()
source = {r['eid']: r for r in map(json.loads, (CACHE / 'VOL_III_D_SCHEMES_source_records.jsonl').read_text().splitlines())}
source.update({r['eid']: r for r in map(json.loads, (CACHE / 'paper08_full_ledger_candidates.jsonl').read_text().splitlines())})
ACTOR = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed by the runtime; worker /root/sa23_audit'
TA = 'theorem-nonopen-formally-smooth-fibre-locus'
TB = 'theorem-nonopen-frobenius-flat-locus'
NORM = 'lemma-cusp-algebraic-scalar-descent'
CUSP = 'proposition-hochster-cusp-construction'
OBST = 'lemma-cusp-lifting-and-frobenius-obstructions'
GEN = 'proposition-flat-and-field-smooth-generization'
REPAIR = 'proposition-finite-presentation-openness-repairs'

DATA = [
 ('E:RESEARCH_SA23:SA23-A-10', CUSP, 'stronger stated conclusion; no whole same', 'The arbitrary coefficient field, exact monomial localization, complete list of maximal ideals, local cusp descriptions, dimension and regular locus agree. The new proposition additionally states that every nonempty open contains all but finitely many maximal ideals. That fact was proved in the old proof but was not part of its displayed statement. The construction is credited as known, with the algebraically closed theorem read through Datta–Murayama and the scalar-descent deduction separately proved.'),
 ('E:RESEARCH_SA23:SA23-A-11', TA + ';' + OBST + '(i)', 'old full statement is a proper clause of the stronger new theorem; no whole same', 'The prime-field flat map and exact maximal-adic formally smooth locus agree. The new theorem additionally states the exact discrete-formal-smoothness locus and absence of a nonempty open subset. The old proof already mentioned the discrete failure, but that proof sentence is not silently promoted into its displayed statement. The explicit square-zero cusp test is now a separate lemma and works over every field extension L/k.'),
 ('E:RESEARCH_SA23:SA23-A-12', TB + ', flat-locus clause;' + OBST + '(ii)', 'old full statement is one exact proper clause; no whole same', 'The same first absolute Frobenius of the same prime-field cusp ring has target flat locus {0}, which contains no nonempty open. The new theorem separately adds A=F_R(R) contained in B=R, both Noetherian domains, with field generic fibre. This additional domain formulation is not part of A12. The elementary relation proof works for every positive-characteristic coefficient field, but the main theorem retains its stated prime-field scope.'),
 ('E:RESEARCH_SA23:SA23-A-13', REPAIR, 'same mathematical statement with an explicitly equivalent fibre formulation', 'Both statements allow arbitrary base rings and assume finite presentation; the geometrically regular fibre/smooth locus assertion additionally assumes flatness. No Noetherian hypothesis is added. The new final sentence uses the equivalent maximal-adic formal-smoothness condition for the Noetherian local rings of the finite-type fibres, by07EL and038U. This is known background, not a new general openness theorem.'),
 ('E:DOSSIER_EGA_SGA:C-SA23-ega-024', TA + ';' + GEN + ', field-base clause;' + REPAIR, 'unrestricted clause refuted; known repairs and field-base localization supplied; broader qualification retained', 'The record combines a flat-Noetherian-map openness question, localization discussion, the undefined good-rings qualification and a suggested resolution route. A refutes the unrestricted openness assertion. The finite-presentation theorem supplies a distinct known positive repair. Only the precise field-base generalization assertion is proved; no unspecified good-rings class or general relative formulation is silently substituted.'),
 ('E:DOSSIER_EGA_SGA:C-SA23-ega-025', TB + ';' + REPAIR + ', first assertion', 'unrestricted flat-locus assertion refuted; finite-presentation repair separate', 'The full record asks about arbitrary homomorphisms of Noetherian rings and discusses a possible generic-flatness reduction. B answers the literal unrestricted question negatively and also gives the field-generic-fibre domain counterexample. Known finite-presentation openness is retained. The source’s proposed logical equivalence is not itself proved by presenting a counterexample. Historical Kunz/Brodmann–Rotthaus/Nishimura mentions are not new primary-source openings.'),
 ('E:DOSSIER_EGA_SGA:MP-SA23-033', TA + ';' + GEN + ', field-base clause;' + REPAIR, 'compound authorial programme clause-covered; not wholly settled', 'Historical witness MP-SA23-ega-07 is preserved. The precise unrestricted question is answered negatively; field-base generalization and finite-presentation positivity are supplied. The good-rings assumption is not a defined mathematical class in the page, and the broader relative/localization and resolution programme is not marked completely settled. Exact question identity Q:dossier-ega-sga-mp-sa23-033 is only partly addressed.'),
 ('E:DOSSIER_EGA_SGA:MP-SA23-034', TB, 'literal unrestricted question answered negatively; no same link to a question', 'Historical witness MP-SA23-ega-08 is preserved. Q:dossier-ega-sga-mp-sa23-034 asks precisely whether an arbitrary homomorphism of Noetherian rings has open flat locus; B provides a counterexample. Its additional field-generic-fibre clause also refutes the page’s proposed universal generic-flat-open assertion. No finite presentation is claimed for the example.'),
 ('E:DOSSIER_EGA_SGA:SA23-104', TA + ';' + TB + ';' + GEN + '; known07EL; PapersVI–VII separate clauses', 'four-question omnibus only clause-covered; no whole same or whole settlement', 'The item combines local formal smoothness versus geometric regularity, discrete versus adic topology, smooth-fibre openness/localization and flat-locus openness. PaperVIII treats the two unrestricted loci, field-base localization and known local criterion. PaperVI treats exact power-series discrete scope and PaperVII the known local-map criterion. The aggregate is not a single theorem identical to any of those units, and unspecified broader formulations remain qualified.'),
 ('E:DOSSIER_EGA_SGA:SA23-136', TA + ';' + REPAIR, 'unrestricted openness clause refuted; qualified programme not replaced', 'The question concerns flat maps of Noetherian rings and mentions good rings/characteristic-zero resolution. A gives the exact characteristic-p negative example for the unrestricted quantifiers. This does not refute a specifically formulated excellent or finite-type hypothesis, which the archive does not define here.'),
 ('E:DOSSIER_EGA_SGA:SA23-137', GEN + ', field-base assertion', 'full precise field-base mathematical clause supplied; broader relative reading retained', 'Geometric regularity of a Noetherian k-algebra localizes because finite field extensions commute with localization and regular rings localize.07EL gives the maximal-adic formal-smoothness formulation. The chapter-number reading IV2.10.1 versus IV2.40.1 is documentary ambiguity, not a new theorem. This statement does not assert openness or solve arbitrary relative fibre generalization questions.'),
 ('E:DOSSIER_EGA_SGA:SA23-138', TB + ', domain inclusion and field-generic-fibre clause', 'both universal existence/openness assertions refuted; proposed reduction not independently proved', 'The page strengthens its flat-locus question to inclusions of quotient domains with field generic fibre and asks for a nonempty flat open. With A=F_R(R), B=R, localizing all nonzero pth powers inverts every nonzero element of R, so B tensor_A Frac(A)=Frac(R). The locus is still {0} and has no nonempty open. This meets the full extra hypotheses without assuming a finite field extension. The assertion that the two universal statements are logically equivalent is not inferred from their both being false.'),
 ('E:DOSSIER_EGA_SGA:C-SA23-ega-020', 'Known07EL field-base comparison; known07NQ local-map comparison in PaperVII', 'known field-base branch restated; broader local-map identity retained separately', 'The entire record states the local Noetherian equivalence of maximal-adic formal smoothness with flatness and geometrically regular closed fibre.07EL is its field-base specialization;07NQ is a valid indirect source for the old A11 proof, not an erroneous theorem. Neither source equates discrete formal smoothness with the adic notion.'),
 ('E:DOSSIER_EGA_SGA:SA23-134', 'Known07EL field-base criterion; known07NQ for the bracketed local-map extension', 'known local question positively answered; no new theorem identity', 'The precise field-base question is answered by07EL; the source’s bracketed local-map extension needs flatness and is covered by07NQ. PaperVIII uses this background without claiming to settle every ordinary-versus-discrete topology question on scan020.'),
 ('E:DOSSIER_EGA_SGA:D11-10006', 'Cote22 scans020–021 clause of the documentary packet', 'proper topic coverage of an omnibus packet only', 'This item covers scans017–030, including the end of the Cohen draft, differentials and reused divisor/idèle leaves. PaperVIII concerns only its open-locus questions on020–021. The complete packet is not merged with either theorem or marked wholly solved.'),
 ('E:DOSSIER_EGA_SGA:ref-D11_Stacks0399', REPAIR + ', first assertion; background citation0399/00RC', 'bibliographic source identity retained; theorem input only', 'The full reference identifies openness for a locally finitely presented morphism and locally finitely presented module. Its affine case with M=B is the exact input to the first repair. It does not imply openness for arbitrary Noetherian homomorphisms and is not the whole combined repair proposition.'),
 ('E:DOSSIER_EGA_SGA:ref-MO500040', 'Credit paragraph for the known negative flat-locus phenomenon', 'source application credit; distinct example and no whole theorem same', 'The live question and Murayama answer were opened in this run. The current title is Openness of flat locus in morphisms of local Noetherian rings; the answer is dated13October2025. It uses a two-dimensional local domain and Kunz, whereas this paper uses Hochster’s one-dimensional global cusp domain. The answer is primary for that application, not a fresh opening of the original Brodmann–Rotthaus, Nishimura or Kunz papers.'),
]

def write(path, data):
    with path.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(data[0]), delimiter='\t', lineterminator='\n')
        w.writeheader(); w.writerows(data)

rows = []
for eid, coverage, relation, comparison in DATA:
    r = source[eid]; m = r.get('metadata', {})
    def loc(x):
        return f"source/{x['path']}:{x['first']}-{x['last']}" if x.get('path') else ''
    rows.append(dict(existing_id=eid, source_kind=r['kind'], source_statement=r['statement_text'],
        statement_at=loc(r.get('physical_statement', {})) or m.get('place', ''),
        proof_at=loc(r.get('physical_proof', {})) or m.get('proof', ''),
        ledger_at=f"source/{r['ledger_file']}:{r['ledger_first_line']}-{r['ledger_last_line']}",
        aliases=m.get('ids', ''), question_ids=m.get('questions', ''),
        target_coverage=coverage, relation=relation, comparison=comparison,
        paper_sha256=paper_sha, reviewer=ACTOR, date='2026-11-29'))
write(OUT / 'VOL_III_D_SCHEMES_paper08_identity_map.tsv', rows)

excluded = [
 ('E:DOSSIER_EGA_SGA:SA23-18', 'Canonical dossier item SA23-18 concerns the elliptic 2-torsion/Chern-class example on cote2. It is not the locally numbered SA23-18(H0D6) open-questions note. The latter is preserved as a qualified occurrence, not used to identify this item.'),
 ('E:RESEARCH_SA15:auto:C:3a7ebde95252', 'The full statement concerns a countable nodal-factor localization and ineffectivity of infinitely many local BT/abelian-scheme twists. It differs from the exact cuspidal ring and from both nonopen-locus theorems. Shared use of a Hochster construction does not establish an identical statement.'),
 ('E:POLISH_ALGEBRAIC_GEOMETRY:cor:normalized-mup-plurigenera', 'The complete result concerns normalized quotients, pluricanonical forms and Kodaira dimension. Search terminology does not give a matching flat-locus or cusp-ring theorem.'),
 ('E:RESEARCH_SA20:D.009', 'The complete result concerns adjoint quotients and simultaneous resolution with its own group-theoretic hypotheses. Its smooth/regular-locus language does not identify either arbitrary-Noetherian counterexample.'),
 ('E:RESEARCH_SA22:thm:B3-resolution', 'The complete known resolution/alteration statement does not define the archive’s good-rings phrase or imply the unrestricted openness assertion. Its characteristic-zero quasi-excellence scope is a separate result.'),
 ('E:DOSSIER_EGA_SGA:C-SA23-ega-008', 'Analytic integrality, separable generic formal fibre and finite integral closure are separate from the present domain inclusion with field generic fibre. The similar wording does not give the same statement.'),
]
write(OUT / 'VOL_III_D_SCHEMES_paper08_related_exclusions.tsv',
      [dict(existing_id=e, reason=n, full_available_statement=source[e]['statement_text']) for e,n in excluded])

occurrences = [
 dict(qualified_occurrence='sweep3/SA23/SA23-18(H0D6)', source='source/notes/sweep3/SA23/readings/C_22_23_26_161-5.md:59-67',
      role='Four open questions on cote22 scans020–021', canonical_id='Qualified note occurrence only; canonical dossier SA23-18 is unrelated',
      covered_by=TA+';'+TB+';'+GEN+';'+REPAIR,
      comparison='The note’s historical suggestion that good rings became excellence is not a verified identification of the page’s undefined class. The full four-question packet is not wholly settled by PaperVIII.'),
 dict(qualified_occurrence='RP1(c), openness of smooth and flat loci', source='source/notes/sweep3/SA23/RESEARCH_PACKAGES.md',
      role='Research programme subdivision', canonical_id='No new canonical theorem identity inferred',
      covered_by=TA+';'+TB+';'+REPAIR,
      comparison='Only the openness subdivision is addressed. The other RP1 power-series and Cohen branches belong to PapersVI–VII and their precise retained gates.'),
 dict(qualified_occurrence='STUDY four Questions ouvertes', source='source/notes/sweep3/SA23/STUDY.md:29-37',
      role='Historical study summary', canonical_id='Note occurrence, not proof event', covered_by='Separate source identities104/134/136/137/138',
      comparison='The four questions are listed together. Historical verdicts elsewhere in this study are not carried forward as fresh checking or used to erase the relative-scope qualification.'),
 dict(qualified_occurrence='Intake A10–A13', source='source/notes/sweep3/SA23/INTAKE_RESEARCH_SA23_20261120.md:42-67',
      role='Historical intake scope and credit', canonical_id='Existing RESEARCH_SA23 A10–A13 aliases retained', covered_by=CUSP+';'+TA+';'+TB+';'+REPAIR,
      comparison='The historical A10–A12 confirmations and A13 known status are retained separately from current checks. The old Hochster Example1 locator was explicitly unverified and is not adopted as an opened primary locator.'),
 dict(qualified_occurrence='Intake A10–A13 historical events', source='source/notes/sweep3/SA23/INTAKE_RESEARCH_SA23_20261120_CHECK_EVENTS.tsv:21-24',
      role='Historical check evidence', canonical_id='Do not duplicate or promote as current events', covered_by='Current source-exposed proof readings are separately logged',
      comparison='These are prior-run events. Their presence is not evidence that an independent reproof or original-Hochster opening occurred in this run.'),
]
write(OUT / 'VOL_III_D_SCHEMES_paper08_note_occurrences.tsv', occurrences)

questions = []
for r in csv.DictReader((ROOT / 'source/RESULTS_LEDGER_20261128/tables/QUESTIONS.tsv').open(), delimiter='\t'):
    if any(v in {'Q:dossier-ega-sga-mp-sa23-033', 'Q:dossier-ega-sga-mp-sa23-034'} for v in r.values()):
        questions.append(r)
assert len(questions) == 2
write(OUT / 'VOL_III_D_SCHEMES_paper08_existing_questions.tsv', questions)

summary = dict(identities=len(rows), core_research_identities=4, dossier_mathematical_or_packet_identities=11,
    bibliography_identities=2, exclusions=len(excluded), qualified_note_occurrences=len(occurrences), exact_question_identities=len(questions),
    whole_same_candidates=['SA23-A-13, known mathematical scope with equivalent formal-smoothness formulation'],
    no_whole_same=['SA23-A-10: adds cofinite-open conclusion', 'SA23-A-11: adds discrete and no-nonempty-open clauses', 'SA23-A-12: adds field-generic-fibre domain clause'],
    manuscript_sha256=paper_sha, current_status='Coverage audit only; no PaperVIII central integration before publication gate', date='2026-11-29')
(OUT / 'VOL_III_D_SCHEMES_paper08_identity_summary.json').write_text(json.dumps(summary, indent=2)+'\n')
print(json.dumps(summary, indent=2))

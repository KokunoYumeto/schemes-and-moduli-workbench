#!/usr/bin/env python3
"""Stage the complete Paper XI identity comparison; never edit central tables."""
from pathlib import Path
import csv, datetime, hashlib, json, re

ROOT = Path('[external-host-path]')
OUT = ROOT / 'records/sa23_audit'
PREFIX = 'VOL_III_D_SCHEMES_paper11_'
PAPER = ROOT / 'paper/VOL_III_D_SCHEMES_11_flatness_projectivity.tex'
SOURCE = ROOT / 'source/returns/RESEARCH_SA23/RESEARCH_SA23/sections/algebra_G.tex'
WHO = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed by the runtime; /root/sa23_audit'
DATE = '2026-11-29'
paper_text = PAPER.read_text()
paper_sha = hashlib.sha256(PAPER.read_bytes()).hexdigest()
records = {}
for name in ['VOL_III_D_SCHEMES_source_records.jsonl',
             'paper11_discovery.jsonl', 'paper11_core_identities.jsonl']:
    for line in (ROOT / 'work/ledger_cache' / name).open():
        obj = json.loads(line)
        records[obj['eid']] = obj

def write_tsv(suffix, rows, fields=None):
    fields = fields or list(rows[0])
    path = OUT / (PREFIX + suffix + '.tsv')
    with path.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, delimiter='\t',
                                lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)

def ledger_at(record):
    return ('source/' + record['ledger_file'] + ':' +
            str(record['ledger_first_line']) + '-' +
            str(record['ledger_last_line']))

def source_block(number):
    text = SOURCE.read_text()
    label = 'SA23-G-' + str(number)
    at = text.index('\\label{' + label + '}')
    found = list(re.finditer(r'\\begin\{(theorem|lemma|proposition|example|remark)\}', text[:at]))[-1]
    start, env = found.start(), found.group(1)
    end = text.index('\\end{' + env + '}', at) + len('\\end{' + env + '}')
    full_end = end
    proof_at = ''
    match = re.match(r'\s*\\begin\{proof\}', text[end:])
    if match:
        ps = end + match.end() - len('\\begin{proof}')
        pe = text.index('\\end{proof}', ps) + len('\\end{proof}')
        proof_at = str(SOURCE.relative_to(ROOT)) + f':{text[:ps].count(chr(10))+1}-{text[:pe].count(chr(10))+1}'
        full_end = pe
    statement_at = str(SOURCE.relative_to(ROOT)) + f':{text[:start].count(chr(10))+1}-{text[:end].count(chr(10))+1}'
    return text[start:end], text[start:full_end], statement_at, proof_at

A = 'theorem-graded-flatness-classification'
B = 'theorem-graded-section-hilbert'
C = 'theorem-target-adic-formal-projectivity'
E = 'example-graded-dual-number-nonflat'
D = 'corollary-graded-degree-one-kernel'
K = 'example-graded-kernel-missing-augmentation'
S = 'example-graded-section-dependence'
H = 'example-graded-splitting-no-hilbert-bound'
Q = 'example-graded-hilbert-equality-no-surjectivity'
P = 'corollary-graded-polynomial-extension'
I = 'proposition-graded-indecomposable-normalization'
V = 'lemma-prozero-vector-space-test'
F = 'lemma-cofinal-free-artinian-base'
T = 'corollary-target-adic-strict-projectivity'

mapping = {
    1: (A, 'proper clauses of a stronger theorem',
        'The three flatness equivalences and arbitrary-rank componentwise projectivity are retained exactly, without augmentation compatibility. The current theorem additionally states injectivity of psi, componentwise flatness and componentwise finite projectivity. No whole same link is justified.'),
    2: (E, 'same full mathematical counterexample',
        'The identical F_2 dual-number rings, degree, maps, section, bijective comparison map, finite-free graded components and failed C-over-B flatness are exhibited. The tensor witness is written explicitly. The old program claim is historical provenance and is not a new computation event.'),
    3: (B, 'proper clauses of a stronger theorem',
        'The added augmentation-composition equation, kernel/surjectivity equivalence, arbitrary-rank section independence and finite-projective all-fibre Hilbert equality test agree. The current theorem also gives the coefficientwise inequality, the converse equality direction and the local closed-point test. It is not the same whole statement.'),
    4: (K + ' ; ' + H + ' ; ' + Q + ' ; archival-scope section',
        'joint mathematical and documentary coverage; no whole-unit same',
        'All three exact finite counterexamples in the complete source remark are printed separately, with the corrected positive formulation in Theorem B. The literal diagram and moyennant-a reading, the distinction from an asserted final intention, and the source qualification are retained. The old extractor located a CSV row; the complete algebra_G remark replaces that coarse physical locator without deleting its history.')
}
identity_rows = []
for number in range(1, 5):
    eid = f'E:RESEARCH_SA23:SA23-G-{number}'
    record = records[eid]
    statement, full, at, proof = source_block(number)
    target, relation, comparison = mapping[number]
    identity_rows.append(dict(existing_id=eid, source_kind=record['kind'],
        source_statement=statement, full_available_mathematical_text=full,
        statement_at=at, proof_at=proof, ledger_at=ledger_at(record),
        aliases=record['metadata'].get('ids', ''),
        question_ids=record['metadata'].get('questions', ''),
        target_coverage=target, relation=relation, comparison=comparison,
        paper_sha256=paper_sha, reviewer=WHO, date=DATE))

dossier_maps = {
    'C-SA23-ega-060': (C + ' ; ' + V + ' in its proof',
        'same full mathematical theorem; stronger strict corollary kept separate',
        'Both assert flatness iff ordinary formal projectivity for a local map of Noetherian local rings, M finite over the target, the source maximal-adic topology on A and target maximal-adic topology on M. Every open source ideal and arbitrary discrete quotient-module target are included. Deligne supplies the assertion and proof outline; the uniform pro-zero test is completed explicitly. Neither the source-adic Paper IX assertion nor the new strict-projectivity corollary is equated with this whole statement.'),
    'C-SA23-ega-078': (B + '(i) ; ' + D + ' ; ' + K,
        'joint repaired and refuted clauses',
        'The literal kernel/surjectivity equivalence without augmentation compatibility is false; the exact added equation repairs it. The degree-one margin is preserved when A is generated by A_1: equality of the degree-one kernel and generation by it together give the full ideal equality. That marginal equivalence itself needs no separately imposed augmentation hypothesis. The counterexample is not evidence that every sentence of the source is false.'),
    'C-SA23-ega-079': (A + ' ; ' + B + '(ii) ; ' + S,
        'joint clauses of different units; no whole same',
        'Injectivity and component flat/projective properties follow under literal good conditions, whereas section independence requires augmentation compatibility. The K[x,t] to K[t], x,t mapped to t example shows failure without it using two algebra sections and finite-free components. The canonical record contains all these different assertions and cannot be identified with only Theorem B.'),
    'C-SA23-ega-080': (B + '(iii) ; ' + H + ' ; ' + Q,
        'joint Hilbert criterion and failure clauses',
        'All graded pieces must be finite projective for the rank formulation, and surjectivity is prior input. Equality in every fibre is equivalent to bijectivity; over a local base its closed point suffices. The source historical polynomial witnesses and the present finite dual-number witnesses refute the same unrestricted implications but are not identical examples. The full record is not a whole equality with either one example or the positive theorem alone.'),
    'C-SA23-ega-081': (A + ' ; ' + E,
        'literal false implication refuted; corrected assertion strengthened',
        'The three arrows are assessed separately. C/K flat iff B/A flat and simultaneous A/K,C/K flat iff B/K flat hold. The first alleged A/K-flat to C/B-flat implication is false, with exact boundary C/B flat iff A=K. A later canonical corrected statement inserts augmentation compatibility; the current classification proves the conclusions without it and adds component and injection clauses. Thus there is no whole same link.'),
    'C-SA23-ega-082': (P + ' ; ' + I + ' ; ' + S,
        'polynomial clause proved with explicit augmentation; lift clause normalized',
        'For finitely many fixed positive-degree homogeneous polynomial generators, augmented good conditions give the standard graded A-polynomial presentation and quotient diagram; such presentations correspond exactly to algebra sections. Good conditions alone do not imply that quotient diagram. A graded linear lift of indecomposables need not itself induce an algebra section, and different lifts can have the same normalization. The triangular automorphism normalizes every such lift. These positive and negative clauses cover the final bracket without silently treating arbitrary lifts as sections.'),
    'MP-SA23-048': (B + '(ii) ; ' + S,
        'existing question answered by exact positive and negative cases',
        'The actual question asks independence of the chosen sections. It has a positive answer after the explicit augmentation equation is retained, and a counterexample under the literal written assumptions alone. The original cue and later corrected premise remain distinct. Historical alias MP-SA23-ega-42 is retained as a qualified occurrence, not minted as another result.'),
    'MP-SA23-049': (A + ' ; ' + E + ' ; ' + P + ' ; ' + I,
        'existing compound question jointly clause-covered',
        'This question includes all three flatness implications AND the polynomial special case on scan099. Theorem A alone does not answer the entire question. The polynomial presentation requires the augmented quotient diagram; the final lift parameterization is corrected by normalization and an explicit counterexample. Historical alias MP-SA23-ega-44 is a qualified occurrence.'),
    'SA23-1310': (A + ' ; ' + B + ' ; ' + D + ' ; examples ; ' + P + ' ; ' + I,
        'compound graded source container clause-covered; no whole same',
        'The complete scans096–099 container includes kernel, section choice, Hilbert, flatness and polynomial-extension assertions. The corresponding separate units retain every mathematical clause. The margin asking for comparison with regular-immersion developments is an unspecified work-list cue, not a theorem proved by this packet; no global editorial or historical programme is declared settled.'),
    'D11-10020': (C + ' ; ' + V + ' ; ' + F + ' ; ' + T + ' as an additional strengthening',
        'target-adic proper clause covered; whole compound record not merged',
        'The item combines prime avoidance, adic formal projectivity, a cancelled proof remark and the direct pro-Tor request. Paper XI proves the formal-projectivity clause and a stronger construction. Prime avoidance ega059 remains distinct. The source-adic direct pro-Tor request was handled in Paper IX and is not replaced by this target-adic proof. No whole-item equality is asserted.')
}
math_keys = ['id', 'title', 'source_author', 'source', 'cote', 'scans',
             'lines', 'his_words', 'his_statement', 'modern_statement',
             'statement', 'present_check', 'as_he_states', 'plausible_today',
             'why_open', 'source_cue', 'source_cue_literal', 'claims',
             'historical_witnesses', 'historical_identification_limit']
for ident, (target, relation, comparison) in dossier_maps.items():
    eid = 'E:DOSSIER_EGA_SGA:' + ident
    record = records[eid]
    obj = record['dossier_record']
    primary = obj.get('modern_statement', obj.get('as_he_states', obj.get('statement', obj.get('title', ''))))
    available = {k: obj[k] for k in math_keys if k in obj}
    identity_rows.append(dict(existing_id=eid, source_kind=record['kind'],
        source_statement=primary,
        full_available_mathematical_text=json.dumps(available, ensure_ascii=False),
        statement_at=ledger_at(record), proof_at='', ledger_at=ledger_at(record),
        aliases=record['metadata'].get('ids', ''),
        question_ids=record['metadata'].get('questions', ''),
        target_coverage=target, relation=relation, comparison=comparison,
        paper_sha256=paper_sha, reviewer=WHO, date=DATE))

for name, target, detail in [
    ('ref-Stacks00DV', 'finite and nilpotent Nakayama inputs',
     'The entire current pinned 00DV statement and proof were read. Its finite-module and nilpotent-ideal clauses are kept separate. This is a fresh source comparison, not a retrospective promotion of the historical unverified bibliography entry.'),
    ('ref-Stacks00H9', 'flatness definitions and exact00HC/00HI inputs',
     '00H9 is the valid flat-modules section, not a theorem tag. Its current official title and introductory definition were opened; the exact composition and base-change statements and proofs were read from the pinned source as00HC/00HI. This does not assert a new full reading of every lemma in the whole section.'),
    ('ref-Stacks00NX', 'finite-projective fibre-rank input',
     'The complete current pinned eight-part equivalence and proof were read. It applies to finite modules; arbitrary projectivity is treated separately by05CF. This source record is not a duplicate of any complete graded theorem.')]:
    record = records['E:DOSSIER_EGA_SGA:' + name]
    identity_rows.append(dict(existing_id=record['eid'],
        source_kind='bibliographic source record',
        source_statement=record['statement_text'],
        full_available_mathematical_text=record['statement_text'],
        statement_at=ledger_at(record), proof_at='', ledger_at=ledger_at(record),
        aliases=record['metadata'].get('ids', ''),
        question_ids=record['metadata'].get('questions', ''),
        target_coverage=target, relation='known input; source-opening status refined',
        comparison=detail, paper_sha256=paper_sha, reviewer=WHO, date=DATE))
write_tsv('identity_map', identity_rows)

comparisons = {
 '00HC': 'The whole theorem concerns composition of flat or faithfully flat ring maps and restriction of a flat or faithfully flat module along such a map. Theorem A uses its flatness clause after identifying B with A tensor C. It does not include the converse, graded retracts or C/B boundary of A.',
 '00HI': 'For every ring map R to Rprime, base change of a flat or faithfully flat R-module remains flat or faithfully flat. Use along A to K in Theorem A and along A to A/m^s in C. Neither graded isomorphism criterion nor target-adic formal projectivity is a special case of this conclusion alone.',
 '05CF': 'Arbitrary-rank projectivity is equivalent to being a direct summand of a free module and to Ext^1(P,N)=0 for all modules N. This supplies the projectivity operations in A; it is not the finite-projective fibre-rank criterion or the complete graded equivalence.',
 '00NX': 'The complete eight-part finite-projective criterion includes finitely presented flat, finite direct summand of free, finitely presented locally free, finite locally free and the finite fibre-rank condition. B uses the projective splitting and zero-fibre kernel deduction. Finite generation and presentation hypotheses are retained; no arbitrary-module rank test is inferred.',
 '00M6': 'The complete remark identifies Tor_1^R(M,R/I) with the kernel of I tensor_R M to M. For M=R/I this becomes I/I^2. It supplies the conormal obstruction in A and the finite example E, but not the degree induction or A=K conclusion. The remark has no separate proof environment.',
 '00MK': 'For a local map of Noetherian local rings and a finite target module, Tor_1 against the source residue field vanishing implies source flatness. C retains all these hypotheses and supplies the preceding formal-projectivity/Tor equivalence. No finiteness over the source or completeness is assumed.',
 '0523': 'For Noetherian R,S, M finite over S, and ideal I of R, flatness of M/I^nM over R/I^n for every n gives flatness at target primes containing IS. C uses the local specialization with I=m and q=n. One residue-field test does not replace the all-powers premise here.',
 '0EGU': 'For any ideal of a Noetherian coefficient ring and a three-term complex of finite modules, homology of power quotients is pro-isomorphic to power quotients of homology, with controlled shifts and the six additional clauses stated there. C uses the pro-isomorphism clause with coefficient ring B and ideal n. This is distinct from the source-ideal pro-Tor assertion of Paper IX. The already registered proof-text slip is not duplicated.',
 '0GMT': 'Derived extension of scalars is left adjoint to restriction for any ring map. Its field-valued degree-one form gives Ext^1_A(X,N)=Hom_k(Tor_1^A(X,k),N), naturally for arbitrary k-vector-space N. This is a short specialization of a known theorem, not an exact whole statement equality.',
 '05PX': 'The pro-category remark gives Hom(F,G)=lim_j colim_i Hom(F_i,G_j) and the constant-object fully faithful embedding. It supplies definitions; the zero-system criterion also uses the copresheaf interpretation0G2X. No claim is made that05PX alone is the complete target-adic theorem.',
 '0G2X': 'The full copresheaf remark identifies pro-morphisms with natural transformations between X mapped to colim Hom(F_i,X), using each identity class. V is exactly its zero-object specialization in vector spaces indexed by the positive integers. Record V as special_case_of, not same; the direct identity argument is the short specialized proof.',
 '00DV': 'All twelve finite, radical and nilpotent Nakayama clauses and their proof were read. C uses finite H over local B to deduce H=0 from H/nH=0. The nilpotent versions are the ingredients in051F; the finite-module assumption is not transferred to arbitrary coefficient targets.',
 '00IN': 'The exact Artin-Rees equality for finite modules over a Noetherian ring supplies one uniform c for t^jN intersect aN. In F, the Noetherian ring is S and aN is finite as an S-submodule of finite N; R itself need not be Noetherian. The resulting cofinal R-linear free quotient is additional content, not the same lemma.',
 '051F': 'Over a local ring with nilpotent maximal ideal, an arbitrary family lifting a residue-field basis of a flat module is a free basis. No finite rank or Noetherian source assumption occurs. F applies it to a basis adapted to a finite flag; the cofinality of its projection kernel is not in051F.',
 '0EKB': 'The full graded Nakayama lemma has finite graded-module hypotheses and four consequences. A instead uses a positively graded ideal with I=I^2 and induction on degree, without finite generation; B uses bounded nonnegative degrees for its triangular inverse. The existing lemma is related context, not a covering theorem for the complete assertions.',
 '07Z4': 'For a nonnegatively graded ring, homogeneous positive elements generate the algebra over degree zero iff they generate its positive ideal. This is the exact elementary input behind the degree-one margin D and related polynomial discussion. It says nothing by itself about the given section, kernel or normalized indecomposable lifts.'
}
primary = json.loads((ROOT / 'work/ledger_cache/paper11_stacks_primary.json').read_text())
stack_rows = []
for obj in primary:
    tag = obj['tag']
    if tag not in comparisons:
        continue
    has_proof = '\\begin{proof}' in obj['read_text']
    stack_rows.append(dict(tag=tag, origin='Stacks', label=obj['label'],
        source_file=obj['source_file'], source_lines=obj['source_lines'],
        comparison=comparisons[tag],
        read_scope=('Complete pinned statement and complete proof read.' if has_proof
                    else 'Complete pinned remark, including its own argument, read; no separate proof environment.'),
        exact_source_url='https://stacks.math.columbia.edu/tag/' + tag,
        checker=WHO, date=DATE))
write_tsv('Stacks_comparisons', stack_rows)

sections = [
 dict(tag='00H9', title='Flat modules and flat ring maps', kind='valid section locator',
      comparison='Refine the required composition and base-change inputs to00HC and00HI. Absence from STACKS_UNITS is intentional, not an error.',
      read_scope='Current official title and introductory definition opened; exact pinned component proofs separately read.'),
 dict(tag='00NV', title='Finite projective modules', kind='valid section locator',
      comparison='Refine the finite-module theorem to00NX; arbitrary-rank projectivity is05CF in the preceding projectivity material.',
      read_scope='Current official section header and finite-projective theorem opened; complete pinned00NX proof separately read.'),
 dict(tag='027W', title='Hilbert functions', kind='valid exercise-section locator',
      comparison='The full definitions and listed exercises concern Hilbert functions, numerical polynomials and graded algebras. They do not state the section-independence or surjective-comparison criterion of B.',
      read_scope='Full mathematical content of the current official section opened.')
]
for row in sections:
    row.update(source_url='https://stacks.math.columbia.edu/tag/' + row['tag'],
               checker=WHO, date=DATE)
write_tsv('section_locators', sections)

exclusions = []
for ident, reason in [
 ('C-SA23-ega-055', 'Its source-ideal pro-Tor comparison and relative-depth surrounding clauses remain distinct. The exact comparison was treated in Paper IX; C here uses the target maximal ideal in the finite-complex Artin-Rees theorem.'),
 ('C-SA23-ega-059', 'The prime-avoidance assertion on scan064 is a different mathematical statement. Sharing the compound item D11-10020 does not make it part of target-adic formal projectivity.'),
 ('C-SA23-ega-061', 'The compound errata and19.4.6–19.4.7 proof-simplification suggestions are not settled by C or its strict strengthening. Earlier Papers I–II cover only their specifically identified clauses.'),
 ('MP-SA23-044', 'The exact question asks a direct source-adic positive pro-Tor vanishing proof in the N=A,M=B reduction, already answered in Paper IX. Its ega060 link is contextual; the new target-adic proof is not a fresh whole answer to the question.'),
 ('MP-SA23-045', 'The explicit marginal doubt concerns weakening hypotheses in EGA0IV19.4.6 by an extension-class/Hochschild argument. This remains a separate mathematical gate, not a special case automatically supplied by ordinary or strict target-adic projectivity.'),
 ('MP-SA23-031', 'The general Cohen lifting existence question combines ega018/019/020; the present arbitrary finite target-module result does not supply the square-zero algebra lift or its additional formal-smoothness hypotheses.'),
 ('C-SA23-ega-018', 'The full claim combines the broad adic Cohen definition, uniqueness up to a generally nonunique compatible isomorphism, and the flatness-plus-formally-smooth-fibre criterion. Its powered-parameter proof step requires a regular closed-fibre sequence and concerns algebra ideals. F/T give general R-linear/A-linear submodule quotients; they do not identify those quotients with parameter ideals or settle the whole Cohen claim.'),
 ('SA23-131', 'Its exact Artinian regular-sequence powers and cofinal ideal assertion belongs to Paper VII. General cofinal free submodule quotients are stronger in one direction but do not preserve the additional ideal/parameter construction as a whole-statement equality.'),
 ('SA23-27', 'This canonical item concerns the sign in a Chern-class finite-difference formula on scans21–22. It is not the local sweep alias SA23-27(H0DG), which covers the broader dimension/S_k/CM/graded folder. Qualify the latter by its source path rather than silently merging names.'),
 ('MP-D11-2024', 'The full canonical problem concerns the partial associated-prime and nested m,d,h induction for normal-flatness graded surjectivity on cote33scans081/083/085/093. Its declared EGAIV4 19.7.1 completion is historical source metadata here, not a new reading of that printed proof by this integrator. This is the problem companion of D11-30715/40721, not a whole graded-decomposition, section-independence or target-adic-projectivity identity.')]:
    record = records.get('E:DOSSIER_EGA_SGA:' + ident)
    if not record:
        continue
    obj = record.get('dossier_record', {})
    full = {k: obj[k] for k in math_keys if k in obj}
    exclusions.append(dict(existing_id=record['eid'], reason=reason,
        full_available_statement=json.dumps(full, ensure_ascii=False) if full else record['statement_text'],
        source_at=ledger_at(record)))
write_tsv('related_exclusions', exclusions)

question_ids = {'Q:dossier-ega-sga-mp-sa23-048', 'Q:dossier-ega-sga-mp-sa23-049'}
questions = [row for row in csv.DictReader((ROOT / 'source/RESULTS_LEDGER_20261128/tables/QUESTIONS.tsv').open(), delimiter='\t') if row['qid'] in question_ids]
write_tsv('existing_questions', questions)

notes = [
 ('local sweep SA23-27(H0DG), graded portion', 'source/notes/sweep3/SA23/readings/C_22_23_26_161-5.md:333-346', 'The whole graded paragraph was read. Its earlier assertion that the diagram makes phi psi kill A+ is corrected by the complete supplied transcription: no such equation is written. Its kernel and Hilbert proofs therefore verify only the explicitly repaired hypotheses.'),
 ('RP7 graded flatness', 'source/notes/sweep3/SA23/RESEARCH_PACKAGES.md:39-44', 'All three requested arrows were read and are assessed by A and E. This work package omits scan099; MP049 and item1310 retain that additional polynomial clause.'),
 ('local sweep Deligne formal-projectivity paragraph', 'source/notes/sweep3/SA23/readings/C_22_23_26_161-5.md:210-239', 'The entire relevant letter synopsis and check scope were read. The target-adic proposition, source-adic pro-Tor theorem, prime avoidance and19.4.6 weakening are distinct; none is inferred solely from their adjacency.'),
 ('first intake20November', 'source/notes/sweep3/SA23/INTAKE_RESEARCH_SA23_20261120.md:102-104', 'Historical G1/G3 were statement-only, G2 was checked, G4 was statement-only. These source claims are carried as history and are not new events.'),
 ('full intake22November', 'source/notes/sweep3/SA23/INTAKE_RESEARCH_SA23_20261121_full.md:1-105', 'The scope, G conclusions and source-access limitation were read. That historical reviewer explicitly did not reopen the cited primary sources and ran no programs. Current primary openings and computations must have separate dated events.'),
 ('original G result registers', 'source/returns/RESEARCH_SA23/RESEARCH_SA23/RESEARCH_SA23_results.csv; source/returns/RESEARCH_SA23/RESEARCH_SA23/notes/algebra_results.csv', 'All four G rows in both registers were read; their title/status/locator data are not substitutes for the complete statements and proofs in algebra_G.'),
 ('qualified MP048 andMP049 historical aliases', 'canonical problem records MP-SA23-048 andMP-SA23-049, historical_witnesses and source_cue fields', 'The old aliases MP-SA23-ega-42 andMP-SA23-ega-44 are retained as occurrences, not additional minted result identities. Combined-transcription coordinates are not converted by guess into scan coordinates.')
]
write_tsv('note_occurrences', [dict(qualified_occurrence=a, source=b, scope=c) for a,b,c in notes])

placements = []
for row in csv.DictReader((ROOT / 'source/stacks/placement/PLACEMENT_ROWS.tsv').open(), delimiter='\t'):
    if row['eid'] not in {f'E:RESEARCH_SA23:SA23-G-{n}' for n in range(1,5)}:
        continue
    placements.append(dict(existing_id=row['eid'], inherited_placement=json.dumps(row, ensure_ascii=False),
        current_relation='none', current_target='',
        comparison=('The prior result is only bucketed, not proved or matched. Full current comparison finds no equal or covering single Stacks unit.' if row['state']=='bucketed' else 'The prior none decision is confirmed against the complete setup and current exact inputs. A source-level representative relation is not a Stacks equality.'),
        proposed_home='algebra.tex, new connected graded decomposition material adjacent to section-graded; exact standard inputs referenced',
        reviewer=WHO, date=DATE))
write_tsv('inherited_placements', placements)

outline = [
 (A, 'theorem', 'arbitrary K; connected nonnegative graded A,B,C; graded algebra maps; graded K-linear right section; comparison isomorphism', 'psi injective; three flatness equivalences; componentwise flat/projective/finite-projective equivalences', '00HC,00HI,05CF,00NX,00M6; no new-unit dependency', 'none'),
 (E, 'example', 'the exact F_2 dual-number diagram', 'good conditions and finite-free pieces with a nonflat quotient', '00M6 or the explicit balanced-tensor witness', 'none'),
 (B, 'theorem', 'same graded context with phi psi(A+)=0; no initial comparison bijectivity; finite projective pieces only in the Hilbert clause', 'kernel/surjectivity; section independence; coefficient inequality and all-fibre or local closed-point equality test', '00NX; all grading and comparison-map definitions expanded', 'none'),
 (D, 'corollary', 'full connected graded diagram with a section and A generated by A_1; no hidden comparison-isomorphism assumption', 'kernel ideal equality iff its degree-one equality and generation', '07Z4; exact independent short argument', 'none'),
 (K, 'example', 'F_2 dual numbers A=B=C, maps and section identities', 'surjective comparison but wrong kernel equality', 'explicit tensor comparison; no hidden augmentation premise', 'none'),
 (S, 'example', 'any field K, A=K[x],B=K[x,t],C=K[t], phi(x)=phi(t)=t', 'two algebra sections give respectively an isomorphism and a noninjective/nonsurjective comparison', 'explicit polynomial maps; not one of the old four finite examples', 'none'),
 (H, 'example', 'A=C=F_2; B dual numbers; augmentation and constants', 'split quotient violates Hilbert inequality in degree one', 'direct dimensions', 'none'),
 (Q, 'example', 'A=B dual numbers, C=F_2; both algebra maps kill e', 'Hilbert equality and augmentation compatibility but nonsurjective comparison', 'direct image and kernel', 'none'),
 (P, 'corollary', 'augmented connected graded setting; finitely many fixed positive-degree polynomial generators of C', 'good conditions iff standard graded A-polynomial presentation and quotient diagram; exact correspondence with algebra sections', B+'(ii); repeat good-conditions definition explicitly', 'none'),
 (I, 'proposition', 'arbitrary K; surjective connected graded B to finite positive-weight polynomial C; graded linear section of indecomposables', 'induced composite is triangular automorphism; normalized algebra section; unnormalized and injectivity failures', 'degree induction and exact weighted K[x,y] witness; no good-conditions assumption', 'none'),
 (V, 'lemma', 'field k and inverse sequence of arbitrary-dimensional k-vector spaces', 'pro-zero iff every Hom-to-N filtered colimit is zero', '0G2X and05PX; known zero-object specialization with short identity test', 'special_case_of 0G2X'),
 (C, 'theorem', 'local map of Noetherian local A,B; M finite B; A m-adic, M n-adic; arbitrary discrete A/J targets', 'ordinary formal projectivity iff A-flatness', V+'; PaperVII continuous-Ext criterion;0523,0GMT,0EGU over B/n,00DV,00MK; include full lifting definition', 'none'),
 (F, 'lemma', 'R local with nilpotent maximal ideal, without Noetherianity; S Noetherian local R-algebra; N finite S and R-flat', 'for each r an R-linear G lies between two target-adic powers and N/G is free in arbitrary rank', '00IN over S and051F over R; explicitly no S-submodule requirement', 'none'),
 (T, 'corollary', 'repeat exact C hypotheses and both topologies; q>=r>=1', 'flat, ordinary and strict formal projectivity equivalent; cofinal open A-linear W with free A/m^q quotient', F+';'+C+'; EGA19.2.3 definition and implication, with complete definition restated', 'none')
]
write_tsv('unit_outline', [dict(label=l, kind=k, full_hypothesis_scope=h,
    conclusion_scope=c, proof_dependencies=d, proposed_Stacks_relation=r,
    source_state='Final 14-unit manuscript synchronized; parent publication gate PASS at22:02:15UTC; mapping generator itself makes no central changes',
    paper_sha256=paper_sha) for l,k,h,c,d,r in outline])

labels = re.findall(r'\\label\{((?:theorem|lemma|corollary|proposition|example)-[^}]+)\}', paper_text)
assert set(labels) == {row[0] for row in outline}, (labels, outline)
summary = dict(status='FINAL SOURCE SYNCHRONIZED; zero central mutations by this generator; parent publication gate PASS at22:02:15UTC',
    paper_source=str(PAPER.relative_to(ROOT)), paper_sha256=paper_sha,
    source_sha256=hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    identity_rows=len(identity_rows),
    proposed_whole_mathematical_same_ids=['E:RESEARCH_SA23:SA23-G-2', 'E:DOSSIER_EGA_SGA:C-SA23-ega-060'],
    stack_unit_comparisons=len(stack_rows), valid_section_locators=len(sections),
    related_exclusions=len(exclusions), existing_questions=len(questions),
    note_occurrences=len(notes), inherited_placement_rows=len(placements),
    current_numbered_unit_labels=labels,
    exact_archive_eids='No standalone ledger E:grothendieck-cote23:scan096 through scan099 exists in ENTRIES. Their actual transcription locators remain source witnesses; no identity was invented.',
    current_check_event_policy='Only actual present readings may become events after the final gate; inherited checks remain historical.',
    source_access_limit='Suzuki1966 and1968 metadata only, as documented by ega_audit; no primary theorem scope or priority conclusion inferred.',
    graded_source_authorship='Unsigned notes in the Grothendieck archive; working hand unconfirmed. Historical canonical attribution retained as provenance, not adopted as verified authorship. Deligne dated-letter attribution is separate.',
    reviewer=WHO, date=DATE)
(OUT / (PREFIX + 'identity_summary.json')).write_text(json.dumps(summary, indent=2, ensure_ascii=False)+'\n')
print(json.dumps(summary, ensure_ascii=False))

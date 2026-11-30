#!/usr/bin/env python3
"""Build reviewed first-paper units and append/upsert their central records.

Run from the extracted task workspace. The eight mathematical judgments below
were made by reading complete statements and proofs; they are not inferred by
this program. It extracts only the run's own paper text. Source transcriptions
and outside papers remain outside the return. Existing unrelated rows survive.
"""
import csv
import hashlib
import json
import re
import textwrap
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'deliverables'
DATE = '2026-11-29'
MODEL = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed by the runtime'
BY = MODEL + ', worker /root/inventory, VOL_III_D_SCHEMES, ' + DATE
PAPER = 'paper/VOL_III_D_SCHEMES_01_restoration.tex'
TEXT = (OUT / PAPER).read_text()
REVIEW = 'checks/records/VOL_III_D_SCHEMES_01_units_and_mappings.md'
SOURCE_REVIEW = 'checks/records/sa23_audit/VOL_III_D_SCHEMES_SA23_D1_D4_audit.md'
INDEPENDENT = 'checks/records/independent_restoration.md'
STEM = 'E:VOL_III_D_SCHEMES:'
BERGMAN = 'E:Bergman2011:lemma-3-linear-compactness'
RESTORATION_Q = 'Q:ega-0iv-19-3-12-restoration'
POLYNOMIAL_Q = 'Q:polynomial-compactness-over-infinite-fields'
SCHEMAS = {
    'QUESTIONS.tsv': 'qid question parent objects asked_at recorded_by date',
    'OBJECTS.tsv': 'oid name also_written_as defined_at recorded_by date',
    'ENTRIES.tsv': 'eid kind statement_at also_at run_ids proof_at questions objects provenance recorded_by date',
    'LINKS.tsv': 'a kind b via map written_at recorded_by date',
    'CHECKS.tsv': 'eid date who type scope found record_at recorded_by',
    'TODO.tsv': 'action target owner why recorded_by date',
}
EVENT_FIELDS = 'event_id statement_id date who type scope outcome record_at'.split()
HOME_FIELDS = ('eid consolidates relation target_origin target_tag target_label source_file source_lines '
               'hypothesis_map conclusion_map extends_chapter placement_group unit_file read_at status recorded_by date').split()
CROSS_FIELDS = 'paper paper_label eid consolidated_ids unit_file stacks_relation check'.split()


def rows(path):
    if not path.exists():
        return []
    with path.open(newline='') as stream:
        return list(csv.DictReader(stream, delimiter='\t'))


def upsert(path, fields, new, keys):
    path.parent.mkdir(parents=True, exist_ok=True)
    old = rows(path)
    if path.exists():
        with path.open() as stream:
            actual = stream.readline().rstrip('\r\n').split('\t')
        if actual != fields:
            raise ValueError(f'Unexpected schema in {path}: {actual}')
    all_rows = {tuple(r[k] for k in keys): r for r in old}
    for row in new:
        all_rows[tuple(row[k] for k in keys)] = {k: row.get(k, '') for k in fields}
    temporary = path.with_suffix(path.suffix + '.tmp')
    with temporary.open('w', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(all_rows.values())
    temporary.replace(path)


def location(start, end):
    return f'{PAPER}:{TEXT.count(chr(10), 0, start)+1}-{TEXT.count(chr(10), 0, end)+1}'


def extract(label):
    found = re.search(r'\\begin\{(maintheorem|theorem|lemma|proposition|example)\}'
                      r'(?:\[[^\]]*\])?\s*\\label\{' + re.escape(label) + r'\}', TEXT)
    if not found:
        raise ValueError(label)
    end = TEXT.index('\\end{' + found[1] + '}', found.end())
    statement = TEXT[found.end():end].strip()
    statement_end = end + len('\\end{' + found[1] + '}')
    if label == 'theorem-proartinian-lifting':
        proof_start = TEXT.index(r'\begin{proof}[Proof of Theorem~A]')
    else:
        proof_start = TEXT.index(r'\begin{proof}', statement_end)
    proof_open = re.match(r'\\begin\{proof\}(?:\[[^\]]*\])?', TEXT[proof_start:])
    proof_body_start = proof_start + proof_open.end()
    proof_end = TEXT.index(r'\end{proof}', proof_body_start)
    return statement, TEXT[proof_body_start:proof_end].strip(), location(found.start(), statement_end), location(proof_start, proof_end+len(r'\end{proof}'))


FORMAL = r'''Here formal smoothness means the following lifting property: for every
discrete topological $A$-algebra $T$ and every ideal $I\subset T$ with
$I^2=0$, every continuous $A$-algebra homomorphism $B\to T/I$ has a
continuous $A$-algebra lift $B\to T$.'''
PROARTINIAN = r'''Let $C$ be a commutative topological ring with a directed fundamental
system of open ideals $(U_\lambda)_{\lambda\in\Lambda}$. Assume that
$C_\lambda=C/U_\lambda$ is Artinian for every $\lambda$ and that the
canonical map $C\to\varprojlim_\lambda C_\lambda$ is an isomorphism
of topological rings.'''
LABELS = [
    'lemma-artinian-affine-compactness',
    'lemma-closed-proartinian-quotient',
    'proposition-square-zero-proartinian',
    'lemma-closed-power-tower',
    'theorem-proartinian-lifting',
    'example-nonlinear-lift-set',
    'example-deligne-polynomial-compactness',
    'proposition-ega-proof-restored',
]
CONSOLIDATES = {
    LABELS[0]: ['E:RESEARCH_SA23:SA23-D-1'],
    LABELS[1]: ['E:RESEARCH_SA23:SA23-D-2'],
    LABELS[4]: ['E:RESEARCH_SA23:SA23-D-3', 'E:ega-0IV:19.3.12'],
    LABELS[7]: ['E:RESEARCH_SA23:SA23-D-4'],
}
USES = {
    LABELS[0]: [BERGMAN],
    LABELS[1]: [STEM+LABELS[0]],
    LABELS[2]: [STEM+LABELS[0], STEM+LABELS[1]],
    LABELS[3]: [],
    LABELS[4]: [STEM+LABELS[1], STEM+LABELS[2], STEM+LABELS[3]],
    LABELS[5]: [],
    LABELS[6]: [],
    LABELS[7]: [STEM+LABELS[4], STEM+LABELS[5], STEM+LABELS[6]],
}
SUMMARIES = {
    LABELS[0]: 'Finitely satisfiable finitary affine equations in any set of Artinian modules have a simultaneous solution.',
    LABELS[1]: 'A closed quotient of a complete inverse limit of Artinian ring quotients is complete for its quotient system.',
    LABELS[2]: 'Continuous maps from a formally smooth topological algebra lift across a closed square-zero ideal in a pro-Artinian target, with open ideal squares in the source.',
    LABELS[3]: 'Closures of powers of a closed quotientwise nilpotent ideal form a square-zero tower recovering the complete topological ring.',
    LABELS[4]: 'The original EGA continuous lifting assertion holds for arbitrary directed Artinian quotients and arbitrary topologies on the base and source.',
    LABELS[5]: 'Two lifts from a polynomial ring to a cubic infinitesimal thickening can have a nonmultiplicative midpoint.',
    LABELS[6]: 'An explicit family of polynomial equations over an infinite field is finitely solvable and has no simultaneous solution.',
    LABELS[7]: 'The deleted EGA proof uses a false affine-linearity step, while its lifting conclusion holds and Deligne\'s objection remains valid.',
}
CREDITS = {
    LABELS[0]: 'Classical linear compactness: Bergman (2011), Definition 1 and Lemma 3(i),(iv), pp. 750-752. The finitary module-valued equation formulation follows by the short closed-coset deduction printed here; no priority claim.',
    LABELS[1]: 'Standard closed-quotient compactness consequence; source formulation RESEARCH_SA23 D2. Current proof uses the classical affine compactness lemma; no priority claim.',
    LABELS[2]: 'Square-zero stage of the EGA 0_IV 19.3.12 restoration; Deligne\'s 17 October 1966 letter identifies the square-zero distinction. Present argument makes compatible lifts and continuity explicit.',
    LABELS[3]: 'Closed-power comparison made explicit in the restoration proof; closure and completeness are essential. Present proof is supplied in full; no priority claim.',
    LABELS[4]: 'Lifting assertion: A. Grothendieck and J. Dieudonne, EGA 0_IV 19.3.12 (1964), pp. 85-86. Proof objection: P. Deligne, 17 October 1966, cote 23 scan 060. Present complete repair also occurs in RESEARCH_SA23 D3; no priority claim.',
    LABELS[5]: 'Present explicit cubic-ring witness to Deligne\'s nonlinear-lift objection; no assertion that the witness itself originated in the letter.',
    LABELS[6]: 'Pierre Deligne, letter to A. Grothendieck dated 17 October 1966, cote 23 scan 060, lines 17-22 of the supplied transcription.',
    LABELS[7]: 'Historical proof objection and polynomial counterexample: Pierre Deligne. Original proposition and published withdrawal: Grothendieck and Dieudonne, EGA 0_IV 19.3.12 and IV4 Err_IV 8, p. 347. Current text separates the bad proof from the true conclusion.',
}
CHECK_SCOPES = {
    LABELS[0]: 'Arbitrary index sets; Artinian discrete modules; product linear compactness; each finitary equation is a closed coset; finite-intersection property. Bergman Definition 1 and Lemma 3(i),(iv) reopened.',
    LABELS[1]: 'Closedness gives injectivity; simultaneous affine lift and compatibility equations give surjectivity; a dominating index solves each finite subsystem; quotient and inverse-limit topologies agree.',
    LABELS[2]: 'Derivation equations in Artinian modules, scalar and unit constraints, affine compatibility, finite solvability, reduction via the closed quotient lemma, and continuity using the open ideal V squared. No linear-topology hypothesis on A or B.',
    LABELS[3]: 'Closure computed modulo every open ideal, square-zero successive kernels, eventual residues for the arbitrary directed system, closedness for surjectivity, and both directions of the topology comparison.',
    LABELS[4]: 'All hypotheses retained: arbitrary topological A and B, directed Artinian quotients, completeness, closed J, quotientwise nilpotence and open squares. Checked closed successive kernels, quotient topologies, countable lift induction and continuity of its inverse limit.',
    LABELS[5]: 'Characteristic different from two; evaluation at zero and t are lifts; their midpoint sends x squared to t squared/2 rather than t squared/4 in k[t]/(t cubed).',
    LABELS[6]: 'For any finite set choose x outside it; in a purported full solution the equation indexed by a=x is impossible. Infinite-field hypothesis used exactly once.',
    LABELS[7]: 'Original EGA proposition, Deligne letter and published withdrawal distinguished; nonlinear and polynomial counterexamples invalidate the proof method only; the full lifting theorem proves the deleted conclusion.',
}


def unit_text(label, statement, proof):
    kind = label.split('-', 1)[0]
    if label == LABELS[4]:
        statement = statement.replace('Let $A$ be a topological ring',
                                      'Let $A$ be a commutative topological ring')
        statement = statement.replace('and $B$ a formally smooth topological',
                                      'and $B$ a commutative formally smooth topological')
        statement = statement.replace('Let $C$ be a topological $A$-algebra',
                                      FORMAL + '\nAll algebra structure maps are continuous, and quotients have the\nquotient topology.\nLet $C$ be a commutative topological $A$-algebra')
    elif label == LABELS[1]:
        statement = statement.replace('Let $C$ and $(U_\\lambda)$ be as in Theorem~A.', PROARTINIAN)
    elif label == LABELS[2]:
        statement = r'''Let $A$ be a commutative topological ring and $B$ a commutative
formally smooth topological $A$-algebra. Assume that $V^2$ is open in $B$
for every open ideal $V$ of $B$.
''' + FORMAL + r'''
Let $C$ be a commutative topological $A$-algebra with a directed
fundamental system of open ideals $(U_\lambda)$, with
$C_\lambda=C/U_\lambda$ Artinian and
$C\simeq\varprojlim_\lambda C_\lambda$ as topological rings.
Let $J\subset C$ be closed with $J^2=0$. Give $C/J$ its quotient
topology. Every continuous $A$-algebra homomorphism $u:B\to C/J$
has a continuous $A$-algebra lift $v:B\to C$.'''
    elif label == LABELS[3]:
        statement = statement.replace('Let $C,J$ be as in Theorem~A and put',
                        PROARTINIAN + '\nLet $J\\subset C$ be a closed ideal whose image in every $C_\\lambda$\nis nilpotent. Put')
    elif label == LABELS[7]:
        statement = statement.replace('the lifting\nassertion of that proposition is true under its printed hypotheses.',
                    'the continuous lifting\nassertion of Theorem~\\ref{theorem-proartinian-lifting} holds under all\nof the original proposition\'s printed hypotheses.')
    statement = statement.replace(r'\cl{', r'\overline{')
    proof = proof.replace(r'\cl{', r'\overline{')
    proof = proof.replace('Theorem~A', r'Theorem~\ref{theorem-proartinian-lifting}')
    proof = proof.replace(r'\citet', r'\cite').replace(r'\citep', r'\cite')
    if label == LABELS[7]:
        proof = proof.replace(r'\cite{Deligne1966}', r'\cite[letter of 17 October 1966, cote 23, scan 060]{Deligne1966}')
    content = ('% Original text by this volume; CC0-1.0. No Stacks text is copied.\n'
            f'\\begin{{{kind}}}\n\\label{{{label}}}\n{statement}\n\\end{{{kind}}}\n'
            f'\n\\begin{{proof}}\n{proof}\n\\end{{proof}}\n')
    return '\n'.join(textwrap.fill(line,width=79,break_long_words=False,
                       break_on_hyphens=False) if len(line)>79 else line
                     for line in content.splitlines())+'\n'


def build():
    index_rows = {name: [] for name in SCHEMAS}
    events, homes, crosswalk, unit_records, printed = [], [], [], [], []
    resolved = {}
    source_inventory = rows(OUT/'VOL_III_D_SCHEMES_inventory.tsv')
    inventory = {r['item_id']: r for r in source_inventory}
    inv_fields = list(source_inventory[0])
    original_entries = {r['eid']: r for r in rows(ROOT/'source/RESULTS_LEDGER_20261128/tables/ENTRIES.tsv')}
    placements = {r['eid']: r for r in rows(ROOT/'source/stacks/placement/PLACEMENT_ROWS.tsv')}
    unit_dir = OUT/'stacks_units/more-algebra'
    unit_dir.mkdir(parents=True, exist_ok=True)
    # Only bibliography records authored for this paper are reproduced here.
    (unit_dir/'more-algebra.bib').write_text((OUT/'paper/VOL_III_D_SCHEMES_01_references.bib').read_text())

    def event(event_id, eid, who, typ, scope, outcome, record):
        r = dict(event_id=event_id, statement_id=eid, date=DATE, who=who,
                 type=typ, scope=scope, outcome=outcome, record_at=record)
        events.append(r)
        index_rows['CHECKS.tsv'].append(dict(eid=eid,date=DATE,who=who,type=typ,
                   scope=scope,found=outcome,record_at=record,recorded_by=BY))

    for n, label in enumerate(LABELS, 1):
        statement, proof, statement_at, proof_at = extract(label)
        resolved[label] = (statement_at, proof_at)
        unit_file = f'stacks_units/more-algebra/{label}.tex'
        (OUT/unit_file).write_text(unit_text(label,statement,proof))
        eid = STEM+label
        old_ids = CONSOLIDATES.get(label, [])
        event_ids = []
        for worker in ['root', 'inventory']:
            event_id = f'CE-VOL-III-D-01-{n:02d}-{worker}'
            event_ids.append(event_id)
            event(event_id,eid,MODEL+f', worker /root{("/"+worker) if worker!="root" else ""}, this run',
                  'targeted-proof-check', CHECK_SCOPES[label],
                  'No mathematical fault found in the stated scope. This is a visible-proof check, not an independent re-proof.',
                  'checks/records/VOL_III_D_SCHEMES_01_page_review.md ; '+REVIEW if worker=='root' else REVIEW)
        if label == LABELS[4]:
            independent_id = 'CE-VOL-III-D-01-MAIN-INDEPENDENT'
            event_ids.append(independent_id)
            event(independent_id,eid,MODEL+', worker /root/inventory, this run',
                  'independent-re-proof', 'Same-model statement-only re-proof before opening the earlier or current proof. Arbitrary topological A/B; arbitrary directed Artinian quotients; closed quotient and power tower; compatible lifts and continuity.',
                  'Conclusion proved in full. No different-family, human or formal-certificate check is asserted.', INDEPENDENT)
        kind = 'counterexample' if label.startswith('example-') else label.split('-',1)[0]
        qids = ['Q:area-algebra', RESTORATION_Q]
        if label in [LABELS[5], LABELS[6], LABELS[7]]:
            qids.append(POLYNOMIAL_Q)
        objects = ['O:commutative-rings']
        if label in [LABELS[1],LABELS[2],LABELS[3],LABELS[4],LABELS[7]]:
            objects.append('O:pro-artinian-ring')
        if label in [LABELS[0],LABELS[1],LABELS[2]]:
            objects.append('O:artinian-modules')
        if label in [LABELS[2],LABELS[4],LABELS[7]]:
            objects.append('O:cohen-rings')
        provenance = 'ours: VOL_III_D_SCHEMES ('+MODEL+', '+DATE+'); credit: '+CREDITS[label]
        index_rows['ENTRIES.tsv'].append(dict(eid=eid,kind=kind,statement_at=statement_at,
            also_at=' ; '.join([unit_file]+[original_entries[x]['statement_at'] for x in old_ids]),
            run_ids=' ; '.join(['VOL_III_D_SCHEMES:'+label]+[x.removeprefix('E:') for x in old_ids]),
            proof_at=proof_at,questions=' ; '.join(qids),objects=' ; '.join(objects),
            provenance=provenance,recorded_by=BY,date=DATE))
        for old in old_ids:
            identification = {
                LABELS[0]: 'Identity on the coefficient ring, all variable modules and equation targets, arbitrary index sets, finite support and finite solvability; the present proof identifies the classical linear compactness dependency.',
                LABELS[1]: 'Identity on C, the directed open ideals, closed ideal D and quotient maps; all Artinian, completeness and topology hypotheses retained.',
                LABELS[4]: 'Identity on A, B, C, J, all directed quotients and the prescribed map. Retains every printed hypothesis, including open squares. Quotientwise nilpotence makes the original topological nilpotence condition explicit; no distinct generalization is claimed.',
                LABELS[7]: 'Same conjunction: the affine-linear treatment of arbitrary nilpotent lifts is invalid, Deligne\'s counterexample is valid, and the EGA lifting conclusion survives. The historical withdrawal and its stated reason are retained in the proof.',
            }[label]
            index_rows['LINKS.tsv'].append(dict(a=eid,kind='same',b=old,via=eid,map=identification,
                written_at='read: '+statement_at+' ; '+original_entries[old]['statement_at']+' ; '+REVIEW,
                recorded_by=BY,date=DATE))
        for dependency in USES[label]:
            index_rows['LINKS.tsv'].append(dict(a=eid,kind='rests_on',b=dependency,via='',
                map='The complete proof uses this result with the objects and hypotheses specified in the cited proof. '+
                    ('Artinian factors are linearly compact; their product is linearly compact; every finitary equation defines a closed coset.' if dependency==BERGMAN else ''),
                written_at=proof_at,recorded_by=BY,date=DATE))
        relation = 'special_case_of' if label==LABELS[0] else 'none'
        home = dict(eid=eid,consolidates=' ; '.join(old_ids),relation=relation,
            target_origin='',target_tag='',target_label='',source_file='',source_lines='',
            hypothesis_map='All variables and hypotheses of this complete statement retained. No equality or implication to a read Stacks statement has been established.',
            conclusion_map='No matching Stacks assertion established in the read comparison scope; this records placement, not a claim of novelty.',
            extends_chapter='more-algebra',placement_group=' ; '.join(placements[x]['group_id'] for x in old_ids if x in placements and placements[x]['group_id']),
            unit_file=unit_file,read_at=REVIEW,status='decided',recorded_by=BY,date=DATE)
        if label==LABELS[0]:
            home.update(target_origin='outside: George M. Bergman (2011), Continuity of homomorphisms on pro-nilpotent algebras',
                target_label='Definition 1 and Lemma 3(i),(iv)',source_file='https://math.berkeley.edu/~gbergman/papers/pro-np2.tex',
                source_lines='151-164 ; 198-249 (published pp. 750-752)',
                hypothesis_map='Give every Artinian R-module the discrete topology, apply Lemma 3(i), then apply Lemma 3(iv) to their product. Each finite-support equation has a continuous linear part to a discrete value module.',
                conclusion_map='Its solution set is a closed coset. Finite solvability gives the finite-intersection property, so Definition 1 gives a common solution. This is a short deduction, not a verbatim identical lemma or a new linear compactness theorem.')
        elif label in [LABELS[2],LABELS[4]]:
            home.update(hypothesis_map='Compared full Stacks 07NJ: its source and target are adic, while this result permits an arbitrary directed Artinian-quotient system; 07NJ permits non-Artinian adic quotients, which this result does not. Stacks 07EB is only a definition and assumes linearly topologized base and source; this proof allows arbitrary topologies on them.',
                conclusion_map='Both conclusions give a continuous lift on their common range. Neither full collection of hypotheses implies the other; relation none. No Stacks error asserted.',
                read_at=REVIEW+' ; source/stacks/source/more-algebra.tex:9139-9153,9256-9321')
        elif label==LABELS[1]:
            home.update(hypothesis_map='Arbitrary directed Artinian quotients, completeness, closed D and quotient topology. The closed-quotient use inside 07NJ is adic; it does not state this arbitrary-directed result.',
                        conclusion_map='Canonical quotient-to-limit map is a topological ring isomorphism, proved here by affine compactness.')
        elif label==LABELS[3]:
            home.update(hypothesis_map='Complete directed Artinian-quotient ring, closed quotientwise nilpotent J, and closures J_n of all powers. No countable cofinality is assumed for the original topology.',
                        conclusion_map='Successive kernels are square-zero and C is the topological inverse limit of C/J_n. The comparison with the adic grid in 07NJ does not establish an identical Stacks unit.')
        elif label==LABELS[5]:
            home.update(hypothesis_map='Field of characteristic different from two, cubic nilpotent target, polynomial source and the zero residue map.',conclusion_map='Non-affineness of the full lift set is exhibited by a nonmultiplicative midpoint. No same Stacks example was established in the read formal-smoothness section.')
        elif label==LABELS[6]:
            home.update(hypothesis_map='An arbitrary infinite field and one polynomial equation for each field element.',conclusion_map='Finite solvability does not imply global solvability; this is Deligne\'s cited example, not a claimed new compactness result or Stacks correction.')
        else:
            home.update(hypothesis_map='Historical EGA statement and proof objection compared to the full restored theorem and the two explicit counterexamples.',conclusion_map='The invalid proof is distinguished from the true conclusion. Neither 07EB nor 07NJ states this historical adjudication; no error in Stacks is claimed.')
        homes.append(home)
        crosswalk.append(dict(paper=PAPER,paper_label=label,eid=eid,
            consolidated_ids=' ; '.join(old_ids),unit_file=unit_file,stacks_relation=relation,
            check=' ; '.join(event_ids)))
        unit_records.append(dict(label=label,kind=label.split('-',1)[0],renders=eid,index_eid=old_ids,
            same_as='',credit=CREDITS[label],provenance=dict(result=provenance,
            unit_writer=BY,earlier_provenance={x:original_entries[x]['provenance'] for x in old_ids}),
            uses=[('cite:Bergman2011:Definition1,Lemma3(i),(iv)' if x==BERGMAN else x.removeprefix(STEM)) for x in USES[label]]+
                (['cite:Deligne1966','cite:EGAIVfour:Err_IV8,p347'] if label==LABELS[7] else []),
            checks=event_ids,status='checked',licence='CC0-1.0',extends_chapter='more-algebra',unit_file=unit_file))
        printed.append(dict(item_id=eid,source_run='VOL_III_D_SCHEMES',source_file=statement_at,kind=kind,
            statement_short=SUMMARIES[label],volume='III.D',paper=PAPER,printed_label=label,
            merged_into='',same_as=' ; '.join(old_ids),state='printed; checked in this run',recorded_checks='',
            your_check=' ; '.join(event_ids),check_outcome='No fault found in the scoped current checks; see CHECK_EVENTS.tsv.',
            credited_to=CREDITS[label],notes='New printed view of this run; not counted among the 7,345 source-ledger identities. '+
                 ('Same-model statement-only main theorem re-proof completed before reading either proof.' if label==LABELS[4] else '')))
        for old in old_ids:
            row = inventory[old]
            row.update(paper=PAPER,printed_label=label,merged_into=eid,same_as=eid,
                       state='consolidated into checked printed result',your_check=' ; '.join(event_ids),
                       check_outcome='Full current result checked; identity map in INDEX_STAGING/LINKS.tsv. Inherited checks remain separately recorded.',
                       credited_to=CREDITS[label])
            addition='Fresh exact-statement consolidation into '+eid+'.'
            if addition not in row['notes']:
                row['notes'] += ' ; '+addition

    # The verified outside input is represented once. Its source is cited, never shipped.
    bergman_cite = 'cite: Bergman (2011), Continuity of homomorphisms on pro-nilpotent algebras, Illinois J. Math. 55(3), 749-770, Definition 1 and Lemma 3(i),(iv), pp. 750-752; doi:10.1215/ijm/1369841783'
    index_rows['ENTRIES.tsv'].append(dict(eid=BERGMAN,kind='lemma',statement_at=bergman_cite,
        also_at='https://math.berkeley.edu/~gbergman/papers/pro-np2.tex:151-164,198-249',run_ids='Bergman2011:Lemma3(i),(iv)',
        proof_at='cite: same work, proof of Lemma 3, pp. 751-752',questions='Q:area-algebra ; '+RESTORATION_Q,
        objects='O:artinian-modules',provenance='known: '+bergman_cite.removeprefix('cite: '),recorded_by=BY,date=DATE))
    event('CE-VOL-III-D-01-BERGMAN',BERGMAN,MODEL+', worker /root/inventory, this run',
          'used-and-rechecked','Definition 1 and Lemma 3(i),(iv) opened in the author\'s primary TeX; checked all stated topology/module hypotheses and the exact closed-coset deduction used by the paper.',
          'Exact supporting statements verified and deduction checked. The paper\'s affine-equation lemma is not mislabelled as a verbatim same result.',REVIEW)
    for old in ['E:RESEARCH_SA23:SA23-D-'+str(i) for i in range(1,5)]:
        event('CE-VOL-III-D-01-SOURCE-'+old.rsplit(':',1)[1],old,MODEL+', worker /root/sa23_audit, this run',
              'targeted-proof-check','Full latest source statement and proof, corresponding original EGA statement and historical correction; exact scope detailed in the audit.',
              'No proof fault found in D1-D4 after the full targeted reading. This reading saw the previous proof and is not blind.',SOURCE_REVIEW)
    # A historical source assertion and an editorial item are not identical to the theorem.
    for old in ['E:DOSSIER_EGA_SGA:C-SA23-ega-053','E:DOSSIER_EGA_SGA:SA23-1303']:
        row = inventory[old]
        row.update(paper=PAPER,printed_label=LABELS[7],merged_into='',same_as='',
            state='addressed by checked historical adjudication; no same-result merge',
            your_check='CE-VOL-III-D-01-08-inventory',
            check_outcome='The narrower nonlinear-compactness objection is valid; the withdrawn lifting assertion is proved. This source item is not equated to the full lifting theorem or the conjunction in the printed adjudication.',
            credited_to='Pierre Deligne, letter of 17 October 1966, cote 23 scan 060; original EGA statement and erratum by Grothendieck and Dieudonne; present repaired proof separately credited.')
        addition='Addresses/consequence relationship to '+STEM+LABELS[7]+'; no same link. The same-leaf hard-Lefschetz request is a distinct item.'
        if addition not in row['notes']:
            row['notes'] += ' ; '+addition
    # Source audit review is narrower than current publication certification.
    sa23_path=OUT/'checks/records/sa23_audit/VOL_III_D_SCHEMES_SA23_items.tsv'
    for a in rows(sa23_path):
        if a['item_id'] not in inventory:
            raise ValueError('Unrepresented SA23 identity '+a['item_id'])
        row = inventory[a['item_id']]
        row['source_file'] = a['statement_at']
        row['volume'] = a['proposed_volume']
        if not row['merged_into'] and not row['paper']:
            row['state'] = 'source argument read; publication gates open' if a['proposed_volume']=='III.D' else 'transferred after full source subject review'
            row['your_check'] = 'Scoped source-argument reading: '+str(sa23_path.relative_to(OUT))
            row['check_outcome'] = a['fresh_check_scope']+' Remaining publication gate: exact literature dependencies, full statement comparisons, Stacks placement and paper/unit treatment.'
        audit_note='SA23 subject route: '+a['proposed_volume']+'; '+a['proposed_cluster']+'. Complete statement/proof locators: '+a['statement_at']+' ; '+a['proof_at']+'.'
        if audit_note not in row['notes']:
            row['notes'] += ' ; '+audit_note

    main_id = STEM+LABELS[4]
    index_rows['LINKS.tsv'].append(dict(a=main_id,kind='settles',b=RESTORATION_Q,via=main_id,
        map='Proves the continuous lifting assertion with all original hypotheses and arbitrary directed Artinian quotients; invalidity of the old proof remains acknowledged.',
        written_at=resolved[LABELS[4]][0],recorded_by=BY,date=DATE))
    index_rows['LINKS.tsv'].append(dict(a=STEM+LABELS[6],kind='refutes',b=POLYNOMIAL_Q,via=STEM+LABELS[6],
        map='Over every infinite field, the displayed polynomial equations form a finitely solvable family with no full solution. This refutes the polynomial compactness assertion, not the lifting theorem.',
        written_at=resolved[LABELS[6]][0],recorded_by=BY,date=DATE))
    index_rows['QUESTIONS.tsv'] += [
        dict(qid=RESTORATION_Q,question='Does the EGA 0_IV 19.3.12 continuous lifting conclusion hold for formally smooth topological algebras and complete targets with arbitrary directed Artinian quotients, despite the invalid printed affine-compactness proof?',parent='Q:area-algebra',objects='O:commutative-rings ; O:pro-artinian-ring ; O:cohen-rings',asked_at=PAPER+':72-87',recorded_by=BY,date=DATE),
        dict(qid=POLYNOMIAL_Q,question='Does finite solvability imply simultaneous solvability for arbitrary systems of polynomial equations over an infinite field?',parent='Q:area-algebra',objects='O:commutative-rings',asked_at=resolved[LABELS[6]][0],recorded_by=BY,date=DATE),
    ]
    index_rows['OBJECTS.tsv'] += [
        dict(oid='O:pro-artinian-ring',name='Complete linearly topologized ring with Artinian discrete quotients',also_written_as='pro-Artinian ring ; C ; C/U_lambda ; inverse limit of Artinian rings',defined_at=resolved[LABELS[4]][0],recorded_by=BY,date=DATE),
        dict(oid='O:artinian-modules',name='Artinian modules and affine finite-support equations',also_written_as='Artinian R-module ; M_i ; descending chain condition ; affine linear equation',defined_at=resolved[LABELS[0]][0],recorded_by=BY,date=DATE),
    ]
    # Full original source inventory and printed identities are kept distinct.
    for p in printed:
        inventory[p['item_id']] = p
    inventory[BERGMAN] = dict(item_id=BERGMAN,source_run='outside:Bergman2011',source_file=bergman_cite,kind='lemma',
        statement_short='Discrete Artinian modules and products of linearly compact modules are linearly compact, with compactness defined using closed cosets.',volume='III.D',paper=PAPER,printed_label='',merged_into='',same_as='',
        state='cited classical dependency; used and rechecked',recorded_checks='',your_check='CE-VOL-III-D-01-BERGMAN',
        check_outcome='Opened exact primary statements; finite-support closed-coset deduction checked. No source text included in the return.',credited_to='George M. Bergman; classical linear compactness, with earlier references in his paper.',
        notes='Outside dependency added in this run, separate from the original 7,345 source-ledger identities. Author TeX SHA256 c9448364749da8306d4596fef1194ad4a81855c8feb8ce648a786eadcab12a8c.')
    upsert(OUT/'VOL_III_D_SCHEMES_inventory.tsv',inv_fields,list(inventory.values()),['item_id'])
    for filename, schema in SCHEMAS.items():
        fields=schema.split()
        keys = {'LINKS.tsv':['a','kind','b'], 'CHECKS.tsv':['eid','date','who','type','scope'],
                'TODO.tsv':['action','target']}.get(filename,[fields[0]])
        upsert(OUT/'INDEX_STAGING'/filename,fields,index_rows[filename],keys)
    upsert(OUT/'CHECK_EVENTS.tsv',EVENT_FIELDS,events,['event_id'])
    upsert(OUT/'VOL_III_D_SCHEMES_STACKS_HOMES.tsv',HOME_FIELDS,homes,['eid'])
    upsert(OUT/'CROSSWALK.tsv',CROSS_FIELDS,crosswalk,['eid'])
    upsert(OUT/'STACKS_ERRATA.tsv','tag label file line printed_text proposed_text reason read_at recorded_by date'.split(),[],['tag','line'])
    records_path=OUT/'stacks_units/RECORDS.jsonl'
    old_units={r['renders']:r for r in [json.loads(x) for x in records_path.read_text().splitlines()] } if records_path.exists() else {}
    old_units.update({r['renders']:r for r in unit_records})
    records_path.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in old_units.values()))
    (unit_dir/'UNIT_ORDER.txt').write_text('\n'.join(LABELS)+'\n')
    # Assembly file is a run-owned build harness, not a copy of a Stacks chapter.
    assembly = r'''% Original verification harness, CC0-1.0.
\documentclass[11pt]{article}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{amsmath,amssymb,amsthm}
\usepackage[margin=27mm]{geometry}
\usepackage{hyperref}
\newtheorem{theorem}{Theorem}
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{proposition}[theorem]{Proposition}
\theoremstyle{definition}
\newtheorem{example}[theorem]{Example}
\setlength{\emergencystretch}{2em}
\begin{document}
\section*{Formal smoothness and pro-Artinian targets}
'''+''.join('\\input{'+str(unit_dir/label)+'.tex}\n' for label in LABELS)+r'''
\bibliographystyle{plain}
\bibliography{'''+str(unit_dir/'more-algebra')+r'''}
\end{document}
'''
    check_dir=ROOT/'work/unit_checks/more-algebra'
    check_dir.mkdir(parents=True,exist_ok=True)
    (check_dir/'verify_units.tex').write_text(assembly)
    summary=dict(source_ledger_identities=7345,printed_results_added=8,outside_dependencies_added=1,
                 inventory_total=len(inventory),first_paper_units=8,current_events_written=len(events),
                 first_paper_same_links=5,dossier_same_links=0,
                 paper_sha256=hashlib.sha256(TEXT.encode()).hexdigest(),
                 checks='Scoped human-readable records; no mathematical judgment inferred by this script.')
    (OUT/'checks/records/inventory_work/VOL_III_D_SCHEMES_first_paper_record_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    # Syntax and referential checks, not mathematical certification.
    for label in LABELS:
        rendered=(unit_dir/(label+'.tex')).read_text()
        assert rendered.count('\\label{')==1, label
        assert rendered.count('\\begin{proof}')==1, label
        assert 'Theorem~A' not in rendered and '\\cl{' not in rendered, label
        for ref in re.findall(r'\\ref\{([^}]+)\}',rendered):
            assert ref in LABELS, (label,ref)
    for home in homes:
        if home['relation']=='none':
            assert not any(home[k] for k in ['target_origin','target_tag','target_label','source_file','source_lines'])
    assert len({row['item_id'] for row in inventory.values()})==len(inventory)
    assert len({row['eid'] for row in crosswalk})==8
    print(json.dumps(summary,indent=2))


if __name__=='__main__':
    build()

#!/usr/bin/env python3
"""Paper VII full-clause identity comparison; no central index mutations."""
import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
D = ROOT / 'deliverables'
A = D / 'records/sa23_audit'
C = ROOT / 'work/ledger_cache'
P = 'paper/VOL_III_D_SCHEMES_07_adic_cohen.tex'
paper = (D / P).read_text()
sha = hashlib.sha256(paper.encode()).hexdigest()
source = {r['eid']: r for r in map(json.loads, (C / 'VOL_III_D_SCHEMES_source_records.jsonl').read_text().splitlines())}
source.update({r['eid']: r for r in map(json.loads, (C / 'paper07_polish_identities.jsonl').read_text().splitlines())})
ACTOR = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed by the runtime; worker /root/sa23_audit'

TA = 'theorem-noetherian-adic-cohen-lifting'
TB = 'theorem-topological-projectivity-preservation'
COT = 'lemma-adic-cotangent-quotient'
EXT = 'lemma-complete-coefficients-ext-vanishing'
FLAT = 'lemma-complete-adic-smooth-flat'
TENSOR = 'proposition-known-tensor-product-criteria'
TOWER = 'corollary-countable-projective-tower-flat'
COMP = 'proposition-complete-adic-flat-target-comparison'
NIL = 'lemma-nilpotent-flat-target-isomorphism'
ERROR = 'example-archive-cohen-comparison-source-target'
BCNEG = 'example-cohen-base-change-nonnoetherian'
BCPOS = 'corollary-cohen-base-change-noetherian-fibre'
REG = 'corollary-artinian-base-regular-sequence-projective-quotients'

DATA = [
 ('E:RESEARCH_SA23:SA23-A-14', COT, 'same full statement', 'Both statements assume Noetherian R and B, discrete R, arbitrary J-adic topology on B, and topological formal smoothness. Neither assumes completeness or finite generation of the projective differential quotient. The full original proof and current proof were read; the derived-fibre argument uses Noetherian unbounded residue detection, not a finite-generation Nakayama argument.'),
 ('E:RESEARCH_SA23:SA23-A-15', EXT, 'same full statement after expanding the referenced hypotheses', 'The added hypotheses are completeness and separation of B for J, and finiteness of N as a B-module. Every positive Ext vanishes. The original and new arguments both identify the derived inverse limit and check surjectivity of its Hom transition maps.'),
 ('E:RESEARCH_SA23:SA23-A-16', TA, 'same full statement', 'Full comparison retains square-zero kernel, Noetherian rings, specified reduction, completeness for the inverse-image ideal, flatness, topological formal smoothness, both separate module conditions, uniqueness of isomorphism class, and the additive derivation automorphism group. It asserts neither a unique isomorphism nor lifting over an arbitrary infinite adic base tower.'),
 ('E:POLISH_ALGEBRAIC_GEOMETRY:thm:adic@workbench_papers_paper_04_main', TA, 'same full statement', 'The complete paper04 ledger statement has exactly the same quantifiers, specified reduction, derivation automorphisms and both module-preservation clauses. Its full statement was read at S08:15931-15954. The original physical Polish proof is not available in this source cache and is not claimed freshly read. The unrelated thm:adic@main and its erroneous SA17 crosswalk are excluded.'),
 ('E:RESEARCH_SA23:SA23-A-17', 'Introduction credit paragraphs: EGA19.7.2,19.7.3; Perez2008 section1.3/Corollary4.3', 'known scope comparison retained; no whole theorem same link', 'The indexed remark distinguishes the known complete-local theorem, the different noncomplete local question, and pseudo-finite-type affine formal-scheme lifting. The exact scope is retained. No arbitrary noncomplete local result or documentary first-publication claim is inferred.'),
 ('E:RESEARCH_SA23:SA23-A-18', TB + '(i)', 'exact proper clause of the combined theorem; no whole same', 'The original formal-projectivity preservation lemma needs no completeness or formal smoothness. The new B(i) retains that full scope and the continuous lifting definition over discrete base rings. Theorem B as a whole additionally contains the separate strict-projectivity clause.'),
 ('E:RESEARCH_SA23:SA23-A-19', TB + '(ii)', 'exact proper clause of the combined theorem; no whole same', 'The stronger projective-quotient condition additionally requires B complete and separated. The proof uses arbitrary-rank projective lifting, product reconstruction, and an explicit Artin-Rees proof of inverse continuity. Neither the weaker A18 conclusion nor a merely algebraic product isomorphism substitutes for this clause.'),
 ('E:DOSSIER_EGA_SGA:C-SA23-ega-014', COMP + ';' + NIL, 'full mathematical criterion retained with explicit ambient hypotheses; no documentary identity claim', 'The complete archive criterion includes closed base-ideal extensions, complete separated adic source and target, all quotient comparisons, the homeomorphism on reduction, the associated-graded equivalent condition, and flatness on the TARGET quotients. The source begins midstatement; current explicit ambient hypotheses make a concrete valid formulation without inventing its lost opening. The nilpotent algebraic ingredient is separately proved.'),
 ('E:DOSSIER_EGA_SGA:C-SA23-ega-015', TENSOR + ', first assertion; Stacks059K(1) implies (2)', 'known full assertion is one proper clause of the combined unit', 'For an arbitrary ring, finite presentation of M suffices for commutation of tensor with arbitrary products. Stacks059K proves the stronger four-way characterization. The new combined proposition also states the distinct coherent-ring flat-product criterion; no whole-statement same link to that combined unit is made.'),
 ('E:DOSSIER_EGA_SGA:C-SA23-ega-016', TENSOR + ', second assertion;' + TOWER, 'both clauses retained and sharpened from Noetherian to coherent rings', 'The source combines product flatness and countable-cofinal split projective inverse limits. Current units separate them, retain arbitrary ranks and chosen noncanonical splittings, and use the known coherent-ring criterion. No uncountable inverse-limit assertion is made.'),
 ('E:DOSSIER_EGA_SGA:C-SA23-ega-017', ERROR + ';' + COMP + '; explicit module definitions', 'literal comparison clause refuted; precise repair separate; undefined-P formulation gate retained', 'The source record combines Theorem4.6(i) with the false source/target equivalence of (ii). The dual-number example disproves the literal (ii) under both explicit module interpretations. Flat-target comparison supplies a proved replacement; it is not a silent emendation of every B in the original. The undefined symbol P prevents identification of the complete original general equivalence.'),
 ('E:DOSSIER_EGA_SGA:C-SA23-ega-018', TA + ';' + TB + '; known local Stacks07NQ; definition discussion', 'compound definition/uniqueness/local-fibre record clause-covered', 'The square-zero uniqueness clause is supplied by A, and finite nilpotent bases by iteration. The local fibre equivalence is known07NQ. The broad historical definition and the later field-fibre definition are distinguished. This record is not a single theorem identical to A, and neither the completed-base-change slogan nor an infinite-effectivity assertion follows from A.'),
 ('E:DOSSIER_EGA_SGA:C-SA23-ega-019', TA + '; finite-nilpotent iteration; known EGA19.7.2', 'infinitesimal and finite-nilpotent mathematical branches covered; broader documentary programme retained', 'Scan014 explicitly reduces the intended construction to square-zero steps. A proves that exact nonlocal complete-adic step, including both explicit module hypotheses; finite nilpotent layers iterate. The old separable-residue local example is contained in known EGA19.7.2. General infinite tower effectivity and identification of the lost P definition are not asserted.'),
 ('E:DOSSIER_EGA_SGA:C-SA23-ega-020', 'Known local-fibre paragraph; Stacks07NQ', 'the modern closed-fibre criterion is known; not the whole archival wording', 'The complete modern statement is the equivalence of maximal-adic formal smoothness with flatness and geometric regularity of the closed fibre, plus its field-base specialization. Stacks07NQ supplies exactly that criterion. An interpretation requiring geometric regularity of ALL fibres over arbitrary non-G bases is a different question; neither07NQ nor the present A asserts it.'),
 ('E:DOSSIER_EGA_SGA:MP-SA23-031', TA + ';' + TB + '; known EGA19.7.2', 'specified square-zero existence question solved; qualified broader question identity retained', 'Historical alias MP-SA23-ega-05. The full question and claim associations include the general topological Cohen-lifting programme and surrounding local criteria. The exact square-zero Noetherian complete-adic existence gate is closed with both explicit module conditions. P is still documentary ambiguity; infinite effectivity is not silently included.'),
 ('E:DOSSIER_EGA_SGA:SA23-123', COMP, 'closedness clause and inverse-limit proof explicitly retained', 'The source insists that all I_lambda B and I_lambda C are closed before taking inverse limits. The current proof checks both injectivity and surjectivity, including a cofinal sequence for approximation and joint refinements for arbitrary fixed lambda. It does not remove the closedness hypothesis.'),
 ('E:DOSSIER_EGA_SGA:SA23-124', COMP + ';' + NIL, 'flat-target and associated-graded clause retained; historical reference unresolved', 'The diagram proves the graded comparison from reduction and flatness of the target. The current finite nilpotent-filtration proof and explicit graded equivalence retain that mathematical content. The author’s tentative ChapterIII locator is not presented as a successfully retrieved exact primary passage.'),
 ('E:DOSSIER_EGA_SGA:SA23-125', TENSOR, 'both mathematical clauses retained; second uses stronger known coherent scope', 'The first clause is arbitrary-ring finite-presentation tensor/product commutation. The page’s hypothesis that every finite module is finitely presented implies the ring is Noetherian (apply it to every cyclic quotient). The new coherent-ring product-flatness conclusion is broader and explicitly credited to the known criterion. No whole same link.'),
 ('E:DOSSIER_EGA_SGA:SA23-126', TOWER, 'sharpened ring hypothesis with the same countable splitting conclusion', 'The exact product is P0 times the product of successive kernels, with chosen sections and the inverse-limit/product topology. Coherent rings suffice instead of the page’s stronger finite-module presentation hypothesis. The result is not asserted for arbitrary uncountable projective systems.'),
 ('E:DOSSIER_EGA_SGA:SA23-127', ERROR, 'same contextual mathematical counterexample', 'Both specify A=B=Q[epsilon]/epsilon^2, I=(epsilon), C=Q, the quotient map, identity reduction, and nonzero kernel. The new proof explicitly verifies completeness, closed ideals, source flatness/formal smoothness, and both candidate module conditions. The source/target replacement remains a separate mathematical repair and not a claim about missing ink.'),
 ('E:DOSSIER_EGA_SGA:SA23-128', 'Introduction and archive comparison terminology', 'documentary definition comparison retained; not a theorem identity', 'The draft definition is complete plus P plus formal simplicity. The published EGA19.8.1 definition requires flat complete local rings with closed fibre a separable field; k[[t]] over k is an example distinguishing them. The later rewrite request does not withdraw all local results, and is not equated with the new lifting theorem.'),
 ('E:DOSSIER_EGA_SGA:SA23-129', BCNEG + ';' + BCPOS, 'unrestricted closure claim refuted; valid Noetherian refinement separate', 'The exact base-change slogan is scan014:13-14, with the definition on013. The discrete K=Q(t1,t2,...) example has both candidate module properties, but K tensor_Q K is non-Noetherian; dual-number derivations prove a strict chain of diagonal ideals. The separate completed-base-change corollary imposes the precise Noetherian closed-fibre tensor hypothesis and cites the established completion, formal-smoothness and module-base-change inputs. These are not equal statements.'),
 ('E:DOSSIER_EGA_SGA:SA23-130', TA, 'the requested square-zero mathematical assertion is answered; stronger theorem not whole same', 'This item asks for the square-zero flat/formally-smooth complete lift with specified reduction. A answers it with fully stated Noetherian and topology hypotheses and also proves automorphisms and both module conditions. The question identity and its historical separable-residue-only source proof remain separate from the stronger answer.'),
 ('E:DOSSIER_EGA_SGA:SA23-131', REG, 'separate parameter-quotient clause proved under broader explicit hypotheses', 'The exact statement concerns powers of lifted regular parameters, cofinal ideals, flatness of their quotients, and projectivity over an Artinian base. The new corollary requires a flat local Noetherian map with Artinian base and a fibre regular sequence generating a primary ideal; it does not require a regular fibre, completeness, a rank bound, or separability. Full Stacks07DV,00MG,051G statements and displayed proofs were read and the cofinality argument was checked. It is a credited deduction from known inputs, not a consequence of A19. The source I_n/J_n alternation remains documentary.'),
 ('E:DOSSIER_EGA_SGA:SA23-132', 'Historical canceled note only', 'canceled source/literature pointer retained', 'The canceled expectation that finite radicial multiplicity can be removed and Serre’s Mac Lane1940 pointer are not an active theorem or a verification of that cited paper. Known07NQ supplies the unrestricted modern local criterion by an explicitly different verified source.'),
 ('E:DOSSIER_EGA_SGA:SA23-133', 'Known local-fibre paragraph; Stacks07NQ', 'known criterion removes temporary source restrictions; no whole historical proof identity', 'The current known theorem has no finite-radicial-multiplicity or equal-maximal-ideal hypothesis. Those were temporary source assumptions. The finite free radicial descent proof on the leaf is not attributed the full later scope. The record also includes surrounding definition/editorial material, so it is not identical to a standalone criterion.'),
 ('E:DOSSIER_EGA_SGA:SA23-134', 'Field-base local criterion via Stacks07NQ; broader regular-map interpretation separate', 'proper local/closed-fibre clause covered; no unqualified whole closure', 'The field-base question is answered by the known criterion. The bracketed phrase universal regularity for arbitrary local maps can mean more than closed-fibre regularity; complete-local07PM or the following Andre theorem has additional hypotheses. Preserve the broader interpretation rather than promote07NQ to an all-fibres result over arbitrary bases.'),
 ('E:DOSSIER_EGA_SGA:SA23-104', 'Known local closed-fibre clause only', 'one proper branch of a four-question omnibus', 'The full item also asks adic versus discrete smoothness, openness/localization of fibrewise smoothness, and openness of flatness. Paper VI treats the precise power-series branch; Paper VII’s known local criterion does not close the remaining openness questions or every possible interpretation of universal regularity.'),
 ('E:DOSSIER_EGA_SGA:D11-10006', 'Documentary context of the end of the Cohen draft', 'packet-level coverage only', 'The complete item is an overview of cote22 scans017-030, including topology/open-locus questions, differential counterexamples and reused divisor/idele typescript. The local comparison and definition discussion cover only the specified Cohen portion. It is not wholly solved by A or B.'),
]

EXCLUDED = [
 ('E:POLISH_ALGEBRAIC_GEOMETRY:thm:adic@main', 'The full statement defines an alpha_p subfunctor and concerns adic continuity and failure of an open modularity locus. It is the paper03 theorem, not paper04 Cohen lifting. Do not import the erroneous outgoing paper04-to-SA17 link whose map actually describes paper03.'),
 ('E:DOSSIER_EGA_SGA:SA23-17', 'This canonical dossier item concerns the additive zero (0,1) in an augmented Chern ring on cote2. The local label SA23-17 in sweep3/SA23/H0D5 refers to the different Cohen draft packet and must remain file/run-qualified.'),
 ('E:DOSSIER_EGA_SGA:SA23-166', 'Page counts and packet extent only; no mathematical statement is represented.'),
 ('E:DOSSIER_EGA_SGA:SA23-167', 'Pagination/source-witness observations only; no mathematical duplicate.'),
 ('E:DOSSIER_EGA_SGA:D11-10005', 'Bibliographic pointers in offprints and the canceled Mac Lane note. A pointer does not certify the cited theorem, and no fresh Mac Lane primary-source opening is claimed.'),
 ('E:DOSSIER_EGA_SGA:C-SA23-ega-055', 'Relative pro-Tor comparison for finite modules over local Noetherian maps, with a Cohen factorization proof. This is not the adic algebra lifting theorem or its formal-projectivity preservation clause.'),
 ('E:DOSSIER_EGA_SGA:C-SA23-ega-056', 'Minimal Cohen factorization of a complete local target with prescribed closed-fibre cotangent degrees. The factorization target, minimality and arbitrary residue extension differ from lifting a prescribed square-zero reduction.'),
 ('E:DOSSIER_EGA_SGA:C-SA23-ega-060', 'Equivalence between local finite-module flatness and topological formal projectivity. A18 only preserves an already given module property across a flat square-zero base extension; it does not prove this general equivalence.'),
 ('E:DOSSIER_EGA_SGA:MP-SA23-044', 'Deligne’s direct pro-Tor-vanishing question is separate from the square-zero Cohen-lifting programme.'),
 ('E:DOSSIER_EGA_SGA:C-SA23-ega-021', 'Adic-to-discrete formal smoothness was treated in Paper VI with exact power-series scope. It is not implied by the present adic lifting theorem.'),
 ('E:DOSSIER_EGA_SGA:SA23-135', 'The adic-to-discrete question and characteristic-zero power-series obstruction are Paper VI scope, not duplicate Cohen-lifting identities.'),
]

def write(path, data):
    with path.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(data[0]), delimiter='\t', lineterminator='\n')
        w.writeheader()
        w.writerows(data)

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
write(A / 'VOL_III_D_SCHEMES_paper07_identity_map.tsv', rows)
write(A / 'VOL_III_D_SCHEMES_paper07_related_exclusions.tsv', [dict(existing_id=e, reason=n, full_available_statement=source[e]['statement_text']) for e,n in EXCLUDED])

occurrences = [
 dict(qualified_occurrence='sweep3/SA23/SA23-17 (H0D5)', source='source/notes/sweep3/SA23/readings/C_22_23_26_161-5.md:28-58',
      role='Full note packet on cote22 scans010-018: comparison, products, Cohen definitions, lifting and local criteria',
      canonical_id='No canonical E:RESEARCH_SA23:SA23-17 is inferred from this local packet label; the dossier SA23-17 is a Chern-ring item',
      covered_by=TA+';'+TB+';'+COMP+';'+TENSOR+';'+TOWER+';'+ERROR,
      comparison='Full note clause read. Its earlier claim that B-to-C emendation settles every condition is retained as historical, not adopted beyond the explicit counterexample and proved repair.'),
 dict(qualified_occurrence='sweep3/SA23/SA23-17 dependency row', source='source/notes/sweep3/SA23/DEPENDS.tsv:2',
      role='Historical dependency summary for Theorem4.6 and Corollaries4.8-4.13', canonical_id='Qualified note occurrence only',
      covered_by='Exact current dependency proofs and citations are separately logged',
      comparison='The row cites absent earlier sections and an EGA0_III locator; a dependency listing is not a successful opening or new proof event.'),
]
write(A / 'VOL_III_D_SCHEMES_paper07_note_occurrences.tsv', occurrences)

bad = []
with (ROOT / 'source/RESULTS_LEDGER_20261128/tables/LINKS.tsv').open() as f:
    for r in csv.DictReader(f, delimiter='\t'):
        if r.get('a') == 'E:POLISH_ALGEBRAIC_GEOMETRY:thm:adic@workbench_papers_paper_04_main' and r.get('b') == 'E:RESEARCH_SA17:A:L2-counterexample':
            bad.append(dict(r, current_disposition='REJECTED: source map describes the unrelated paper03 alpha_p/modularity theorem; not a Cohen-lifting dependency or generalization.'))
assert len(bad) == 1
write(A / 'VOL_III_D_SCHEMES_paper07_rejected_source_link.tsv', bad)
summary = dict(identities=len(rows), core_research_identities=6, exact_polish_statement=1,
               exclusions=len(EXCLUDED), qualified_note_occurrences=len(occurrences), rejected_source_links=len(bad),
               manuscript_sha256=sha, current_status='coverage audit only; no Paper VII central integration; SA23-131 separately proved by the explicit parameter-quotient corollary',
               whole_same_candidates=['SA23-A-14','SA23-A-15','SA23-A-16','Polish thm:adic@workbench_papers_paper_04_main','SA23-127 (contextual dual-number example)'],
               date='2026-11-29')
(A / 'VOL_III_D_SCHEMES_paper07_identity_summary.json').write_text(json.dumps(summary, indent=2)+'\n')
print(json.dumps(summary, indent=2))

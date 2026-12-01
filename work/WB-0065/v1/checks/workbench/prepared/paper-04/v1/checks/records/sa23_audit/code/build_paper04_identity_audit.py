#!/usr/bin/env python3
"""Author-reviewed scope map for the evolving fourth paper; no central mutation.

The data are mathematical comparisons, not keyword-based identity inference.
Run only after reading the source statements and the stated draft clauses.
Unprinted clauses remain explicit; this audit itself does not extract units.
"""
import csv
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / 'records/sa23_audit'
CACHE = ROOT / 'work/ledger_cache'
PAPER = ROOT / 'paper/VOL_III_D_SCHEMES_04_henselian_comparison.tex'
MODEL = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed by the runtime'
DATE = '2026-11-29'
R1 = 'E:RESEARCH_SA22:'
R2 = 'E:RESEARCH_SA22_run2:'

# Relations concern the entire existing identity, unless explicitly called a
# proper clause. A list of labels is a coverage route, never a same relation.
DATA = [
 (R1+'thm:B3-21', 'proposition-known-henselian-criteria;example-one-sheaf-kummer', 'split across clauses',
  'The source equates henselianity, all-torsion H0, and all-torsion cohomology, and separately refutes testing one fixed sheaf. The draft affine clause now includes the torsion H0 test and even the F2-vector-space test. Its qcqs geometric/global-sections clauses are additional. The fixed-sheaf boundary needs its separate example; no whole-proposition same merge.'),
 (R1+'thm:B3-fujiwara', 'theorem-known-nonabelian-henselian-comparisons', 'broader containing-open scope retained',
  'The source allows every open U containing Spec(A) minus V(I), not just the punctured spectrum. A statement for that punctured spectrum alone covers a proper special case. HHW Corollary 2.36 with Notation 2.33 has the full containing-open scope, a finitely generated ideal, and torsion sheaves of spaces; the abelian source follows via K(F,q).'),
 (R2+'B:henselian', 'proposition-known-henselian-criteria', 'proper clause same',
  'Exact arbitrary-ring/ideal affine henselian iff all-set H0 criterion, all torsion groups in every degree, and completeness/henselization consequences. This is one proper clause of the combined current proposition, not its entire statement.'),
 (R2+'B:henselian-general', 'proposition-known-henselian-criteria;proposition-pippi-proper-pair', 'split across exact clauses',
  'The qcqs finite-clopen criterion and henselian global-section ring are in the first label. The source additionally treats X proper over an arbitrary Noetherian ring A under H0, with Z its I-fibre and no henselian hypothesis on (A,I); that entire proper clause is in the separate Pippi proposition. The already-henselian-base proposition is not an equal substitute.'),
 (R2+'B:H1-gate', 'proposition-supported-cohomology-obstruction', 'covered with explicit all-abelian low-degree clause',
  'Same no-quasi-compactness H0 hypothesis; full faithfulness for finite etale covers; H1 injectivity for every group sheaf; all-torsion comparison iff supported q>=2 vanishings; cd<=1 consequence. Current H0/H1 supported vanishings are explicitly for every abelian sheaf, which follows from the source all-group H1 assertion. No finite or bounded-exponent restriction is introduced.'),
 (R2+'C:torsion-degree-two-reduction', 'proposition-cyclic-torsor-test', 'same',
  'Full qcqs H0 hypothesis; equivalent supported H2 vanishing, all-torsion H1 surjectivity, and constant prime-power cyclic torsor lifting on every finite X-scheme; finite-presentation refinement and H2 injectivity are both retained. The source is explicitly a known SGA4 deduction, not a new finite-cover criterion.'),
 (R2+'C:henselian-flat-trait-proper@C_subject21_DVR', 'corollary-flat-local-properness', 'proper special case',
  'Henselian DVR, flat separated finite-type X, every closed point in the special fibre (H0 suffices), implies proper. The other source copy and CSV register have the same entire mathematical assertion; there is only minor wording and additional citation/explanation in the copied proof. Current flat-local statement allows any positive-dimensional Noetherian henselian local base.'),
 (R2+'C:henselian-flat-trait-proper@part_B', 'corollary-flat-local-properness', 'proper special case; exact source duplicate',
  'Full hypotheses and conclusions agree with the C_subject21_DVR copy. Text differs only in wording of the closed-point weakening; proof differences add its explanation and a Stacks citation. This source-to-source equivalence does not make the more general current corollary an equal statement.'),
 (R2+'B.16', 'corollary-flat-local-properness', 'proper special case; exact register duplicate',
  'The CSV identity states the same henselian-DVR flat-properness result including the closed-point weakening and no excellence/completeness. It is a distinct ledger identity even though its theorem text duplicates the two TeX occurrences; no separate proof is attached to the CSV row.'),
 (R2+'C:henselian-trait-comparison', 'theorem-noetherian-henselian-comparison;corollary-flat-local-properness', 'proper special case',
  'Source: separated finite-type X over a henselian DVR, with H0 for the closed fibre; no flatness or properness. The main theorem covers every Noetherian henselian ring pair under the weaker closed-point condition. The DVR sentence is a stated specialization, not the whole main theorem.'),
 (R2+'C:henselian-proper-closed-fibre', 'corollary-proper-or-affine-closed-fibre', 'proper clause strengthened',
  'Properness conclusion has exactly the source scope: arbitrary henselian (A,I), separated finite type, proper closed fibre, H0. The source only asserted the consequent torsion comparison when A is Noetherian; the current clause gives it for arbitrary A by known proper-pair comparison. The affine clause of the current corollary is separate.'),
 (R2+'C:henselian-affine-closed-fibre', 'corollary-proper-or-affine-closed-fibre', 'proper clause same',
  'X quasi-separated, Z affine closed, H0 for all etale sets: X affine and every torsion comparison holds. No initial quasi-compactness, finite-presentation, or Noetherian assumption is introduced. This is exactly clause (2) of the current combined corollary.'),
 (R2+'B:henselian-local-flat-proper', 'corollary-flat-local-properness;theorem-noetherian-henselian-comparison', 'covered across theorem and proper clause',
  'The original already uses the closed-point condition, not merely H0. Properness over positive-dimensional Noetherian henselian local bases is unchanged. Its all-torsion consequence is supplied by the main theorem; the current corollary also contains a separate nonflat DVR specialization.'),
 (R2+'C:local-curve-avoidance', 'lemma-local-curve-avoidance', 'same with redundant radical conclusion',
  'Both assume a Noetherian local domain and nonzero nonunit h, and produce p avoiding h with dim(B/p)=1. In that local one-dimensional domain every nonzero prime is maximal, so sqrt(p+(h))=m follows already. Its explicit addition is not a new scope assertion.'),
 (R2+'C:henselian-horizontal-proper', 'proposition-horizontal-properness', 'same',
  'All hypotheses match: Noetherian henselian pair, integral separated finite-type scheme whose generic point is outside the closed fibre, every closed point in that fibre. Both conclude properness without flatness, locality, excellence, catenarity, normality or finite normalization.'),
 (R2+'C:henselian-noetherian-pair-comparison', 'theorem-noetherian-henselian-comparison', 'same cohomology theorem; geometric clause separate',
  'Exact arbitrary Noetherian henselian base, separated finite type, closed-point condition, all torsion sheaves with no uniform exponent and all nonnegative degrees. Horizontal properness is a separately proved stronger geometric assertion, not silently part of this source theorem.'),
 (R2+'C:henselian-noetherian-closedpoint-criterion', 'corollary-closed-point-criterion', 'expanded equivalence',
  'The source states closed points in Z iff all-set H0 and gives all-degree torsion comparison as a consequence. The current corollary explicitly adds equivalence with all-degree all-torsion comparison; its converse follows from a nonzero torsion skyscraper at a closed point outside Z. Preserve the extra reverse implication in the map.'),
 (R2+'C:Nagata-input', 'lemma-nagata-fractions', 'same',
  'Exact existential tuple: henselian normal local domain R, nonzero d in its maximal ideal, R[1/d]=Frac(R), ab=d, and all four exclusions a,a^-1,b,b^-1 not in R. The chosen numerical valuation witnesses are a proof presentation, not a distinct existential identity.'),
 (R2+'C:Goldman-branches', 'lemma-normal-overring-two-branches;theorem-torsion-comparison-counterexample', 'strengthened branch lemma; consequence explicit in main proof',
  'Source requires the full Nagata-input tuple, including henselianity, Goldman property and inverse exclusions. The new branch lemma only needs normal local R, ab=d nonzero in its maximal ideal, a,b not in R, and constructs B inside the same fraction field. Goldman identity is conditional, henselianity and inverse exclusions unnecessary. Source disconnected V(d) cap D(a+b) consequence is proved explicitly in the main theorem proof.'),
 (R2+'C:Goldman-double-conditional', 'proposition-goldman-double', 'strengthened',
  'Same strictly henselian local Goldman domain and nonempty disconnected punctured closed-fibre input. Current statement also records integrality, Cartier divisor, optional normality, cohomology formula for every abelian group, and a split copy of that group. Original finite cyclic conclusion is a proper consequence. Its sentence saying ring existence was not constructed is historical and is superseded by the later source/main theorem, not an unresolved mathematical premise.'),
 (R2+'C:Jacobson-localization-double-conditional', 'proposition-jacobson-overlap-double', 'strengthened; distinct from Goldman input',
  'Strictly henselian local ring need not be a domain; I arbitrary in the maximal ideal; connected nonempty U=Spec(A_h); IA_h in its Jacobson radical; disconnected T. Current formula for all abelian groups and direct summand strengthens the original finite cyclic failure. Do not merge this input with the special Goldman-domain construction.'),
 (R2+'C:Goldman-dimension-two-conditional', 'corollary-dimension-two-goldman-input', 'same conditional ring criterion; enhanced downstream conclusion',
  'Normal local Goldman domain of dimension exactly two with two height-one primes supplies the double input after strict henselization. Neither source nor current proof claims existence of such a dimension-two ring. The unconditional construction has two branches but is not asserted to have dimension exactly two.'),
 (R2+'C:subject21-torsion-counterexample', 'theorem-torsion-comparison-counterexample', 'strengthened',
  'Original whole statement only guarantees qcqs X, principal closed Z, universal H0 and H1 failure for every constant Z/n. Current whole theorem adds normal integral X, effective Cartier Z, a split copy of Z/n, nonseparatedness, non-Noetherianity, and the two-strict-local-affine description. Those extra conclusions require the actual current construction and must not be erased by a same link.'),
 (R2+'B:henselized-affine-cover', 'proposition-henselized-affine-cover', 'same full statement; final manuscript read',
  'Exact source includes fpqc and v covering, torsion etale cohomological descent, finitely many chosen affine opens merely containing Z, and henselian chart pairs. It makes no claim that Cech intersections are henselian. Coverage requires all these clauses, not only surjectivity.'),
 (R2+'B:henselized-Cech-obstruction', 'proposition-henselized-cech-obstruction', 'same full statement; final manuscript read',
  'Exact characteristic-zero k[[x,t]] localization/henselization self-intersection has a nonzero idempotent killed modulo t. Includes noninjective H0, its occurrence for the redundant cover {X,D(x)}, and failure of the henselized intersection to be an arc-cover (proof also gives not a v-cover). This is separate from the unconditional global torsion counterexample.'),
 (R2+'B:H0-counterexample', 'example-one-sheaf-kummer', 'same full statement; final manuscript read',
  'Exact elementary fixed-sheaf witness is G_m over C with point 1 and mu_n, n>1; H0 agrees and H1 does not. Different from the dossier P1/H2 witness; both refute one-fixed-sheaf testing but are not the same example.'),
 (R2+'B:constant-integer-rigidity', 'proposition-nodal-integer-counterexample', 'same full statement; final manuscript read',
  'Must retain A=f-adic completion of C[x,y], f=y^2-x^2(x+1), A regular integral Noetherian henselian, universal H0, H1(X,Z)=0 and H1(Z,Z)=Z, plus all-torsion comparison for the same pair. AHHR Example3.1 is known credit, not a fresh counterexample.'),
 (R2+'B:nontorsion-rigidity', 'proposition-additive-inverse-image-counterexample', 'same full statement; final manuscript read',
  'Exact affine pair B=(C[[t]][x])^h_(t), Z=A1_C, all-set H0; H1(X,O_X)=0 while H1(Z,i^-1 O_X) is nonzero. Inverse image is in abelian etale sheaves and is not O_Z. Primary GKU theorem/source and its proof are the other worker\'s audit scope.'),
 (R2+'B:Fujiwara', 'theorem-punctured-henselian-completion;theorem-known-nonabelian-henselian-comparisons', 'proper abelian punctured clause',
  'Exact punctured-completion comparison for a henselian pair with finitely generated ideal, arbitrary torsion abelian sheaf and all degrees. HHW spaces statement contains it. Run1 permits larger opens; neither is a theorem comparing a punctured scheme with a closed fibre.'),
 (R2+'B:subject21', 'all subject21 labels and known nonabelian comparison background', 'compound coverage; no whole same link',
  'Aggregate statement combines affine, geometric H0, Pippi proper, DVR, affine closed fibre, main Noetherian finite-type result, horizontal/flat properness, completeness/henselization, punctured completion, torsion spaces/profinite shapes, constant-Z and inverse-image-O failures, unconditional torsion counterexample, supported obstruction and cyclic-torsor test. Preserve as an aggregate identity with clause routes. Inherited special_case_of 09Z8 is valid only for its affine clause.'),
 (R2+'B:subject15', 'theorem-known-nonabelian-henselian-comparisons', 'proper henselian shape clause only',
  'The full source separately states field schematization and proper henselian profinite etale homotopy comparison. Only the latter clause is covered here, by the known HHW Corollary2.34. The schematization theorem is neither rechecked nor consolidated into the present comparison theorem.'),
 (R2+'U:henselian-comparison', 'historical unresolved register; current positive and negative main theorems', 'mathematical gate closed; original-source documentary gate disclosed',
  'The full question body is present in sections/unresolved.tex, lines35-87, label U:henselian-comparison; the earlier extractor retained only its CSV shorthand. It explicitly closes the general mathematical gate by the counterexample plus positive replacement classes. Its only remaining stated gate is direct retrieval of original Gabber1994 and Fujiwara1995 passages and definition dependencies. Current proofs substitute opened exact Stacks/Bhatt-Mathew/Haine-Holzschuh-Wolf forms; this is not successful original retrieval. Preserve the question identity and distinguish mathematical settlement from that documentary limitation.'),
]

DOSSIER = [
 ('E:DOSSIER_STRATIFIED_FORMS_TEACHING:D14-3030', 'archive cote66/004; criteria and fixed-sheaf boundary', 'question/reconstruction; no same link', 'The authorial phrase asks whether degree zero suffices. The dossier adds an affine henselian torsion reconstruction and a P1/point constant-Z/ell H2 counterexample. The current G_m/H1 example is a different witness.'),
 ('E:DOSSIER_STRATIFIED_FORMS_TEACHING:CL-SA22-057', 'main positive/negative; criteria; coefficient boundaries; known spaces comparison', 'compound question/reconstruction; no same link', 'Full statement, fate and our_results have different roles. Its inherited same link to the closed-point criterion describes one current-result clause, not equality with the whole question/reconstruction. Its archive quotation does not itself impose the later universal-set or torsion quantifiers.'),
 ('E:DOSSIER_STRATIFIED_FORMS_TEACHING:MP-SA22-041', 'main positive/negative; criteria; coefficient boundaries', 'problem identity retained', 'Separate problem-formulation and state-of-art reconciliation, not a theorem identity; the actual question and later mathematical statements are kept distinct.'),
 ('E:TEACHING_PRIMARY:R-Stacks09Z8:CL-SA22-057', 'proposition-known-henselian-criteria affine clause', 'known background identity; exact locators refined', 'Ledger stores source attribution/locators but no theorem body. Current attached 09ZH/09ZI statements and proofs were opened and compared. Section tag09Z8 is not itself an equal theorem statement.'),
 ('E:TEACHING_PRIMARY:HaineHolzschuhWolf2024:CL-SA22-057', 'proposition-proper-henselian-comparison;theorem-known-nonabelian-henselian-comparisons', 'known background identity', 'Current v2 primary source Definition1.9, Notation2.33 and Corollaries2.34/2.36 opened. Proper henselian comparison and containing-open completion comparison for torsion spaces and profinite shapes; not an extension of the new nonproper theorem to all sheaves of spaces.'),
]

def write_tsv(path, fields, rows):
    with path.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, delimiter='\t', lineterminator='\n')
        w.writeheader(); w.writerows(rows)

def main():
    source = {r['eid']:r for r in map(json.loads,(CACHE/'VOL_III_D_SCHEMES_source_records.jsonl').open())}
    source.update({r['eid']:r for r in map(json.loads,(CACHE/'sga_comparison_dossier_records.jsonl').open())})
    limited = {r['eid'] for r in map(json.loads,(CACHE/'sga_comparison_related.jsonl').open())}
    text = PAPER.read_text(); digest = hashlib.sha256(text.encode()).hexdigest()
    rows = []
    for eid,target,relation,note in DATA+DOSSIER:
        r=source[eid]; ps=r.get('physical_statement',{}); pp=r.get('physical_proof',{})
        if eid==R2+'U:henselian-comparison':
            qpath='returns/RESEARCH_SA22_run2/RESEARCH_SA22/sections/unresolved.tex'
            qt=(ROOT/'source'/qpath).read_text()
            a=qt.rfind(r'\begin{question}',0,qt.index(r'\label{U:henselian-comparison}'))
            b=qt.index(r'\end{question}',a)+len(r'\end{question}')
            r=dict(r,statement_text=qt[a:b])
            ps=dict(path=qpath,first=qt.count('\n',0,a)+1,last=qt.count('\n',0,b)+1)
        loc=lambda p: f"source/{p['path']}:{p['first']}-{p['last']}" if p.get('path') else ''
        missing=[x for x in target.split(';') if re.fullmatch(r'[a-z]+-[a-z-]+',x) and ('\\label{'+x+'}') not in text]
        rows.append(dict(existing_id=eid,kind=r['kind'],source_statement=r['statement_text'],
            statement_at=loc(ps) or r.get('metadata',{}).get('place',''),
            proof_at=loc(pp) or r.get('metadata',{}).get('proof',''),
            ledger_at=f"source/{r['ledger_file']}:{r['ledger_first_line']}-{r['ledger_last_line']}",
            aliases=r.get('metadata',{}).get('ids',''),
            target_coverage=target,relation=relation,comparison=note,
            in_limited_keyword_file='yes' if eid in limited else 'no',
            missing_draft_labels=';'.join(missing),draft_sha256=digest,
            current_action='coverage audit only; no central identity mutation or unit extraction',
            checker=MODEL,date=DATE))
    fields=list(rows[0]);write_tsv(OUT/'VOL_III_D_SCHEMES_paper04_identity_map.tsv',fields,rows)
    selected=set(r['existing_id'] for r in rows)
    exclusions=[]
    for e in sorted(limited-selected):
        r=source[e]
        exclusions.append(dict(existing_id=e,reason='SGA2 local Hurewicz/topological-depth result, not subject21 henselian comparison; keyword hit only.',statement=r['statement_text']))
    write_tsv(OUT/'VOL_III_D_SCHEMES_paper04_keyword_exclusions.tsv',['existing_id','reason','statement'],exclusions)
    summary=dict(date=DATE,checker=MODEL,source_draft_sha256=digest,
        identities=len(rows),research_identities=len(DATA),dossier_and_primary_background_identities=len(DOSSIER),
        identities_not_in_limited_keyword_cache=sum(r['in_limited_keyword_file']=='no' for r in rows),
        excluded_keyword_hits=[r['existing_id'] for r in exclusions],
        unresolved_printed_label_names=[dict(id=r['existing_id'],labels=r['missing_draft_labels']) for r in rows if r['missing_draft_labels']],
        no_central_mutation=True,this_audit_does_not_extract_units=True)
    (OUT/'VOL_III_D_SCHEMES_paper04_identity_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))

if __name__=='__main__':main()

#!/usr/bin/env python3
"""Original whole-object routing for cote161_1; no proof or central-record mutations.

Selection is mechanical. Only explicit manually authored ROUTES rows claim a
completed full reading. Partial tables remain outside central-overlay globs.
"""
from __future__ import annotations
import argparse,collections,csv,datetime,hashlib,json,re,subprocess,sys
from pathlib import Path
from VOL_III_D_SCHEMES_inventory import parse_blocks,split_place
BASE=Path(__file__).resolve().parents[2]
SOURCE=BASE/'source'
RECORDS=BASE/'records/inventory_work'
DEST=RECORDS/'cote161_1_work'
CACHE=BASE/'work/ledger_cache/VOL_III_D_SCHEMES_source_records.jsonl'
PREFIX='VOL_III_D_SCHEMES_dossier_cote161_1'
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed by runtime; 29–30 November2026'
DATE='2026-11-30'

ROUTES=r'''
D11-10034|item|III.B|conditional-tannakian-grading-and-semilinear-conjugation|The whole item gives a cocharacter only for a functorial tensor/unit-compatible grading of a neutral Tannakian fibre functor. The inverse-conjugation direction follows when the specified semilinear descent action preserves each graded summand, with coefficients and parameter transformed as stated. The separate lower de Rham/Tate comparison has unidentified objects and no admissibility hypotheses and is not certified.|Current017:14–41 is the grading context, distinct from017:44–59. The linked groupes016 is already separately routed. The source-concordance and old algebraic check are retained historically; no new handwriting attribution or comparison isomorphism follows from this general conditional calculation.
MP-SA23-146|problem|II|one-object-restricted-unit-test-needs-closure|The complete independent question asks for a one-object restricted test. The recorded two-element poset adjunction has a noninvertible unit even though restricted Hom maps are bijections, exposing the missing closure of the test subcategory under the relevant composite. It answers the precise counterexample request without invalidating the correctly qualified criterion.|Current004:20–62 with the separately listed004:43 and004:32 loci is whole-claim context, not a newly pinpointed question cue; historical combined5–59 remains distinct. Linked groupes001–003 and inherited Riehl context preserve the old proof history and answered status without new checking or a biographical explanation.
MP-SA23-147|problem|II|idempotent-adjunction-fixed-parts-and-edition-aware-reference|The complete problem concerns queried dotted-arrow identities and reflection/coreflection. Under the idempotence premise, triangle identities give the fixed-part equivalences and idempotent reflector/coreflector. The hypothesis is not dropped to claim this for every adjunction.|Current005:4–67 and006:4–46 are broad reviewed contexts, historical combined61–210 separate. The canonical latest Riehl online second-edition Proposition5.3.3 page199 locator is distinguished from the older first-edition page168. Its earlier reopening and proof remain historical, not a current literature search or new proof.
MP-SA23-148|problem|II|representability-and-adjoint-descent-through-reflector|The full question assumes a reflector with fully faithful right adjoint. A represented pullback functor inverts the units, so its representing object is local and the indicated right-adjoint formula descends. Hom subscripts and the source symbol are repaired only in the modern typed formulation; no general nonreflective descent is asserted.|Current007:16–40 and008:7–23 are claim contexts, with historical combined233–281 retained. Linked groupes006 and inherited Riehl reference preserve the exact bounded question and old resolution. No missing source typography is decided by the category argument.
MP-SA23-149|problem|II|inverse-pairing-self-braiding-sign|The whole independent question compares triangle-normalized inverse pairing with symmetry reversal. They differ by the self-braiding scalar and agree under trivial self-braiding. The odd superline is the recorded distinction between plus and minus signs. This is symmetric monoidal/Picard-category structure, not a statement about a Picard scheme or curve.|Current011:32 and013:4–7,14–34 are the linked claim contexts; historical combined443–466 keeps the live question. Batanin–Kock–Weber and groupes010/011 are inherited comparators. Cancellations or reformulations are not evidence of a failed research programme, and no fresh sign check is created.
MP-SA23-150|problem|II|exact-kan-extension-needs-topos-and-density-hypotheses|The complete problem distinguishes a positive left-exact Kan extension theorem for small finitely complete C and a Grothendieck topos target from the false arbitrary-cocomplete-target version. Set opposite supplies the initial-object/binary-product obstruction, while the source's nonempty-constant example uses its own premise. Strict generation here must mean density/full nerve, not mere arrow separation. The abelian fragment remains too incomplete to state a theorem.|Current016:6–40,43–52,55 are reviewed claim contexts, not exact question marks; historical517–575 remains separate. The Riehl Giraud theorem is only supporting characterization, not the exact extension theorem; inherited SGA4 references retain their scope. No undefined abelian symbols or cofinality shortcut is supplied.
MP-SA23-151|problem|II|density-presentation-versus-false-finality-shortcut|The complete independent question separates the essential-image preservation test from the asserted cofinality shortcut. Kelly's K-comodel condition requires an actual density presentation. Countable sets are dense and finite-colimit closed in Set, but the identity of the natural numbers cannot factor through finite initial segments, so the asserted functor is not final. Filteredness plus finite presentability provides a narrower repair.|Current018:40–47 and020:4–10,10–22,28 are whole-claim contexts, not inferred exact question marks; historical697–727 stays separate. Inherited Kelly5.56 and definitions5.49–50, reprint143–145, are the precise comparator; arbitrary unspecified internal-colimit preservation is not equivalent by assertion. No fresh finite check or generalized theorem is recorded.
SA23-903|item|II|functor-construction-container-with-component-separated-integration|The whole item retains pointwise finite-limit constructions with target-change preservation hypotheses, contravariant exactness obstructions and the dense left-exact topos characterization. Mere arrow separation is insufficient, and missing preceding theory definitions prevent an unrestricted completeness claim. Its positive presheaf universal-property component was assigned separately to SA23-738, so this item is not a duplicate of that component.|Current014:20–46 and016:6–40,55, with note-by-note016:43–55 and related contexts, are retained separately from historical469–575. The Pi/Gamma glyph remains unresolved, while the interrogative and quantifier changes are grammatical. The nonempty-constant and stronger initial-object obstructions keep their respective hypotheses. A source-review completion marker is not a proof check for every clause.
SA23-904|item|III.B|detached-de-rham-tate-endpoint-remains-unidentified|The complete item was narrowed to the lower detached comparison endpoint: the final P, P-to-f, G-prime and filtered symbols lack definitions, coefficient-field specification and admissibility assumptions. Naming a Tate object does not identify a paper or an unconditional comparison theorem. The earlier grading/cocharacter component has already been assigned to SA23-265 and is distinct from this residual endpoint.|Current017:44–59, historical621–636, with older broader579–636 witness preserved. A relation to the161-5 comparison is a link, not an exact identification of its residual questions. The included older conjugation quote does not restore that component to this narrowed statement or certify the final isomorphism.
SA23-905|item|II|dense-kan-extension-and-separated-symbol-and-finality-errors|The entire item contains the dense left-Kan extension, essential-image conditions and an invalid finality shortcut. Finite-colimit closure and density alone fail for countable sets versus finite initial segments; the repaired factorization requires filteredness and finitely presentable source objects. Kelly's precise K-comodel relations remain distinct from unspecified internal-colimit preservation.|Current018:12–38,40–47 and020:4–10,10–22,28, historical639–727. Preserve the inverse-limit glyph beside inductive-limit words, swapped double indices, and ill-typed beta-versus-alpha expression as separate editorial corrections. A consistent type correction does not prove the false finality claim, and grammar adds no new quantifier.
'''

def sha_obj(value):
    return hashlib.sha256(json.dumps(value,sort_keys=True,ensure_ascii=False).encode()).hexdigest()

def sha_file(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for part in iter(lambda:f.read(1024*1024),b''):h.update(part)
    return h.hexdigest()

def read_tsv(path):
    with path.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))

def write_tsv(path,rows):
    assert rows
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
        w.writeheader();w.writerows(rows)

def already_routed():
    """Use the fixed completed baseline, so later cohorts cannot alter this scope."""
    result=set()
    baseline=json.loads((RECORDS/'VOL_III_D_SCHEMES_dossier_cote123_summary_refresh.json').read_text())['authored_route_files']
    assert len(baseline)==41
    for item in baseline:
        path=BASE/'deliverables'/item['path']
        rows=read_tsv(path)
        if not rows:continue
        fields=set(rows[0])
        if {'eid','volume'}<=fields and {'routing_judgment','content_comparison'}&fields:
            for row in rows:
                assert row['canonical_id'] not in result
                result.add(row['canonical_id'])
    return result

def targets(docs):
    """Cote161-1 residual item and problem objects, against the fixed41-table baseline.

    Occurrence cotes select problem objects. This selects sources only; every
    judgment below was written after reading the complete individual object.
    """
    previous=already_routed();selected={}
    for cid,r in docs.items():
        if cid in previous:continue
        kinds=[k for k in ('claim','item','problem') if k+'s.json' in r['entry']['statement_at']]
        if not kinds:continue
        assert len(kinds)==1
        d=r['dossier_record'];c=d.get('cote',[])
        if not isinstance(c,list):c=[c]
        cotes={part.strip() for x in c for part in str(x).split(';')}
        for occurrence in d.get('occurrences',[]):
            if not isinstance(occurrence,dict):continue
            c=occurrence.get('cote',[])
            if not isinstance(c,list):c=[c]
            cotes.update(part.strip() for x in c for part in str(x).split(';'))
        if '161-1' in cotes:selected[cid]=kinds[0]
    assert dict(collections.Counter(selected.values()))=={'item':4,'problem':6}
    assert len(selected)==10
    return selected

def source_loci(d):
    """Preserve physical transcription locators, including nested occurrences."""
    loci=d.get('current_lines') or d.get('lines') or d.get('occurrences') or []
    result=[]
    def add(x):
        if isinstance(x,str):
            if x and x not in result:result.append(x)
        elif isinstance(x,list):
            for value in x:add(value)
        elif isinstance(x,dict):
            if x.get('current_lines') or x.get('lines'):
                add(x.get('current_lines') or x.get('lines'))
            elif x.get('file') or x.get('path'):
                value=str(x.get('file',x.get('path')))
                if x.get('start') is not None:value+=':'+str(x['start'])+'-'+str(x.get('end',x['start']))
                add(value)
    add(loci)
    return '; '.join(result)

def build_cote161_1_routes(docs,dest=DEST,who=WHO,date=DATE):
    expected=targets(docs);out={}
    for line in ROUTES.strip().splitlines():
        cid,category,volume,cluster,judgment,gate=line.split('|')
        assert cid not in out and expected[cid]==category
        r=docs[cid];d=r['dossier_record']
        out[cid]={'eid':r['eid'],'canonical_id':cid,'category':category,'volume':volume,'cluster':cluster,
                  'role':'full-content routing and scoped comparison',
                  'routing_judgment':judgment,'proposed_known_locator_and_gate':gate,
                  'source_record':r['entry']['statement_at'],'source_locator':source_loci(d),
                  'canonical_object_sha256':sha_obj(d),
                  'review_scope':'All fields of this canonical object read separately, including formulations, argument/computation summaries, later assessments, attribution and historical-check qualifications. Routing is not mathematical certification.',
                  'literature_status':'Comparators read in the canonical source object; no new primary-publication or archive-image reading claimed and no historical check promoted.',
                  'reviewer':who,'date':date}
    if out:write_tsv(dest/(PREFIX+'_routes.tsv'),list(out.values()))
    queue=[]
    for cid,category in sorted(expected.items()):
        r=docs[cid]
        queue.append({'canonical_id':cid,'eid':r['eid'],'category':category,
                      'state':'full object read and routed; mathematical gates remain' if cid in out else 'full object read pending',
                      'canonical_object_sha256':sha_obj(r['dossier_record']),
                      'historical_canonical_locator':r['entry']['statement_at'],
                      'physical_ledger_path':r['ledger_file'],
                      'physical_ledger_first_line':r['ledger_first_line'],
                      'physical_ledger_last_line':r['ledger_last_line']})
    write_tsv(dest/(PREFIX+'_scope.tsv'),queue)
    status={'scope_counts':dict(collections.Counter(expected.values())),
            'read_counts':dict(collections.Counter(r['category'] for r in out.values())),
            'total_scope_records':len(expected),'total_read_records':len(out),
            'complete':set(out)==set(expected),'unread_records':sorted(set(expected)-set(out)),
            'volumes':dict(collections.Counter(r['volume'] for r in out.values())),
            'new_proof_checks':0,'new_mathematical_same_relations':0,'historical_checks_promoted':0,
            'central_tables_edited':False,'reviewer':who,'date':date}
    (dest/(PREFIX+'_status.json')).write_text(json.dumps(status,indent=2,ensure_ascii=False)+'\n')
    return out

def verify_source(docs,out):
    """Verify newly authored identities; preserve previous physical checks and dates."""
    evidence_path=DEST/(PREFIX+'_source_evidence.tsv')
    report_path=DEST/(PREFIX+'_source_verification.json')
    previous=read_tsv(evidence_path) if evidence_path.exists() else []
    old_report=json.loads(report_path.read_text()) if report_path.exists() else {}
    prior={row['canonical_id']:row for row in previous}
    assert len(prior)==len(previous) and set(prior)<=set(out)
    for cid,row in prior.items():
        # Cache/route consistency is not a new physical-source check.
        assert row['eid']==out[cid]['eid']==docs[cid]['eid']
        assert row['canonical_object_sha256']==out[cid]['canonical_object_sha256']==sha_obj(docs[cid]['dossier_record'])
        assert row['historical_canonical_locator']==out[cid]['source_record']
        row.setdefault('physical_verified_at_utc',old_report['verified_at_utc'])
    new={cid:row for cid,row in out.items() if cid not in prior}
    if not new:return
    rounds=old_report.get('verification_rounds',[])
    if previous and not rounds:
        rounds=[{'verified_at_utc':old_report['verified_at_utc'],
                 'newly_verified_count':len(previous),'canonical_ids':sorted(prior),
                 'scope':'Preserved original physical verification; no repeat check in subsequent rounds.'}]
    manifest={r['path']:r for r in read_tsv(SOURCE/'MANIFEST.tsv')}
    omitted={r['path'] for r in read_tsv(SOURCE/'NOT_ATTACHED.tsv')}
    files={docs[cid]['ledger_file'] for cid in new};verified=[];blocks={}
    wanted={r['eid'] for r in new.values()}
    for name in sorted(files):
        p=SOURCE/name;size=p.stat().st_size;digest=sha_file(p)
        assert size==int(manifest[name]['size']) and digest==manifest[name]['sha256']
        verified.append({'path':name,'size':size,'sha256':digest,'manifest_match':True})
        for block in parse_blocks(p,SOURCE):
            if block['eid'] in wanted:
                assert block['eid'] not in blocks
                blocks[block['eid']]=block
    assert set(blocks)==wanted
    physical={r['path']:r for r in verified};evidence=list(previous)
    verified_at=datetime.datetime.now(datetime.timezone.utc).isoformat()
    for cid,row in new.items():
        r=docs[cid];b=blocks[r['eid']];obj=json.loads(b['statement_text'].rstrip(','))
        assert obj==r['dossier_record'] and sha_obj(obj)==row['canonical_object_sha256']
        assert b['ledger_first_line']==r['ledger_first_line'] and b['ledger_last_line']==r['ledger_last_line']
        old,_,_=split_place(row['source_record'])
        assert 'notes/dossiers/DOSSIER_EGA_SGA/'+old.rsplit('/',1)[-1] in omitted
        evidence.append({'eid':r['eid'],'canonical_id':cid,'canonical_object_sha256':sha_obj(obj),
                         'physical_ledger_path':b['ledger_file'],'physical_first_line':b['ledger_first_line'],
                         'physical_last_line':b['ledger_last_line'],'physical_file_sha256':physical[b['ledger_file']]['sha256'],
                         'physical_file_size':physical[b['ledger_file']]['size'],
                         'historical_canonical_locator':row['source_record'],
                         'aggregate_attachment':'Explicitly listed in NOT_ATTACHED.tsv',
                         'verification':'Exact ledger/cache/route object equality; physical file matches MANIFEST size and SHA256',
                         'inherited_check_count':len(r.get('inherited_checks',[])),
                         'certification_boundary':'Mechanical identity and integrity only; no proof certification',
                         'physical_verified_at_utc':verified_at})
    assert {row['canonical_id'] for row in evidence}==set(out)
    write_tsv(evidence_path,evidence)
    rounds.append({'verified_at_utc':verified_at,'newly_verified_count':len(new),
                   'canonical_ids':sorted(new),
                   'scope':'Exact physical ledger object and line verification for these newly authored identities only; prior object checks retained without repetition.'})
    combined_files={row['path']:row for row in old_report.get('physical_files',[])}
    combined_files.update(physical)
    report={'verified_at_utc':verified_at,
            'authored_routes_source_verified':len(evidence),'physical_files':list(combined_files.values()),
            'preserved_previous_count':len(previous),'newly_verified_count':len(new),
            'verification_rounds':rounds,
            'source_manifest_sha256':sha_file(SOURCE/'MANIFEST.tsv'),
            'raw_source_text_exported':False,'new_proof_checks':0,'historical_checks_promoted':0}
    report_path.write_text(json.dumps(report,indent=2)+'\n')

def partial_receipt(docs,out):
    """Preserve a coherent partial boundary without editing the umbrella."""
    status=json.loads((DEST/(PREFIX+'_status.json')).read_text())
    verification=json.loads((DEST/(PREFIX+'_source_verification.json')).read_text())
    evidence=read_tsv(DEST/(PREFIX+'_source_evidence.tsv'))
    assert verification['authored_routes_source_verified']==len(out)==len(evidence)
    assert {r['canonical_id'] for r in evidence}==set(out)
    baseline=json.loads((RECORDS/'VOL_III_D_SCHEMES_dossier_cote123_summary_refresh.json').read_text())['authored_route_files']
    assert len(baseline)==41 and len(already_routed())==4549
    for r in baseline:assert sha_file(BASE/'deliverables'/r['path'])==r['sha256']
    assert not already_routed().intersection(out)
    receipt={'saved_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
             'status':'Own cohort audit; excluded from cumulative overlay until publish',
             'cohort_total':10,'authored_and_physically_verified':len(out),
             'authored_categories':status['read_counts'],'primary_volumes':status['volumes'],
             'unhandled_ids':status['unread_records'],'prior_complete_records':4549,
             'prior_complete_tables':41,'prior_table_hashes_unchanged':True,
             'protected_tables':baseline,'current_worker':WHO,
             'new_proof_checks':0,'new_same_relations':0,'historical_checks_promoted':0,
             'central_mutations':0,'source_manifest_sha256':verification['source_manifest_sha256']}
    (DEST/(PREFIX+'_partial_receipt.json')).write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
    return receipt


def publish_complete(docs,out):
    """Publish complete authored audit tables; never apply a central overlay."""
    status=json.loads((DEST/(PREFIX+'_status.json')).read_text())
    verification=json.loads((DEST/(PREFIX+'_source_verification.json')).read_text())
    evidence={r['canonical_id']:r for r in read_tsv(DEST/(PREFIX+'_source_evidence.tsv'))}
    assert status['complete'] and status['total_read_records']==len(out)==10
    assert set(out)==set(evidence)==set(targets(docs))
    assert verification['authored_routes_source_verified']==len(out)
    for cid,row in out.items():
        assert evidence[cid]['eid']==row['eid']==docs[cid]['eid']
        assert evidence[cid]['canonical_object_sha256']==row['canonical_object_sha256']==sha_obj(docs[cid]['dossier_record'])
    baseline=json.loads((RECORDS/'VOL_III_D_SCHEMES_dossier_cote123_summary_refresh.json').read_text())['authored_route_files']
    assert len(baseline)==41 and len(already_routed())==4549
    assert not already_routed().intersection(out)
    def protect_prior():
        for item in baseline:
            assert sha_file(BASE/'deliverables'/item['path'])==item['sha256'],item['path']
    protect_prior()
    suffixes=['_routes.tsv','_scope.tsv','_status.json','_source_evidence.tsv','_source_verification.json']
    for suffix in suffixes:
        (RECORDS/(PREFIX+suffix)).write_bytes((DEST/(PREFIX+suffix)).read_bytes())
    summary_path=RECORDS/'VOL_III_D_SCHEMES_dossier_route_summary.json'
    before_summary=sha_file(summary_path)
    route_paths=[BASE/'deliverables'/r['path'] for r in baseline]+[RECORDS/(PREFIX+'_routes.tsv')]
    cumulative_paths=route_paths+[summary_path,RECORDS/'VOL_III_D_SCHEMES_dossier_coverage.tsv',RECORDS/'VOL_III_D_SCHEMES_dossier_declared_relations.tsv']
    umbrella=BASE/'checks/code/VOL_III_D_SCHEMES_dossier_routes.py'
    def rebuild():
        subprocess.run([sys.executable,str(umbrella)],check=True,capture_output=True,text=True)
        protect_prior()
        assert sha_file(RECORDS/(PREFIX+'_routes.tsv'))==sha_file(DEST/(PREFIX+'_routes.tsv'))
        return {str(p.relative_to(BASE/'deliverables')):sha_file(p) for p in cumulative_paths}
    first=rebuild();second=rebuild()
    assert first==second,'Own audit builder is not idempotent'
    all_routes={};seen_eids=set();inputs=[]
    for path in sorted(RECORDS.glob('VOL_III_D_SCHEMES_dossier*.tsv')):
        rows=read_tsv(path)
        if not rows:continue
        fields=set(rows[0])
        if not {'eid','volume'}<=fields or not ({'routing_judgment','content_comparison'}&fields):continue
        inputs.append({'path':str(path.relative_to(BASE/'deliverables')),'rows':len(rows),'sha256':sha_file(path)})
        for row in rows:
            cid=row['canonical_id']
            assert cid not in all_routes and row['eid'] not in seen_eids
            assert cid in docs and docs[cid]['eid']==row['eid']
            assert sha_obj(docs[cid]['dossier_record'])==row['canonical_object_sha256']
            kinds=[kind for kind in ('claim','item','problem') if kind+'s.json' in docs[cid]['entry']['statement_at']]
            assert len(kinds)==1 and (not row.get('category') or row['category']==kinds[0])
            all_routes[cid]={**row,'category':kinds[0]};seen_eids.add(row['eid'])
    assert len(inputs)==42 and len(all_routes)==4559 and set(out)<=set(all_routes)
    counts=dict(collections.Counter(r['category'] for r in all_routes.values()))
    volumes=dict(collections.Counter(r['volume'] for r in all_routes.values()))
    assert counts=={'claim':2026,'item':1829,'problem':704}
    summary=json.loads(summary_path.read_text())
    assert summary['substantively_reviewed_records']==4559
    assert summary['substantively_routed_claims']==counts['claim']
    assert summary['substantively_compared_items']==counts['item']
    assert summary['substantively_compared_problems']==counts['problem']
    assert summary['reviewed_record_volumes']==volumes
    assert summary['mathematical_same_relations_created']==summary['proof_checks_created']==summary['historical_checks_promoted']==0
    remaining={kind:sum(kind+'s.json' in r['entry']['statement_at'] for cid,r in docs.items() if cid not in all_routes) for kind in ('claim','item','problem')}
    assert remaining=={'claim':0,'item':15,'problem':1}
    refreshed={'updated_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
               'summary_before_sha256':before_summary,'summary_after_sha256':sha_file(summary_path),
               'authored_route_files':inputs,'distinct_authored_records':len(all_routes),
               'categories':counts,'volumes':volumes,'new_family_records':len(out),
               'new_family_overlap_with_other_tables':0,'all_route_cache_object_hashes_match':True,
               'umbrella_two_run_idempotence':True,'all_prior_41_tables_byte_unchanged':True,
               'remaining_mathematical_objects':remaining,'separate_bibliographic_apparatus':908,
               'central_inventory_edited':False,'check_events_edited':False,
               'historical_checks_promoted':0,'new_mathematical_same_relations':0,
               'reviewer':WHO,
               'scope':'Recount and deterministic rebuild of individually authored full-object judgments; no central application or additional mathematical credit.'}
    (RECORDS/(PREFIX+'_summary_refresh.json')).write_text(json.dumps(refreshed,indent=2,ensure_ascii=False)+'\n')
    handoff="# Cote 161-1: complete residual item and problem routing handoff\n\n## Exact cohort and source evidence\n\nThis cohort contains **10 residual objects: 4 items and 6 problems**, selected against the sealed **41-table, 4,549-identity** boundary. The items are **D11-10034 and SA23-903–905**; the independent problems are **MP-SA23-146–151**. Shared problem MP-SA23-175 was already read in cote 161-2 and is excluded, as are previously routed groupes claims and the shared SA23-265 component. Every selected item and problem was read in full, including its broader note-by-note review, current and historical loci, integration history and qualification of old verification claims.\n\nPrimary homes are **II 8 and III.B 2**. The categorical adjunction, exact-extension, density and monoidal-sign questions belong to II. The conditional Tannakian grading calculation and the separate underdefined de Rham/Tate endpoint belong to III.B. These two comparison objects remain distinct even though they occur on the same detached leaf.\n\nAll **10 exact physical canonical blocks** were verified in rounds of **6 and 4**, ending **2026-11-30 05:28:20 UTC**. The attached carrier is `RESULTS_LEDGER_20261128/results/OTHER_other_sources_notes_papers_outside_results.tex`, **123,860,097 bytes**, SHA256 **bf8eea38870b9e758f1eb264e77607cf8a951f283067f1c7873cdb78646e0b8b**; MANIFEST SHA256 is **94bb2e411b47b1ee9a7ca4abcd7e305844a9e9aedd350ce23a9dc87160785dd6**. The evidence table records each canonical hash, EID and actual carrier interval.\n\nCurrent per-scan contexts and older combined-transcription ranges remain separate. The problem objects explicitly call many current loci whole-claim contextual witnesses, not exact locations of individual question marks. Their policy does not permit translating an older combined-file line into a newly asserted current issue locator. Canonical descriptions of an earlier full source reading or reopened publication remain historical; this worker has not rerun those proofs, old finite examples or archive-image inspections. The cohort adds **zero proof events, zero mathematical same relations and zero historical-check promotions**. No raw source extracts are exported.\n\n## Adjunction and representability questions\n\nProblem 146 asks for a one-object failure of a restricted unit test. The two-element poset adjunction provides a noninvertible unit despite bijections on the restricted Hom tests. It exposes the missing closure condition on the test subcategory, without refuting the correctly qualified unit criterion. The actual answered question remains separately indexed from its valid neighboring claim.\n\nProblem 147 concerns idempotent-adjunction fixed parts, queried dotted arrows and reflection/coreflection. The triangle-identity argument requires its idempotence premise. The current canonical reference is Riehl's online second-edition Proposition 5.3.3, page 199; the old page 168 locator belongs to first-edition history. This inventory does not silently replace edition-dependent references or claim a new publication opening.\n\nProblem 148 assumes a reflector with fully faithful right adjoint. Representability descends because the represented pullback inverts units and its representing object is local; the associated right-adjoint formula then follows. This is not general representability descent through an arbitrary functor. Repairs of Hom subscripts and the source symbol occur only in the modern typed reconstruction, not as decisions about handwriting.\n\nProblem 149 is a symmetric monoidal/Picard-category sign question, not a statement about Picard schemes. Triangle-normalized inverse pairing differs from reversal through symmetry by the self-braiding scalar. The inherited odd-superline example distinguishes the signs, and equality requires trivial self-braiding. Source cancellations and reformulations are not evidence of a failed research programme.\n\n## Exact extension and density\n\nProblem 150 and item 903 keep several clauses separate. The positive left-exact Kan-extension result has small finitely complete source and Grothendieck-topos target hypotheses. Arbitrary cocomplete targets cannot replace this: Set opposite supplies the initial-object/binary-product obstruction, while the nonempty-constant example uses its own initial-object premise. The contravariant Hom construction's right-exactness obstruction is distinct from the positive extension statement.\n\nA small dense nerve with left-exact reflection gives the relevant topos characterization. Strict generation must mean the required density or full nerve, not merely a faithful arrow detector. Riehl's Giraud statement is a supporting characterization, not the exact extension theorem itself. The incomplete abelian fragment does not specify an additional theorem.\n\nItem 903 is broader than its short statement. Pointwise finite limits of constructions need target-change functors to preserve the selected limits; missing preceding theory definitions and crossed text block an unrestricted completeness assertion. Its positive presheaf universal-property component was earlier assigned to SA23-738, leaving the other claims on this item. That historical integration does not make the whole item equal to SA23-738. The Pi/Gamma glyph remains unresolved; grammatical repairs add no mathematical hypothesis. The source-review completion marker is not a fresh proof for every historical computation.\n\nProblem 151 and item 905 distinguish the correct density-presentation approach from a false finality shortcut. Countable sets are dense and finite-colimit closed in Set, but the identity map of the natural numbers does not factor through any finite initial segment. Thus those assumptions alone do not make the indicated functor final. Filteredness plus finite presentability of the source objects gives a narrower repaired factorization criterion.\n\nKelly's Theorem 5.56 and definitions 5.49–50, in the cited book-format reprint pages 143–145, provide the exact K-comodel essential-image conditions. Arbitrary preservation of unspecified internal colimits is not a replacement for a density presentation. The item also retains three independent transcription/type issues: an inverse-limit glyph beside inductive-limit wording, reversed double indices, and beta applied where the left extension alpha has the correct domain. Correcting that type does not prove the false finality claim, and redundant grammatical quantification is not a stronger quantifier.\n\n## The detached grading and comparison endpoint\n\nD11-10034 records a conditional Tannakian construction. A functorial grading compatible with tensors and the unit gives a cocharacter of the tensor-automorphism group. The stated semilinear descent action must preserve the graded summands to obtain the inverse-conjugation formula. Its coefficients and parameter transform according to that action convention. The current grading locus is scan 017:14–41; the lower comparison is a distinct locus, 017:44–59.\n\nItem 904 was explicitly narrowed during integration to that lower de Rham/Tate and filtered-F-crystal endpoint. Its final P, filtered P, G-prime and filtered group symbols, coefficient field and admissibility conditions are not sufficiently identified. Naming a Tate object does not identify a paper. The earlier cocharacter component was assigned to SA23-265; an old quoted conjugation formula inside the history does not restore that component to item 904's narrowed statement.\n\nThe relationship to cote 161-5 is an explicit mathematical link, not an exact identification of its residual problem. No unconditional comparison isomorphism is reconstructed from the final symbols. The item also does not acquire the validity of the earlier grading calculation by sharing its leaf. Historical source attribution follows the supplied context without a new handwriting identification.\n\n## Reproduction and cumulative boundary\n\nAll **41 prior route tables and 4,549 identities** remain byte-identical. Two deterministic umbrella runs and independent category/EID/object-hash recount establish **42 tables and 4,559 identities: 2,026 claims, 1,829 items and 704 problems**. Cumulative primary homes are **III.D 3,097; III.C 478; III.A 206; II 456; III.B 208; IV.A 4; IV.B 98; outside the supplied series 12**.\n\nRemaining mathematical/editorial identities are **0 claims, 15 items and 1 problem**, total **16**, plus **908 separate bibliographic/apparatus identities**. Counts record whole-object readings, not a certification that all mathematical claims have been proved or every archival question identified.\n\nReproduce with `python checks/code/VOL_III_D_SCHEMES_dossier_cote161_1_routes.py --verify-source --publish`. Parent alone reviews and applies `python checks/code/VOL_III_D_SCHEMES_apply_dossier_routes.py --apply`, coordinated with central paper integration. This worker has not changed central inventory, proof-check events or same relations. Later incomplete cohorts remain nested and excluded until separately sealed.\n"+"\nCurrent worker: "+WHO+".\n"
    (RECORDS/(PREFIX+'_handoff.md')).write_text(handoff)
    files=[RECORDS/(PREFIX+s) for s in suffixes+['_handoff.md','_summary_refresh.json']]
    files.extend([summary_path,Path(__file__),umbrella])
    receipt={'completed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
             'complete_source_routing':True,'read_records':len(out),'read_categories':status['read_counts'],
             'primary_volumes':status['volumes'],'physical_blocks_verified':len(evidence),
             'verification_round_sizes':[r['newly_verified_count'] for r in verification['verification_rounds']],
             'remaining_family_reads':0,'prior_route_tables':41,'prior_routes_preserved':4549,
             'all_prior_route_tables_byte_unchanged':True,'cumulative_summary_updated':True,
             'cumulative_completed_routes':4559,'cumulative_categories':counts,'cumulative_primary_volumes':volumes,
             'remaining_mathematical_objects':remaining,'separate_bibliographic_apparatus':908,
             'umbrella_two_run_idempotence':True,'all_route_cache_object_hashes_match':True,
             'overlay_ready':True,'central_overlay_applied':False,'new_proof_events':0,
             'new_mathematical_same_relations':0,'historical_checks_promoted':0,'central_writes':False,
             'raw_source_exported':False,'current_worker':WHO,
             'source_manifest_sha256':verification['source_manifest_sha256'],
             'physical_files':verification['physical_files'],
             'artifacts':{str(p.relative_to(BASE/'deliverables')):sha_file(p) for p in files}}
    (RECORDS/(PREFIX+'_completion_receipt.json')).write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
    return receipt

def main():
    p=argparse.ArgumentParser();p.add_argument('--verify-source',action='store_true');p.add_argument('--receipt',action='store_true');p.add_argument('--publish',action='store_true',help='Publish the complete own audit; no central writes.');args=p.parse_args()
    DEST.mkdir(parents=True,exist_ok=True);docs={}
    for line in CACHE.open():
        r=json.loads(line)
        if 'dossier_record' in r:docs[r['dossier_record']['id']]=r
    out=build_cote161_1_routes(docs)
    if args.verify_source:verify_source(docs,out)
    if args.receipt:partial_receipt(docs,out)
    if args.publish:publish_complete(docs,out)
    print(json.dumps({'read_records':len(out),'categories':dict(collections.Counter(r['category'] for r in out.values())),'complete':len(out)==10,'partial_outputs_directory':str(DEST)}))

if __name__=='__main__':main()

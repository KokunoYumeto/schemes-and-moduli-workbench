#!/usr/bin/env python3
"""Original whole-object routing for core_residual; no proof or central-record mutations.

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
DEST=RECORDS/'core_residual_work'
CACHE=BASE/'work/ledger_cache/VOL_III_D_SCHEMES_source_records.jsonl'
PREFIX='VOL_III_D_SCHEMES_dossier_core_residual'
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed by runtime; 29–30 November2026'
DATE='2026-11-30'

DOCUMENTARY_IDS={'SA13-1','SA13-475','SA13-476','SA23-80','SA23-92'}

ROUTES=r'''
SA13-1|item|III.D|documentary-prior-project-register-with-preserved-merged-occurrences|The complete object is an earlier-run context/results register, including its merged SA13-210 and SA13-211 occurrences and the reported44 returned-package rows. It contains no manuscript quotation or theorem. Earlier LM4/LM7/LM7_PUSH/WG/WG2/S19 statuses remain attributed project leads; separate availability of some ledger statements does not make those statuses proof evidence or prove absent research packages were read. Retain III.D shared documentary apparatus only.|No current manuscript cote or line locus is supplied. Historical alias identities, distinct formulations, original-value byte counts and hashes are preserved as provenance, not new same relations. Prior claims of reopened comparisons or parent reconciliation remain dated history. Proposed state: documentary source apparatus; source/provenance-identification gates only.
SA13-475|item|III.D|documentary-returned-statuses-versus-referee-and-proof-verdicts|The whole item reports earlier RETURNED package statuses and nine comparison references. Returned status is not an individual referee verdict or a mathematical outcome; the report is not on a manuscript page. Unattached register/QA records are not independently certified, and only actual historical reference reopenings carry their attributed bibliography flags. Retain source apparatus with no theorem stated.|No current manuscript quotation or locator. The26November inventory/source-review assessment expressly creates no independent theorem or new proof event. This worker reads the canonical provenance object only and does not inherit its old access reports as current checking.
SA13-476|item|III.D|documentary-limits-of-old-hash-image-and-source-identification-reports|The complete item records previous hash, image-inspection, inventory and QA outcomes and limits on identifying invariant-cycle variants and reused sources. Those unavailable earlier artifacts remain provenance reports, not re-performed audits. The canonical prior run's separately researched parallels do not turn this report into manuscript mathematics or current worker literature verification.|No current manuscript quotation or locator. Retain the not-on-page disposition, bounded source-identification claims and original/current inference separation. III.D apparatus placement creates no theorem or proof gate; unresolved witnesses remain explicit.
SA23-80|item|III.D|documentary-cote2-title-units-foliation-and-scan-count|The full item is about title leaves and physical/documentary counting, not the mathematical contents of lambda-ring or Riemann–Roch titles. The41 retained markers, absent6/27/31 within2–45, absent scan1, catalogue44-page report and marginal foliation are different measures. None determines exact dates. Retain III.D shared source apparatus without transferring unseen theorems from their headings.|Current title contexts002:1–12,009:1–4,020:1–11,032:1–7,040:1–13 remain separate from inherited combined-file lines. The old report that all41 leaves and counts were checked is historical, not a new full scan read or count execution. No mathematical proof gate applies to this title/count record.
SA23-92|item|III.D|documentary-unprovided-research-appendices-with-no-manuscript-locus|The complete item inventories named earlier research appendices absent from the attachments. It is explicitly not a Grothendieck manuscript passage and its asserted previous checks cannot provide proof evidence. The canonical earlier run's statement that it redid needed computations belongs to that run, not to this inventory. Retain III.D source apparatus and the access limitation.|No manuscript locator; the historical note-lines656–658 reference is a note-inventory location only. Missing research files have not been silently read or reconstructed, and this record creates no theorem, same relation or proof event.
D11-10035|item|III.D|effective-cartier-local-length-additivity-versus-global-codimension-inputs|The complete mathematical concordance item uses regularity of t to make the displayed quotient sequence injective and hence obtain finite-length additivity. The marginal instruction asks for relocation or a reference, not proof of the already local identity. Global Noetherian and codimension inputs are separate and are not supplied by the elementary sequence. The existing source E-ID remains a linked identity, not a new duplicate theorem.|Existing E:grothendieck-cote97:scan019, historical archive-ledger47669–47712 with SP117/SP57 witnesses. The canonical scope explicitly lacks a current-corpus leaf/image. Historical analytic consistency and check outputs are retained without a new execution or exact published-source certification.
MP-D11-015|problem|III.D|included-analytic-trace-determinant-continuity-definition-gate|The complete independent problem asks for multiplicativity by finite-corner approximation while leaving topology unstated and retaining a broader rearrangement formula. A trace-norm Fredholm determinant or the exact restricted D/J ledger construction requires its own definition and support conditions on A-minus-I and B-minus-I. Neither justifies an arbitrary infinite-trace rearrangement determinant. Retain III.D under the explicit cote1 trace inclusion D009.|Actual current question loci1_scan029:14–22 and1_scan030:20–22 are distinguished from broader contextual claims. Inherited Grothendieck1956 II section2(4), page348 supplies the published Fredholm comparison; SA23 geo-H-rearrangement/continuity and determinant/regularization are ledger blocks, not publications, and their historical reopening is not a current proof check. The cancelled continuation gives no reason for the omission.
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
    baseline=json.loads((RECORDS/'VOL_III_D_SCHEMES_dossier_cote162_1_summary_refresh.json').read_text())['authored_route_files']
    assert len(baseline)==43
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
    """Final residual core item and problem objects, against the fixed43-table baseline.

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
        selected[cid]=kinds[0]
    assert dict(collections.Counter(selected.values()))=={'item':6,'problem':1}
    assert len(selected)==7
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

def build_core_residual_routes(docs,dest=DEST,who=WHO,date=DATE):
    expected=targets(docs);out={}
    for line in ROUTES.strip().splitlines():
        cid,category,volume,cluster,judgment,gate=line.split('|')
        assert cid not in out and expected[cid]==category
        r=docs[cid];d=r['dossier_record']
        out[cid]={'eid':r['eid'],'canonical_id':cid,'category':category,'volume':volume,'cluster':cluster,
                  'role':('documentary source apparatus; no theorem stated' if cid in DOCUMENTARY_IDS else 'full-content routing and scoped comparison'),
                  'mathematical_claim_present':('false' if cid in DOCUMENTARY_IDS else 'true'),
                  'proposed_inventory_state':('documentary source apparatus; source/provenance-identification gates only' if cid in DOCUMENTARY_IDS else 'substantively routed; proof and literature gates remain'),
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
                      'state':('full documentary object read and routed; source/provenance-identification gates only' if cid in DOCUMENTARY_IDS else 'full object read and routed; mathematical gates remain') if cid in out else 'full object read pending',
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
    baseline=json.loads((RECORDS/'VOL_III_D_SCHEMES_dossier_cote162_1_summary_refresh.json').read_text())['authored_route_files']
    assert len(baseline)==43 and len(already_routed())==4568
    for r in baseline:assert sha_file(BASE/'deliverables'/r['path'])==r['sha256']
    assert not already_routed().intersection(out)
    receipt={'saved_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
             'status':'Own cohort audit; excluded from cumulative overlay until publish',
             'cohort_total':7,'authored_and_physically_verified':len(out),
             'authored_categories':status['read_counts'],'primary_volumes':status['volumes'],
             'unhandled_ids':status['unread_records'],'prior_complete_records':4568,
             'prior_complete_tables':43,'prior_table_hashes_unchanged':True,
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
    assert status['complete'] and status['total_read_records']==len(out)==7
    assert set(out)==set(evidence)==set(targets(docs))
    assert verification['authored_routes_source_verified']==len(out)
    for cid,row in out.items():
        assert evidence[cid]['eid']==row['eid']==docs[cid]['eid']
        assert evidence[cid]['canonical_object_sha256']==row['canonical_object_sha256']==sha_obj(docs[cid]['dossier_record'])
    baseline=json.loads((RECORDS/'VOL_III_D_SCHEMES_dossier_cote162_1_summary_refresh.json').read_text())['authored_route_files']
    assert len(baseline)==43 and len(already_routed())==4568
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
    assert len(inputs)==44 and len(all_routes)==4575 and set(out)<=set(all_routes)
    counts=dict(collections.Counter(r['category'] for r in all_routes.values()))
    volumes=dict(collections.Counter(r['volume'] for r in all_routes.values()))
    assert counts=={'claim':2026,'item':1844,'problem':705}
    summary=json.loads(summary_path.read_text())
    assert summary['substantively_reviewed_records']==4575
    assert summary['substantively_routed_claims']==counts['claim']
    assert summary['substantively_compared_items']==counts['item']
    assert summary['substantively_compared_problems']==counts['problem']
    assert summary['reviewed_record_volumes']==volumes
    assert summary['mathematical_same_relations_created']==summary['proof_checks_created']==summary['historical_checks_promoted']==0
    remaining={kind:sum(kind+'s.json' in r['entry']['statement_at'] for cid,r in docs.items() if cid not in all_routes) for kind in ('claim','item','problem')}
    assert remaining=={'claim':0,'item':0,'problem':0}
    refreshed={'updated_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
               'summary_before_sha256':before_summary,'summary_after_sha256':sha_file(summary_path),
               'authored_route_files':inputs,'distinct_authored_records':len(all_routes),
               'categories':counts,'volumes':volumes,'new_family_records':len(out),
               'new_family_overlap_with_other_tables':0,'all_route_cache_object_hashes_match':True,
               'umbrella_two_run_idempotence':True,'all_prior_43_tables_byte_unchanged':True,
               'remaining_mathematical_objects':remaining,'separate_bibliographic_apparatus':908,
               'central_inventory_edited':False,'check_events_edited':False,
               'historical_checks_promoted':0,'new_mathematical_same_relations':0,
               'reviewer':WHO,
               'scope':'Recount and deterministic rebuild of individually authored full-object judgments; no central application or additional mathematical credit.'}
    (RECORDS/(PREFIX+'_summary_refresh.json')).write_text(json.dumps(refreshed,indent=2,ensure_ascii=False)+'\n')
    handoff="# Final core residual cohort and complete core-reading boundary\n\n## Seven exact objects, with mathematical and documentary roles separated\n\nThe final uncaptured core objects are **SA13-1, SA13-475, SA13-476, SA23-80, SA23-92, D11-10035 and MP-D11-015**: **six items and one problem**. Each complete canonical object was read against the sealed **43-table, 4,568-identity** boundary, including all aliases, merged historical occurrences, provenance receipts, source limits and old checking claims. All seven have primary III.D placement.\n\nFive are explicitly documentary: **SA13-1, SA13-475, SA13-476, SA23-80 and SA23-92**. Their rows carry `mathematical_claim_present=false`, role `documentary source apparatus; no theorem stated`, and a proposed state with **source/provenance-identification gates only**. They require no mathematical proof gate. D11-10035 contains a mathematical local algebra comparison, while MP-D11-015 is the exact included analytic-trace determinant/topology question. Their mathematical gates remain separately visible. Parent owns any central documentary-state adjustment; this worker edits no central table or overlay code.\n\n## Verification and source-access limits\n\nAll **seven exact physical canonical blocks** were verified in one round ending **2026-11-30 05:34:00 UTC**. The attached carrier is `RESULTS_LEDGER_20261128/results/OTHER_other_sources_notes_papers_outside_results.tex`, **123,860,097 bytes**, SHA256 **bf8eea38870b9e758f1eb264e77607cf8a951f283067f1c7873cdb78646e0b8b**. MANIFEST SHA256 is **94bb2e411b47b1ee9a7ca4abcd7e305844a9e9aedd350ce23a9dc87160785dd6**. Each evidence row records the object hash, EID and exact carrier line interval.\n\nThis establishes fidelity to the attached canonical object. It does not imply that absent research files, historical source images, older QA artifacts or every cited publication were newly accessed. Dates, model disclosures, old computations and old independent-check descriptions retain their historical scope. The cohort adds **zero proof events, zero mathematical same relations and zero promotions of historical checks**. Raw source extracts remain outside deliverables.\n\n## Individual dispositions\n\n**SA13-1** is an earlier-run context/results register with preserved merged occurrences SA13-210 and SA13-211. Their alias identities, distinct formulations, original-value byte counts and hashes remain provenance. They account for the reported earlier project and returned-package rows, not proofs or refutations of those projects in the supplied manuscript. Some separately cited ledger material may be available, but that does not make every absent research package available or turn returned status into a proof verdict. No current manuscript cote or line is supplied for this register. The prior parent reconciliation and reference-opening claims are historical, not new work by this inventory.\n\n**SA13-475** separates RETURNED package statuses from individual referee judgments and reports nine comparison references. It is not on a manuscript page. Unattached register/QA evidence is not independently certified, and the canonical earlier run's actual bibliographic reopenings are bounded by their own records. No theorem or source quotation is invented.\n\n**SA13-476** reports old hash, image-inspection, inventory and QA work and limits on identifying invariant-cycle variants or reused sources. The unavailable older artifacts remain reported provenance. The canonical prior run's frozen-text and literature work is not repeated merely by reading this object. Its not-on-page status and source-identification limits remain explicit.\n\n**SA23-80** concerns titles, foliation and counting conventions. The retained 41 scan markers, absent scan numbers 6, 27 and 31 within 2–45, absent scan 1, catalogue 44-page report and marginal foliation are not interchangeable measurements. Titles and foliation do not supply exact dates. Its historical claim that all 41 leaves were read and counted is not a new scan reading or counting execution here. Lambda-ring and Riemann–Roch headings do not turn this title/count record into the mathematics of those subjects. The current title-leaf loci remain separate from old combined-file coordinates.\n\n**SA23-92** inventories research appendices absent from the supplied attachments. It has no manuscript quotation or manuscript locator; the old note-line pointer belongs to an inventory note. The earlier run's claim to have redone computations applies to that earlier run. Missing files are not silently read or reconstructed, and their asserted checks are not proof evidence.\n\n**D11-10035** retains the local exact quotient sequence whose first arrow is injective by regularity of t, yielding additivity of finite lengths. The margin requests relocation or a reference, not an omitted proof of the local identity. Global Noetherian and codimension hypotheses are independent and remain separate. The source link is the existing `E:grothendieck-cote97:scan019`, with the historical embedded archive-ledger context 47669–47712. The canonical scope says that a current-corpus leaf/image was absent. Neither the historical check synopsis nor this concordance creates a duplicate theorem or a new proof event.\n\n**MP-D11-015** remains in III.D under the explicit cote 1 trace inclusion D009. Its actual source requests concern multiplicativity by finite-corner approximation at scan029:14–22 and scan030:20–22. The topology is unstated, and the literal preceding rearrangement formula must remain separate from a trace-norm Fredholm determinant or the exact restricted D/J construction. The supporting corners need the appropriate supports of A minus identity and B minus identity. None supplies an arbitrary infinite-trace rearrangement determinant.\n\nThe inherited published comparator is Grothendieck 1956, II section 2(4), page 348, for Fredholm multiplication and continuity. The SA23 geo-H rearrangement/continuity and determinant/regularization entries are **ledger blocks, not publications**. Their historical reopening is not a present proof or publication read. The cancelled continuation and appeal to continuity give no documented reason for the original omission. This exact question is retained without extending it into an invented theorem or outside-series exclusion.\n\n## Complete core-reading milestone\n\nAll **43 prior route tables and 4,568 identities** remain byte-identical. Two deterministic umbrella runs and an independent category/EID/object-hash recount establish **44 tables and 4,575 core identities**, exactly:\n\n- **2,026 claims**\n- **1,844 items**\n- **705 problems**\n\nThere are **no unhandled canonical core objects** in these three categories. This is complete whole-object source-scope reading and authored routing, not a declaration that every mathematical assertion has been proved, every bibliography checked, every image inspected or every source question resolved.\n\nCumulative primary homes are **III.D 3,113; III.C 478; III.A 206; II 456; III.B 208; IV.A 4; IV.B 98; outside the supplied series 12**. The 14 explicitly documentary items in this and the immediately preceding cote 162-1 cohort retain no-theorem states. Other inherited and protected item roles remain unchanged.\n\nThe **908 separate bibliographic/apparatus identities** are not counted as read in this milestone. Parent has authorized their subsequent complete object-level audit with bounded provenance. That work must not treat titles as complete mathematical statements, inherit old proof flags, or imply new access to every referenced publication. Its partial records will remain separate from this sealed core boundary until a coherent apparatus handoff is ready.\n\nReproduce this boundary with `python checks/code/VOL_III_D_SCHEMES_dossier_core_residual_routes.py --verify-source --publish`. Parent alone reviews and applies `python checks/code/VOL_III_D_SCHEMES_apply_dossier_routes.py --apply`, with the narrow documentary-role treatment. No central inventory, check event or same relation has been changed by this worker. The summary-refresh file contains the exact protected hashes of all 44 complete core route tables.\n"+"\nCurrent worker: "+WHO+".\n"
    (RECORDS/(PREFIX+'_handoff.md')).write_text(handoff)
    files=[RECORDS/(PREFIX+s) for s in suffixes+['_handoff.md','_summary_refresh.json']]
    files.extend([summary_path,Path(__file__),umbrella])
    receipt={'completed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
             'complete_source_routing':True,'read_records':len(out),'read_categories':status['read_counts'],
             'primary_volumes':status['volumes'],'physical_blocks_verified':len(evidence),
             'verification_round_sizes':[r['newly_verified_count'] for r in verification['verification_rounds']],
             'remaining_family_reads':0,'prior_route_tables':43,'prior_routes_preserved':4568,
             'all_prior_route_tables_byte_unchanged':True,'cumulative_summary_updated':True,
             'cumulative_completed_routes':4575,'cumulative_categories':counts,'cumulative_primary_volumes':volumes,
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
    out=build_core_residual_routes(docs)
    if args.verify_source:verify_source(docs,out)
    if args.receipt:partial_receipt(docs,out)
    if args.publish:publish_complete(docs,out)
    print(json.dumps({'read_records':len(out),'categories':dict(collections.Counter(r['category'] for r in out.values())),'complete':len(out)==7,'partial_outputs_directory':str(DEST)}))

if __name__=='__main__':main()

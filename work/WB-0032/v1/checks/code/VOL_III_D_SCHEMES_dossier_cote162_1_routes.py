#!/usr/bin/env python3
"""Original whole-object routing for cote162_1; no proof or central-record mutations.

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
DEST=RECORDS/'cote162_1_work'
CACHE=BASE/'work/ledger_cache/VOL_III_D_SCHEMES_source_records.jsonl'
PREFIX='VOL_III_D_SCHEMES_dossier_cote162_1'
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed by runtime; 29–30 November2026'
DATE='2026-11-30'

ROUTES=r'''
D11-10047|item|III.D|documentary-loan-register-cover-and-unproved-page-count|The complete object is a source-register cover, retained as III.D shared documentary apparatus rather than a theorem. Its III and tentative eight-page mark, together with eight listed subsequent scan files, are consistent with a count but do not establish what p means, recto/verso identity or a date. No borrower or cited author becomes the author of mathematics proved on this cover.|Current002:3–11 and both SP117/SP57 occurrences. The earlier transcription-passage audit is historical, not a new image inspection or new file-count verification here. Proposed disposition is documentary source apparatus with source-identification gates only, not claim-needing-proof.
D11-10048|item|III.D|documentary-borrowing-entries-cancellation-and-date-scope|The whole object records borrowers, title fragments and cancellations on the loan list. A cancellation is not evidence of return; the uncertain crossed date attaches to its entry, not the whole sheet. The R.Wood, Deviations and MmeHakim distinctions remain as transcribed, without inferring the contents of named works. Its primary home is shared III.D source apparatus only.|Current003:7–155 and SP57 occurrence. Preserve the unresolved date character, administrative status and lack of theorem content. No manuscript image or listed publication has been newly read, and no mathematical proof gate is created for the register itself.
D11-10049|item|III.D|documentary-title-fragments-and-cancelled-quillen-link|The complete register object contains bibliographic titles and number markers whose meaning cannot be promoted to page totals or theorem statements. Differences between the current text and SP57 glyph proposals remain unresolved. The cancelled Quillen-tapis connection is a documentary lead, not a demonstrated mathematical relation. Retain this record as III.D shared apparatus.|Current004:2–57 with SP117/SP57 witness comparison. No fresh image resolves the proposed glyph refinements, and names such as Raynaud, Illusie, Deligne and Artin do not establish authorship of a theorem on this register. No proof certification or new subject claim is inferred.
D11-10050|item|III.D|documentary-katz-continuation-witness-conflict|The full loan-list record contains Picard, Quillen and Katz/crystalline title fragments, but its current continuation and SR04's substantially different proposed readings conflict. The contents of those listed works are not stated here. Preserve this multi-subject bibliographic evidence in III.D shared source apparatus, without routing imaginary mathematical claims from keywords.|Current005:2–42, especially the reported028 passage, with SP62/SR04 witnesses. SR04 reports a visual reinspection; the canonical later review compared text witnesses and did not repeat that inspection, and neither does this worker. No ink resolution or exact theorem identification is claimed.
D11-10051|item|III.D|documentary-bibliographic-years-letter-date-and-live-heading|The complete object separates a bibliographic year from the dated listed Grothendieck–Hartshorne letter; neither dates the loan register. The live Berthelot heading and stratification notes differ from cancelled Barsotti–Tate/crystal entries. These are administrative and source-status facts, not proofs. Retain shared III.D apparatus placement with the III.B title context explicitly unexpanded.|Current006:2–66, SP62/SR04 witnesses. Preserve1964 as a citation year and25September1967 as the listed letter date only. The old image-reinspection report is not a current claim; no theorem or completed borrowing transaction follows from the list.
D11-10052|item|III.D|documentary-cartier-cartan-conflict-and-uncertain-collaborator|The whole register record leaves the Gorenstein collaborator and NS connector uncertain and retains a current Cartier versus SR04 Cartan witness conflict. Expected Witt-vector subject matter cannot settle the name. The Lefschetz and relative-curve fragments stay literal rather than becoming theorem identifications. III.D placement is documentary source apparatus, not mathematical classification of unseen texts.|Current007:2–40, including the reported022 conflict, with SP62/SR04. No fresh image inspection, collaborator attribution, publication match or proof is made. The possible III.B/III.C title associations remain bibliographic leads only.
D11-10053|item|III.D|documentary-reminders-section-number-conflict-and-title-attachment|The complete object distinguishes two administrative request-again reminders, one cancelled, from mathematical questions. It preserves the current section-number reading and SR04's alternative, and attaches the characteristic-zero phrase to the stated Serre nonlifting title rather than adjacent material. A title does not prove the listed result. Retain III.D shared apparatus only.|Current008:3–53, with reported019 and037 local references and SP62/SR04 witnesses. Historical image-based proposals remain competing readings, not a new ink decision. No authorial research problem is created from an administrative reminder.
D11-10054|item|III.D|documentary-motif-abbreviation-and-borrower-brace-boundary|The full loan-list item leaves the abbreviated motif phrase unexpanded. The live Bourbaki Algebra entry belongs under Bitzakis outside the Saavedra brace, and the Roman numeral alternative remains uncertain. Hodge, Tannakian or motivic title words provide documentary context, not proved mathematical claims. Retain shared III.D apparatus without assigning unseen theorems to III.A or III.B.|Current009:2–48 with SP62/SR04. Source-author attribution follows the archival register only; named borrowers and authors of listed works are not conflated. No current image or bibliographic identity resolution is claimed.
D11-10055|item|III.D|documentary-serre-year-and-unsettled-title-glyphs|The complete item preserves the half in the group title and1957 as a citation year, not a date for the register. Competing Cebres/Gebres and singular/plural proposals remain unresolved. Quillen, formal-group and other title fragments neither identify every work nor prove its results. This record belongs to III.D shared documentary apparatus with no theorem stated.|Current010:2–26 and SP62/SR04. The canonical later review explicitly did not repeat SR04's visual reinspection; this worker likewise compares the complete canonical object only. Keep all source-witness and attribution limits, with no proof-status promotion.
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
    baseline=json.loads((RECORDS/'VOL_III_D_SCHEMES_dossier_cote161_1_summary_refresh.json').read_text())['authored_route_files']
    assert len(baseline)==42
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
    """Cote162-1 documentary residual item objects, against the fixed42-table baseline.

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
        if '162-1' in cotes:selected[cid]=kinds[0]
    assert dict(collections.Counter(selected.values()))=={'item':9}
    assert len(selected)==9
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

def build_cote162_1_routes(docs,dest=DEST,who=WHO,date=DATE):
    expected=targets(docs);out={}
    for line in ROUTES.strip().splitlines():
        cid,category,volume,cluster,judgment,gate=line.split('|')
        assert cid not in out and expected[cid]==category
        r=docs[cid];d=r['dossier_record']
        out[cid]={'eid':r['eid'],'canonical_id':cid,'category':category,'volume':volume,'cluster':cluster,
                  'role':'documentary source apparatus; no theorem stated',
                  'mathematical_claim_present':'false',
                  'proposed_inventory_state':'documentary source apparatus; witness-identification gates only',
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
                      'state':'full documentary object read and routed; source/witness-identification gates only' if cid in out else 'full object read pending',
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
    baseline=json.loads((RECORDS/'VOL_III_D_SCHEMES_dossier_cote161_1_summary_refresh.json').read_text())['authored_route_files']
    assert len(baseline)==42 and len(already_routed())==4559
    for r in baseline:assert sha_file(BASE/'deliverables'/r['path'])==r['sha256']
    assert not already_routed().intersection(out)
    receipt={'saved_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
             'status':'Own cohort audit; excluded from cumulative overlay until publish',
             'cohort_total':9,'authored_and_physically_verified':len(out),
             'authored_categories':status['read_counts'],'primary_volumes':status['volumes'],
             'unhandled_ids':status['unread_records'],'prior_complete_records':4559,
             'prior_complete_tables':42,'prior_table_hashes_unchanged':True,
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
    assert status['complete'] and status['total_read_records']==len(out)==9
    assert set(out)==set(evidence)==set(targets(docs))
    assert verification['authored_routes_source_verified']==len(out)
    for cid,row in out.items():
        assert evidence[cid]['eid']==row['eid']==docs[cid]['eid']
        assert evidence[cid]['canonical_object_sha256']==row['canonical_object_sha256']==sha_obj(docs[cid]['dossier_record'])
    baseline=json.loads((RECORDS/'VOL_III_D_SCHEMES_dossier_cote161_1_summary_refresh.json').read_text())['authored_route_files']
    assert len(baseline)==42 and len(already_routed())==4559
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
    assert len(inputs)==43 and len(all_routes)==4568 and set(out)<=set(all_routes)
    counts=dict(collections.Counter(r['category'] for r in all_routes.values()))
    volumes=dict(collections.Counter(r['volume'] for r in all_routes.values()))
    assert counts=={'claim':2026,'item':1838,'problem':704}
    summary=json.loads(summary_path.read_text())
    assert summary['substantively_reviewed_records']==4568
    assert summary['substantively_routed_claims']==counts['claim']
    assert summary['substantively_compared_items']==counts['item']
    assert summary['substantively_compared_problems']==counts['problem']
    assert summary['reviewed_record_volumes']==volumes
    assert summary['mathematical_same_relations_created']==summary['proof_checks_created']==summary['historical_checks_promoted']==0
    remaining={kind:sum(kind+'s.json' in r['entry']['statement_at'] for cid,r in docs.items() if cid not in all_routes) for kind in ('claim','item','problem')}
    assert remaining=={'claim':0,'item':6,'problem':1}
    refreshed={'updated_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
               'summary_before_sha256':before_summary,'summary_after_sha256':sha_file(summary_path),
               'authored_route_files':inputs,'distinct_authored_records':len(all_routes),
               'categories':counts,'volumes':volumes,'new_family_records':len(out),
               'new_family_overlap_with_other_tables':0,'all_route_cache_object_hashes_match':True,
               'umbrella_two_run_idempotence':True,'all_prior_42_tables_byte_unchanged':True,
               'remaining_mathematical_objects':remaining,'separate_bibliographic_apparatus':908,
               'central_inventory_edited':False,'check_events_edited':False,
               'historical_checks_promoted':0,'new_mathematical_same_relations':0,
               'reviewer':WHO,
               'scope':'Recount and deterministic rebuild of individually authored full-object judgments; no central application or additional mathematical credit.'}
    (RECORDS/(PREFIX+'_summary_refresh.json')).write_text(json.dumps(refreshed,indent=2,ensure_ascii=False)+'\n')
    handoff="# Cote 162-1: complete documentary-item handoff\n\n## Disposition: source apparatus, no theorem stated\n\nAll **nine residual items D11-10047–D11-10055** have been read in full against the sealed **42-table, 4,559-identity** boundary. Each is a bibliographical or borrowing-register object, with cross-witness transcription history. **All nine remain in III.D as shared documentary source apparatus.** This is an editorial home for the register and its evidence, not a classification of unseen mathematical works from their title words.\n\nThe owned route table explicitly carries:\n\n- `role`: `documentary source apparatus; no theorem stated`\n- `mathematical_claim_present`: `false`\n- `proposed_inventory_state`: `documentary source apparatus; witness-identification gates only`\n\nThe scope table likewise records source/witness-identification gates only. **No mathematical proof gate should be assigned to these nine records.** Parent has accepted this distinction and owns the narrow central-overlay classification adjustment. This worker has not edited central records or the central overlay script.\n\nEvery object was read including all source occurrences, statement, reconstruction, source attribution, round-two entries, historical check reason and verification limit. A listed work's title does not imply that its text was read, identified completely or proved on the register. Borrowers are not automatically authors, and source attribution of the register is not authorship of every listed work.\n\n## Physical verification and historical limits\n\nAll **nine physical canonical blocks** were verified in one round ending **2026-11-30 05:31:06 UTC**. The attached carrier is `RESULTS_LEDGER_20261128/results/OTHER_other_sources_notes_papers_outside_results.tex`, **123,860,097 bytes**, SHA256 **bf8eea38870b9e758f1eb264e77607cf8a951f283067f1c7873cdb78646e0b8b**. MANIFEST SHA256 is **94bb2e411b47b1ee9a7ca4abcd7e305844a9e9aedd350ce23a9dc87160785dd6**. Each evidence row includes its EID, canonical-object hash and exact carrier interval.\n\nThe canonical earlier review reports reading the listed transcription passages. SR04 separately reports image reinspections; the later comparison explicitly says it did not repeat those image inspections. This worker has fully read the canonical documentary objects and verified their physical ledger witnesses, without claiming a new archive-image examination or reading of the works listed in them. Dates and historical model/check disclosures remain unchanged.\n\nThere are **zero new proof events, zero mathematical same relations and zero promotions of historical checks**. All raw source extracts remain outside deliverables.\n\n## Individual source judgments\n\n| Item | Actual documentary scope | Retained limit |\n|---|---|---|\n| D11-10047 | Cover, Roman III and tentative eight-page notation; current source context 002:3–11. | Eight subsequent scan files are consistent with a count, but do not determine the meaning of p, recto/verso identity or a date. The file-count report belongs to the historical review. |\n| D11-10048 | Borrowers, titles, cancellations and an uncertain crossed date; 003:7–155. | Cancellation does not prove return. The date attaches to an entry, not the sheet. Named people and title fragments establish no mathematical statement. |\n| D11-10049 | Raynaud/Illusie/Deligne register, number markers and a cancelled Quillen link; 004:2–57. | I/II, two articles and Artin(13) are not established page totals. Current/SP57 glyph differences and the cancelled documentary link remain unresolved. |\n| D11-10050 | Picard, Quillen and Katz/crystalline title list; 005:2–42. | SR04 proposes a materially different Katz continuation from the current passage. Expected mathematics cannot decide that witness conflict or turn either reading into a theorem. |\n| D11-10051 | Bibliographic year, listed Grothendieck–Hartshorne letter and live/cancelled headings; 006:2–66. | 1964 is a bibliographic year; 25 September 1967 dates the listed letter. Neither dates the register. Live Berthelot/stratification material differs from cancelled BT/crystal entries. |\n| D11-10052 | Duality/Gorenstein/Deligne list and uncertain name/connector; 007:2–40. | Current Cartier versus SR04 Cartan cannot be settled from expected Witt-vector subject matter. The collaborator and other fragments remain literal or uncertain. |\n| D11-10053 | Administrative reminders, section-number alternatives and a Serre title qualifier; 008:3–53. | One request-again reminder is cancelled. Neither reminder is a research question. The characteristic-zero phrase attaches to its stated title, which proves no theorem here. |\n| D11-10054 | Hodge/Tannakian/motivic abbreviations, borrower brace and Roman numeral; 009:2–48. | The motif abbreviation is not expanded into an assertion. The live Bourbaki Algebra entry lies under Bitzakis outside the Saavedra brace. Numeral uncertainty remains. |\n| D11-10055 | Group-title half, Serre citation year and competing title glyphs; 010:2–26. | 1957 is a citation year, not a register date. Competing letter and singular/plural refinements remain unresolved; the titles do not identify every listed work. |\n\nRelated title themes in II, III.A, III.B and III.C remain bibliographic leads only. No unseen mathematical clause is allocated to one of those volumes on the strength of a title. No exact theorem comparison, proof check or publication identity is invented to fill a title fragment.\n\n## Reproduction and cumulative boundary\n\nAll **42 prior route tables and 4,559 identities** remain byte-identical. Two deterministic umbrella runs and independent category/EID/object-hash recount establish **43 tables and 4,568 identities: 2,026 claims, 1,838 items and 704 problems**. Cumulative primary homes are **III.D 3,106; III.C 478; III.A 206; II 456; III.B 208; IV.A 4; IV.B 98; outside the supplied series 12**. The nine documentary records contribute to item counts because that is their canonical category, not because they contain mathematical claims.\n\nRemaining core mathematical/editorial identities are **0 claims, 6 items and 1 problem**, total **7**, plus **908 separate bibliographic/apparatus identities**. Parent has authorized complete object-level reading of that separate apparatus after the residual core records are sealed, with bounded provenance and no mathematical-check promotion.\n\nReproduce with `python checks/code/VOL_III_D_SCHEMES_dossier_cote162_1_routes.py --verify-source --publish`. Parent alone reviews and applies `python checks/code/VOL_III_D_SCHEMES_apply_dossier_routes.py --apply`, with the documentary-state adjustment described above. This worker has not changed central inventory, proof-check events or same relations. Later incomplete work remains nested and excluded until separately sealed.\n"+"\nCurrent worker: "+WHO+".\n"
    (RECORDS/(PREFIX+'_handoff.md')).write_text(handoff)
    files=[RECORDS/(PREFIX+s) for s in suffixes+['_handoff.md','_summary_refresh.json']]
    files.extend([summary_path,Path(__file__),umbrella])
    receipt={'completed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
             'complete_source_routing':True,'read_records':len(out),'read_categories':status['read_counts'],
             'primary_volumes':status['volumes'],'physical_blocks_verified':len(evidence),
             'verification_round_sizes':[r['newly_verified_count'] for r in verification['verification_rounds']],
             'remaining_family_reads':0,'prior_route_tables':42,'prior_routes_preserved':4559,
             'all_prior_route_tables_byte_unchanged':True,'cumulative_summary_updated':True,
             'cumulative_completed_routes':4568,'cumulative_categories':counts,'cumulative_primary_volumes':volumes,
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
    out=build_cote162_1_routes(docs)
    if args.verify_source:verify_source(docs,out)
    if args.receipt:partial_receipt(docs,out)
    if args.publish:publish_complete(docs,out)
    print(json.dumps({'read_records':len(out),'categories':dict(collections.Counter(r['category'] for r in out.values())),'complete':len(out)==9,'partial_outputs_directory':str(DEST)}))

if __name__=='__main__':main()

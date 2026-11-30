from pathlib import Path
from collections import Counter
from hashlib import sha256
from datetime import datetime, timezone
import csv, json, re

BASE = Path('[external-host-path]')
D = BASE / 'deliverables'
W = D / 'records/inventory_work'
COHORTS = ['cote161_5','cote161_2','cote161_6','cote93','cote123','cote161_1','cote162_1','core_residual']
P = 'VOL_III_D_SCHEMES_dossier_'
EVOLVING = {'records/inventory_work/'+P+'route_summary.json', 'code/'+P+'routes.py'}

def digest(path):
    h=sha256()
    with path.open('rb') as f:
        for part in iter(lambda:f.read(1024*1024),b''): h.update(part)
    return h.hexdigest()

def jread(path): return json.loads(path.read_text())
def rows(path):
    with path.open(newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def objhash(obj):return sha256(json.dumps(obj,sort_keys=True,ensure_ascii=False).encode()).hexdigest()

result={'started_at_utc':datetime.now(timezone.utc).isoformat(),'cohorts':{},'fixed_artifacts':[], 'evolving_artifacts':[], 'assertions':{}}
new_rows={}; all_evidence={}
receipts={c:jread(W/(P+c+'_completion_receipt.json')) for c in COHORTS}
for ci,c in enumerate(COHORTS):
    receipt=receipts[c]
    fixed={p:h for p,h in receipt['artifacts'].items() if p not in EVOLVING}
    assert len(fixed)==8 and len(receipt['artifacts'])==10
    for rel,expected in fixed.items():
        actual=digest(D/rel)
        assert actual==expected,(c,rel,actual,expected)
        result['fixed_artifacts'].append({'cohort':c,'path':rel,'sha256':actual})
    rr=rows(W/(P+c+'_routes.tsv')); ss=rows(W/(P+c+'_scope.tsv')); ee=rows(W/(P+c+'_source_evidence.tsv'))
    status=jread(W/(P+c+'_status.json')); ver=jread(W/(P+c+'_source_verification.json'))
    refresh=jread(W/(P+c+'_summary_refresh.json'))
    byid={r['canonical_id']:r for r in rr}; scope={r['canonical_id']:r for r in ss}; evidence={r['canonical_id']:r for r in ee}
    n=len(rr)
    assert n==len(byid)==len(ss)==len(scope)==len(ee)==len(evidence)==receipt['read_records']==receipt['physical_blocks_verified']==ver['authored_routes_source_verified']
    assert set(byid)==set(scope)==set(evidence)
    assert not (set(byid)&set(new_rows))
    assert status['complete'] and status['unread_records']==[] and status['total_scope_records']==status['total_read_records']==n
    assert receipt['complete_source_routing'] and receipt['remaining_family_reads']==0
    assert receipt['prior_route_tables']==36+ci
    assert receipt['prior_routes_preserved']+n==receipt['cumulative_completed_routes']
    if ci: assert receipt['prior_routes_preserved']==receipts[COHORTS[ci-1]]['cumulative_completed_routes']
    assert dict(Counter(r['category'] for r in rr))==receipt['read_categories']==status['read_counts']
    assert dict(Counter(r['volume'] for r in rr))==receipt['primary_volumes']==status['volumes']
    for k in ['central_overlay_applied','central_writes','raw_source_exported']:assert receipt[k] is False
    for k in ['new_proof_events','new_mathematical_same_relations','historical_checks_promoted']:assert receipt[k]==0
    for k in ['new_proof_checks','new_mathematical_same_relations','historical_checks_promoted']:assert status[k]==0
    assert status['central_tables_edited'] is False
    assert receipt['all_prior_route_tables_byte_unchanged'] and receipt['all_route_cache_object_hashes_match'] and receipt['umbrella_two_run_idempotence']
    assert ver['raw_source_text_exported'] is False and ver['new_proof_checks']==ver['historical_checks_promoted']==0
    assert ver['source_manifest_sha256']==receipt['source_manifest_sha256']
    assert ver['physical_files']==receipt['physical_files']
    ids=[]; when={}
    for rnd in ver['verification_rounds']:
        assert len(rnd['canonical_ids'])==rnd['newly_verified_count']
        ids.extend(rnd['canonical_ids'])
        for cid in rnd['canonical_ids']:
            assert cid not in when
            when[cid]=rnd['verified_at_utc']
    assert len(ids)==len(set(ids))==n and set(ids)==set(byid)
    assert [r['newly_verified_count'] for r in ver['verification_rounds']]==receipt['verification_round_sizes']
    assert ver['preserved_previous_count']+ver['newly_verified_count']==n
    for cid,r in byid.items():
        s=scope[cid];e=evidence[cid]
        assert r['eid']==s['eid']==e['eid']
        assert r['canonical_object_sha256']==s['canonical_object_sha256']==e['canonical_object_sha256']
        assert r['source_record']==s['historical_canonical_locator']==e['historical_canonical_locator']
        assert s['physical_ledger_path']==e['physical_ledger_path']
        assert s['physical_ledger_first_line']==e['physical_first_line'] and s['physical_ledger_last_line']==e['physical_last_line']
        assert e['physical_verified_at_utc']==when[cid]
        assert e['verification']=='Exact ledger/cache/route object equality; physical file matches MANIFEST size and SHA256'
        assert e['certification_boundary']=='Mechanical identity and integrity only; no proof certification'
        assert e['aggregate_attachment']=='Explicitly listed in NOT_ATTACHED.tsv'
        f=next(x for x in receipt['physical_files'] if x['path']==e['physical_ledger_path'])
        assert f['manifest_match'] and f['sha256']==e['physical_file_sha256'] and f['size']==int(e['physical_file_size'])
    new_rows.update(byid);all_evidence.update(evidence)
    result['cohorts'][c]={'routes':n,'categories':receipt['read_categories'],'volumes':receipt['primary_volumes'],'fixed_artifacts_verified':8,'source_evidence_rows':n,'source_verification_rounds':len(ver['verification_rounds']),'completion_receipt_sha256':digest(W/(P+c+'_completion_receipt.json'))}

for rel in sorted(EVOLVING):
    expected=receipts['core_residual']['artifacts'][rel]; actual=digest(D/rel)
    assert actual==expected
    result['evolving_artifacts'].append({'path':rel,'sha256':actual})

latest=jread(W/(P+'core_residual_summary_refresh.json'))
prior=jread(W/(P+'cote162_1_summary_refresh.json'))
latest_map={r['path']:r for r in latest['authored_route_files']}
prior_map={r['path']:r for r in prior['authored_route_files']}
assert len(latest_map)==44 and len(prior_map)==43
own='records/inventory_work/'+P+'core_residual_routes.tsv'
assert {p:r for p,r in latest_map.items() if p!=own}==prior_map
assert latest['all_prior_43_tables_byte_unchanged'] is True
all_routes={}; prior_rows=set(); route_hashes=[]
for rel,record in latest_map.items():
    p=D/rel; actual=digest(p);rr=rows(p)
    assert actual==record['sha256'] and len(rr)==record['rows']
    for r in rr:
        cid=r['canonical_id'];assert cid not in all_routes,(cid,rel)
        all_routes[cid]=r
        if rel in prior_map:prior_rows.add(cid)
    route_hashes.append({'path':rel,'sha256':actual,'rows':len(rr)})
assert len(all_routes)==4575 and len(prior_rows)==4568
assert len(new_rows)==277 and len({r['eid'] for r in new_rows.values()})==277
assert all(all_routes[cid]==r for cid,r in new_rows.items())
assert len(set(all_routes)-set(new_rows))==4298
assert latest['distinct_authored_records']==4575
assert latest['new_family_overlap_with_other_tables']==0
assert latest['central_inventory_edited'] is False and latest['check_events_edited'] is False
assert latest['historical_checks_promoted']==latest['new_mathematical_same_relations']==0
summary=jread(W/(P+'route_summary.json'))
assert summary['substantively_reviewed_records']==4575
assert summary['proof_checks_created']==summary['mathematical_same_relations_created']==summary['historical_checks_promoted']==0
assert summary['raw_canonical_text_exported'] is False
assert latest['summary_after_sha256']==digest(W/(P+'route_summary.json'))
assert latest['summary_before_sha256']==prior['summary_after_sha256']

# The cache is treated as structured input for identity checks, not as newly reviewed proofs.
docs={}
with (BASE/'work/ledger_cache/VOL_III_D_SCHEMES_source_records.jsonl').open() as f:
    for line in f:
        r=json.loads(line)
        if 'dossier_record' in r:
            cid=r['dossier_record']['id'];assert cid not in docs;docs[cid]=r
assert len(docs)==5483
categories=Counter();volumes=Counter()
for cid,r in all_routes.items():
    cached=docs[cid]
    assert r['eid']==cached['eid']
    assert r['canonical_object_sha256']==objhash(cached['dossier_record'])
    kinds=[k for k in ('claim','item','problem') if k+'s.json' in cached['entry']['statement_at']]
    assert len(kinds)==1
    if 'category' in r:assert r['category']==kinds[0]
    categories[kinds[0]]+=1;volumes[r['volume']]+=1
assert dict(categories)==latest['categories']==receipts['core_residual']['cumulative_categories']
assert dict(volumes)==latest['volumes']==summary['reviewed_record_volumes']
core={cid for cid,r in docs.items() if any(k+'s.json' in r['entry']['statement_at'] for k in ('claim','item','problem'))}
assert core==set(all_routes) and len(set(docs)-core)==908
assert latest['remaining_mathematical_objects']=={'claim':0,'item':0,'problem':0}

# Fresh physical-byte and exact-object checks for the 277 newly routed objects.
source=BASE/'source';manifest_path=source/'MANIFEST.tsv'
manifest={r['path']:r for r in rows(manifest_path)}
omitted={r['path'] for r in rows(source/'NOT_ATTACHED.tsv')}
assert digest(manifest_path)==receipts['core_residual']['source_manifest_sha256']
files={e['physical_ledger_path'] for e in all_evidence.values()};physical=[]
fresh_objects=0
for rel in files:
    path=source/rel; actual=digest(path);size=path.stat().st_size
    assert actual==manifest[rel]['sha256'] and size==int(manifest[rel]['size'])
    targets={int(e['physical_first_line']):(cid,int(e['physical_last_line'])) for cid,e in all_evidence.items() if e['physical_ledger_path']==rel}
    assert len(targets)==sum(e['physical_ledger_path']==rel for e in all_evidence.values())
    collected={};active=None;chunk=[]
    with path.open(encoding='utf-8-sig') as f:
        for no,line in enumerate(f,1):
            if no in targets:
                assert active is None
                active=(no,*targets[no]);chunk=[]
            if active:
                chunk.append(line.rstrip('\r\n'))
                if no==active[2]:
                    collected[active[1]]=(active[0],no,chunk);active=None;chunk=[]
    assert active is None and len(collected)==len(targets)
    for cid,(first,last,chunk) in collected.items():
        e=all_evidence[cid];cached=docs[cid];r=new_rows[cid]
        assert actual==e['physical_file_sha256'] and size==int(e['physical_file_size'])
        assert first==cached['ledger_first_line'] and last==cached['ledger_last_line'] and rel==cached['ledger_file']
        header=re.fullmatch(r'\\begin\{ledgerresult\}\{([^}]+)\}\{([^}]+)\}',chunk[0])
        assert header and header[1]==r['eid'] and chunk[-1].startswith('\\end{ledgerresult}')
        content=[];initial=True
        for line in chunk[1:-1]:
            if initial and (not line.strip() or re.match(r'% (place|proof|also at|ids|provenance|questions|objects): ',line)):continue
            if line.startswith('% check ') or line.startswith('% link '):break
            initial=False;content.append(line)
        obj=json.loads('\n'.join(content).strip().rstrip(','))
        assert obj==cached['dossier_record'] and objhash(obj)==r['canonical_object_sha256']==e['canonical_object_sha256']
        old=r['source_record'].rsplit(':',1)[0].rsplit('/',1)[-1]
        assert 'notes/dossiers/DOSSIER_EGA_SGA/'+old in omitted
        assert int(e['inherited_check_count'])==len(cached.get('inherited_checks',[]))
        fresh_objects+=1
    physical.append({'path':rel,'bytes':size,'sha256':actual,'fresh_objects_checked':len(collected)})
assert fresh_objects==277

documentary=[]
for c in ['cote162_1','core_residual']:
    rr=rows(W/(P+c+'_routes.tsv'));ss={r['canonical_id']:r for r in rows(W/(P+c+'_scope.tsv'))}
    dd=[r for r in rr if r['mathematical_claim_present']=='false']
    assert len(dd)==(9 if c=='cote162_1' else 5)
    for r in dd:
        assert r['role']=='documentary source apparatus; no theorem stated' and r['category']=='item' and r['volume']=='III.D'
        expected='documentary source apparatus; '+('witness-identification gates only' if c=='cote162_1' else 'source/provenance-identification gates only')
        assert r['proposed_inventory_state']==expected
        documentary.append({'cohort':c,'canonical_id':r['canonical_id'],'eid':r['eid'],'category':r['category'],'volume':r['volume'],'cluster':r['cluster'],'role':r['role'],'mathematical_claim_present':False,'proposed_inventory_state':r['proposed_inventory_state'],'scope_state':ss[r['canonical_id']]['state'],'canonical_object_sha256':r['canonical_object_sha256']})

result['assertions']={'fixed_artifact_hashes_verified':64,'latest_evolving_hashes_verified':2,'historical_evolving_hashes_intentionally_superseded':14,'new_distinct_routes':277,'new_categories':dict(Counter(r['category'] for r in new_rows.values())),'total_route_tables':44,'total_distinct_routes':4575,'prior_43_tables_identical_to_previous_refresh':True,'prior_43_distinct_routes':4568,'before_eight_cohorts_routes':4298,'all_4575_route_cache_hashes_match':True,'fresh_physical_object_checks':fresh_objects,'all_277_evidence_scope_route_cache_joins_match':True,'remaining_core_objects':0,'separate_apparatus_objects':908,'categories':dict(categories),'volumes':dict(volumes),'documentary_items':14,'receipt_status_refresh_no_central_writes_or_promotions':True,'this_verifier_executed_inventory_writers':False,'this_verifier_exported_raw_source':False}
result['physical_files']=physical;result['documentary_items']=documentary
result['latest_refresh_sha256']=digest(W/(P+'core_residual_summary_refresh.json'))
result['previous_refresh_sha256']=digest(W/(P+'cote162_1_summary_refresh.json'))
result['all_route_table_hashes']=route_hashes
result['completed_at_utc']=datetime.now(timezone.utc).isoformat()
out=BASE/'work/paper18_blind/core_eight_cohort_integrity_results.json'
out.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'assertions':result['assertions'],'cohorts':result['cohorts'],'evolving_artifacts':result['evolving_artifacts'],'physical_files':physical,'completed_at_utc':result['completed_at_utc']},indent=2))

#!/usr/bin/env python3
"""Original whole-object routing for cote123; no proof or central-record mutations.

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
DEST=RECORDS/'cote123_work'
CACHE=BASE/'work/ledger_cache/VOL_III_D_SCHEMES_source_records.jsonl'
PREFIX='VOL_III_D_SCHEMES_dossier_cote123'
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed by runtime; 29–30 November2026'
DATE='2026-11-30'

ROUTES=r'''
D11-10036|item|III.D|coxeter-centralizer-normalizer-and-unresolved-extension-class|The complete concordance item separates a literal exponent contradiction from conditional centralizer and counting deductions. Conjugation cannot send an element of order h greater than one to its h-th power, while the later n-th-power wording is a coherent candidate. The root-system regular-vector and eigenvalue inputs remain carried Kostant dependencies. The explicitly asked extension-class question is not answered by that order calculation.|Existing source E:grothendieck-cote123:scan002 and historical ARCHIVE_Grothendieck_s_pages.tex4959–5005. SP117 and SP57 occurrences share this item; no duplicate theorem is created. The canonical item reports embedded text-of-record access but no current-corpus leaf/image, and provides no exact published Kostant theorem locator sufficient to close the dependencies.
D11-10037|item|III.D|regular-cyclic-line-normalizer-with-transitivity-premises|The entire item concerns line normalizers, primitive-eigenvalue uniqueness and the unit-group action under preceding root-system assumptions. The Weyl-group count divided by h follows only after transitivity and stabilizer order are established. Neither the group order nor this concordance supplies those assumptions, and the neighboring Lissification heading is outside this source object.|Existing source E:grothendieck-cote123:scan003, historical archive-ledger5128–5144, paired SP117/SP57 occurrence. Preserve the absence of a current leaf/image and the carried Kostant input; no exact literature match or full proof is newly certified.
D11-10038|item|III.D|sl2-weight-direction-and-exponential-sign-corrections|The complete item records the standard sl2 weight shift under ad(e), incompatible with the displayed negative-two target, and the elementary exponential-zero identity, incompatible with the written nonidentity equivalence. The original blank and signs stay recorded. Historical matrix and Lie-uniqueness calculations are separate old checks, not newly executed certificates or an all-cases classification.|Existing source E:grothendieck-cote123:scan016 and historical archive-ledger5007–5059. Current-corpus leaf/image absent in the canonical scope. The root-system and exponential conventions require their characteristic and convention hypotheses; expected notation does not fill the archival blank.
D11-10039|item|III.D|positive-centralizer-homogeneous-orbit-and-false-affine-direction|The full item keeps the SL2-times-SL2 counterexample to the live unrestricted affine direction and the revised intersection with the positive filtration. The source replaces torsor by homogeneous space, so freeness is not restored. General orbit recursion still relies on exponential and sl2 decomposition inputs; a historical SL3 calculation does not prove all such assertions.|Existing source E:grothendieck-cote123:scan017, historical archive-ledger5146–5179. Preserve the example's vector outside the image of ad(e), the revised acting direction and the cancellation separately. Current source-image absence and historical computation limits remain explicit.
D11-10040|item|III.D|filtered-fibre-functor-stabilizer-not-necessarily-semisimple|The complete item retains the explicit characteristic-zero qualification and the genuine question of stabilizer semisimplicity. The recorded centralizing torus for the indicated SL2 representation shows that semisimplicity is too strong. That example does not restore the cancelled isomorphism torsor or establish general representability and descent of the filtered-functor construction.|Existing source E:grothendieck-cote123:scan018 and historical archive-ledger5181–5199. The canonical item carries a qualified prior verdict, not a fresh proof event. No identified complete published counterpart or current-corpus image is supplied by this object.
D11-10041|item|III.D|infinite-field-rational-points-versus-characteristic-zero-ring-gap|The whole item separates a valid nonempty-open-affine rational-point step over an infinite field from its invalid extension using characteristic zero of a general ring alone. The recorded localization over Z_(2) is the precise obstruction. Type-A collisions defeat one injectivity interpretation of an ambiguous margin but do not determine its grammatical antecedent, settle outer-class lifting or prove the full semilocal group theorem.|Existing source E:grothendieck-cote123:scan019, historical archive-ledger5061–5092. Preserve the historical A3-inclusive cases and unresolved source antecedent; no current finite computation or stronger root-type conclusion is made.
D11-10042|item|III.D|principal-case-centre-and-unfilled-weight-blank|The complete item refuses to fill the missing symbol before the equation from expected theory. The recorded partition examples refute the conditional weight-one-vanishing-implies-principal reading, while the identity principal SL2 homomorphism retains a mu2 centralizer. A unit stabilizer therefore needs a centre/adjoint qualification. Historical A2/A4 subregular Borel cases remain individual examples.|Existing source E:grothendieck-cote123:scan020 and historical archive-ledger5201–5218. No current source image, matrix run or universal principal-orbit theorem is supplied. The mathematical counterexamples do not establish the intended missing glyph.
D11-10043|item|III.D|kostant-letter-conditional-apposition-counts-and-flag-examples|The whole item records the letter dated22October1969 and conditional apposition/Borel-pair counts depending on a common-normalizer extension, its order and a free action. The PGL2/PGL4 flag examples retain their apposition-identification caveat. They do not resolve every distinguished-class or automorphism-group question in the letter.|Existing source E:grothendieck-cote123:scan022 and historical archive-ledger5220–5246. The date belongs to this letter, not an inferred whole-folder chronology. Historical flags and carried Kostant attribution remain unchanged without fresh proof or published-source certification.
D11-10044|item|III.D|nonuniform-root-length-rank-expectation-and-scoped-springer-fibres|The complete item records a C2 counterexample to the strict rank expectation for nonuniform root lengths. Its type-A rank, SL3 flag and A1 rational-fibre checks have separate scopes and do not combine into an all-types theorem. The source's rank expectation and distinct Springer-fibre questions remain visible.|Existing source E:grothendieck-cote123:scan023 and historical archive-ledger5248–5273. All cited computations are inherited ledger history, not current executions. No general classification or exact published match is certified by this concordance alone.
D11-10045|item|II|cancelled-topos-adjunction-uniqueness-and-size-conditions|The complete categorical item retains uniqueness compatible with adjunction data and the Hom/Yoneda limit-colimit argument. It does not rule out arbitrary unrigidified automorphisms. General structure transport needs its finite-limit/colimit data, and the special-adjoint converse needs the specified topos and universe hypotheses. The cancelled source discussion is not restored as a live proof.|Existing source E:grothendieck-cote123:scan028 and historical archive-ledger5094–5126. The detailed historical proof is unavailable beyond the ledger synopsis. This II categorical packet remains separate from the neighboring III.D root-system items despite the common cote.
D11-10046|item|II|topos-inverse-image-constructions-versus-fixed-point-failures|The full item concerns inverse-image free and tensor constructions using finite limits and colimits. The regular C2 fixed-point example fails to preserve an epimorphism or torsor; sign modules separately show tensor failure. These are specific historical counterexamples, not a blanket rejection of all direct-image constructions. The unfinished sentence and unidentified cohomological exposition remain unfinished.|Existing source E:grothendieck-cote123:scan040 and historical archive-ledger5275–5315. Preserve exact old check history without current execution or invented source identification. The source is a general II topos-functoriality item with algebraic support, not a new group-scheme proof.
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
    baseline=json.loads((RECORDS/'VOL_III_D_SCHEMES_dossier_cote93_summary_refresh.json').read_text())['authored_route_files']
    assert len(baseline)==40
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
    """Cote123 residual item objects, against the fixed40-table baseline.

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
        if '123' in cotes:selected[cid]=kinds[0]
    assert dict(collections.Counter(selected.values()))=={'item':11}
    assert len(selected)==11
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

def build_cote123_routes(docs,dest=DEST,who=WHO,date=DATE):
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
    baseline=json.loads((RECORDS/'VOL_III_D_SCHEMES_dossier_cote93_summary_refresh.json').read_text())['authored_route_files']
    assert len(baseline)==40 and len(already_routed())==4538
    for r in baseline:assert sha_file(BASE/'deliverables'/r['path'])==r['sha256']
    assert not already_routed().intersection(out)
    receipt={'saved_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
             'status':'Own cohort audit; excluded from cumulative overlay until publish',
             'cohort_total':11,'authored_and_physically_verified':len(out),
             'authored_categories':status['read_counts'],'primary_volumes':status['volumes'],
             'unhandled_ids':status['unread_records'],'prior_complete_records':4538,
             'prior_complete_tables':40,'prior_table_hashes_unchanged':True,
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
    assert status['complete'] and status['total_read_records']==len(out)==11
    assert set(out)==set(evidence)==set(targets(docs))
    assert verification['authored_routes_source_verified']==len(out)
    for cid,row in out.items():
        assert evidence[cid]['eid']==row['eid']==docs[cid]['eid']
        assert evidence[cid]['canonical_object_sha256']==row['canonical_object_sha256']==sha_obj(docs[cid]['dossier_record'])
    baseline=json.loads((RECORDS/'VOL_III_D_SCHEMES_dossier_cote93_summary_refresh.json').read_text())['authored_route_files']
    assert len(baseline)==40 and len(already_routed())==4538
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
    assert len(inputs)==41 and len(all_routes)==4549 and set(out)<=set(all_routes)
    counts=dict(collections.Counter(r['category'] for r in all_routes.values()))
    volumes=dict(collections.Counter(r['volume'] for r in all_routes.values()))
    assert counts=={'claim':2026,'item':1825,'problem':698}
    summary=json.loads(summary_path.read_text())
    assert summary['substantively_reviewed_records']==4549
    assert summary['substantively_routed_claims']==counts['claim']
    assert summary['substantively_compared_items']==counts['item']
    assert summary['substantively_compared_problems']==counts['problem']
    assert summary['reviewed_record_volumes']==volumes
    assert summary['mathematical_same_relations_created']==summary['proof_checks_created']==summary['historical_checks_promoted']==0
    remaining={kind:sum(kind+'s.json' in r['entry']['statement_at'] for cid,r in docs.items() if cid not in all_routes) for kind in ('claim','item','problem')}
    assert remaining=={'claim':0,'item':19,'problem':7}
    refreshed={'updated_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
               'summary_before_sha256':before_summary,'summary_after_sha256':sha_file(summary_path),
               'authored_route_files':inputs,'distinct_authored_records':len(all_routes),
               'categories':counts,'volumes':volumes,'new_family_records':len(out),
               'new_family_overlap_with_other_tables':0,'all_route_cache_object_hashes_match':True,
               'umbrella_two_run_idempotence':True,'all_prior_40_tables_byte_unchanged':True,
               'remaining_mathematical_objects':remaining,'separate_bibliographic_apparatus':908,
               'central_inventory_edited':False,'check_events_edited':False,
               'historical_checks_promoted':0,'new_mathematical_same_relations':0,
               'reviewer':WHO,
               'scope':'Recount and deterministic rebuild of individually authored full-object judgments; no central application or additional mathematical credit.'}
    (RECORDS/(PREFIX+'_summary_refresh.json')).write_text(json.dumps(refreshed,indent=2,ensure_ascii=False)+'\n')
    handoff="# Cote 123: complete residual concordance-item handoff\n\n## Cohort and evidence\n\nAll **11 residual items D11-10036–D11-10046** have been read in full against the sealed **40-table, 4,538-identity** baseline. Each object is a mixed-file source concordance retaining its SP117 and SP57 occurrences, existing source E-ID, embedded-ledger locator, prior verdict and verification limits. No new claim or problem identity is created. Primary placements are **III.D 9 and II 2**: items 10036–10044 concern algebraic groups, Lie algebras and root systems; items 10045–10046 concern general topos adjunctions and functorial constructions.\n\nAll **11 exact physical canonical blocks** were verified in one incremental round ending **2026-11-30 05:25:34 UTC**. The attached canonical carrier is `RESULTS_LEDGER_20261128/results/OTHER_other_sources_notes_papers_outside_results.tex`, **123,860,097 bytes**, SHA256 **bf8eea38870b9e758f1eb264e77607cf8a951f283067f1c7873cdb78646e0b8b**. MANIFEST SHA256 is **94bb2e411b47b1ee9a7ca4abcd7e305844a9e9aedd350ce23a9dc87160785dd6**. Each evidence row records the EID, complete canonical-object hash and actual ledger line interval.\n\nThe separate historical source locators in the objects point into `ARCHIVE_Grothendieck_s_pages.tex` from the older results ledger. The canonical objects explicitly say that the current-corpus leaf/image was absent in that source review. Their reports of reading embedded text-of-record and displayed historical checks are retained as historical. Present verification of the canonical ledger does not claim a new read of those original images, a new execution of old matrix/permutation code, or a newly opened Kostant publication. These objects do not supply exact published theorem locators sufficient to discharge every carried root-system input.\n\nThere are **zero new proof checks, zero mathematical same relations and zero historical-check promotions**. Raw source extracts remain outside deliverables. Reusing an existing source E-ID does not equate the whole concordance object with one theorem from its page.\n\n## Coxeter and regular-cyclic-line scope\n\nItem 10036 retains the elementary contradiction in the literal displayed exponent: conjugation cannot send a nonidentity element of order h to its h-th power. The later n-th-power wording is a coherent candidate, not a current handwriting decision. Centralizer and counting deductions still use the carried Kostant regular-vector and eigenvalue assertions. The genuinely posed extension-class question remains unresolved by that elementary order observation. Its existing source identity is scan002, with historical ledger context 4959–5005.\n\nItem 10037 retains the line normalizer, primitive-eigenvalue uniqueness and unit-group action only under the preceding root-system inputs. A count of the Weyl-group order divided by h requires transitivity and the specified stabilizer order. Orbit–stabilizer alone does not supply those premises. The adjacent Lissification heading does not belong to this source object and is not absorbed into it. Its existing identity is scan003, context 5128–5144.\n\n## sl2 conventions, centralizers and orbit hypotheses\n\nItem 10038 separates the standard raising-weight direction of ad(e) from the printed negative-two target, and exp(0)=1 from the written nonidentity equivalence. The source blank and signs remain present. Old matrix and Lie-uniqueness checks are individually scoped historical evidence, not new certificates or a universal classification. Its source is scan016, context 5007–5059.\n\nItem 10039 retains the SL2-times-SL2 obstruction to the live unrestricted affine direction and the revised positive-filtration intersection. The source replaced torsor with homogeneous space; freeness is not restored by the routing. The general recursion still needs exponential and sl2 decomposition inputs. The separate old SL3 calculation cannot close those general gates. Its source is scan017, context 5146–5179.\n\nItem 10040 has an explicit characteristic-zero qualification and a genuine stabilizer-semisimplicity question. The retained centralizing torus in the specified representation shows why semisimplicity is too strong. That example does not reconstruct the cancelled isomorphism torsor or establish general representability and descent for filtered fibre functors. Its source is scan018, context 5181–5199.\n\nItem 10041 distinguishes a valid nonempty-open-affine rational-point argument over an infinite field from the insufficient assumption that a general ring merely has characteristic zero. The recorded Z_(2) localization supplies a precise obstruction. Historical type-A collisions, including A3, refute one possible injectivity reading of a margin without deciding its grammatical antecedent. Outer-class lifting and the full semilocal group theorem are separate assertions still needing their own arguments. Its source is scan019, context 5061–5092.\n\nItem 10042 refuses to complete a blank from what the theory might suggest. The partition examples only refute the stated conditional weight-one-vanishing reading. The identity principal SL2 homomorphism still has its central mu2 stabilizer; a unit-stabilizer assertion therefore needs an adjoint or centre qualification. A2/A4 subregular Borel examples remain individual historical cases. Its source is scan020, context 5201–5218.\n\n## The Kostant letter and limits of examples\n\nItem 10043 records the letter date **22 October 1969**, not a date for every object in the folder. Its apposition/Borel-pair counts require a common-normalizer extension, its order and a free action. PGL2/PGL4 examples retain their apposition-identification caveat and do not resolve every distinguished-class or automorphism-group question. Its source is scan022, context 5220–5246.\n\nItem 10044 preserves the C2 obstruction to the strict rank expectation in nonuniform-root-length types. Type-A rank, SL3 flag and A1 rational-fibre checks have distinct scopes. They are not combined into a new all-types theorem or claimed as current computations. Its source is scan023, context 5248–5273. The carried Kostant attribution is preserved without inventing an exact published comparison that these concordance objects do not provide.\n\n## Separate II categorical material\n\nItem 10045 concerns cancelled inverse/direct-image discussion. Uniqueness compatible with specified adjunction data does not exclude arbitrary unrigidified automorphisms. The Hom/Yoneda limit-colimit argument, general structure transport and special-adjoint converse have different premises: the last requires the appropriate topos, size and universe conditions. The historical detailed proof is absent beyond a ledger synopsis, and the cancelled paragraph is not restored as a live proof. Its source is scan028, context 5094–5126.\n\nItem 10046 distinguishes inverse-image free/tensor constructions using finite limits and colimits from the specific failures of fixed points. A regular C2-set gives the historical epimorphism/torsor obstruction; sign modules give a separate tensor obstruction. These do not refute every direct-image construction. The final unfinished sentence and unidentified cohomological exposition stay unresolved. Its source is scan040, context 5275–5315.\n\n## Reproduction and cumulative boundary\n\nAll **40 prior tables and 4,538 identities** remain byte-identical. Two deterministic umbrella runs and independent EID/category/object-hash recount establish **41 tables and 4,549 identities: 2,026 claims, 1,825 items and 698 problems**. Cumulative primary homes are **III.D 3,097; III.C 478; III.A 206; II 448; III.B 206; IV.A 4; IV.B 98; outside the supplied series 12**.\n\nRemaining mathematical/editorial objects are **0 claims, 19 items and 7 problems**, total **26**, plus **908 separate bibliographic/apparatus identities**. These counts measure independently read identities, not proved theorems or all resolved source questions.\n\nReproduce with `python checks/code/VOL_III_D_SCHEMES_dossier_cote123_routes.py --verify-source --publish`. Parent alone reviews and applies `python checks/code/VOL_III_D_SCHEMES_apply_dossier_routes.py --apply`, coordinated with central paper integration. This worker has not changed central inventory, proof-check events or same relations. Later incomplete work remains nested and excluded until separately sealed.\n"+"\nCurrent worker: "+WHO+".\n"
    (RECORDS/(PREFIX+'_handoff.md')).write_text(handoff)
    files=[RECORDS/(PREFIX+s) for s in suffixes+['_handoff.md','_summary_refresh.json']]
    files.extend([summary_path,Path(__file__),umbrella])
    receipt={'completed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
             'complete_source_routing':True,'read_records':len(out),'read_categories':status['read_counts'],
             'primary_volumes':status['volumes'],'physical_blocks_verified':len(evidence),
             'verification_round_sizes':[r['newly_verified_count'] for r in verification['verification_rounds']],
             'remaining_family_reads':0,'prior_route_tables':40,'prior_routes_preserved':4538,
             'all_prior_route_tables_byte_unchanged':True,'cumulative_summary_updated':True,
             'cumulative_completed_routes':4549,'cumulative_categories':counts,'cumulative_primary_volumes':volumes,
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
    out=build_cote123_routes(docs)
    if args.verify_source:verify_source(docs,out)
    if args.receipt:partial_receipt(docs,out)
    if args.publish:publish_complete(docs,out)
    print(json.dumps({'read_records':len(out),'categories':dict(collections.Counter(r['category'] for r in out.values())),'complete':len(out)==11,'partial_outputs_directory':str(DEST)}))

if __name__=='__main__':main()

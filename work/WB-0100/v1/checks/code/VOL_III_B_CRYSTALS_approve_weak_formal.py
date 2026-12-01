"""Assemble the explicit, reviewed paper09 approval; it does not itself file it."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, re

W = Path(__file__).resolve().parents[1]
P = W/'papers/09_weak_formal'
A = W/'audits/root'
stem = 'VOL_III_B_CRYSTALS_09_weak_formal'
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
out = A/'VOL_III_B_CRYSTALS_weak_formal_final_approval.json'
assert not out.exists(), 'Refuse to overwrite final approval'
texhash = '3d95cc0b653badfcd8bc73efc6ff50a514296558134aee1d04ba51efaf37c694'
pdfhash = '23064aa7559cd9786c7ed20c17dd86ffbed06790af4058ee15c68828439a0103'
assert sha(P/(stem+'.tex')) == texhash and sha(P/(stem+'.pdf')) == pdfhash
visual = 'audits/root/VOL_III_B_CRYSTALS_weak_formal_boundary_final_visual_review.json'
expert = 'audits/formal/VOL_III_B_CRYSTALS_paper09_boundary_integration_expert_check.md'
proof = 'audits/boundary_scope/VOL_III_B_CRYSTALS_boundary_scope_blind_reconstruction.md'
comparison = 'audits/formal/VOL_III_B_CRYSTALS_boundary_scope_comparison.md'
c1 = 'audits/descent/VOL_III_B_CRYSTALS_weak_formal_C1_A3_independent_reconstruction.md'
required = {
    visual:'6dbecd6ea61070d77b0d3e98078a381b7a60e4f17f1b482b6c145b308adbb8d2',
    expert:'d2c674ee31a4e7ad9848d6bf3afff82d8fa3977ca2452b4c066171a35844c308',
    proof:'f3eb04590efa2a2576b9cfb2829424c9ab897c31a28eb13df27b8a4a2fe069a9',
    comparison:'066b35b198773054055911de4d3fbe53e9be308059b1af65464ce78465d83a7a',
    c1:'2182a9852b868ee109a685ba98fd03a66e9cd90aac9d7361e990a1766f887c30',
    'audits/formal/VOL_III_B_CRYSTALS_weak_formal_C1_A3_comparison.md':'e0d7a34446d4564b70e2d085bf16e3c9a8717ce6bf8360f9d4b919849a915081',
}
for p,h in required.items(): assert sha(W/p)==h,p
vr=json.loads((W/visual).read_text())
assert vr['all_pages_inspected'] and vr['newcomer_reading'] and vr['pages']==78
assert vr['tex_sha256']==texhash and vr['pdf_sha256']==pdfhash
assert {r['page'] for r in vr['page_records']}==set(range(1,79))
assert all(r['outcome']=='PASS' for r in vr['page_records'])
ef=json.loads((W/'audits/formal/VOL_III_B_CRYSTALS_paper09_boundary_integration_expert_check_freeze.json').read_text())
assert ef['candidate_sha256']==texhash and ef['pdf_sha256']==pdfhash
assert ef['result']=='Pass; no remaining delta correction required'
assert sha(W/'code/VOL_III_B_CRYSTALS_record_weak_formal.py')=='d592350d119f535f4d95f303e56cf63097899c37c458a1046f892f729f982c0b'

# All selected files are original audit outputs whose roles are preserved. This
# serializes an explicit immutable list; the filing program separately checks it.
files={}
for folder in ['root','formal','descent','crystalline','boundary_scope']:
    directory=W/'audits'/folder
    patterns=['VOL_III_B_CRYSTALS_weak_formal*','VOL_III_B_CRYSTALS_paper09*']
    if folder=='formal':patterns.append('VOL_III_B_CRYSTALS_boundary_scope_comparison*')
    if folder=='boundary_scope':patterns=['VOL_III_B_CRYSTALS_boundary_scope_blind_*','VOL_III_B_CRYSTALS_boundary_final_visual_*']
    for pattern in patterns:
        for p in directory.glob(pattern):
            allowed=p.suffix in {'.md','.json','.tsv','.tex','.py','.patch'} or (folder=='boundary_scope' and p.suffix in {'.txt','.sha256'})
            if p.is_file() and allowed and p!=out:
                files[p.resolve()]=dict(path=p.relative_to(W).as_posix(),sha256=sha(p))
    for p in (directory/'logs').glob('VOL_III_B_CRYSTALS_weak_formal*freeze*.json'):
        files[p.resolve()]=dict(path=p.relative_to(W).as_posix(),sha256=sha(p))
delta=json.loads((W/'audits/crystalline/VOL_III_B_CRYSTALS_weak_formal_general_boundary_evidence_delta_v2.json').read_text())
for item in delta['evidence_files']:
    p=(W/item['path']).resolve()
    assert sha(p)==item['sha256'],item['path']
    assert p in files,item['path']
external=json.loads((W/'audits/formal/VOL_III_B_CRYSTALS_paper09_expert_review_freeze.json').read_text())['current_inputs']
external=Path(external).resolve()
assert sha(external)=='8877aa444ad0d89ced6cadbfac8788ee743aade1f602046d1b0c6dc30745e98f'
files[external]=dict(path=str(external),sha256=sha(external),generated_audit_record=True,scope='Generated exact expert-review input receipt, not external publication bytes')
for p,h in required.items():assert files[(W/p).resolve()]['sha256']==h
ancillary={p.relative_to(W).as_posix():sha(p) for p in [P/'SOURCES.md',P/(stem+'_references.bib'),P/(stem+'.aux')]}
approval=dict(
    recorded_utc=datetime.now(timezone.utc).isoformat(),
    approver='GPT-6 Astra (OpenAI), ChatGPT Pro mode, 30 November 2026; root',
    scope='Exact final paper09 first filing; user-authorized local preparation, no external publication',
    all_proof_gates='pass',all_pages_inspected=True,expert_reading=True,newcomer_reading=True,
    tex_sha256=texhash,pdf_sha256=pdfhash,pages=78,formal_environment_count=52,
    independent_C1_A3_outcome='pass',independent_C1_A3_record=c1,
    expert_record=expert,visual_record=visual,
    boundary_scope='finite_union_of_smooth_effective_Cartier_divisors',boundary_scope_adopted=True,
    independent_boundary_scope_outcome='pass',independent_boundary_scope_record=proof,independent_boundary_scope_sha256=sha(W/proof),
    boundary_scope_comparison_outcome='pass',boundary_scope_comparison_record=comparison,boundary_scope_comparison_sha256=sha(W/comparison),
    boundary_scope_insertion_outcome='pass',boundary_scope_insertion_record=expert,boundary_scope_insertion_sha256=sha(W/expert),
    boundary_scope_integration_record='audits/root/VOL_III_B_CRYSTALS_weak_formal_boundary_final_delta.json',
    boundary_scope_integration_sha256=sha(A/'VOL_III_B_CRYSTALS_weak_formal_boundary_final_delta.json'),
    ancillary_sha256=ancillary,
    evidence_files=[files[p] for p in sorted(files,key=str)],
    qualifications=['Independent reconstructions are separate same-model instances, with their exact supplied classical inputs and proof-exposure declarations.', 'The root failed A1 route and exposed C1 repairs remain unchanged; later proof-unexposed successes do not rewrite those histories.', 'The ordinary boundary proof is proper strict-SNC, the global rational proof is strict-SNC, and the local proof establishes the finite smooth-component scope.', 'The extra etale formulas retain algebraically closed k and a smooth proper lift. The general dense-open lemma gives only full faithfulness.', 'Primary classical statements are verified at their recorded scopes; deep full-publication proofs are not falsely credited as reconstructed.', 'Every final page is individually inspected or linked to an identical previously inspected image; separate visual QA carries no independent mathematical credit.'])
out.write_text(json.dumps(approval,indent=2)+'\n')
print(json.dumps(dict(approval=str(out),sha256=sha(out),evidence_files=len(files),ancillary_sha256=ancillary),indent=2))

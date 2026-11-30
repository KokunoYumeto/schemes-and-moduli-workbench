#!/usr/bin/env python3
"""Independently validate XIX native bytes and recorded local build; no upstream build."""
from pathlib import Path
from datetime import datetime,timezone
import hashlib,json,re
from pypdf import PdfReader
W=Path(__file__).resolve().parents[2];D=W/'deliverables';O=D/'records/sa23_audit/PAPER19'
P='VOL_III_D_SCHEMES_PAPER19_';N=D/'records/coinduction_blind/VOL_III_D_SCHEMES_19_native_exports'
S=D/'records/coinduction_blind/VOL_III_D_SCHEMES_19_native_successor'
F=D/'records/coinduction_blind/VOL_III_D_SCHEMES_19_native_full_review'
H=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
units=json.loads((O/(P+'prepared_entries.json')).read_text());assert len(units)==22
final=N/'VOL_III_D_SCHEMES_19_native_final_receipt.json';r=json.loads(final.read_text())
assert H(final)=='905c8243e4a97d36252a275dfb098692205fcf413c90da451a8f4ea30361771a'
manifest=N/'VOL_III_D_SCHEMES_19_native_SHA256SUMS.txt';assert H(manifest)=='b34212123b55e167b5fc39e2fc8789fc2076cdd3de6f69658f07cf43b17c9aef'
sealed=0
for line in manifest.read_text().splitlines():
 if not line.strip():continue
 h,name=line.split('  ',1);p=N/name;assert H(p)==h and p.stat().st_mode&0o777==0o444,name;sealed+=1
assert sealed==52 and manifest.stat().st_mode&0o777==0o444
successor_final=S/'VOL_III_D_SCHEMES_19_successor_final_receipt.json'
assert H(successor_final)=='b6597ad258a1d0085e27c2e3c704da61bfb86624088c6e260281c0e879813bf6'
sr=json.loads(successor_final.read_text());assert sr['status'].startswith('SEALED SPARSE SUCCESSOR;')
assert sr['effective_unit_count']==22 and sr['changed_units_here']==12 and sr['unchanged_units_in_original_seal']==10
assert sr['prior_53_file_seal_and_seven_earlier_sealed_records_unchanged']
effective={x['native_label']:x for x in sr['effective_paths_and_hashes']}
successor_manifest=S/'VOL_III_D_SCHEMES_19_successor_SHA256SUMS.txt'
assert H(successor_manifest)=='b77073e555a31019bcc8d4264ffa1b9f0c1090c622e271b1a0e09dfb9f0c5ec7'
extra_seals=[]
for folder,m,expected in [(S,successor_manifest,29),(F,F/'VOL_III_D_SCHEMES_19_full_review_SHA256SUMS.txt',7)]:
 count=0
 for line in m.read_text().splitlines():
  if not line.strip():continue
  h,name=line.split('  ',1);p=folder/name;assert H(p)==h and p.stat().st_mode&0o777==0o444,name;count+=1
 assert count==expected and m.stat().st_mode&0o777==0o444
 extra_seals.append(dict(manifest=str(m.relative_to(W)),sha256=H(m),files_including_manifest=count+1))
tags={}
for line in (W/'source/stacks/source/tags/tags').read_text().splitlines():
 if line and not line.startswith('#'):
  tag,label=line.split(',',1);tags[label]=tag
anchors=[];refs=set();texts={};longlines=[]
for u in units:
 p=W/u['staged_file'];s=p.read_text();texts[u['label']]=s
 assert H(p)==u['unit_sha256']==effective[u['native_label']]['unit_sha256']
 assert H(W/u['original_staged_file'])==u['original_unit_sha256']==r['unit_sha256'][u['native_label']]
 assert s.count('\\begin{proof}')==s.count('\\end{proof}')==1
 assert len(re.findall(r'\\begin\{(?:theorem|lemma|proposition|example)\}',s))==1
 assert '\\label{'+u['native_label']+'}' in s
 anchors+=re.findall(r'\\label\{([^}]+)\}',s)
 refs.update(re.findall(r'\\(?:ref|eqref|autoref|pageref)\{([^}]+)\}',s))
 longlines += [(u['label'],i,len(line)) for i,line in enumerate(s.splitlines(),1) if len(line)>80]
 assert not re.search(r'\\begin\{[^}]+\}.+\\end\{',s)
assert len(anchors)==len(set(anchors))==272
assert refs<=set(anchors)|set(tags),sorted(refs-set(anchors)-set(tags))
assert not longlines,longlines
prior=set()
for p in (D/'stacks_units').rglob('*.tex'):prior.update(re.findall(r'\\label\{([^}]+)\}',p.read_text()))
assert not prior&set(anchors),sorted(prior&set(anchors))
native={u['native_label']:u for u in units};order=json.loads((S/'VOL_III_D_SCHEMES_19_successor_order.json').read_text())
assert len(order)==len(set(order))==22 and set(order)==set(native)
position={l:i for i,l in enumerate(order)}
for u in units:
 for dep in u['native_dependencies']:
  assert dep in native and position[dep]<position[u['native_label']]
  assert '\\ref{'+dep+'}' in texts[u['label']],(u['label'],dep)
external={x:tags[x] for x in sorted(refs-set(anchors))}
assert len(external)==6
buildpath=S/'VOL_III_D_SCHEMES_19_successor_compile.json';build=json.loads(buildpath.read_text())
assert build['exit_code']==0 and not build['overfull_pt'] and not build['unresolved_references_or_citations']
pdf=W/'work/paper19_blind/native_successor_build/verify_paper19_native_successor.pdf'
assert pdf.is_file();pages=len(PdfReader(pdf).pages)
harness=S/'verification/verify_paper19_native_successor.tex';s=harness.read_text()
assert len(re.findall(r'\\input\{',s))==22
assert len(re.findall(r'\\newlabel\{',s))==6
bib=N/'native/sites-cohomology/sites-cohomology.bib'
out=dict(status='PASS',recorded_at=datetime.now(timezone.utc).isoformat(),paper_sha256=r['paper_sha256'],bibliography_sha256=r['bibliography_sha256'],unit_count=22,
 unit_sha256={u['label']:u['unit_sha256'] for u in units},unit_order=order,unique_labels=len(anchors),
 external_long_labels=external,unresolved_references=[],long_lines=[],prior_native_label_collisions=[],
 original_sealed_artifact_count_including_manifest=sealed+1,original_sealed_manifest_sha256=H(manifest),original_native_receipt_sha256=H(final),
 final_native_receipt_sha256=H(successor_final),successor_manifest_sha256=H(successor_manifest),additional_sealed_cohorts=extra_seals,
 changed_native_units=12,unchanged_original_native_units=10,all_original_seals_preserved=True,
 native_mapping_sha256=H(S/'VOL_III_D_SCHEMES_19_successor_mapping.json'),native_bibliography_path=str(bib.relative_to(W)),native_bibliography_sha256=H(bib),
 build_record=str(buildpath.relative_to(W)),build_record_sha256=H(buildpath),build=build,harness_sha256=H(harness),harness_pdf_sha256=H(pdf),harness_pages=pages,
 compiler_scope='Local22-unit standalone harness; six pinned external long labels are resolved by tag-labelled newlabel records. Upstream chapter proof bodies are not compiled. This is not an actual Stacks Makefile extension build.',
 mapper_activity='Fresh byte/hash, native schema, reference closure, dependency order, collision and recorded-build consistency checks. The mapper did not rerun LaTeX, view native PDF pages, or claim22 complete native proof readings.',
 mathematical_computation=False,root_final_native_proof_review='Separate gate and actual event table; not inferred from this structural PASS.',
 central_mutations=0,recorded_by='GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed; /root/sa23_audit')
(O/(P+'native_validation.json')).write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ['unit_sha256','build','unit_order']},ensure_ascii=False,indent=2))

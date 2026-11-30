#!/usr/bin/env python3
"""Stage Paper XX cumulative metadata and a verification-preserving bib union.

No paper or central file is written. A separate guarded transaction may later
apply the reviewed before/after bytes, after publication and native gates.
"""
from pathlib import Path
from datetime import datetime,timezone
import argparse,csv,hashlib,json,re
from VOL_III_D_SCHEMES_refresh_workbench import group,bib_entries
W=Path(__file__).resolve().parents[2];D=W/'deliverables';O=D/'records/sa23_audit/PAPER20'
P='VOL_III_D_SCHEMES_PAPER20_';PD=D/'papers/20_quotients_torsors'
T=PD/'VOL_III_D_SCHEMES_20_quotients_torsors.tex';B=PD/'VOL_III_D_SCHEMES_20_references.bib'
H=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
ap=argparse.ArgumentParser();ap.add_argument('--assembly-receipt');ap.add_argument('--assembly-pending-reason');args=ap.parse_args()
assert H(T)=='036f547c6999486b037f7ef2b66e8c559e5da9689d7ffff37d8e903e14637ddd'
assert H(B)=='b7af4c7a85379ca56ffe26cb9682db5386c98992e81641d46abc700ab19cffac'
with (O/(P+'unit_outline_v2.tsv')).open() as f:units=list(csv.DictReader(f,delimiter='\t'))
assert len(units)==12
assembly=None
buildtext=('The twelve native exports and the separate proposed222-unit upstream Makefile trial '
 'are still pending at this metadata-preparation stage. This draft does not claim '
 'a successful native build or inspected native pages; the final transaction must '
 'bind their actual completed receipts before it can apply this text.')
if args.assembly_receipt:
 p=W/args.assembly_receipt if not Path(args.assembly_receipt).is_absolute() else Path(args.assembly_receipt)
 a=json.loads(p.read_text());assert a['make_exit_code']==0 and a['pdf_exists']
 assert not a['undefined_references_or_citations'] and not a['overfull_pt']
 assert not a['multiply_defined_label_warnings']
 assert a['completed_auxiliary_targets']==a['expected_auxiliary_targets']
 assembly=dict(path=str(p.relative_to(D)),sha256=H(p),pages=a['pages'],build_kind=a['build_kind'])
 buildtext=('The separate proposed222-unit assembly actually ran the pinned-source Stacks '
  f'Makefile chapter target and produced {a["pages"]} pages with exit code0, '
  'complete prerequisites, no unresolved references/citations, no overfull boxes '
  'and no multiply defined labels. Its exact build receipt is `'+assembly['path']+
  '` (SHA256 `'+assembly['sha256']+'`). This is an actual build event, distinct '
  'from proof review, page inspection, and external publication. No local native harness run is claimed. '
  'Any visual review retains only the pages actually viewed in its separate receipt.')
if args.assembly_pending_reason:
 assert assembly is not None
 buildtext+=' This initial compiler-successful trial does not close the assembled-readability gate: '+args.assembly_pending_reason+' A separate wrapper successor and its actual receipt are required; the native mathematical bytes remain unchanged.'

notation='''## Paper XX: quotient sheaves, rigid descent and finite torsors

| Symbol | Exact convention |
|---|---|
| `G`, `H`, `H/G` | `H=GL_n,S`; `G` is a finitely presented closed subgroup in main A. `H/G` is the fppf sheafification of right cosets; no existence as an algebraic space is presupposed. |
| Free action | Trivial stabilizers on every test scheme, including nilpotent tests; equivalently the action relation maps monomorphically to the square. No common fixed geometric point is a weaker condition. |
| Torsor | Right torsor in the explicitly specified topology. Except for general-site B, the topology is fppf. For affine `G`, it is a scheme affine over its base. This alone does not make its structural morphism flat when `G` is nonflat. |
| `BG`, `[Q/H]` | Classifying stack of fppf `G`-torsors and quotient stack of the left `H`-action. Extension/reduction of structure group identifies `BG` with `[H/G / H]` without assuming flatness of `G`. |
| Universal rigidity | The automorphism sheaf is trivial after every base change. The separate finite-Galois clause assumes only `Aut_L(ξ)=1`, and concludes only ordinary `Aut_k=1`. |
| `B`, `C`, `ρ`, `β` | Commutative Hopf coordinate algebra `B`, torsor algebra `C`, unital coaction `ρ:C→C⊗B`, and `β(c⊗d)=(c⊗1)ρ(d)`. Noncocommutative `B` is allowed; geometric arrows reverse algebra maps. |
| Finite-flat torsor data | `C` is finite locally free and faithfully flat, not merely an algebra with invertible `β`. Ranks agree with `B`, and invariants are exactly the base ring. |
| `α_p`, `T_a` | Frobenius kernel in the additive group; `T_a=Spec R[z]/(z^p−a)`. An arrow `a→a′` has parameter `b` with `a′=a+b^p` and coordinate pullback `z′→z+b`. |
| `H¹_fppf` | Isomorphism classes of torsors: a pointed set in general, an abelian group for commutative groups. The full groupoid also retains morphisms and automorphisms. |
| `Bun_G(X/Y)` | The stack whose `T`-objects are `G_T`-torsors on `X_T`, equivalently `Hom_Y(X,BG)`. Algebraicity of this stack does not answer an unspecified coarse-moduli problem. |
| Finite versus finite étale | The finite-constant fundamental-group clause remains in III.C. The finite-locally-free Hopf classification, infinitesimal `α_p`, and nonflat cocycle boundary remain in III.D. |
'''
mechanisms={
 'theorem-homogeneous-flatness':'The free flat-group quotient theorem gives one implication. If the homogeneous quotient is an algebraic space, the smooth general-linear quotient stack is algebraic and equals BG; the known BG criterion forces flatness. The finite algebra supplies the explicit obstruction.',
 'theorem-rigid-descent':'Uniqueness in each Isom sheaf glues local isomorphisms and forces the cocycle; effective stack descent supplies the marked object. In the finite-Galois clause all intersections are products of fields, allowing the weaker automorphism hypothesis.',
 'theorem-hopf-torsors':'Affine descent produces the finite locally free coordinate algebra; the canonical map is the dual torsor relation. Faithful flatness supplies an fppf cover, while rank cancellation and the equalizer give rank and invariants.',
 'theorem-alpha-p-groupoid':'A monic polynomial gives the explicit torsor; affine additive cohomology trivializes the extended cocycle, and invariant differences classify every arrow. The perfect-field polynomial basis gives infinitely many classes.',
 'lemma-homogeneous-classifying':'Contracted products extend structure group, and the fibre above the identity coset reduces it. The explicit inverse maps retain arrows and base change without flatness assumptions.',
 'example-nonflat-finite-subgroup':'Primitive Hopf operations preserve the two relations. An upper-unipotent matrix gives the closed embedding; odd vector-space length over the length-two local Artinian base proves nonflatness.',
 'corollary-free-general-linear':'This is the known general linear special case of Stacks06PH, with test-scheme freeness and the entire quotient/torsor conclusion preserved.',
 'example-fixed-point-free-not-free':'The squared multiplicative action has stabilizer μ₂ but one fppf orbit. The quotient exists; the claimed torsor conclusion under the weaker phrase fails.',
 'example-infinitesimal-automorphisms':'Fields kill nilpotent α_p parameters, while dual numbers supply a nonidentity translation. Pointwise automorphism triviality and universal rigidity are different.',
 'proposition-torsor-cocycles':'The known cocycle classification is cited, and the map s_i↦s′_i h_i⁻¹ verifies the right-action gauge orientation and every equivariant arrow.',
 'proposition-proper-bundle-stack':'BG has an affine finitely presented diagonal and a suitable atlas. The exact Hall–Rydh Hom-stack theorem applies to a proper flat finitely presented source.',
 'proposition-curve-bundle-stack':'The full known smoothness and dimension conclusion is Behrend’s theorem as stated by Heinloth–Schmitt under the printed curve/reductive hypotheses.'}
assert set(mechanisms)=={u['label'] for u in units}
dictionary=['## Paper XX: flatness, descent and torsor classification','',
 'Known quotient, cocycle and bundle-stack theorems retain exact authorship and source locators. The unsigned programme among Grothendieck’s papers is not assigned a resolved working hand.','',
 '| Printed finding | Meaning and proof mechanism | Complete proof or cited deduction |','|---|---|---|']
for u in units:dictionary.append('| `'+u['label']+'` | '+mechanisms[u['label']]+' | `'+u['proof_at'].replace(' ; ','`; `')+'` |')
report='''## 2026-11-30 — Paper XX integration: quotient and torsor questions

Paper XX, *Flatness and torsor descent in Grothendieck’s quotient questions*, contains four main theorems and eight supporting units. The exact homogeneous quotient criterion is a consequence of the known free-action and classifying-stack theorems. General-site rigid descent and its separately weaker finite-Galois clause are proved at their explicit hypotheses. Finite locally free torsors receive the complete Hopf coordinate groupoid; every affine alpha_p object, arrow and automorphism is explicit. The ordinary cocycle classification and the proper-family/curve bundle-stack conclusions retain their known credit.

All19 selected source identities and12 additional clause/boundary rows were compared. Exactly geo-Kd has a whole-equal printed target. Main A strengthens the earlier precise criterion; main B retains the general-site clause and adds its independently proved, precisely qualified finite-Galois supplement. The older geometric-field-only wording is not silently identified with universal sheaf rigidity or ordered against the new hypothesis for arbitrary fppf stacks. Kf/Kg and14 dossier rows retain proper or compound clauses. The34 historical statement-check associations are admitted only to INDEX CHECKS with their original actors, dates, scopes and outcomes, not as fresh proof events. The shared finite certificate remains one historical execution. No entire archival question is declared settled.

The12 own printed entries give284 cumulative crosswalk rows and222 native units; the19 original source entries are admitted under their existing IDs. The five exact problem questions and reviewed existing object tags are closed. MP060 retains the III.D finite-flat/nonflat clauses and an explicit III.C finite-constant boundary. Current source-aware proof readings, original statement-only reproofs, later comparisons, finite execution, native checks and page views are kept separate.

Three local Stacks proof corrections concern06PH and06PK. The first06PK map is s composed with the second projection, not merely a type repair by phi composed with the first projection; the rejected tentative repair is documented. No source file is changed and no source lemma is refuted.

The master bibliography gains four distinct keys. The existing Stacks entry keeps every older field, with a separately named PaperXX verification-scope field added as an explicit union. The current Open Maths lesson is credited with its disclosed AI authorship; its separately attributed subsection is not assigned an invented effort. Heinloth–Schmitt’s credit to Behrend is retained without claiming the original thesis proof was opened. The volume remains INCOMPLETE.
'''+ '\n'+buildtext+'\n'
volume='''## Paper XX added to the prepared volume index

The earlier index remains a historical snapshot. This prepared twentieth package has no assigned public record number or external deposit implied by integration.

| Paper | Individual deposit sheet | Publication evidence |
|---|---|---|
|20|[Flatness and torsor descent in Grothendieck’s quotient questions](paper/VOL_III_D_SCHEMES_20_deposit.md)|`checks/records/VOL_III_D_SCHEMES_20_publication_gate.json`|

After its authorized guarded integration and actual workbench refresh, the prepared workbench contains20 papers and284 printed statements, with222 native units. Earlier version manifests and all prior accepted native files remain preserved. Actual completion is recorded by the separate transaction and refresh receipts.
'''+ '\n'+buildtext+'\n'
decision='''## Paper XX: bounded identity, native and provenance decisions

Only RESEARCH_SA23 geo-Kd is whole-equal to a printed statement. Its native specialization of06PH is a lemma; the paper’s corollary label and own draft EID are retained separately. The three paper examples keep native kind example and use the permitted INDEX kind counterexample, under the established normalization policy. Native RECORDS.same_as remains blank for all12 units; the earlier ledger equality belongs only to INDEX/source consolidation.

The general-site rigid-descent statement is not silently restricted to fppf. Its weaker finite-Galois clause is separate and does not conclude universal sheaf rigidity. MP060’s finite structural-group identity has a mixed boundary: general Hopf/alpha_p/nonflat clauses are III.D, the finite-constant fundamental-group clause is III.C. No broad heading is closed wholesale and no distinct original ID is discarded.

All34 old check associations retain their historical status in INDEX CHECKS only. A shared original finite execution is not recast as two new runs. The current mapper’s source comparison is not an independent reconstruction. Root’s current finite run, the fresh original reconstruction and its later source-aware comparison have their separate actual records.
'''
snippets={'notation_snippet.md':notation,'dictionary_snippet.md':'\n'.join(dictionary),'report_snippet.md':report,'volume_deposit_snippet.md':volume,'decision_snippet.md':decision}
updates={}
for name,app in [('VOL_III_D_SCHEMES_notation_sheet.md',notation),('DICTIONARY.md','\n'.join(dictionary)),('VOL_III_D_SCHEMES_report.md',report),('LEDGER.md',report),('VOL_III_D_SCHEMES_deposit.md',volume),('OPEN_DECISIONS.md',decision)]:
 p=D/name;old=p.read_text();assert app.strip().splitlines()[0] not in old
 new=old+'\n'+app.strip()+'\n';updates[name]=dict(operation='byte-prefix-preserving append',before_sha256=H(p),after_sha256=hashlib.sha256(new.encode()).hexdigest(),content=new,appended_text=app.strip()+'\n')
for name,s in snippets.items():(O/(P+name)).write_text(s.strip()+'\n')

master=D/'VOL_III_D_SCHEMES_references.bib';old=master.read_text();masterrows=bib_entries(old)
assert len(masterrows)==len({r['citation_key'] for r in masterrows})
oldkeys={r['citation_key'] for r in masterrows};local=B.read_text();blocks={}
for m in re.finditer(r'@\w+\s*\{',local):
 body,end=group(local,m.end()-1);key=body.split(',',1)[0].strip();blocks[key]=local[m.start():end]
assert set(blocks)=={'Stacks','Montpellier26Programme','HallRydh2019Hom','HeinlothSchmitt2010','OpenMathsQuotients2026'}
newkeys=sorted(set(blocks)-oldkeys);assert set(newkeys)==set(blocks)-{'Stacks'}
matches=[]
for m in re.finditer(r'@\w+\s*\{',old):
 body,end=group(old,m.end()-1)
 if body.split(',',1)[0].strip()=='Stacks':matches.append((m.start(),end,old[m.start():end]))
assert len(matches)==1
a,b,ob=matches[0];assert 'verification_scope_paper20' not in ob
scope=re.search(r'verification_scope=\{(.*)\}\s*\n\}',blocks['Stacks'],re.S).group(1)
extra='PaperXX scoped source union: '+scope+' Mapper additionally read the complete units02ZI,04US,04UT,0CQJ,06PK,0498,0499,049A,049B,049C,0DNP,022Z,07S1,07S2,03AH at the exact ranges in records/sa23_audit/PAPER20/VOL_III_D_SCHEMES_PAPER20_stacks_comparisons_v2.tsv. No recursive all-dependency or original-handwriting check is claimed.'
nb=ob[:-1].rstrip()+',\n verification_scope_paper20={'+extra+'}\n}'
append='\n% Paper XX: four newly admitted scoped references.\n\n'+'\n\n'.join(blocks[k] for k in newkeys)+'\n'
new=old[:a]+nb+old[b:]+append
updates[master.name]=dict(operation='four distinct-key appends plus explicit scope-field union on Stacks; all older fields and values preserved',before_sha256=H(master),after_sha256=hashlib.sha256(new.encode()).hexdigest(),content=new,appended_text=append,replace_exact={'old':ob,'new':nb},verification_union_field='verification_scope_paper20')
(O/(P+'bibliography_append.bib')).write_text(append)
(O/(P+'bibliography_comparison.json')).write_text(json.dumps(dict(local_keys=list(blocks),new_keys=newkeys,reused_key='Stacks',existing_stacks_entry=ob,proposed_stacks_entry=nb,old_verification_preserved=True,new_scope_does_not_claim_whole_Stacks=True,older_paper_bibliographies_changed=False,master_before_entries=len(masterrows),projected_master_entries=len(masterrows)+4),ensure_ascii=False,indent=2)+'\n')
ancillary={str(p.relative_to(D)):H(p) for p in [PD/'BUILD.md',PD/'VOL_III_D_SCHEMES_20_deposit.md',PD/'VOL_III_D_SCHEMES_20_opening_requirements.tsv']}
manifest=dict(status='STAGED ONLY; publication/native gates and root APPLY required',recorded_at=datetime.now(timezone.utc).isoformat(),paper_sha256=H(T),bibliography_sha256=H(B),pdf_sha256=H(T.with_suffix('.pdf')),updates=updates,new_bibliography_keys=newkeys,explicit_existing_entry_change='Stacks: add verification_scope_paper20 only; preserve every old field/value',individual_paper_files=ancillary,upstream_build=assembly,upstream_pending=assembly is None or bool(args.assembly_pending_reason),upstream_pending_reason=args.assembly_pending_reason,expected_workbench_papers=20,expected_workbench_statements=284,expected_native_units=222,central_literature_already_appended_by_root='2026-11-30T09:27:00.840153+00:00; preserve verbatim, no duplicate append',central_mutations=0)
(O/(P+'metadata_manifest.json')).write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in manifest.items() if k!='updates'},indent=2))

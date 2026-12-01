"""Record paper06 only after root's complete proof/source/reading/page approval."""
from pathlib import Path
import csv,hashlib,json,re,shutil
W=Path(__file__).resolve().parents[1];R=W.parent;B=R/'VOL_III_B_CRYSTALS_base'
paper='06_weak_lefschetz';P=W/'papers'/paper;stem='VOL_III_B_CRYSTALS_06_weak_lefschetz'
model='GPT-6 Astra (OpenAI), ChatGPT Pro mode, 30 November 2026, VOL_III_B_CRYSTALS/root'
def read(p):
 with p.open(newline='') as f:r=csv.DictReader(f,delimiter='\t');return r.fieldnames,list(r)
def write(p,fields,rows):
 p.parent.mkdir(parents=True,exist_ok=True)
 with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=fields,delimiter='\t');w.writeheader();w.writerows(rows)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def block(name,key,text):
 p=W/name;s=p.read_text() if p.exists() else ''
 if key not in s:p.write_text(s+'\n'+text.strip()+'\n')
def join(a,b):return ' ; '.join(dict.fromkeys(x.strip() for x in (a+' ; '+b).split(' ; ') if x.strip()))
a=json.loads((W/'audits/root/VOL_III_B_CRYSTALS_weak_lefschetz_final_approval.json').read_text())
assert a['all_proof_gates']=='pass' and a['all_pages_inspected'] and a['expert_reading'] and a['newcomer_reading']
assert a['tex_sha256']==sha(P/(stem+'.tex')) and a['pdf_sha256']==sha(P/(stem+'.pdf'))
t=(P/(stem+'.tex')).read_text();aux=(P/(stem+'.aux')).read_text();nums={m[0]:m[1:] for m in re.findall(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{([^}]+)\}',aux)}
envs=[]
for m in re.finditer(r'\\begin\{(maintheorem|theorem|lemma|proposition|corollary|definition)\}(.*?)\\end\{\1\}',t,re.S):
 l=re.search(r'\\label\{([^}]+)\}',m[2])[1];envs.append((l,m[1],m[0]))
assert len(envs)==24
D='E:POLISH_CRISTAUX:';S='E:RESEARCH_SA15:'
# Each supporting ID is compared with the exact printed assertion, not only its title.
M={
'def-wl-explicit':([],[], 'Sections2–3','Complete explicit characteristic-two construction; all implicit existence and positivity proved.'),
'thm-wl-A':(['thm:main@POLISH_CRISTAUX_checkpoint_50_workbench_papers_paper1_main'],['cor:OC-surface-exact-degrees','thm:OC-explicit-integral-counterexample','thm:OC-product-exact-degrees'],'Sections2–6','Surface portion already public00936v3; integral torsion threshold and universal product injectivity additional to that note.'),
'thm-wl-B':(['thm:all-primes'],['thm:OC-surface-coherent-counterexample','cor:OC-all-prime-integral-counterexample','cor:OC-all-prime-product-degrees'],'Sections2–6','All-prime surface portion already public00936v3; integral product conclusion and sufficient degree bound proved here with all prime quantifiers.'),
'thm-wl-C':(['thm:intro-injectivity'],[],'Section7','Intrinsic existence and exact degree threshold independently reconstructed; fixed445 model is separately checked after exposure.'),
'lem-wl-curve':(['lem:curve'],['lem:OC-generated-Tango-root'],'Section2','Classical Artin–Schreier/Tango ingredient, full explicit uniformizer/divisor proof; public predecessor credited.'),
'lem-wl-eigen':(['lem:eigen'],[],'Section2','Cyclic eigensheaves for every integer coefficient, with quotient convention and negative base twist.'),
'prop-wl-polarization':(['prop:polarization'],['prop:OC-generated-Raynaud'],'Section2','Zheng endpoint nonvanishing is known; generation, exact very ample power and all parameters proved; public predecessor credited.'),
'lem-wl-dimensions':(['lem:dimensions'],[],'Section2','Exact pole and Leray computations2,4,6,556,9 and all higher negative vanishings; public predecessor credited.'),
'prop-wl-roots':(['lem:roots'],['lem:OC-Kummer-very-ample'],'Section3','Public theorem in every positive dimension and characteristic, every integer twist and cohomological degree. WB-0003.002v1 zero-dimensional omission corrected; publicv3 already corrected it.'),
'cor-wl-picard':([],[],'Section3','Public00936v3 corollary; Kweon7.6 supplies alpha_p; no geometric-point kernel asserted. Irregularity565 restored.'),
'lem-wl-differentials':(['lem:differentials'],['lem:OC-explicit-differential-bound','lem:OC-surface-uniform-negative-bounds'],'Section4','Logarithmic inclusion, residue counts35/591 and all-prime uniform negative bounds checked symbolically.'),
'lem-wl-torsion-bounds':(['lem:torsion-bounds'],['lem:OC-first-degree-torsion'],'Section5','Standard derived crystalline base change and conjugate/Hodge consequences, credited to Berthelot–Ogus and Illusie; no new foundational comparison claimed.'),
'prop-wl-product-growth':(['prop:product-growth'],['prop:OC-product-integral-counterexample'],'Section5','Every smooth product section, explicit dimension growth and nonsurjectivity on full torsion; all-prime numerical choice also printed.'),
'prop-wl-criterion':(['prop:criterion'],['prop:OC-product-saturation-criterion'],'Section6','Universal product injectivity and sufficient saturation; full relative de Rham differential and separate shifted-cone finishing proof.'),
'lem-wl-iteration':(['lem:iteration'],['lem:OC-positive-Tango-iteration'],'Section7','Mukai iteration credited; local normalization, flat integral fibres, ample Tango divisor and first Betti preservation proved with signs fixed.'),
'def-wl-threefold':([],[],'Section7','Specific21/5 iterations,843 simultaneous445th roots, first eight embedding sections; construction existence checked in following proposition.'),
'prop-wl-threefold-positive':(['prop:threefold-positive'],['prop:OC-Tango-threefold','lem:OC-threefold-multiroot'],'Section7','Exact445 positivity and b1=842 proved after exposure. Earlier coherent lower bound is preserved and strengthened by Lemma7.4.'),
'lem-wl-threefold-negative':(['lem:threefold-negative'],['lem:OC-threefold-negative-degrees'],'Section7.1','Exact360,1,0 and1203,1,0; dual after symmetric power, extension nonannihilation and actual characteristic-two splitting.'),
'lem-wl-threefold-forms':(['lem:threefold-forms'],['lem:OC-threefold-differential-degrees'],'Section7.2','Every negative twist in stated range; no claim pulled-back Tango map is everywhere a subbundle.'),
'lem-wl-first-lattice':(['lem:first-lattice'],['lem:OC-integral-first-lattice'],'Section7.3','Whole after-exposure proof: regularity/Stein, prime-to-two norm, exact Tango coefficient and Picard monomorphism; not relabelled independent.'),
'thm-wl-injectivity-exact':(['thm:injectivity-exact'],['thm:OC-integral-injectivity-counterexample','thm:OC-exact-integral-injectivity-degrees'],'Section7.4','Every smooth member of the fixed445 model; two kernel bounds and exact all-degree injectivity. Existence reconstruction and fixed model verification distinguished.'),
'prop-wl-character-kernel':([],[],'Section7.5','Second full degree-two proof, from frozen tame-character mechanism; root-invariant case compared on base without an assumed lifted mu5 action; wrapped character-zero product not assumed zero.'),
'thm-wl-regularity':(['thm:regularity'],[],'Section8','Explicit regularity expression for known sufficiently ample BMS/Berthelot theorem, not a new main theorem; independently derived bound.'),
'cor-wl-positive-comparisons':([],[],'Section8','Known complete-intersection/W2-lifting Hodge comparisons of Cotner–Zavyalov; exact dimension bound retained and no divisor lift required.')}
M={l:([D+x for x in d]+[S+x for x in ss],pr,cr) for l,(d,ss,pr,cr) in M.items()};assert set(M)=={x[0] for x in envs}
M={l:(ids or ['N:VOL_III_B_CRYSTALS:'+l],pr,cr) for l,(ids,pr,cr) in M.items()}
# Additional A-family scope mapping is supplied separately after its original statements are read.
extra=W/'audits/crystalline/VOL_III_B_CRYSTALS_A_family_paper06_mapping.tsv'
if extra.exists():
 _,er=read(extra)
 for e in er:
  labels=[l for l in M if l in e.get('paper_label','')]
  if len(labels)==1 and e.get('fully_represented')=='yes':
   l=labels[0];ids,pr,cr=M[l];M[l]=(ids+[e['item_id']],pr,cr+' '+e.get('relation',''))
proofs={
'AB':('audits/descent/VOL_III_B_CRYSTALS_weak_lefschetz_partial_reconstruction.md','310db69aa10f9d3465bea50c16b9cecd3845e63ac6632057c8182195f41212ac'),
'C':('audits/descent/VOL_III_B_CRYSTALS_weak_lefschetz_C_and_injectivity_reconstruction.md','e006fea9db830626400b25911e83a9ff74e3e08b5cf756ea6782687d935d205e'),
'Apositive':('audits/descent/VOL_III_B_CRYSTALS_weak_lefschetz_A_saturation_reconstruction.md','dc1aa0e4e9a065aa391105567cbcac8e8a39d04d2a8fe243d9bee246d6612c59'),
'comparison':('audits/descent/VOL_III_B_CRYSTALS_weak_lefschetz_postfreeze_comparison.md','309b77e7ae02555476fe594126ed5e3a77a728e9ad2ea4fc5389767ac78f5a8e'),
'D':('audits/formal/blind_weak_lefschetz/VOL_III_B_CRYSTALS_weak_lefschetz_D_independent_reconstruction.md','7dba00682467d5d88790ae89fd5db787a23b6826fbaceb4904d90b08e5f2d25f')}
for p,d in proofs.values():assert sha(W/p)==d,p
ind={'thm-wl-A':['AB','Apositive','comparison'],'thm-wl-B':['AB','Apositive','comparison'],'thm-wl-C':['C','comparison'],'thm-wl-regularity':['D']}
inf,inv=read(W/'VOL_III_B_CRYSTALS_inventory.tsv');ix={r['item_id']:r for r in inv};ef,events=read(W/'CHECK_EVENTS.tsv');events=[r for r in events if not r['event_id'].startswith('C06-')];checks={}
for n,(l,k,stmt) in enumerate(envs,1):
 ids,pr,cr=M[l]
 if not ids:ids=['N:VOL_III_B_CRYSTALS:'+l];M[l]=(ids,pr,cr)
 checks[l]=[]
 for j,eid in enumerate(ids,1):
  cid=f'C06-{n:02}-{j:02}-T';checks[l].append(cid)
  events.append(dict(event_id=cid,statement_id=eid,date='2026-11-30',who=model,type='targeted proof check',scope='Full printed assertion '+l+' and complete proof/dependencies; original statement compared where this is an inherited identity. '+cr,outcome='Pass at exact printed scope. Earlier-source proof not newly certified merely by ID mapping.',evidence=f'papers/{paper}/{stem}.tex; audits/root/VOL_III_B_CRYSTALS_weak_lefschetz_root_proof_review.md'))
  if l in ind:
   cid=f'C06-{n:02}-{j:02}-I';checks[l].append(cid)
   scope='Separate same-model statement-led reconstruction, frozen before inherited proofs; read with unchanged original and post-freeze corrections. Exact whole main statement verified.'
   if l=='thm-wl-C':scope+=' C is existential; independent construction uses a sufficiently large odd root degree. Fixed445 and stronger first-lattice lemma are after-exposure checks, not certified by this event.'
   if l=='thm-wl-regularity':scope='Independent derivation of the explicit bound over an algebraically closed field only, exactly as in the frozen D packet. The broader perfect-field scope is a separate current targeted proof check, not relabelled independent. Known sufficient-ampleness principle. Unexpected public A/B abstract exposure occurred only after D proof was complete and is disclosed.'
   events.append(dict(event_id=cid,statement_id=eid,date='2026-11-30',who=model+'; separate same-model reconstruction worker',type='independent re-proof',scope=scope,outcome='Pass with exact exposures and corrections preserved; no human or different-model certification.',evidence=' ; '.join(proofs[x][0] for x in ind[l])))
  if eid not in ix:
   assert eid.startswith('N:'),eid
   r={x:'' for x in inf};r.update(item_id=eid,source_run='VOL_III_B_CRYSTALS',source_file=f'papers/{paper}/{stem}.tex',kind=k,statement_short=cr,series='Cohomology and motives, II: crystals, the de Rham complex and descent',recorded_checks='No inherited E:identity invented; prior public credit preserved where applicable.',notes='Locally registered supporting identity, not a priority assertion.');inv.append(r);ix[eid]=r
for eid in {e for ids,pr,cr in M.values() for e in ids}:
 ls=[l for l in M if eid in M[l][0]];r=ix[eid];r.update(paper=join(r['paper'] if re.match(r'^\d\d_',r['paper']) else '',paper),printed_label=join(r['printed_label'] if re.match(r'^\d\d_',r['paper']) else '', ' ; '.join(nums[l][0]+' ['+l+']' for l in ls)),state='printed-checked',your_check=join(r['your_check'],' ; '.join(c for l in ls for c in checks[l])),check_outcome='Whole current printed proof and exact dependencies passed; independent reconstructions have separate events and limitations.',credited_to=join(r['credited_to'],' ; '.join(dict.fromkeys(M[l][2] for l in ls))))
# Finite arithmetic events certify the indicated calculations only.
for n,l in enumerate(['lem-wl-curve','lem-wl-dimensions','prop-wl-threefold-positive','lem-wl-threefold-negative'],1):
 eid=M[l][0][0];cid=f'C06-ARITH-{n:02}';checks[l].append(cid);ix[eid]['your_check']=join(ix[eid]['your_check'],cid)
 events.append(dict(event_id=cid,statement_id=eid,date='2026-11-30',who=model,type='computation or formal certificate',scope='Both original arithmetic programs rerun unchanged, source inspected; independent pole-count/Riemann–Roch and F2 transition checks. Finite numbers and identities only.',outcome='Pass; no geometric smoothness, all-prime or all-degree proof inferred from finite tests.',evidence='audits/root/VOL_III_B_CRYSTALS_wl_original_rerun_receipts.json; audits/root/VOL_III_B_CRYSTALS_wl_independent_arithmetic.json'))
# The source claim contains separate unit-F material which is not disposed of by this paper.
eid='E:DOSSIER_CRISTAUX_DESCENTES:ASSESSMENT:MP-SA15-122'
if eid in ix:
 r=ix[eid];r['paper']=join(r['paper'],paper);r['state']='partially-settled; full restriction refuted, unit-F part separately routed';r['notes']=join(r['notes'],'Paper06TheoremsA–Crefute unrestricted full integral saturation/injectivity at cote4§8.3; Theorem8.1andCor8.2retain known positive ranges. Stable unit-F exact sequence/counting portions are separate and are not newly certified here.');r['your_check']=join(r['your_check'],'C06-GROTH')
 events.append(dict(event_id='C06-GROTH',statement_id=eid,date='2026-11-30',who=model,type='used and rechecked in this run',scope='Cote4scans3–5, deleted degree qualification and admitted§8.3torsion/injectivity assertions; full restriction part of assessment only.',outcome='Unrestricted assertions refuted by full-hypothesis examples; sufficient degree/lifting forms retained. No conclusion on separate unit-F statements.',evidence=f'papers/{paper}/{stem}.tex Sections1,5–8; audits/root/VOL_III_B_CRYSTALS_weak_lefschetz_root_proof_review.md'))
write(W/'VOL_III_B_CRYSTALS_inventory.tsv',inf,inv);write(W/'CHECK_EVENTS.tsv',ef,events)
cf,cross=read(W/'CROSSWALK.tsv');cross=[r for r in cross if r['paper']!=paper]
for l,k,b in envs:cross.append(dict(paper=paper,paper_label=l,ledger_ids=' ; '.join(M[l][0]),check=' ; '.join(checks[l]),stacks='ingredients:0FD6,0FD9,07MU,07MX,07MY,08A3,08A6; no exact example tag',credit=M[l][2]))
write(W/'CROSSWALK.tsv',cf,cross)
qa=P/(stem+'_build_check.json');d=json.loads(qa.read_text());d.update(visual_inspection=a['visual_record'],expert_reading='Complete',newcomer_reading='Complete',source_sha256=a['tex_sha256'],pdf_sha256=a['pdf_sha256']);qa.write_text(json.dumps(d,indent=2)+'\n')
(P/'BUILD.md').write_text(f'''# Build

Standalone source: {stem}.tex. Engine: pdfLaTeX; standard TeX Live packages; no external local inputs.

```
pdflatex -interaction=nonstopmode -halt-on-error {stem}.tex
pdflatex -interaction=nonstopmode -halt-on-error {stem}.tex
```

Environment fallback:

```
python code/VOL_III_B_CRYSTALS_build.py papers/{paper}/{stem}.tex
```

Final:29pages,24formal environments,3lettered main theorems,50unique labels,0overfull boxes,0unresolved references. Every final page inspected or byte-identical to an inspected image. Full expert and newcomer readings complete. All16bibliography entries verified at their precise cited scopes; no unopened original supports a proof.
''')
# One row per opened primary file; exact metadata/read scopes, never external source bytes.
C=R/'VOL_III_B_CRYSTALS_research_sources/crystalline';Q=R/'tmp/crystals/wl_sources'
specs=[
('BMS','https://arxiv.org/src/1602.03148',C/'1602.03148/integralpadicHodge.tex','Lemma2.12 full proof, original TeX811–849; publishedpp242–243. Known sufficiently ample principle.'),
('CotnerZavyalov','https://arxiv.org/src/2204.06121',C/'2204.06121/main.tex','Definition2.2.1/Theorem2.2.3 full Hodge proof414–496; Example3.3.6full proof833–868 and Totaro footnote.'),
('Grothendieck','https://grothendieck.umontpellier.fr/4.pdf',B/'his_text/4/4_scan003.tex','Cote4§8.1deleted sufficiently-large-degree qualification; complete scan transcription matched.'),
('Grothendieck','https://grothendieck.umontpellier.fr/4.pdf',B/'his_text/4/4_scan004.tex','Cote4§8.3admitted torsion/cokernel assertion; complete scan transcription matched.'),
('Grothendieck','https://grothendieck.umontpellier.fr/4.pdf',B/'his_text/4/4_scan005.tex','Cote4equation8.3.3integral injectivity; complete scan transcription matched.'),
('Illusie','https://doi.org/10.24033/asens.1374',C/'illusie1979.pdf','0,2.1.9p515;II3.11/3.11.2pp618–619;II6.14–6.16pp648–650; exact comparison/first-lattice inputs.'),
('Mukai','https://www.kurims.kyoto-u.ac.jp/preprint/file/RIMS1736.pdf',C/'mukai2011.pdf','RIMS1736originalpp1–9throughProp2.4; image printedp5Equation7also inspected. Negative base twist checked in quotient convention.'),
('NakkajimaYobuko','https://arxiv.org/src/1902.09110v3',C/'1902.09110v3.tex','AppendixTheorem9.1/Cor9.3pp63–64, originalTeX8041–8145complete proofs; perfect ground field.'),
('Zheng','https://arxiv.org/src/1509.04993',C/'1509.04993.tex','Sections2.1–2.3construction and corrections;Theorem3.7full proof; known endpointa=p,b=1.'),
('BerthelotOgus','https://press.princeton.edu/books/paperback/9780691082180/notes-on-crystalline-cohomology',B/'library/002_Notes on Crystalline Cohomology/Berthelot & Ogus, Notes on Crystalline Cohomology(Princeton, 1978).pdf','Cor7.9,setup7.17,Thm7.24,Cor7.25target proofs; originalpp7.15,7.31,7.32visually inspected; derived tensor/perfectness.'),
('Bhatt','https://arxiv.org/src/1109.0354',Q/'Bhatt2012/poschar.tex','Proposition7.2and entire proof459–482; roots of basis give generation, not very ampleness.'),
('BV','https://arxiv.org/src/2605.28278',Q/'BV2026/main.tex','Theorem1.2;Propositions3.13/3.14with entire proofs;pth-power generation and point separation, no very-ampleness claim.'),
('Kweon','https://arxiv.org/src/2008.01908v2',Q/'Kweon2022/NS_Group_Scheme.tex','Theorem7.6entire proof andQuestion7.7,TeX1617–1670;Pic^tau/alpha_p distinction.'),
('Lauritzen','https://arxiv.org/src/alg-geom/9502016',Q/'Lauritzen1995.tex','Introduction and entire§4.2theorem/proof853–935; journalmetadata author page.'),
('LauritzenRao','https://arxiv.org/src/alg-geom/9604012',Q/'LauritzenRao1996.tex','Introduction and entire§2construction/Claim/proof through320; n>=3,p>=n−1,dimension3n−3/nonvanishing3n−4.'),
('PublicSurface','https://hexagonmath.org/api/v1/works/2611.00936v3/source?path=kodaira_very_ample_surface.tex',C/'public_00936/source_api_response','Whole publicv3originalTeX, all statements/proofs/open questions/method; surface and all-characteristic predecessor.'),
('Stacks','https://stacks.math.columbia.edu',B/'stacks/source/crystalline.tex','07MU/07MX/07MY:base change,perfectness,completeness, exact opened passages4708–4779,4847–4937.'),
('Stacks','https://stacks.math.columbia.edu',B/'stacks/source/varieties.tex','Bertini0FD6;connectedness0FD9;regularity08A3andpersistence08A6, exact opened passages6595–6743,10920–10978,11287–11325.')]
for n,scope in [(12,'XII5.1/5.2complete proof,TeX387–463'),(14,'XIV3.1/3.2TeX725–780'),(18,'XVIII3.2.5/3.2.6.2TeX5758–5876')]:specs.append(('SGA4','https://doi.org/10.1007/BFb0070714',B/f'latex_sources/SGA4_FR/current/{n}/{n}.tex',scope+'; proper base change/affine vanishing/duality with exact coefficient hypotheses.'))
sources=[]
for key,url,p,scope in specs:
 assert p.is_file(),p
 sources.append(dict(key=key,url=url,source_file=p.relative_to(R).as_posix(),sha256=sha(p),bytes=p.stat().st_size,verification='Verified original at exact cited scope; no whole-work certification.',used=scope))
write(P/'VOL_III_B_CRYSTALS_06_SOURCES.tsv',list(sources[0]),sources)
# Exact bibliography text plus machine-readable verification metadata; author line in paper remains empty.
bibs=re.findall(r'\\bibitem\[([^]]+)\]\{([^}]+)\}(.*?)(?=\\bibitem|\\end\{thebibliography\})',t,re.S);assert len(bibs)==16
bib_titles={'BMS':'Integral p-adic Hodge theory','CotnerZavyalov':'Lefschetz theorems in flat cohomology and applications','Grothendieck':'Torsion en cohomologie cristalline','Illusie':'Complexe de de Rham--Witt et cohomologie cristalline','Mukai':"Counterexamples to Kodaira’s vanishing and Yau’s inequality in positive characteristics",'NakkajimaYobuko':'Degenerations of log Hodge de Rham spectral sequences, log Kodaira vanishing theorem in characteristic p>0 and log weak Lefschetz conjecture for log crystalline cohomologies','SGA4':'Théorie des topos et cohomologie étale des schémas, SGA 4, tomes 2--3','Zheng':'Counterexamples of Kodaira vanishing for smooth surfaces of general type in positive characteristic','BerthelotOgus':'Notes on crystalline cohomology','Bhatt':'Derived splinters in positive characteristic','BV':'Brauer--Manin obstruction from failure of Kodaira vanishing in positive characteristic','Kweon':'Bounds on the torsion subgroup schemes of Néron--Severi group schemes','Lauritzen':'Embeddings of homogeneous spaces in prime characteristics','LauritzenRao':'Elementary counterexamples to Kodaira vanishing in prime characteristic','PublicSurface':'Very ample counterexamples to Kodaira vanishing on surfaces in every characteristic, answering a question of Raynaud','Stacks':'The Stacks Project'}
bib=[]
for label,key,entry in bibs:
 matches=[x for x in sources if x['key']==key];assert matches,key
 year=re.search(r'\((\d{4})',label);year=year[1] if year else 'n.d.'
 bib.append('@misc{WL_'+key+',\n  title={'+bib_titles[key]+'},\n  year={'+year+'},\n  howpublished={'+entry.strip()+'},\n  note={Verified original. '+ ' ; '.join(x['used'] for x in matches)+'}\n}\n')
bib='\n'.join(bib);(P/'VOL_III_B_CRYSTALS_06_references.bib').write_text(bib)
bp=W/'VOL_III_B_CRYSTALS_references.bib';bs=bp.read_text();bs=re.sub(r'@misc\{WL_[\s\S]*?(?=\n@|\Z)','',bs).rstrip();bp.write_text(bs+'\n\n'+bib)
abstract=re.search(r'\\begin\{abstract\}(.*?)\\end\{abstract\}',t,re.S)[1].strip()
(P/'VOL_III_B_CRYSTALS_06_deposit.md').write_text('''# Deposit sheet

**Title:** Counterexamples to integral weak Lefschetz in Grothendieck’s Cristaux, after Raynaud and Mukai.

**Status:** complete manuscript, prepared update of Hexagon2611.00936v3 to proposedv4; not deposited. RepositoryWB-0003v1 becomes preparedv2, a distinct version sequence. All four permanent tags survive. Additional tags remain provisional until central filing. Author line empty.

**Subjects:** crystalline cohomology, weak Lefschetz, Kodaira nonvanishing, Tango–Raynaud varieties, Picard schemes. **Suggested MSC2020:**14F30,14F17,14J29. **Keywords:** integral crystalline cohomology; torsion; smooth hyperplane; very ample; Tango iteration; restriction kernel.

## Abstract

'''+abstract+'''

## Opening and evidence

Title/abstract name the source problem;§1states the admitted claim with cote4scans3–5 and the deleted degree qualification. TheoremsA–Cgive full hypotheses and all quantifiers; separate outline paragraphs and proof overview explain the two mechanisms. The known/new comparison credits Raynaud through opened Mukai, Tango, Zheng’s endpoint, public00936v3, Lauritzen/Lauritzen–Rao, Bhatt’s root trick, Kweon’s Picard implication, Cotner–Zavyalov, BMS and the recent Bernasconi–Valloni application at its actual scope.

All24formal environments are checked. Separate same-model reconstructions cover A/B and existentialC before inherited proofs; fixed445 and the stronger first-lattice lemma have after-exposure checks. The known regularity theorem has an independent derivation of its stated bound. Both relative-cone and tame-character alternative arguments are printed completely. No statement is justified only by a workbench pointer.

All16bibliography entries are verified at exact primary locators in SOURCES.tsv. Raynaud1978original acquisition failed and it supports no step directly; attribution is through opened original sources. No source bytes, scans or quotations are included. The public predecessor’s four open questions survive, with further crystalline questions.

29pages;0overfull boxes;0unresolved references; all final pages inspected, both full readings complete. Original arithmetic programs were rerun and their source read; an independent replacement program passes. Finite certificates do not certify all-degree geometry.

AI-produced by GPT-6 Astra (OpenAI), ChatGPT Pro mode; current checks30November2026. Historical Claude Opus5.5high/max events dated23November2026 apply to four original permanent statements only. No human verification. CC0 1.0. No publication or external repository write occurred.
''')
v=W/'workbench/work/WB-0003/v2';(v/'checks').mkdir(parents=True,exist_ok=True);(v/'programs').mkdir(exist_ok=True)
for name in [stem+'.tex',stem+'.pdf',stem+'_build_check.json','BUILD.md','VOL_III_B_CRYSTALS_06_deposit.md','VOL_III_B_CRYSTALS_06_references.bib']:shutil.copy2(P/name,v/name)
shutil.copy2(P/'VOL_III_B_CRYSTALS_06_SOURCES.tsv',v/'SOURCES.tsv')
rows=[]
for n,(l,k,b) in enumerate(envs,1):rows.append(dict(permanent_tag='',provisional_tag=f'VOL_III_B_CRYSTALS.weak_lefschetz.{n:03d}',paper_label=l,printed_number=nums[l][0],printed_page=nums[l][1],statement_tex=b,proof=M[l][1],ledger_ids=' ; '.join(M[l][0]),checks=' ; '.join(checks[l]),credit=M[l][2]))
write(v/'STATEMENTS.tsv',list(rows[0]),rows)
oldfields,old=read(Q/'WB0003_statements.txt');oldscope={'WB-0003.001':'prop-wl-polarization ; lem-wl-dimensions','WB-0003.002':'prop-wl-roots','WB-0003.003':'thm-wl-A ; cor-wl-picard','WB-0003.004':'prop-wl-polarization ; lem-wl-dimensions'}
for r in old:
 r['version']='v2';r['current_labels']=oldscope[r['tag']];r['historical_statement']=r['statement'];r['proof']=f'{stem}.tex; '+r['current_labels'];r['change']='Original statement retained; full present proof and expanded context.'
 if r['tag']=='WB-0003.002':r['statement']=r['statement'].replace('Let X be smooth projective connected','Let X be smooth projective connected of positive dimension');r['change']='Correct the v1register’s missing positive-dimension hypothesis, already present in publicv3; Spec k gives qpoints otherwise. Full theorem now covers every integer twist and j>=0.'
write(v/'PERMANENT_TAGS.tsv',oldfields+['current_labels','historical_statement','change'],old)
write(v/'CHECK_EVENTS.tsv',ef,[r for r in events if r['event_id'].startswith('C06-')]);hf,hist=read(W/'VOL_III_B_CRYSTALS_historical_checks.tsv');owned={e for ids,pr,cr in M.values() for e in ids};write(v/'HISTORICAL_CHECKS.tsv',hf,[r for r in hist if r['eid'] in owned])
whf,wh=read(Q/'WB0003_checks.txt');write(v/'PUBLIC_HISTORICAL_CHECKS.tsv',whf+['provenance','current_scope'],[dict(r,provenance='Opened publicWB-0003v1record; hash in acquisition receipts.',current_scope='Historical event only; not upgraded to current proof or different-model verification.') for r in wh])
copyfiles=[p for p,h in proofs.values()]+[p.relative_to(W).as_posix() for p in (W/'audits/root').glob('VOL_III_B_CRYSTALS_wl_*.json')]+[p.relative_to(W).as_posix() for p in (W/'audits/root').glob('VOL_III_B_CRYSTALS_weak_lefschetz*.md')]+['audits/root/VOL_III_B_CRYSTALS_weak_lefschetz_final_approval.json','audits/root/VOL_III_B_CRYSTALS_wl_stacks_placement_comparison.tsv','audits/descent/VOL_III_B_CRYSTALS_weak_lefschetz_check_events.tsv','audits/crystalline/VOL_III_B_CRYSTALS_public_00936_comparison.md','audits/crystalline/VOL_III_B_CRYSTALS_public_00936_dispositions.tsv']
for rel in dict.fromkeys(copyfiles):
 if (W/rel).exists():shutil.copy2(W/rel,v/'checks'/Path(rel).name)
shutil.copy2(W/'code/VOL_III_B_CRYSTALS_weak_lefschetz_arithmetic.py',v/'programs/VOL_III_B_CRYSTALS_weak_lefschetz_arithmetic.py')
(v/'checks/README.md').write_text('Read frozen reconstructions with their distinct post-freeze comparison and exposure records. The mainCexistence proof is independent; the fixed445construction and stronger first-lattice lemma are targeted after-exposure checks. No historical Claude event is generalized beyond its four original tags. Root approval fixes exact source/PDF/image hashes. External texts are not included.\n')
(v/'programs/README.md').write_text('The original consolidated arithmetic checker is included. It uses only the Python standard library and prints its JSON result to standard output. From this version directory run `python programs/VOL_III_B_CRYSTALS_weak_lefschetz_arithmetic.py`. The two earlier supplied programs were rerun unchanged; their exact source hashes and outputs are in checks. Unchanged attachment files are not recopied into the return. These finite certificates supplement complete symbolic proofs, not replace them.\n')
(v/'FILING.md').write_text('Prepared repositoryWB-0003v2and publicHexagon2611.00936v4update. These are distinct version sequences. Preserve permanent001–004; no new permanent tag invented. PERMANENT_TAGS.tsv keeps the original wording with a separately recorded002correction. No filing/publication performed. Manifest excludes itself.\n')
(v/'MANIFEST.sha256').write_text(''.join(sha(p)+'  '+p.relative_to(v).as_posix()+'\n' for p in sorted(v.rglob('*')) if p.is_file() and p.name!='MANIFEST.sha256'))
block('workbench/README.md','WB-0003/v2','`work/WB-0003/v2` contains the completed29page weak Lefschetz paper,24formal statements, four preserved permanent tags, full checks/source receipts and independent arithmetic. It prepares an update of public2611.00936v3; no publication has occurred.')
block('OPEN_DECISIONS.md','D013','''## D013 — preserve the surface predecessor and separate the two thresholds

Paper06 absorbs all mathematical assertions and four open questions of public2611.00936v3, keepingWB-0003.001–004and the public/repository version sequences distinct. The root-cover theorem is restored in every positive dimension, characteristic zero or positive with invertible root degree, every integer twist and cohomological degree. The earliest002register’s missing dimension hypothesis is corrected with the zero-dimensional counterexample; the original wording and historical events remain visible.

TheoremCis the intrinsic existence statement independently reconstructed before source exposure. Its specific445model and stronger integral first-lattice theorem remain fully proved supporting assertions with after-exposure checks. No exposed proof is relabelled blind. The degree-two tame-character alternative is included, without an unjustified lifted action or vanishing of the wrapped character-zero product. The regularity theorem is a known sufficient-ampleness consequence, credited to BMS/Berthelot and kept out of the lettered novelty claims. The complete-intersection/lifting corollary is credited to Cotner–Zavyalov.

The original two certificate programs were read and rerun unchanged; their hashes/results are returned, and an original consolidated checker is included. The instruction excluding unchanged attachments takes precedence over recopying those source files. External reference texts are excluded. No external publication or messages occur.
''')
block('DICTIONARY.md','weak-lefschetz-two-thresholds','''## weak-lefschetz-two-thresholds

Paper06distinguishes rational weak Lefschetz, integral injectivity and saturated image. Cote4§8.1deletes a large-degree qualification;§8.3admits full torsion/saturation and injectivity assertions. The first explicit product of a Tango–Raynaud surface with the projective line has integral injectivity in every degree, but a larger target torsion subgroup in degree one; saturation and full torsion identification begin exactly at degree two. A second iterated Tango threefold has a genuine restriction kernel in degrees one and two, and injectivity exactly from degree three. Its first crystalline lattice comes from the base curve. The relative de Rham differential, not coherent dimensions alone, is essential for saturation. Frobenius-conjugate coherent kernels, integral universal coefficients, Picard realization and rational weak Lefschetz detect the other failure.

These are examples over fields of positive characteristic; no assertion about a model over Z, a lambda-ring, a global motive or a correspondence is inferred. The separate unit-F/stable-part programme in the same cote remains separately routed. The public surface construction also refutes closed-immersion Picard restriction while leaving the geometric-point question unresolved.
''')
block('VOL_III_B_CRYSTALS_notation_sheet.md','Weak Lefschetz paper','''## Weak Lefschetz paper

| Earlier notation | Series notation | Meaning/convention |
|---|---|---|
| PublicS,Q,Y,L | S,L,X,A | Surface, generated polarization, simultaneous-root surface, very ample pullback |
| ProductXtimesP1 | Z,B | B=A external O(m), m=591times9^556+2 atp2 |
| IteratedX,A | U,H | Distinct second threefold; root degree445,843root sections |
| L2 | B inSection7 | First Tango surface polarization; explicitly scoped to that section |
| crystallineHj,torsion | C^j,T^j | H^j_cris overW(k), full p-primary torsion |
| q,u,b,t | same | h1O,h0Omega1,rankC1,dimC2[p] |
| P(V) | same | One-dimensional quotients; pi_*O(a)=Sym^aV for a>=0 |
| dual symmetric powers | (Sym^aV)^vee | Dual taken afterSym, crucial in characteristic2 |
| relative deRhamK | Kbullet | Kernel of ambient-to-divisor deRham map |
| relativecrystallineR | Cone(restriction)[−1] | Shift fixed; H3torsionfree gives saturation |
| oldlabels | labelmapJSON | All50labels mapped to seriesunique-wl-labels |

Degreesdarepositive unless explicitly stated otherwise. The general root theorem allows every integer twist. Finite geometric covers are tame; the Tango fibre maps themselves need not be smooth.
''')
qf,qs=read(W/'QUESTIONS.tsv')
for r in qs:
 if r['question_id']=='Q:crystalline-weak-lefschetz':r.update(state='settled negatively for unrestricted full integral critical-degree claims',gate='TheoremsA–Cgive full-hypothesis threefold counterexamples; exact fixed-embedding thresholds. Theorem8.1/Cor8.2retain sufficient positive ranges. No universal classification asserted.',paper=paper,printed_label='TheoremsA–C;8.1;Cor8.2')
newq=[('wl-odd-exact','Compute exact odd-characteristic negative coherent dimensions and intermediate product saturation degrees.','Uniform range d>=p^2−p known; intermediate groups and relative differential not determined.'),('wl-size','Minimize cover degree, irregularity and embedding dimension while preserving either exact threshold.','Current simultaneous-root embeddings are large; fewer sections need a new separation argument.'),('wl-equations','Give a specific finite field and branch-section basis for the examples.','Nonempty Bertini open proves existence over some finite field but no coefficients are specified.'),('wl-picard-points','Can a smooth surface have a smooth ample curve with noninjective Picard restriction on geometric points?','KweonQuestion7.7; current kernels are tangent/infinitesimal only.'),('wl-second-full-torsion','Determine the full crystalline torsion groups and exact saturated-image degrees of the second threefold.','Its injectivity threshold does not determine these groups or the cokernel.')]
for key,q,gate in newq:
 qid='Q:VOL_III_B_CRYSTALS:'+key;r=next((x for x in qs if x['question_id']==qid),None)
 if r is None:r={x:'' for x in qf};qs.append(r)
 r.update(question_id=qid,question=q,state='open; exact proved reduction recorded',gate=gate,source='Paper06Section9; first four preserve public00936v3questions',paper=paper,printed_label='Section9')
write(W/'QUESTIONS.tsv',qf,qs)
msg='''## 30 November2026 — Weak Lefschetz paper completed

Paper06is complete:29pages,24formal environments,3lettered main theorems,50unique labels. Whole proofs and exact primary inputs checked; separate same-model main reconstructions and their exposures preserved. Full expert/newcomer readings and every final page passed;0overfull and0unresolved references. The two exact integral thresholds, all-prime examples, public surface invariants/Picard consequence, general root theorem and both alternative proof mechanisms are included. All16references verified at exact scopes. Both supplied arithmetic certificates rerun; an independent replacement passes. Four permanentWB-0003tags retained and twelve dated public historical events preserved. Prepared publicv4/repositoryv2update, not published. Five precisely scoped open questions saved. The unit-Fportion of the archival problem remains distinct.
'''
block('LEDGER.md','Weak Lefschetz paper completed',msg);block('VOL_III_B_CRYSTALS_report.md','Weak Lefschetz paper completed',msg)
p=W/'VOL_III_B_CRYSTALS_series_deposit.md';s=p.read_text()
if '|06|' not in s:s=s.replace('\nAll author lines','|06|Counterexamples to integral weak Lefschetz in Grothendieck’s Cristaux, after Raynaud and Mukai|Complete manuscript; prepared update of2611.00936v3,not deposited|Integral crystalline cohomology and ample restriction|\n\nAll author lines');p.write_text(s)
p=W/'VOL_III_B_CRYSTALS_report.md';s=p.read_text().replace('Papers01–05 are complete.','Papers01–06 are complete.').replace('The first five manuscripts have closed','The first six manuscripts have closed');p.write_text(s)
print(json.dumps(dict(paper=paper,pages=29,environments=24,main_theorems=3,inventory=len(inv),check_events=len(events),crosswalk=len(cross),questions=len(qs),workbench=str(v)),indent=2))

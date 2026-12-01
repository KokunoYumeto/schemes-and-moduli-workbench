"""Integrate paper08 after hash-locked proof, source and every-page approval."""
from pathlib import Path
from datetime import datetime, timezone
import csv, hashlib, json, re, shutil
W=Path(__file__).resolve().parents[1]; R=W.parent
paper='08_ordinary_crystals'; P=W/'papers'/paper; stem='VOL_III_B_CRYSTALS_08_ordinary_crystals'
model='GPT-6 Astra (OpenAI), ChatGPT Pro mode, 30 November 2026, VOL_III_B_CRYSTALS/root'
prefix='C08-FINAL-'
def read(p):
    with p.open(newline='') as f:
        r=csv.DictReader(f,delimiter='\t'); return r.fieldnames,list(r)
def write(p,fields,rows):
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('w',newline='') as f:
        r=csv.DictWriter(f,fieldnames=fields,delimiter='\t');r.writeheader();r.writerows(rows)
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def join(a,b): return ' ; '.join(dict.fromkeys(x.strip() for x in (a+' ; '+b).split(' ; ') if x.strip()))
def block(name,key,body):
    p=W/name;s=p.read_text() if p.exists() else ''
    if key not in s:p.write_text(s+'\n'+body.strip()+'\n')
a=json.loads((W/'audits/root/VOL_III_B_CRYSTALS_ordinary_crystals_final_approval.json').read_text())
assert a['all_proof_gates']=='pass' and all(a[x] for x in ['all_pages_inspected','expert_reading','newcomer_reading'])
assert a['tex_sha256']==sha(P/(stem+'.tex')) and a['pdf_sha256']==sha(P/(stem+'.pdf'))
t=(P/(stem+'.tex')).read_text();aux=(P/(stem+'.aux')).read_text()
nums={m[0]:m[1:] for m in re.findall(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{([^}]+)\}',aux)}
envs=[]
for m in re.finditer(r'\\begin\{(maintheorem|theorem|lemma|proposition|corollary|definition|example)\}(.*?)\\end\{\1\}',t,re.S):
    l=re.search(r'\\label\{([^}]+)\}',m[2])[1];envs.append((l,m[1],m[0]))
assert len(envs)==15
D='E:POLISH_CRISTAUX:'; S='E:STACKS_EXT_01:'; L='E:STACKS_EXT_01_LIBRARY:'; A='E:RESEARCH_SA15:'
M={
'def-oc-ordinary-crystals-stratifications':([S+'definition-diagonal-neighbourhoods',S+'definition-stratification',S+'definition-infinitesimal-crystal'],'Section1','Standard ordinary definitions; Grothendieck1968§4.2. No novelty or theorem-count claim.'),
'thm-oc-coherent':([D+'thm:coherent',S+'theorem-coherent-comparison',A+'thm:DE-E2-coherent-Noetherian'],'Sections2–3, including two fullness proofs','Grothendieck cote6§1.8,scan7,manuscript5; after Jiang Theorem2.1/Remark2.4,Proposition6.2,Theorem6.3 and AppendixB. Ordinary coherent heart and exact relative scope proved here.'),
'thm-oc-flat':([D+'thm:flat',S+'theorem-flat-comparison',A+'prop:DE-E2-flat-Noetherian',A+'prop:DE-E2-flat-charzero'],'Section3','After Jiang; arbitrary-rank flat ordinary passage and all-test extension. Characteristic-zero field antecedent is a strict special case, not an identical duplicate.'),
'thm-oc-counterexample':([D+'thm:counterexample',S+'example-nonnoetherian-nonfaithfulness',A+'thm:DE-E2-counterexample'],'Section5, direct testwise proof and Frobenius proof','Explicit finite-free rank-p boundary example for every prime. Grothendieck already warns of nonfaithfulness in cote6scan6; no first-failure claim.'),
'thm-oc-noetherian-counterexample':([D+'cor:noetherian-counterexample',S+'example-noetherian-nonfaithfulness',A+'cor:DE-E2-Noetherian-counterexample'],'Section5, direct testwise proof and Frobenius proof','Regular-base example with noncoherent, nonflat coefficients; does not contradict Grothendieck\'s simultaneous Noetherian/coherent proviso.'),
'lem-oc-cech':([D+'lem:cech',S+'lemma-completed-cech',A+'lem:DE-E2-completed-Cech'],'Section2','Supporting exact completed Čech calculation; Noetherian completion facts Stacks00MA/00MB and finite nilpotent filtration.'),
'prop-oc-faithfulness':([D+'prop:faithfulness',S+'proposition-coherent-target-faithfulness',A+'prop:DE-E2-coherent-faithfulness'],'Section2','Only target coherence is needed. Completed graph separation is equivalent to the earlier localized Krull-intersection route.'),
'lem-oc-graph-tor':(['N:VOL_III_B_CRYSTALS:lem-oc-graph-tor'],'Section3.1','Supporting completed graph Tor calculation, found in the statement-only root reconstruction and subsequently targeted-checked; no independent main-theorem promotion.'),
'cor-oc-field':([D+'cor:field',S+'proposition-comparison-over-field',A+'cor:DE-E2-coherent-any-field',A+'prop:DE-E2-coherent'],'Section3','Local freeness is Tonini–Zhang Theorem6.8(3)(4), with Lemmas6.10/6.15; comparison follows fromB. Earlier characteristic-zero assertion is a special case.'),
'thm-oc-frobenius':([D+'thm:frobenius',S+'theorem-frobenius-divided',A+'prop:DE-E2-relative-Frobenius',A+'lem:DE-crystal-Fdiv',A+'prop:DE-E2-Fpure'],'Section4','Relative arbitrary-base Frobenius comparison; pure-module descent is Mesablishvili Theorem4/Stacks08XA. Perfect-field and F-pure antecedents are narrower consequences.'),
'cor-oc-node':([D+'cor:node',S+'example-relative-node',A+'cor:DE-E2-relative-node'],'Section4','Explicit monomial splitting over every Fp-algebra, a supporting illustration rather than a new node F-purity claim.'),
'ex-oc-one-division':([L+'example-cartier-without-stratification'],'Section4','Classical elementary O(p) illustration; direct connection and degree proof over perfect fields. Pic(P1) is Stacks0BXJ. No unopened Katz/Gieseker locator used.'),
'prop-oc-cusps':([D+'cor:cusps',S+'proposition-cuspidal-comparison',A+'prop:DE-E2-cusps'],'Section6','Ben-Zvi–Nevins Proposition2.11,Theorems3.11/4.3,Remark4.5 give the earlier ordinary cuspidal equivalence. Direct faithfully-flat reverse-Frobenius proof retained at exact coefficient scope.'),
'lem-oc-homeomorphism':([D+'lem:homeomorphism',S+'lemma-frobenius-divided-homeomorphism',A+'lem:DE-Fdiv-universal-homeomorphism'],'Section6','Known Frobenius factorization, Kollár Proposition6.6/Stacks0CNF; explicit shifted-system inverse supplies the form used here.'),
'lem-oc-flat-homeomorphism':([D+'lem:flat-homeomorphism',S+'lemma-stratifications-flat-homeomorphism'],'Section6','Ordinary stratification descent along a finite faithfully flat universal homeomorphism; supporting argument with quadruple-neighbourhood compatibility.')}
proof='audits/root/VOL_III_B_CRYSTALS_ordinary_crystals_independent_reconstruction.md'
comparison='audits/crystalline/VOL_III_B_CRYSTALS_ordinary_crystals_reconstruction_comparison.md'
post='audits/root/VOL_III_B_CRYSTALS_ordinary_crystals_postfreeze_comparison.md'
review='audits/root/VOL_III_B_CRYSTALS_ordinary_crystals_root_proof_review.md'
assert sha(W/proof)=='99e393423600b45fea3c2058583ae4e713d861cefe99718831f72c711224f82e'
assert sha(W/comparison)=='28d4f037cc1cfc2dc1d1d9749f79aeb58df99e1073882c38a3f410494e288c88'
ind={'thm-oc-coherent':'A','thm-oc-flat':'B','thm-oc-counterexample':'C','thm-oc-noetherian-counterexample':'D','thm-oc-frobenius':'E','prop-oc-cusps':'F','prop-oc-faithfulness':'G'}
inf,inv=read(W/'VOL_III_B_CRYSTALS_inventory.tsv');ix={r['item_id']:r for r in inv}
ef,events=read(W/'CHECK_EVENTS.tsv');events=[r for r in events if not r['event_id'].startswith(prefix)]
checks={l:[] for l in M}
def event(cid,eid,typ,scope,outcome,evidence):
    events.append(dict(event_id=cid,statement_id=eid,date='2026-11-30',who=model,type=typ,scope=scope,outcome=outcome,evidence=evidence));return cid
def attach(eid,l,cids,state,outcome):
    r=ix[eid];r.update(paper=paper,printed_label=nums[l][0]+' ['+l+']',state=state,your_check=join(r['your_check'],' ; '.join(cids)),check_outcome=outcome)
    r['notes']=join(r['notes'],'Paper08 complete at exact printed scope; historical events and weaker antecedents preserved, not upgraded to whole-row equality.');return r
for n,(l,k,stmt) in enumerate(envs,1):
    ids,pr,cr=M[l]
    for j,eid in enumerate(ids,1):
        if eid not in ix:
            assert eid.startswith('N:'),eid
            r={f:'' for f in inf};r.update(item_id=eid,source_run='VOL_III_B_CRYSTALS',source_file=f'papers/{paper}/{stem}.tex',kind=k,statement_short=cr,series='Cohomology and motives, II: crystals, the de Rham complex and descent',recorded_checks='New supporting result; no invented inherited E:id.');inv.append(r);ix[eid]=r
        cid=event(f'{prefix}{n:02}-{j:02}-T',eid,'used and rechecked in this run' if k=='definition' else 'targeted proof check','Whole current printed assertion and proof/dependencies, matched to exact antecedent. '+cr,'Pass at printed scope; definition/context is not promoted to a theorem.',review+' ; '+comparison+f' ; papers/{paper}/{stem}.tex');cids=[cid];checks[l].append(cid)
        if l in ind:
            letter=ind[l]
            out='Passed unchanged in the frozen reconstruction.' if letter in 'ABG' else 'Frozen reconstruction requires the separately recorded postfreeze diagonal-test repair in E; dependent C/D/F inherit this qualification. Direct printed C/D proofs were separately whole-checked and do not use E.'
            cid=event(f'{prefix}{n:02}-{j:02}-I',eid,'independent re-proof','Packet '+letter+' reconstructed before exposure to the inherited proof. Same model, proof-exposure independence only; subsequent targeted repair separately identified.',out,proof+' ; '+post+' ; '+comparison);cids.append(cid);checks[l].append(cid)
        r=attach(eid,l,cids,'printed-standard-definition' if k=='definition' else 'printed-checked','Complete current proof passed; frozen reconstruction and later correction have separately stated scopes.')
        r['credited_to']=join(r['credited_to'],cr)
        if eid in [A+'prop:DE-E2-flat-charzero',A+'prop:DE-E2-coherent',A+'lem:DE-crystal-Fdiv',A+'prop:DE-E2-Fpure']:
            r['merged_into']=join(r['merged_into'],ids[0]);r['notes']=join(r['notes'],'Strictly narrower antecedent covered by the printed general statement; not marked same_as.')
# Proof fragments remain identifiable without inventing additional formal theorems.
support={
'remark-restriction':('def-oc-ordinary-crystals-stratifications','Definition of restriction and finite diagonal cocycles.'),
'lemma-test-enlargement':('thm-oc-coherent','All-test extension by polynomial thickenings, common graph refinement and equalizers; also used byB.'),
'lemma-coherent-full-faithfulness':('thm-oc-coherent','Ordinary completed Čech proof; independent completed graph proof also printed.'),
'lemma-lift-stratification':('thm-oc-coherent','Coherent completed-nerve derived enhancement, including degeneracies and mapping-space coherence.'),
'remark-degree-zero':('thm-oc-coherent','Uniform D<=0 and H0 ordinary pullback; no discreteness claim for nonflat test values.'),
'definition-frobenius-divided':('thm-oc-frobenius','Systems on relative Frobenius twists defined in the statement.'),
'lemma-invisible-section':('thm-oc-counterexample','All-test functions, lift and level independence, gluing and nonzero square-zero witness; coefficient version inD.'),
'example-characteristic-two-witness':('thm-oc-counterexample','Worked p=2 example specifies square-zero base; regular-base interpretation is in the coefficient module.')}
for n,(tail,(l,scope)) in enumerate(support.items(),1):
    eid=S+tail;assert eid in ix
    cid=event(f'{prefix}SUP-{n:02}',eid,'used and rechecked in this run' if tail.startswith(('definition','remark')) else 'targeted proof check',scope,'Covered by the complete printed definition/proof at stated scope.',review+f' ; papers/{paper}/{stem}.tex')
    attach(eid,l,[cid],'merged-proof-or-definition-checked',scope);checks[l].append(cid);M[l][0].append(eid)
# Finite certificates supplement complete infinite arguments.
for n,(tail,scope) in enumerate([
('principal_parts','35 Laurent recurrence checks and5 nonzero witnesses for p=2,3,5,7,11.'),
('quotient_algebra','84 level agreements,252 lift changes,100 quotient maps,8 witnesses,3491 node monomial cases and5 cusp ideal checks.')],1):
    for l in ['thm-oc-counterexample','thm-oc-noetherian-counterexample']:
        eid=M[l][0][0];cid=event(f'{prefix}CERT-{n}-{ind[l]}',eid,'computation or formal certificate',scope,'Pass. Finite windows only; do not certify an infinite family or a truncated Noetherian ring as a full counterexample.',f'code/VOL_III_B_CRYSTALS_ordinary_crystal_{tail}.py ; audits/root/VOL_III_B_CRYSTALS_ordinary_crystal_{tail}_result.json');checks[l].append(cid)
# Complete the remaining57-row source-chapter dispositions, without pretending metadata is a proof.
_,sd=read(W/'audits/crystalline/VOL_III_B_CRYSTALS_stacks_dispositions.tsv')
assigned={eid for ids,_,_ in M.values() for eid in ids}
corrections={S+'erratum-07kq-counterexample':'Literal omitted-premise clause is refuted by constant Fp and maps0/id.',S+'erratum-07kq-completion-corrected':'Adding the homotopy premise gives the correct completion statement; continuous linear components complete termwise.',L+'counterexample-bhatt-de-jong-remark-3-9':'Literal all-algebraic-QCoh formulation in1110.5001v1Remark3.9 fails for Qp on SpecZp; source Lemma2.8/Remark2.9 uses p-adically complete modules with topologically quasi-nilpotent connection.'}
extra=[]
for n,row in enumerate(sd,1):
    eid=row['item_id']
    if eid in assigned:continue
    assert eid in ix,eid
    if eid in corrections:
        state='source-edition-correction-checked';scope=corrections[eid]+' Immediate hypothesis/category repair; assigned to reference editions and Stacks integration, no standalone research paper or upstream acceptance claimed.';typ='refuted, with refined statement' if eid!=S+'erratum-07kq-completion-corrected' else 'targeted proof check';evidence='audits/root/VOL_III_B_CRYSTALS_ordinary_crystals_ancillary_corrections.md ; audits/root/VOL_III_B_CRYSTALS_ordinary_crystals_ancillary_sources.json'
    elif ':section-' in eid:
        state='documentary-exposition-merged';scope='Source section metadata/exposition merged into paper08 by subject. It is not an additional mathematical theorem and acquires no proof-check credit.';typ='documentary classification';evidence=review+' ; audits/crystalline/VOL_III_B_CRYSTALS_stacks_dispositions.tsv'
    else:
        assert ':remark-' in eid,eid
        state='known-context-not-a-new-result';scope='Historical literature/context remark, not a new theorem. Paper08 uses only the exact opened primary inputs in its SOURCES table. Unused wider differential-operator, PD, cohomological or pro-category claims are not asserted proved here.';typ='carried as background without fault found';evidence=review+' ; audits/crystalline/VOL_III_B_CRYSTALS_stacks_dispositions.tsv'
    cid=event(f'{prefix}ANC-{n:02}',eid,typ,scope,scope,evidence)
    r=ix[eid];r.update(paper='Source editions / Stacks integration' if eid in corrections else paper,printed_label='' if eid in corrections else 'Context/exposition; no separate formal statement',state=state,your_check=join(r['your_check'],cid),check_outcome=scope);r['notes']=join(r['notes'],scope);extra.append(eid)
# Preserve and explicitly qualify the earlier PRE-F record rather than erase it.
for r in events:
    if r['event_id']=='C08-PRE-F':
        r['outcome']=join(r['outcome'],'Final qualification: frozen F uses E and therefore inherits E\'s recorded postfreeze diagonal repair; no unqualified independent F pass.')
for r in inv:
    current=[e['event_id'] for e in events if e['event_id'].startswith(prefix) and e['statement_id']==r['item_id']]
    if current:
        prior=' ; '.join(x.strip() for x in r['your_check'].split(' ; ') if x.strip() and not x.strip().startswith(prefix));r['your_check']=join(prior,' ; '.join(current))
write(W/'VOL_III_B_CRYSTALS_inventory.tsv',inf,inv);write(W/'CHECK_EVENTS.tsv',ef,events)
cf,cross=read(W/'CROSSWALK.tsv');cross=[r for r in cross if r['paper']!=paper]
relations={l:'none' for l in M}
relations.update({'lem-oc-cech':'none; uses 00MA,00MB','lem-oc-graph-tor':'none; uses 00MA,00MB,031D,091T,0H0L','thm-oc-frobenius':'none; uses pure descent 08XA, not identical to it','ex-oc-one-division':'none; uses 0BXJ','lem-oc-homeomorphism':'none; uses 0CNF','prop-oc-cusps':'none; uses 0CNF,00R4','lem-oc-flat-homeomorphism':'none; uses 023T'})
for l,k,b in envs:cross.append(dict(paper=paper,paper_label=l,ledger_ids=' ; '.join(M[l][0]),check=' ; '.join(checks[l]),stacks=relations[l],credit=M[l][2]))
write(W/'CROSSWALK.tsv',cf,cross)
qa=P/(stem+'_build_check.json');d=json.loads(qa.read_text());d.update(visual_inspection=a['visual_record'],expert_reading='Complete',newcomer_reading='Complete',source_sha256=a['tex_sha256'],pdf_sha256=a['pdf_sha256']);qa.write_text(json.dumps(d,indent=2)+'\n')
(P/'BUILD.md').write_text(f'''# Build

Standalone source: {stem}.tex. Engine: pdfLaTeX, standard TeX Live packages, no local external input.

```
pdflatex -interaction=nonstopmode -halt-on-error {stem}.tex
pdflatex -interaction=nonstopmode -halt-on-error {stem}.tex
```

From the complete deliverable root, the environment font fallback and three-pass build are implemented by:

```
python code/VOL_III_B_CRYSTALS_build.py papers/{paper}/{stem}.tex
```

The preparation program records the initial manuscript transformation; subsequent mathematically checked edits are in the final TeX. Do not rerun that preparation program to reproduce the final source. Build the delivered TeX directly.

Final20pages;15formal environments;4lettered main theorems;19unique labels;11verified bibliography entries;0overfull boxes and0undefined references. Every final page inspected, complete expert/newcomer readings passed. Exact source/PDF/page hashes and proof-exposure qualifications are in the approval and review records.
''')
manifest=json.loads((W/'audits/root/VOL_III_B_CRYSTALS_ordinary_crystals_primary_inputs.json').read_text())
keys=['Jiang','BenZviNevins','ToniniZhang','Kollar','StacksProject','StacksProject','StacksProject','StacksProject','Grothendieck1968','Mesablishvili','Yang','JeffriesEtAl','Hua','StacksProject','GrothendieckNotes','GrothendieckNotes','StacksProject']
assert len(keys)==len(manifest['sources'])==17
sources=[]
for key,r in zip(keys,manifest['sources']):
    p=R/r['path'];assert p.exists() and sha(p)==r['sha256'],p
    sources.append(dict(key=key,url=r['url'],source_file=r['path'],sha256=r['sha256'],bytes=r['bytes'],verification='Verified original at exact opened scope; no whole-work or formalization certification.',used=r['opened_scope']))
write(P/'VOL_III_B_CRYSTALS_08_SOURCES.tsv',list(sources[0]),sources)
bibs=re.findall(r'\\bibitem\[([^]]+)\]\{([^}]+)\}(.*?)(?=\\bibitem|\\end\{thebibliography\})',t,re.S);assert len(bibs)==11
titles={'BenZviNevins':'Cusps and D-modules','GrothendieckNotes':'Lettre Tate (mai66), Cristaux','Grothendieck1968':'Crystals and the de Rham cohomology of schemes','Hua':'Énoncés des notes de travail de Grothendieck démontrés en Lean4, et questions ouvertes, version3','JeffriesEtAl':'Dg models for derived differential operators','Jiang':'The derived ring of differential operators','Kollar':'Quotient spaces modulo algebraic groups','Mesablishvili':'Pure morphisms of commutative rings are effective descent morphisms for modules: a new proof','StacksProject':'The Stacks Project','ToniniZhang':'Algebraic and Nori fundamental gerbes','Yang':'On the derived ring of differential operators on a singularity'}
bib=[]
for label,key,entry in bibs:
    match=[x for x in sources if x['key']==key];assert match,key
    year=re.search(r'\((\d{4})',label);year=year[1] if year else 'n.d.'
    bib.append('@misc{OC_'+key+',\n  title={'+titles[key]+'},\n  year={'+year+'},\n  howpublished={'+entry.strip()+'},\n  note={Verified original at exact scope: '+' ; '.join(x['used'] for x in match)+'}\n}\n')
bib='\n'.join(bib);(P/'VOL_III_B_CRYSTALS_08_references.bib').write_text(bib)
bp=W/'VOL_III_B_CRYSTALS_references.bib';bs=re.sub(r'@misc\{OC_[\s\S]*?(?=\n@|\Z)','',bp.read_text()).rstrip();bp.write_text(bs+'\n\n'+bib)
abstract=re.search(r'\\begin\{abstract\}(.*?)\\end\{abstract\}',t,re.S)[1].strip()
(P/'VOL_III_B_CRYSTALS_08_deposit.md').write_text('''# Deposit sheet

**Title:** Grothendieck's comparison of infinitesimal crystals and stratifications, after Jiang.

**Status:** Complete standalone manuscript prepared for filing. No external publication or repository write performed. The supplied ordinary-crystal deposit has no assigned permanent number; central filing and permanent tags remain pending. No identifier has been invented. Author line empty.

**Subject:** ordinary infinitesimal crystals, stratifications and descent. **MSC2020 suggestions:**14F10,14F30,13B35. **Keywords:** coherent crystals; flat coefficients; Frobenius descent; nonfaithfulness; cuspidal quotient; ordinary tensor pullback.

## Abstract

'''+abstract+'''

## Opening requirements

| Requirement | Location |
|---|---|
| Named question and theorem title | Title and first abstract sentence: Grothendieck, after Jiang |
| Full principal statements | §1, TheoremsA–D, every base and coefficient hypothesis |
| Meaning and importance | §1 after the archival question and afterA–D; precise ordinary coefficient boundary |
| Exact credit | §1, Grothendieck cote6§1.8scans6–7, Jiang's exact comparison inputs; Tonini–Zhang and Ben-Zvi–Nevins in supporting statements |
| Published and recent context | §1, Grothendieck1968, Jiang, Tonini–Zhang, Ben-Zvi–Nevins, Yang, Jeffries–Mallory–Miller–Pujol–Quinlan-Gallego, Hua version3 |
| Scope | §1 and§7; ordinary versus derived/PD, Noetherian/coherent and arbitrary-rank flat categories |
| Proof overview | Headed subsection in§1 before the proofs |
| Method and reusable evidence | Closing note, exact workbench and records URLs, same-model/no-human scope and CC0 |

There are15formal environments,4main theorems,20pages and11verified bibliography entries. Complete ordinary Čech and completed graph fullness proofs are printed. Both counterexamples have direct all-test proofs and a short Frobenius-system interpretation. Every proof and relied-on primary input was checked at its stated scope. The statement-only A–G reconstruction is frozen; its E diagonal omission and the dependent C/D/F qualification are expressly recorded as postfreeze repair. C/D's direct printed proofs are separately checked and do not use E. The checks are by the same model, not independent models. Both finite computation programs passed, without claiming exhaustive verification of infinite compatibility. Every final page inspected and both whole readings passed; no overfull box or unresolved reference.

AI-produced by GPT-6 Astra (OpenAI), ChatGPT Pro mode,30November2026. No human verification. CC0 1.0. Historical checks remain individually attributed in the workbench records and are not upgraded. All external sources are cited and excluded from the delivered files. The source-edition slips in Stacks07KQ and Bhatt–de Jong1110.5001v1Remark3.9 are separately recorded for the reference integration; they are not added as principal results of this ordinary-crystal paper.
''')
v=W/'workbench/work/pending-ordinary-crystals/v1';(v/'checks').mkdir(parents=True,exist_ok=True);(v/'programs').mkdir(exist_ok=True)
for name in [stem+'.tex',stem+'.pdf',stem+'_build_check.json','BUILD.md','VOL_III_B_CRYSTALS_08_deposit.md','VOL_III_B_CRYSTALS_08_references.bib']:shutil.copy2(P/name,v/name)
shutil.copy2(P/'VOL_III_B_CRYSTALS_08_SOURCES.tsv',v/'SOURCES.tsv')
rows=[]
for n,(l,k,b) in enumerate(envs,1):rows.append(dict(permanent_tag='',provisional_tag=f'VOL_III_B_CRYSTALS.ordinary_crystals.{n:03d}',paper_label=l,printed_number=nums[l][0],printed_page=nums[l][1],statement_tex=b,proof=M[l][1],ledger_ids=' ; '.join(M[l][0]),checks=' ; '.join(checks[l]),credit=M[l][2]))
write(v/'STATEMENTS.tsv',list(rows[0]),rows)
owned={eid for ids,_,_ in M.values() for eid in ids}|set(extra)
write(v/'CHECK_EVENTS.tsv',ef,[r for r in events if r['statement_id'] in owned])
hf,hist=read(W/'VOL_III_B_CRYSTALS_historical_checks.tsv');write(v/'HISTORICAL_CHECKS.tsv',hf,[r for r in hist if r['eid'] in owned])
for folder in ['root','crystalline']:
    for f in (W/'audits'/folder).glob('VOL_III_B_CRYSTALS_ordinary_crystal*'):
        if f.is_file():shutil.copy2(f,v/'checks'/f.name)
for f in (W/'audits/crystalline').glob('VOL_III_B_CRYSTALS_stacks_*'):
    if f.is_file() and f.suffix in ['.md','.tsv','.json']:shutil.copy2(f,v/'checks'/f.name)
for tail in ['principal_parts','quotient_algebra']:
    shutil.copy2(W/f'code/VOL_III_B_CRYSTALS_ordinary_crystal_{tail}.py',v/f'programs/VOL_III_B_CRYSTALS_ordinary_crystal_{tail}.py')
(v/'checks/README.md').write_text('The frozen root reconstruction is unchanged. Read its exposure/source manifest together with the postfreeze comparison, which repairs E and qualifies dependent C/D/F. A/B/G passed unchanged; direct printed C/D proofs were independently whole-checked without E. The source auditor targeted the completed graph Tor argument separately. Final approval fixes exact source/PDF/page hashes. Historical events remain original in HISTORICAL_CHECKS.tsv; source-edition and documentary events are not new theorem checks. External originals are not included.\n')
(v/'programs/README.md').write_text('''# Exact finite reruns

Requires Python3; the quotient-algebra checker also requires SymPy. From this version directory:

```
python programs/VOL_III_B_CRYSTALS_ordinary_crystal_principal_parts.py --output checks/VOL_III_B_CRYSTALS_ordinary_crystal_principal_parts_result.json
python programs/VOL_III_B_CRYSTALS_ordinary_crystal_quotient_algebra.py --output checks/VOL_III_B_CRYSTALS_ordinary_crystal_quotient_algebra_result.json
```

Expected:35 recurrence checks/5 witnesses in the first;84 level agreements,252 lift changes,100 quotient maps,8 witnesses,3491 node cases/5 cusp cases in the second, all passing. The wrappers record provenance and accept explicit output paths; arithmetic derives from the attached original programs, whose SHA256 values are recorded in the wrappers. No unchanged attached program is included. These finite windows supplement the complete algebraic proofs; they do not establish an infinite all-test assertion by enumeration.
''')
(v/'FILING.md').write_text('Format1prepared version. Permanent tag and Hexagon number pending central filing. Fifteen formal statements have provisional local identifiers, printed proofs or standard definitions, and scoped check events. No external upload performed. Manifest excludes itself.\n')
(v/'MANIFEST.sha256').write_text(''.join(sha(f)+'  '+f.relative_to(v).as_posix()+'\n' for f in sorted(v.rglob('*')) if f.is_file() and f.name!='MANIFEST.sha256'))
qf,qs=read(W/'QUESTIONS.tsv');qi={r['question_id']:r for r in qs}
qspec={
'Q:grothendieck-cote6-qualified-comparison':('proved','TheoremA proves the simultaneous locally Noetherian, flat-lfp, coherent ordinary comparison. C/D refute dropping either qualification in the specified ways.','TheoremsA–D'),
'Q:comparison-arbitrary-coefficients':('general assertion refuted; exact classification open','C/D give full infinitely compatible failures; pure relative Frobenius and the stated cuspidal case give positive classes. A complete criterion remains open.','TheoremsC–D,4.1;Proposition6.1;§7'),
'Q:comparison-weaker-base-hypotheses':('open with explicit boundary failure','Non-Noetherian square-zero base defeats even rank-one crystal faithfulness. No theorem for all coherent or weakly proregular bases is claimed.','TheoremC;§7'),
'Q:comparison-methods-for-infinitesimal-geometry':('ordinary scoped comparison proved; broader survey question not closed','A/B and the two complete fullness arguments settle their exact ordinary categories; no universal comparison across all sites or coefficient theories.','§§2–4'),
'Q:frobenius-and-infinitesimal-descent':('proved at stated relative scope','Characteristic-p arbitrary base, X locally finitely presented: crystals equal F-divided systems. Purity gives stratification comparison; other differential-operator formulations remain separate.','Theorem4.1'),
'Q:connections-and-ordinary-stratifications':('one-step implication refuted; infinite comparison proved','O(p) on perfect-field P1 has a zero-p-curvature connection and no ordinary stratification. Infinite relative Frobenius descent is characterized by4.1; no general PD classification.','Example4.3;Theorem4.1'),
'Q:ordinary-and-divided-power-comparisons':('ordinary branch settled; PD branch separate','Paper08 proves only its ordinary categories. Ancillary source wording corrections do not prove a general PD or completed cohomology theorem.','§1;§7'),
'Q:differential-operators-and-stratifications':('known derived inputs cited; ordinary heart checked','Jiang exact comparison and newer dg context are separated. No unrestricted classical differential-operator equivalence asserted.','§§1,3'),
'Q:derived-and-pro-stratification-comparisons':('ordinary coherent/flat passage proved; general pro question open','Derived D<=0/H0 and flat-discreteness arguments prove A/B. Arbitrary pro-coefficient claims are not inferred.','TheoremsA–B;§3'),
'Q:cohomology-of-infinitesimal-sites':('separate cohomological gate pending','An equivalence of the stated module categories does not by itself settle the broader site/cohomological comparisons. Precise coefficient and nilpotent-invariance maps must be audited separately.','§1 scope'),
'Q:completed-descent-for-infinitesimal-tests':('proved at stated scope','Exact completed Čech complex for Noetherian flat finite-presentation graph tests and every module, using nilpotent filtration. No arbitrary completion theorem claimed.','Lemma2.1'),
'Q:comparison-of-infinitesimal-test-categories':('proved at stated scope','Finite-type to arbitrary classical tests, small and big, for A/B and relative Frobenius; no comparison of every topology or coefficient category.','§§3–4'),
'Q:invariance-under-universal-homeomorphisms':('proved for two specified categories/maps','F-divided modules: finite universal homeomorphism of reduced lft schemes over perfect field. Ordinary stratifications: finite faithfully flat universal homeomorphism of separated finite-type schemes over a field.','Lemmas6.2–6.3'),
'Q:faithfulness-of-ordinary-restriction':('precise positive and negative scope proved','Coherent target alone suffices under flat-lfp/Noetherian hypotheses; C/D exhibit the separate failures outside them.','Proposition2.2;TheoremsC–D'),
'Q:local-freeness-of-stratified-coefficients':('ordinary finite-type field branch known and verified','Tonini–Zhang6.8(3)(4) applies without smoothness or reducedness. Broader PD/connection and arbitrary-base categories are not closed.','Corollary3.2'),
'Q:dossier-cristaux-descentes-mp-sa15-22':('ordinary finite-type field branch known and verified; broader categories separate','Tonini–Zhang6.8(3)(4) covers singular schemes over every field. The dossier\'s connection/PD extrapolations remain separate.','Corollary3.2'),
'Q:dossier-cristaux-descentes-mp-sa15-85':('separate cohomological gate pending','Dossier source opened: cote7scans71–72 concerns a cohomological comparison and purported nilpotent invariance with an ambiguous X0 hypothesis. Paper08\'s cote6 ordinary categorical theorem does not close this question.','No closure by paper08')}
for qid,(state,gate,lab) in qspec.items():
    if qid in qi:qi[qid].update(state=state,gate=gate,paper=paper,printed_label=lab)
write(W/'QUESTIONS.tsv',qf,qs)
block('OPEN_DECISIONS.md','D015 — ordinary crystals','''## D015 — ordinary crystals, antecedents and source-edition corrections

Paper08 merges the current POLISH ordinary-crystal paper, its source-chapter results and fifteen exact SA15 antecedents. The strongest ordinary relative statements are printed; narrower characteristic-zero/perfect-field antecedents are marked as covered, not same_as. The old characteristic-zero derived proof is a narrower instance of the same enhancement mechanism, so the relative Jiang proof carries it. Both ordinary Čech and completed graph fullness arguments add mathematical information and are printed. The local Krull-intersection and completed-target faithfulness arguments are two versions of the same separation step. Both counterexamples retain a direct all-test proof and the short Frobenius-system explanation. No scope is strengthened merely by merging IDs.

The field local-freeness theorem belongs to Tonini–Zhang; the ordinary cusp equivalence has the precise Ben-Zvi–Nevins antecedent. Known power factorization is cited to Kollár/Stacks instead of reproving its long induction. The O(p) example is a classical supporting illustration, proved in the slightly broader perfect-field form actually used. No first-failure claim is made because Grothendieck already warns about nonfaithfulness.

The frozen independent proof's E step required a diagonal-test correction. The freeze remains unchanged; postfreeze repair is separate and its dependency qualification applies to frozen C/D/F. A/B/G passed unchanged. Direct printed C/D proofs were whole-checked without using E. All checks are same-model and none are human verification.

Stacks07KQ's omitted homotopy premise and Bhatt–de Jong1110.5001v1Remark3.9's overbroad algebraic coefficient wording are immediate source-edition corrections. Their exact counterexamples and repairs are checked in the ancillary record and assigned to the reference editions/Stacks integration. They are not standalone research papers and no Stacks unit is written here. No claim about later versions or upstream acceptance is made. Wider background remarks are classified as context and are not silently promoted to new proved theorems.

DossierMP-SA15-85 concerns cote7's cohomological restriction and nilpotent-invariance claim, not cote6's ordinary categorical statement. Its exact gate is preserved. All other cohomological, PD and general pro-category questions remain at their actual scope. The initial preparation script is provenance; final TeX with subsequent checked edits is the build source. No publication or repository write is authorized by the task's preparation request.
''')
block('DICTIONARY.md','ordinary-crystal-coefficient-boundary','''## ordinary-crystal-coefficient-boundary

Paper08 proves the ordinary infinitesimal crystal/stratification comparison predicted with the two qualifications in Grothendieck cote6§1.8,scan7: a locally Noetherian base and coherent coefficients, with a flat locally finitely presented scheme. The exact ordinary coherent heart is obtained from Jiang's derived comparison through completed descent and H0; it does not identify every nonflat crystal value with a discrete derived value. Flat coefficients of arbitrary rank admit a separate comparison. Completed graph Tor vanishing explains coherent fullness by a second route.

Infinite relative Frobenius descent describes all quasi-coherent crystals in characteristicp over arbitrary bases. Pure Frobenius is a sufficient condition for ordinary stratifications to determine them, but the nonpure cusp shows it is not necessary. The family x^p−tx with Laurent principal parts gives infinitely compatible maps invisible on X: one is an automorphism of the structure crystal over a non-Noetherian base; the other uses noncoherent coefficients over Fp[t]. These refine the coefficient/base boundary without claiming the first nonfaithfulness example. A single zero-p-curvature connection does not encode infinite stratification, as O(p) on P1 shows.

These are ordinary scheme-and-module statements. No lambda-ring, motivic realization, weight theorem, general PD comparison or cohomological nilpotent invariance is inferred. Known field local freeness and cuspidal equivalence retain their authors' credit. The separate source-edition corrections have immediate repairs and do not create extra principal results.
''')
block('VOL_III_B_CRYSTALS_notation_sheet.md','Ordinary crystals paper08','''## Ordinary crystals paper08

| Earlier notation | Paper08 notation | Convention |
|---|---|---|
| ordinary crystal/stratification | E, M | ordinary tensor pullback; every finite diagonal neighbourhood |
| B nilpotent test, I | B,I,C=B/I | Noetherian only where explicitly required |
| Dq,Jq,Pq | D^q,J_q,P^q | graph algebra, graph ideal and its adic completion |
| completed diagonal | Q_q | intrinsic completion; vertex projections are flat |
| derived crystal | K | cohomological D^{<=0}; H0 is the ordinary coefficient crystal |
| old principal-part I or E | V=R[t^-1]/R, N_T=O_T tensor_R V inD | C uses the square-zero ideal I=0⊕V; do not confuse the two bases |
| s_n,b_n | (p^n−1)/(p−1), [t^-s_n] | embedded as (0,[t^-s_n]) forC |
| X_n or X(n) | X^(n) | relative Frobenius twist along the nth base Frobenius |
| F-divided transition | F_(X^(n)/S)^* M_(n+1)=M_n | ordinary pullback, arbitrary quasi-coherent modules |

All paper08formal labels use the unique namespace-oc-. Supporting statements have numbered environments; principal statements areA–D. The Stacks pure-descent theorem is08XA;08WE is a section tag. Archival qualified comparison: cote6§1.8,scan7,manuscript5, definition beginning scan6.
''')
block('workbench/README.md','pending-ordinary-crystals/v1','`work/pending-ordinary-crystals/v1` contains the complete20page ordinary-crystal paper,15formal statements,11verified references, two coherent fullness proofs, direct and Frobenius counterexample proofs, scoped independent reconstruction/repair records and two finite arithmetic programs. Permanent identifier pending.')
block('VOL_III_B_CRYSTALS_series_deposit.md','08_ordinary_crystals','''## 08_ordinary_crystals — complete

Grothendieck's comparison of infinitesimal crystals and stratifications, after Jiang.20pages,15formal environments,4main theorems,11verified references. Complete source/PDF/deposit and workbench version pending-ordinary-crystals/v1. Reader placement: crystalline foundations, before ordinary infinitesimal/weak-formal cohomological refinements. New central filing number pending; no external publication performed.
''')
now=datetime.now(timezone.utc).isoformat()
block('LEDGER.md','Paper08 completed',f'''## {now} — Paper08 completed

Ordinary crystals passes all gates:20pages,15formal environments,4lettered main theorems,19labels,11verified bibliography entries supported by17original-source receipts,0overfull boxes and0undefined references. Whole expert/newcomer readings and every-page inspection complete. Two finite programs rerun. Fifteen SA15antecedents and57source-chapter dispositions integrated with exact scope; one supporting graph lemma has a new localN:id. Frozen reconstruction remains unchanged; E repair and dependent C/D/F qualification explicit. Both fullness routes and both counterexample descriptions printed. Exact TeX SHA256{a['tex_sha256']}; PDF SHA256{a['pdf_sha256']}. Workbench/deposit complete before next manuscript. No cohomological/PD gate closed by category-name similarity.
''')
block('VOL_III_B_CRYSTALS_report.md','Paper08 completed','''## Paper08 completed

The simultaneous Noetherian/coherent ordinary comparison is proved for flat locally finitely presented morphisms, including small/big sites and arbitrary classical tests. A separate theorem treats arbitrary-rank flat coefficients. Two finite-free examples show the exact failure when either base or coefficient qualification is dropped. Relative Frobenius gives arbitrary-coefficient positive cases, while the cuspidal example shows purity is sufficient but not necessary. The ordinary Čech and completed graph fullness proofs are both printed, as are direct all-test and Frobenius descriptions of the counterexamples. The classical one-division example is preserved. Tonini–Zhang and Ben-Zvi–Nevins retain the known-result credit.

The independent reconstruction required a genuine diagonal-test correction in E; its unchanged freeze and postfreeze repair are separate. The qualification propagates to its dependent C/D/F, while direct printed C/D proofs avoid E. All complete proofs and relied-on local primary inputs were read. Seventeen receipts support11bibliography entries; both finite programs passed at explicit finite scope. All20pages inspected, whole expert/newcomer readings passed,0overfull boxes and0undefined references. Fifteen SA15antecedents and57source-chapter rows are mapped or explicitly classified. Stacks07KQ and Bhatt–de Jongv1wording slips receive precise source-edition corrections, not spurious papers. Cote7cohomological/nilpotent-invariance question85and broader PD/pro-category questions remain separate. No quotations, external source copies, model-effort omissions or publication claims enter the manuscript.
''')
print(json.dumps({'paper':paper,'formal_environments':len(envs),'inventory_rows':len(inv),'paper_events':sum(r['event_id'].startswith(prefix) for r in events),'source_dispositions':len(sd),'owned_ids':len(owned),'sources':len(sources),'bibliography':len(bibs),'workbench':str(v.relative_to(W))}))

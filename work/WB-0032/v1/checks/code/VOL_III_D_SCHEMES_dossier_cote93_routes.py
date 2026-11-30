#!/usr/bin/env python3
"""Original whole-object routing for cote93; no proof or central-record mutations.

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
DEST=RECORDS/'cote93_work'
CACHE=BASE/'work/ledger_cache/VOL_III_D_SCHEMES_source_records.jsonl'
PREFIX='VOL_III_D_SCHEMES_dossier_cote93'
WHO='GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed by runtime; 29–30 November2026'
DATE='2026-11-30'

ROUTES=r'''
SA23-207|item|III.B|logarithmic-differential-bracket-condition-and-missing-initial-data|The complete item distinguishes the closed logarithmic differential for a commutative smooth group, or the relevant zero-bracket condition, from the general Maurer–Cartan equation. The surviving bracket obstructs unconditional closedness. Its broader review also retains an initial quotient diagram whose group, subgroup and dual definitions are missing before the retained extract; this is an identification limit, not a new open theorem.|Historical combined transcription221:24–27 and linked initial context1–8; no supplied220 endpoint resolves the missing assumptions. The retained first-round log is explicitly outside the current per-scan cote corpus. Prior reading and mathematical checks dated26November are preserved, not repeated or treated as current archive access.
SA23-212|item|III.B|primitive-endpoint-difference-versus-false-horizontal-vanishing|The whole item preserves the valid primitive endpoint formula and the separate false claim that horizontal endpoints make it vanish. The product affine-line family with dx, identity operator and endpoints0 and1 has zero de Rham class and closed-cycle periods but endpoint integral1. The preceding differentiation identity is unaffected by this extra invalid conclusion.|Historical scan227 combined lines147–161, with broader linked contexts108–115 and142–162. The canonical prior run explicitly checked smoothness, closure, holomorphy, horizontality and the displayed equation; this inventory preserves that historical counterexample without generating a new check.
SA23-215|item|III.B|intersecting-sections-obstruct-simultaneous-horizontality|The complete item records the tangent-space obstruction to choosing one connection making arbitrary intersecting sections horizontal: two sections can give distinct lifts of the same base tangent at their intersection. A possible local repair for disjoint germs is a separate restriction absent from the source. No universal simultaneous-horizontal reduction survives.|Historical scan229 line181 and linked context178–189, retained first-round transcript rather than a current per-scan witness. The product sections zero and the base coordinate are an old explicit obstruction; no current proof event or missing source hypothesis is supplied.
SA23-221|item|III.B|stratification-augmentation-kernel-and-conditional-operator-quotient|The entire item identifies constant coefficients with the kernel of restriction along the stratification section, not coordinate-constant matrices or all translation-invariant operators. Its quotient presentation depends on the stipulated augmented exact operator complex and order bounds. The preceding term mathematically involves two-forms, while the historical Omega-versus-Omega-squared uncertainty remains undecided.|Historical scans231–232 lines261–281, with linked formal Poincare context245–259 and quotient context251–271. The prior Grothendieck6.5 reading and characteristic-p obstruction are historical; they do not establish the exact unspecified finite-order shifts or provide new current per-scan text.
SA23-223|item|III.B|conditional-injection-by-restriction-to-closed-forms|The full item proves only the conditional injectivity question: under the displayed quotient, changing representatives by a multiple of the next differential vanishes on closed forms, and a representative vanishing there composes with the preceding differential to zero. It proves neither surjectivity nor the missing finite-order formal-exactness premise. Augmentation and the two-form typing remain part of that premise.|Historical scan232 lines268–276 with broader linked quotient context251–277. The canonical earlier two-line proof and source circled question retain their separate provenance. No unconditional operator theorem or whole-claim same link is inferred.
SA23-227|item|III.D|additive-torsor-homotopy-typing-in-derived-descent|The complete abstract item requires an additive difference of chain maps equal to the Hom-complex differential of an additive degree-minus-one homotopy. The original formulas mix multiplication and addition and apply maps outside their declared domains. The additive formulation is an explicitly attributed reconstruction supporting the III.B geometric de Rham application, not a silent transcription replacement.|Historical scans234–236 lines367–393 and430–439; linked bt023 context365–397. Published Grothendieck3.4 is the inherited exact comparator, not a publication freshly read by this worker. The mathematical correction does not decide archive handwriting.
SA23-228|item|III.D|torsor-resolution-degree-conventions-and-local-contractibility|The whole item keeps two incompatible degree assignments separate. Degrees minus one and zero resolve the coefficient unit in degree zero and agree with the later diagram; the earlier zero/one labels give the shifted object. Local splitting gives a contractible summand, so this particular augmentation remains a homotopy equivalence after tensoring with any complex without an extra flatness premise.|Historical scans235–236 lines414–428 and linked context414–432. The inherited published3.4 comparison supports the corrected degree convention; it is a reconstruction, not an ink correction or new proof check. III.B application remains explicit.
SA23-229|item|III.D|abelian-torsor-as-extension-without-global-section|The complete item constructs the extension of the constant integers by an abelian sheaf whose fibre over1 is the given torsor, using the explicitly stated quotient. A local choice of torsor point verifies exactness and gives local splitting; no global section or canonical global splitting is asserted. This general sheaf construction supports the later crystalline comparison.|Historical scan235 lines402–408 and linked context399–412. The canonical previous run read the same construction in published3.4; that access and proof provenance remain historical. No torsor is made trivial by the present routing.
SA23-230|item|III.D|derived-roof-from-specified-additive-homotopy-data|The full item forms a chain map and derived roof using the correctly graded torsor resolution and the additive hypotheses of227. Its left arrow is locally a homotopy equivalence, so this particular construction does not require K-flatness. Canonicity retains the specified homotopy data and does not mean independence under arbitrary replacement of those data.|Historical scans235–236 lines395–459, with bt025/026 contexts414–432 and399–444. Published Grothendieck3.4 supplies the inherited exact construction and geometric transitivity. The source degree and symbol conflicts remain recorded; no new proof or equality of composite items is asserted.
SA23-231|item|III.D|derived-morphism-dependence-on-additive-homotopies|The whole item is an earlier-run caution: changing the additive homotopy can change the derived class even when local chain maps are fixed. The nontrivial integer torsor on the circle with identity versus zero homotopy gives its H1 class versus zero under the stated shifts. This does not contradict geometric canonicity with the specified contraction and is not a theorem asserted in the manuscript.|Historical scans235–236 lines386–439 and broader linked contexts384–444. Keep old example, cohomological conventions and prior published3.4 comparison separate. The abstract counterexample has primary III.D derived-descent scope; the topological model is supporting evidence, not a new IV.B source programme.
SA23-232|item|III.D|unit-to-derived-hom-map-versus-false-universal-isomorphism|The complete item rejects the universal boxed isomorphism for arbitrary complexes. On a point, the degree-zero two-dimensional vector space has four-dimensional endomorphisms, while the coefficient unit has dimension one. The construction requires only a map from the unit; the preceding torsor-resolution quasi-isomorphism cannot be extended across the next arrow.|Historical scan236 lines442–459, exact linked issue445–450. The prior counterexample includes trivial torsor and identity-map data and is preserved without a fresh computation. Published3.4 is the inherited narrower map comparator, not a whole-statement duplicate of the false box.
SA23-233|item|III.D|ordinary-versus-derived-hom-and-de-rham-coefficient-ring|The complete item distinguishes the natural map from the ordinary Hom complex to derived Hom from an identification requiring suitable resolutions. The explicit roof avoids assuming that identification. In the de Rham application the differential is linear over pulled-back base functions, generally not over the full structure sheaf; the coefficient category must be stated.|Historical scan236 lines442–457 and linked context445–460. The resolution/coefficient choice is an editorial completion with an inherited published comparator. Preserve primary general derived-algebra scope and the III.B application without promoting a missing source equality.
SA23-234|item|III.B|square-zero-base-ideal-cartan-homotopy|The full item uses a smooth square-zero lift with the ideal pulled from the base. Contraction lands in ideal-multiple forms, kills them, and is additive; products of two ideal factors vanish. Cartan's identity then supplies the infinitesimal pullback homotopy without integer division. It gives no automatic higher crystalline compatibilities.|Historical scan234 lines339–373 and linked narrow context365–375. The earlier proof and published3.4 geometric comparison remain historical. The general square-zero algebra is explicit III.D support, while this item's comparison of de Rham complexes has primary III.B placement.
SA23-295|item|III.B|conditional-global-nilpotence-needs-arithmetic-gauss-manin-identification|The complete item is an earlier-run conditional application of Katz global nilpotence, requiring a suitable smooth proper arithmetic family, its global affine base and locally free Hodge/de Rham sheaves. It yields nilpotent rather than necessarily zero p-curvature. The analytic fragment identifies no such arithmetic model or particular family, and no p-curvature computation occurs.|Historical scans224–229 combined lines79–185 with wider linked context79–189. The prior exact Katz1970 Theorem10.0 printed209–210 reading is retained, not repeated. No intended historical identification or universal zero-p-curvature conclusion is inferred.
MP-SA23-238|problem|III.B|explicit-characteristic-question-and-formal-order-exactness-gate|The complete independent authorial problem is the circled characteristic-zero question beside augmented differential-operator factorization. The factorization and independence require the displayed formal Poincare/order-exactness premise; constant coefficients means the augmentation kernel. Ordinary characteristic-p Poincare failure does not exclude divided-power or crystalline replacements, and the exact all-target finite-order axiom remains unspecified.|Actual historical cue221 combined lines10–22 is distinguished from wider contexts221/231/232 and bt001/017. There is no current per-scan endpoint for this problem in the supplied cote corpus. The prior Grothendieck6.2–6.5 reading and one-coordinate obstruction are historical, not current proof events; no biographical reason for the circled doubt is invented.
MP-SA23-239|problem|III.B|authorial-picard-fuchs-criterion-and-hypercohomology-gates|The complete independent problem is the author's explicit search for a manageable sufficient Picard–Fuchs criterion and the proposed fibrewise converse. The source itself inserts the Stein restriction on its quotient of global forms; hypercohomology is the general object. The forward implication and converse require distinct comparison, fibre-detection and base-change hypotheses. The Stein warning is not itself a separate authorial repair question.|Actual cues are historical combined lines73–84 and175–179, wider claim contexts retained separately; there is no current per-scan endpoint. Preserve the newer citation correction: Katz–Oda section2 Theorem1 constructs the algebraic connection, section4 is an affine-base Leray sequence, while Grothendieck3.2 printed324 is the analytic horizontal comparison. The older erroneous citation remains history, not current evidence.
MP-SA23-240|problem|III.B|explicitly-admitted-period-pairing-differentiation|The whole independent problem is an expressly admitted proof step, not a conjecture. The period pairing intertwines Gauss–Manin differentiation with locally constant homology in the specified smooth proper complex comparison setting. The author says only that no proof will be given there; no stronger explanation for the omission is available.|Actual historical cue228 combined lines167–175, broader context164–176, with no current per-scan source. The latest retained comparator is Grothendieck3.2 printed324; the earlier attribution of this comparison to Katz–Oda section4 is explicitly corrected. Historical reopening claims are not current worker reads.
MP-SA23-241|problem|III.B|authorial-unfinished-moving-endpoint-correction|The full authorial question begins before the later displayed decomposition and asks for a formula without horizontal endpoints. The later completion requires the interior Lie derivative and endpoint contractions with vertical velocities; iteration introduces higher endpoint jets, not unrestricted vanishing. The intersecting-section obstruction remains relevant and is not bypassed by notation.|Historical cues229–230 combined lines187–206 are distinguished from the narrower190–206 context. No current per-scan endpoint exists in this corpus. The prior polynomial Leibniz certificate was rerun by the historical worker only; this routing neither re-executes it nor invents a reason the author stopped.
MP-SA23-242|problem|III.B|uncertain-relative-write-up-cue-and-unformulated-order-exactness|The whole problem is narrowly the marginal relative-version write-up instruction, itself inside uncertainty markup. The affirmative formal-exactness statements are not additional authorial questions. Their definition, all-target exactness and first-order shifts remain editorial prerequisites; principal-parts representation alone cannot prove them, and right-composition additionally needs the appropriate split/projective exactness for contravariant Hom.|Historical cue231 combined lines224–243, contexts229–244; no current per-scan source. Inherited EGA IV4 section16.8 and Crystals section6 supply neighboring frameworks, while Artin–Riesz permits order shifts and does not uniquely reconstruct this premise. Medium origin confidence and the uncertain wording are retained.
MP-SA23-243|problem|III.B|explicit-closed-form-injection-question-with-quotient-premise|The full authorial question is the explicit injectivity mark on the augmentation-zero operator map to additive maps on closed forms. The two-line conditional argument uses the quotient presentation and d1d0=0, proving injection only. Surjectivity and the missing finite-order formal-exactness premise remain separate; no independent open research development follows from the conditional question.|Historical232 combined lines269–277 is the exact retained cue, with no current per-scan endpoint. The source's Omega versus Omega-squared uncertainty is preserved. Inherited Grothendieck/EGA references and earlier proof claims are historical, not a new proof event.
SA23-206|item|III.B|conditional-formal-factorization-and-missing-preceding-quotient|The entire item joins the circled characteristic question, the stratification-augmented factorization and the ordinary characteristic-p closed nonexact form. The formal Poincare and exact finite-order premises are necessary; this does not rule out all divided-power or crystalline replacements. Its broader review also retains the undefined initial group/subgroup/dual diagram before the surviving extract.|Historical221 and231 combined lines10–22 and245–262 with wider linked contexts1–8 and245–276. The prior independent recheck and published6.2–6.5 readings remain dated history. No supplied220 endpoint or absent all-target exactness axiom is manufactured.
SA23-208|item|III.B|local-holomorphic-path-integrals-with-period-ambiguity|The complete local claim assumes a smooth holomorphic map of smooth analytic spaces, a relatively closed holomorphic one-form, endpoint sections in one fibre component and a coherent local path family. Finite primitive-chart subdivision gives local holomorphy; changing the path adds a period. No global path independence or properness theorem is needed for that local statement.|Historical222 combined lines31–48 and broader context30–54. Preserve the source primitive argument, same-component condition and earlier verification separately; no current scan or new analytic proof is claimed.
SA23-209|item|III.B|period-annihilation-endpoint-additivity-and-qualified-converse|The whole item derives path independence and endpoint additivity from annihilation of all locally transported closed-cycle periods. It does not imply the endpoint function is identically zero. The later de Rham converse needs the right fibre-detection and comparison/base-change hypotheses. The absent93/036 Schwarzian operator is expressly not identified with this construction.|Historical223–224 and228–229 combined lines56–85 and167–185. Retain the latest correction from Katz–Oda section4 to Grothendieck3.2 for analytic comparison, while preserving old citation history. The related note occurrence is not a second independent theorem or an exact cross-folder match.
SA23-210|item|III.B|source-stein-warning-and-modern-hypercohomology-reconstruction|The entire item preserves the author's explicit Stein qualification for the naive quotient of global closed forms. Replacing it by relative de Rham hypercohomology is a modern reconstruction, not a changed transcription. Fibrewise comparison alone cannot erase the warning or prove an unrestricted converse without detection and base-change hypotheses.|Historical224 and229 combined lines79–85 and179, with wider contexts76–106 and178–189. The latest canonical citation correction distinguishes Katz–Oda section2 algebraic connection and section4 Leray sequence from Grothendieck3.2 analytic comparison; earlier published-source reopening remains historical.
SA23-211|item|III.B|cohomological-lift-independence-versus-complex-canonicity|The whole item spans the lifted-operator argument, the Stein/hypercohomology restriction, differentiation of path integrals and the primitive endpoint formula. Cartan homotopy makes induced cohomology classes independent of local lifts; it does not make the complex-level lift canonical or provide a global nonaffine lift. Compatible horizontal endpoints and paths give the differentiation formula, whose primitive endpoint difference can be nonzero.|Historical224–227 combined lines87–151 and linked contexts76–162. Inherited Grothendieck3.3 printed325–326 gives the nonaffine obstruction; Katz–Oda section3 is the explicit algebraic construction, not section4 analytic comparison. No whole-container correctness is inferred from its shorter labeled statement.
SA23-213|item|III.B|admitted-gauss-manin-period-comparison-with-analytic-hypotheses|The complete item records an explicitly admitted formula relating the derivative of a period of a flat transported cycle to the Gauss–Manin derivative of its class. Analytic comparison and local topological transport are separate from construction of the algebraic connection. Preceding local calculations do not turn the admitted assertion into a source proof.|Historical228 combined lines167–175 and context164–176. The latest inherited exact reference is Grothendieck3.2 printed324 in the proper smooth complex setting; Katz–Oda section4 is a Leray sequence. No conjectural wording, current source reading or new theorem is added.
SA23-214|item|III.B|fibrewise-period-detection-requires-comparison-and-base-change|The complete item qualifies the one-sentence fibre de Rham converse: zero transported periods detect the represented relative class only with the requisite comparison, base change and fibre detection. A fibre calculation does not prove vanishing in the naive sheaf from224. The forward period implication is separately retained.|Historical229 combined line179, broader linked79–85,108–127 and178–189. Preserve the corrected analytic reference to Grothendieck3.2 rather than repeating the older Katz–Oda section4 error. This is a scoped reconstruction with historical verification, not a universal newly proved criterion.
SA23-216|item|III.B|unfinished-general-endpoint-formula-and-iterated-jets|The entire item preserves the author's unfinished endpoint terms and the earlier-run first-order Leibniz completion. Higher differential operators require iteration and further endpoint jets; the first-order formula is not the manuscript's completed general formula and gives no unconditional vanishing. A linked test note concerns the same task, not a separate authorial problem.|Historical229–230 combined lines187–206, with linked190–206 context. The canonical prior polynomial certificate is historical and is not executed here. Source beginnings and the explicit final request to calculate remain intact.
SA23-218|item|III.B|withdrawn-relative-to-absolute-closedness-inference|The complete item concerns an explicitly deleted attempted assertion. A relatively closed form need not pull back through the connection-dependent endpoint construction to an absolutely closed base form; the retained s-dx example gives s-dt with nonzero derivative. This is an earlier counterexample to a withdrawn inference, not a surviving theorem by the author.|Historical230 combined lines208–220; the whole attempted block is cancelled in the retained Pro transcription. Preserve both the cancellation and the distinct relative/absolute differential categories without current proof or handwriting claims.
SA23-220|item|III.B|unidentified-formal-exactness-with-finite-order-shifts|The whole item retains both left- and right-composition sequences and their order bounds. Exactness of the underlying sheaves and representability by principal parts do not prove all-target exactness; right-composition requires the appropriate split/projective formal hypothesis. The displayed increments implicitly require first-order maps, while the term formally exact has no supplied definition.|Historical231 combined lines229–259; prior Artin–Riesz and Grothendieck6.5 comparisons permit different order shifts and do not uniquely reconstruct this all-P premise. The characteristic-zero Poincare theorem and characteristic-p obstruction remain narrower separate facts. No missing axiom is manufactured.
SA23-224|item|III.D|principal-parts-quotients-represent-augmentation-zero-operators|The complete item uses the stated left-module convention to represent order-bounded operators by principal parts, then quotients by the specified stratification image or its image after passage to E/N. Quotient factorization gives the universal property, and compatible truncations give a surjective inverse system. Neither statement classifies arbitrary stratifications.|Historical232–233 combined lines279–312, linked bt020 context279–309. The exact principal-parts algebra has primary III.D scope; the surrounding III.B stratification application remains explicit. Historical source and proof flags are not promoted to a new representation theorem check.
SA23-225|item|III.B|infinite-jet-data-still-need-stratification-cocycles|The full item expressly warns that surjectivity of the augmentation composite and an infinite-jet map do not suffice for a stratification. Compatible diagonal cocycles and integrability remain additional conditions, so the displayed data form an unfinished classification programme rather than a converse theorem. The characteristic-zero connection equivalence cannot remove those conditions.|Historical233 combined lines308–313 and broader context301–313. The prior reading of the Appendix printed356–357 is retained as historical exact comparison. No current source image or universal essential-image classification is claimed.
SA23-226|item|III.D|square-zero-smooth-lift-isomorphism-torsor-and-weakening-limits|The complete item gives local isomorphisms of two smooth lifts with fixed special-fibre identifications as a torsor under ideal-valued relative derivations. The additive group law uses the square-zero base ideal. Mere local isomorphism ensures a nonempty torsor, but replacing all smoothness assumptions in coefficient formulas additionally needs flatness and local freeness; the marginal weakening does not supply these.|Historical234 combined lines320–344, linked bt022 context316–375 and marginal bt088 at325. The old Grothendieck3.4 printed326–329 and page-image reading are historical exact counterparts. General scheme-deformation scope is III.D, with the later de Rham comparison retained as III.B application.
SA23-235|item|III.B|first-order-derived-comparison-not-unrestricted-integral-crystal-invariance|The entire item combines the local torsor and contraction construction into a canonical transitive first-order derived comparison of the specified smooth liftings. A full crystal needs compatible higher-thickening and base-change data. The source's three sheets and linked repeated method note do not prove the entire crystalline programme or equivalence of every integral crystal category.|Historical234–236 combined lines316–460. Inherited Grothendieck3.4 provides the comparison, transitivity and Rf-star application; section3.5 printed330 warns against arbitrary ordinary higher stratification in positive characteristic. Preserve the III.D supporting torsor/derived clauses and all higher-order gates without new proof promotion.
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
    baseline=json.loads((RECORDS/'VOL_III_D_SCHEMES_dossier_cote161_6_summary_refresh.json').read_text())['authored_route_files']
    assert len(baseline)==39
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
    """Cote93 residual item and problem objects, against the fixed39-table baseline.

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
        if '93' in cotes:selected[cid]=kinds[0]
    assert dict(collections.Counter(selected.values()))=={'item':28,'problem':6}
    assert len(selected)==34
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

def build_cote93_routes(docs,dest=DEST,who=WHO,date=DATE):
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
    baseline=json.loads((RECORDS/'VOL_III_D_SCHEMES_dossier_cote161_6_summary_refresh.json').read_text())['authored_route_files']
    assert len(baseline)==39 and len(already_routed())==4504
    for r in baseline:assert sha_file(BASE/'deliverables'/r['path'])==r['sha256']
    assert not already_routed().intersection(out)
    receipt={'saved_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
             'status':'Own cohort audit; excluded from cumulative overlay until publish',
             'cohort_total':34,'authored_and_physically_verified':len(out),
             'authored_categories':status['read_counts'],'primary_volumes':status['volumes'],
             'unhandled_ids':status['unread_records'],'prior_complete_records':4504,
             'prior_complete_tables':39,'prior_table_hashes_unchanged':True,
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
    assert status['complete'] and status['total_read_records']==len(out)==34
    assert set(out)==set(evidence)==set(targets(docs))
    assert verification['authored_routes_source_verified']==len(out)
    for cid,row in out.items():
        assert evidence[cid]['eid']==row['eid']==docs[cid]['eid']
        assert evidence[cid]['canonical_object_sha256']==row['canonical_object_sha256']==sha_obj(docs[cid]['dossier_record'])
    baseline=json.loads((RECORDS/'VOL_III_D_SCHEMES_dossier_cote161_6_summary_refresh.json').read_text())['authored_route_files']
    assert len(baseline)==39 and len(already_routed())==4504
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
    assert len(inputs)==40 and len(all_routes)==4538 and set(out)<=set(all_routes)
    counts=dict(collections.Counter(r['category'] for r in all_routes.values()))
    volumes=dict(collections.Counter(r['volume'] for r in all_routes.values()))
    assert counts=={'claim':2026,'item':1814,'problem':698}
    summary=json.loads(summary_path.read_text())
    assert summary['substantively_reviewed_records']==4538
    assert summary['substantively_routed_claims']==counts['claim']
    assert summary['substantively_compared_items']==counts['item']
    assert summary['substantively_compared_problems']==counts['problem']
    assert summary['reviewed_record_volumes']==volumes
    assert summary['mathematical_same_relations_created']==summary['proof_checks_created']==summary['historical_checks_promoted']==0
    remaining={kind:sum(kind+'s.json' in r['entry']['statement_at'] for cid,r in docs.items() if cid not in all_routes) for kind in ('claim','item','problem')}
    assert remaining=={'claim':0,'item':30,'problem':7}
    refreshed={'updated_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
               'summary_before_sha256':before_summary,'summary_after_sha256':sha_file(summary_path),
               'authored_route_files':inputs,'distinct_authored_records':len(all_routes),
               'categories':counts,'volumes':volumes,'new_family_records':len(out),
               'new_family_overlap_with_other_tables':0,'all_route_cache_object_hashes_match':True,
               'umbrella_two_run_idempotence':True,'all_prior_39_tables_byte_unchanged':True,
               'remaining_mathematical_objects':remaining,'separate_bibliographic_apparatus':908,
               'central_inventory_edited':False,'check_events_edited':False,
               'historical_checks_promoted':0,'new_mathematical_same_relations':0,
               'reviewer':WHO,
               'scope':'Recount and deterministic rebuild of individually authored full-object judgments; no central application or additional mathematical credit.'}
    (RECORDS/(PREFIX+'_summary_refresh.json')).write_text(json.dumps(refreshed,indent=2,ensure_ascii=False)+'\n')
    handoff="# Cote 93: complete residual item and problem routing handoff\n\n## Exact cohort and evidence limits\n\nThis cohort contains **34 previously uncaptured canonical objects: 28 items and 6 problems**, selected against the sealed **39-table, 4,504-identity** boundary. The exact items are **SA23-206–216, SA23-218, SA23-220–221, SA23-223–235 and SA23-295**. The independent problems are **MP-SA23-238–243**. Already routed bt claims and previously captured shared items remain separate identities; their earlier reading does not substitute for these complete item and problem readings.\n\nEvery object was read in full, including source quotations, reconstructed statements, wider round-two review scopes, corrected references, old verification claims, authorial-origin audits and retained-witness limitations. Primary homes are **III.B 25 and III.D 9**. The crystalline, de Rham, period and stratification programme belongs to III.B. General principal-parts algebra, square-zero scheme-lifting torsors and abstract torsor/derived-morphism constructions remain III.D, with their III.B applications explicitly linked. No broad container loses an algebraic clause because of its primary placement.\n\nAll **34 physical canonical blocks** were verified in incremental rounds of **15, 8 and 11**, ending **2026-11-30 05:22:51 UTC**. The carrier is `RESULTS_LEDGER_20261128/results/OTHER_other_sources_notes_papers_outside_results.tex`, **123,860,097 bytes**, SHA256 **bf8eea38870b9e758f1eb264e77607cf8a951f283067f1c7873cdb78646e0b8b**. MANIFEST SHA256 is **94bb2e411b47b1ee9a7ca4abcd7e305844a9e9aedd350ce23a9dc87160785dd6**. Per-object evidence gives EID, hash and exact ledger line interval.\n\nThis cohort's archival scope is especially important. The objects refer to historical first-round combined transcription and retained read-log witnesses for cote 93, not to current per-scan TeX leaves in the supplied cote corpus. Their current per-scan fields are empty where the source explicitly says so. A cited line of the historical combined file is not relabeled as a newly available current archive leaf. The extract begins at scan 221; no supplied scan 220 endpoint resolves its missing definitions. The exact physical canonical ledger is attached and verified, but this worker has not thereby reopened every original image, published proof or old executable certificate cited inside it.\n\nStatements in round-two fields about fresh reopening or independent rechecking are dated **26 November 2026** and belong to the previous run. They remain historical rather than being recertified by this inventory. This cohort creates **zero proof events, zero mathematical same relations and zero promotions of historical checks**. Raw source extracts remain outside deliverables.\n\n## Formal differential operators and the precise authorial questions\n\nItems 206, 220, 221 and 223 and problems 238, 242 and 243 distinguish an actual circled characteristic question, an uncertain marginal instruction to write a relative version, and an explicit injectivity question. Affirmative formal-exactness assertions are not converted into additional authorial questions merely because their definition is missing. The relative write-up cue itself is inside uncertainty markup and retains medium origin confidence.\n\nThe operator factorization through closed one-forms depends on the stated formal Poincare and order-controlled exactness premises. Constant coefficients means the augmentation kernel induced by the stratification section, not coordinate-constant matrices or all translation-invariant operators. The characteristic-p form x^(p−1)dx is an obstruction to ordinary formal de Rham integration. It does not refute every divided-power or crystalline replacement. The inherited Grothendieck section 6.2–6.5 comparison supplies the characteristic-zero formalization context, not an unspecified universal all-target finite-order theorem.\n\nBoth composition sequences have order bounds. The displayed increments implicitly use first-order arrows; ordinary exactness of sheaves and principal-parts representability do not establish exactness for every target. The contravariant Hom assertion needs suitable split or projective formal exactness. Artin–Riesz constructions can shift order and do not uniquely identify the compressed premise here. No missing all-P axiom is invented.\n\nUnder the quotient presentation, restriction to closed forms is well-defined because differences factor through the next differential. If the restriction is zero, composition with the preceding differential is zero. This resolves the conditional injection question, not surjectivity or the missing presentation premise. The preceding term mathematically involves two-forms, but the historical Omega versus Omega-squared reading remains unresolved. Item 224 separately retains the III.D universal-property statement: principal-parts quotients represent operators annihilating specified images, and compatible truncations give a surjective inverse system. This does not classify all stratifications.\n\nItem 225 preserves the source's explicit integrability warning. Surjective augmentation and an arbitrary map to infinite jets are insufficient without compatible diagonal cocycles. The later smooth characteristic-zero connection equivalence cannot erase those hypotheses. Item 207 also retains the earlier initial quotient diagram as an identification limit: its group, subgroup and coefficient dual are not defined in the surviving preceding material.\n\n## Local path integrals, cohomology and the corrected reference trail\n\nItems 208–214 and problems 239–240 distinguish several implications often compressed in the historical discussion. Local holomorphy of an integral uses a smooth holomorphic map, a relatively closed holomorphic one-form, local endpoint sections in the same fibre component and a coherent local path family. A finite subdivision of a compact reference path suffices for the local primitive argument; global properness is not required for that local fact. Changing the path adds a period.\n\nAnnihilation of every transported closed-cycle period removes path ambiguity and gives endpoint additivity. It does not make the endpoint function zero. The proposed Picard–Fuchs criterion has an authorial sufficient-condition cue, and its converse invokes fibre de Rham. The source itself inserts the Stein qualification on its quotient of global closed forms. Hypercohomology is the correct general replacement, but this is a modern reconstruction rather than a changed transcription. Fibre comparison, base change and detection remain separate hypotheses for a converse.\n\nThe latest canonical review corrects an older reference mistake. **Katz–Oda section 2, Theorem 1** constructs the algebraic connection; its section 3 is the explicit algebraic construction, and **section 4 is an affine-base Leray spectral sequence**. It is not the analytic horizontal-section comparison. The retained exact analytic comparator is **Grothendieck section 3.2, printed page 324**, in its proper smooth complex setting. Both the correction and the older citation history are retained, with no claim that this worker newly opened those publications.\n\nCartan homotopy makes the induced cohomological action independent of a local lift, not the lift on the complex itself. A global lift can face the nonaffine obstruction discussed in the inherited Grothendieck section 3.3 comparison. Different representatives and a primitive relation must remain distinct from equality in cohomology. Equation 15 is expressly admitted without proof by the source. It is neither a conjecture nor a proof completed merely by the preceding local calculations.\n\nThe period construction is not identified with the absent cote 93/036 Schwarzian operator. A repeated note about the same construction does not supply the missing cross-folder endpoint or create another independent theorem.\n\n## Endpoint corrections and withdrawn assertions\n\nItems 212, 215, 216 and 218 and problem 241 preserve three different obstructions. First, the primitive endpoint formula yields the difference of primitive values. In the product affine-line family, dx, the identity operator and horizontal endpoints zero and one give zero closed periods and zero de Rham class but endpoint integral one. This refutes the extra vanishing claim, while leaving the preceding differentiation identity valid.\n\nSecond, two sections meeting with different tangent lifts of the same base tangent cannot both be horizontal for one connection. A possible local repair for disjoint germs is an additional restriction absent from the source. The universal simultaneous-horizontal reduction cannot be used to remove endpoint terms.\n\nThird, the nonhorizontal formula contains the interior Lie derivative and contractions with endpoint velocities; higher operators require iteration and further endpoint jets. The earlier-run first-order calculation is not the manuscript's completed general formula. Its historical polynomial certificate is preserved without re-execution. The genuine authorial request begins at combined line 187, before the later displayed calculation; the exact occurrence is not narrowed to a context that omits the request.\n\nThe relative-to-absolute closedness inference is in an explicitly cancelled block. The retained example s dx pulling back to s dt has nonzero absolute differential. That is a counterexample to a withdrawn inference, not a surviving theorem by the author. No reason for the cancellation or for stopping an unfinished computation is invented.\n\n## III.D torsors and derived algebra, with III.B geometric applications\n\nItems 226–233 preserve the full abstract construction and its limits. Local isomorphisms of two smooth lifts over a square-zero base thickening, reducing to fixed identifications, form a torsor under ideal-valued derivations. The additive law uses the square-zero ideal. Mere local isomorphism can ensure local nonemptiness, but replacing every smoothness hypothesis in the coefficient formulas additionally needs flatness and local freeness. The marginal weakening does not provide those conditions automatically.\n\nThe abstract homotopy data require an additive difference of chain maps equal to a Hom-complex differential of a degree-minus-one additive map. The source's mixed multiplicative/additive formulas and map domains are not silently replaced by a typed reconstruction. The inherited exact published counterpart is Grothendieck section 3.4; that comparison does not decide the archive handwriting.\n\nAn abelian-sheaf torsor gives an extension of the constant integers by that sheaf with the torsor as the fibre over one. Local sections give local splittings, not a global section. Its resolving complex belongs in degrees minus one and zero; the earlier zero/one labels produce a shifted object. Both source conventions remain documented. The local splitting makes the augmentation locally homotopy equivalent to the coefficient unit plus a contractible summand, so this particular roof needs no extra K-flatness assumption after tensoring with an arbitrary complex.\n\nThe derived morphism is canonical with the specified additive homotopies. Changing those data can change the class: the inherited nontrivial integer torsor on the circle gives its H1 class with the identity homotopy and zero with the zero homotopy. This earlier-run caution is not an assertion that the author claimed arbitrary independence, and it does not contradict geometric canonicity with the prescribed contraction.\n\nThe boxed universal isomorphism from the coefficient unit to derived Hom is too strong. The endomorphisms of a two-dimensional degree-zero vector space already have dimension four. The construction requires only a map from the unit; the preceding torsor-resolution quasi-isomorphism must not be extended across the next arrow. Ordinary Hom maps into derived Hom but does not automatically compute it without suitable resolutions. In the de Rham application the differential is linear over inverse-image base functions, generally not over the full structure sheaf.\n\nItem 234 has primary III.B placement for the square-zero de Rham comparison: contraction is additive, lands in ideal-multiple forms, kills that subcomplex and gives Cartan's homotopy without dividing by integers. Item 235 retains the canonical transitive first-order comparison of the specified smooth lifts and its derived direct-image application. Neither gives every higher-thickening compatibility or invariance of all integral crystal categories. The inherited section 3.5 warning on ordinary higher stratification in positive characteristic is explicit. General III.D torsor and derived clauses remain separately routed and linked.\n\n## Conditional global nilpotence\n\nItem 295 is an earlier-run conditional bridge, not an identified historical example. Katz 1970 Theorem 10.0, printed pages 209–210, requires the stated proper smooth arithmetic family, suitable global affine base and locally free Hodge/de Rham sheaves. It yields nilpotent p-curvature with its bound, not automatically zero p-curvature. The analytic pages identify no such arithmetic model or family, and the canonical packet contains no actual p-curvature computation. Those gates remain visible rather than being closed by a thematic Gauss–Manin label.\n\n## Reproduction and cumulative boundary\n\nAll **39 prior route tables and 4,504 identities** remain byte-identical. Two deterministic umbrella runs and an independent category/EID/object-hash recount establish **40 tables and 4,538 identities: 2,026 claims, 1,814 items and 698 problems**. Cumulative primary homes are **III.D 3,088; III.C 478; III.A 206; II 446; III.B 206; IV.A 4; IV.B 98; outside the supplied series 12**.\n\nRemaining mathematical/editorial objects are **0 claims, 30 items and 7 problems**, total **37**, plus **908 separate bibliographic/apparatus identities**. These are identity counts, not counts of unresolved theorems. Every independently retained problem and item remains visible even where a narrower claim was previously read.\n\nReproduce with `python checks/code/VOL_III_D_SCHEMES_dossier_cote93_routes.py --verify-source --publish`. Parent alone reviews and applies `python checks/code/VOL_III_D_SCHEMES_apply_dossier_routes.py --apply`, coordinated with central paper integration. This worker has not changed central inventory, proof-check events or same relations. Later incomplete cohorts remain nested and excluded from cumulative overlays until separately sealed.\n"+"\nCurrent worker: "+WHO+".\n"
    (RECORDS/(PREFIX+'_handoff.md')).write_text(handoff)
    files=[RECORDS/(PREFIX+s) for s in suffixes+['_handoff.md','_summary_refresh.json']]
    files.extend([summary_path,Path(__file__),umbrella])
    receipt={'completed_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
             'complete_source_routing':True,'read_records':len(out),'read_categories':status['read_counts'],
             'primary_volumes':status['volumes'],'physical_blocks_verified':len(evidence),
             'verification_round_sizes':[r['newly_verified_count'] for r in verification['verification_rounds']],
             'remaining_family_reads':0,'prior_route_tables':39,'prior_routes_preserved':4504,
             'all_prior_route_tables_byte_unchanged':True,'cumulative_summary_updated':True,
             'cumulative_completed_routes':4538,'cumulative_categories':counts,'cumulative_primary_volumes':volumes,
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
    out=build_cote93_routes(docs)
    if args.verify_source:verify_source(docs,out)
    if args.receipt:partial_receipt(docs,out)
    if args.publish:publish_complete(docs,out)
    print(json.dumps({'read_records':len(out),'categories':dict(collections.Counter(r['category'] for r in out.values())),'complete':len(out)==34,'partial_outputs_directory':str(DEST)}))

if __name__=='__main__':main()

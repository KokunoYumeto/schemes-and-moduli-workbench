#!/usr/bin/env python3
"""Reviewed Paper II units, exact source maps and scoped check integration.

This program reuses the first-paper table upsert functions. Mathematical
relations below are authored comparisons, not title/similarity inference.
Run from the task workspace. It preserves unrelated central rows.
"""
import csv
import hashlib
import json
import re
import textwrap
from pathlib import Path
from VOL_III_D_SCHEMES_first_paper_records import (
    rows, upsert, SCHEMAS, EVENT_FIELDS, HOME_FIELDS, CROSS_FIELDS)

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT/'deliverables'
DATE = '2026-11-29'
MODEL = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed by the runtime'
BY = MODEL+', worker /root/inventory, VOL_III_D_SCHEMES, '+DATE
PAPER = 'papers/02_ega_corrections/VOL_III_D_SCHEMES_02_ega_corrections.tex'
TEXT = (OUT/PAPER).read_text()
STEM = 'E:VOL_III_D_SCHEMES:'
REVIEW = 'checks/records/VOL_III_D_SCHEMES_02_units_and_mappings.md'
PAGE_REVIEW = 'checks/records/VOL_III_D_SCHEMES_02_page_review.md'
TWO_READINGS = 'checks/records/ega_audit/VOL_III_D_SCHEMES_PAPER02_TWO_PASS_REVIEW.md'
SA_AUDIT = 'checks/records/sa23_audit/VOL_III_D_SCHEMES_SA23_D5_D10_D17_audit.md'
EGA_AUDIT = 'checks/records/ega_audit/VOL_III_D_SCHEMES_meromorphic_audit.md'
INDEPENDENT = 'checks/records/ega_audit/VOL_III_D_SCHEMES_D6_independent_reproof.md'
Q_ALG = 'Q:ega-regularity-and-algebra-corrections'
Q_MER = 'Q:ega-meromorphic-denominators-and-cartier-conventions'

DATA = [
 ('theorem-positive-degree-correction',6,'algebra','same','Quasi-regularity and Koszul regularity do not imply ordinary regularity from positive components alone; homogeneity or separated successive quotients supplies a valid repair.'),
 ('example-nonseparated-subquotients',None,'algebra','clause','Arbitrary ungraded quotients, and arbitrary subquotients over a smaller coefficient ring, need not be separated despite the stated finite or graded ambient hypotheses.'),
 ('proposition-deligne-filtered-criterion',5,'algebra','same','The total-graded canonical isomorphism for the combined filtration implies quasi-regularity on the associated graded module without separatedness.'),
 ('proposition-ega-finite-conormal-test',17,'more-algebra','same','Under a maximal adic ideal, formally smooth residue algebra and finite conormal dimension, polynomial truncation tests characterize formal smoothness without separatedness.'),
 ('proposition-differential-sign',7,'algebra','same','The increment differential is second structural map minus first; the split square-zero formula fixes its sign and exposes a reversed substitution in the printed errata.'),
 ('proposition-differentials-fraction-fields',8,'algebra','same','Differentials localize to the fraction-field extension; torsion is equivalent to vanishing there, and algebraic separability suffices without normality or integrality.'),
 ('proposition-immersion-neighborhoods',9,'more-morphisms','same','For immersions, infinitesimal neighborhoods and normal graded pieces have the stated scheme and quasi-coherence properties; local finite presentation supplies finite type.'),
 ('example-finite-presentation-infinite-kernel',10,'algebra','same','A principal localization of a square-zero extension is finitely presented with an infinitely generated kernel; the surjective finite-presentation assertion remains valid.'),
 ('proposition-completion-fraction-inclusion',11,'algebra','same','The generic formal-fiber localization embeds in the completed fraction field and can be smaller; its being a field is equivalent to the absence of nonzero primes over zero.'),
 ('proposition-locally-regular-sheaf',12,'divisors','same','Locally regular denominators form a multiplicative sheaf, whereas nonzerodivisors on each ring of sections alone need not even restrict.'),
 ('example-kleiman-stalk-obstruction',13,'divisors','sharpens','An explicit square-zero scheme over every infinite field has a domain stalk where only units extend as locally regular denominator germs.'),
 ('proposition-meromorphic-units-pullbacks',14,'divisors','same','Sheaf localization gives the unit/intersection identities, restricted-denominator pullbacks, and the correct Cartier positive cone and coefficient inequality.'),
 ('proposition-canonical-cartier-coefficient',15,'divisors','same','The canonical map from an invertible fractional ideal to meromorphic functions multiplies by its generator; the canonical Cartier section still has divisor D.'),
 ('proposition-cycle-codimension-notation',16,'chow','sharpens','With codimension imposed on every prime term, cycles on a Noetherian scheme decompose as the direct sum of their codimension parts.'),
]
LABELS=[r[0] for r in DATA]
NUM={r[0]:i+1 for i,r in enumerate(DATA)}
SOURCE_IDS={label:'E:RESEARCH_SA23:SA23-D-'+str(n) for label,n,_,_,_ in DATA if n is not None}
TAG_UNITS={r['tag']:r for r in rows(ROOT/'source/stacks/STACKS_UNITS.tsv')}
ST_REF={r['label']:tag for tag,r in TAG_UNITS.items()}

CREDIT={
 6:'Polynomial construction: Stacks Tag 00LG. Separation criterion: Grothendieck and Dieudonne, EGA 0_IV 15.1.9, pp. 15-16. Deligne\'s grading objection: cote 23 scan 058. The full compound application and explicit homogeneous deduction are given here without a priority claim.',
 5:'Pierre Deligne\'s implication, explicitly credited in the footnote of EGA IV 19.5.5, p. 207; exact published clause (b) implies (c), pp. 206-209. Archive witnesses cote 23 scan 059 and canceled cote 33 scan 047.',
 17:'Grothendieck and Dieudonne, EGA 0_IV 19.5.5, p. 94, clause (a) equivalent to (d), under 19.5.4. Known theorem; distinct from IV 19.5.5.',
 7:'Universal differentials: EGA 0_IV 20.4.1-8 and Stacks 00RW. Sign objection: Pierre Deligne, cote 23 scan 065. Exact consistency of Err_IV 12-13, pp. 347-348, is checked separately from the universal property.',
 8:'Classical localization of differentials, Stacks 00RT. Removal of normality already appears in EGA IV4 Err_IV 14, p. 348; Deligne, cote 23 scan 065. No new theorem of separability is claimed.',
 9:'Grothendieck and Dieudonne, final EGA IV 16.1.5-6, pp. 6-7. Deligne\'s nonimmersion criticism belongs to his letter of 15 December 1966, cote 23 scan 056, and does not contradict the final immersion hypotheses.',
 10:'Auxiliary finite-kernel question in Deligne\'s letter, cote 23 scan 057. Explicit square-zero localization witness supplied in RESEARCH_SA23 D10 and checked here; no priority claim. Surjective repair is Stacks 00R2 with zero polynomial variables.',
 11:'EGA III 4.3.6, pp. 132-133, and its already published correction in EGA III-2 errata, cumulative p. 218. The unibranch theorem is known. The explicit generic formal-fiber witness explains the strict inclusion; no new discovery of the published correction is claimed.',
 12:'Locally regular denominator correction: Le Dung Trang, letter of 11 January 1968, cote 23 scans 044-045. Finite-type counterexample: Kleiman (1979), p. 203, specialized by A=k[t], maximal ideal (t).',
 13:'Stalk warning: Le Dung Trang, cote 23 scan 045. Published square-zero construction: Kleiman (1979), p. 204. The rational-point version for every infinite field is already proved in the SA23 D13 source proof; the current label makes that scope explicit.',
 14:'Le Dung Trang, cote 23 scans 045-046, correcting EGA IV 20.1.4, 20.1.8, 20.1.11 and 21.1.5-6; related published conventions in Kleiman (1979) and Stacks 01WZ, 01X2, 02OT, 02OU. The whole ringed-space package is not one Stacks statement.',
 15:'Le Dung Trang, cote 23 scan 046, correcting the coefficient explanation in EGA IV 21.2.9, p. 261. The final div(s_D)=D conclusion is already correct.',
 16:'EGA IV 21.6.1-2, pp. 270-271; Le Dung Trang\'s typeface correction on cote 23 scan 047. Current precise termwise codimension convention avoids the misleading union-of-support interpretation. Canceled 21.2.12/21.3.6 proposals are not asserted corrections.',
 None:'The two counterexamples are explicit supplementary paragraphs in the source D6 proof. Deligne raises the distinctions on 29 October and 15 December 1966, cote 23 scans 058 and 056. The finite-module positive scope is the known Stacks 00IQ(2) theorem.',
}

SCOPE={
 6:'Computed the generated ideal and initial forms; checked the two-open Koszul argument, the nonregular order, bounded-below homogeneous quotients and the exact separated-quotient theorem. Kept Stacks 00LG credit distinct from all added clauses.',
 None:'Checked both explicit quotient calculations and the distinction between an A-subquotient and a finite B-subquotient. The main theorem independent check does not cover these ancillary claims.',
 5:'Compared every filtration, degree and canonical map with EGA IV 19.5.4-5. The known implication has no separatedness, graded-ring or homogeneous-generator assumption.',
 17:'Checked maximality, discrete residue formal smoothness, finite conormal dimension, augmented polynomial maps, nilpotent ideals and absence of separatedness against EGA 0_IV 19.5.4-5.',
 7:'Checked diagonal ideal, first-factor action, square-zero splitting and its inverse, both universal sign choices, and the exact three erratum substitutions.',
 8:'Checked localization in both base and algebra, elementwise torsion detection and the minimal-polynomial proof for arbitrary algebraic separable extensions. No unrestricted converse is asserted.',
 9:'Checked immersion-local ideal descriptions, finite infinitesimal order, section-dependent quasi-coherence, canonical actions on graded pieces and finite type under local finite presentation.',
 10:'Checked the exact localization kernel, one-generator one-relation presentation, impossibility of finite ideal generation and the separate surjective theorem.',
 11:'Checked localization identity, prime correspondence, formal exponential transcendence, nonzero prime with zero contraction and strictness witness; kept the published unibranch theorem and erratum distinct.',
 12:'Checked stalkwise/all-open equivalence, restriction and gluing, Kleiman\'s coherent square-zero thickening, global sections and affine-chart zero divisor.',
 13:'Checked finite support in the square-zero sum, localization at the height-one prime, every principal-neighborhood obstruction, units extending and strict meromorphic-stalk inclusion for every infinite field.',
 14:'Checked injective sheaf localization, locally regular meromorphic sections being units, the intersection identity, restricted denominators and sheaf-local Cartier positivity.',
 15:'Checked localizing the inclusion to make the generator a meromorphic unit, multiplication in a chosen basis and the coefficient of the canonical section; the reciprocal formula alone is corrected.',
 16:'Checked termwise codimension, finite support on a quasi-compact space, finite dimension of each generic-point local ring and the unique direct-sum grouping. No uniform global dimension bound is used.',
}

REGULAR_CONVENTIONS=r'''In this statement, for a finite sequence $f$ put $I=(f)$.
An $M$-regular sequence means that each $f_i$ acts injectively on
$M/(f_1,\ldots,f_{i-1})M$; nonvanishing of the final quotient is a
separate convention. The sequence is $M$-quasi-regular if the canonical
map $(M/IM)[T_1,\ldots,T_r]\to\operatorname{gr}_I M$ is an
isomorphism, and is $M$-Koszul-regular if the positive homology of its
Koszul complex tensored with $M$ vanishes.'''
DENOMINATORS=r'''For a sheaf of rings $\mathcal F$, write
$\mathscr S(\mathcal F)$ for its multiplicative subsheaf of sections
that are nonzerodivisors on every stalk over their domain.
For a ringed space $X$, put
$\mathcal M_X=\mathcal O_X[\mathscr S(\mathcal O_X)^{-1}]$,
with localization sheafified.'''
CARTIER=r'''A Cartier divisor is a global section of the quotient sheaf
$\mathcal M_X^\times/\mathcal O_X^\times$; write
$\operatorname{div}(g)$ for the image of a meromorphic unit $g$.
For $D$ represented locally by $g$, the fractional ideal
$\mathcal O_X(D)$ is locally $g^{-1}\mathcal O_X$.'''


def loc(a,b):
    return f'{PAPER}:{TEXT.count(chr(10),0,a)+1}-{TEXT.count(chr(10),0,b)+1}'


def extract(label):
    m=re.search(r'\\begin\{(maintheorem|theorem|proposition|example|lemma)\}(?:\[[^\]]*\])?\s*\\label\{'+re.escape(label)+r'\}',TEXT)
    if not m:raise ValueError(label)
    end=TEXT.index('\\end{'+m[1]+'}',m.end())
    tail=end+len('\\end{'+m[1]+'}')
    statement=TEXT[m.end():end].strip()
    if label==LABELS[0]:
        pm=re.search(r'\\begin\{proof\}\[Proof of Theorem[ ~]A\]',TEXT)
        a=pm.start();b=TEXT.index(r'\end{proof}',pm.end())
        proof=TEXT[pm.end():b].strip();b+=len(r'\end{proof}')
    else:
        after=TEXT[tail:]
        pm=re.match(r'\s*\\begin\{proof\}(?:\[[^\]]*\])?',after)
        if pm:
            a=tail+pm.start();b=TEXT.index(r'\end{proof}',tail+pm.end())
            proof=TEXT[tail+pm.end():b].strip();b+=len(r'\end{proof}')
        else:
            a=tail
            nxt=re.search(r'\\(?:begin\{(?:maintheorem|theorem|proposition|example|lemma)\}|section)',after)
            b=tail+nxt.start() if nxt else len(TEXT)
            proof=TEXT[a:b].strip()
    return statement,proof,loc(m.start(),tail),loc(a,b)


def convert_citations(text):
    def tag_cite(m):
        tag=m[2];extra=m[3] or '';r=TAG_UNITS[tag]
        prefix=r['kind'].capitalize()
        return prefix+'~\\ref{'+r['label']+'}'+extra
    text=re.sub(r'\\(citep|citet)\[Tag\s+([A-Z0-9]{4})(\([0-9]+\))?\]\{Stacks\}',tag_cite,text)
    text=text.replace(r'\citet',r'\cite').replace(r'\citep',r'\cite')
    for old,new in {'OO':r'\mathcal{O}','MM':r'\mathcal{M}','SSreg':r'\mathscr{S}',
                    'Spec':r'\operatorname{Spec}','gr':r'\operatorname{gr}',
                    'Frac':r'\operatorname{Frac}','Sym':r'\operatorname{Sym}',
                    'divisor':r'\operatorname{div}'}.items():
        text=re.sub(r'\\'+old+r'(?![A-Za-z])',lambda m,new=new:new,text)
    return text


def make_unit(label,n,statement,proof):
    if n==6:
        statement+='\n\n'+REGULAR_CONVENTIONS
    elif n is None:
        statement='Let $k$ be a field.\n'+statement
    elif n==5:
        statement+=r'''
Here $X$-quasi-regularity means that
$(X/IX)[U_1,\ldots,U_r]\to\operatorname{gr}_I X$ is an
isomorphism for the $I$-adic grading.'''
        proof=r'''Apply the implication (b)$\Rightarrow$(c) of
\cite[IV, Theorem 19.5.5, pp.~206--209]{EGAIVfour}. Its coefficient
ring is $R$, its filtration $M_p$ is $F_pM$, its ideal $\mathfrak J$
is $I$, and its combined filtration $M'_n$ is $G_nM$.
Condition (b) is exactly the assumed total-graded isomorphism;
condition (c) is exactly $X$-quasi-regularity.
That implication imposes no separation condition. The footnote on
p.~207 attributes the implication and its proof to Deligne.'''
    elif n==17:
        statement=statement.replace('the $J$-preadic topology.',
            'the $J$-preadic topology, meaning that the powers of $J$ form a\nneighborhood basis of zero.')
        statement+=r'''
All structure maps are continuous and all quotients have quotient
topology. Formal smoothness is the continuous lifting property from
$B$ to discrete $A$-algebras across square-zero ideals; the same
convention is used for $C$. The augmentations are the maps to $C$.'''
        proof=r'''The hypotheses are those of
\cite[$0_{\mathrm{IV}}$, 19.5.4--19.5.5, pp.~93--94]{EGAIVone}:
the topology is $J$-preadic, $C=B/J$ is discrete and formally smooth,
$J$ is maximal and $J/J^2$ is finite dimensional over $C$.
In that remark condition (a) is formal smoothness and condition (d)
is precisely the displayed augmented polynomial-truncation test.
An augmentation $E/\mathfrak b\to C$ requires
$\mathfrak b\subset\mathfrak n$, and the specified nilpotent
truncation is $E/\mathfrak n^q$. Thus the cited equivalence gives
both implications with exactly these parameters. Separatedness is
not among its hypotheses.'''
    elif n==7:
        statement+=r'''
The square-zero algebra on the right has multiplication
$(b,\omega)(b',\omega')=(bb',b\omega'+b'\omega)$.'''
    elif n==9:
        statement+=r'''
Locally where $Y$ is cut out by $\mathcal I$, the normal graded
algebra means $\bigoplus_{q\geq0}\mathcal I^q/\mathcal I^{q+1}$,
and $Y^{(n)}$ is cut out by $\mathcal I^{n+1}$ for $n\geq0$.'''
        proof=r'''These are the conclusions of
\cite[IV, 16.1.5--16.1.6, pp.~6--7]{EGAIVfour}, applied to the
given immersion. In 16.1.5(i), the normal algebra is the displayed
graded algebra; (ii) constructs the neighborhood defined by
$\mathcal I^{n+1}$; and (iii) applies to precisely the specified
section of its augmentation. It gives quasi-coherence of the
finite-order algebras and identifies their actions on all graded
pieces. Corollary 16.1.6 adds local finite presentation and gives
finite type of each graded piece. These applications retain the
immersion hypothesis throughout. In particular, no claim is made
for the disjoint-union morphism that is the identity on an affine
line and maps a second point to its origin: that map is not an
immersion, since it is not injective on points.'''
    elif n==10:
        statement='Let $k$ be a field.\n'+statement
    elif n==11:
        statement=statement.replace('whose completion $\\widehat A$',
                    'whose maximal-ideal-adic completion $\\widehat A$')
    elif n==13:
        statement=DENOMINATORS+'\n'+statement
        statement+=r'''
The square-zero multiplication in $A=R\ltimes N$ is
$(r,n)(r',n')=(rr',rn'+r'n)$.'''
    elif n==14:
        statement=DENOMINATORS+'\n'+CARTIER+'\n'+statement.replace(
                'with the denominator convention above','with this denominator convention')
    elif n==15:
        statement='Let $X$ be a ringed space.\n'+DENOMINATORS+'\n'+CARTIER+'\n'+statement
    content=convert_citations(statement)+'\n\\end{'+label.split('-',1)[0]+'}\n\n\\begin{proof}\n'+convert_citations(proof)+'\n\\end{proof}\n'
    content='% Original text by this volume; CC0-1.0. No Stacks text is copied.\n\\begin{'+label.split('-',1)[0]+'}\n\\label{'+label+'}\n'+content
    return '\n'.join(textwrap.fill(x,width=79,break_long_words=False,break_on_hyphens=False)
                      if len(x)>79 else x for x in content.splitlines())+'\n'


def merge_bib(path,source):
    current=path.read_text() if path.exists() else '% Verified references used by original extension units.\n'
    keys=set(re.findall(r'@\w+\{([^,]+),',current))
    for chunk in re.split(r'(?=@\w+\{)',source):
        m=re.match(r'@\w+\{([^,]+),',chunk)
        if m and m[1] not in keys:
            current+='\n'+chunk.strip()+'\n';keys.add(m[1])
    path.write_text(current)


def build():
    original={r['eid']:r for r in rows(ROOT/'source/RESULTS_LEDGER_20261128/tables/ENTRIES.tsv')}
    inv_list=rows(OUT/'VOL_III_D_SCHEMES_inventory.tsv')
    inv={r['item_id']:r for r in inv_list};inv_fields=list(inv_list[0])
    placement={r['eid']:r for r in rows(ROOT/'source/stacks/placement/PLACEMENT_ROWS.tsv')}
    sa={r['item_id']:r for r in rows(OUT/'checks/records/sa23_audit/VOL_III_D_SCHEMES_SA23_items.tsv')}
    idx={f:[] for f in SCHEMAS};events=[];homes=[];cross=[];units=[];resolved={};all_tags=set()
    original_checks=rows(ROOT/'source/RESULTS_LEDGER_20261128/tables/CHECKS.tsv')
    checks_by={}
    for r in original_checks:checks_by.setdefault(r['eid'],[]).append(r)
    bib=(OUT/'papers/02_ega_corrections/VOL_III_D_SCHEMES_02_references.bib').read_text()

    def link(a,kind,b,mapping,where,via=''):
        idx['LINKS.tsv'].append(dict(a=a,kind=kind,b=b,via=via,map=mapping,written_at=where,recorded_by=BY,date=DATE))

    def event(event_id,eid,who,typ,scope,outcome,record):
        events.append(dict(event_id=event_id,statement_id=eid,date=DATE,who=who,type=typ,
                           scope=scope,outcome=outcome,record_at=record))
        idx['CHECKS.tsv'].append(dict(eid=eid,date=DATE,who=who,type=typ,scope=scope,
                                     found=outcome,record_at=record,recorded_by=BY))

    def add_reference(eid,kind,at,proof,credit,summary,objects='O:commutative-rings',also=''):
        old=original.get(eid)
        provenance=old['provenance'] if old else 'known: '+credit
        idx['ENTRIES.tsv'].append(dict(eid=eid,kind=kind,statement_at=at,also_at=also,
            run_ids=old['run_ids'] if old else eid.removeprefix('E:'),proof_at=proof,
            questions='Q:area-algebra ; '+Q_ALG,objects=objects,provenance=provenance,recorded_by=BY,date=DATE))
        if eid not in inv:
            inherited=checks_by.get(eid,[])
            inv[eid]=dict(item_id=eid,source_run=eid.split(':',2)[1],
                source_file=at,kind=kind,statement_short=summary,volume='III.D',paper=PAPER,
                printed_label='',merged_into='',same_as='',state='cited known input; scoped verification',
                recorded_checks=' ; '.join(r['type']+' / '+r['date']+' / '+r['who']+' / '+r['record_at'] for r in inherited),
                your_check='See current check records and exact input comparisons',check_outcome='Source identity and actual current scope retained; no inherited check is claimed as performed by this run.',
                credited_to=credit,notes='Known input or historical claim, not a new printed result. '+('Existing ledger identity newly relevant to this paper.' if old else 'Fresh reference identity; source text is cited, not copied.'))
        if inv[eid]['source_run'] in {'existing-ledger dependency','outside input added in this run'}:
            inv[eid]['source_run']=eid.split(':',2)[1]

    for label,n,chapter,source_relation,summary in DATA:
        statement,proof,at,proof_at=extract(label);resolved[label]=(at,proof_at)
        rendered=make_unit(label,n,statement,proof)
        unit_file=f'stacks_units/{chapter}/{label}.tex'
        (OUT/unit_file).parent.mkdir(parents=True,exist_ok=True)
        (OUT/unit_file).write_text(rendered)
        merge_bib(OUT/f'stacks_units/{chapter}/{chapter}.bib',bib)
        tags={ST_REF[x] for x in re.findall(r'\\ref\{([^}]+)\}',rendered) if x in ST_REF}
        all_tags.update(tags)
        eid=STEM+label;old=SOURCE_IDS.get(label)
        same=[old] if source_relation=='same' else []
        kind='counterexample' if label.startswith('example') else label.split('-',1)[0]
        ids=[]
        e_id=f'CE-VOL-III-D-02-{NUM[label]:02d}-units'
        ids.append(e_id)
        event(e_id,eid,MODEL+', worker /root/inventory, this run','targeted-proof-check',SCOPE[n],
              'No fault found in the current statement, complete argument and unit conversion. This is a visible-proof check, not an independent re-proof.',REVIEW)
        if n==6:
            e_id='CE-VOL-III-D-02-MAIN-INDEPENDENT';ids.append(e_id)
            event(e_id,eid,MODEL+', worker /root/ega_audit, this run','independent-re-proof',
                'Statement-only independent re-proof of the polynomial counterexample, its Koszul/quasi-regular properties, the homogeneous correction and the separated-successive-quotient criterion. Completed before opening either prior proof. Ancillary subquotient examples excluded.',
                'Full main assertion independently proved by the same model. No different-family, human or formal certificate is asserted.',INDEPENDENT)
        for pass_name in ['expert','newcomer']:
            e_id=f'CE-VOL-III-D-02-{NUM[label]:02d}-{pass_name}';ids.append(e_id)
            event(e_id,eid,MODEL+', worker /root/ega_audit, this run','targeted-proof-check' if pass_name=='expert' else 'other',
                ('Expert mathematical reading of this result within the complete paper; exact scope and corrections in the two-pass report.' if pass_name=='expert' else 'Newcomer reading of the complete paper, including terminology, hypothesis visibility, notation and explanation around this result.'),
                'No blocking error found; requested clarifications were applied and the final unit conversion was checked separately. This is not an independent re-proof.',TWO_READINGS+' ; '+PAGE_REVIEW)
        # Typesetting is an event of its own, never a proof certificate.
        page_id='CE-VOL-III-D-02-PAGES-'+str(NUM[label]).zfill(2);ids.append(page_id)
        event(page_id,eid,MODEL+', worker /root, this run','other',
              'Final paper typesetting review: all ten final page images, with successful build and resolved references/citations.',
              'Final page review passed. This records presentation verification, not a mathematical certificate.',PAGE_REVIEW)
        area='Q:area-algebraic-geometry' if chapter in ['divisors','chow','more-morphisms'] else 'Q:area-algebra'
        question=Q_MER if chapter in ['divisors','chow'] else Q_ALG
        objects=['O:commutative-rings']
        if n in [5,6,None]:objects.append('O:filtered-modules')
        if n in [7,8,9,17]:objects.append('O:conormal-modules')
        if n in [11,17]:objects.append('O:formal-completion')
        if n in [12,13,14,15]:objects.append('O:meromorphic-denominator-sheaf')
        if n in [14,15]:objects.append('O:cartier-divisors-ringed-spaces')
        if n==16:objects.append('O:algebraic-cycles')
        prov='ours: VOL_III_D_SCHEMES ('+MODEL+', '+DATE+'); precise credit: '+CREDIT[n]
        idx['ENTRIES.tsv'].append(dict(eid=eid,kind=kind,statement_at=at,
            also_at=' ; '.join([unit_file]+([sa[old]['statement_at']] if old else ['returns/RESEARCH_SA23/RESEARCH_SA23/sections/algebra_D.tex:279-292'])),
            run_ids=' ; '.join(['VOL_III_D_SCHEMES:'+label]+[x.removeprefix('E:') for x in same]),
            proof_at=proof_at,questions=area+' ; '+question,objects=' ; '.join(objects),provenance=prov,recorded_by=BY,date=DATE))
        if old:
            identity=('Identity on all hypotheses, parameters and conclusions. Historical credit and explanation remain in the printed surrounding proof. '+
                ('The explicit split square-zero formula unpacks the canonical identification already checked in the source proof.' if n==7 else
                 'The strictness witness from the source proof is now named in the statement; the corrected localization/prime criterion and known unibranch conclusion are unchanged.' if n==11 else ''))
            if source_relation=='sharpens':
                identity=('The labeled source asserts existential failure; the current statement exposes the complete infinite-field construction and stalk equalities already established in its source proof. No extension beyond that proof\'s field scope is claimed.' if n==13 else
                    'The current statement specifies codimension for every prime term. It refines ambiguous pure-support wording; interpreting support as a union would fail for [X]+[Z]. No false historical cycle theorem or original-print visual check is asserted.')
            link(eid,source_relation,old,identity,'read: '+at+' ; '+sa[old]['statement_at']+' ; '+REVIEW,eid)
            inv[old].update(paper=PAPER,printed_label=label,merged_into=eid if same else '',same_as=eid if same else '',
                state='consolidated into checked printed result' if same else 'precise refinement printed; no same-result merge',
                your_check=' ; '.join(ids),check_outcome=identity+' Current check scopes are separately recorded.',credited_to=CREDIT[n])
        else:
            identity='Two extra proof-paragraph assertions from D6, not a second copy of its labeled main theorem; no whole-D6 same link.'
            note='Ancillary subquotient examples printed separately as '+eid+'.'
            src=inv['E:RESEARCH_SA23:SA23-D-6']
            if note not in src['notes']:src['notes']+=' ; '+note
        inv[eid]=dict(item_id=eid,source_run='VOL_III_D_SCHEMES',source_file=at,kind=kind,statement_short=summary,
            volume='III.D',paper=PAPER,printed_label=label,merged_into='',same_as=' ; '.join(same),state='printed; checked in this run',
            recorded_checks='',your_check=' ; '.join(ids),check_outcome='No fault found in the explicitly scoped current checks.',credited_to=CREDIT[n],
            notes=identity+' This is one of the fourteen printed Paper II identities, distinct from source-ledger coverage.')
        home=dict(eid=eid,consolidates=' ; '.join(same),relation='none',target_origin='',target_tag='',target_label='',source_file='',source_lines='',
            hypothesis_map='The whole statement retains exactly its printed hypotheses; component matches do not identify the entire package.',
            conclusion_map='No single read Stacks unit states the whole result. Known components are cited and precisely compared; no novelty claim follows.',extends_chapter=chapter,
            placement_group=placement.get(old,{}).get('group_id',''),unit_file=unit_file,read_at=REVIEW+' ; '+(SA_AUDIT if n in [5,6,7,8,9,10,17,None] else EGA_AUDIT),
            status='decided',recorded_by=BY,date=DATE)
        if n in [5,17]:
            home.update(relation='special_case_of',target_origin='outside: Grothendieck and Dieudonne, EGA '+('IV4 (1967)' if n==5 else 'IV1 (1964)'),
                target_label='IV 19.5.5' if n==5 else '0_IV 19.5.5 under 19.5.4',
                source_file='latex_sources/EGA_FR/source/source_aligned/ega4-19.tex' if n==5 else 'latex_sources/EGA_FR/source/ega4/ega0-19-fr.tex',
                source_lines='938-1073' if n==5 else '1919-1941 ; 2105-2142',
                hypothesis_map='All parameters of the printed '+('(b) implies (c)' if n==5 else '(a) equivalent to (d)')+' clause agree; no additional separatedness assumption.',
                conclusion_map='Exact cited clause of a longer known theorem/remark. The whole outside statement has additional conclusions; this is not a whole-statement same link and is not a Stacks duplication.')
        elif n==6:
            home.update(hypothesis_map='Same polynomial sequence as Stacks 00LG, over every field; the paper additionally specifies grading, Koszul/quasi-regular properties and a homogeneous/separatedness repair.',
                conclusion_map='00LG gives the nonregular ordering and the regular permuted order, not this whole compound assertion. EGA 0_IV 15.1.9 supplies the known general repair. Relation none for the whole result.')
        elif n==7:
            home.update(conclusion_map='The canonical differential-diagonal clause matches 00RW; the split-algebra sign identification and historical Err_IV 12-13 consistency claim are additional. No whole same link to 00RW.')
        elif n==8:
            home.update(conclusion_map='Fraction-field localization follows from both clauses of 00RT. The full torsion criterion and arbitrary algebraic-separable consequence are not the complete statement of a single opened tag; 090W requires finite generation.')
        elif n==9:
            home.update(conclusion_map='Known full combination of EGA IV 16.1.5-6. Stacks 0630 and 04EY match only its conormal/neighborhood constructions; neither includes the entire section-dependent and finite-type package.')
        elif n==10:
            home.update(conclusion_map='Only the surjective positive clause is the zero-variable case of 00R2; its hypotheses exclude the nonsurjective counterexample. No whole same link.')
        elif n==11:
            home.update(conclusion_map='00MC supplies faithful flatness of completion, not the full generic-fiber criterion and strictness example. The unibranch theorem and equality-to-inclusion correction are already EGA III4.3.6 and its errata.')
        elif n==12:
            home.update(hypothesis_map='Arbitrary ringed spaces, with the explicit finite-type Noetherian counterexample. Stacks 01WZ and 01X2 use locally ringed spaces and contain no such counterexample.',
                conclusion_map='The sheaf convention overlaps the cited Stacks units; Kleiman p.203 supplies the published counterexample specialized by A=k[t], M=(t). Neither is the whole composite statement.')
        elif n==13:
            home.update(hypothesis_map='Every infinite field, R=k[x,y], rational maximal ideals on x=0 and the height-one prime (x). Stacks 01X3 uses C[x] and a summand at every closed point.',
                conclusion_map='The current result has a domain stalk and strict inclusion into its fraction field. 01X3 states O_X=K_X for another ring and does not identify this height-one claim. Kleiman p.204 gives the antecedent construction; no same relation to 01X3.')
        elif n==14:
            home.update(hypothesis_map='Arbitrary ringed spaces, every morphism with its restricted denominator subsheaf, and general Cartier divisors.',
                conclusion_map='01WZ,01X2 and02OT overlap components;02OU gives sufficient scheme conditions for full pullback. No one tag states all sheaf units, restricted pullback and Cartier order assertions.')
        elif n==15:
            home.update(hypothesis_map='Any invertible fractional ideal on a ringed space and general Cartier divisors, including negative ones.',
                conclusion_map='01WX treats effective Cartier divisors on schemes. Its canonical-section convention agrees on the common range, but it is not the full coefficient correction or all-fractional-ideal assertion.')
        elif n==16:
            home.update(hypothesis_map='Locally Noetherian X and termwise codimension; Noetherian X for a finite direct sum. Stacks02QR instead uses a fixed universally catenary base with dimension function and X locally of finite type over it.',
                conclusion_map='On smooth pure-dimensional n-folds, the codimension-p prime maps coefficientwise to its dimension-(n-p) cycle. This restricted dictionary does not identify the full hypotheses or EGA typeface clause.')
        homes.append(home)
        # Retain source-placement coverage for refinements without falsely listing
        # them as exact consolidated identities of the printed result.
        if source_relation=='sharpens' and old in placement:
            source_home=dict(home,eid=old,consolidates='',unit_file=unit_file,
                conclusion_map=home['conclusion_map']+' Source wording is sharpened by '+eid+'; this row is source-placement coverage, not a same-result claim.')
            homes.append(source_home)
        cross.append(dict(paper=PAPER,paper_label=label,eid=eid,consolidated_ids=' ; '.join(same),unit_file=unit_file,
                          stacks_relation=home['relation'],check=' ; '.join(ids)))
        uses=['stacks:'+t for t in sorted(tags)]
        uses += re.findall(r'\\ref\{((?:proposition|theorem|lemma|example)-[^}]+)\}',rendered)
        uses += ['cite:'+k for c in re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]+)\}',rendered) for k in c.split(',')]
        units.append(dict(label=label,kind=label.split('-',1)[0],renders=eid,index_eid=same,same_as='',credit=CREDIT[n],
            provenance=dict(result=prov,unit_writer=BY,source_relation=source_relation,
                source_identity=old or 'D6 additional proof paragraphs',
                earlier_provenance=original[old]['provenance'] if old else original['E:RESEARCH_SA23:SA23-D-6']['provenance']),
            uses=uses,checks=ids,status='checked',licence='CC0-1.0',extends_chapter=chapter,unit_file=unit_file))
        for ref in re.findall(r'\\ref\{([^}]+)\}',rendered):
            if ref in ST_REF:link(eid,'rests_on','E:stacks:tag-'+ST_REF[ref],'Uses the cited Stacks result only in the component and specialization stated in the complete proof.',proof_at)
            elif ref in LABELS:link(eid,'rests_on',STEM+ref,'Uses the exact preceding unit with the locally regular denominator convention.',proof_at)
            else:raise ValueError('Unresolved unit reference '+ref)

    # Known primary inputs are cited once and are not silently relabelled as ours.
    outside=[
      ('E:ega-0IV:15.1.9','proposition','cite: Grothendieck and Dieudonne (1964), EGA 0_IV 15.1.9, pp.15-16',
       'latex_sources/EGA_FR/source/ega4/ega0-15-fr.tex:275-337','Quasi-regularity implies regularity when all the specified successive quotients are I-adically separated.'),
      ('E:ega-IV:19.5.5-b-c','theorem','cite: Grothendieck and Dieudonne (1967), EGA IV19.5.5(b implies c), pp.206-209; Deligne credit p.207',
       'latex_sources/EGA_FR/source/source_aligned/ega4-19.tex:938-1073','Deligne\'s nonseparated filtered implication, as an exact clause of the published theorem.'),
      ('E:ega-0IV:19.5.5-a-d','proposition','cite: Grothendieck and Dieudonne (1964), EGA 0_IV19.5.5(a equivalent to d), p.94, under19.5.4',
       'latex_sources/EGA_FR/source/ega4/ega0-19-fr.tex:1919-1941,2105-2142','The finite-conormal polynomial test is equivalent to formal smoothness under the printed residue and preadic hypotheses.'),
      ('E:ega-IV:16.1.5-6','proposition','cite: Grothendieck and Dieudonne (1967), EGA IV16.1.5-6, pp.6-7',
       'latex_sources/EGA_FR/source/ega4/ega4-16-fr.tex:135-190','Immersion neighborhoods and graded normal algebra have the published quasi-coherence and finite-type properties.'),
      ('E:ega-III:4.3.6-unibranch','theorem','cite: Grothendieck and Dieudonne (1961), EGA III4.3.6, pp.132-133; correction in EGA III-2 errata, cumulative p.218',
       'checks/records/ega_audit/VOL_III_D_SCHEMES_meromorphic_audit.md','An analytically integral Noetherian local domain is unibranch; the conclusion survives the corrected inclusion.'),
      ('E:Kleiman1979:projective-line-thickening','counterexample','cite: Steven L. Kleiman (1979), Misconceptions about K_X, p.203, doi:10.5169/seals-50379',
       'checks/records/ega_audit/VOL_III_D_SCHEMES_meromorphic_audit.md','The square-zero thickening of a projective line has a global nonzerodivisor whose restriction can be a zero divisor.'),
      ('E:Kleiman1979:skyscraper-stalk-example','counterexample','cite: Steven L. Kleiman (1979), Misconceptions about K_X, p.204, doi:10.5169/seals-50379',
       'checks/records/ega_audit/VOL_III_D_SCHEMES_meromorphic_audit.md','A dense square-zero skyscraper family obstructs extending a nonzerodivisor of a domain stalk to a regular denominator neighborhood.'),
    ]
    for eid,kind,cite,opened,summary in outside:
        add_reference(eid,kind,cite,'cite: proof at the same published location',cite,summary,also=opened)
        ev='CE-VOL-III-D-02-INPUT-'+eid.removeprefix('E:').replace(':','-')
        kleiman=eid.startswith('E:Kleiman')
        event(ev,eid,MODEL+(', worker /root/ega_audit, this run' if kleiman else ', worker /root/inventory, this run'),
            'used-and-rechecked',
            'Opened exact primary statements and matched the hypotheses/conclusions used in this paper. '+
                ('The cited complete Kleiman page scans were read by the EGA audit worker; the present record preserves that checker and source scope.' if kleiman else 'Known printed clause retained as a cited input, with its explicit parameter identification.'),
            'The cited input supports precisely the specified use. No novelty or independent-re-proof claim is inferred.',
            EGA_AUDIT if kleiman or 'unibranch' in eid else REVIEW+' ; '+SA_AUDIT)
        inv[eid]['your_check']=ev
    for label,dep in [(LABELS[0],outside[0][0]),(LABELS[2],outside[1][0]),(LABELS[3],outside[2][0]),
                      (LABELS[6],outside[3][0]),(LABELS[8],outside[4][0]),(LABELS[9],outside[5][0])]:
        link(STEM+label,'rests_on',dep,'Exact cited input with hypotheses and the used clause specified in the proof; known authorship retained.',resolved[label][1])
    for tag in sorted(all_tags):
        r=TAG_UNITS[tag];eid='E:stacks:tag-'+tag
        cite='cite: The Stacks Project, Tag '+tag+', pinned source a04446e, '+r['label']
        add_reference(eid,'claim' if r['kind']=='definition' else ('counterexample' if r['kind']=='example' else r['kind']),
            cite,'cite: same Stacks unit',cite,'Known Stacks input: '+r['label']+'.',also=f"stacks/source/{r['chapter']}.tex:{r['line']}")
        ev='CE-VOL-III-D-02-STACKS-'+tag
        event(ev,eid,MODEL+', worker /root/inventory, this run','used-and-rechecked',
              'Complete pinned Stacks statement opened and its exact hypotheses and cited clause matched to the current unit. Supporting primary-proof readings by the source auditors remain separately recorded.',
              'No mismatch in this use; source is cited by its existing tag and no replacement unit is produced.',REVIEW)
        inv[eid]['your_check']=ev
        # These are citation homes, not additional printed or reproved units.
        homes.append(dict(eid=eid,consolidates='',relation='same',target_origin='stacks a04446e',target_tag=tag,
            target_label=r['label'],source_file='stacks/source/'+r['chapter']+'.tex',source_lines=r['line'],
            hypothesis_map='Identity: this entry is the known cited Stacks unit itself.',conclusion_map='Identity; the paper uses only the explicitly cited clause and does not replace this source.',
            extends_chapter='',placement_group='',unit_file='',read_at=REVIEW,status='cited exact source',recorded_by=BY,date=DATE))

    refutations=[
      ('E:ega-IV:19.5.6-ii',LABELS[0],'The claim that absence of degree-zero components suffices is false; the homogeneous and separated-quotient repairs are distinct true statements.'),
      ('E:ega-III:4.3.6',LABELS[8],'Only the displayed fraction-field equality is refuted. The natural inclusion and the analytically-integral implies unibranch conclusion remain true; EGA itself published this correction.'),
      ('E:ega-IV:20.1.3-sections',LABELS[9],'The unrestricted sectionwise nonzerodivisor assignment need not restrict. The replacement uses all-open or stalkwise regularity; Kleiman supplies the published counterexample.'),
      ('E:ega-IV:20.1.3-stalks',LABELS[10],'The unrestricted stalk equality is refuted by the specified non-Noetherian example. The locally Noetherian theorem is not refuted.'),
      ('E:ega-IV:21.2.9',LABELS[12],'Only the reciprocal coefficient formula is refuted. Multiplication by the local generator is correct, and the canonical section still has divisor D.'),
    ]
    for old,label,mapping in refutations:
        src=original[old]
        add_reference(old,src['kind'],src['statement_at'],src['proof_at'],src['provenance'],mapping)
        link(STEM+label,'refutes',old,mapping,'read: '+resolved[label][0]+' ; '+src['statement_at']+' ; '+REVIEW,STEM+label)
        eid='CE-VOL-III-D-02-REFUTES-'+str(NUM[label]).zfill(2)
        event(eid,old,MODEL+', worker /root/inventory, this run','refuted',mapping,
              'The specified false clause has the explicit counterexample/correction '+STEM+label+'. True companion clauses remain credited and are not labelled false.',REVIEW)
        inv[old].update(paper=PAPER,printed_label=label,state='specified claim or formula refuted; scope recorded',your_check=eid,
                       check_outcome=mapping,merged_into='',same_as='')

    # Import actual current worker checks. Their types and scopes are not upgraded.
    for r in rows(OUT/'checks/records/sa23_audit/VOL_III_D_SCHEMES_SA23_D_checks.tsv'):
        event(r['event_id'],r['statement_id'],r['who'],'targeted-proof-check',r['source']+' ; '+r['limitation'],r['outcome'],r['evidence'])
    for j,r in enumerate(rows(OUT/'checks/records/ega_audit/VOL_III_D_SCHEMES_CHECKS_meromorphic.tsv'),1):
        event(f'CE-VOL-III-D-02-EGA-AUDIT-{j:02d}',r['eid'],r['who'],r['type'],r['scope'],r['found'],r['record_at'])
    for r in rows(OUT/'checks/records/ega_audit/VOL_III_D_SCHEMES_CHECKS_D6_independent.tsv'):
        event('CE-VOL-III-D-02-SOURCE-D6-INDEPENDENT',r['eid'],r['who'],r['type'],r['scope'],r['found'],r['record_at'])

    # Historical check rows retain their original who/date/type/scope/record_at.
    relevant=set(SOURCE_IDS.values())|{r[0] for r in refutations}|{'E:stacks:tag-'+t for t in all_tags}
    for old in relevant:
        idx['CHECKS.tsv'].extend(checks_by.get(old,[]))

    # Documentary records are addressed only to the extent actually covered.
    documentary={
      'C-SA23-ega-046':(' ; '.join(LABELS[9:14]),'Local denominator, stalk, pullback and coefficient corrections covered. The separate global-meromorphic-sections fraction-ring claim is not closed merely by these clauses. No blanket downstream audit or equality of this dossier narrative with one theorem.','Le Dung Trang; Kleiman counterexamples separately credited.'),
      'C-SA23-ega-049':(LABELS[0],'Only the positive-inhomogeneous regularity counterexample is covered here. Permutation, generator invariance, fpqc descent and composition remain separate source claims and publication gates.','Grothendieck or unattributed working hand; Berthelot and SGA6 VII require separate credit/comparison.'),
      'C-SA23-ega-050':(LABELS[1],'Both arbitrary-subquotient objections are covered with explicit witnesses and the finite-module Krull-intersection repair. This source narrative is not merged as an identical theorem.','Pierre Deligne, cote 23 scans 056 and 058.'),
      'C-SA23-ega-051':(LABELS[6]+' ; '+LABELS[7],'Final immersion statement and the finite-kernel question are separated. The nonimmersion criticism does not refute the final published theorem.','Pierre Deligne, 15 December 1966, cote 23 scans 056-057.'),
      'CL-SA12-675':(LABELS[2],'Forward nonseparated implication covered and credited to Deligne; the separate converse-failure clause is not silently certified by that implication. Preserve canceled cote33/047 witness and cote23/059 proof witness.','EGA IV19.5.5; Deligne credit p.207; lower SA12 source identity retained.'),
      'C-SA23-ega-061':(LABELS[4]+' ; '+LABELS[5]+' ; '+LABELS[8],'Sign, torsion differential and completion clauses covered. The 0_IV19.4.6-7 proof-simplification suggestions, integrality claim and locality correction remain distinct and are not closed by these results.','Pierre Deligne, cote 23 scans 064-065; published EGA errata separately credited.'),
    }
    for tail,(labels,scope,credit) in documentary.items():
        eid='E:DOSSIER_EGA_SGA:'+tail
        if eid in inv:
            inv[eid].update(paper=PAPER,printed_label=labels,merged_into='',same_as='',state='specified clauses addressed; broader source scope retained',
                 your_check=REVIEW,check_outcome=scope,credited_to=credit)
            note='Paper II clause map: '+scope
            if note not in inv[eid]['notes']:inv[eid]['notes']+=' ; '+note

    for qid,question,area,obj in [
        (Q_ALG,'Which precise hypotheses and conventions validate the EGA assertions on regularity, differentials, immersions and completion, and which stated clauses fail?', 'Q:area-algebra','O:filtered-modules ; O:conormal-modules ; O:formal-completion'),
        (Q_MER,'Which neighborhood denominator condition yields correct meromorphic and Cartier constructions, and why can global sections or isolated stalks fail the unrestricted claims?', 'Q:area-algebraic-geometry','O:meromorphic-denominator-sheaf ; O:cartier-divisors-ringed-spaces')]:
        idx['QUESTIONS.tsv'].append(dict(qid=qid,question=question,parent=area,objects=obj,asked_at=PAPER+':70-93',recorded_by=BY,date=DATE))
    idx['OBJECTS.tsv'] += [
        dict(oid='O:meromorphic-denominator-sheaf',name='Locally regular denominators and meromorphic-function sheaf on a ringed space',also_written_as='S(O_X) ; S_X ; M_X ; K_X in Stacks ; locally regular section ; meromorphic stalk',defined_at=resolved[LABELS[9]][0],recorded_by=BY,date=DATE),
        dict(oid='O:cartier-divisors-ringed-spaces',name='Cartier divisors and invertible fractional ideals on ringed spaces',also_written_as='M_X^times/O_X^times ; div(g) ; O_X(D) ; invertible fractional ideal ; canonical section s_D',defined_at=resolved[LABELS[11]][0],recorded_by=BY,date=DATE),
    ]
    link(STEM+LABELS[0],'partly_settles',Q_ALG,'Settles the exact positive-degree versus homogeneous regularity claim and its stated sufficient repair, not a classification of all possible hypotheses.',resolved[LABELS[0]][0])
    link(STEM+LABELS[11],'partly_settles',Q_MER,'Establishes the corrected sheaf-level unit, pullback and positivity formulas with the exact denominator convention; the examples separately demonstrate unrestricted failures.',resolved[LABELS[11]][0])
    for f,schema in SCHEMAS.items():
        fields=schema.split();key={'LINKS.tsv':['a','kind','b'],'CHECKS.tsv':['eid','date','who','type','scope'],'TODO.tsv':['action','target']}.get(f,[fields[0]])
        upsert(OUT/'INDEX_STAGING'/f,fields,idx[f],key)
    upsert(OUT/'VOL_III_D_SCHEMES_inventory.tsv',inv_fields,list(inv.values()),['item_id'])
    upsert(OUT/'CHECK_EVENTS.tsv',EVENT_FIELDS,events,['event_id'])
    upsert(OUT/'VOL_III_D_SCHEMES_STACKS_HOMES.tsv',HOME_FIELDS,homes,['eid'])
    upsert(OUT/'CROSSWALK.tsv',CROSS_FIELDS,cross,['eid'])
    path=OUT/'stacks_units/RECORDS.jsonl'
    existing={r['renders']:r for r in (json.loads(x) for x in path.read_text().splitlines())}
    existing.update({r['renders']:r for r in units})
    path.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in existing.values()))
    # Working-only harness gives external references their already assigned tags.
    wd=ROOT/'work/unit_checks/paper02';wd.mkdir(parents=True,exist_ok=True)
    reference_defs='\n'.join(r'\expandafter\def\csname r@'+TAG_UNITS[t]['label']+r'\endcsname{{'+t+r'}{0}{}{}{}}' for t in sorted(all_tags))
    assembly=r'''% Original unit verification harness, CC0-1.0.
\documentclass[11pt]{article}
\usepackage[T1]{fontenc}
\usepackage{lmodern,amsmath,amssymb,amsthm,mathrsfs}
\usepackage[margin=27mm]{geometry}
\usepackage{hyperref}
\newtheorem{theorem}{Theorem}
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{proposition}[theorem]{Proposition}
\theoremstyle{definition}
\newtheorem{example}[theorem]{Example}
\setlength{\emergencystretch}{2em}
\makeatletter
'''+reference_defs+r'''
\makeatother
\begin{document}
\section*{EGA algebraic and meromorphic corrections}
'''+''.join('\\input{'+str(OUT/r['unit_file'])+'}\n' for r in units)+r'''
\bibliographystyle{plain}
\bibliography{'''+str(OUT/'papers/02_ega_corrections/VOL_III_D_SCHEMES_02_references')+r'''}
\end{document}
'''
    (wd/'verify_paper02_units.tex').write_text(assembly)
    (OUT/'checks/stacks_units/PAPER02_UNIT_ORDER.txt').write_text('\n'.join(r['unit_file'] for r in units)+'\n')
    for r in units:
        s=(OUT/r['unit_file']).read_text()
        assert s.count('\\label{')==1 and s.count('\\begin{proof}')==1
        assert 'Theorem~A' not in s and 'Theorem A' not in s
        assert not re.search(r'\\(?:OO|MM|SSreg|Spec|gr|Frac|Sym|divisor)(?![A-Za-z])',s)
    assert len(cross)==14 and len({r['eid'] for r in cross})==14
    for r in homes:
        if r['relation']=='none':assert not any(r[k] for k in ['target_origin','target_tag','target_label','source_file','source_lines'])
    summary=dict(paper=PAPER,paper_sha256=hashlib.sha256(TEXT.encode()).hexdigest(),printed_results=14,units=14,
        exact_source_same_links=sum(r[3]=='same' for r in DATA),sharpened_source_statements=['SA23-D-13','SA23-D-16'],
        standalone_source_proof_clause_examples=1,clause_scoped_refutations=len(refutations),
        actual_current_events_added=len(events),historical_check_rows_imported=sum(len(checks_by.get(x,[])) for x in relevant),
        cited_stacks_tags=sorted(all_tags),root_inventory_rows=len(inv),
        current_source_ledger_identities=sum(eid in original for eid in inv),
        current_printed_identities=sum(eid.startswith(STEM) for eid in inv),
        current_added_literature_identities=sum(eid not in original and not eid.startswith(STEM) for eid in inv),
        working_unit_harness=str(wd/'verify_paper02_units.tex'))
    (OUT/'checks/records/inventory_work/VOL_III_D_SCHEMES_second_paper_record_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2))


if __name__=='__main__':
    build()

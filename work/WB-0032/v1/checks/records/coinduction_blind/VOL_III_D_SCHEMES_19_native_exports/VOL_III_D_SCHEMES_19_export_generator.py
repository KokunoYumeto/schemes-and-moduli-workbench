#!/usr/bin/env python3
"""Stage the 22 standalone XIX units; never write central accepted data.

The two source snapshots and every generated file live beside this script.
No permanent tags are minted. Every context is repeated in each unit, all
equation anchors are namespaced, and proof dependencies form a DAG.
"""
from pathlib import Path
import csv
import hashlib
import json
import re
import textwrap

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[3]
SOURCE = OUT / 'source_V3.tex'
BIB = OUT / 'source_V2.bib'
EXPECTED = 'f69fa49d2171bd4457001b45a4821950c5a0cdd42b67a8cea4962afc59528471'
EXPECTED_BIB = '85662ccea791abdde3acee005087272b43106576abbd28b8d0067b66645aff93'
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(SOURCE) == EXPECTED
assert sha(BIB) == EXPECTED_BIB
s = SOURCE.read_text()
NATIVE = OUT / 'native' / 'sites-cohomology'
NATIVE.mkdir(parents=True, exist_ok=True)
BUILD = OUT / 'verification'
BUILD.mkdir(exist_ok=True)
SCOPE_SOURCE = OUT / 'source_unit_outline_V3.tsv'
SCOPES = {r['label']:r for r in csv.DictReader(SCOPE_SOURCE.open(),delimiter='\t')}
assert len(SCOPES)==22
assert all(r['source_tex_sha256']==EXPECTED for r in SCOPES.values())

LABEL = {
 'theorem-coinduction':'theorem-equivariant-coinduction',
 'theorem-ordinary':'theorem-equivariant-ordinary-Hom',
 'theorem-mixed':'theorem-equivariant-mixed-Hom',
 'theorem-images':'theorem-equivariant-bounded-images',
 'theorem-actions':'theorem-equivariant-slice-actions',
 'lemma-exact-nerves':'lemma-equivariant-exact-nerves',
 'lemma-coinduction':'lemma-equivariant-coinduction',
 'lemma-injectives':'lemma-equivariant-injectives',
 'lemma-contraction':'lemma-equivariant-contraction',
 'example-point':'example-equivariant-contractions',
 'lemma-evaluation-adjoints':'lemma-equivariant-evaluation-adjoints',
 'proposition-first-resolution':'proposition-equivariant-first-resolution',
 'proposition-second-resolution':'proposition-equivariant-second-resolution',
 'corollary-Ext':'lemma-equivariant-relative-Ext',
 'lemma-relative-comparison':'lemma-equivariant-relative-comparison',
 'lemma-derived-limit':'lemma-equivariant-derived-limit',
 'lemma-mixed-model':'lemma-equivariant-mixed-model',
 'proposition-mixed-bounded':'proposition-equivariant-mixed-bounded',
 'lemma-telescope':'lemma-equivariant-telescope',
 'proposition-unbounded-first':'proposition-equivariant-unbounded-first',
 'lemma-essential-image':'lemma-equivariant-essential-image',
 'lemma-slice-mates':'lemma-equivariant-slice-mates',
}
KEY = {x: x.split('-',1)[1] for x in LABEL}
KEY['theorem-coinduction']='coinduction-main'
KEY['lemma-coinduction']='coinduction-evaluation'
DEP = {
 'theorem-coinduction':['lemma-coinduction','lemma-injectives','lemma-contraction'],
 'theorem-ordinary':['proposition-unbounded-first','corollary-Ext','lemma-exact-nerves'],
 'theorem-mixed':['proposition-unbounded-first','lemma-derived-limit','lemma-mixed-model','lemma-injectives'],
 'theorem-images':['lemma-essential-image','lemma-exact-nerves','theorem-ordinary'],
 'theorem-actions':['lemma-slice-mates','lemma-injectives','theorem-ordinary','theorem-mixed','theorem-images'],
 'lemma-exact-nerves':[],
 'lemma-coinduction':[],
 'lemma-injectives':['lemma-coinduction'],
 'lemma-contraction':['lemma-coinduction','lemma-injectives'],
 'example-point':['lemma-coinduction'],
 'lemma-evaluation-adjoints':[],
 'proposition-first-resolution':['lemma-evaluation-adjoints','lemma-injectives'],
 'proposition-second-resolution':['lemma-evaluation-adjoints','lemma-injectives'],
 'corollary-Ext':['proposition-first-resolution','proposition-second-resolution','lemma-contraction'],
 'lemma-relative-comparison':[],
 'lemma-derived-limit':[],
 'lemma-mixed-model':['lemma-evaluation-adjoints','lemma-injectives'],
 'proposition-mixed-bounded':['lemma-contraction','lemma-derived-limit','lemma-mixed-model'],
 'lemma-telescope':['lemma-exact-nerves','lemma-mixed-model'],
 'proposition-unbounded-first':['lemma-telescope','lemma-relative-comparison','corollary-Ext','lemma-mixed-model','lemma-derived-limit','proposition-mixed-bounded'],
 'lemma-essential-image':[],
 'lemma-slice-mates':[],
}

def between(a,b):
    start=s.index(a)
    return s[start:s.index(b,start)].strip()

def eq(label):
    k=s.index('\\label{'+label+'}')
    j=s.rfind('\\begin{',0,k)
    env=re.match(r'\\begin\{([^}]+)\}',s[j:])[1]
    assert env in {'equation','align'}
    end=s.index('\\end{'+env+'}',k)+len('\\end{'+env+'}')
    return s[j:end]

def loc(start,end):
    return f"papers/19_equivariant_cohomology/VOL_III_D_SCHEMES_19_equivariant_cohomology.tex:{s.count(chr(10),0,start)+1}-{s.count(chr(10),0,end)+1}"

M={}
for m in re.finditer(r'\\begin\{(maintheorem|lemma|proposition|corollary|example)\}(?:\[([^\]]*)\])?\s*\\label\{([^}]+)\}',s):
    e=s.index('\\end{'+m[1]+'}',m.end())
    M[m[3]]={'kind':'theorem' if m[1]=='maintheorem' else ('lemma' if m[1]=='corollary' else m[1]),
             'paper_kind':m[1], 'title':m[2] or '', 'body':s[m.end():e].strip(),
             'start':m.start(),'end':e+len('\\end{'+m[1]+'}')}
assert set(M)==set(LABEL)==set(DEP) and len(M)==22
PROOFS=[]
for m in re.finditer(r'\\begin\{proof\}(?:\[([^\]]*)\])?',s):
    e=s.index('\\end{proof}',m.end())
    PROOFS.append({'caption':m[1] or '', 'start':m.start(), 'end':e+len('\\end{proof}'), 'body':s[m.end():e].strip()})
P={}; PLOC={}
for l,r in M.items():
    if r['kind']=='example':
        P[l]=r['body'];PLOC[l]=loc(r['start'],r['end'])
    elif r['kind']!='theorem':
        p=next(p for p in PROOFS if p['start']>=r['end'])
        P[l]=p['body'];PLOC[l]=loc(p['start'],p['end'])
for l in ('theorem-coinduction','theorem-images','theorem-actions'):
    p=next(p for p in PROOFS if l in p['caption'])
    P[l]=p['body'];PLOC[l]=loc(p['start'],p['end'])
joint=next(p for p in PROOFS if 'theorem-ordinary' in p['caption'])
cut=joint['body'].index('The mixed isomorphism')
P['theorem-ordinary']=joint['body'][:cut].strip()
P['theorem-mixed']=joint['body'][cut:].strip()
PLOC['theorem-ordinary']=PLOC['theorem-mixed']=loc(joint['start'],joint['end'])

BASE=between('All topoi are Grothendieck topoi in a fixed universe.',r'\subsection{The statements}')
BASE=BASE.replace('It is not a hypothesis of Theorems~A--D.',
                  'The two-sided condition is not part of the one-sided condition.')
BASE=BASE.replace('Our additional hypothesis is','Define condition \\textup{(I)} by')
BASE=BASE.replace(r'\tag{I}','')
CDEF=between('For $M,F\\in\\A$, define a cosimplicial abelian group by',r'\begin{maintheorem}[Coinduction')
SIGNS=between('Complexes are cohomological.',r'\begin{maintheorem}[Both ordinary')
MIX=between('For a complex $A\'$',r'\begin{maintheorem}[Mixed derived Hom]')
MIX=MIX[:MIX.index('The independence and invariance')].rstrip()
DELTA=r'''Let $\Delta$ be the category of nonempty finite ordered sets
$[n]=\{0,\ldots,n\}$ and order-preserving maps. Its coface
$\delta^i:[n-1]\to[n]$ omits $i$. All index categories are small
in a fixed universe. Write $\Ab$ for abelian groups.'''
TOTAL=r'''For a cosimplicial complex $G^{a,n}$, let
$\delta=\sum_i(-1)^id^i$ and use the product total complex
'''+eq('eq-product-total')
MODEL=r'''For a complex $E$ in $\A$ and a bounded-below complex $I$
of injective objects in $\A$, define
'''+eq('eq-G')+'\n'+TOTAL
ORD=r'''For an exact functor $\Phi$ between the categories below, the
canonical derived Hom comparison is represented, using a
bounded-below injective representative $I$ of $F$ and an injective
replacement $\Phi I\to J$, by
'''+eq('eq-canonical-ordinary')+r'''
In particular the two nerve comparisons are the maps
'''+eq('eq-chi-first').replace(r'\xrightarrow{\sim}',r'\longrightarrow')
KAPPA=r'''For $E\in D(\A)$ and $F\in D^+(\A)$, with $I$ a
bounded-below injective representative of $F$, the mixed
comparison denotes the canonical augmentation
'''+eq('eq-kappa').replace(r'\xrightarrow{\sim}',r'\longrightarrow')+r'''
on the internal Hom model it places an equivariant family in
cosimplicial degree zero and zero in the other degrees.
The symbol $\Rlim_\Delta$ denotes the unbounded right-derived
limit in $\operatorname{Fun}(\Delta,\Ab)$, not a limit of Ext groups.'''
COIND=r'''For $J\in\A_0$ set $V=s_*t^*J$ and let
$\epsilon:s^*V\to t^*J$ be the adjunction counit. For an edge
$(i,j)$, write $\epsilon_{ij}$ for its pullback. The action
characterization considered here is
'''+eq('eq-epsilon-action')
EVAL=r'''Write $r_n$ and $r_n^{\mathrm o}$ for evaluation in the two
total module categories. The explicit functors denoted by
$r_{n!}$ and $r_{n*}^{\mathrm o}$ are
'''+eq('eq-eval-left')

ST={l:r['body'] for l,r in M.items()}
for l in ('theorem-mixed','theorem-images','proposition-mixed-bounded'):
    ST[l]=re.sub(r'Under the hypotheses of Theorem~\\ref\{theorem-ordinary\},?',
      lambda m:'Assume that $X$ is good, one-sided, and satisfies condition \\textup{(I)}.',ST[l])
ST['example-point']=r'''In the constant simplicial topos of sets with a fixed
ring $R$, the augmented mixed cochain complex for $H=\Hom_R(M,J)$
is $H\xrightarrow{1}H\xrightarrow{0}H\xrightarrow{1}H\to\cdots$,
starting in degree $-1$. It is contracted by $h^n=(-1)^n$,
but this example does not detect the odd homotopy signs.

For the internal category $0\to1$ in sets, use the slice topoi
over its nerve and the constant ring $\Z$. For
$M=(\Z\xrightarrow{1}\Z)$ and the underlying family $J=(0,\Z)$,
one has $QJ=(\Z\xrightarrow{1}\Z)$. With objects ordered as
$(0,1)$ and arrows as $(\id_0,0\to1,\id_1)$,
\[
C^0=\Z^2,\quad C^1=\Z^3,\quad
\delta^0(x,y)=(0,y-x,0),\quad \eta(z)=(z,z).
\]
The transported contraction has
$h^0(x,y)=y$ and $h^1(a,b,c)=(-b,-c)$. Removing the latter
minus sign fails the contraction identity at $(1,0)$.
In degree two, ordered as $(000,001,011,111)$,
$\delta^1(a,b,c)=(a,a,c,c)$ and
$h^2(z_{000},z_{001},z_{011},z_{111})=(z_{001},z_{011},z_{111})$;
these also satisfy the contraction identity in degree one.'''
P['example-point']='Use the coinduction of Lemma~\\ref{lemma-coinduction}.\n'+P['example-point']
ST['lemma-essential-image']='Let $\\A$ and $\\mathcal D$ be abelian categories.\n'+ST['lemma-essential-image']
old=r'''For precision about the connecting
sign, represent $\widetilde\delta$
by a cochain map after an injective
replacement of its target if needed.
Then'''
new=r'''For precision about the connecting sign, represent
$\widetilde\delta$ by a roof of bounded complexes
$C\xleftarrow{q}C'\xrightarrow{g}A[1]$, where $q$ is a
quasi-isomorphism. Replace $C$ by $C'$ and write
$\widetilde\delta$ for $g$. At the end identify $C'$ with the
original $C$ using $q$; the resulting connecting morphism is
$gq^{-1}$, the original $\widetilde\delta$. This use of a roof
requires no enough-injectives hypothesis. Then'''
if old in P['lemma-essential-image']:
    P['lemma-essential-image']=P['lemma-essential-image'].replace(old,new)
else:
    # V3 already states the correct bounded-roof replacement; retain it.
    assert "quasi-isomorphic bounded complex" in P['lemma-essential-image'] or 'bounded roof' in P['lemma-essential-image']
P['lemma-derived-limit']=re.sub(
 r'Appending \$m\$, with the\s+sign in\s+\\eqref\{eq-P-contraction\} and coefficient \$\\Z\$,\s+contracts it\.',lambda m:r'''Append $m$ to a string and multiply in chain degree $n$
by $(-1)^{n+1}$, including the section in augmented degree $-1$.
Deleting the appended vertex gives the identity, and every
other deletion cancels the appended boundary. This contracts
the augmented complex.''',P['lemma-derived-limit'])
assert 'eq-P-contraction' not in P['lemma-derived-limit']

# State every slice-action consequence explicitly instead of relying on
# the printed shorthand "Theorems B--D apply".
ST['theorem-actions']=ST['theorem-actions'][:ST['theorem-actions'].index('Theorems~')]+r'''
No flatness or smoothness of $G$ is required. For the resulting
equivariant and total module categories, all $E\in D(\A)$ and
$F\in D^+(\A)$ have canonical isomorphisms
\[
\RHom_{\A}(E,F)\simeq\RHom_{\B}(NE,NF),\qquad
\RHom_{\A}(E,F)\simeq
\RHom_{\B^{\mathrm o}}(N^{\mathrm o}E,N^{\mathrm o}F),
\]
and $\kappa$ in the preceding definition is an isomorphism.
It has the displayed product model $G$ with a bounded-below
injective representative $I$ of $F$ and the stated degree-zero
augmentation. For a module $M$ and injective $I\in\A$,
both positive Ext groups from $NM$ to $NI$ and from $N^{\mathrm o}M$
to $N^{\mathrm o}I$ vanish, with degree zero $\Hom_{\A}(M,I)$.
Both nerves are fully faithful on $D^+(\A)$ and $D^b(\A)$.
For modules $M,F$, there is a natural convergent sequence
'''+eq('eq-spectral')+r'''
with first differential $(-1)^q\sum_i(-1)^i(d^i)_*$, using the
endpoint action cofaces defined above. The bounded essential
image of either nerve consists exactly of those bounded objects
whose cohomology objects are in its abelian essential image.
These assertions concern modules on the specified slices and
make no identification with a separately defined quasi-coherent
or constructible derived category.'''

CONTEXT={}
for l in M:
    if l in {'lemma-relative-comparison','lemma-essential-image'}:
        CONTEXT[l]=SIGNS
    elif l=='lemma-derived-limit':
        CONTEXT[l]=DELTA+'\n\n'+SIGNS+'\n\n'+TOTAL
    else:
        CONTEXT[l]=BASE+'\n\n'+CDEF+'\n\n'+SIGNS

one_sided={'lemma-coinduction','lemma-injectives','lemma-contraction'}
good_only={'lemma-evaluation-adjoints'}
good_one={'lemma-telescope','lemma-mixed-model','proposition-first-resolution'}
full={'proposition-second-resolution','corollary-Ext','proposition-unbounded-first'}
for l in one_sided:
    CONTEXT[l]+='\n\nFor this assertion assume the one-sided base-change axiom.\n'
for l in good_only:
    CONTEXT[l]+='\n\nFor this assertion assume that $X$ is good.\n'
for l in good_one:
    CONTEXT[l]+='\n\nAssume that $X$ is good and one-sided. Condition \\textup{(I)} is used only in the clauses which explicitly require it.\n'
for l in full:
    CONTEXT[l]+='\n\nAssume that $X$ is good, one-sided, and satisfies condition \\textup{(I)}.\n'
CONTEXT['lemma-coinduction']+='\n\n'+COIND
for l in ('lemma-injectives','lemma-contraction'):
    CONTEXT[l]+=r'''
Write $Q$ for the right adjoint of $U$ constructed in
Lemma~\ref{lemma-coinduction}, with $UQJ=s_*t^*J$,
$\epsilon:s^*UQJ\to t^*J$, and $\rho=\sigma^*\epsilon$.
'''+COIND
for l in ('proposition-first-resolution','proposition-second-resolution'):
    CONTEXT[l]+='\n\n'+EVAL
complex_units={'theorem-ordinary','theorem-mixed','theorem-images','theorem-actions','lemma-mixed-model','proposition-mixed-bounded','lemma-telescope','proposition-unbounded-first'}
for l in complex_units:
    CONTEXT[l]+='\n\n'+MIX
    if l!='theorem-mixed':CONTEXT[l]+='\n\n'+MODEL
    if l not in {'theorem-ordinary'}:CONTEXT[l]+='\n\n'+ORD
    if l!='theorem-mixed':CONTEXT[l]+='\n\n'+KAPPA
CONTEXT['theorem-ordinary']+='\n\n'+ORD.split('In particular the two nerve comparisons')[0].rstrip()

# In the arbitrary-input proposition the old references to the three main
# equations are definitions of maps, not dependencies on the main theorems.
# Every one of those equations is now supplied in its own context.
P['theorem-ordinary']+='\n\nThe exactness of the nerves used here is Lemma~\\ref{lemma-exact-nerves}.'
P['theorem-actions']=P['theorem-actions'].replace(
 r'''Theorems~\ref{theorem-ordinary}--
\ref{theorem-images}''',
 r'''Theorems~\ref{theorem-ordinary}, \ref{theorem-mixed}, and
\ref{theorem-images}''')

STACKS={
 '015Z':('Homology','lemma','homology-lemma-adjoint-preserve-injectives'),
 '064B':('Derived Categories','lemma','derived-lemma-morphisms-from-projective-complex'),
 '070J':('Derived Categories','lemma','derived-lemma-bounded-below-injectives-K-injective'),
 '0949':('Derived Categories','lemma','derived-lemma-colim-hocolim'),
 '07KC':('Derived Categories','lemma','derived-lemma-products'),
 '03DI':('Modules on Sites','lemma','sites-modules-lemma-extension-by-zero'),
 '03DJ':('Modules on Sites','lemma','sites-modules-lemma-extension-by-zero-exact'),
}
def tagref(tag):
    name,kind,label=STACKS[tag]
    return name+', '+kind.capitalize()+'~\\ref{'+label+'}'
def tags(t):
    t=t.replace('Stacks Tags~03DI--03DJ',
      'Modules on Sites, Lemmas~\\ref{'+STACKS['03DI'][2]+'} and~\\ref{'+STACKS['03DJ'][2]+'}')
    return re.sub(r'(?:Stacks(?: Project)?\s+)?Tag~([0-9A-Z]{4})',lambda m:tagref(m[1]),t)

def closure(l,trail=()):
    assert l not in trail,('cycle',trail,l)
    result=[]
    for d in DEP[l]:
        for x in closure(d,trail+(l,)):
            if x not in result:result.append(x)
    return result+[l]
ORDER=[]
for l in M:
    for x in closure(l):
        if x not in ORDER:ORDER.append(x)

RAW={};PARTS={}
for l,r in M.items():
    pre,body,proof=map(tags,(CONTEXT[l],ST[l],P[l]))
    PARTS[l]={'context':pre,'statement':body,'proof':proof}
    RAW[l]=f'\\begin{{{r["kind"]}}}\n\\label{{{LABEL[l]}}}\n'+pre+'\n\n'+body+f'\n\\end{{{r["kind"]}}}\n\n\\begin{{proof}}\n'+proof+'\n\\end{proof}\n'

DEFS={l:set(re.findall(r'\\label\{(eq-[^}]+)\}',t)) for l,t in RAW.items()}
for l,t in RAW.items():
    defs=re.findall(r'\\label\{([^}]+)\}',t)
    assert len(defs)==len(set(defs)),('duplicate before namespace',l,[x for x in defs if defs.count(x)>1])
def equation_name(l,old):
    return 'equation-equivariant-'+KEY[l]+'-'+old.removeprefix('eq-').removeprefix('equivariant-')
EXTERNAL={x[2] for x in STACKS.values()}
def resolve(l,ref):
    if ref.startswith('eq-'):
        if ref in DEFS[l]:return equation_name(l,ref)
        owners=[d for d in reversed(closure(l)[:-1]) if ref in DEFS[d]]
        if owners:return equation_name(owners[0],ref)
        raise ValueError(('unresolved equation',l,ref))
    if ref in LABEL:return LABEL[ref]
    if ref in EXTERNAL:return ref
    raise ValueError(('unresolved reference',l,ref))

MACROS={
 'A':r'\mathcal{A}', 'B':r'\mathcal{B}', 'C':r'\mathcal{C}', 'T':r'\mathcal{T}',
 'Z':r'\mathbf{Z}', 'Ab':r'\mathbf{Ab}', 'Mod':r'\operatorname{Mod}',
 'Hom':r'\operatorname{Hom}', 'Ext':r'\operatorname{Ext}', 'RHom':r'{R\operatorname{Hom}}',
 'Tot':r'\operatorname{Tot}', 'Cone':r'\operatorname{Cone}',
 'colim':r'\operatorname*{colim}', 'hocolim':r'\operatorname*{hocolim}',
 'holim':r'\operatorname*{holim}', 'Rlim':r'{R\!\varprojlim}', 'id':r'\mathrm{id}',
}
def native_style(t):
    t=t.replace(r'\underline\Z',r'\underline{\Z}')
    t=re.sub(r'\\('+('|'.join(sorted(MACROS,key=len,reverse=True)))+r')(?![A-Za-z])',lambda m:MACROS[m[1]],t)
    t=re.sub(r'Corollary~(?=\\ref\{lemma-equivariant-relative-Ext\})','Lemma~',t)
    t=re.sub(r'(\\begin\{(?:equation|align)\})\\label',r'\1\n\\label',t)
    t=re.sub(r'(?<!\n)(\\label\{[^}]+\})',r'\n\1',t)
    t=re.sub(r'(\\label\{[^}]+\})(\\\\)',r'\1\n\2',t)
    t=re.sub(r'(\\eqref\{[^}]+\}--)(\\eqref)',r'\1%\n\2',t)
    t=re.sub(r'(\\(?:longrightarrow|simeq)|\\xrightarrow\{\\sim\})(\{R)',r'\1 \2',t)
    t=re.sub(r'(?m)^\s+(\\(?:begin|end|label)\{)',r'\1',t)
    out=[]
    for line in t.splitlines():
        if len(line)>79 and not line.startswith('%'):
            out.extend(textwrap.wrap(line,width=79,break_long_words=False,break_on_hyphens=False))
        else:out.append(line)
    return '\n'.join(out)+'\n'

UNITS=[]; REFS=[]
for l in ORDER:
    t=RAW[l]
    for part,part_text in PARTS[l].items():
        for command,ref in re.findall(r'\\(eqref|ref)\{([^}]+)\}',part_text):
            dest=resolve(l,ref)
            if ref in LABEL:
                role='native-proof-dependency' if part=='proof' else 'contextual-pointer'
                if role=='native-proof-dependency':assert ref in closure(l)[:-1],('undeclared proof edge',l,ref)
            elif ref in EXTERNAL:role='external-proof-input' if part=='proof' else 'external-context'
            elif ref in DEFS[l]:role='local-definition-or-equation'
            else:role='prerequisite-equation'
            REFS.append({'paper_label':l,'part':part,'source_reference':ref,'native_reference':dest,'classification':role})
    t=re.sub(r'\\label\{(eq-[^}]+)\}',lambda m:'\\label{'+equation_name(l,m[1])+'}',t)
    t=re.sub(r'\\(eqref|ref)\{([^}]+)\}',lambda m:'\\'+m[1]+'{'+resolve(l,m[2])+'}',t)
    t=native_style(t)
    content='% AI-produced original exposition; CC0-1.0.\n% Stacks statements and proofs are cited, not copied.\n'+t
    p=NATIVE/(LABEL[l]+'.tex');p.write_text(content)
    refset=set(re.findall(r'\\(?:ref|eqref)\{([^}]+)\}',content))
    uses=[tag for tag,x in STACKS.items() if x[2] in refset]
    UNITS.append({'paper_label':l,'native_label':LABEL[l],'kind':M[l]['kind'],'paper_kind':M[l]['paper_kind'],
      'title':M[l]['title'],'eid':'E:VOL_III_D_SCHEMES:'+l,'extends_chapter':'sites-cohomology',
      'staged_file':str(p.relative_to(OUT)),'unit_file':'stacks_units/sites-cohomology/'+p.name,
      'statement_at':loc(M[l]['start'],M[l]['end']),'proof_at':PLOC[l],
      'full_hypothesis_scope':SCOPES[l]['full_hypothesis_scope'],
      'credit':SCOPES[l]['credit'],
      'native_proof_dependencies':[LABEL[x] for x in DEP[l]],
      'external_proof_inputs':['stacks:'+x for x in uses],
      'contextual_unit_pointers':sorted({r['native_reference'] for r in REFS if r['paper_label']==l and r['classification']=='contextual-pointer'}),
      'unit_sha256':sha(p),'paper_sha256':EXPECTED,'bibliography_sha256':EXPECTED_BIB,
      'whole_stacks_relation':'none','same_as':'','permanent_tag':'',
      'native_adaptations':(['corollary exported as lemma'] if l=='corollary-Ext' else [])+
         (['example statement separated from complete calculation in proof'] if l=='example-point' else [])+
         (['abstract essential-image proof uses bounded roof, no implicit enough-injectives assumption'] if l=='lemma-essential-image' else [])+
         (['repeated local setup; all equation anchors namespaced; custom macros expanded']),
      'status':'STAGED ONLY; not central accepted record','licence':'CC0-1.0'})

all_labels=[]
for u in UNITS:
    all_labels+=re.findall(r'\\label\{([^}]+)\}',(OUT/u['staged_file']).read_text())
assert len(all_labels)==len(set(all_labels)), 'global anchor collision'
known=set(all_labels)|EXTERNAL
for u in UNITS:
    text=(OUT/u['staged_file']).read_text()
    assert set(re.findall(r'\\(?:ref|eqref)\{([^}]+)\}',text))<=known
    assert len(re.findall(r'\\begin\{proof\}',text))==1
    assert not re.search(r'\\begin\{(?:maintheorem|corollary)\}',text)
    assert not re.search(r'(?:Stacks\s+)?Tags?~[0-9A-Z]{4}',text)
    assert not re.search(r'Under the hypotheses of Theorem|Theorem~[A-E](?![A-Za-z])',text)
    assert '\\ref{'+u['native_label']+'}' not in text
    assert not re.search(r'\\label\{eq-',text)

(OUT/'VOL_III_D_SCHEMES_19_native_mapping.json').write_text(json.dumps(UNITS,indent=2)+'\n')
fields=['paper_label','native_label','kind','eid','extends_chapter','unit_file','statement_at','proof_at','unit_sha256']
with (OUT/'VOL_III_D_SCHEMES_19_native_mapping.tsv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields,delimiter='\t',lineterminator='\n',extrasaction='ignore');w.writeheader();w.writerows(UNITS)
with (OUT/'VOL_III_D_SCHEMES_19_native_references.tsv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(REFS[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(REFS)
(OUT/'VOL_III_D_SCHEMES_19_native_order.json').write_text(json.dumps([LABEL[l] for l in ORDER],indent=2)+'\n')
(NATIVE/'sites-cohomology.bib').write_bytes(BIB.read_bytes())

head=r'''\documentclass[11pt]{article}
\usepackage[T1]{fontenc}
\usepackage{lmodern,microtype}
\usepackage[a4paper,margin=25mm]{geometry}
\usepackage{amsmath,amssymb,amsthm,mathtools}
\usepackage[colorlinks=true]{hyperref}
\setlength{\emergencystretch}{2em}
\newtheorem{theorem}{Theorem}
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{proposition}[theorem]{Proposition}
\newtheorem{example}[theorem]{Example}
\newenvironment{reference}{\par\small\noindent}{\par}
'''
used_external={r['native_reference'] for r in REFS if r['native_reference'] in EXTERNAL}
reverse={v[2]:k for k,v in STACKS.items()}
head+='\\makeatletter\n'+''.join('\\newlabel{'+x+'}{{'+reverse[x]+'}{0}}\n' for x in sorted(used_external))+'\\makeatother\n'
head+='\\begin{document}\n\\title{Paper XIX: standalone native unit verification}\n\\author{}\\date{}\\maketitle\n'
inputs=''.join('\\input{'+str(NATIVE/(LABEL[l]+'.tex'))+'}\n' for l in ORDER)
(BUILD/'verify_paper19_native_units.tex').write_text(head+inputs+'\\end{document}\n')
receipt={'status':'STAGED ONLY; native compile and final review pending','paper_sha256':EXPECTED,
 'bibliography_sha256':EXPECTED_BIB,'unit_count':len(UNITS),'equation_anchor_count':len(all_labels)-22,
 'native_dependency_graph_acyclic':True,'all_references_resolved':True,
 'native_corollary_conversion':{'corollary-Ext':'lemma-equivariant-relative-Ext'},
 'all_examples_have_proofs':True,'central_records_written':False,'central_homes_written':False,
 'existing_accepted_units_written':False,'permanent_tags_minted':False,
 'scope_metadata_sha256':sha(SCOPE_SOURCE),
 'generator_sha256':sha(Path(__file__)),'units':UNITS}
(OUT/'VOL_III_D_SCHEMES_19_native_stage_receipt.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({k:v for k,v in receipt.items() if k!='units'},indent=2))

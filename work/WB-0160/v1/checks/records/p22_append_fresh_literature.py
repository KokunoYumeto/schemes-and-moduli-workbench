"""One-time, prefix-preserving supplement after authorized proof freeze."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
from collections import Counter
import csv, io, json, re, unicodedata
from p22_consolidate_literature import bib_entries

BASE = Path(__file__).resolve().parents[2]
ROOT = BASE / 'audit_work'
BIB = 'AUDIT_WAITING_PAPERS_20261206_references.bib'
RECEIPT = 'records/p22_fresh_literature_supplement.json'
FROZEN_SHA = '6da85d1099800594cf2927597c875adcf75a2750feb21fd215500cc53c2fc3f2'
SOURCES = []

def source(key, kind, author, title, year, url, fields, note, role='audit-only', local=None):
    SOURCES.append(dict(key=key, kind=kind, author=author, title=title, year=year,
                        url=url, fields=fields, note=note, role=role, local=local))

source('picard-fresh-mumford1970', 'book', 'Mumford, David', 'Abelian varieties', '1970',
 'https://djvu.online/file/2tC7xp3dbqGCh',
 {'publisher':'Oxford University Press','series':'Tata Institute of Fundamental Research Studies in Mathematics','volume':'5'},
 'Audit-only theorem input in frozen reconstruction Section 4.1. Original author work, not a result attributed to the mirror. Section 19, Theorem 4 and complete nearest proof pp. 180--182 were read; original scan pp. 180--181 actually viewed, continuation p. 182 read in its extraction. For l different from the ground-field characteristic, degree equals the determinant on the Tate module and the characteristic polynomial is integral and independent of l. This supports the determinant-tuple bound even for automorphism order divisible by p. Whole-book and preceding structural inputs were not re-audited. First publication: 1970; the mirrored scan includes appendices and its edition year was not established. Distinct from existing Knudsen--Mumford 1976.')
source('picard-fresh-heintz1983','article','Heintz, Joos',
 'Definability and fast quantifier elimination in algebraically closed fields','1983',
 'https://www.academia.edu/76016550/Definability_and_fast_quantifier_elimination_in_algebraically_closed_fields',
 {'journal':'Theoretical Computer Science','volume':'24','number':'3','pages':'239--277','doi':'10.1016/0304-3975(83)90002-6'},
 'Audit-only theorem input in frozen reconstruction Section 4.6. Read original article mirrored extraction: Definition 1/Remark 2 and linear-projection/product degree ingredients pp. 246--251; Theorem 1 and its complete short proof p. 251. For constructible subsets over an algebraically closed field, sum-of-component degree satisfies deg(X intersection Y) <= deg(X)deg(Y), with no characteristic-zero or proper-intersection restriction. This is geometric degree, not arbitrary nonreduced-ideal multiplicity. Earlier generic-projection inputs were not fully re-audited. Publisher text access failed; original article credit and publisher-deposited Crossref metadata were independently retained.')
source('picard-fresh-esnault-shusterman-srinivas2022','article',
 'Esnault, Hélène and Shusterman, Mark and Srinivas, Vasudevan',
 'Finite presentation of the tame fundamental group','2022',
 'https://page.mi.fu-berlin.de/esnault/preprints/helene/141_ess.pdf',
 {'journal':'Selecta Mathematica','volume':'28','number':'2','eid':'37','doi':'10.1007/s00029-021-00732-4'},
 'Audit-only exploratory generator-bound and invariant-bundle exposure, not a theorem premise of the reconstruction or manuscript. Read author-preprint introduction/Theorem 1.1, Proposition 2.1 with nearest proof, and invariant-direct-image passage (4.3)--(4.5), pp. 16--17. The main finite-presentation statement assumes a smooth connected variety over an algebraically closed field of positive characteristic admitting a smooth projective normal-crossings compactification. The bundle argument uses tameness. No uniform wild generator bound is imported. Full upstream proof not audited. Author publication list and Crossref resolve the frozen reference\'s undated preprint to Selecta Mathematica 28(2), article 37 (2022).')
source('picard-kumar-parameswaran2019','article','Kumar, Manish and Parameswaran, A. J.',
 'Formal orbifolds and orbifold bundles in positive characteristic','2019',
 'https://arxiv.org/pdf/1512.03235v1',
 {'journal':'International Journal of Mathematics','volume':'30','number':'12','eid':'1950067','doi':'10.1142/S0129167X19500678','eprint':'1512.03235','archivePrefix':'arXiv','version':'v1'},
 'New manuscript qualitative credit. Numbered locators use 10 December 2015 arXiv v1; journal metadata is 2019. Definitions 2.1/2.6(3), Lemma 2.12, Corollary 2.13, Propositions 2.10/2.14/2.16/2.26/2.29/2.30 and Corollary 2.39 with complete nearest proofs were read by root and source worker. Maximal geometric Q below P has the same covering category; finite etale uniformization supplies an open finitely generated proper-curve subgroup. Fixed local kernel fields therefore imply qualitative finiteness for any fixed finite target, without the target uniform quadratic-rank exponent. Independently viewed v1 p. 5: Theorem 2.20 prints -1 where -2 is required; identity-map counterexample and full correction from different transitivity are in the verification record. This unused typo does not affect Corollary 2.39. Published formula not compared.',
 role='manuscript-used',local='KumarParameswaran')
source('picard-fresh-hashemi2017','misc',
 'Hashemi, Amir and Heintz, Joos and Pardo, Luis Miguel and Solernó, Pablo',
 'On {Bézout} inequalities for non-homogeneous polynomial ideals','2017',
 'https://arxiv.org/pdf/1701.04341v1',
 {'eprint':'1701.04341','archivePrefix':'arXiv','version':'v1','date':'2017-01-16'},
 'Audit-only exploratory source, not a theorem input. Frozen exposure inventory records substantive degree-convention and inequality excerpts, beyond an incidental search hit. Supplemental pass read Definitions 22/25, Remark 26, Examples 27--28 and Theorem 29, pp. 13--15. The ideal-theoretic Theorem 29 assumes characteristic zero and a regular sequence in an equidimensional ideal. Its examples distinguish embedded ideal components from geometric component-degree counting. No substitution for Heintz\'s all-characteristic geometric theorem is made; no complete proof audit is claimed. ArXiv v1 posted 16 January 2017; served PDF internally dated 18 October 2018, with no cause inferred.')

TEXT = '''

## 7 December 2026 UTC — paper22 post-freeze supplement and qualitative credit

Root authorized this supplemental source comparison after the complete 154,193-byte reconstruction was frozen at SHA-256 `6da85d1099800594cf2927597c875adcf75a2750feb21fd215500cc53c2fc3f2`, mode 0444. The source worker then read its §§0–1, §12, relevant exposure entries, and the import applications in §§4.1 and 4.6. Earlier statements that the worker had not read the reconstruction describe the earlier stage and remain preserved. The frozen text was not edited.

Five genuinely new normalized works are added. Mumford's *Abelian Varieties* is distinct from the existing Knudsen–Mumford determinant paper; Esnault–Shusterman–Srinivas is distinct from Esnault–Kerz. No same-work alias or modification of an earlier row is needed. Mumford and Heintz are audit-only theorem inputs to the frozen reconstruction. Esnault–Shusterman–Srinivas and Hashemi et al. are substantive exploratory method sources, not imported theorems. Kumar–Parameswaran became a main-text qualitative predecessor following additional primary checking and root's insertion of its citation.

Mumford §19, Theorem 4 and its whole nearest proof, pp. 180–182, identifies endomorphism degree with the determinant on a prime-to-characteristic Tate module and supplies an integral characteristic polynomial. The original scan pp. 180–181 was actually viewed, and the continuation was read. The determinant-tuple argument remains valid when the automorphism's order is divisible by p. The first publication is 1970; the precise edition year of the mirrored scan with appendices was not established. Heintz's original article, Theorem 1 p. 251, was read with its complete short proof and component-degree/product/projection setup. Its affine Bézout inequality has no characteristic-zero restriction. The earlier generic-projection input was not fully re-audited; original-author credit is retained despite using a mirror after publisher access failed.

Esnault–Shusterman–Srinivas supplied the nearby tame invariant-direct-image viewpoint disclosed by the frozen worker during its generator-bound exploration. Exact smoothness, positive-characteristic and good-compactification hypotheses and the bundle passage were checked, without certifying the entire finite-presentation proof. The published record is Selecta Mathematica 28(2), article 37 (2022), resolving the frozen bibliography's undated author preprint. Hashemi et al. warranted a separate exploratory row because substantive degree/inequality passages were read. Its ideal-theoretic Theorem 29 assumes characteristic zero and is not the geometric all-characteristic input of the reconstruction.

### Earlier qualitative finiteness from formal orbifolds

In Kumar–Parameswaran arXiv:1512.03235v1, Definitions 2.1 and 2.6(3) specify finite Galois branch fields and covers whose completed local fields lie within them. Proposition 2.30 produces a maximal geometric datum below the prescribed datum with the same essentially étale covers; Corollary 2.39 gives finite generation of its fundamental group. Root and source worker read the complete nearest chain, including normalized fibre products and finite geometric composita; the nonediting referee independently approved the comparison. A finite étale uniformization supplies an open proper-curve subgroup. This route does not need the separate HKG/dominating-data construction.

A representation into any fixed finite target with the prescribed complete local homomorphism classes therefore factors through a fixed finitely generated formal-orbifold group. Conjugation leaves its local kernel fields unchanged. If that group has d generators, there are at most |H|^d homomorphisms into a finite group H. This supplies qualitative finiteness for the linear, projective and semilinear targets; it does not supply the manuscript's uniform quadratic-rank exponent as rank and local splitting data vary. Root added this distinction to the introduction with key KumarParameswaran. The journal publication is International Journal of Mathematics 30(12), article 1950067 (2019), while numbered locators remain explicitly pinned to the 2015 v1.

### M09: unrelated v1 Riemann–Hurwitz display

The actual v1 printed page 5 was viewed independently. Theorem 2.20 displays d(2g(X,P)−1), where d(2g(X,P)−2) is required. The identity map of the projective line with trivial branch data makes the printed assertion −2=−1. The source's proof uses the correct classical constant. A complete correction derived from Definitions 2.17/2.18 and different transitivity is in records/p22_kumar_parameswaran_verification.md. This display is outside the finite-generation proof and does not affect Corollary 2.39 or the target's Riemann–Hurwitz input. No finding is asserted about the published 2019 formula.

### Combined counts after this supplement

There are now **167 BibTeX entries: 132 manuscript-used global keys and 35 audit-only keys**. The TSV has **166 rows representing 154 normalized distinct works**: 119 manuscript-cited works and 35 audit-only works. Paper22 now uses **11 keys in 29 citation occurrences**. This supplement adds five distinct works: Kumar–Parameswaran is manuscript-used and the other four are audit-only. All prior ledger and bibliography bytes, including historical counts, remain exact prefixes. The separate before/after receipt is records/p22_fresh_literature_supplement.json; the earlier consolidation receipt is retained unchanged as its original snapshot.
'''

def dig(raw): return dict(bytes=len(raw),sha256=sha256(raw).hexdigest())
def canon(s): return re.sub('[^a-z0-9]','',unicodedata.normalize('NFKD',s).lower())

def main():
    frozen_path=ROOT/'records/p22_fresh_independent.md'; frozen=frozen_path.read_bytes()
    assert len(frozen)==154193 and sha256(frozen).hexdigest()==FROZEN_SHA
    assert frozen_path.stat().st_mode & 0o777 == 0o444
    names=['LITERATURE.tsv','LITERATURE.md',BIB]
    old={n:(ROOT/n).read_bytes() for n in names}
    entries=bib_entries(old[BIB].decode())
    rows=list(csv.DictReader(io.StringIO(old['LITERATURE.tsv'].decode()),delimiter='\t'))
    assert len(entries)==162 and len(rows)==161
    titles={}; dois={}
    for k,e in entries.items():
        m=re.search(r'(?m)^\s*title\s*=\s*\{(.*)\},?\s*$',e)
        if m: titles.setdefault(canon(m.group(1)),[]).append(k)
        m=re.search(r'(?m)^\s*doi\s*=\s*\{([^}]+)\}',e)
        if m: dois.setdefault(m.group(1).lower(),[]).append(k)
    normalization=[]
    for s in SOURCES:
        assert s['key'] not in entries
        tm=titles.get(canon(s['title']),[]); dm=dois.get(s['fields'].get('doi','').lower(),[])
        assert not dm
        if tm:
            assert s['key']=='picard-fresh-mumford1970' and set(tm)=={'milne','brauer_MilneAV'}
        normalization.append(dict(key=s['key'],prior_normalized_title_matches=tm,prior_doi_matches=dm,result='new work',title_collision_resolution='Mumford original 1970 monograph differs in author and publication from both Milne works titled Abelian varieties.' if tm else 'No prior normalized title match.'))
    prior_path=ROOT/'records/p22_literature_consolidation.json'; prior=json.loads(prior_path.read_text())
    mapping=prior['new_key_mapping'] | {'KumarParameswaran':'picard-kumar-parameswaran2019'}
    draft_path=ROOT/'drafts/22_picard_covers/paper.tex'; dr=draft_path.read_bytes(); dt=dr.decode(); occurrences=[]
    for m in re.finditer(r'\\cite\w*(?:\[[^]]*\])?\{([^}]+)\}',dt):
        for k in m.group(1).split(','): occurrences.append(dict(key=k.strip(),line=1+dt.count('\n',0,m.start()),command=m.group()))
    used={x['key'] for x in occurrences}
    assert used==set(mapping) and len(used)==11 and len(occurrences)==29
    assert set(re.findall(r'\\bibitem(?:\[[^]]*\])?\{([^}]+)\}',dt))==used
    out=io.StringIO(newline=''); tw=csv.writer(out,delimiter='\t',lineterminator='\n')
    ba='\n% Paper22 post-freeze source supplement and verified qualitative credit.\n'
    for s in SOURCES:
        verification='verified within exact stated locator/read scope; no whole-work audit'
        fields=dict(author=s['author'],title=s['title'],year=s['year'],**s['fields'],url=s['url'],note=s['note'],auditrole=s['role'],verification=verification,verificationdate='2026-12-07',verificationrecord=RECEIPT+'; records/p22_kumar_parameswaran_verification.md')
        ba+='\n@'+s['kind']+'{'+s['key']+',\n'+',\n'.join('  '+k+' = {'+str(v)+'}' for k,v in fields.items())+'\n}\n'
        url=s['url']+(' ; https://doi.org/'+s['fields']['doi'] if 'doi' in s['fields'] else '')
        tw.writerow([url,s['author'],s['title'],s['year'],'22_picard_covers','Verified 7 December 2026 UTC. '+s['note']+' Evidence: '+RECEIPT+'; global key '+s['key']+'.',verification])
    adds={BIB:ba.encode(),'LITERATURE.tsv':out.getvalue().encode(),'LITERATURE.md':TEXT.encode()}
    new={n:old[n]+adds[n] for n in names}; parsed=bib_entries(new[BIB].decode())
    nr=list(csv.DictReader(io.StringIO(new['LITERATURE.tsv'].decode()),delimiter='\t'))
    assert len(parsed)==167 and len(nr)==166
    assert all(parsed[k]==v for k,v in entries.items()) and nr[:161]==rows
    assert all(len(r)==7 and None not in r for r in nr)
    for n in names: assert (ROOT/n).read_bytes()==old[n], 'Concurrent global edit'
    for n in names: (ROOT/n).write_bytes(new[n])
    assert frozen_path.read_bytes()==frozen and frozen_path.stat().st_mode & 0o777 == 0o444
    assets=['records/p22_append_fresh_literature.py','records/p22_kumar_parameswaran_verification.md','records/p22_fresh_literature_crossref.json']
    external=['tmp/p22_novelty_sources/Mumford_094.webp','tmp/p22_novelty_sources/KumarParameswaran1512v1.pdf','tmp/p22_novelty_sources/KP_Theorem220_p5.png']
    receipt=dict(paper='22_picard_covers',completed_utc=datetime.now(timezone.utc).isoformat(),
      worker='/root/p22_sources; GPT-6 Astra (ChatGPT Pro mode; reasoning effort not exposed)',
      authorization='Root authorized post-freeze source inspection and supplement; later promoted KP to manuscript-used after independently verifying and inserting its introductory citation.',
      before={n:dig(old[n]) for n in names},after={n:dig((ROOT/n).read_bytes()) for n in names},
      append_hashes={n:dig(adds[n]) for n in names},prefix_preservation={n:(ROOT/n).read_bytes().startswith(old[n]) for n in names},
      counts=dict(bib_entries_before=162,bib_entries_after=167,tsv_rows_before=161,tsv_rows_after=166,normalized_distinct_works_before=149,normalized_distinct_works_after=154,manuscript_used_global_keys_after=132,audit_only_keys_after=35,normalized_cited_works_after=119,normalized_audit_only_works_after=35,paper22_current_used_keys=11,paper22_current_citation_occurrences=29,new_works=5,new_manuscript_used_keys=1,new_audit_only_keys=4),
      normalization_check=normalization,normalized_work_aliases={},normalization_notes='All five works are new. Existing Knudsen-Mumford 1976 and Esnault-Kerz 2012 are different works; author overlap does not merge them. Two Milne works share the title Abelian varieties but differ from Mumford in author and publication. Earlier normalized-work conventions remain unchanged.',
      sources=SOURCES,new_key_mapping={'KumarParameswaran':'picard-kumar-parameswaran2019'},all_current_paper22_key_mapping=mapping,
      changed_keys=[s['key'] for s in SOURCES],modified_existing_keys=[],removed_keys=[],
      prior_receipt=dict(path=str(prior_path.relative_to(ROOT)),**dig(prior_path.read_bytes())),
      draft_snapshot=dict(path=str(draft_path.relative_to(ROOT)),**dig(dr),used_keys=sorted(used),citation_key_occurrences=occurrences,citation_counts=dict(Counter(x['key'] for x in occurrences))),
      frozen_reconstruction=dict(path=str(frozen_path.relative_to(ROOT)),**dig(frozen),mode='0444',unchanged_after_operation=True,actually_read_scope='Sections 0/1/12, relevant source-exposure entries, and Sections 4.1/4.6 import applications; no new whole-proof reading claim.'),
      supporting_records={n:dig((ROOT/n).read_bytes()) for n in assets},external_primary_assets={n:dig((BASE/n).read_bytes()) for n in external},
      primary_reader_refs=dict(Mumford=['turn438979766view0','turn799561843view0','turn351119117view0','turn531496028view0'],Heintz=['turn438979766view1','turn678767164view3','turn799561843view1','turn351119117view1','turn354797078view3'],ESS=['turn438979766view2','turn678767164view4','turn354797078view4','turn218245495view2','turn859703912view1'],KP=['turn678767164view1','turn351119117view3','turn859703912view3','turn164797651view0','turn164797651view1','turn164797651view2','turn164797651view3','turn218245495view0','turn491487304view0'],Hashemi=['turn678767164view2','turn351119117view2']),
      bounded_metadata_queries=['Finite presentation of the tame fundamental group journal Esnault Shusterman Srinivas','Formal orbifolds and orbifold bundles in positive characteristic journal','Mumford Abelian Varieties 1970 Oxford University Press Tata'],
      access_limitations=['Initial pinned KP reader open failed; unversioned reader served v1 and direct pinned-v1 download succeeded.','Heintz and ESS publisher reader endpoints failed; original mirrored/author texts and publisher-deposited Crossref metadata were used.','KP web screenshot failed; local render was actually viewed.','No published 2019 KP formula comparison; M09 applies to the pinned v1 only.'],
      validation=dict(balanced_bib_entries=True,unique_bib_keys=True,all_prior_entries_identical=True,all_prior_global_bytes_retained=True,tsv_columns=7,all_11_manuscript_keys_mapped=True,manuscript_edited_by_this_worker=False,frozen_proof_edited=False))
    rp=ROOT/RECEIPT; rp.write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps(dict(receipt=RECEIPT,receipt_sha256=sha256(rp.read_bytes()).hexdigest(),counts=receipt['counts'],draft_sha256=receipt['draft_snapshot']['sha256'],prefix_preservation=receipt['prefix_preservation']),indent=2))

if __name__=='__main__': main()

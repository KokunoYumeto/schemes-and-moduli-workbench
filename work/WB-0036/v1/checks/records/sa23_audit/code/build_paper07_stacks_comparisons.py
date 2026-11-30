#!/usr/bin/env python3
"""Record actual full attached-source readings and exact Paper VII scope."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / 'records/sa23_audit'
units = {r['tag']: r for r in csv.DictReader((ROOT / 'source/stacks/STACKS_UNITS.tsv').open(), delimiter='\t')}
actor = 'GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed by the runtime; worker /root/sa23_audit'
data = [
 ('00IN', 'Artin-Rees supplies uniform transition vanishing of (IB intersect Q^n)/(IQ^n) and the inverse-continuity estimate for the product reconstruction. It is a proper proof input, not the entire topological-projectivity preservation theorem.'),
 ('00MA', 'Exact completion of finite modules and the finite-module tensor identity give completeness of the finite obstruction coefficient and of the lifted square-zero extension. The finite-module hypothesis is retained; no claim of exact completion on arbitrary modules is made.'),
 ('00MB', 'Flatness of Noetherian completion is used to identify the cotangent derived fibre of a local completion with zero. It does not assert regularity of arbitrary completion maps; the proof deliberately uses the closed residue fibre and the separately completed local map.'),
 ('0321', 'Every characteristic-zero field extension is formally smooth. Applied to Q(t1,t2,...)/Q in the non-Noetherian tensor example. Its displayed proof refers to the two field-extension lemmas; those dependencies are not a new independent proof in this event.'),
 ('04EG', 'Every localization is formally etale. It supplies formal smoothness of Q/Z in the example separating algebraic flatness/formal smoothness from discrete module projectivity. Nonprojectivity is the separate coordinate argument, not the content of04EG.'),
 ('051C', 'The nilpotent-flatness conclusion applies after constructing the square-zero lift, because its reduction is flat and Tor1 vanishes. The full lemma is stronger: it treats arbitrary ideals and all power quotients. Its proof has a harmless missing I in the tensor subscript R/ at algebra.tex23688; verified on the official current page and separately recorded.'),
 ('051G', 'Over a local ring with nilpotent maximal ideal, every flat module is free and projective, with no finite-generation or rank bound. This is the exact last input for the Artinian-base parameter-quotient corollary, not a theorem making all flat modules over general Noetherian rings projective.'),
 ('059K', 'The complete four-way characterization equates finite presentation with tensor commuting bijectively with arbitrary products. Its implication (1) to (2) gives all of C-ega015. The new combined proposition also includes the separate product-flatness theorem, so it is not whole-identical to059K.'),
 ('05CY', 'A Noetherian ring is coherent. This connects the original page hypothesis to the known optimal coherent-ring product criterion. It does not prove an inverse-limit theorem by itself.'),
 ('05CZ', 'The full Chase criterion says R coherent iff arbitrary products of flat modules are flat iff every power R^A is flat. The new proposition uses the forward implication. Countable split towers then give a separate short deduction. The attached source explicitly cites Chase Theorem2.1; no fresh opening of Chase’s original article is asserted by this worker.'),
 ('05GG', 'For finitely generated I, completion of any module is I-adically complete and has the original quotients. In particular Dhat/H Dhat=D/H even if D is not Noetherian. This proves necessity of the fibre-tensor Noetherianity condition in the repaired completed-base-change statement.'),
 ('05GH', 'A ring with finitely generated ideal H and Noetherian D/H has a Noetherian H-adically complete completion. This gives sufficiency in the completed-base-change criterion even though the raw tensor D need not be Noetherian. Formal smoothness, flatness and both module conditions are separate clauses with separate inputs.'),
 ('07DV', 'All positive powers of a regular sequence remain regular, for arbitrary rings and modules. The parameter-quotient corollary applies this in the closed fibre, not directly to an arbitrary lifted sequence without the flatness criterion. The displayed proof notes that some final details are omitted; that source qualification is retained.'),
 ('00MG', 'For a flat local map of Noetherian local rings, a sequence regular in the closed fibre lifts to a regular sequence and all initial quotients are flat over the base. Together with07DV and051G it proves the precise source131 step. Its displayed proof is induction using the preceding lemma; this event does not label the proof as independently reconstructed from no inputs.'),
 ('07ED', 'Formal smoothness for finitely generated adic ideals is equivalent before and after completion of the target and base. Neither ring needs to be Noetherian in this lemma. This exact scope permits the raw tensor-product completion in the base-change refinement. It also justifies the completed local map in the cotangent argument.'),
 ('07EG', 'Adic formal smoothness is preserved by arbitrary base change, with the extended defining ideal. This is the formal-smoothness portion of completed base change, and imposes no Noetherianity on the raw tensor product. It does not guarantee that the completed tensor remains in the Noetherian category.'),
 ('07LV', 'Every projective module over a quotient by a nilpotent ideal lifts to a projective module, without finite generation. The arbitrary direct-sum/idempotent proof was read. This is an input to the strict-projectivity theorem, not its inverse-continuity or product-reconstruction conclusion.'),
 ('07NP', 'A formally smooth local homomorphism of Noetherian local rings for the target maximal-adic topology is flat. The global complete-adic flatness lemma is a localization/Jacobson-radical deduction from this theorem, not literally its same full statement.'),
 ('07NQ', 'The full local Noetherian equivalence is maximal-adic formal smoothness iff flatness and geometric regularity of the CLOSED fibre, equivalently formal smoothness of that closed fibre. This exactly supplies the modern C-ega020 formulation and removes temporary source residue hypotheses. It is not an all-fibres regularity theorem over arbitrary local bases.'),
 ('07NR', 'Known complete-local lifting from the residue field of an arbitrary complete Noetherian local base. Compared in full: it allows a nonnilpotent maximal ideal, whereas the new theorem treats a square-zero ideal and need not be local. The whole statements are not in a simple generalizes/special-case relation; their square-zero complete-local intersection is known. No uniqueness/automorphism statement is supplied by this particular lemma.'),
 ('07PM', 'For a local map of COMPLETE Noetherian local rings, regularity, flatness plus geometric regularity of the closed fibre, and maximal-adic formal smoothness are equivalent. The completeness hypotheses are essential to this exact cited theorem. The broad07PK section locator is refined to the precise07PM unit, not treated as an invalid tag.'),
 ('08QQ', 'In a commutative square A to B, A prime to B prime, with B derived-tensor_A A prime quasi-isomorphic to B prime, cotangent complexes commute with that derived base change. The flat cases and Tor-independent square-zero reduction in A meet this hypothesis. It does not assert base change for arbitrary non-Tor-independent squares.'),
 ('08QX', 'The full cotangent transitivity triangle for A to B to C is a known proof input. Combining it with localization, closed completion fibres and the regular-map theorem gives the new adic quotient assertion; the triangle alone is not a placement-equivalent statement.'),
 ('08SF', 'Cotangent complexes localize on both base and target under compatible multiplicative sets. The equality is used before completing the local rings. It is a dependency, not a projectivity or adic formal-smoothness theorem.'),
 ('08SP', 'The preceding setup is a square-zero A prime to A, an A-algebra B, a B-module N and A-linear c:I to N. Ext2 is the obstruction, Ext1 acts on solution isomorphism classes, and Ext0 gives automorphisms fixing the diagram. The new A theorem supplies the vanishing, flatness and complete-adic conclusions. This source is therefore a proper dependency, not an exact home for the whole theorem.08SM is the valid section tag;08SP is the exact lemma. The proof parenthesis reverses A/A prime at cotangent.tex2991, separately recorded and checked on the current official page.'),
 ('091D', 'The full countable-module inverse-limit statement includes vanishing above degree1 and R1lim=0 for Mittag-Leffler towers. The proof supplied by the source is a reference to the earlier abelian-group proof. The new Ext lemma separately proves the Hom tower is surjective; it is not an automatic consequence of completeness alone.'),
]
rows = []
for tag, note in data:
    r = units[tag]
    path = ROOT / 'source/stacks/source' / f"{r['chapter']}.tex"
    text = path.read_text()
    label = r['label'].removeprefix(r['chapter']+'-')
    pos = text.index('\\label{'+label+'}')
    start = text.rfind('\\begin{', 0, pos)
    end = text.index('\\end{proof}', pos)+len('\\end{proof}')
    first = text.count('\n', 0, start)+1
    last = text.count('\n', 0, end)+1
    statement = r['statement']
    if tag == '08SP':
        statement = "Setup: a surjective ring map A' to A with square-zero kernel I, an A-algebra B, a B-module N and an A-linear map c:I to N. Solutions are square-zero A'-algebra extensions of B by the specified N inducing c. " + statement
    if tag == '08QQ':
        statement = "Setup: a commutative square A to B and A' to B' with compatible vertical ring maps. " + statement
    if tag == '091D':
        statement = 'Setup: an inverse sequence of rings A_n, A=lim A_n, and the abelian category of compatible inverse sequences of A_n-modules. ' + statement
    rows.append(dict(tag=tag, origin=r['origin'], label=r['label'], source_file=str(path.relative_to(ROOT)),
                     source_lines=f'{first}-{last}', full_source_statement=statement, comparison=note,
                     read_scope='Complete attached statement and displayed proof read in this run; proof references and explicitly omitted details are retained as such, not described as fresh independent reproofs.',
                     checker=actor, date='2026-11-29'))
with (OUT / 'VOL_III_D_SCHEMES_paper07_Stacks_comparisons.tsv').open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter='\t', lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
errata = [
 dict(tag='08SP', label='cotangent-lemma-find-obstruction', source_at='source/stacks/source/cotangent.tex:2991',
      source_text=r"\NL_{A'/A} = \tau_{\geq -1} L_{A'/A}", correction=r"\NL_{A/A'} = \tau_{\geq -1} L_{A/A'}",
      reason="The setup gives A' to A, and the preceding Ext identity uses L_{A/A'}. Both subscripts in this explanatory parenthesis were reversed. The surrounding proof and theorem are unaffected.",
      official_url='https://stacks.math.columbia.edu/tag/08SP', official_ref='turn327559413view0', official_lines='28-34',
      status='verified in pinned a04446e source and current official page; not submitted externally', checker=actor, date='2026-11-29'),
 dict(tag='051C', label='algebra-lemma-what-does-it-mean', source_at='source/stacks/source/algebra.tex:23688',
      source_text=r'N \otimes_{R/} M/IM', correction=r'N \otimes_{R/I} M/IM',
      reason='The displayed exact sequence is over R/I throughout; the last tensor subscript has dropped I. This is a typographical error, not a failure of the flatness lemma.',
      official_url='https://stacks.math.columbia.edu/tag/051C', official_ref='turn327559413view1', official_lines='39-44',
      status='verified in pinned a04446e source and current official page; not submitted externally', checker=actor, date='2026-11-29'),
]
with (OUT / 'VOL_III_D_SCHEMES_paper07_Stacks_errata_audit.tsv').open('w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(errata[0]), delimiter='\t', lineterminator='\n')
    w.writeheader()
    w.writerows(errata)
print(f'Wrote {len(rows)} full Stacks comparisons and {len(errata)} exact typo audits; no central tables changed.')

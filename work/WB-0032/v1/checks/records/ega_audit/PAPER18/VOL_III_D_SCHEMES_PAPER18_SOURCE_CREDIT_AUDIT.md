# Paper XVIII: source, proof, and credit audit

Prepared by GPT-6 Astra (OpenAI), ChatGPT Pro mode. Effort setting unavailable. This is a source-aware audit, not a blind reconstruction, a Lean check, or human verification. First coherent record: 2026-11-30 04:49 UTC. Source reading occurred in this active session before this record; separate read rows give the actual ranges, with completion-record times rather than invented per-page timestamps.

## Selected scope and conclusion

The coherent cohort is OQ1022 Q27, Q27b, and LQ1023 Q39, together with the overlapping negative clauses of OQ1022 Q28, Propositions 7.1, 8.1, and 9.1. The remaining positive RHom comparison programme of Q28 is reserved. No central inventory, publication table, manuscript, or future blind record was edited or opened for this audit.

All of Q27, Q27b, and Q39 have been read, including their proofs, qualifications, bibliography, and reports of computations. The principal arguments survive the source-aware mathematical review. The necessary distinctions are between first and second total module categories, derived versus underived colimits, and levelwise chain homotopy equivalence versus derived isomorphism. The second-total positive theorem is bounded above: its two spectral-sequence arguments use finite diagonals. Its computing objects are induced from free modules on objects of the topoi, not merely free modules on external sets. The assumptions do not automatically prove an unbounded theorem.

Historical attribution has a precise open boundary. The original Illusie Chapter VI, especially the passages cited in the returns as 6.6.2.1 and 6.6.4, has not been opened. The counterexamples rigorously address the formulations actually supplied in the returns. They must not be presented as verified corrections of unseen original wording.

## Complete source carriers

All paths below are relative to `[external-host-path]`.

| Carrier | Actual reading | SHA256 |
|---|---|---|
| `source/returns/OQ1022/Q27-solution.md` | All 754 lines | `19898a9d531a794b8b0a0f06bd77c46052cdcb43cbbe4a2074f52c2a3b13fef8` |
| `source/returns/OQ1022/Q27-solution (b).md` | All 1166 lines | `d0503eba53455ac6f3425b80f338a86d100fef1a7511933cfa77b675c70daf78` |
| `source/returns/LQ1023/Q39-solution.md` | All 1279 lines | `9acd182623bda154db02bac1150abff72d6d3875f12706644d704214e9e0c28f` |
| `source/returns/OQ1022/Q28-solution.md` | Setup 1–154; negative package 692–1078, with neighboring text 668–1104 read | `87c72aba4debd5da8c6e09b9e0bdba54b434c7b5afe936859cd91dd087fc50a2` |

Byte-identical copies in the other OQ/LQ return directory were detected. That identifies carrier duplication; it does not identify distinct numbered statements with one another. The current inventory was inspected read-only for cohort selection. No inventory state is a mathematical check.

## Statement families and exact consolidation boundaries

### First-total counterexample and repairs

Q27 Proposition 2.1 and Q27b Proposition 3.1 use a field `k`, the augmentation `A=k[t]→k`, the index arrow `a→b`, and a fork of module data `(V_A,W_k,Z_k;p,r)`. Their underived adjoint is the cokernel of `(p,-r):k⊗_A V→W⊕Z`. Every individual level adjoint is exact, but for `(k,0,0)` the naive normalized bar gives `k[1]`, whereas the actual left derived adjoint gives `k[2]⊕k[1]`. The explicit projective calculation is valid in every characteristic. Its differential in degrees −2,−1,0 is `(c,e)↦(c+e,0,0)` followed by `(h,d,e)↦d+e`.

Q27b strengthens the comparison description: its chosen comparison is the projection onto the `k[1]` summand with coefficient **+1**. Do not lose that normalization when consolidating the two statements. Q27 Proposition 3.1 and Q27b Proposition 3.2 give a sufficient repair: the relevant composites of path transitions with level left adjoints must preserve the specified exact complexes. Exact first-total source inverse-image/extension-of-scalars transition functors `g^*`, or invertible comparison maps reducing those composites, supply concrete sufficient cases. These `g^*` are not the source left adjoints `g_!` used in the second-total discussion. The wholly punctual source-and-target case is valid by tensor associativity; Q27b explicitly allows an arbitrary target index category in that case.

These examples refute a first-total argument based only on exact level adjoints. They do not refute the second-total theorem below.

### Second-total theorem without condition (F)

The common positive statement is Q27 Theorem 4.1, Q27b Theorem 4.1, and Q39 Theorems A.6–A.7/B.1–B.2, with their exact subsidiary scopes retained. The index categories are small and the topoi are Grothendieck topoi. Transition inverse-image functors on sets admit left adjoints. The level morphisms likewise have set-level left adjoints. Ring homomorphisms are compatible, but need not be isomorphisms.

In the second total category, the transition functor denoted `g*` is inverse image followed by restriction of scalars and is exact. The relevant hypothesis is H°: each composite `f!u_i!` preserves short exact sequences all three of whose terms are flat. The condition (F), requiring source `g!` to preserve arbitrary flat modules or appropriate flat exact sequences, is not used.

The free-object formula follows by the adjunction on sheaves of sets. After applying the total left adjoint, the iterated free-bar terms collapse to sums of the actual path composites `(f v(g_r)…v(g_1))!u_{i_0}!K_{i_0}`. This is the decisive step: one must not assume that the intermediate bar endofunctor preserves flatness or exactness. The proof uses flat-cycle induction and then two finite-diagonal filtrations to establish an adapted class and the bounded-above derived functor.

The exact-all-modules variant allows all bounded-above coefficient complexes. The fixed-index variant gives the level formula. The RHom conclusion has source object bounded above and target object bounded below; Stacks 0DVC alone supplies adjunction on Hom groups, not the entire complex-valued assertion. The source's explicit Hom-complex and Ext-acyclicity argument is needed for that assertion.

Q39 B.4 compares comma-derived colimits. Reversal of the bar face order uses the scalar `(-1)^(r(r+1)/2)`; the sign agrees with the displayed differential convention.

The examples showing that (F) is unnecessary are not one identical construction: Q27 uses an index-fixed integral-to-rational `C2` example, Q27b a target point with rational coefficients, and Q39 B.3 a constant-integral, nonzero exact total adjoint with an infinite cyclic unipotent action. In the last example, exactness of the total adjoint is evaluation at a terminal object, while the unipotent coinvariants destroy a flat short exact sequence. Consolidate the theorem, preserve the distinct evidence.

### Induced nerves: what one-sided base change proves

Q39 C.0 constructs the action from the first, one-sided right Beck–Chevalley condition. C.1 constructs the canonical comparison in every simplicial degree without asserting it is invertible. D.1 gives the underived first-total colimit formula. D.2 computes the derived functor by the bar on the **actual** coefficient diagram under its flatness/exactness hypothesis; it does not replace that diagram with its proposed nerve image without a comparison theorem.

C.2 uses the star-category simplicial construction from `Δ[3]/sk_1 Δ[3]`. All relevant transition left adjoints are exact and preserve flatness, and the first base-change condition holds, but the degree-two comparison at the indicated simplex is the fold `Z²→Z`. D.3 identifies an additional integral `H^(−2)=Z`, while `H^0=Z`; the finite face-poset computation and the explicit cycle agree. D.4 propagates the obstruction to every degree `d≥2` using `Δ[d+1]/sk_(d−1)`.

R.1 separates three conclusions: restricted coefficient base change is equivalent to an isomorphism of the second-total comparison; an acyclic comparison cone gives a derived isomorphism under D.2; a contractible cone gives a **levelwise** homotopy equivalence. A family of degreewise contractions is not automatically a single contraction compatible with the whole diagram.

R.2 is a strict separation. Its monoid `{a<1}`, together with the attached `x,y,z` simplices and stated order relations, satisfies the first condition in all degrees and all restricted constant-integral coefficient conditions. The full second base-change condition fails for the flat diagram `Q(a)=0,Q(1)=Z`. This prevents replacing restricted coefficient tests by a full Beck–Chevalley assertion.

E.1 is the localization case: the relevant mate is invertible exactly when the actual square is cartesian, using the complete adjunction conjugation. E.2 applies this to `X_n=T/N_n`: the one-sided condition forces the Segal maps to be isomorphisms and then gives the other side. No enough-points assumption is used.

### OQ28 boundaries

The exact admitted negative package is as follows. Proposition 7.1 constructs a good one-sided pseudo-category satisfying (I) and (E), with every module transition left adjoint exact, but not two-sided. Condition (I) means that every vertex inverse image preserves injectives; its proof uses the exact vertex left adjoint given by evaluation at the terminal object. Proposition 8.1 shows that the canonical second-total induced-nerve comparison is not an isomorphism: at the designated simplex it is the fold `k^2→k`. Proposition 9.1 shows that the first-total derived comparison is not an isomorphism: its source has `k` in degrees 0 and −2, while its target is concentrated in degree zero. Only these three numbered propositions are admitted to this cohort. The positive Q28 internal-Hom and comparison statements require their own complete proof and source audit later. Stacks **0DA0** is the exact derived hypercover unit input; 0D9Y is a section locator, not the exact theorem tag. The hypercover conclusion does not follow from the single one-sided pseudoaxiom in the counterexample.

## Exact known inputs: cite these rather than reprint their general proofs

The full statements and proofs of the listed Stacks units were read in the pinned source, not just their titles. Their hypotheses remain part of the citations.

| Input | Pinned reading | Exact usable scope / limitation |
|---|---|---|
| 06XN, 05T7 | `derived.tex` 5091–5127, 5301–5384; ambient situation 4518–4524 | Adapted/resolving classes and bounded-above resolutions; does not itself verify the cohort's chosen class |
| 0FND, 0DVC | `derived.tex` 9516–9588 | Derived adjunction and its abelian specialization; the Hom-group statement is not automatically a complex-valued RHom comparison |
| 070J and K-injective preliminaries | `derived.tex` 9631–9697 and 6540–6568 | Right-adjoint/K-injective machinery with its stated assumptions |
| 03EY | `sites-modules.tex` 4521–4556 | Flat terms and kernels in the precise short-exact-sequence setting |
| 015Z | `homology.tex` 7269–7312 | Exact left adjoint implies right adjoint preserves injectives |
| 08NC, 08ND | `simplicial.tex` 6613–6775 | Standard adjunction resolution; the two composition-order slips in 08ND are recorded separately |
| 019A, 0FKI, 019C | `simplicial.tex` 3815–3985 | Normalized/degenerate splitting and acyclicity |
| 07AC | `sites-cohomology.tex` 9278–9434 | Derived lower shriek under the exact ringed-site setting; a proper special case, not a whole-statement match for arbitrary ring maps in the cohort |
| 08PC | `sites-cohomology.tex` 9699–9931 | Unbounded derived lower shriek for the stated fibred-site/pulled-back-ring situation; do not erase those restrictions |
| 08PG | `sites-cohomology.tex` 10015–10120 | Category homology/bar complex and the map to a point |
| 08PI, 08PJ, 08PK | `sites-cohomology.tex` 10526–10734 | Presheaf/sheafification and fibre/comma homology machinery |
| 0D9Z, 0DA0 | `spaces-simplicial.tex` 4475–4512 | Abelian and derived hypercover comparison under the actual hypercover, equalizer/fibre-product and coefficient hypotheses |

Pinned SHA256 values are in `SOURCE_HASHES.json`. These are source/proof comparisons, not checks of every dependency recursively imported by those units.

The attached SGA 4 French transcription was also read at IV 4.7.4 (04/04.tex 2102–2127), V bis 1.2.1 and 1.2.11–1.2.17 (05bis/05bis.tex 190–290 and 460–595), the full printed V bis 3.3.3 argument and nearby context (2535–2797), and VI 7.4.1–7.4.3 (06/06.tex 4581–4755). These supply essential-morphism presentations, the total-topos construction, and descent under its stated stronger hypotheses. Original printed page images were not opened. The retypeset V bis text contains editorial proof rewriting; no original-publication erratum is inferred from a transcription discrepancy.

Segal (1968), Proposition 2.1, printed p.106, was opened in the original NUMDAM PDF text with its whole proof: a natural transformation induces a homotopy on classifying spaces. The short chain-prism specialization in the cohort may use this standard input with its own sign convention stated.

## Missing computation artifacts and actual verification limits

The reported original programs are absent from the supplied tree: Q27 `code/check_q1.py`; Q27b `code/verify_q27.py`; Q39 `code/verify_q39.py`, `code/check_restricted_bc.py`, and `checks/certificate.json`; Q28 `q1-work/verify_q1.py`, `q1-work/audit_full_bar.py`, and `q1-work/search_posets.py`. Their reported output files are likewise absent. A whole-tree filename search was performed. No original code has been rerun, and this auditor has not substituted a new calculation while calling it an original rerun.

Q39's prose reports 14699 simplicial identities, 175 `d0` fibres, the two lifts of `123`, chain-group ranks `(8,18,12)`, boundary ranks `(7,11)`, integral Smith factors all equal to one, and checks through bounded simplicial degrees. It also reports the seven-object restricted-base-change search and two nonzero components for the witness coefficient diagram. These are **reported finite certificates**, not independently executed evidence in this audit. Even a faithful rerun would not replace the all-degree proofs for R.2 and E.2.

## Historical and literature credit gates

The institutional file named as Illusie's thesis is a 35-page reprint of the Halifax exposition, with an October 1972 preface explaining the separate two-volume publication. It is not the 179-page Chapter VI. Springer metadata verifies Chapter VI, “Cohomologie de diagrammes de topos et applications,” in Lecture Notes in Mathematics 283 (1972), pp.1–179, DOI `10.1007/BFb0059574`; the attempted chapter PDF returned HTML rather than the book text. The author's one-page volume-II errata was opened in full and concerns later pages; it does not resolve the present VI wording gate.

Contemporary primary comparisons were deliberately bounded. Chakhvashvili's 2025 arXiv text concerns weak-pullback/surjectivity Beck–Chevalley conditions on simplicial sets, not the invertible mate or localization theorem used here. Volpe's exact essential/locally-contractible infinity-topos proposition is contextual, with different categories and projection-formula hypotheses. Neither is an exact whole-statement antecedent for this cohort. The literature log records successful primary openings separately from discovery-only hits and failed retrievals. No novelty or exhaustive absence claim is made.

## Remaining before publication

1. Root should read the precise source formulations and decide the printed statement boundaries, particularly whether Q39's whole induced-nerve package fits one article.
2. The original Illusie VI passage remains unavailable in this audit. Historical wording must remain conditional or limited to the supplied returns unless it is actually obtained.
3. If computational certification is printed, reconstruct and preserve a new program and identify it as such; the cited source programs are not attached.
4. The 08ND candidate requires root's direct source review before any central erratum entry.
5. A future statement-only reconstruction and whole-manuscript readings are separate events. None is claimed here.

## Additional exact primary comparisons completed before checkpoint

Cisinski and Déglise (2009), Theorem 2.14 and Remark 2.15, printed p.228, were read in the author-hosted published PDF and in arXiv:0712.3296v1 (`cmfab.tex` 473–540); the descent-structure definition at 80–108 was also read. Their exact sufficient hypothesis is preservation of colimits, of the chosen generating objects as sums of generators, and of the chosen acyclic descent complexes. The theorem supplies an unbounded Quillen/derived adjunction once those hypotheses are established. It does not by itself establish the cohort's flat-bar adaptedness or erase the distinction between first and second totals. Cite this as established general machinery, not as the exact cohort theorem. The complete construction/proof of their underlying model structure was not reopened.

Groth (2013), Theorem 1.28, Lemma 1.29, Proposition 1.30 and the supporting Lemma 1.31, printed pp.335–337, were read in the publisher PDF; the corresponding arXiv:1112.3840v2 text at 895–951 was also read. The pointwise Kan formula and Quillen diagram adjunctions require the combinatorial-model-category hypotheses. They are known context for homotopy Kan extension, not a proof that every proposed underived simplicial coefficient diagram computes the desired derived functor. The final published proof explicitly cites an earlier strongness lemma; the earlier arXiv version leaves that step to the reader. Neither version is claimed fully audited.

Deligne (1974), §§5.1.5–5.1.9 and 5.3.1–5.3.8, especially 5.1.8 (printed p.10) and 5.3.5 (printed p.15), were opened in the original PDF text. Section 5.3.5 states the descent/hypercover results with attribution to SGA4 V bis, rather than reproducing their proof. Proper-surjective and locally split maps, and hypercovers for the universal cohomological-descent topology, are the exact known scope. This does not give descent from the single one-sided pseudoaxiom in Q39.

The selected 41 IDs include the whole negative Q28 Proposition7.1, including its condition (I) test by vertex left adjoints. Unnumbered punctual, circle, and group specializations must be covered as source clauses when the root constructs the final occurrence map; they are not new numbered IDs and are not silently identified with an unrelated positive RHom theorem.

## Final bounded source additions

Stacks 03DI and 03DJ were read with their complete printed proofs in `sites-modules.tex`1990–2191: localization with the restricted ring has an exact module left adjoint. This gives the elementary condition (I) check in group-action slice presentations by 015Z. It does not identify additional quasi-coherent/constructible categories or prove the reserved positive Q28 Hom comparison. The flatness units 03ES,03ET,03EV,03EW,03EX and surrounding context were read at4260–4520; 03ET's printed proof is omitted with a sheafification hint, so no nonexistent printed proof is claimed.

SGA4 Vbis5.1.0–5.1.3, including the complete printed simplicial-extension construction, was read at3152–3308. It assumes nonempty finite limits and finite coproducts that are disjoint and universal; it is known background for adding nondegenerate simplices, not a proof of the particular preorder relations and all-degree base-change properties in R.2.

Q28§10.2's unipotent local-system extension on the circle is a valid auxiliary counterexample to condition(I), over every field: the constant sheaf is not injective. It is therefore explicitly unsuitable as a replacement for the main counterexample satisfying(I). Q28§12's group-action presentation has a direct known localization/(I) verification, but its positive RHom application and Ext spectral sequence remain reserved with Q28's positive programme. The torsor/cotangent-complex and presentation-change paragraphs are labelled ideas, not new proved theorems.

The complete primary bibliography recommendations now include exact SGA4 chapter authors and page spans from the freshly opened Springer tables of contents. External URLs are citation/receipt information only; no external source text has been copied into the deliverable set. Newly requested finite computations will be separate original programs and events, not changes to this sealed source audit or claims to rerun absent programs.

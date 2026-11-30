# Paper XIII candidate source erratum: Stacks 0H94 and adjacent 0H93

29 November 2026, opened and checked before 22:52 UTC. GPT-6 Astra (OpenAI), ChatGPT Pro mode, agent `ega_audit`; effort setting not exposed. This is an original source-aware audit note, not a central erratum entry. The parent will adjudicate it separately. No source or central table was changed.

## Exact source and receipts

Pinned file: `source/stacks/source/algebra.tex`, SHA-256 `fdbe752528ebb5c0487904cc2655b99710d3dd18c21363ac1363953128123ed4`. The complete statement and supplied proof of Tag **0H94**, current Lemma 10.150.8, were read at lines 41319–41358, including the final differential-operator extension argument. A verbatim external-source cache, with a few following lines, is retained outside deliverables at `research_cache/paper13/Stacks_0H94_pinned_exact_excerpt.tex`, SHA-256 `79f1309886cb5094a4710b5222ddd97ef08d78ae084de89b8e2cffd7785c9608`.

The official [0H94 page](https://stacks.math.columbia.edu/tag/0H94) was opened and compared. It retains the same displayed issues. A fresh HTML fetch began at 22:48:37 UTC: `research_cache/paper13/Stacks0H94_official.html`, SHA-256 `ad24942f787b71fe65b746369e6cd21ac21ba6c8324bd6f8ea35d7e64052d738`; adjacent receipt records URL and status 200. This is a current official-source comparison, not an inference from the attached snapshot.

## Incorrect tensor base in the statement

For ring maps `R→S→S′` with the second map formally étale and an `S`-module `M`, the definition of the extended module must be **`M′=S′⊗_S M`**. The printed definition instead uses tensor product over `R`.

The printed statement is false even in order zero. Take a field `k`, let `R=k`, let `S=S′=k[x]`, let the second map be the identity, and let `M=S`. Identity maps are formally étale. Since zeroth principal parts of a module are that module, the printed left side is `S`, whereas the printed right side is `S⊗_k S`. As an `S`-module through the first factor, the latter is free with the infinite basis given by powers of the second variable. It cannot be isomorphic to the rank-one module `S`. This checks a theorem-statement defect, not merely cosmetic notation.

With tensor product over `S`, the intended module statement follows from the preceding diagonal-algebra result and the principal-parts diagonal formula. Its proof's fourth equality requires exactly this corrected module definition.

## Additional printed proof slips

The last term of the displayed proof uses `P^k_{S′/R′}` although no ring `R′` was introduced; it must use `R`. In the final extension paragraph, the displayed target and the two tensor products defining `1⊗γ` must use tensor product over `S`, consistently with the statement's extension target and the corrected base-change module. This is distinct from the tensor products over `R` inside the diagonal-algebra construction, which are correct and must not be globally replaced.

## Safe neighboring input, with its one notation correction

Tag **0H93**, current Lemma 10.150.7, gives exactly the diagonal-algebra isomorphism needed by the finite-jet construction. The complete supplied statement and proof were read in the pinned source, lines 41288–41316, and on the official [0H93 page](https://stacks.math.columbia.edu/tag/0H93). Its displayed isomorphism and proof use the same base `R` throughout and are correct. The initial definition of the second diagonal ideal nevertheless prints an undefined `R′` in one tensor-product subscript; that isolated subscript must also be `R`.

Exact cache: `research_cache/paper13/Stacks_0H93_pinned_exact_excerpt.tex`, SHA-256 `224bee048f286d240d6c53533dbf52bb600b1d387fd91fdb1ec1c2a95d7bd910`. Official HTML SHA-256: `8abd8e65a956fe378679e1a2452d8d7fb2c84db638c494a6f3bb1487448c37d6`, fetched at 22:48:37 UTC with status 200. Both readings confirm the isolated undefined-subscript slip. The correct diagonal-algebra isomorphism in 0H93 suffices for the frame-torsor paper; there is no need to depend on the false literal module formulation in 0H94.

The appropriate repair is therefore local: correct the module tensor base and the listed undefined or inconsistent subscripts. It does not change the intended étale invariance theorem, and it does not require re-proving that known theorem in the paper.

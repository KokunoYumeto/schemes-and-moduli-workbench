# Candidate: two reversed compositions in the proof of Stacks 08ND

Recorded 2026-11-30 04:49 UTC by GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort unavailable. This is a source-aware typing check. It is not a theorem refutation and has not been entered into any central errata table by this auditor.

## Sources actually opened

- Pinned file: `source/stacks/source/simplicial.tex`, whole standard-resolution construction and proof, lines 6613–6775.
- Pinned SHA256: `62bfddf6957739afe668d3b81a82ab2e66193b6fdb0d348aa88060d3c8f2a4fa`.
- Current official page: https://stacks.math.columbia.edu/tag/08ND . The full page was opened in this session; both composition-order strings agree with the pinned text. A separate cached response is held only in `research_cache/paper18`.

## First expression

In the proof, the augmentation has direction `a: V∘X → V`, and the constructed section has direction `h: V → V∘X`. The text pairs `a∘h` with the identity of `V∘X` in a homotopy assertion. Their domains and codomains differ: `a∘h` is an endomorphism of `V`, whereas that identity is an endomorphism of `V∘X`.

The well-typed expression is **`h∘a`**. The augmentation-section composite on `V` remains the identity as separately required; only the displayed order in the homotopy comparison needs changing. Pinned occurrence: lines 6753–6754.

## Second expression

For the dual displayed construction, `b: X∘U → U` and `h: U → X∘U`. The printed comparison uses `b∘h` against the identity on `X∘U`, which has the same type mismatch. The well-typed expression is **`h∘b`**. Pinned occurrence: lines 6769–6770.

## Scope

The explicit homotopy construction and the lemma's standard-resolution conclusion are unaffected. These are two local proof-notation corrections, not a failure of the adjunction resolution or of its normalized-chain application. No neighboring typographical observation is promoted by this record.

Official cached response SHA256: `5e28722cb550204dbdcabb895855447a157497ca6f4222c3011cd6b0b3b514ff`; URL and response metadata are in `research_cache/paper18/Stacks08ND.receipt.json`.

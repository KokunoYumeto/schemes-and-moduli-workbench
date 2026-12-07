# Final source clarification referee — paper 01

Reviewer: `/root/trace_source_audit`. Review date: 2026-12-07 UTC.

## Exact artifact

The checked source is `next_version/lidskiis_trace_formula_and_the_fuglede_kadison_determinant.tex`, SHA256 `fd6f1dd147b7fa2039faf7ec93b489e37852ac7e0e5b7e86062914764d7f4373`. The three edits are those in `records/FINAL_SOURCE_CLARIFICATIONS.diff`. The fresh historical-source evidence is documented in `records/PRIMARY_SOURCE_FOLLOWUP.md` (SHA256 `b77096da049a89d84dbbd6051fe9ad5272a6808a81a27849267e29985e8215a3`).

## Findings on the three edits

### 1. Attribution of the supplied three-step proof

The new text says that the inputs appear in the 1956 article, identifies the three-step proof as supplied in the current paper, and declines to attribute that proof to the article. Its wording makes a bounded attribution decision and avoids the previous unrestricted claim that the deduction is absent from the article.

**Literal and attribution review: pass.** This worker checks the scope of this replacement and its consistency with the current paper's explicitly supplied three-step argument. The separate whole-article worker supplies the fresh 1956 source verification of the first sentence; this referee note does not reclassify that worker's reading as a fresh whole-article reading by `/root/trace_source_audit`. The present worker's fresh primary follow-up concerns the five historical witnesses listed in that record.

### 2. PTT p.18 derivation versus the p.13 Hilbert assertion

The replacement expressly says that the displayed derivation on p.18 does not itself establish vanishing of the residual exponential for every trace-class Hilbert operator, and immediately acknowledges that p.13 already asserts Hilbert genus zero.

**Primary-source and literal review: pass.** The freshly inspected fourth-printing images show exactly the relevant relationship: original p.13 contains the Hilbert genus-zero assertion; original p.18 writes the general canonical product with its linear exponential and, under summable eigenvalues, the residual exponent as the trace minus the eigenvalue sum. The revision confines the observation to the displayed derivation. It no longer permits the mathematical reading that a nonzero residual exponent actually occurs for a trace-class Hilbert operator. The surrounding statement remains limited to the inspected passages and printing.

Evidence: PTT original Chapter II pp.13 and18, corresponding to PDF pages214 and219; the whole local passage pp.13–22 was directly inspected. Source PDF SHA256 `85b3ba9324fbadcd41c55090a20e7fdf3e886318c838aff2311ea78755ea2802`.

### 3. Lidskii's knowledge of the relevant facts

The replacement says that the relevant facts became known to Lidskii after the paper was prepared for press. It does not assert when he obtained or read each cited work.

**Primary-source and literal review: pass.** The original p.487 image supports that wording. The preceding mathematical discussion cites Weyl (reference11); the footnote points to Grothendieck's memoir (reference12); the next sentence states that the relevant facts became known after preparation for press. The receipt line23XI1958 supplies no separate date for that endnote. The revision accurately preserves this evidentiary limit.

Evidence: original Lidskii pp.485–487 directly inspected, especially printed487/PDF23 of the downloaded issue. Source PDF SHA256 `4521cbb2c8b757a8eed1ee9cf121c2f22b75d65c4c1a2d929d2f104e88d6fbaa`.

## Disposition

The three wording replacements pass this bounded literal/attribution review. The PTT and Lidskii replacements also pass this worker's fresh direct primary-source check. Verification of the 1956 input statement remains credited to the separate whole-article worker. No further source-text change is requested by this referee.

This note closes only the specified clarification gate. The final PDF page review is separately recorded in `records/PAGE_REVIEW.json`; Brown's original topology, PTT first-printing collation, undated-leaf history and the two uncertain cote1 exponents retain the limits already recorded elsewhere. No source, PDF or external application was modified in this review.

## Additional integrity metadata

- Clarification diff SHA256: `1ac62bb7dd0d6d75192b4aaf5e553fe790288414045d7886798e68fe4533b048`.
- Fresh primary follow-up SHA256 rechecked: `b77096da049a89d84dbbd6051fe9ad5272a6808a81a27849267e29985e8215a3`.

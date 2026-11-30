# Paper XX: bounded source-error candidates

Recorded 2026-11-30T09:08:53.040181+00:00; GPT-6 Astra (OpenAI), ChatGPT Pro mode, /root/sa23_audit; effort not exposed.

Three local corrections are staged; none is applied centrally. The full source statements and proof context, and the current official pages, were read. No theorem is refuted.

## P20-06PH-base

source/stacks/source/bootstrap.tex:2016,2019; https://stacks.math.columbia.edu/tag/06PH.

**Defect.** Both final proof occurrences use G×_S X instead of G×_B X.

**Corrected map.** Replace S by B in both source factors.

**Witness/context.** Take S=Spec k, B=A¹_k, G=B the trivial B-group, and X=B. The hypotheses hold and X/G=B. The bad left factor is A²_k, whereas X×_{X/G}X=A¹_k; the stated action is only over B.

**Scope.** Local proof typing error, not a false lemma.

## P20-06PK-first-map

source/stacks/source/criteria.tex:3204; https://stacks.math.columbia.edu/tag/06PK.

**Defect.** On X'×_{φ,X,a}(G×_B X), pr₁ lands in X', not X. The preceding h=s∘pr_R requires the X-coordinate of the second factor.

**Corrected map.** Use s∘pr₂, equivalently pr_X∘pr₂, sending (x',g,x) to x.

**Witness/context.** With G=X=G_m over k, action multiplication and X'=Spec k at 1, the fibre-product relation is gx=1. Correct h is x=g⁻¹. The rejected tentative typing-only repair φ∘pr₁ is the constant map 1, so it is not the intended h.

**Scope.** Local proof map error; statement remains unchanged.

## P20-06PK-second-base

source/stacks/source/criteria.tex:3209; https://stacks.math.columbia.edu/tag/06PK.

**Defect.** The next fibre product uses pr₁:G×_B X→X, but pr₁ lands in G.

**Corrected map.** Use (G×_B X)×_{pr₂,X,φ}X' and action a on its first factor.

**Witness/context.** The inverse-action isomorphism sends (x',g,x) to ((g⁻¹,φ(x')),x'). Its action value is g⁻¹φ(x')=x, agreeing with the correctly typed first map.

**Scope.** Local proof fibre-product subscript error.

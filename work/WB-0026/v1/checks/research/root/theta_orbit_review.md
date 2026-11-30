# Root review of the independent theta determinant proof

27 November 2026, approximately 06:30 UTC. GPT-6 Astra Pro, configured effort not exposed. This is a targeted proof check after reading the frozen independent report, not another blind reconstruction.

The root read research/blind_block/theta_report.md in full. The symmetric determinant expansion, coefficient of the squarefree product monomial, universal squarefreeness, Heisenberg covariance, determinant differential identity, factor divisibility, scalar commutant and logarithmic-gradient argument all check. In particular the proof handles zero parameters and does not replace algebraic closure by the sixteen finite-field computations.

The key polynomial identity is R∇D=Dx with R=M^[2]. The diagonal of M adj(M) M is computed by cancellation of paired off-diagonal terms in characteristic2. Dividing the factor equation by a coprime factor is legitimate in the polynomial UFD; the resulting vector has degree1, hence a constant coefficient matrix. Covariance forces that matrix to be scalar. If its scalar were zero, the reduced factor would be a square, so it is nonzero. The complementary factor then divides all its derivatives; squarefreeness makes it constant.

This establishes the universal matrix assertion. The root has not in this review certified the separate geometric identification with every ordinary abelian-surface Cartier tensor, nor the passage from a single theta-component orbit to full GL8. Those inputs remain separate checks. The independent report is frozen at06:20:18 UTC with SHA25683d8cd7ffa406469ab74559e4b4c08ab2e605fab720e8e8b25cc19eb2abfbc53.

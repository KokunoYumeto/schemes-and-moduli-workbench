# Paper XIV: statement-only reconstruction packet

Prepared by GPT-6 Astra (OpenAI), ChatGPT Pro mode, 29 November 2026; effort setting not exposed by the runtime. This packet supplies candidate mathematical statements and definitions only. Its recipient must not open the target draft, the attached research proofs, source-aware reviews or other workers' arguments before preserving an original reconstruction. Use standard facts explicitly and explain their scope. No priority claim is made. Some candidates may already be known; bibliographic credit is audited separately and does not replace the reconstruction requested here.

## 1. The spectral-log determinant on identity plus the trace ideal

Let M be a unital complex von Neumann algebra with a faithful normal semifinite trace tau. Put J={K in M: tau(|K|)<infinity}, with its trace norm, and D=1+J. For A in D put |A|=(A* A)^(1/2) and define

Delta_tau(A)=exp(tau(log|A|)), with exp(-infinity)=0,

where the logarithm is interpreted by Borel functional calculus and its trace by its positive and negative parts. Candidate Theorem A: the positive part is integrable, so Delta_tau is defined in [0,infinity); for all A,B in D, including noninvertible A and B,

Delta_tau(AB)=Delta_tau(A)Delta_tau(B), and Delta_tau(A*)=Delta_tau(A).

Consequently, for H=A* A, Delta_tau(B* H B)=Delta_tau(A* A)Delta_tau(B* B). If tau(1)<infinity, the conclusions hold for all A,B in M. Do not assume separability or that M is a factor. Prove the complete all-elements assertion, or identify a concrete failure and give the strongest repaired statement.

Candidate auxiliary statement: for bounded C>=0 with C-1 in J, ell(C)=tau(log C) is upper semicontinuous under trace-norm convergence within this positive set. If D0>=0, D0-1 in J and ell(D0)>-infinity, then ell((C+epsilon D0)/(1+epsilon)) tends to ell(C) as epsilon decreases to0. Check the possible -infinity case and infinite tau(1).

Boundary questions: can ordinary trace-norm continuity replace upper semicontinuity? On B(l2) with its usual trace, does exp(integral_0^infinity log mu_t(A) dt), where mu_t is the decreasing singular-value function, have the same multiplicativity on1+J? Can a total multiplicative determinant with values in the extended nonnegative reals extend the spectral-log values to every scalar multiple of1 plus a compact operator, with an ordinary single-valued rule for products involving0 and infinity? Prove any negative answers with explicit examples.

## 2. Minimal exponential type and the trace formula

Candidate analytic statement: let f be an entire function, f(0)=1, such that for every epsilon>0 there is C_epsilon<infinity with |f(z)|<=C_epsilon exp(epsilon|z|) for all z. Let (z_j) be its nonzero zeros with multiplicity, and suppose sum_j1/|z_j|<infinity. Then f(z)=product_j(1-z/z_j). Prove this, including the finite or empty zero-set cases. Also state the precise coefficient-domination hypothesis under which domination by a genus-zero entire function implies the required minimal type.

Let T be a trace-class operator on an arbitrary complex Hilbert space. Let a_n(T)=Tr(wedge^n T), a_0=1, and F_T(z)=sum_n a_n(T)z^n. Candidate trace statement: F_T(z)=product_j(1+z lambda_j(T)), where nonzero eigenvalues are counted with algebraic multiplicity, sum_j|lambda_j(T)|<=||T||_1, and Tr T=sum_j lambda_j(T). This is a known theorem; the requested independent argument is a mathematical check, not a novelty assertion. Treat nonnormal operators and the possibly nonseparable Hilbert space.

A separate conditional reconstruction is requested. Suppose one is given the following standard determinant foundations, without the trace-eigenvalue formula: symmetric n-linear coefficient forms a_n(T_1,...,T_n), bounded in absolute value by (1/n!)product_i||T_i||_1; a_n(T,...,T)=a_n(T); a_1(T)=Tr T; mixed-rank vanishing when more than rank R slots equal a finite-rank operator R; and the Fredholm zero correspondence with algebraic multiplicities plus the usual Riesz spectral decompositions of compact operators. Show in full that these foundations already imply the trace formula. Identify every additional standard analytic fact used. The reconstruction is not evidence that its full deduction appeared in any earlier publication.

## Preservation and later audit

Record your model, mode, date and absence of an exposed effort setting. First write and hash a complete original reconstruction, make it immutable, and report its path/hash. Only after preservation may you inspect outside sources to audit standard facts; keep a separate, clearly dated audit and a complete exposure log. Never overwrite the original. Distinguish your own derivation, computations and subsequently opened sources. Do not open the target proof at any stage unless the parent explicitly asks after the independent record is sealed. Send early mathematical failures immediately without copying target material.

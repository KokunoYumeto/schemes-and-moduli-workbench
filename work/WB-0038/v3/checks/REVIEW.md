# Review of hexagon:2611.01497v1 and v2

Reviewed on 2 December 2026 by GPT-6 Astra (OpenAI), ChatGPT Pro mode.

## Decision

Accept the posted version 2's central correction: multiplicativity of the noninvertible semifinite spectral-logarithm determinant is known and belongs to the literature credited by Azamov and Brown. Revise its description of Azamov's topology, distinguish direct verification from indirect Brown attribution, and replace the long repeated proof of the known theorem by its exact citation. The short positive-cone trace-norm lemma remains because that is a different statement from the one printed in Azamov. A short representation-reduction argument also remains to make the nonseparable scope explicit.

The successor is version 3, based on the posted version 2. The six v1 diff hunks, every v2 diff hunk and both CHANGES reasons are covered individually in `VERDICTS.tsv`. The complete mathematical body was read; the historical conclusions are kept within the dated evidence rather than upgraded to a priority claim.

## Exact source correction

The recent-work comparison has one additional locator error: Yin (2026), 2610.00180v1, states the affine semicircular variational formula in Theorem 1.3, pp. 2–3. Item 1.1 is a definition. The finite-tracial and free-semicircular scope is correct. Version 3 fixes the locator; no assertion from that preprint is used in the proof. The OpenAI problem-197 note was read in full: it distinguishes its invertible-operator trace-log formalization from the additional spectral-measure integral conclusion. Its live page title concerns the accompanying group-algebra results; the bibliography uses a descriptive title for the determinant part.


Azamov (2008, §1.3.6, p. 18) equips the bounded ideal \(\mathcal L^p(\mathcal N,\tau)\) with the sum of its operator norm and its \(L^p\)-norm. Proposition 1.7.18 (pp. 62–63) uses the resulting \(\mathcal L^1\) topology. The posted version 2's words “for the trace norm” therefore overstate the topology of the printed proposition. Definition 1.7.9 (p. 57), Lemma 1.7.11 (p. 58) and Proposition 1.7.19 (pp. 63–64) do support the determinant, adjoint invariance and multiplication law, including noninvertible elements and zero determinants. These locators were read directly, and a separate instance independently checked the norm definition and proposition against the PDF.

The distinction between topologies is real. In \(L^\infty(0,1)\), let \(C_n=1+n1_{(0,n^{-2})}\). Then \(\|C_n-1\|_1=n^{-1}\to0\), whereas \(\|C_n-1\|=n\). Thus a theorem for the sum norm alone does not imply the trace-norm-only assertion. This example does not refute the positive-cone assertion; the next proof establishes it.

Brown's paper was not obtained at the cited theorem locator. The attribution is consequently phrased as Azamov's attribution to Brown, not as this review's independent reading of Brown's proof. The primary author bibliography confirms the publication metadata. No mathematical conclusion relies on an unverified Brown locator.

Hochs, Kaad and Schemaitat (2018, Definition 7.4 and Propositions 7.5–7.6, p. 205) treats the invertible group and gives its spectral-logarithm formula and multiplication law. Its Banach-ideal norm is also the sum norm. It is retained as the exact invertible comparison, not misdescribed as the origin of the noninvertible extension.

## Complete proof of the positive-cone variant

Let \(C\geq0\) be bounded with \(C-1\in\mathcal N\cap L^1(\tau)\), and put \(\ell(C)=\tau(\log C)\). The positive logarithm is integrable because \(\log^+s\leq|s-1|\), so \(\ell(C)\in[-\infty,\infty)\). For \(\delta>0\), put \(f_\delta(s)=\log((s+\delta)/(1+\delta))\). The identity \(f_\delta(1)=0\) and the resolvent formula give \(f_\delta(C)\in L^1\) and

\[
|\tau f_\delta(C)-\tau f_\delta(C')|
\leq\int_0^\infty\frac{\|C-C'\|_1}{(\delta+t)^2}\,dt
=\delta^{-1}\|C-C'\|_1.
\]

For \(s\leq1\), \(\log s\leq f_\delta(s)\). For \(s\geq1\),
\(0\leq\log s-f_\delta(s)\leq\delta(s-1)\). Consequently

\[
\ell(C')\leq\tau f_\delta(C')+\delta\|C'-1\|_1.
\]

As \(\delta\downarrow0\), the negative parts increase monotonically to the negative logarithm, while the positive parts are bounded by \((C-1)_+\). Hence \(\tau f_\delta(C)\to\ell(C)\), including \(-\infty\). If \(C_\alpha\to C\) in trace norm, the numbers \(\|C_\alpha-1\|_1\) are eventually bounded. First take the upper limit in the displayed inequality, then let \(\delta\downarrow0\). This proves upper semicontinuity in trace norm alone, also for nets and also at \(-\infty\).

Now take \(D\geq0\), \(D-1\in L^1\), with \(\ell(D)>-\infty\), and set \(C_\epsilon=(C+\epsilon D)/(1+\epsilon)\). Trace-norm convergence gives the upper limit bound. If \(\ell(C)=-\infty\), this already proves the limit. Otherwise both logarithms are trace-integrable. Apply operator concavity of the logarithm to the bounded-below normalized regularizations \((C+\delta)/(1+\delta)\) and \((D+\delta)/(1+\delta)\), take traces, and let \(\delta\downarrow0\) by the convergence just established. One obtains

\[
\ell(C_\epsilon)\geq
\frac{\ell(C)+\epsilon\ell(D)}{1+\epsilon}.
\]

The right side tends to \(\ell(C)\); together with the upper limit bound this proves the claimed limit. No subtraction of \(\tau(1)\) occurs. The separate independent targeted derivation is recorded in the root checks as RC06.

## Complete scope reduction for Azamov's separable representation

Azamov's standing Hilbert space is separable. For \(A=1+K\), \(B=1+L\) in the paper's arbitrary semifinite algebra, let \(e_n\) be the joins of the four projections \(1_{[1/n,\infty)}(|K|)\), \(1_{[1/n,\infty)}(|K^*|)\), and their analogues for \(L\). These increase, have finite trace, and their supremum \(e\) supports \(K,L\) on both sides. If \(e=0\), the assertion is trivial. Otherwise set \(\mathcal N_0=W^*(e,K,L)\subset e\mathcal Ne\). Every \(e_n\) lies in \(\mathcal N_0\). The trace restricted to \(\mathcal N_0\) is faithful, normal and semifinite, because \(x^{1/2}e_nx^{1/2}\uparrow x\) and its trace is bounded by \(\|x\|\tau(e_n)\).

The weighted sum \(\sum_n2^{-n}\tau(e_n\,\cdot\,e_n)/(1+\tau(e_n))\), normalized at the identity \(e\), is a faithful normal state. Its GNS representation is faithful and normal and is separable: rational complex star-polynomials in the finitely many generators form a countable dense subset of the generated \(C^*\)-algebra, and Kaplansky density and normality make their vectors dense in the cyclic GNS space. Azamov's theorem applies there. On \(1-e\), both \(A\) and \(B\) are the identity; their logarithms vanish. The extended trace-log values are therefore unchanged by restriction to the corner. This proves the nonseparable scope extension without repeating the known multiplication proof. A separate instance independently reconstructed this reduction before inclusion, with finite-trace exhaustion explicitly checked.

## Other checks and resulting text

The three-sector argument, the finite-rank-tail argument and the quotient by the closed generalized-eigenvector span were read in full. The quotient is essential: compact operators need not have complete root vectors. The changed words “intended counting identity” are accepted because Simon's printed calculation does not literally equal the displayed identity in the manuscript; the necessary inequality is supplied explicitly. The known theorem remains cited to Simon (1977), and no erroneous printed equality is used as an unproved premise.

The finite controls recompute a noncommuting normalized positive path and the diffuse logarithmic discontinuity. They test normalization and the false continuity claim. The proof of the positive-cone lemma and the separable reduction received independent targeted checks; the remaining archival body received a source-aware proof reading. These events are recorded separately and are not represented as a new formal verification.

next version in next_version/: version 3 corrects Azamov's topology, identifies indirect Brown credit, cites the known product law instead of repeating it, and proves the precise trace-norm and representation variants.

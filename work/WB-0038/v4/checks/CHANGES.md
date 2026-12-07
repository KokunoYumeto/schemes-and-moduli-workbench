# Changes for hexagon:2611.01497, version 5

Version 5 corrects the explanation of normalized logarithms, restricts two claims that extended beyond the proved counterexamples, corrects the page range for the invertible semifinite determinant, and acknowledges the reported earlier semicontinuity result while stating exactly which topology comparison remains unverified. It also qualifies the Azamov citation and supplies the completed-L1 definition and noninvertible proof repairs needed to use it. The main theorem statements and their existing proofs are retained. The existing title already states the main finding and remains the working title.


## Change 1: running head; version date

Kind: presentation.

### Old text

```tex
\fancyhead[R]{\small Version 4}
```

### New text

```tex
\fancyhead[R]{\small Version 5}
```

Reason: Identify the corrected next version.

Check: Literal metadata check; the source title, licenses and record links are retained.

## Change 2: title footnote, original lines 35–36

Kind: presentation.

### Old text

```tex
GPT-6 Astra (OpenAI), ChatGPT Pro mode; this version was rewritten in full by Claude Opus~5.5 (Anthropic) at effort
```

### New text

```tex
GPT-6 Astra (OpenAI), ChatGPT Pro mode; version~4 was rewritten in full by Claude Opus~5.5 (Anthropic) at effort
```

Reason: Preserve the attribution to the author of version 4 without attributing this audit’s edits to that author.

Check: Compared with the original provenance and closing history.

## Change 3: date, original line 39

Kind: presentation.

### Old text

```tex
\date{Version 4, 6 December 2026}
```

### New text

```tex
\date{Version 5, 7 December 2026}
```

Reason: Identify this prepared version; 7 December is the user-facing Europe/Berlin date.

Check: Clock and client timezone checked.

## Change 4: HKS reference locator, original lines 117–118

Kind: credit and citation.

### Old text

```tex
p.~205]{HKS2018}
```

### New text

```tex
pp.~204--205]{HKS2018}
```

Reason: Definition 7.4 is on p. 204; Propositions 7.5–7.6 are on p. 205.

Check: Publisher PDF, Annals of K-Theory 3 (2018), pp. 204–205, read by root and source reviewer.

## Change 5: Theorem A outline, original lines 149–151

Kind: presentation.

### Old text

```tex
For general $T$, the generalized
eigenvectors of nonzero eigenvalues span a closed subspace $M$ on which $T$ is triangular with the eigenvalues on
the diagonal,
```

### New text

```tex
For general $T$, the closed span $M$ of the generalized
eigenvectors of nonzero eigenvalues carries a triangular restriction of $T$ with the eigenvalues on
the diagonal,
```

Reason: Specify the closure used in the proof. The algebraic span alone need not be closed.

Check: The proof defines M as the closed span and builds an orthonormal basis from invariant finite-dimensional flags.

## Change 6: Theorem B topology and credit paragraph, original lines 164–165

Kind: credit and citation.

### Old text

```tex
This uses the trace norm alone, where Azamov's semicontinuity uses the sum of operator and trace norms; trace norm
does not control operator norm in a general semifinite algebra, so the statement is genuinely different.
```

### New text

```tex
The identity map from the sum-norm topology to the trace-norm topology is continuous, since
$\|K\|_1\leq\|K\|+\|K\|_1$. Its inverse need not be continuous: in $L^\infty(0,1)$ the positive functions
$C_n=1+n\mathbf1_{(0,n^{-2})}$ satisfy $\|C_n-1\|_1=1/n$ and $\|C_n-1\|=n$.
Thus Azamov's stated topology alone does not give the assertion of Theorem~\ref{thm-positive-cone}.
There is a relevant earlier account on logarithmically integrable operators: in their type~$\mathrm{II}_\infty$
factor setting, \citet[\S6, p.~958]{DykemaKalton2005} report Brown's upper semicontinuity of the determinant of
$1+T$ in the natural topology on $\mathcal L_{\log}$. For the explicit metric
$d_{\log}(S,T)=\tau\log(1+|S-T|)$ used by
\citet[\S4, Proposition~4.7, pp.~7--9]{DykemaSukochevZanin2015}, the affine injection $C\mapsto C-1$,
with inverse $T\mapsto1+T$ on its image, satisfies
\[
 d_{\log}(C-1,A-1)\leq\|C-A\|_1,\qquad
 \Delta_\tau(1+(C-1))=\exp\ell(C).
\]
The inequality follows from $\log(1+s)\leq s$. We have not checked Brown's original topology against this
explicit metric, and make no priority claim for the semicontinuity statement. The proof below treats the stated
arbitrary semifinite setting directly.
```

Reason: C2: replace unsupported novelty positioning by exact topology maps, acknowledge the Dykema–Kalton report of Brown, and retain the unverified comparison with Brown’s original topology.

Check: Independent B proof, source audit and final literal referee; explicit affine injection and metric inequality; primary DK §6 p.958 and DSZ §4 Proposition4.7.

## Change 7: Theorem B normalization explanation, original lines166–169

Kind: mathematics.

### Old text

```tex
The
normalization matters: adding $\epsilon$ to $C$ without dividing by $1+\epsilon$ would subtract $\epsilon$ times
$\tau(1)$, which may be infinite. The proof bounds a regularized logarithm $\log\bigl((s+\delta)/(1+\delta)\bigr)$ by
the resolvent identity, which gives the upper bound, and uses operator concavity of the logarithm for the lower
bound along the normalized paths.
```

### New text

```tex
The normalization preserves the domain because
$\bigl((C+\epsilon1)/(1+\epsilon)\bigr)-1=(C-1)/(1+\epsilon)\in\J$.
The functional-calculus identity is
\[
 \log\Bigl(\frac{C+\epsilon1}{1+\epsilon}\Bigr)
 =\log(C+\epsilon1)-\log(1+\epsilon)1.
\]
For $\tau(1)=\infty$, the two terms on the right can have infinite traces even though their difference is
trace class; the trace must be taken after subtracting the operators. The proof bounds the regularized
logarithm by the resolvent identity and uses operator concavity of the logarithm for the lower bound along the
normalized paths.
```

Reason: M1: the scalar logarithm subtraction is log(1+epsilon), not epsilon; separate infinite traces cannot be subtracted.

Check: Independent B proof and final literal referee. C=1, epsilon=1 detects the old coefficient; tracing the combined operator yields0 in this control.

## Change 8: Section 5 opening, original lines 386–387

Kind: mathematics.

### Old text

```tex
The examples prove Theorem~\ref{thm-failures}, part by part, and show that no limiting argument can replace the
normalized regularization of Theorem~\ref{thm-positive-cone}.
```

### New text

```tex
The examples prove the five assertions of Theorem~\ref{thm-failures}. Example~\ref{example-discontinuity}
shows that trace-norm convergence alone does not imply convergence of the determinant; convergence along the
paths in Theorem~\ref{thm-positive-cone} follows from its proof.
```

Reason: M2: the old universal claim excludes valid alternative regularizations. The spectral floor C_delta=max(C,delta 1) gives another limit construction.

Check: For 0<delta<1, |C_delta-1|<=|C-1|, |log C_delta|<=delta^{-1}|C-1| and ||C_delta-C||_1<=delta/(1-delta)||C-1||_1; positive logarithms are unchanged and negative parts increase to those of log C. Independent B worker and referee checked the counterargument and the bounded replacement.

## Change 9: Section 7 opening, original lines 498–500

Kind: mathematics.

### Old text

```tex
The product laws above hold on their stated domains, and the extensions beyond them are refuted by
Theorem~\ref{thm-failures}; nothing mathematical is left open. The open question is historical: the date and
circulation of the cote~1 leaves.
```

### New text

```tex
The product laws above hold on their stated domains. Theorem~\ref{thm-failures} refutes the particular extensions
and continuity assertions specified in its five parts, and the mathematical questions formulated in this paper
have been answered. The historical question that remains is the date and circulation of the cote~1 leaves.
```

Reason: M3: the old wording claims to exclude all larger multiplicative domains. The bounded domain E={zA: |z|=1, A in 1+J} admits the same spectral-logarithm determinant and product law.

Check: The multiplication map (z,A)->zA satisfies |zA|=|A| and (zA)(wB)=zwAB. For infinite trace, z1 lies outside 1+J when z is not 1, but lies in E. The known product law on 1+J therefore proves the extension; original closing claim is refuted, revised restricted claim follows directly from Theorem C.

## Change 10: closing history, original line 522

Kind: presentation.

### Old text

```tex
This version~4 was rewritten in full
```

### New text

```tex
Version~4 was rewritten in full
```

Reason: Keep the historical attribution accurate in version 5.

Check: Literal comparison with version history.

## Change 11: closing novelty description, original line 524

Kind: credit and citation.

### Old text

```tex
rather than as lettered results, the new results are Theorems~\ref{thm-foundations}--\ref{thm-failures} with an
```

### New text

```tex
rather than as lettered results, the results proved here are Theorems~\ref{thm-foundations}--\ref{thm-failures} with an
```

Reason: Do not collectively call the three results new when a relevant semicontinuity antecedent has been located.

Check: The literature record distinguishes the direct proof, reported antecedent, and unverified Brown topology.

## Change 12: closing audit sentence after original line 532

Kind: presentation.

### Old text

```tex
address \url{\recordurl}; external sources are cited, not redistributed.
```

### New text

```tex
address \url{\recordurl}; external sources are cited, not redistributed.
On 6--7 December 2026, GPT-6 Astra Pro (OpenAI), in a ChatGPT Work session whose exact effort setting was not
exposed, audited version~4, reconstructed Theorems~\mbox{A--C} independently from their statements through separate
instances, corrected the normalization explanation and two overbroad concluding claims, added the bounded
semicontinuity credit and the HKS page correction, supplied the explicit corrections to Azamov's determinant
definition and noninvertible argument, and had separate instances check the revised wording and argument.
```

Reason: Record this audit and its corrections without claiming human verification or a nonexistent effort selector.

Check: Check events and recovered independent proofs; final literal source referee recorded separately before closure. The final A–C range is kept together typographically; removing only its mbox command reproduces the mathematically refereed source hash82cf431a3e50644fe135f8f06d038fa6ecd736840c42e76e130e60e36e55fc83 exactly.

## Change 13: bibliography entries after de la Harpe

Kind: credit and citation.

### Old text

```tex
\bibitem[Fack(1983)]{Fack1983}
```

### New text

```tex
\bibitem[Dykema and Kalton(2005)]{DykemaKalton2005}
Kenneth~J. Dykema and Nigel~J. Kalton.
\newblock Sums of commutators in ideals and modules of type {II} factors.
\newblock \emph{Annales de l'Institut Fourier}, 55\penalty0 (3):\penalty0 931--971, 2005.
\newblock \doi{10.5802/aif.2118}.

\bibitem[Dykema et~al.(2015)Dykema, Sukochev, and Zanin]{DykemaSukochevZanin2015}
Ken Dykema, Fedor Sukochev, and Dmitriy Zanin.
\newblock Algebras of log-integrable functions and operators.
\newblock arXiv:1509.03360v1, 2015.
\newblock \url{https://arxiv.org/abs/1509.03360v1}.

\bibitem[Fack(1983)]{Fack1983}
```

Reason: Add the two sources used for the qualified semicontinuity account.

Check: Metadata checked against the publisher PDF and arXiv version 1.

## Change 14: records/SOURCES.tsv, Groth1951CR, GrothPTT1955 and GrothTrace1961 rows

Kind: presentation.

### Old text

```tex
The citation text contains https://webusers.imj-prg.fr/ leila.schneps/... and the address field stops at https://webusers.imj-prg.fr/.
```

### New text

```tex
The three citation and address fields use the complete ~leila.schneps URLs shown in records/SOURCES.diff.
```

Reason: P1: restore the three links truncated by tilde/space extraction. The manuscript bibliography already has the correct links.

Check: Literal comparison of keys and full URLs against the original TeX bibliography. This repairs the address, without claiming every endpoint was retrievable.

## Change 15: Theorem A attribution, original v4 line145

Kind: credit and citation.

### Old text

```tex
These inputs are all printed in 1956; the deduction from them is not, and we do not attribute it to the article.
```

### New text

```tex
These inputs appear in the 1956 Fredholm article. The three-step proof that follows is supplied here;
we do not attribute that proof to the article.
```

Reason: Specify that the attribution concerns the three-step proof here. The article contains other finite-dimensional and determinant/trace deductions. This is a scope clarification, not a new finding that the original theorem is false.

Check: Complete primary-article reading by prompt_requirements: printed319–384; finite-dimensional identities p331, determinant/trace identity p350, integral coefficients p375 and nuclear-space order-zero assertion p383 recorded.

## Change 16: Proposition6.1 source comparison, original v4 lines466–468

Kind: credit and citation.

### Old text

```tex
exponential involving the nuclear trace, which is not removed for every trace-class Hilbert operator, and the
question on p.~20 concerns the general Banach-space case.
```

### New text

```tex
exponential involving the nuclear trace; that displayed derivation does not itself establish its vanishing
for every trace-class Hilbert operator, whereas p.~13 already asserts Hilbert genus zero. The question
on p.~20 concerns the general Banach-space case.
```

Reason: Make the statement explicitly about the printed derivation, consistently with the Hilbert genus-zero assertion already recorded from p13. It must not be read as asserting a nonzero residual exponent for a trace-class Hilbert operator.

Check: Fresh fourth-printing page images, ChapterII pp13–22, PRIMARY_SOURCE_FOLLOWUP.md; literal source referee passed in records/FINAL_SOURCE_CLARIFICATION_REFEREE.md.

## Change 17: Lidskii endnote description, original v4 lines482–484

Kind: credit and citation.

### Old text

```tex
and 12 \citep[p.~487]{Lidskii1959}, and say he learned of them after preparing the paper for press; the receipt line,
```

### New text

```tex
and 12 \citep[p.~487]{Lidskii1959}, and say that the relevant facts became known to him after the paper
was prepared for press; the receipt line,
```

Reason: Match the literal content of the endnote: it concerns learning the facts, without claiming when the author acquired or read each cited work.

Check: Fresh original p487 image, PRIMARY_SOURCE_FOLLOWUP.md; literal source referee passed in records/FINAL_SOURCE_CLARIFICATION_REFEREE.md.

## Change 18: Theorem 1.2 citation, original v4 lines114–116

Kind: credit and citation.

### Old text

```tex
We use \citet[Definition~1.7.9, Lemma~1.7.11 and Proposition~1.7.19, pp.~57--58, 63--64]{Azamov2008} for the
definition, the adjoint invariance and the multiplicativity, zero values included. 
```

### New text

```tex
We use \citet[Definition~1.7.9, Lemma~1.7.11 and Proposition~1.7.19, pp.~57--58, 63--64]{Azamov2008} for the
definition, the adjoint invariance and the multiplicativity, zero values included, with the definition and
continuity-proof corrections given in Section~\ref{sec-semifinite}. 
```

Reason: C3: the original citation did not disclose the bounded-ideal zero clause or the proof errors in the cited noninvertible argument.

Check: Fresh primary PDF definition/glyph and pp61–64; explicit T(x)=x and scalar A=2 counterexamples; corrected chain independently derived. Final literal referee passed in records/INDEPENDENT_NONINVERTIBLE_CITATION_REPAIR.md.

## Change 19: Section 4 lead, original v4 lines336–337

Kind: credit and citation.

### Old text

```tex
Theorem~\ref{thm-fk-known} is used at its published locator. We prove Theorem~\ref{thm-positive-cone}, then extend
the cited product law from Azamov's separable setting to arbitrary semifinite algebras.
```

### New text

```tex
We prove Theorem~\ref{thm-positive-cone}, give the corrections needed in the cited noninvertible determinant
argument, and extend the cited product law from Azamov's separable setting to arbitrary semifinite algebras.
```

Reason: C3: identify the qualified source use and the local repair.

Check: Literal consistency with the inserted correction and the unchanged arbitrary-semifinite reduction.

## Change 20: Section 4, after proof of Theorem B and before arbitrary-semifinite reduction

Kind: credit and citation.

### Old text

```tex
[No citation qualification or local proof repair in v4.]
```

### New text

```tex
\emph{Corrections to the cited determinant argument.} Azamov's bounded ideal
$\mathcal L^1=\M\cap L^1(\M,\tau)$ (\S1.3.6, p.~18) is our $\J$; its inclusion into the completed
$L^1(\M,\tau)$ sends each operator to itself. In Definition~1.7.9 (p.~57), the integrability test for
$\log_-|A|$ must use this completed space. Indeed, multiplication by $x$ on $L^2(0,1)$ belongs to
$1+L^\infty(0,1)$ and is injective, while $\int_0^1\log x\,dx=-1$ and $\log x$ is unbounded.
The spectral formula therefore gives $e^{-1}$; the printed bounded-ideal zero clause gives zero.
We retain the spectral formula and test the negative logarithm for absolute integrability.

Here is the required repair of Proposition~1.7.18(B), pp.~62--63. For $A=1+K\in\D$, set
\[
 X_\epsilon=A^*A+\epsilon K^*K,\qquad
 f_\epsilon(A)=\tfrac12\tau\log X_\epsilon.
\]
We have $X_\epsilon-1=K+K^*+(1+\epsilon)K^*K\in\J$ and
\[
 X_\epsilon=(1+\epsilon)
 \bigl(K+(1+\epsilon)^{-1}1\bigr)^*\bigl(K+(1+\epsilon)^{-1}1\bigr)
 +\frac{\epsilon}{1+\epsilon}1.
\]
Consequently $f_\epsilon$ is finite and continuous in the sum norm: multiplication is continuous in that
norm, and the resolvent estimate above gives
$|\tau(\log X-\log Y)|\leq c^{-1}\|X-Y\|_1$ for $X,Y\geq c1$ in $\D$.
The same resolvent formula, followed by the normalized logarithmic limits already proved, gives
$\ell(C)\leq\ell(D)$ whenever $0\leq C\leq D$ in $\D$.
Now take $B_\delta=\max(|A|,\delta1)$, $0<\delta<1$.
The identity $|A|-1=(A^*A-1)(|A|+1)^{-1}$ and
$|B_\delta-1|\leq\bigl||A|-1\bigr|$ show that $B_\delta\in\D$.
Order comparison gives
\[
 \log\Delta_\tau(A)\leq f_\epsilon(A)
 \leq\tfrac12\tau\log(B_\delta^2+\epsilon K^*K).
\]
First let $\epsilon\downarrow0$, using the common lower bound $\delta^21$ on the right, and then let
$\delta\downarrow0$, using spectral monotone convergence of the negative logarithmic parts. This proves
\[
 \log\Delta_\tau(A)=\inf_{\epsilon>0}f_\epsilon(A).
\]
Thus the logarithmic determinant is upper semicontinuous in the sum norm, including at $-\infty$.
The source's cutoff must therefore be applied to $|A|$ and belong to $1+\mathcal L^1$; both inequalities
on p.~63 must retain $\lim_{\epsilon\downarrow0}f_\epsilon(A)$ on the left. Without that limit, already
$A=2$ in the scalar algebra gives $f_\epsilon(A)=\frac12\log(4+\epsilon)>\log2$.
The kernel case in Lemma~1.7.17 (p.~61) has determinant zero, with logarithm $-\infty$.

For completeness, the subsequent product argument now applies as follows. For positive $S\in\D$,
$S_n=\max(S,n^{-1}1)$, $n\geq2$, is invertible and
\[
 \|S_n-S\|\leq n^{-1},\qquad
 \|S_n-S\|_1\leq(n-1)^{-1}\|S-1\|_1,\qquad
 \Delta_\tau(S_n)\longrightarrow\Delta_\tau(S).
\]
For positive invertible $T\in\D$, the operators $TS_n^2T$ decrease to $TS^2T$ in the sum norm.
Order comparison and upper semicontinuity therefore give
$\Delta_\tau(S_nT)\to\Delta_\tau(ST)$, so the invertible product law passes to $S,T$.
Next replace arbitrary positive $T$ by $T_n=\max(T,n^{-1}1)$ and use the ordered operators
$ST_n^2S$, together with the adjoint invariance of Lemma~1.7.11. This proves the product law for
all positive $S,T$, including zero determinant values. Finally, the exact modulus identities and adjoint
invariance give
\[
 \Delta_\tau(ST)=\Delta_\tau(|S|T)=\Delta_\tau(T^*|S|)
 =\Delta_\tau(|T^*||S|)=\Delta_\tau(T)\Delta_\tau(S),
\]
which is the arbitrary-factor step of Proposition~1.7.19.
```

Reason: C3: use completed L1 for negative-log integrability; repair the positive cutoff, unitization, missing epsilon limits and zero-value typo; state the two-floor noninvertible product argument explicitly. The known theorem itself remains true.

Check: Foundation source/proof revalidation and independent noninvertible citation-repair record; explicit counterexamples distinguish the literal printed claims from the corrected spectral formula.

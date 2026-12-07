# Fresh source revalidation: Azamov, HKS, and de la Harpe

## Result

Fresh primary-source readings confirm the requested locators and hypotheses for HKS and de la Harpe, and Azamov's separability and sum-norm conventions. **They also expose an error missed by the recovered Azamov note:** the zero clause of Definition 1.7.9 uses the bounded ideal where completed L1 integrability is required. The source's semicontinuity proof needs additional explicit corrections. The intended spectral-logarithm assertions remain valid; a complete repair of the relevant argument is proved below.

The recovered assertion that Azamov's definition matched the manuscript literally must therefore be qualified. This is a new finding from fresh inspection, not a reconstruction of a remembered finding. The parent was notified before this record was written. No manuscript file was edited.

Reviewer: GPT-6 Astra Pro, separate same-model instance /root/trace_foundations_reproof, ChatGPT Work session; exact effort setting not exposed. Downloads and readings occurred on 7 December 2026 UTC. This record checks the specified sources and the necessary determinant proof chain; it does not audit all publications or any later paper.

## Retrieval and identities

All three PDF requests returned HTTP 200 and application/pdf. External PDFs, extracted text, source TeX, and page images remain only in the temporary directory:

/tmp/trace_fresh_sources_74jtwzni

| Source | Primary URL | Bytes | SHA-256 |
|---|---|---:|---|
| Azamov institutional thesis PDF | https://flex.flinders.edu.au/file/0227a48c-074d-4a1c-90fd-d0af44fa0c98/1/Thesis-Azamov-2008.pdf | 860567 | 2d52ddafd7739de4b0ac5b1519e6c3676970267cf06e527c7b7a87cc7cbf25df |
| HKS publisher PDF | https://msp.org/akt/2018/3-2/akt-v3-n2-p02-p.pdf | 652773 | c3af9bf3ccd5f11d60d2857c3735d6bc6575eff93000f9bb6eee9167d3a17ba8 |
| de la Harpe arXiv PDF, header identifies v2, 7 July 2012 | https://arxiv.org/pdf/1107.1059 | 374765 | d1ff14b5e8b82c91481732218ab699c224133c515cea4e545d6abef2689c9757 |
| de la Harpe v2 source, HTTP 200, application/gzip | https://arxiv.org/src/1107.1059v2 | 32363 | 592f19c40ecd31efecb023940beaaf42c982f435b2674e34944d2e9a37c1e095 |
| Decompressed de la Harpe source TeX | Same source response; a single gzip-compressed TeX file | 101351 | 60abc7e0f84dbd42639d4faff81c1526e0da0054d311f569043d393d1c6487f9 |

Temporary filenames are azamov.pdf, hks.pdf, harpe.pdf, harpe-v2-src.download, and harpe-source-v2.tex. Download metadata is in downloads.json and harpe-source-attempt.json. The TeX has 2,741 lines. Its mathematical passage is ASCII; a byte-preserving Latin-1 decode was used after UTF-8 decoding encountered an unrelated non-UTF-8 byte elsewhere.

The PDF was initially obtained under the first task instruction. After the parent's source-format preference arrived, the versioned arXiv source was obtained and read; its Section 3 formulas were matched to the PDF. An /e-print fallback was unnecessary because /src succeeded. No published-PNAS collation is claimed.

## Exact source locations freshly read

Azamov's PDF has 199 pages. For its Arabic pagination, PDF page number = printed page + 16; the zero-based PDF index is printed page + 15.

| Azamov location | Printed page | PDF page; zero-based index | Checked content |
|---|---:|---|---|
| Introduction | xv | 16; 15 | Brown attribution; semifinite nonfactor scope |
| Section 1.1.1 | 1 | 17; 16 | Separable Hilbert-space convention |
| Section 1.3.3 | 13 | 29; 28 | Trace conventions |
| Section 1.3.6 | 18 | 34; 33 | Bounded ideal, completion, sum norm |
| Section 1.7 opening | 53 | 69; 68 | Faithful normal semifinite trace |
| Lemmas 1.7.6–7 | 56–57 | 72–73; 71–72 | Modulus and polar decomposition |
| Definition 1.7.9 | 57 | 73; 72 | Formula and problematic zero clause |
| Lemma 1.7.11 | 58 | 74; 73 | Adjoint invariance |
| Proposition 1.7.14(C); Lemma 1.7.16 | 60–61 | 76–77; 75–76 | Arbitrary-factor reduction; integral formula |
| Lemma 1.7.17 | 61 | 77; 76 | Monotonicity |
| Proposition 1.7.18 | 62–63 | 78–79; 77–78 | Sum-norm upper semicontinuity |
| Proposition 1.7.19 | 63–64 | 79–80; 78–79 | Multiplicativity, including noninvertibles |

These are actual fresh readings of the original pages, using extraction and rendered images. Azamov's bounded ideal is \(\mathcal L^1=N\cap L^1\); its norm is \(\|\cdot\|+\|\cdot\|_1\). This topology is retained throughout the source check.

HKS: Definition 2.4 p.196 is PDF page 6; Sections 6.1–6.2 p.203 are PDF page 13; Definition 7.4 p.204 is PDF page 14; Propositions 7.5–7.6 p.205 are PDF page 15. The source assumes a normal faithful semifinite trace, defines the bounded trace ideal and its sum norm, gives the unitization convention, and states multiplicativity and the spectral-logarithm formula on its invertible group. The corrected combined locator pp.204–205 is confirmed.

De la Harpe: Section 3 starts on PDF/printed p.8. Equation (6) is there; the spectral-integral extension, zero convention, and all-bounded-elements product law appear on p.9. Source-TeX lines 632–658 give the invertible formula and normalized finite-trace scope; lines 708–742 give the extension and product law. These exact passages agree between TeX and PDF. Pages 8–10 were read; no assertion here relies on the subsequent examples.

## New Azamov finding: exact mathematical obstruction

Let \(J=N\cap L^1(N,\tau)\), the bounded ideal on p.18. The inclusion \(J\hookrightarrow L^1(N,\tau)\) sends each operator to itself and satisfies \(\|K\|_1\leq\|K\|+\|K\|_1\). It does not contain every integrable logarithm of a bounded positive operator.

On \(N=L^\infty(0,1)\) with integral trace, take \(T(x)=x\). Then \(T-1\in J\), \(T\) is injective, and
\[
\int_0^1\log x\,dx=-1,\qquad
\log T\in L^1(0,1),\qquad \log T\notin L^\infty(0,1).
\]
Thus \(\exp\tau(\log T)=e^{-1}\), while the literal p.57 zero clause, testing membership in bounded \(\mathcal L^1\), assigns zero. The displayed spectral formula and the printed clause cannot both be correct with the p.18 notation.

The exact repair retains \(T\in1+J\), but tests \(\log_-|T|\) in the completed \(L^1\), with the separate zero-kernel clause retained. Here the source writes \(\log_-=\min(0,\log)\); testing its absolute integrability is equivalent to testing the usual nonnegative negative part. This correction does not change the topology used for bounded perturbations.

The glyph was checked visually at high resolution, then independently through the PDF font spans: both occurrences of the relevant L on the definition line and zero-clause line are CMSY10 calligraphic L. It is not an extraction substitution.

Decisive local evidence:

- azamov-definition-crop.png: SHA-256 a87eee2eee9e4a5e72134d4ae8bb8bbd26ae8e58f3c8e93deb399aa6c94b54f3.
- azamov-definition-font-check.json: SHA-256 5f07f524ab12c13f55f59b1b31ed6bb64e223ef4ab912ab9407f1dc504af7eb2.
- azamov-pdfpage-34.png and azamov-pdfpage-73.png display the two definitions together with their printed pagination.
- azamov-selected.txt and azamov-proof-chain.txt contain extracted passages; all these files are under the temporary directory above.

## The inspected proof chain: required literal repairs

The notation correction alone does not validate every printed line.

1. Lemma 1.7.17's kernel case on p.61 prints a determinant value of negative infinity. The determinant value there is zero; its logarithm is negative infinity.
2. Proposition 1.7.18(B), p.62, needs \(B_\delta=\max(|A|,\delta1)\), not the printed cutoff of unrestricted \(A\). It also needs \(B_\delta\in1+J\), not \(B_\delta\in J\).
3. In the two inequalities continuing (B) on p.63, the left side must be \(\lim_{\epsilon\downarrow0}f_\epsilon(A)\). Omitting the limit makes the claim false: in the one-dimensional algebra, \(A=2\) gives \(f_\epsilon(A)=\frac12\log(4+\epsilon)>\log2\).

The proof below also makes the net argument and the negative-infinity endpoint explicit. The source's paragraph (C) is phrased for sequences, and its displayed epsilon-delta proof uses a finite limiting value; neither limitation is needed once the result is written as an infimum of continuous functions.

The modulus repair is substantive at the displayed step: \(A=-1\), \(0<\delta<1\), gives the printed cutoff \(\delta\), whose square plus \(4\epsilon\) is smaller than \(1+4\epsilon\), reversing the required comparison. The corrected cutoff of \(|A|\) gives 1 and the comparison is valid.

The following is this reviewer's complete derivation of the repaired claims, rather than a representation that the printed proof already contains all these steps.

## Complete checked repair

Fix the faithful normal semifinite trace and \(J=N\cap L^1\), with sum norm. For \(C\geq0\), \(C-1\in J\), define \(\ell(C)\) by the extended spectral integral, and set \(\Delta(A)=\exp\ell(|A|)\). The positive logarithmic integral is finite because \(\log^+s\leq|s-1|\). The identity
\[
|A|-1=(A^*A-1)(|A|+1)^{-1}
\]
shows \(|A|-1\in J\) for \(A\in1+J\). This also fixes the domain in every use below.

### Regularized logarithms and adjoints

For \(r>0\), set \(q_r(C)=\log((C+r1)/(1+r))\). Scalar functional calculus gives
\[
|q_r(C)|\leq r^{-1}|C-1|,
\qquad \tau q_r(C)\longrightarrow\ell(C)
\quad(r\downarrow0).
\]
For the limit, the negative parts increase in absolute value on \(s<1\), while the positive parts are dominated by \(s-1\) on \(s\geq1\). Normality and monotone/dominated convergence therefore include the value negative infinity.

For positive \(X,Y\in1+J\) bounded below by \(c1\), the logarithm resolvent formula converges in trace norm after subtraction and gives
\[
|\tau(\log X-\log Y)|\leq c^{-1}\|X-Y\|_1.
\]
Indeed, its integrand is a difference of resolvents of trace norm at most \(\|X-Y\|_1(c+t)^{-2}\).

Adjoint invariance, used in the last step of the product proof, can also be verified directly. Put \(P=A^*A\), \(Q=AA^*\), and \(R_P=(P+c)^{-1}\), \(R_Q=(Q+c)^{-1}\). Then
\[
c(R_P-R_Q)=[A R_P,A^*]=[A R_P,A^*-1].
\]
The last commutator is trace class and has trace zero. Integrating the resolvent difference yields \(\tau q_r(P)=\tau q_r(Q)\), and then \(\ell(P)=\ell(Q)\). Since \(\ell(|A|^2)=2\ell(|A|)\), including the negative-infinity value, this proves
\[
\Delta(A^*)=\Delta(A),\qquad \Delta(|A|^2)=\Delta(A)^2.
\]
Thus the arbitrary-factor step does not depend on resolving an additional polar-extension issue.

### Lemma 1.7.16 and the order comparison

Write \(C=1+H\geq0\) with \(H=H^*\in J\). For \(0\leq t<1\), \(1+tH\geq(1-t)1\), and \((1+tH)^{-1}H\in J\). Scalar functional calculus and integration give
\[
\ell(1+H)=\int_0^1\tau((1+tH)^{-1}H)\,dt.
\]
This equality is an extended integral: its positive part is bounded by \(\tau(H_+)\), while its negative part is handled by Tonelli/monotone convergence. The scalar identity is \(\int_0^1 h/(1+th)\,dt=\log(1+h)\).

For the floor used in the source proof, take \(-1<\delta<0\) and \(H_\delta=\max(H,\delta1)\). Then \(|H_\delta|\leq|H|\), \(1+H_\delta\) is invertible, and both its negative logarithmic part and the negative part of the resolvent integrand converge monotonically as \(\delta\downarrow-1\); the positive parts remain integrably bounded. This proves Lemma 1.7.16 with the repaired definition, including a zero determinant when the integral diverges negatively.

If \(0\leq C\leq D\), inverse order gives \(q_r(C)\leq q_r(D)\). Taking traces and then \(r\downarrow0\) proves \(\ell(C)\leq\ell(D)\), hence the order comparison required by Lemma 1.7.17. A nonzero kernel of C gives \(\Delta(C)=0\), which is the corrected kernel case.

### Proposition 1.7.18: the corrected cutoff and the missing limits

For \(A=1+K\), set
\[
X_\epsilon(A)=A^*A+\epsilon K^*K,\qquad
f_\epsilon(A)=\tfrac12\tau\log X_\epsilon(A).
\]
This operator belongs to \(1+J\) and
\[
X_\epsilon(A)=
\left(\sqrt{1+\epsilon}K+(1+\epsilon)^{-1/2}1\right)^*
\left(\sqrt{1+\epsilon}K+(1+\epsilon)^{-1/2}1\right)
+\frac{\epsilon}{1+\epsilon}1.
\]
Thus \(f_\epsilon\) is finite. Multiplication is continuous in the sum norm, and the preceding logarithm estimate proves continuity of \(f_\epsilon\) in that norm. Operator order gives
\[
f_\epsilon(A)\geq\log\Delta(A),
\]
and \(f_\epsilon(A)\) increases with epsilon.

Now fix \(0<\delta<1\) and use the actual positive cutoff
\[
B_\delta=\max(|A|,\delta1)\in1+J.
\]
It is invertible, and \(|B_\delta-1|\leq\bigl||A|-1\bigr|\). The order comparison yields
\[
f_\epsilon(A)\leq
\tfrac12\tau\log(B_\delta^2+\epsilon K^*K).
\]
First let epsilon decrease to zero. The right side converges by the logarithm estimate with lower bound \(\delta^2\), so
\[
\lim_{\epsilon\downarrow0}f_\epsilon(A)\leq\tau\log B_\delta.
\]
Then let delta decrease to zero. Spectral monotone convergence of the negative parts, with fixed positive parts, gives
\[
\lim_{\epsilon\downarrow0}f_\epsilon(A)\leq\ell(|A|)
=\log\Delta(A).
\]
The reverse inequality was proved above. Therefore
\[
\log\Delta(A)=\inf_{\epsilon>0}f_\epsilon(A).
\]
An infimum of these continuous real-valued functions is upper semicontinuous, including at the value negative infinity. Explicitly, for a sum-norm-convergent net \(A_\alpha\to A\), its upper limit is at most \(f_\epsilon(A)\) for every epsilon and hence at most the infimum. This also supplies the net argument without any ambiguous exchange of limits.

For the additional decreasing-modulus assertion, sum-norm convergence implies operator-norm convergence. Functional calculus gives \(|A_\alpha|\to|A|\) in operator norm. A decreasing modulus net therefore satisfies \(|A_\alpha|\geq|A|\), and order comparison supplies the opposite lower bound. The asserted limit follows.

### Proposition 1.7.19: all steps survive after the preceding repairs

The invertible product law is freshly verified independently in HKS. Here is the full passage to noninvertible factors.

For positive \(S\in1+J\), let \(S_n=\max(S,n^{-1}1)\), \(n\geq2\). These lie in \(1+J\), are invertible, and satisfy
\[
\|S_n-S\|\leq n^{-1},\qquad
\|S_n-S\|_1\leq\frac{1}{n-1}\|S-1\|_1.
\]
The scalar estimate is restricted to \(s<1/n\), where \(1-s\geq1-1/n\). Thus the floors converge in the exact sum norm used by Proposition 1.7.18. Spectral convergence also gives \(\Delta(S_n)\to\Delta(S)\).

Fix positive invertible \(T\in1+J\). Then
\[
TS_n^2T\geq TS^2T,\qquad
\Delta(S_nT)^2=\Delta(TS_n^2T).
\]
Order comparison gives \(\Delta(S_nT)\geq\Delta(ST)\), while repaired upper semicontinuity applied to \(S_nT\to ST\) supplies the opposite upper limit. Consequently
\[
\Delta(ST)=\lim_n\Delta(S_nT)
=\lim_n\Delta(S_n)\Delta(T)=\Delta(S)\Delta(T).
\]

Next let positive T be arbitrary and replace it by \(T_n=\max(T,n^{-1}1)\). The same argument uses
\[
ST_n^2S\geq ST^2S,\qquad
\Delta(ST_n)^2=\Delta(ST_n^2S),
\]
where adjoint invariance justifies the latter identity. It proves \(\Delta(ST_n)\to\Delta(ST)\); the already established case and \(\Delta(T_n)\to\Delta(T)\) give the product law for all positive S,T. All determinant values are finite and nonnegative, so these limit products introduce no undefined extended multiplication.

Finally let S,T be arbitrary elements of \(1+J\). Their moduli remain in \(1+J\), and
\[
(ST)^*(ST)=(|S|T)^*(|S|T).
\]
Using this identity, adjoint invariance, then the identical modulus identity for the first factor \(T^*\), gives
\[
\begin{aligned}
\Delta(ST)&=\Delta(|S|T)
=\Delta(T^*|S|)
=\Delta(|T^*||S|)\\
&=\Delta(|T^*|)\Delta(|S|)
=\Delta(T)\Delta(S).
\end{aligned}
\]
This is the arbitrary-factor reduction referenced by Proposition 1.7.19(C). No further gap remains in that reduction once the preceding repairs are made. The source's printed proof has the identified errors; the mathematical conclusion used in the audit paper is valid.

## Exact applicability of the other two sources

For HKS, let \(g=1+j\) be ambient-invertible with \(j\in J\). Then \(g^{-1}-1=-g^{-1}j\in J\). On the scalar-one part of the unitization, the map \((1,j)\mapsto1+j\) therefore identifies its invertible elements with the ambient-invertible elements of \(1+J\), with the stated inverse formula. When \(1\in J\), the ideal property gives \(J=N\) and the identification is immediate. Taking n=1 in HKS Proposition 7.5 and using Proposition 7.6 supplies exactly the invertible spectral-logarithm product law needed above. It supplies no zero-valued noninvertible assertion by itself.

For the finite-trace case discussed by de la Harpe, the exact conversion to the paper's unnormalized trace is as follows. Put \(c=\tau(1)>0\) on a nonzero algebra and \(\tau_0=\tau/c\). Then
\[
\Delta_\tau(A)=\bigl(\Delta_{\tau_0}(A)\bigr)^c,
\]
with \(0^c=0\). This transfers the verified normalized-trace formula and product law. Also \(\tau(|K|)\leq\|K\|\tau(1)\), so \(J=N\) and \(1+J=N\). These are explicit deductions, not an assertion that the source's normalization can simply be ignored.

## Candidate manuscript qualification, not applied

The following wording gives the citation caveat and enough of the repair to make it reviewable:

> In using Azamov's Definition 1.7.9, we test the negative logarithm in the completed \(L^1(N,\tau)\), not in the bounded ideal \(\mathcal L^1=N\cap L^1\) printed in its zero clause. For multiplication by \(x\) on \(L^2(0,1)\), the logarithm is integrable but unbounded and the spectral determinant is \(e^{-1}\); the printed bounded-ideal clause would instead give zero. In Proposition 1.7.18(B), take \(B_\delta=\max(|A|,\delta1)\in1+\mathcal L^1\) and retain \(\lim_{\epsilon\downarrow0}f_\epsilon(A)\) in the two inequalities on p.63. Indeed, \(f_\epsilon(A)\leq\frac12\tau\log(B_\delta^2+\epsilon|A-1|^2)\); taking epsilon to zero and then delta to zero gives \(\inf_\epsilon f_\epsilon(A)=\log\Delta(A)\). This yields the stated sum-norm upper semicontinuity and the subsequent noninvertible product argument. The determinant in Lemma 1.7.17's kernel case is zero.

A citation to the repaired argument should not say that the original printed chain needs no qualification. The existing arbitrary-semifinite reduction in the audit paper remains its own checked argument and is not attributed to Azamov's separable convention.

## Recovery comparison and bounds

- Freshly confirmed: all specified page locators; the separability convention; the sum norm; HKS's invertible scope and combined pp.204–205 locator; de la Harpe's finite-trace formulas in both versioned TeX and PDF; indirect attribution to Brown.
- Corrected recovery claim: the Azamov definition is not a literal match under its printed bounded-ideal zero clause. The concrete counterexample and the necessary proof repairs are now recorded.
- The new findings qualify the previous final-referee source-matching verdict. They do not alter the already checked theorem statements or establish any failure of the audit paper's spectral product law.
- Brown's original paper and its original topology remain unverified. These fresh readings do not close that different, explicitly retained source limitation.
- No downloaded primary-source file or extracted primary-source text was copied into the output tree. This record contains this reviewer's findings, formulas, and repaired reasoning. No rebuild, release, or later-paper review was performed.

**Gate result:** the requested external-source recovery check is completed with a new mandatory citation qualification and the explicit mathematical repairs above. Parent integration and review of that qualification remain necessary before a final paper-level closure claim.

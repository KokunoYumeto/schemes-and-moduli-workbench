# A precise analytic gate below the later theta-synthesis theorem

This note is a source-aware mathematical analysis, not a blind reconstruction or a replay of Lean. Model: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort unavailable. It responds to the request to isolate the smallest substantial analytic input below the public reverse-synthesis theorem. It does not assert the full arithmetic theta-image/common-kernel equality.

## Exact source interfaces

At pinned commit `85e42e505b586f0fffe95572225664a8565b4724` of `mccorvie/riemann-masullo`:

* `Ch10_TraceSpectral/Sec2.lean`, lines 5335–5419: `analytic_strip_synthesis`, an abstract finite-divisor/separating-functional argument. Its complete displayed proof was read.
* The same file, lines 5139–5160: `chart_tail_action`, a strong weighted multiplier approximation interface. It invokes a separate Mellin multiplier theorem.
* The same file, lines 5776–5837: `stripTheta_full_divisor_finite_jet_mem`. This is the key one-generator approximation step: a complementary Blaschke tail times an entire test vanishing on the finite remaining divisor has a radial inverse Mellin transform in the closed theta space.
* The same file, lines 6468–6524: `exists_single_generator_tail_family`. It combines the finite-divisor step with a strongly convergent Blaschke-tail family.
* `ForMathlib/Analysis/Complex/BlaschkeFactorization.lean`, all 256 lines: the bounded zero-free factor after removing the full Blaschke divisor, including exact finite-divisor quotients. This file was read completely.
* `ForMathlib/Analysis/Complex/StripReciprocal.lean`, lines 131–235: the Harnack reciprocal-growth bound, the exponential-cosine cutoff, its decay, and compact convergence. These complete local units were read; the earlier private disk-Harnack proof and every later derivative lemma were not all read.

The substantial point is approximation in the weighted norm by generator products. Holomorphic divisibility alone would not prove it. The following argument spells out that analytic mechanism under explicit hypotheses.

## One-generator approximation lemma, with proof

Let

\[
\mathcal H_{\alpha,s}=L^2(\mathbb R,e^{2\alpha|u|}(1+u^2)^{s/2}\,du),
\qquad \alpha\ge0,\quad s\ge0.
\]

Let \(V\) be a closed translation-invariant subspace of \(\mathcal H_{\alpha,s}\). Suppose a function \(g\in V\) has a bilateral Laplace transform \(G\) which is analytic and bounded on the wider vertical strip

\[
\mathcal S=\{z:|\Re z-A|<R\},\qquad G(A)\ne0,
\]

and suppose \(g\) has sufficient exponential decay that its Laplace transform and the convolutions below have their usual Fourier–Laplace interpretation on all narrower strips. A sufficient concrete hypothesis is that \(g\) is smooth and belongs to every exponentially weighted Schwartz space on each closed strip contained in \(\mathcal S\).

Choose \(r>\alpha\) such that \([-r,r]\subset(A-R,A+R)\), and choose

\[
k=\frac{\pi}{2R}<c<\frac{\pi}{2r}.
\]

After conformally mapping \(\mathcal S\) to the disk with \(A\) mapped to zero, write

\[
G=B\,O,
\]

where \(B\) is the normalized Blaschke product of the complete zero divisor of \(G\), and \(O\) is bounded, analytic, and zero-free. This bounded factorization is the standard finite-Blaschke-removal/normal-limit result explicitly proved in the cited `BlaschkeFactorization.lean` file. The condition on the zero divisor follows from Jensen's formula for the bounded disk function.

Let \(S\) be a finite portion of this divisor, let \(B_S\) be its finite Blaschke product, and put \(b=B/B_S\). Let \(H\) be entire and rapidly decreasing, with all derivatives, on every fixed closed vertical strip. Assume its vanishing order at each point of \(S\) is at least the assigned multiplicity. Then the inverse Laplace transform of \(bH\), in the stated weighted space, belongs to \(V\).

To prove the claim, division by the finite product gives a holomorphic function \(N=H/B_S\). On a fixed closed inner strip it has rapid vertical decay: away from a fixed compact set, the finitely many Blaschke factors approach nonzero limits uniformly in the real coordinate; their apparent singularities in the compact set are removable by the prescribed vanishing. The quotient

\[
Q=\frac{N}{O}=\frac{bH}{G}
\]

is therefore holomorphic on \(\mathcal S\). The positive harmonic function \(\log M-\log|O|\), for an upper bound \(M\ge\max(1,\|O\|_\infty)\), satisfies Harnack's inequality after the disk change of coordinates. On every closed inner strip this gives

\[
|Q(\sigma+it)|\le C_N(1+|t|)^{-N}\exp(Ce^{k|t|}).
\]

The constants may depend on the inner strip, \(G\), \(H\), and \(S\). No uniformity in a character or conductor is asserted.

For \(\varepsilon>0\), set

\[
E_\varepsilon(z)=\exp(-\varepsilon\cos(cz)),\qquad Q_\varepsilon=Q E_\varepsilon.
\]

On \(|\sigma|\le r\),

\[
|E_\varepsilon(\sigma+it)|
=\exp(-\varepsilon\cos(c\sigma)\cosh(ct))
\le \exp\!\left(-\frac{\varepsilon\cos(cr)}2e^{c|t|}\right).
\]

Because \(c>k\), this decay dominates the reciprocal-growth bound. Thus \(Q_\varepsilon\) and every derivative are rapidly decreasing on each strictly smaller closed strip. For derivatives this follows from Cauchy's estimate on a small fixed-radius disk contained in a slightly wider inner strip. Its inverse transform \(q_\varepsilon\) consequently has exponential decay of every rate less than \(r\), with arbitrary polynomial decay as well, by contour shifting and integration by parts.

The translation operator on \(\mathcal H_{\alpha,s}\) has norm at most a constant times \(e^{\alpha|v|}(1+|v|)^{s/2}\). Choosing a decay rate strictly between \(\alpha\) and \(r\) therefore gives

\[
\int_{\mathbb R}|q_\varepsilon(v)|\,\|T_v\|\,dv<\infty.
\]

The strong integral \(q_\varepsilon*g=\int q_\varepsilon(v)T_vg\,dv\) lies in \(V\), since all its integrand vectors lie in the closed subspace \(V\). Its Laplace transform is

\[
GQ_\varepsilon=bH E_\varepsilon.
\]

Fix \(\beta\) with \(\alpha<\beta<r\). On each of the lines \(\Re z=\pm\beta\), the factors \(E_\varepsilon\) are bounded by one and tend pointwise to one. The product \(bH\) is square integrable there. Dominated convergence and Plancherel show convergence of the inverse transforms in both norms \(\|e^{\beta u}\cdot\|_2\) and \(\|e^{-\beta u}\cdot\|_2\). Since

\[
e^{2\alpha|u|}(1+u^2)^{s/2}
\le C_{\alpha,\beta,s}(e^{2\beta u}+e^{-2\beta u}),
\]

the convergence holds in \(\mathcal H_{\alpha,s}\). Closedness of \(V\) proves the assertion.

This proves the analytic one-generator step with the hypotheses displayed. It does not silently identify the arithmetic generator's divisor with the completed Hecke divisor, and it does not supply the all-character assembly.

## Strong multiplier convergence: a separate short argument

Let \(b_n\) be analytic on \(|\Re z|<r\), bounded in modulus by one there, and converging pointwise to one. Let \(r>\alpha\). The Fourier multipliers with symbols \(b_n(i\xi)\) extend to uniformly bounded operators on \(\mathcal H_{\alpha,s}\) and converge strongly to the identity.

Here is a direct verification. Choose \(\alpha<\beta<r\). For compactly supported smooth \(f\), contour shifting gives the conjugated multiplier identity on the two lines \(\Re z=\pm\beta\), so each of the corresponding exponentially weighted \(L^2\) operator norms is at most one. The horizontal edges vanish because the Laplace transform of \(f\) decays faster than every power uniformly on that compact real strip.

Divide the real axis into intervals \(I_j=[j,j+1)\). The two exponential estimates imply, with a constant depending only on \(\beta\),

\[
\|1_{I_k}T_{b_n}1_{I_j}\|_{2\to2}
\le C_\beta e^{-\beta|k-j|}.
\]

The square root of the weight on \(I_j\) is comparable to \(a_j=e^{\alpha|j|}(1+|j|)^{s/2}\), and

\[
\frac{a_k}{a_j}\le C_s e^{\alpha|k-j|}(1+|k-j|)^{s/2}.
\]

The resulting weighted block bound is an absolutely summable convolution kernel in \(k-j\). The discrete Schur estimate supplies a uniform bound on \(\mathcal H_{\alpha,s}\). For a compactly supported smooth input, ordinary Plancherel and dominated convergence give convergence on bounded intervals, while the exponential block estimates control the tails uniformly. Hence convergence holds in the weighted norm on a dense subspace. Uniform boundedness extends it to all of \(\mathcal H_{\alpha,s}\).

This argument proves the relevant strong-convergence mechanism. It does not make the finite-divisor membership conclusion automatic; the preceding regularization lemma is still required.

## What remains outside this mathematical note

To turn these analytic facts into the full theta-image equality, one must still verify the precise arithmetic test ideal, the equality between its minimum local vanishing orders and the pole-cleared completed Hecke orders, the comparison of all bounded Taylor functionals with the strict boundary jets, and the compact-character assembly. The public formalization packages those inputs in the interfaces cited in the main audit. This note does not claim their whole proof closure was read or checked by us. It supports the paper's choice to prove its operator theorem on the canonical jet-kernel quotient and state the actual-theta application under the exact additional equality.

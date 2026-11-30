# Paper XV — Independent statement-only reconstruction, F–G

## 0. Record, scope, and exposure declaration

**Model:** GPT-6 Astra (OpenAI), ChatGPT Pro mode. The effort setting is not exposed by the runtime.

**Date:** 30 November 2026, UTC. This is the complete original reconstruction of the separately supplied F–G statements. It will be hashed and made read-only before any Paper XV external proof lookup, source-aware audit, or target-proof exposure. The original A–E reconstruction remains separate and unchanged.

The A–E statement packet was read at approximately 00:25:14 UTC and has SHA-256 a0276cb11697e12e93d664b44c7f361152872d9ee21bebaf1b7b750a2ec06898. The completed A–E reconstruction was preserved at 2026-11-30T00:37:28.523903Z with SHA-256 1ac13c17e9c14f8f5f8d0fd9ebb2e386ad8ec9941232809a75a5a2ef33266c86 and mode 0444. Its digest and mode were checked again during this reconstruction and were unchanged.

The F–G statement-only addendum was first read at approximately 00:37:37 UTC. Its exact file is VOL_III_D_SCHEMES_15_statement_only_addendum.md, 6656 bytes, SHA-256 9aa75b6eb8a1289700fb9b5d5f4936f56010f1d3d2c5cecef4d3b5732e52d0c4. A repeat complete reading and digest check occurred at 00:49:03 UTC. The addendum had been announced after the A–E text was completed but before that text was sealed; it was not read until after the A–E seal.

Prior knowledge is not being erased or disguised. This worker previously reconstructed and audited Papers XIII and XIV. The relevant Paper XIV knowledge includes ordinary trace-class determinants, their zero multiplicities and continuity, and a Jensen-based genus-zero lemma for entire functions of minimal exponential type. Paper XIV had post-preservation exposure to primary standard-fact sources, including Fack and Kosaki on generalized s-numbers and a Jensen-formula note by Garrett, as well as logged search snippets concerning trace determinants. Those exposures are documented in the sealed Paper XIV audit. Paper XIV's target proof was not read. The model's general mathematical training also supplies standard complex analysis, Hilbert-space, and spectral facts. The present task is independent of the Paper XV target/source proofs, not independent of all prior mathematics.

For this F–G original, the only new mathematical input read is the statement-only addendum, together with the earlier A–E statement packet and this worker's own reconstruction. No TRACE_DET body, research cache, source-aware audit, manuscript, other worker's proof, or external web result has been opened. The parent reported that the larger source audit covers 58 bodies and that some later topics will be assigned to later papers; none of that supplies a proof here. During drafting the parent confirmed that the real-eta and integer-multiplier quantifiers should be explicit, and stated that reference/convention points would be flagged only after this seal. No such later points have yet been received.

This record covers exactly F and G. It does not claim an audit of all 58 source bodies. There is no arbitrary deadline truncation.

## 1. Standing inputs and conventions

Write

\[
 \xi(s)=\tfrac12s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s),
 \qquad \Xi(t)=\xi(\tfrac12+it),\qquad F_0=2\xi .
\]

The packet grants: xi is entire of order one, xi(s)=xi(1-s), conjugation symmetry, xi(0)=xi(1)=1/2, xi(1/2) nonzero, all its zeros strictly inside 0<Re(s)<1, no real zeros, and the multiplicity-counted formula

\[
 N(T)=\frac{T}{2\pi}\log\frac{T}{2\pi}
       -\frac{T}{2\pi}+O(\log T)
\]

for zeros with positive imaginary part. The usual completed functional equation and the absolutely convergent series for -zeta'/zeta in Re(s)>1 are available. Neither RH, PNT, simplicity, a historical Weil criterion, nor a recent proof is granted.

For F the additional granted input is exactly the corrected smoothed explicit formula in the addendum. Its zero sum is indexed by distinct zeros rho, with positive integral multiplicity N_rho. Set

\[
 a_\rho=\frac{N_\rho}{\rho(1-\rho)}.
\]

The strip and zero-counting estimate imply

\[
 \sum_\rho |a_\rho|<\infty. \tag{1.1}
\]

Indeed, for |Im(rho)| large, |rho(1-rho)| is bounded below by (Im(rho))^2. A dyadic decomposition and N(T)=O(T log T) give summability; finitely many remaining zeros cause no problem. The zeros form a discrete set, and multiplicities are finite. Reflection and conjugation preserve multiplicity.

Inner products and sesquilinear forms are conjugate-linear in their first argument. A positive-definite function means that every finite matrix (k(v_j-v_i)) is positive semidefinite, with arbitrary complex coefficients. A logarithmic-derivative identity is an identity of meromorphic functions; local logarithms away from zeros are only a convenient notation.

I use the following previously reconstructed determinant facts with their exact scope: on an arbitrary Hilbert space, an ordinary trace-class determinant det(I-vT) is entire, equals 1 at v=0, and has zeros at reciprocals of nonzero eigenvalues with algebraic multiplicities. For a diagonal trace-class operator its determinant is its absolutely locally uniformly convergent product. These facts need no normality in the first assertion, and no separability assumption. The realizations constructed below themselves have countable orthonormal bases.

The A–E reconstruction has established

\[
 G(w)=\frac{\Xi(\sqrt w)}{\Xi(0)}
     =\prod_{\{\gamma,-\gamma\}}(1-w/\gamma^2),\quad
 \gamma=-i(\rho-\tfrac12),
 \tag{1.2}
\]

with one representative of each pair, including multiplicities, and the completed determinant in the variable v=s(1-s). It has also established

\[
 \lambda_1=\sum_{\{\rho,1-\rho\}}
          \frac{N_\rho}{\rho(1-\rho)}. \tag{1.3}
\]

The pair sum in (1.3) is absolute; the central real zero is absent.

## 2. A genus-zero lemma used in G

For completeness, the analytic tool inherited from Paper XIV is re-proved in the case needed here.

**Lemma.** Let f be entire, f(0)=1, and for every epsilon>0 let |f(z)|<=C_epsilon exp(epsilon |z|). If its zeros z_j, repeated by multiplicity, satisfy sum_j |z_j|^{-1}<infinity, then

\[
 f(z)=\prod_j(1-z/z_j).
\]

The product P converges normally and satisfies P(0)=1. Moreover

\[
 \log M_P(r)\leq\sum_j\log(1+r/|z_j|)=o(r).
\]

To prove the last equality, divide by r and use dominated convergence, since each summand divided by r tends to zero and is at most 1/|z_j|. Thus P has minimal exponential type.

The quotient h=f/P is entire, zero-free, and h(0)=1. Since the plane is simply connected, h=exp(L) for an entire L with L(0)=0. Define the circle mean m(r,g) of log^+|g|. Jensen's formula for P, with P(0)=1, gives

\[
 m(r,1/P)\leq m(r,P)=o(r);
\]

the assertion extends across exceptional radii by limiting or by using radii avoiding zeros. Therefore m(r,h)<=m(r,f)+m(r,1/P)=o(r). The harmonic function Re(L) has circle mean zero, so its mean absolute value equals twice its mean positive part and is o(r). If L(z)=sum_{n>=1}c_nz^n, its nth positive Fourier coefficient is c_nr^n/2. Hence |c_n|r^n/2<=o(r) for every n>=1. Letting r tend to infinity gives c_n=0 for all n, including n=1. Thus h=1.

In particular, an entire function of order strictly less than one, normalized at zero and with reciprocal-summable zeros, has precisely this product. All uses below are of this last, easier growth regime.

# F. The arithmetic cosine kernel

## 3. Definition, continuity, reality, parity, and the value at zero

For X>=1 define the functions in the addendum:

\[
\begin{aligned}
 G_\zeta(X)&=\sum_{n\leq X}\Lambda(n)(X/n-1)
             -X\log X+(1+\gamma_E)X,\\
 b(X)&=\log(2\pi)-\sum_{n\geq1}
           \frac{X^{-2n}}{2n(2n+1)},\\
 k(t)&=e^{-|t|/2}\bigl(G_\zeta(e^{|t|})-b(e^{|t|})\bigr).
\end{aligned} \tag{3.1}
\]

G_zeta is continuous: on a compact X interval there are finitely many summands, and a newly appearing summand at X=n has value zero. The b series is uniformly convergent on X>=1. Thus k is continuous, real, and even directly from (3.1).

The granted smoothed explicit formula and (1.1) imply, for t>=0,

\[
 k(t)=\sum_\rho a_\rho e^{(\rho-1/2)t}. \tag{3.2}
\]

For any bounded real t interval this series converges absolutely uniformly. Reflection rho -> 1-rho makes the same series even in t; therefore (3.2) is valid for all real t. Conjugation also makes the sum real. In particular

\[
 |k(t)|\leq e^{|t|/2}\sum_\rho |a_\rho|. \tag{3.3}
\]

At X=1 the von Mangoldt sum vanishes and G_zeta(1)=1+gamma_E. The elementary telescoping/alternating-harmonic identity is

\[
 \sum_{n\geq1}\frac1{2n(2n+1)}
 =\sum_{n\geq1}\left(\frac1{2n}-\frac1{2n+1}\right)
 =1-\log2.
\]

Consequently

\[
 b(1)=\log(4\pi)-1,\qquad
 k(0)=2+\gamma_E-\log(4\pi). \tag{3.4}
\]

At t=0, (3.2) and absolute summability give k(0)=sum_rho a_rho. Pairing reflection partners and using (1.3),

\[
 k(0)=2\lambda_1. \tag{3.5}
\]

This identity is unconditional. Its positivity can also be seen without decimal approximations: if rho=beta+i tau, then

\[
 \Re(\rho(1-\rho))=\beta(1-\beta)+\tau^2>0,
\]

so the real part of its reciprocal is positive. The absolutely convergent conjugation-symmetric sum is therefore strictly positive, since there are zeros.

## 4. RH, boundedness, and positive definiteness

Assume RH. Write the distinct positive ordinates as gamma, with multiplicities m_gamma. The zero pair 1/2 +/- i gamma contributes

\[
 \frac{2m_\gamma\cos(\gamma t)}{\gamma^2+1/4}.
\]

Hence

\[
 k(t)=2\sum_{\gamma>0}
            \frac{m_\gamma}{\gamma^2+1/4}\cos(\gamma t)
     =\int_{\mathbb R}e^{ixt}\,d\mu_K(x), \tag{4.1}
\]

where

\[
 \mu_K=\sum_{\gamma>0}\frac{m_\gamma}{\gamma^2+1/4}
                  (\delta_\gamma+\delta_{-\gamma}). \tag{4.2}
\]

This is a finite positive measure by (1.1). The cosine series converges absolutely uniformly on the whole real axis. Therefore k is bounded, and for any finite complex coefficients z_j,

\[
 \sum_{i,j}\overline{z_i}z_j k(v_j-v_i)
   =\int\left|\sum_jz_je^{ixv_j}\right|^2d\mu_K(x)\geq0.
\]

Thus RH implies positive definiteness and boundedness.

Conversely, positive definiteness gives the positive semidefinite two-by-two matrix at 0 and t. Since k(0)>0, its determinant gives |k(t)|<=k(0), hence boundedness.

It remains to prove boundedness implies RH without assuming any positivity criterion. Initially, for Re(z)>1/2, (3.2) and (1.1) permit termwise Laplace integration:

\[
 K(z):=\int_0^\infty k(t)e^{-zt}\,dt
       =\sum_\rho\frac{a_\rho}{z+1/2-\rho}. \tag{4.3}
\]

For example, the sum of integrals of absolute values is at most
sum|a_rho|/(Re(z)-1/2). The series on the right continues meromorphically to the whole plane, normally on compact sets avoiding its poles. Indeed, for a fixed compact set, all sufficiently large |rho| have denominators bounded below by |rho|/2, and the remaining terms are finite in number.

At z=rho-1/2 the residue is exactly a_rho, which is nonzero. Distinct zeros give distinct pole locations, so no pole cancels. If k is bounded, its Laplace integral is holomorphic in Re(z)>0. It agrees with (4.3) in Re(z)>1/2, so meromorphic uniqueness shows that (4.3) has no poles in Re(z)>0. Thus no zero has Re(rho)>1/2. Reflection excludes Re(rho)<1/2 as well. RH follows.

We have therefore proved all three equivalences from the explicit inputs.

## 5. Actual Fourier means, uniqueness, and arithmetic multiplicities

Under the equivalent conditions, use (4.1) and Fubini. For every real lambda and T>0,

\[
 \frac1{2T}\int_{-T}^T k(t)e^{-i\lambda t}\,dt
  =\int \operatorname{sinc}((x-\lambda)T)\,d\mu_K(x), \tag{5.1}
\]

where sinc(y)=sin(y)/y and sinc(0)=1. Its absolute value is at most one; its pointwise limit is the indicator of {lambda}. Dominated convergence proves the actual, un-subsequenced limit

\[
 a_K(\lambda)=\mu_K(\{\lambda\}) \quad\hbox{for every real }\lambda.
 \tag{5.2}
\]

Uniqueness of finite measures from their Fourier transforms is the exact standard fact used here. One proof is to convolve a finite complex measure with a Gaussian: Fourier inversion for the Gaussian shows that zero Fourier transform gives zero Gaussian convolution, and the Gaussian approximate identity then gives zero integral against every compactly supported continuous function. The measure is zero. This proves uniqueness without invoking a representation theorem for arbitrary positive-definite functions; the measure (4.2) was already explicitly constructed.

Consequently Gamma_K is exactly the set of distinct positive zero ordinates, and

\[
 m_K(\lambda)=(\lambda^2+1/4)a_K(\lambda)=m_\lambda
       \in\{1,2,\ldots\}. \tag{5.3}
\]

This arithmetic integrality comes from the explicit zero formula. It does not follow from positivity alone: k_*(t)=cos(t) is positive definite, but its mass at 1 is 1/2, giving (1+1/4)/2=5/8 rather than an integer.

Evenness makes the finite-T mean in (5.1) equal to

\[
 \frac1T\int_0^T k(t)\cos(\lambda t)\,dt.
\]

Put Y=e^T and X=e^t. Then dt=dX/X and e^{-t/2}=X^{-1/2}. The exact finite-cutoff equality becomes

\[
 \frac1{\log Y}\int_1^Y
       (G_\zeta(X)-b(X))X^{-3/2}\cos(\lambda\log X)\,dX.
 \tag{5.4}
\]

Taking Y to infinity proves the arithmetic coefficient formula, with no extra factor of two.

## 6. The cyclic Hilbert space and its multiplicity limitation

Take formal finite linear combinations of symbols e_v, v real, with
<e_u,e_v>=k(v-u), quotient by zero-norm vectors, and complete. The map

\[
 e_v\longmapsto [x\longmapsto e^{ixv}]
 \tag{6.1}
\]

is an isometry into L^2(mu_K). Its range is dense. Indeed, if h is orthogonal to all these exponentials, the finite complex measure overline(h) mu_K has zero Fourier transform; finiteness follows from Cauchy-Schwarz and the finite mass of mu_K. Fourier uniqueness gives h=0.

Translation e_v -> e_{v+t} therefore acts by multiplication by e^{ixt}. These operators form a strongly continuous unitary group: dominated convergence applies to |e^{ixt}-1|^2|h(x)|^2. Its selfadjoint generator is maximal multiplication by x,

\[
 (A_{\rm cyc}h)(x)=xh(x),\qquad
 {\cal D}(A_{\rm cyc})=\{[external-host-path] x^2|h(x)|^2d\mu_K(x)<\infty\}.
 \tag{6.2}
\]

This is the ordinary spectral multiplication theorem, or directly the difference-quotient generator of the displayed group with convention U_t=exp(it A_cyc).

Each signed atom has a one-dimensional L^2 fiber, whatever its mass. Thus the cyclic construction does not put m_lambda copies at a frequency of multiplicity m_lambda.

There is a smallest positive frequency lambda_min>0: zeros are discrete, Xi(0) is nonzero, and the counting formula guarantees that positive zeros exist. The restriction to positive frequencies has a bounded inverse and a trace-class inverse square, because

\[
 \sum_{\lambda\in\Gamma_K}\lambda^{-2}
 \leq \sum_{\lambda\in\Gamma_K}m_\lambda\lambda^{-2}<\infty.
\]

Its determinant is the reduced product

\[
 R(w)=\prod_{\lambda\in\Gamma_K}(1-w/\lambda^2). \tag{6.3}
\]

The full signed inverse square has two copies of every positive-frequency eigenvalue, hence determinant R(w)^2. By (1.2), G instead has each factor to exponent m_lambda. Equality R=G holds exactly when every m_lambda=1, since equality of entire functions preserves zero orders. This is precisely simplicity of all xi zeros under RH.

## 7. The separately constructed full-multiplicity realization

Now form the different Hilbert space

\[
 {\cal H}_K=\bigoplus_{\lambda\in\Gamma_K}\mathbb C^{m_K(\lambda)}.
\]

On the lambda summand set A_K=lambda I. Its maximal domain is

\[
 {\cal D}(A_K)=
 \left\{(v_\lambda):
       \sum_\lambda\lambda^2\|v_\lambda\|^2<\infty\right\}.
\]

It is selfadjoint. Let B_K=A_K^{-2} and C_K=(A_K^2+1/4)^{-1}; equivalently these have eigenvalues lambda^{-2} and (lambda^2+1/4)^{-1} on the indicated fibers. The zero-counting estimate makes both positive trace class. Direct summation gives

\[
 \operatorname{Tr}C_K
   =\sum_{\lambda>0}\frac{m_\lambda}{\lambda^2+1/4}
   =\frac{k(0)}2=\lambda_1, \tag{7.1}
\]

and

\[
 k(t)=2\operatorname{Tr}\bigl[C_K\cos(tA_K)\bigr]. \tag{7.2}
\]

The product inside the trace is trace class because cos(tA_K) is bounded by one in norm. The trace series is globally absolutely uniformly convergent.

Since lambda_min>0,

\[
 \|C_K\|=\frac1{\lambda_{\min}^2+1/4}<4.
\]

Thus I-C_K/4 has a bounded inverse, and the scalar identity on every fiber proves

\[
 B_K=C_K(I-C_K/4)^{-1}. \tag{7.3}
\]

The A–E products, now with the recovered full multiplicities, give

\[
 \det(I-wB_K)=G(w),\qquad
 \det(I-s(1-s)C_K)=2\xi(s). \tag{7.4}
\]

Within this specified spectral construction, frequencies and fiber dimensions are fixed by k, so any two choices of orthonormal bases give unitary-equivalent operators, with arbitrary unitary changes inside the prescribed fibers. This is not a uniqueness claim for arbitrary operators with the same determinant, nor does it identify this space with the cyclic construction. In particular it adds neither an unspecified zero eigenspace nor a nilpotent summand.

## 8. Non-decay without assuming RH

Suppose k(t) tended to zero as |t| tends to infinity. Continuity would make k bounded on the whole line, so Section 4 would imply RH. Under RH there is at least one positive atom of mu_K, by the zero-counting formula, and its mean (5.2) is nonzero. But a bounded function tending to zero has

\[
 \frac1{2T}\int_{-T}^T k(t)e^{-i\lambda t}\,dt\longrightarrow0
\]

for every lambda: split the integral at a fixed large compact interval and bound the tail by the uniform smallness of k. This contradicts the nonzero atom. Therefore k does not tend to zero. The argument is unconditional; it does not assume RH as a premise.

## 9. The exact Mellin/Weil form and two-point normalization

Use the Mellin convention

\[
 Mf(s)=\int_0^\infty f(x)x^{s-1}\,dx.
\]

For real t and Re(s)>0,

\[
 q_t(x)=e^{-t/2}{\bf1}_{(0,e^t]}(x),\qquad
 Mq_t(s)=e^{(s-1/2)t}/s. \tag{9.1}
\]

The endpoint of the interval is immaterial to the integral; the formula includes t=0 exactly.

For f,h in the finite complex span of these functions define

\[
 W(f,h)=\sum_\rho N_\rho
       \overline{Mf(1-\overline\rho)}\,Mh(\rho). \tag{9.2}
\]

The strip ensures both Mellin arguments have positive real part. Each finite-span numerator is bounded by a constant depending on that span on the strip; the denominators give a bound C/[|rho||1-rho|]. Equation (1.1) therefore proves absolute convergence and makes (9.2) a well-defined sesquilinear form on the actual functions, not just on their symbolic expressions.

For real u,v,

\[
\begin{aligned}
 \overline{Mq_u(1-\overline\rho)}Mq_v(\rho)
 &=\frac{e^{(1/2-\rho)u}}{1-\rho}
       \frac{e^{(\rho-1/2)v}}{\rho}\\
 &=\frac{e^{(\rho-1/2)(v-u)}}{\rho(1-\rho)} .
\end{aligned}
\]

Thus, including negative v-u through the reflection argument in Section 3,

\[
 W(q_u,q_v)=k(v-u). \tag{9.3}
\]

In particular this form is Hermitian, and its positivity on this span is precisely the Gram positivity in Section 4. No identification with an unspecified historical Weil form is made.

The displayed two-point formula requires **eta real**. Let t>=0, X=e^t, and a=X^{eta-1/2}, so a is real and positive. Sesquilinearity, reality, and evenness give

\[
\begin{aligned}
 W(q_0\pm a q_{-t},q_0\pm a q_{-t})
 &=k(0)(1+a^2)\pm2a\,k(t)\\
 &=2\lambda_1(1+X^{2\eta-1})
       \pm2X^{\eta-1}(G_\zeta(X)-b(X)).
\end{aligned} \tag{9.4}
\]

Both factors of two have separate origins: k(0)=2 lambda_1 and the two conjugate cross terms. The plus/minus sign is preserved. At X=1, a=1, the minus vector is zero and the plus vector is 2q_0; (9.4) gives respectively zero and 8 lambda_1=4k(0), as required.

For arbitrary complex a the correct identity instead is

\[
 W(q_0\pm a q_{-t},q_0\pm a q_{-t})
 =k(0)(1+|a|^2)\pm2\Re(a)k(t). \tag{9.5}
\]

Therefore the unqualified formula with a^2 and a in (9.4) is not a formula for arbitrary complex eta. This is an explicit scope correction, not an assumed consequence of the complex-span definition.

## 10. A precise one-sided Landau criterion

Here is the exact elementary Laplace version of Landau's theorem used.

**Landau lemma.** Let h:[0,infinity)->[0,infinity) be locally integrable, and define

\[
 \sigma_c=\inf\{\sigma\in\mathbb R:
                     \int_0^\infty h(t)e^{-\sigma t}dt<\infty\}.
\]

If sigma_c is a finite real number, H(z)=integral h(t)e^{-zt}dt is holomorphic in Re(z)>sigma_c and has no holomorphic continuation through the real point sigma_c.

For the last assertion, suppose there were a disk of holomorphic continuation centered at sigma_c. Choose a>sigma_c in the disk so close to sigma_c that the Taylor series of H at a converges at a-delta<sigma_c for some delta>0. The differentiated Laplace formula is valid at a, with

\[
 (-1)^nH^{(n)}(a)=\int_0^\infty t^nh(t)e^{-at}dt.
\]

Its moments are finite because a lies strictly to the right of the abscissa. Taylor convergence and monotone convergence for nonnegative terms then give

\[
 H(a-\delta)=
 \sum_{n\geq0}\frac{\delta^n}{n!}
       \int_0^\infty t^nh(t)e^{-at}dt
 =\int_0^\infty h(t)e^{-(a-\delta)t}dt<\infty,
\]

contradicting the definition of sigma_c. Holomorphy in the initial half-plane follows by domination on smaller half-planes. This proves the precise form needed here.

Put f(t)=G_zeta(e^t), t>=0. From the granted corrected formula,

\[
 f(t)=b(e^t)+\sum_\rho a_\rho e^{\rho t}=O(e^t). \tag{10.1}
\]

For Re(z)>1, termwise integration is justified by
sum|a_rho|/(Re(z)-1), and the b series is uniformly absolutely convergent. It gives

\[
 {\cal F}(z):=\int_0^\infty f(t)e^{-zt}dt
 =\frac{\log(2\pi)}z
  -\sum_{n\geq1}\frac1{2n(2n+1)(z+2n)}
  +\sum_\rho\frac{a_\rho}{z-\rho}. \tag{10.2}
\]

This continues meromorphically to the entire plane. Both series converge normally on compact sets avoiding their displayed poles. At each nontrivial zero rho, the residue is a_rho, which is nonzero. The b terms have poles only at 0 and the negative even integers, so cannot cancel any such pole. Distinct zero terms cannot cancel one another. Because there are no real nontrivial zeros, (10.2) is holomorphic in a neighborhood of every positive real number.

In particular there is **no pole at z=1** in (10.2). This is where the corrected X log X and (1+gamma_E)X regularization matters. Direct Laplace integration of the arithmetic definition, also in Re(z)>1, gives

\[
 {\cal F}(z)=
 \frac{-\zeta'(z)/\zeta(z)}{z(z-1)}
       -\frac1{(z-1)^2}
       +\frac{1+\gamma_E}{z-1}. \tag{10.3}
\]

For a single n the integral of
1_{t>=log n}(e^t/n-1)e^{-zt} is n^{-z}/[z(z-1)]. Formula (10.2), already granted through the corrected explicit formula and proved as a transform identity, certifies the cancellation at 1 in (10.3). No additional ungranted zero-free half-plane, prime number theorem, or assumed cancellation is used.

Now fix 0<theta<1. If the eventual lower bound holds, choose t_0 and K>=0 with

\[
 f(t)+Ke^{\theta t}\geq0\quad(t\geq t_0).
\]

Define h(t) to equal that expression for t>=t_0 and zero before t_0. For the eventual upper bound instead use h(t)=Ke^{theta t}-f(t) on the tail and zero before. Taking K larger if necessary permits K>=0 in either case. Thus for a sign epsilon equal to +1 or -1,

\[
 H(z)=\epsilon{\cal F}(z)
       -\epsilon\int_0^{t_0}f(t)e^{-zt}dt
       +K\frac{e^{-(z-\theta)t_0}}{z-\theta}. \tag{10.4}
\]

Initially Re(z)>1. The compact-interval integral is entire. Consequently the continuation in (10.4) has a genuine pole, with residue epsilon a_rho, at every nontrivial zero rho with Re(rho)>theta. It is holomorphic near every real point greater than theta: the only new possible pole is theta, the b poles are nonpositive, and the zeta zeros are nonreal.

Suppose for contradiction that a zero rho had beta=Re(rho)>theta. Let sigma_c be the abscissa for this nonnegative h. The growth (10.1) gives sigma_c<=1. If sigma_c<beta, including sigma_c=-infinity, the actual holomorphic Laplace transform would contain rho in its open domain, contradicting the genuine pole of (10.4) by analytic continuation. Thus sigma_c>=beta>theta, so sigma_c is finite. Landau's lemma forces a singularity at the real point sigma_c. But (10.4) is holomorphic in a neighborhood of precisely that real point. This contradiction proves that no zero has Re(rho)>theta.

All uses of continuation and noncancellation have now been explicit. Either one-sided bound separately suffices. At theta=1/2 reflection then yields RH. For theta<1/2 the bound cannot hold, because reflection and the existence of zeros force some zero to have real part greater than theta.

# G. Finite rationally weighted completed families

## 11. Symmetric normalization and the variable v=s(1-s)

Take the exact finite family and positive rational weights in the addendum. Define

\[
 H_i(s)=\frac{F_i(s)F_i^\vee(s)}{F_i(0)F_i^\vee(0)},
 \qquad b_i=M\alpha_i/2\in\mathbb Z_{\geq1}.
\]

The two functional equations, with epsilon_i epsilon_i^vee=1, give

\[
 H_i(s)=H_i(1-s),\qquad H_i(0)=H_i(1)=1.
\]

Thus

\[
 P_M(s)=F_0(s)^M\prod_iH_i(s)^{b_i}
 \tag{11.1}
\]

is nonzero entire of order at most one, satisfies P_M(s)=P_M(1-s), and has P_M(0)=P_M(1)=1. Finite products preserve the order bound. Its logarithmic derivative is M L.

For every zero in the family union,

\[
 \operatorname{ord}_\rho P_M=M S_\rho.
 \tag{11.2}
\]

Positive weights mean that every zero in that union appears, with no cancellation. Reflection preserves S_rho. At the central point the functional equations force

\[
 d_i:=\operatorname{ord}_{1/2}F_i
      =\operatorname{ord}_{1/2}F_i^\vee.
\]

Since F_0(1/2) is nonzero,

\[
 S_{1/2}=\sum_i\alpha_i d_i,\qquad
 \operatorname{ord}_{1/2}P_M
     =2\sum_i b_i d_i
     =M S_{1/2}. \tag{11.3}
\]

In particular the latter order is even.

Symmetry supplies an entire function Q_M with

\[
 P_M(s)=Q_M(s(1-s)),\qquad Q_M(0)=1. \tag{11.4}
\]

To see entire-ness directly, expand P_M(1/2+z) in even powers of z and replace z^2 by 1/4-v. The even power series has infinite radius and therefore gives an entire series in v.

The order of Q_M is at most one half. More explicitly, for any epsilon>0 the order-one bound on P_M gives

\[
 \log M_{Q_M}(R)\leq C_\epsilon(1+R^{(1+\epsilon)/2}),
\]

because the two solutions of s(1-s)=v have |s|=O(sqrt(1+|v|)). Choosing epsilon<1 gives a bound O(R^p) with p<1, so Q_M has minimal exponential type. Jensen's formula with Q_M(0)=1 yields N_Q(R)=O(R^p). A dyadic sum then gives reciprocal summability of its nonzero zeros. The lemma in Section 2 proves its exact genus-zero product; there is no unexplained exponential factor.

## 12. The determinant, multiplicities, and the central pole

For a noncentral reflection pair {rho,1-rho}, put

\[
 v_\rho=\rho(1-\rho)\ne0.
\]

The map s -> s(1-s) has nonzero derivative at both members of that pair, so the order of the corresponding zero of Q_M is exactly M S_rho. Two distinct unordered reflection pairs cannot have the same v, since the solutions of s^2-s+v=0 are exactly such a pair.

At the center,

\[
 s(1-s)-1/4=-(s-1/2)^2.
\]

Consequently the zero order of Q_M at v=1/4 is

\[
 m_c=M S_{1/2}/2=\sum_i b_i d_i\in\mathbb Z_{\geq0}. \tag{12.1}
\]

This is the required ramification factor; it is not optional.

Take C_M diagonal with eigenvalue v_rho^{-1} of multiplicity M S_rho for every noncentral pair, and eigenvalue 4 of multiplicity m_c at the center. The Hilbert space is the orthogonal sum of exactly these finite-dimensional fibers. The genus-zero construction shows that the sum of the absolute values of all these eigenvalues is finite. Hence C_M is normal and trace class, and

\[
 \det(I-vC_M)=Q_M(v),\qquad
 \det(I-s(1-s)C_M)=P_M(s). \tag{12.2}
\]

Off the zeros, differentiation of the normally convergent product gives

\[
 L(s)=\frac{2s-1}{M}
     \operatorname{Tr}\!\left[C_M(I-s(1-s)C_M)^{-1}\right].
 \tag{12.3}
\]

The trace series converges locally uniformly away from determinant zeros, by trace-class summability and boundedness of the resolvent on such compact sets. Both sides then define the same meromorphic function globally.

Check the central pole directly, without dividing by 2s-1. Set z=s-1/2. A single central eigenvalue contributes

\[
 \frac4{1-4s(1-s)}=\frac1{z^2}
\]

to the resolvent trace. Its multiplicity m_c therefore contributes

\[
 \frac{2z}{M}\frac{m_c}{z^2}
      =\frac{S_{1/2}}z
\]

to L. This is exactly its logarithmic-derivative residue. If m_c=0, the trace is holomorphic at the center and its product by 2z/M vanishes there, again as symmetry requires.

## 13. Positivity and the exact role of the upper bound 4

If every family zero is on the critical line, write rho=1/2+i tau with real tau, including tau=0 when allowed for the added family. Then

\[
 v_\rho=1/4+\tau^2,\qquad
 0<v_\rho^{-1}\leq4.
\]

Thus 0<=C_M<=4I.

Conversely, suppose 0<=C_M<=4I. Every family zero occurs in its divisor with positive multiplicity, so every corresponding v_rho is real and at least 1/4. For rho=beta+i tau,

\[
 v_\rho=\beta(1-\beta)+\tau^2+i\tau(1-2\beta).
\]

If tau is nonzero, reality forces beta=1/2. If tau=0, the strict strip gives beta(1-beta)<=1/4, with equality exactly at beta=1/2. Since v_rho>=1/4, equality is forced. Hence all zeros lie on the critical line.

In fact positivity alone has the weaker exact geometric meaning that every zero lies either on the critical line or on the real interval (0,1). A real off-center zero gives

\[
 v_\rho=\beta(1-\beta)<1/4,\qquad
 v_\rho^{-1}>4,
\]

which is compatible with positivity but violates the upper bound.

A concrete permitted additional factor makes this boundary visible. Let r=1/3,

\[
 F_i(s)=s-r,\qquad F_i^\vee(s)=1-s-r,\qquad
 \epsilon_i=\epsilon_i^\vee=1.
\]

Both endpoint values are nonzero, their zeros are r and 1-r, and

\[
 H_i(s)=1-\frac{s(1-s)}{r(1-r)}.
\]

Its diagonal eigenvalue is 9/2, positive and greater than 4. This shows exactly why positivity does not detect that hypothetical real off-center pair. It does not assume that the independent F_0 summand is positive; saying that the whole family is positive still imposes the RH condition on that summand.

## 14. When a single ordinary determinant represents L

**Claim.** There is a trace-class T, on some Hilbert space, with ordinary determinant D(v)=det(I-vT) and

\[
 L(s)=\frac{d}{ds}\log D(s(1-s))
 \tag{14.1}
\]

if and only if every noncentral S_rho is a nonnegative integer and S_{1/2}/2 is a nonnegative integer. Missing zeros are interpreted as order zero.

For necessity, D is entire, D(0)=1, and every zero has a nonnegative integral order. At a noncentral rho the map to v is unramified, so the residue of the logarithmic derivative in (14.1) is an integer, namely the order of D at v_rho. The residue of L is S_rho. At the center a zero of D of order m gives order 2m after composition, so S_{1/2}=2m. Any additional zero of D would produce an additional pole after composition, including at the center, and cannot be hidden by the vanishing factor 2s-1. Thus the indicated conditions are necessary even for nonnormal T and on nonseparable Hilbert spaces.

For sufficiency, put eigenvalue v_rho^{-1} in a diagonal T with multiplicity S_rho for each noncentral pair, and put eigenvalue 4 with multiplicity S_{1/2}/2. These are integral by hypothesis. The absolute eigenvalue sum is 1/M times the sum for C_M, so T is trace class. Its normalized product D obeys

\[
 D(v)^M=Q_M(v)
\]

by the exact products and their multiplicities, including the central multiplicity. Differentiation after composition proves (14.1). There is no extra entire logarithmic-derivative term, because the genus-zero product in Section 11 was exact.

Equivalently, if an arbitrary candidate D satisfies (14.1), then near s=0 both D(s(1-s))^M and P_M(s) are nonzero, have the same logarithmic derivative, and equal 1 at zero. They agree there and therefore everywhere. Comparison of divisors again proves necessity. This gives a second way to see that normalization does not leave an arbitrary multiplicative factor.

## 15. Integer multipliers, central examples, and inverse-closed families

The denominator-lcm assertion needs the word **integer**. Let d_* be the least common multiple of the reduced denominators of all noncentral S_rho and of S_{1/2}/2, taking the denominator of zero to be one. Then

\[
 d_*=\min\{k\in\mathbb Z_{>0}:
       kS_\rho\in\mathbb Z_{\geq0}\text{ for all noncentral pairs, and }
       kS_{1/2}/2\in\mathbb Z_{\geq0}\}. \tag{15.1}
\]

This lcm is finite even though the zero set is infinite. A fixed common denominator for the finitely many rational numbers alpha_i/2 already clears every S_rho and, using (11.3), every S_{1/2}/2. Thus every reduced denominator divides that fixed integer; only finitely many distinct denominators can occur. Section 14 applied to kL shows that (15.1) is exactly the least positive integer multiplier permitting an ordinary determinant at the divisor level.

This integer may be smaller than the M needed to make every separate exponent b_i integral, because divisor multiplicities may combine. The statement is not the least positive real multiplier: for the single rational number 2, that would be 1/2, whereas the denominator-lcm is 1. In this analytic setting one can also take F_i=F_i^vee=F_0 and alpha_i=1; then all noncentral S_rho=2 ord_rho F_0, so multiplier 1/2 already clears them while their denominator-lcm is 1. Thus the integer quantifier is essential.

If each alpha_i is either 1 or 1/d for a common positive integer d, M=2d gives b_i=d or 1, so it is sufficient. It need not be minimal.

The center supplies a sharp independent obstruction even when all S_rho themselves are integers. Take alpha_i=1,

\[
 F_i(s)=s-\tfrac12,\qquad
 F_i^\vee(s)=\tfrac12-s,\qquad
 \epsilon_i=\epsilon_i^\vee=1.
\]

These satisfy all the hypotheses, and H_i(s)=1-4s(1-s). At the center S_{1/2}=1, so S_{1/2}/2=1/2. No ordinary D can represent L, despite that integral S_{1/2}. With M=2, C_M has a single central eigenvalue 4, whose pullback contributes the required central order two to P_M and residue one to L after dividing by M.

The preceding r=1/3 example with alpha_i=1 separately gives S_r=S_{1-r}=1/2, since F_0 has no real zeros. Thus it exhibits the noncentral denominator obstruction as well.

To give a precise analytic meaning to inverse-closedness, assume an involution i -> i^vee on I for which F_i^vee is a nonzero scalar multiple of F_{i^vee}, and assume alpha_{i^vee}=alpha_i. Reindexing gives

\[
 \sum_i\frac{\alpha_i}{2}
   \bigl(\operatorname{ord}_\rho F_i+
                    \operatorname{ord}_\rho F_i^\vee\bigr)
 =\sum_i\alpha_i\operatorname{ord}_\rho F_i.
\]

Consequently

\[
 S_\rho=\operatorname{ord}_\rho F_0
                +\sum_i\alpha_i\operatorname{ord}_\rho F_i,\qquad
 L=\frac{F_0'}{F_0}+\sum_i\alpha_i\frac{F_i'}{F_i}. \tag{15.2}
\]

The statement follows from this analytic identification of the dual indices, not merely from giving an unrelated set an involution. No character-theoretic theorem is being assumed.

## 16. Why the factor 1/M cannot be absorbed by scaling C_M

Let C=C_M be positive, nonzero and trace class, and M>1. For |v|<1/||C||, norm convergence of the geometric series and the trace ideal estimate give

\[
 \frac1M\operatorname{Tr}[C(I-vC)^{-1}]
   =\sum_{n\geq0}\frac{\operatorname{Tr}C^{n+1}}M\,v^n,
\]

whereas

\[
 \operatorname{Tr}[(C/M)(I-vC/M)^{-1}]
   =\sum_{n\geq0}
       \frac{\operatorname{Tr}C^{n+1}}{M^{n+1}}\,v^n.
\]

The constants match, but the coefficients of v are respectively
Tr(C^2)/M and Tr(C^2)/M^2. Positivity and C nonzero imply Tr(C^2)>0. Thus these analytic functions are different. Multiplication by 2s-1 and substitution v=s(1-s) cannot hide the difference: near s=0 the factor is nonzero and v is a local coordinate. The replacement C_M -> C_M/M therefore cannot absorb the scalar factor 1/M in (12.3).

The correct operation when Section 14's divisibility condition holds is reduction of the spectral multiplicities, not scaling of the eigenvalues. The trivial exceptions M=1 or C=0 are outside the stated strict case.

## 17. Reconstruction verdict and boundaries

F is proved from the explicitly granted smoothed formula and classical zeta inputs. The boundedness implication uses a genuine-pole Laplace argument; the one-sided criterion uses a separately stated and proved nonnegative Laplace Landau lemma. The spectral weights recover full multiplicities, while the cyclic Hilbert space by itself has only one dimension per signed frequency. The exact Mellin convention, conjugation, endpoint, signs, and both factors of two are accounted for.

G is proved for the full stated finite analytic family without a character-theoretic premise. The order bound and reflection symmetry eliminate an exponential factor after descent to v=s(1-s). Central ramification halves the multiplicity of the v-divisor. Ordinary determinant realizability is exactly the resulting integral-divisor condition. The upper bound 4 is necessary to exclude real off-center zeros, and scaling eigenvalues cannot replace scaling a logarithmic derivative.

The two necessary scope clarifications are explicit: eta is real in the displayed two-point formula; and the denominator-lcm is the least positive integer multiplier. Without these quantifiers the literal unrestricted assertions are false, with the corrections and counterexamples above. The intended claims otherwise require no mathematical repair.

**End of the complete original F–G reconstruction. No external Paper XV proof or source lookup preceded its preservation.**

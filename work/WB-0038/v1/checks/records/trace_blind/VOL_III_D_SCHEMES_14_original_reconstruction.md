# Paper XIV — original independent reconstruction

**Model:** GPT-6 Astra (OpenAI). **Mode:** ChatGPT Pro. **Effort setting:** not exposed by the runtime.  
**Work begun:** 29 November 2026. **Completed:** 30 November 2026 UTC. The exact preservation time is recorded separately on sealing.

## 0. Inputs, exposure, and conclusions

The statement-only packet was read at **2026-11-29 23:36:34 UTC**. Its SHA-256 was checked as ac786822b71fce08928b6c1d336acb7e57be37d51ab1ee8334e4bcafbea87245. A coherent incomplete checkpoint was saved for the 23:40 UTC checkpoint; it remains an unfinished historical record. A **statement-only addendum**, acknowledged at 23:46:34 UTC, requested the case of a zero of order m at the origin and precise complex-coefficient domination. Both are included below.

No Paper XIV target manuscript, sourcegeometry_H file, prior research proof, H/P14 audit, research_cache, other worker's argument, or external mathematical source was opened before this original's preservation. Earlier Paper XIII work consulted four unrelated Stacks Project pages about schemes, separately logged in those records; they supplied no Paper XIV argument. The standard facts used here are explicitly identified. No historical novelty claim is made.

The all-elements spectral-log theorem is valid on 1+(M∩L¹(τ)), including noninvertibles, without a factor, separability, or σ-finiteness hypothesis. The normalized regularization and upper semicontinuity assertions are valid. Ordinary trace-norm continuity fails in general. The proposed decreasing-singular-value functional on B(ℓ²) is not multiplicative. A total extended-valued multiplicative determinant retaining spectral-log values on pure scalars is impossible.

The analytic genus-zero conclusion holds, including the addendum and finite or empty nonzero zero sets. A proof from Jensen's formula avoids an entire-function factorization theorem. The Hilbert-space trace theorem follows for nonnormal operators on arbitrary Hilbert spaces. A distinct conditional argument verifies sufficiency of the stipulated determinant foundations.

## 1. Standard facts and notation

Let M be a nonzero unital complex von Neumann algebra with a faithful normal semifinite trace τ. Set
\[
J=M\cap L^1(\tau),\qquad \|K\|_1=\tau(|K|),\qquad D=1+J.
\]
The following standard semifinite trace-ideal facts are used without separability or σ-finiteness:

- J is a two-sided *-ideal, with \(\|XKY\|_1\leq\|X\|\|K\|_1\|Y\|\).
- The trace extends linearly to J, with \(|\tau K|\leq\|K\|_1\), \(\tau(K^*)=\overline{\tau(K)}\), and \(\tau(KX)=\tau(XK)\) for K∈J and X∈M.
- Spectral functional calculus and normal monotone convergence apply to positive affiliated operators. Subtraction is used only when a positive part has finite trace or both terms are in J.
- J with \(\|\cdot\|+\|\cdot\|_1\) is complete. Trace-norm convergent Bochner integrals may be traced termwise. The integrals asserted below to equal bounded functional-calculus expressions also converge in operator norm.

In a general semifinite algebra, trace-norm convergence need not imply operator-norm boundedness. The proof does not assume such a bound.

D is closed under products and adjoints. An invertible A∈D has \(A^{-1}-1=-A^{-1}(A-1)\in J\).

For the later analytic argument, the standard facts used are normal convergence of absolutely convergent canonical products, Jensen's formula, a holomorphic logarithm for a zero-free entire function, harmonic Fourier/Cauchy coefficient identities, and differentiation under local uniform convergence.

For Hilbert spaces, the standard facts are singular-value decomposition and finite-rank density of trace class, trace-ideal inequalities and trace cyclicity, finite-dimensional determinants and unitary Schur triangularization, and the compact-operator spectral theorem with finite-rank Riesz projections at nonzero eigenvalues. None includes the infinite-dimensional trace-eigenvalue formula being proved. Coefficient estimates, determinant continuity and multiplicativity, zero multiplicities, minimal type, and the trace formula are established below.

# Part I. Spectral-log determinants

## 2. Well-definedness and normalized logarithms

### 2.1 Positive perturbations of the identity

For bounded C≥0 with C−1∈J, put
\[
\ell(C)=\tau(\log C)
       =\tau((\log C)_+)-\tau((\log C)_-).
\]
Because \(\log^+x\leq(x-1)_+\),
\[
\tau((\log C)_+)\leq\tau((C-1)_+)\leq\|C-1\|_1.
\]
Hence \(\ell(C)\in\mathbb R\cup\{-\infty\}\), with no ∞−∞ ambiguity.

For δ>0 define
\[
C_\delta=\frac{C+\delta1}{1+\delta},\qquad
\ell_\delta(C)=\tau(\log C_\delta).
\]
The normalized difference \(C_\delta-1=(C-1)/(1+\delta)\) lies in J. The logarithm lies in J as well, by the functional-calculus identity
\[
\log C_\delta=\int_0^\infty
\left(\frac1{1+\delta+s}1-(C+\delta+s)^{-1}\right)\,ds. \tag{2.1}
\]
The integrand is \((C-1)(C+\delta+s)^{-1}/(1+\delta+s)\). Its trace norm is bounded by
\[
\frac{\|C-1\|_1}{(\delta+s)(1+\delta+s)},
\]
an integrable function; the same operator-norm estimate proves convergence to the bounded logarithm. This formula is not a subtraction of two infinite scalar traces.

For C,D in this positive set, the resolvent identity gives
\[
\log C_\delta-\log D_\delta
=\int_0^\infty
(D+\delta+s)^{-1}(C-D)(C+\delta+s)^{-1}\,ds,
\]
so
\[
\|\log C_\delta-\log D_\delta\|_1
 \leq\delta^{-1}\|C-D\|_1,\qquad
|\ell_\delta(C)-\ell_\delta(D)|
 \leq\delta^{-1}\|C-D\|_1. \tag{2.2}
\]
No upper bound for ||C|| or ||D|| enters this estimate.

### 2.2 Removing regularization

As δ decreases to zero, the positive part of \(\log((x+\delta)/(1+\delta))\) increases to \(\log^+x\), and its negative part increases to \((-\log x)_+\). Their signs are determined by x−1. Normal monotone convergence, with the positive trace finite, yields
\[
\ell_\delta(C)\longrightarrow\ell(C), \qquad \delta\downarrow0, \tag{2.3}
\]
including \(\ell(C)=-\infty\). Normalization is essential for infinite τ(1).

### 2.3 Arbitrary A∈D

For A=1+K,
\[
A^*A-1=K^*+K+K^*K\in J,\qquad
|A|-1=(A^*A-1)(|A|+1)^{-1}\in J.
\]
Thus the positive part of log|A| is integrable. Define
\[
\Delta_\tau(A)=\exp\tau(\log|A|)
 =\exp\!\left(\tfrac12\ell(A^*A)\right),\qquad e^{-\infty}=0. \tag{2.4}
\]
The equality follows from spectral calculus. Its value is finite and nonnegative. If A is invertible, log|A| is bounded and in J, and Δ(A) is strictly positive.

## 3. Upper semicontinuity, order, and auxiliary regularization

### 3.1 Upper semicontinuity without operator-norm bounds

For x≥0,
\[
\log x\leq\log\frac{x+\delta}{1+\delta}+\delta(x-1)_+. \tag{3.1}
\]
For x≤1 the first logarithm is already smaller. For x≥1 their difference is
\[
\log\frac{(1+\delta)x}{x+\delta}
=\log\left(1+\frac{\delta(x-1)}{x+\delta}\right)
\leq\delta(x-1).
\]
Tracing the spectral inequality gives
\[
\ell(C)\leq\ell_\delta(C)+\delta\|C-1\|_1. \tag{3.2}
\]
If \(C_j\to C\) in trace norm within the positive set, the numbers \(\|C_j-1\|_1\) are bounded, say by L. From (2.2),
\[
\limsup_j\ell(C_j)\leq\ell_\delta(C)+\delta L.
\]
Let δ decrease to zero and use (2.3):
\[
\boxed{\limsup_j\ell(C_j)\leq\ell(C).} \tag{3.3}
\]
When ell(C)=−∞ the same bounds tend to −∞. Since trace norm is a metric, the sequential assertion proves upper semicontinuity.

### 3.2 Monotonicity

For \(0\leq C\leq D\), both differing from 1 by J,
\[
\ell(C)\leq\ell(D). \tag{3.4}
\]
Indeed positive inverse order in the resolvent integral gives \(\log C_\delta\leq\log D_\delta\). Their traces are finite and ordered; (2.3) gives the extended-real limit. No +∞ term occurs.

### 3.3 Logarithmic concavity

For positive invertible X the quadratic-form identity
\[
\langle X^{-1}v,v\rangle
=\sup_w\{2\operatorname{Re}\langle v,w\rangle-\langle Xw,w\rangle\}
\]
shows operator convexity of inverse: a supremum of affine functions is convex. Integrating negative inverses in the resolvent formula gives operator concavity of logarithm. This argument works in any faithful representation, regardless of separability.

Apply it to Cδ,Dδ and use
\[
\theta C_\delta+(1-\theta)D_\delta
=\frac{\theta C+(1-\theta)D+\delta}{1+\delta}.
\]
Taking traces and then δ↓0 yields, for 0<θ<1,
\[
\ell(\theta C+(1-\theta)D)
\geq\theta\ell(C)+(1-\theta)\ell(D). \tag{3.5}
\]
If both right-hand values are finite this follows by ordinary convergence; if one is −∞ the inequality is automatic.

### 3.4 The specified D₀ limit

Assume D₀≥0, D₀−1∈J, and ell(D₀)>−∞, so ell(D₀) is finite. Set
\[
E_\varepsilon=\frac{C+\varepsilon D_0}{1+\varepsilon}.
\]
It belongs to the positive set, and
\[
\|E_\varepsilon-C\|_1
=\frac{\varepsilon}{1+\varepsilon}\|D_0-C\|_1\to0.
\]
If ell(C)=−∞, upper semicontinuity gives ell(Eε)→−∞ directly. If ell(C) is finite, concavity gives
\[
\ell(E_\varepsilon)\geq
\frac{\ell(C)+\varepsilon\ell(D_0)}{1+\varepsilon}\to\ell(C).
\]
Together with upper semicontinuity this proves the claimed limit. No expression involving subtraction of \(\log(1+\varepsilon)\tau(1)=\infty\) is introduced.

## 4. Adjoint invariance without a polar-index assumption

For A=1+K let H=A*A, H'=AA*. Their differences from 1 are in J. For s>0 put \(R=(H+s)^{-1}\), \(R'=(H'+s)^{-1}\). Their difference is in J. Intertwining gives AR=R'A, hence
\[
[A^*,AR]=A^*AR-ARA^*=(1-sR)-(1-sR')=-s(R-R').
\]
But \([A^*,AR]=[K^*,AR]\) has trace zero by cyclicity. Therefore
\[
\tau(R-R')=0. \tag{4.1}
\]
This is a trace of a difference, not a subtraction of infinite resolvent traces.

Subtracting the normalized logarithmic integrals gives a trace-norm convergent integral of these trace-zero differences. Thus ellδ(H)=ellδ(H') for every δ>0, and (2.3) gives ell(H)=ell(H'), including −∞. Consequently
\[
\boxed{\Delta_\tau(A^*)=\Delta_\tau(A).} \tag{4.2}
\]
No unitary extension of a polar partial isometry, equality of kernel projections, factor assumption, or index argument is needed.

## 5. Invertible multiplicativity

### 5.1 Logarithmic differentiation

Let A(t) be an invertible D-valued path, continuously differentiable in \(\|\cdot\|+\|\cdot\|_1\), with A'(t)∈J. Its inverse is uniformly bounded on a compact parameter interval. Put H(t)=A(t)*A(t). Differentiate the logarithmic resolvent formula in trace norm. A common bound H(t)≥m1 and \(\|H'(t)\|_1/(m+s)^2\) justify differentiation under the integral. Cyclicity then yields
\[
\frac d{dt}\tau(\log H)
=\int_0^\infty\tau((H+s)^{-1}H'(H+s)^{-1})\,ds
=\tau(H^{-1}H').
\]
The last step uses \(\int_0^\infty(H+s)^{-2}ds=H^{-1}\) in norm. Expanding \(H'=A'^*A+A^*A'\) gives
\[
\frac d{dt}\log\Delta_\tau(A(t))
=\operatorname{Re}\tau(A(t)^{-1}A'(t)). \tag{5.1}
\]
All traced terms lie in J.

### 5.2 Paths from 1

Every invertible A∈D admits such a path. Write A=UP with P=|A| positive invertible and U unitary. Then P−1, P⁻¹−1, U−1 lie in J. The bounded Q=log P lies in J because \(|\log x|\leq c|x-1|\) on its compact positive spectrum.

Let L=Arg U be the bounded principal argument in [−π,π], defined by Borel calculus. The inequality \(|\theta|\leq(\pi/2)|e^{i\theta}-1|\) proves L∈J. The path
\[
A(t)=e^{itL}e^{tQ},\qquad 0\leq t\leq1,
\]
joins 1 to A, remains in D, and is differentiable in the sum norm with derivative in J. These claims follow from the exponential series and the ideal inequalities. The principal argument is fixed; its possible spectral branch jump does not affect norm differentiability of t↦e^(itL).

### 5.3 Product identity

For fixed invertible B∈D, (5.1) and trace cyclicity give
\[
\frac d{dt}\log\Delta(A(t)B)
=\operatorname{Re}\tau(B^{-1}A(t)^{-1}A'(t)B)
=\frac d{dt}\log\Delta(A(t)).
\]
The difference is constant, with value log Δ(B) at t=0. Therefore
\[
\Delta_\tau(AB)=\Delta_\tau(A)\Delta_\tau(B)
\quad\text{for invertible }A,B\in D. \tag{5.2}
\]
This does not assume a logarithm identity for noncommuting products.

## 6. All elements by spectral flooring

### 6.1 Floors stay in 1+J

For H≥0 with H−1∈J and 0<η<1 set \(H_\eta=H\vee\eta1\). It is positive invertible. Fix η₀<1 and let e be the spectral projection \(1_{[0,\eta_0]}(H)\). Since \(|H-1|\geq(1-\eta_0)e\),
\[
\tau(e)\leq\frac{\|H-1\|_1}{1-\eta_0}<\infty.
\]
For η≤η₀,
\[
0\leq H_\eta-H\leq\eta e,\qquad
\|H_\eta-H\|_1\leq\eta\tau(e)\to0. \tag{6.1}
\]
Thus Hη−1∈J. The floors decrease to H. Monotonicity and upper semicontinuity force ell(Hη)→ell(H).

For B∈D, \(C_\eta=B^*H_\eta B\) and C=B*HB are positive perturbations of 1 by J. They satisfy Cη≥C and
\[
\|C_\eta-C\|_1\leq\|B\|^2\|H_\eta-H\|_1\to0.
\]
The same order and semicontinuity argument yields
\[
\ell(B^*H_\eta B)\to\ell(B^*HB), \tag{6.2}
\]
including −∞. The floor changes H only on a finite-trace spectral region.

### 6.2 One factor invertible

First take B invertible. Hη^(1/2) is an invertible member of D. Invertible multiplicativity and adjoint invariance imply
\[
\ell(B^*H_\eta B)=\ell(H_\eta)+\ell(B^*B).
\]
The second term is finite. Pass to the limits in (6.1)–(6.2):
\[
\ell(B^*HB)=\ell(H)+\ell(B^*B)\quad(B\text{ invertible}). \tag{6.3}
\]
With H=A*A, this proves Δ(AB)=Δ(A)Δ(B) for arbitrary A and invertible B. Adjoint invariance gives the result when the left factor is invertible.

### 6.3 Neither factor assumed invertible

Now let B be arbitrary. Since Hη^(1/2) is invertible, the one-invertible-factor result gives
\[
\ell(B^*H_\eta B)=\ell(H_\eta)+\ell(B^*B). \tag{6.4}
\]
If ell(B*B)=−∞, every right side is −∞, and monotonicity forces ell(B*HB)=−∞. Otherwise that term is finite and the limits give the same identity. Hence
\[
\boxed{\ell(B^*HB)=\ell(H)+\ell(B^*B)} \tag{6.5}
\]
for every H≥0 with H−1∈J and every B∈D. All quantities lie in \(\mathbb R\cup\{-\infty\}\), so addition is defined. Taking H=A*A proves
\[
\boxed{\Delta_\tau(AB)=\Delta_\tau(A)\Delta_\tau(B)}
\qquad(A,B\in1+J), \tag{6.6}
\]
including noninvertibles and zero determinant values. Exponentiating (6.5) proves the stated congruence identity.

If τ(1)<∞, every bounded K lies in J, so 1+J=M. All conclusions then hold for all elements of M. The argument required neither a factor nor separability nor a countable exhaustion of the algebra by finite projections.

## 7. Explicit boundary counterexamples

### 7.1 Failure of ordinary trace-norm continuity

In \(M=L^\infty([0,1])\) with τ integration, let C_n=e^(−n) on [0,1/n] and C_n=1 elsewhere. These are positive invertible bounded functions, and
\[
\|C_n-1\|_1=\frac{1-e^{-n}}n\to0,\qquad
\ell(C_n)=-1,\qquad \ell(1)=0.
\]
Thus ell is not trace-norm continuous. The determinant also fails continuity: Δ(C_n)=e⁻¹ while Δ(1)=1. With e^(−n²) on the small interval, ell(C_n)=−n instead. This is compatible with upper semicontinuity.

### 7.2 Decreasing singular values lose the negative logarithmic contribution

On B(ℓ²), with its usual trace, take
\[
A=\operatorname{diag}(2,1,1,\ldots),\qquad
B=A^{-1}=\operatorname{diag}(1/2,1,1,\ldots).
\]
Both are invertible members of 1+J. The decreasing singular-value function has μ_t(A)=2 for 0≤t<1 and μ_t(A)=1 thereafter. For B, μ_t(B)=1 for every finite t: its norm and essential norm are both 1, so finite-rank removal cannot expose its one singular value below the infinite identity tail.

The functional \(\exp\int_0^\infty\log\mu_t(\cdot)\,dt\) therefore takes values 2 on A, 1 on B, and 1 on AB=1. It is not multiplicative. The actual spectral-log values are Δ(A)=2 and Δ(B)=1/2.

### 7.3 Impossible total extension retaining scalar spectral-log values

The spectral-log values of pure scalars on B(ℓ²) are
\[
\Delta(2I)=\infty,\qquad
\Delta(I/2)=0,\qquad
\Delta(0)=0,\qquad
\Delta(I)=1.
\]
All lie in the scalar-plus-compact domain, with compact term zero. Multiplicativity applied to (I/2)(2I)=I forces a single-valued product 0·∞ to equal 1. Applied to 0(2I)=0 it forces that same product to equal 0. No choice of a single value can work.

This concerns an extension retaining spectral-log values wherever already defined on the larger domain, in particular on pure scalars. Agreement only on 1+J, with all other scalar values unconstrained, would be a different algebraic extension problem; this scalar argument alone would not settle it.

# Part II. Minimal exponential type and genus-zero products

## 8. The analytic product theorem

### 8.1 Full statement with a zero at the origin

Let f be a nonzero entire function such that for every ε>0,
\[
|f(z)|\leq C_\varepsilon e^{\varepsilon|z|}\quad(z\in\mathbb C). \tag{8.1}
\]
Let m be its order of vanishing at 0 and \(c=f^{(m)}(0)/m!\ne0\). List the nonzero zeros z_j with multiplicity and assume \(\sum_j|z_j|^{-1}<\infty\). Then
\[
\boxed{f(z)=c z^m\prod_j(1-z/z_j).} \tag{8.2}
\]
The product converges absolutely and locally uniformly. Empty products equal 1. This includes the normalized original statement and the finite and empty nonzero zero sets.

### 8.2 The product itself has minimal type

Let P(z)=∏(1−z/z_j). Absolute reciprocal summability proves local uniform convergence, exactly the specified zeros, and P(0)=1. On |z|≤r,
\[
M_P(r)\leq\prod_j(1+r/|z_j|).
\]
For each fixed N,
\[
\frac{\log M_P(r)}r
\leq\frac1r\sum_{j\leq N}\log(1+r/|z_j|)
    +\sum_{j>N}|z_j|^{-1}.
\]
The finite sum divided by r tends to zero; the remaining bound can be made arbitrarily small. Thus log M_P(r)=o(r). Finite and empty products satisfy this too.

Normalize \(g=f/(cz^m)\), with removable value g(0)=1. This remains entire of minimal type: outside the unit disk division by z^m does not increase the exponential bound, and a constant bounds the function on the disk. Its zeros agree with those of P.

### 8.3 Eliminating the zero-free quotient without Hadamard factorization

The quotient h=g/P is entire and zero-free, with h(0)=1. It has an entire logarithm L with L(0)=0 and h=e^L. Define
\[
m(r,u)=\frac1{2\pi}\int_0^{2\pi}\log^+|u(re^{i\theta})|\,d\theta.
\]
Choose arbitrarily large radii with no zero of P on the circle. Jensen's formula gives
\[
\frac1{2\pi}\int_0^{2\pi}\log|P(re^{i\theta})|\,d\theta
=\sum_{|z_j|<r}\log(r/|z_j|)\geq0.
\]
Consequently \(m(r,1/P)\leq m(r,P)\leq\log M_P(r)=o(r)\). Since
\(\log^+|g/P|\leq\log^+|g|+\log^+|1/P|\),
\[
m(r,h)\leq\log M_g(r)+\log M_P(r)=o(r). \tag{8.3}
\]

Let u=Re L. Its circle mean is u(0)=0, so its mean absolute value equals 2m(r,h)=o(r). If \(L(z)=\sum_{k\geq1}c_kz^k\), the harmonic Fourier identity is
\[
\frac12c_kr^k
=\frac1{2\pi}\int_0^{2\pi}u(re^{i\theta})e^{-ik\theta}\,d\theta
\quad(k\geq1).
\]
Therefore \(|c_k|\leq4m(r,h)/r^k=o(r^{1-k})\). Let r tend to infinity through the chosen radii. Every c_k vanishes, including c_1. Thus L=0, h=1, and g=P, proving (8.2).

This proof uses normal convergence of the product, Jensen's formula, an entire logarithm for a zero-free function on the plane, and the elementary harmonic coefficient identity. It does not assume the desired elimination of an exponential factor through a factorization theorem.

## 9. An unambiguous coefficient-domination condition

There is no order on complex coefficients. The following precise, slightly broader hypothesis suffices.

Let
\[
G(z)=\sum_{n\geq0}b_nz^n
=c_Gz^q\prod_j(1-z/w_j),\qquad
c_G\ne0,\quad q\geq0,\quad \sum_j|w_j|^{-1}<\infty, \tag{9.1}
\]
with no nonconstant exponential factor. This explicit genus-zero form includes polynomials. Let \(f(z)=\sum a_nz^n\) be entire. Suppose fixed C,R>0 and N≥0 satisfy
\[
|a_n|\leq C R^n|b_n|\quad(n\geq N). \tag{9.2}
\]
Then f has minimal exponential type. Ordinary absolute coefficientwise domination is C=R=1, N=0; fixed dilation and finitely many exceptional coefficients do not change the conclusion.

Put α_j=|w_j|⁻¹. Finite product expansion and local uniform passage to the limit give
\[
|b_{q+k}|\leq|c_G|e_k(\alpha_1,\alpha_2,\ldots),
\qquad b_n=0\ (n<q).
\]
The elementary symmetric sums are finite because
\(e_k(\alpha)\leq(\sum\alpha_j)^k/k!\). Thus
\[
\sum_{n\geq0}|b_n|r^n
\leq|c_G|r^q\prod_j(1+r\alpha_j). \tag{9.3}
\]
The right side has minimal type by the finite-prefix/small-tail estimate. Equation (9.2) bounds M_f(r) by a polynomial plus
\(C|c_G|(Rr)^q\prod_j(1+Rr\alpha_j)\), proving the assertion.

This formulation permits arbitrary phases and cancellations in b_n. Equivalently, one may impose a corresponding radial absolute-coefficient majorant directly. A statement about “dominated complex coefficients” must specify moduli or a nonnegative majorant. A genus-zero zero product multiplied by a nonconstant exponential is not covered by merely calling its product genus zero.

# Part III. The Hilbert-space trace theorem

## 10. Trace-class preliminaries and nonseparability

Let H be any complex Hilbert space and T∈S₁(H). Its singular-value decomposition is
\[
T=\sum_j s_j\,u_j\otimes v_j^*,\qquad
s_j>0,\quad \sum_js_j=\|T\|_1<\infty, \tag{10.1}
\]
with finite or countable orthonormal singular systems and trace-norm convergence. The inner product is linear in its first variable, and \(x\otimes y^*\) means \(h\mapsto\langle h,y\rangle x\). The trace on S₁ is the continuous extension of finite-rank trace; no infinite-dimensional trace-eigenvalue identity is assumed.

The closed span H₀ of the u_j and v_j is separable, reduces T, and T vanishes on H₀⊥. Thus T=T₀⊕0. The trace norm, trace, nonzero eigenvalues with algebraic multiplicities, and exterior-power traces are unchanged. A wedge containing a vector of H₀⊥ is annihilated. A finite family of trace-class operators has a common separable reducing support obtained by combining their singular systems. These observations address nonseparability before any compact spectral argument is used.

Exterior singular vectors give
\[
\|\wedge^nT\|_1
=e_n(s_1,s_2,\ldots)
=\sum_{j_1<\cdots<j_n}s_{j_1}\cdots s_{j_n}
\leq\frac{\|T\|_1^n}{n!}. \tag{10.2}
\]
Hence \(a_n(T)=\operatorname{Tr}(\wedge^nT)\) is well-defined, with
\(|a_n(T)|\leq e_n(s)\). Set a₀(T)=1.

## 11. Multilinear coefficient estimates and continuity

For rank-one \(T_i=x_i\otimes y_i^*\), the symmetric polarization of a_n is
\[
a_n(T_1,\ldots,T_n)
=\frac1{n!}\det(\langle x_j,y_i\rangle)_{i,j=1}^n. \tag{11.1}
\]
Indeed the coefficient of t₁⋯t_n in \(\operatorname{Tr}(\wedge^n\sum t_iT_i)\) is that determinant, while symmetric n-linear diagonal expansion gives n! times the polarized value.

The determinant is the inner product of the two exterior products. Cauchy–Schwarz and the Gram/Hadamard inequality bound its modulus by \(\prod_i\|x_i\|\|y_i\|\). Expanding general trace-class T_i in nuclear rank-one decompositions therefore gives an absolutely convergent sum and
\[
|a_n(T_1,\ldots,T_n)|
\leq\frac1{n!}\prod_i\|T_i\|_1. \tag{11.2}
\]
Independence of decomposition follows from unique finite-rank polarization and continuous extension by finite-rank density. On the diagonal this extension equals Tr(∧^nT), as verified on singular-value partial sums using (10.2).

If more than rank R slots equal a finite-rank R, the value vanishes: more than rank R exterior image vectors lie in Ran R. The rank-one expansion makes this immediate term by term. Thus the supplied mixed-rank condition is valid for these coefficients.

Telescoping the multilinear expansion yields, with \(M=\max(\|T\|_1,\|S\|_1)\),
\[
|a_n(T)-a_n(S)|
\leq\frac{\|T-S\|_1M^{n-1}}{(n-1)!},\qquad n\geq1. \tag{11.3}
\]
Consequently
\[
F_T(z)=\sum_{n\geq0}a_n(T)z^n
\]
is entire and satisfies
\[
|F_T(z)-F_S(z)|
\leq |z|\|T-S\|_1 e^{|z|M}. \tag{11.4}
\]
Thus trace-norm approximation gives locally uniform convergence in z. Also F_T(0)=1 and \(F_T'(0)=\operatorname{Tr}T\).

## 12. Complex determinant multiplicativity and zero multiplicities

Put d(T)=F_T(1). For finite-rank R, choose a finite-dimensional E containing Ran R. The range of ∧^nR lies in ∧^nE, so its trace equals its trace on that subspace. The finite-dimensional exterior-coefficient identity gives
\[
d(R)=\det_E(I_E+R|_E).
\]
For finite-rank R,S choose E containing both ranges. It is invariant under both, and the finite-dimensional product identity gives
\(d(R+S+RS)=d(R)d(S)\).

For general T,U, approximate them by finite-rank R,S in trace norm. The ideal inequality and \(\|V\|\leq\|V\|_1\) show R+S+RS→T+U+TU in trace norm. Equation (11.4) proves
\[
d(T+U+TU)=d(T)d(U). \tag{12.1}
\]
If I+T is invertible, its inverse is I+U with U=−(I+T)⁻¹T∈S₁. Hence d(T)d(U)=1 and d(T)≠0.

For a nonzero eigenvalue λ of T, let P be its finite-rank Riesz projection and Q=I−P. P need not be orthogonal. It commutes with T, TP and TQ are trace class, and (TP)(TQ)=0. Equation (12.1) gives
\[
F_T(z)=F_{TP}(z)F_{TQ}(z). \tag{12.2}
\]
On E=Ran P, the finite-dimensional operator T has only eigenvalue λ, with algebraic multiplicity m=dim E. Thus
\[
F_{TP}(z)=(1+z\lambda)^m.
\]
The Riesz decomposition implies \(I-TQ/\lambda\) is invertible, so \(F_{TQ}(-1/\lambda)\ne0\). Thus −1/λ is a zero of F_T of exactly algebraic multiplicity m.

Conversely, if z≠0 and −1/z is not in σ(T), then I+zT is invertible and F_T(z)≠0. All nonzero spectral values of a compact operator are the eigenvalues treated above. Since F_T(0)=1, these are precisely all zeros. The zero correspondence, including multiplicities, is therefore proved without using the trace-eigenvalue formula.

## 13. Absolute summability of eigenvalues

Take any finite collection of nonzero eigenvalues with algebraic multiplicity. Let E be the sum of the corresponding finite-dimensional generalized eigenspaces. It is invariant. With P_E the orthogonal projection,
\[
T|_E=(P_ETP_E)|_E,\qquad \|T|_E\|_1\leq\|T\|_1.
\]
Use unitary Schur triangularization on E. Its diagonal entries are the selected λ₁,…,λ_N. A diagonal unitary V can turn them into their absolute values, giving
\[
\sum_{j=1}^N|\lambda_j|
=\operatorname{Tr}_E(VT|_E)
=|\operatorname{Tr}_E(VT|_E)|
\leq\|T|_E\|_1\leq\|T\|_1.
\]
Taking increasing finite collections proves
\[
\boxed{\sum_j|\lambda_j(T)|\leq\|T\|_1.} \tag{13.1}
\]
This uses only finite-dimensional trace identities on invariant spaces, not a global eigenvector basis or the infinite-dimensional trace formula.

## 14. Minimal type and the trace identity

The exterior singular-value estimate gives
\[
|F_T(z)|\leq\sum_{n\geq0}e_n(s)|z|^n
=\prod_j(1+|z|s_j). \tag{14.1}
\]
Since Σs_j<∞, the finite-prefix/small-tail argument proves minimal exponential type. By §12 its zeros are −1/λ_j, with algebraic multiplicity, and (13.1) gives absolute reciprocal summability. Apply §8:
\[
\boxed{F_T(z)=\prod_j(1+z\lambda_j(T)).} \tag{14.2}
\]
The product converges absolutely and locally uniformly. Differentiate its finite partial products and use local uniform convergence, or compare the absolutely convergent first coefficient:
\[
\boxed{\operatorname{Tr}T=F_T'(0)=\sum_j\lambda_j(T).} \tag{14.3}
\]
The sum is absolutely convergent. If there are no nonzero eigenvalues, F_T=1 and Tr T=0. This includes quasinilpotent trace-class operators without assuming normality or diagonalizability.

The reduction in §10 transfers every conclusion to the original possibly nonseparable H. This is the known trace-class trace-eigenvalue theorem, reconstructed here as a mathematical check, not offered as a novelty.

# Part IV. Separate conditional reconstruction

## 15. Precisely the assumed foundations

For this section alone assume the packet's foundations:

1. symmetric n-linear forms a_n(T₁,…,T_n) bounded by \((1/n!)\prod_i\|T_i\|_1\);
2. the given diagonal coefficients, a₀=1, and a₁(T)=Tr T;
3. mixed-rank vanishing when more than rank R slots equal a finite-rank R;
4. the Fredholm zero correspondence with algebraic multiplicities;
5. the usual compact Riesz spectral decompositions.

This section does not use the already proved product or trace identity, nor does it assume the singular-value coefficient majorant (14.1). It derives the conclusion directly from these foundations and the listed elementary analytic and trace-class facts.

## 16. Minimal type from finite-rank approximation

The diagonal bound proves F_T entire and F_T(0)=1. Given ε>0, finite-rank density gives
\[
T=R+E,\qquad r=\operatorname{rank}R<\infty,\qquad
\|E\|_1<\varepsilon/2.
\]
Multilinearity, symmetry, and mixed-rank vanishing give
\[
a_n(T)=\sum_{k=0}^{\min(n,r)}\binom nk
a_n(\underbrace{R,\ldots,R}_{k},
    \underbrace{E,\ldots,E}_{n-k}),
\]
hence
\[
|a_n(T)|
\leq\sum_{k=0}^{\min(n,r)}
\frac{\|R\|_1^k\|E\|_1^{n-k}}{k!(n-k)!}. \tag{16.1}
\]
Summing nonnegative terms and reindexing, for s≥0,
\[
\sum_{n\geq0}|a_n(T)|s^n
\leq\left(\sum_{k=0}^r\frac{(s\|R\|_1)^k}{k!}\right)
e^{s\|E\|_1}. \tag{16.2}
\]
The first factor is one fixed polynomial after ε and R are chosen. A constant times e^(εs/2) bounds it; the second factor is at most e^(εs/2). Thus \(|F_T(z)|\leq C_\varepsilon e^{\varepsilon|z|}\). Since ε was arbitrary, F_T has minimal type.

The fixed exponential estimate exp(||T||₁|z|) alone would not suffice. This calculation uses mixed-rank vanishing and the small remainder, with the factorial and binomial coefficients combined exactly; no polarization constant has been suppressed.

## 17. Completing the conditional deduction and auditing dependencies

The invariant-subspace argument in §13 uses only compact Riesz decompositions, trace-norm contraction under orthogonal compression, finite-dimensional Schur triangularization, and \(|\operatorname{Tr}X|\leq\|X\|_1\). It proves \(\sum|\lambda_j|\leq\|T\|_1\) without the infinite-dimensional trace formula.

The assumed zero correspondence then identifies all zeros of F_T as −1/λ_j with their algebraic multiplicities. The minimal-type result of §16 and the analytic theorem of §8 yield
\[
F_T(z)=\prod_j(1+z\lambda_j).
\]
Absolute local convergence permits differentiation at zero. The assumed a₁(T)=Tr T gives Tr T=Σλ_j. Nonseparability is handled by the countable singular-value reducing support of §10, independently of the trace-eigenvalue conclusion.

The additional standard facts in this conditional implication are exactly:

- finite-rank density of trace class and its ideal/compression inequality;
- the countable singular-value expansion and resulting separable reducing support;
- finite-dimensional Schur triangularization and the finite-dimensional trace bound;
- reindexing convergent nonnegative series and absorbing a fixed polynomial into e^(δr);
- normal convergence of canonical products, Jensen's formula, an entire logarithm of a zero-free entire function, harmonic Fourier coefficient identities, and differentiation under local uniform convergence.

The Riesz decomposition and Fredholm zero multiplicities are stipulated foundations in this section. The earlier direct proof verified them for exterior-power determinants, but this conditional deduction does not use the earlier final trace formula. The conclusion establishes mathematical sufficiency of these foundations, not evidence that the whole deduction appeared in any earlier publication.

## 18. Final scope and preservation declaration

The spectral-log theorem has been established on all of 1+J by the invertible path argument followed by upper semicontinuity, monotonicity, and spectral flooring. No polar partial-isometry extension is needed. Normalized auxiliary limits cover −∞ and infinite τ(1). The finite-trace statement follows because its domain is all M.

The analytic theorem includes the finite-order origin zero and exact leading coefficient. Complex coefficient domination has a precise absolute-value formulation. The Hilbert theorem includes nonnormal and nonseparable cases, and the separate conditional argument isolates exactly what the determinant foundations imply.

All negative boundary conclusions have explicit witnesses. The only extension-scope qualification is explicit preservation of spectral-log scalar values on the larger domain; no unsupported stronger assertion is made for an extension that prescribes those values differently.

**End of the completed original reconstruction.** Before any Paper XIV external source is opened, this file must be hashed, marked read-only, and its exact path, hash, and UTC sealing time reported to the parent. Later checking, calculations, source exposure, and any corrections belong in a distinct audit and must not overwrite this original.

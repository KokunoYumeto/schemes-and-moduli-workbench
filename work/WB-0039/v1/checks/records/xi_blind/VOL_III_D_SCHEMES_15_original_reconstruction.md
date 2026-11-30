# Paper XV — xi-function core: original statement-only reconstruction

**Model:** GPT-6 Astra (OpenAI). **Mode:** ChatGPT Pro. **Effort:** not exposed by the runtime.  
**Date:** 30 November 2026 UTC.

## 0. Input, prior knowledge, and scope

The statement-only packet was read at **00:25:14 UTC**, after the reported Paper XIV publication gate at 00:20:31 UTC. Its checked SHA-256 is a0276cb11697e12e93d664b44c7f361152872d9ee21bebaf1b7b750a2ec06898.

This is independent reconstruction from that packet, not global mathematical blindness. The completed Paper XIV operator theory and minimal-type/genus-zero lemma are retained as prior knowledge. Paper XIV's original was sealed before its later external audit; that later audit exposed twenty search snippets and opened Fack–Kosaki's semifinite-operator paper, an Elkies course page, and Garrett's Jensen note. Those earlier exposures are separately preserved in the Paper XIV records. Earlier unrelated scheme-theoretic exposure is logged with Paper XIII.

Before this original is sealed, no Paper XV external lookup, TRACE_DET source, cache, manuscript, source-aware review, or other worker's proof has been opened. Only the current packet and prior mathematical background are used. No RH, recent purported RH proof, prime number theorem, or simple-zero hypothesis is assumed.

The scope is exactly the packet's xi-function statements A–E. This record does not claim to inspect or cover all fifty-eight source bodies of the larger project.

All five statements reconstruct successfully. The main logical boundaries are that the zero-based positive realization is equivalent to RH; equality of determinants and power traces does not force positivity of an arbitrary realization; positive trace-norm approximation needs a separate identification of its limiting determinant; and the stated prime-weighted family fails that identification by zero counting.

## 1. Inputs and standard facts used

The zeta inputs are precisely those allowed in the packet: the displayed definition of ξ, its entire order one, functional and conjugation symmetries, ξ(0)=ξ(1)=1/2, ξ(1/2)≠0, the location and nonreality of all its zeros, and
\[
N(T)=\frac{T}{2\pi}\log\frac{T}{2\pi}-\frac{T}{2\pi}+O(\log T)
\]
for zeros with 0<Im ρ≤T, counted with multiplicity. The absolutely convergent logarithmic-derivative series for ζ in Re s>1 is used only where explicitly indicated in §9.

Additional standard facts, with their roles, are:

- A nonzero entire function has isolated zeros of finite multiplicity and finitely many zeros in each compact set. Entire order one implies, for every δ>0, a bound \(\log M(r)=O_\delta(r^{1+\delta})\).
- The Fourier sine functions \(\sqrt2\sin(\pi jx)\), j≥1, form an orthonormal basis of L²(0,1).
- Trace-class Fredholm determinants are invariant under unitary equivalence, obey the product law, have reciprocal eigenvalue zeros with algebraic multiplicities, and obey the quantitative trace-norm continuity bound proved in Paper XIV. Nonzero eigenvalues of a trace-class operator are absolutely summable. The trace formula applies also to its trace-class powers. These statements hold on arbitrary Hilbert spaces by the separable reducing-support argument.
- Polynomial spectral mapping for compact operators preserves algebraic multiplicities by summing the finite-dimensional Riesz blocks over the nonzero preimages. This is the only extra spectral observation used for powers.
- An entire normalized function of minimal exponential type whose nonzero zero reciprocals are absolutely summable equals its genus-zero product. The direct Jensen/entire-logarithm proof reconstructed in Paper XIV is sufficient; no stronger factorization theorem is assumed.
- Locally uniform holomorphic convergence permits differentiation, and the identity \(q^n+q^{-n}=2T_n((q+q^{-1})/2)\) follows from the Chebyshev recurrence.

The proofs below specify the necessary multiplicity and convergence arguments rather than appeal to RH-dependent zero formulas.

## 2. The zero coordinate and its summability

Write a zero of ξ as \(\rho=\beta+i\tau\). The corresponding zero of
\(\Xi(t)=\xi(1/2+it)\) is
\[
\gamma=-i(\rho-1/2)=\tau+i(1/2-\beta).
\]
Thus
\[
|\operatorname{Im}\gamma|<1/2,\qquad
\operatorname{Re}\gamma=\tau\ne0. \tag{2.1}
\]
The functional equation makes Xi even. Conjugation of ξ, combined with the functional equation, makes Xi real-type:
\(\overline{\Xi(\bar t)}=\Xi(t)\). All these maps preserve zero multiplicity.

The pairs {γ,−γ} correspond exactly to the pairs {ρ,1−ρ}. One may choose the representative with Re γ>0, equivalently Im ρ>0. With multiplicities, the number of such representatives with Re γ≤T is exactly N(T). This supplies a countably infinite multiset, which may be enumerated by positive integers. The choice of sign in each pair does not affect γ⁻².

There are finitely many zeros in the part of the strip with bounded |τ|, including near its boundary, because ξ is entire on a neighborhood of the corresponding compact rectangle. None of the γ is zero. For large k,
\[
\sum_{2^k<\operatorname{Re}\gamma_j\leq2^{k+1}}|\gamma_j|^{-2}
\leq 2^{-2k}N(2^{k+1})
=O((k+1)2^{-k}).
\]
Adding the finitely many small zeros proves
\[
\sum_j|\gamma_j|^{-2}<\infty. \tag{2.2}
\]

If \(w_j=\gamma_j^2\), the map t↦t² is locally biholomorphic at γ_j≠0. A zero of Xi of multiplicity m at each of ±γ_j therefore gives a zero of \(G(w)=\Xi(\sqrt w)/\Xi(0)\) of multiplicity m at w_j, not 2m. Two different square roots give the same w only when they are a ± pair. Repeated zeros are accordingly represented by repeated indices j.

## 3. Statement A: trace-class realization and continuous kernel

### 3.1 The genus-zero determinant identity

Evenness gives an entire power series
\[
G(w)=\frac{\Xi(\sqrt w)}{\Xi(0)},\qquad G(0)=1,
\]
independent of the square-root choice. To verify the needed growth, order one of ξ gives, for any fixed 0<δ<1,
\[
\log M_G(R)\leq C_\delta(1+R^{(1+\delta)/2}).
\]
The exponent is less than one. Hence G has minimal exponential type: for each ε>0, \(|G(w)|\leq C_\varepsilon e^{\varepsilon|w|}\).

Its zeros are precisely the w_j with the multiplicities established in §2, and \(\sum|w_j|^{-1}<\infty\). The Paper XIV analytic lemma therefore gives
\[
G(w)=\prod_j(1-w/\gamma_j^2). \tag{3.1}
\]
This uses no Hadamard factorization beyond the explicitly retained minimal-type lemma.

On \(\ell^2(\mathbb N)\), set \(Be_j=b_je_j\), \(b_j=\gamma_j^{-2}\). Equation (2.2) proves B is normal and trace class, with
\[
\|B\|_1=\sum_j|b_j|.
\]
The ordinary diagonal Fredholm product converges absolutely and locally uniformly, so
\[
\boxed{\det(I-wB)=G(w).} \tag{3.2}
\]

### 3.2 Enumeration and the sine kernel

Let \(\phi_j(x)=\sqrt2\sin(\pi jx)\), and let U send e_j to φ_j. It is a unitary map onto L²(0,1). Define
\[
K(x,y)=\sum_j b_j\phi_j(x)\overline{\phi_j(y)}
      =2\sum_j\gamma_j^{-2}\sin(\pi jx)\sin(\pi jy). \tag{3.3}
\]
Each term has absolute value at most 2|b_j|. Thus the series converges absolutely and uniformly on [0,1]² and defines a continuous kernel, including at the boundary.

For f∈L²(0,1), also f∈L¹(0,1). The bound
\[
\sum_j |b_j||\phi_j(x)|\int_0^1|\phi_j(y)f(y)|\,dy
\leq 2\|f\|_1\sum_j|b_j|
\]
justifies interchanging summation and integration. Hence
\[
\int_0^1K(x,y)f(y)\,dy
=\sum_j b_j\langle f,\phi_j\rangle\phi_j(x)
=(UBU^{-1}f)(x).
\]
The resulting series also converges uniformly in x, by the coefficient bound
\(|\langle f,\phi_j\rangle|\leq\|f\|_2\). This verifies integral action, not merely a formal kernel expression.

Changing the enumeration changes this displayed kernel in general, but only by a unitary permutation of the diagonal model. All determinants, spectra with multiplicities, and trace norms remain the same. Sign choices within ± pairs do not change b_j. Repeated zeros occupy separate orthogonal basis vectors.

### 3.3 Positivity is exactly RH

A diagonal normal operator B is positive exactly when every b_j is real and nonnegative. None is zero. The condition \(\gamma_j^{-2}>0\) forces γ_j to be real: a complex number with positive real square is real, whereas a nonzero purely imaginary number has negative square. Thus
\[
B\geq0
\quad\Longleftrightarrow\quad
\gamma_j\in\mathbb R\ \text{for every }j
\quad\Longleftrightarrow\quad
\operatorname{Re}\rho=1/2\ \text{for every zero }\rho.
\]
Therefore
\[
\boxed{B\geq0\ \Longleftrightarrow\ \mathrm{RH}.} \tag{3.4}
\]
This is a positivity boundary for a construction already based on the zeros, not a proof of the positivity premise.

Under RH, for every n≥1,
\[
\operatorname{Tr}(B^n)=\sum_j\gamma_j^{-2n}>0. \tag{3.5}
\]
Absolute convergence follows from (2.2) and boundedness of B; strictness follows from the nonempty, indeed infinite, multiset and positive terms.

### 3.4 Equal determinants and traces do not imply positivity

If trace-class T has the same ordinary determinant, its nonzero eigenvalues with algebraic multiplicity are exactly the b_j, by the determinant zero correspondence. For T^n, polynomial spectral mapping on compact Riesz blocks gives the multiset of nonzero eigenvalues b_j^n, with multiplicities added when values coincide. The Paper XIV trace theorem, applied to T^n, therefore gives
\[
\operatorname{Tr}(T^n)=\sum_jb_j^n=\operatorname{Tr}(B^n)
\quad(n\geq1). \tag{3.6}
\]
All sums are absolutely convergent. Extra spectral information at zero is not detected by the determinant.

For an explicit counterexample, define T on a basis \(f_1,f_2,f_3,\ldots\) by
\[
Tf_1=0,\qquad Tf_2=f_1,\qquad
Tf_{j+2}=b_jf_{j+2}\quad(j\geq1). \tag{3.7}
\]
This is \(N\oplus B\), with \(N=\begin{pmatrix}0&1\\0&0\end{pmatrix}\). It is trace class, is not self-adjoint and hence not positive, and
\[
\det(I-wT)=\det(I-wN)\det(I-wB)=G(w),
\]
since det(I−wN)=1. Every power of N has trace zero. This example retains every repeated nonzero eigenvalue with its multiplicity and works whether the zeros are simple or repeated. It remains a counterexample under RH.

## 4. Statement B: obstruction in the affine t-variable

Suppose
\[
\Xi(t)=c\det(I+(t-a)T)
\]
with T trace class and c≠0. Evaluating at t=a gives Xi(a)=c≠0. The zero correspondence for an ordinary trace-class determinant then implies
\[
\sum_{\Xi(\gamma)=0}\frac1{|\gamma-a|}
=\sum_{\lambda_j(T)\ne0}|\lambda_j(T)|
\leq\|T\|_1<\infty, \tag{4.1}
\]
where both sums use exact algebraic/zero multiplicities.

But take only the selected zeros with 0<Re γ≤R. From (2.1),
\[
|\gamma-a|\leq R+|a|+1/2.
\]
There are N(R) of them, with multiplicity. Thus their reciprocal mass is at least
\[
\frac{N(R)}{R+|a|+1/2}
\sim\frac1{2\pi}\log R\longrightarrow\infty. \tag{4.2}
\]
If a were itself a zero there would already be the contradiction Xi(a)=c. Otherwise every denominator used is nonzero. Equations (4.1)–(4.2) prove the impossibility for every finite complex shift a and every nonzero multiplier c.

The obstruction concerns the ordinary trace-class determinant. No conclusion about regularized determinants, which permit different convergence genera, is being substituted for it.

## 5. Statement C: completion and resolvent

### 5.1 Defining C and fixing the normalization

The spectrum of compact diagonal B consists of 0 and the b_j. The value −4 cannot be a b_j: it would give γ_j=±i/2, hence a ξ-zero at s=0 or s=1, contrary to ξ(0)=ξ(1)=1/2. As b_j→0, the diagonal entries \(1+b_j/4\) are bounded away from zero. Thus
\[
C=B(I+B/4)^{-1}
\]
is well defined, normal and trace class, with eigenvalues
\[
c_j=\frac1{\gamma_j^2+1/4}
=\frac1{\rho_j(1-\rho_j)}. \tag{5.1}
\]

Put u=s(1−s). Since
\[
\left(-i(s-1/2)\right)^2=u-1/4,
\]
we have \(G(u-1/4)=\xi(s)/\xi(1/2)\), and
\[
G(-1/4)=\frac{\xi(0)}{\xi(1/2)}
       =\frac1{2\xi(1/2)}\ne0.
\]
The operator identity
\[
I-uC=(I-(u-1/4)B)(I+B/4)^{-1}
\]
and the ordinary Fredholm product law yield
\[
\boxed{\det(I-s(1-s)C)
=\frac{G(s(1-s)-1/4)}{G(-1/4)}
=2\xi(s).} \tag{5.2}
\]
At s=0 the left side is 1; this fixes the factor two exactly. The identity also gives 1 at s=1.

### 5.2 Logarithmic derivative and resolvent

For u avoiding the reciprocal c_j,
\[
\frac d{du}\log\det(I-uC)
=-\sum_j\frac{c_j}{1-uc_j}
=-\operatorname{Tr}[C(I-uC)^{-1}]. \tag{5.3}
\]
The derivative series is locally uniformly absolutely convergent: only finitely many c_j are large, while the tail denominators are uniformly bounded away from zero on each compact u-set. The resolvent is bounded and its product with C is trace class.

Away from zeros of ξ, (5.2) ensures the required inverse exists. Since u'(s)=1−2s, differentiation gives
\[
\boxed{\frac{\xi'(s)}{\xi(s)}
=(2s-1)\operatorname{Tr}[C(I-s(1-s)C)^{-1}].} \tag{5.4}
\]
The sign comes from the two minus signs. At s=1/2 the expression is still valid; no division by 2s−1 is required. In fact
\(C(I-C/4)^{-1}=B\), so the trace factor is finite there and the left side is zero by the functional equation.

## 6. Li coefficients: exact paired calculation

### 6.1 Local logarithms and absolute paired summation

Since ξ(1)=1/2, a holomorphic logarithm exists near 1. Its branch changes by a constant. The nth derivative of that constant times s^(n−1) is zero, so the defined λ_n is branch independent.

Choose the local branch \(\log(2\xi(s))\) vanishing at s=1. Near that point,
\[
\log(2\xi(s))
=\sum_j\log(1-s(1-s)c_j), \tag{6.1}
\]
with the summand branches vanishing there. The series converges locally uniformly absolutely because \(\sum|c_j|<\infty\) and u(s) is small. Holomorphic differentiation of every fixed order is legitimate by Cauchy estimates. The constant log 2 does not affect the Li derivative.

### 6.2 The contribution of one functional pair

For c=1/[ρ(1−ρ)],
\[
1-s(1-s)c=(1-s/\rho)(1-s/(1-\rho)). \tag{6.2}
\]
Define
\[
\mathcal L_n h=
\left.\frac1{(n-1)!}\frac{d^n}{ds^n}
[s^{n-1}h(s)]\right|_{s=1}.
\]
This operator annihilates constants. For \(h(s)=\log(1-s/\rho)\), Leibniz's rule and
\(h^{(k)}(1)=-(k-1)!/(\rho-1)^k\) give
\[
\mathcal L_n h
=-\sum_{k=1}^n\binom nk(\rho-1)^{-k}
=1-\left(\frac{\rho}{\rho-1}\right)^n. \tag{6.3}
\]
Put \(q=(\rho-1)/\rho\). The complementary zero 1−ρ supplies the reciprocal ratio, so the pair contribution is
\[
2-q^n-q^{-n}.
\]
Moreover
\[
q+q^{-1}=2-\frac1{\rho(1-\rho)}=2-c.
\]
The Chebyshev recurrence therefore gives
\[
2-q^n-q^{-n}
=2-2T_n(1-c/2)=P_n(c). \tag{6.4}
\]
In particular P₁(x)=x, P₂(x)=4x−x² and P₃(x)=9x−6x²+x³. These fix the first constants and signs.

Combining (6.1)–(6.4),
\[
\boxed{\lambda_n=\sum_jP_n(c_j)=\operatorname{Tr}(P_n(C))
=\operatorname{Tr}[\,2I-2T_n(I-C/2)\,].} \tag{6.5}
\]
Since P_n(0)=0, this is one trace-class polynomial: \(P_n(C)=C Q_{n-1}(C)\). It is not a difference of two traces of identities. The paired sum is absolutely convergent because \(|P_n(c_j)|\leq M_n|c_j|\) on the bounded spectral set.

The count uses one pair {ρ,1−ρ} per index, repeated according to its zero multiplicity. No factor of two from counting both ±γ is added. Nor is the calculation an arbitrary rearrangement of an unpaired reciprocal-zero series; the pairing precedes summation.

### 6.3 Positivity under RH

Under RH, γ_j is nonzero real, and
\[
0<c_j=\frac1{\gamma_j^2+1/4}<4.
\]
For 0≤x≤4 write 1−x/2=cos θ. Then
\(P_n(x)=2-2\cos(n\theta)\geq0\). Functional calculus shows \(P_n(C)\geq0\).

Strict trace positivity also needs justification. The polynomial satisfies \(P_n'(0)=n^2>0\). Hence P_n(x)>0 for all sufficiently small positive x. There are infinitely many c_j>0 tending to zero, so infinitely many terms in its trace are positive. Therefore
\[
\boxed{\lambda_n>0\quad(n\geq1)\quad\text{under RH}.} \tag{6.6}
\]
“Positive operator” here means positive semidefinite; no claim that every spectral value of P_n(C) is strictly positive is required. Repeated zeros do not affect this argument.

## 7. Statement D: positive approximation and the missing identification

Let positive finite-rank A_N on one Hilbert space converge to T in trace norm. Then they also converge in operator norm, because the ordinary Hilbert trace norm dominates operator norm. Thus T*=T and
\[
\langle Tv,v\rangle=\lim_N\langle A_Nv,v\rangle\geq0.
\]
So T is positive and trace class.

For any trace-class S,T, the multilinear coefficient estimate from Paper XIV, telescoped in n slots, gives
\[
|a_n(S)-a_n(T)|
\leq\frac{\|S-T\|_1 M^{n-1}}{(n-1)!},
\quad M=\max(\|S\|_1,\|T\|_1).
\]
Summing the ordinary determinant series at −w gives
\[
|\det(I-wS)-\det(I-wT)|
\leq |w|\|S-T\|_1e^{|w|M}.
\]
Consequently, for |w|≤R,
\[
\boxed{|\det(I-wA_N)-\det(I-wT)|
\leq R\|A_N-T\|_1
 \exp(R\max(\|A_N\|_1,\|T\|_1)).} \tag{7.1}
\]
The trace norms remain bounded, so convergence is locally uniform.

These conclusions identify the limit as det(I−wT), not as G. One must separately prove, for example,
\[
\lim_N\det(I-wA_N)=G(w)
\quad\text{locally uniformly in }w, \tag{7.2}
\]
or another exact identity that entails the same equality. It is not supplied by positivity or trace-norm convergence.

If both the approximation hypotheses and (7.2) are established, T is positive and det(I−wT)=G. Every zero of this positive operator's determinant is a positive real reciprocal eigenvalue. Therefore each γ_j² is positive real and RH follows by the same argument as §3.3. This is a valid sufficient criterion, with the identification premise exposed. The nonpositive example in §3.4 shows why equal traces or an arbitrary realization cannot substitute for that premise and positivity.

## 8. Radial zero count for G without RH

Let Z_G(R) count zeros of G in |w|≤R with multiplicity. Because
\[
|\gamma_j^2|=|\gamma_j|^2
=\tau_j^2+(1/2-\beta_j)^2,
\]
for R>1/4,
\[
N(\sqrt{R-1/4})\leq Z_G(R)\leq N(\sqrt R). \tag{8.1}
\]
The displacement of the two height parameters is O(R⁻¹/²). Applying the stated zero count to both endpoints gives
\[
Z_G(R)
=\frac{\sqrt R}{2\pi}\log\frac{\sqrt R}{2\pi}
 -\frac{\sqrt R}{2\pi}+O(\log R)
\sim\frac1{4\pi}\sqrt R\log R. \tag{8.2}
\]
This count is valid without RH, since only the bounded width of the critical strip was used.

## 9. Statement E: the prime-weighted family

Let the P_n be pairwise orthogonal rank-one projections on a common Hilbert space. On their countable closed span define
\[
\alpha_n(s)=\Lambda(n)n^{-s},
\]
and let the operator vanish on the orthogonal complement. For σ=Re s>1,
\[
\sum_{n\geq2}|\alpha_n(s)|
=\sum_{n\geq2}\Lambda(n)n^{-\sigma}
\leq\sum_{n\geq2}(\log n)n^{-\sigma}<\infty. \tag{9.1}
\]
The last convergence is an elementary integral comparison. Thus
\[
A(s)=\sum_{n\geq2}\alpha_n(s)P_n
\]
converges in trace norm, is diagonal normal and trace class, and its finite partial sums satisfy exactly
\[
\boxed{\|A(s)-A_N(s)\|_1
=\sum_{n>N}\Lambda(n)n^{-\sigma}.} \tag{9.2}
\]
The trace is the absolutely convergent diagonal sum. Using precisely the granted logarithmic-derivative series in Re s>1,
\[
\boxed{\operatorname{Tr}A(s)
=\sum_{n\geq2}\Lambda(n)n^{-s}
=-\zeta'(s)/\zeta(s).} \tag{9.3}
\]
No prime number theorem is used.

The diagonal Fredholm product gives, locally uniformly in w,
\[
\boxed{D_s(w)=\det(I-wA(s))
=\prod_{n\geq2}(1-w\Lambda(n)n^{-s}).} \tag{9.4}
\]
Factors with Λ(n)=0 equal 1. Coincident nonzero weights add their multiplicities. For real s>1 all weights are nonnegative, so every A_N(s) and A(s) is positive.

## 10. The prime zero-counting obstruction

At s=2 the nontrivial factors have zeros
\[
w_n=\frac{n^2}{\Lambda(n)}
\quad(\Lambda(n)>0).
\]
Their multiplicities count the corresponding indices n, even if some numerical values coincide. Absolute local convergence of the product makes its tail nonzero on each compact set after finitely many factors are removed, so there are no additional zeros.

Let Z_D(R) count these zeros in |w|≤R. If \(n^2/\Lambda(n)\leq R\), then
\[
n^2\leq R\Lambda(n)\leq R\log n.
\]
For R≥2 this forces n<R: otherwise \(n^2\geq Rn>R\log n\). Thus
\[
n\leq\sqrt{R\log R},\qquad
Z_D(R)\leq\#\{2\leq n\leq\sqrt{R\log R}\}
=O(\sqrt{R\log R}). \tag{10.1}
\]
Counting every integer rather than only prime powers makes this an upper bound that requires no prime distribution theorem.

For any fixed a≠0, the zeros of D₂(aw) in |w|≤R are counted by Z_D(|a|R), still O_a(√(R log R)). This is smaller by an unbounded factor than the asymptotic \(Z_G(R)\sim(1/(4\pi))\sqrt R\log R\).

Multiplication by a zero-free entire function changes no zero or multiplicity. Therefore there are no fixed a≠0 and zero-free entire E with
\[
G(w)=E(w)D_2(aw). \tag{10.2}
\]
The reverse orientation is equivalent by substitution and inversion of E. This proves the exact stated obstruction, independently of RH and the prime number theorem.

The positive finite-rank approximants A_N(2) satisfy §7 and converge to A(2), so their determinant limit is D₂. The zero-count obstruction proves that this particular family cannot supply the separate identification with G, even after the allowed rescaling and zero-free multiplier. The equality of a parameterized first trace with −ζ'/ζ does not override that obstruction.

No source-specific convolution realization has been asserted or used.

## 11. Final checks and preservation declaration

The quadratic variable retains one zero multiplicity from each ±γ pair and makes the reciprocal spectrum summable. A finite affine change in t cannot do so. The completed change of variable is \(w=s(1-s)-1/4\); normalization at s=0 fixes the factor 2. Differentiation supplies the sign 2s−1. The Li calculation pairs ρ with 1−ρ before summing and produces exactly P_n, with no extra factor of two.

The sine kernel converges uniformly and represents the stated trace-class operator. Positivity of the zero-based model is equivalent to RH; an added nilpotent block preserves all ordinary determinant data and all power traces while destroying positivity. Positive approximation is sufficient only with a separate determinant identification, which the stated prime family fails by its zero count.

All requested conclusions and boundaries have been reconstructed from the packet, the explicit zeta inputs, and declared prior/standard facts. No stronger factorization theorem, RH, simple-zero assumption, prime number theorem, or external source lookup has been used.

**End of original reconstruction.** Before any Paper XV external lookup or source-proof exposure, preserve this file with its exact SHA-256, UTC timestamp, and read-only mode, and notify the parent. Later audits, calculations, and exposure records must be separate and must not overwrite the sealed original.

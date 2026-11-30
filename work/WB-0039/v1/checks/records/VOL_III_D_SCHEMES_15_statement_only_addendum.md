# Paper XV: arithmetic kernel and finite-family statements

Statement-only extension prepared on 30 November 2026. No target proof is included. The exposure restrictions and model disclosure in the original packet continue to apply. Preserve any already completed A–E original unchanged. This addition may have its own original and later audit.

## F. The arithmetic cosine kernel, including multiplicities

Use the classical zeta inputs of the original packet. Let gamma_E be Euler's constant, Lambda the von Mangoldt function, and, for X>=1, define

    G_zeta(X)=sum_(n<=X) Lambda(n)(X/n−1)−X log X+(1+gamma_E)X,
    b(X)=log(2pi)−sum_(n>=1) X^(−2n)/(2n(2n+1)),
    k(t)=exp(−|t|/2)(G_zeta(exp(|t|))−b(exp(|t|))).

As an explicitly identified classical input, the corrected smoothed explicit formula is

    G_zeta(X)=b(X)+sum_rho N_rho X^rho/[rho(1−rho)]

for X>=1, with the sum over distinct nontrivial zeros and multiplicities N_rho. It converges absolutely locally uniformly. A standard Landau theorem on the real singularity at the finite abscissa of convergence of the Laplace transform of a nonnegative function may be used, but its statement and use must be explicit. Do not assume a result asserting the equivalences below. Do not assume RH.

The following are equivalent: RH; boundedness of k on the real line; and positive definiteness of k(v−u), meaning nonnegativity of every finite quadratic Gram sum. The function k is continuous, real and even, and

    k(0)=2+gamma_E−log(4pi)=2lambda_1.

Under these equivalent conditions its finite positive spectral measure is

    mu_K=sum_(gamma>0) m_gamma/(gamma^2+1/4)(delta_gamma+delta_(−gamma)),

with distinct positive ordinates gamma and their multiplicities m_gamma. For every real lambda the actual limit

    a_K(lambda)=lim_(T→infinity) (1/(2T)) integral_(-T)^T k(t)exp(−i lambda t) dt

exists and equals mu_K({lambda}). The positive measure is uniquely determined by k. Define

    Gamma_K={lambda>0:a_K(lambda)>0},
    m_K(lambda)=(lambda^2+1/4)a_K(lambda).

These numbers are positive integers. They recover the full zero multiplicities from the arithmetic function; this integrality is not a general consequence of positive definiteness. The equivalent arithmetic coefficient formula is

    a_K(lambda)=lim_(Y→infinity) (1/log Y) integral_1^Y
      (G_zeta(X)−b(X)) X^(−3/2) cos(lambda log X) dX.

The cyclic Hilbert space defined by the Gram matrix k(v−u) is L^2(mu_K), with translation multiplication by exp(ixt) and one dimension per distinct signed atom. Its generator is maximal multiplication by x. On the positive-frequency subspace its inverse square has determinant product_(lambda in Gamma_K)(1−w/lambda^2), which equals G precisely when all zeros are simple; its full signed determinant is the square of that reduced product.

On the separately defined Hilbert space direct-sum_(lambda in Gamma_K) C^(m_K(lambda)), let A_K=lambda I, B_K=lambda^(−2)I, C_K=(lambda^2+1/4)^(−1)I on each summand, with the maximal diagonal domain for A_K. Then B_K and C_K are positive trace class,

    Tr C_K=k(0)/2=lambda_1,
    k(t)=2Tr[C_K cos(t A_K)],
    B_K=C_K(I−C_K/4)^(−1),
    det(I−wB_K)=G(w),
    det(I−s(1−s)C_K)=2xi(s).

The inverse is bounded. The full-multiplicity realization is unique up to unitary changes inside the fibers; it is not the cyclic construction itself. Also k does not tend to zero at infinity, without assuming RH.

For the exact Weil form, set q_t(x)=exp(−t/2)1_(0,exp(t)](x), Mellin Mq_t(s)=exp((s−1/2)t)/s, and define on their finite complex span

    W(f,h)=sum_rho N_rho conjugate(Mf(1−conjugate(rho))) Mh(rho).

This converges absolutely and W(q_u,q_v)=k(v−u). For X=exp(t)>=1 and a=X^(eta−1/2),

    W(q_0±a q_(−t),q_0±a q_(−t))
     =2lambda_1(1+X^(2eta−1))±2X^(eta−1)(G_zeta(X)−b(X)).

Check the endpoint, conjugation, both factors of two, and all signs. This defines a particular Weil form and does not identify any historically undefined form.

Finally establish the sufficient one-sided criterion: for 0<theta<1, either eventual inequality G_zeta(X)>=−K X^theta or G_zeta(X)<=K X^theta, for some finite K, excludes every zero with Re(rho)>theta. All analytic continuation and pole-cancellation requirements in its proof must be stated.

## G. Rationally weighted completed families and central ramification

Let F_0=2xi. Let I be a finite set; for each i take nonzero entire functions F_i,F_i^vee of order at most one with nonvanishing values at 0 and 1, whose zeros are in 0<Re(s)<1. Assume

    F_i(s)=epsilon_i F_i^vee(1−s),
    F_i^vee(s)=epsilon_i^vee F_i(1−s),
    epsilon_i epsilon_i^vee=1.

Let alpha_i be positive rational numbers. Choose any positive integer M such that b_i=M alpha_i/2 is integral. Define the entire normalized product and meromorphic logarithmic derivative

    P_M(s)=F_0(s)^M product_i
      [F_i(s)F_i^vee(s)/(F_i(0)F_i^vee(0))]^(b_i),
    L(s)=F_0'(s)/F_0(s)+sum_i alpha_i/2
      [F_i'(s)/F_i(s)+(F_i^vee)'(s)/F_i^vee(s)].

For every zero rho in the union write

    S_rho=ord_rho(F_0)+sum_i alpha_i/2
      [ord_rho(F_i)+ord_rho(F_i^vee)].

There exists a diagonal normal trace-class C_M with

    det(I−s(1−s)C_M)=P_M(s),
    L(s)=(2s−1)/M Tr[C_M(I−s(1−s)C_M)^(−1)].

Its eigenvalue [rho(1−rho)]^(−1) has multiplicity M S_rho for each unordered noncentral reflection pair. The eigenvalue 4 at the central point has multiplicity M S_(1/2)/2. These are nonnegative integers. Check the central pole without dividing away 2s−1. The condition 0<=C_M<=4I is equivalent to all zeros in the family lying on the critical line. Positivity alone need not exclude a hypothetical real off-center zero.

There is an ordinary determinant D(v)=det(I−vT), T trace class, satisfying L(s)=d/ds log D(s(1−s)) if and only if every noncentral S_rho is a nonnegative integer and S_(1/2)/2 is a nonnegative integer. Give the diagonal realization if it exists. The least positive multiplier needed at the divisor level is the least common multiple of the denominators of these numbers; it is finite. When alpha_i is 1 or 1/d, M=2d is sufficient. If the index set is inverse-closed and its weights are inversion-invariant, identify the resulting simplification of S_rho.

When M>1 and C_M is positive and nonzero, the factor 1/M in its resolvent trace cannot be absorbed by replacing C_M by C_M/M. Check the power-series coefficients.

No character-theoretic statement or recent theorem is granted beyond these explicit analytic hypotheses. A subsequent source audit will decide which exact primitive Dirichlet family satisfies them.

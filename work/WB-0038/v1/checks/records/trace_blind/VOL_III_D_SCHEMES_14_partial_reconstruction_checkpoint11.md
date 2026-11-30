# Paper XIV — incomplete original reconstruction checkpoint

GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed; 29 November 2026. Sole Paper XIV mathematical input is the statement-only packet, read at 23:36:34 UTC. No Paper XIV target proof, research proof, audit, research_cache, or external source has been opened. Prior Paper XIII work consulted unrelated Stacks Project standard facts only, as logged in its separate records. This is a coherent working checkpoint, not a sealed completed original and not the later audit.

## Promising proof architecture for the spectral-log determinant

Write J=M∩L1(tau). For A=1+K, A*A−1=K*+K+K*K is in J; |A|−1=(A*A−1)(|A|+1)^(-1) is in J. Thus log-positive |A| is integrable, while the negative part may have infinite trace. The determinant is well-defined and finite nonnegative.

For positive C with C−1 in J, use normalized regularization C_delta=(C+delta)/(1+delta). Its logarithm is in J. Scalar spectral calculus shows ell(C_delta)→ell(C), including −infinity: above 1 the positive terms are dominated by C−1, and below 1 the negative terms increase monotonically in absolute value. Normalization is essential when tau(1)=infinity.

A direct route to upper semicontinuity is to express ell(C) as the infimum, over a floor parameter eta in (0,1), of tau(log(C∨eta)). The function log(C∨eta) is an integrable trace perturbation of 1. One must prove trace-norm continuity of its trace, or alternatively use the normalized log resolvent formula to show ell_delta is continuous and ell is its decreasing negative part plus a controlled positive part. Trace-norm convergence in a diffuse semifinite algebra does NOT imply operator-norm boundedness, so the argument must not silently assume that.

Invertible multiplicativity can be proved by the trace logarithmic derivative. For an invertible piecewise differentiable path A(t) in 1+J, differentiation of the resolvent formula gives d log Delta(A(t))/dt=Re tau(A(t)^(-1)A'(t)). Every invertible 1+J element can be joined to 1: its polar unitary differs from 1 by J, its bounded principal argument lies in J, and log|A| lies in J. Cyclicity of the trace gives multiplicativity along the path, hence for invertibles.

Adjoint invariance need not assume unitary extension of the polar partial isometry. Put H=A*A and H'=AA*. For t>0, the difference of their resolvents is trace-class and has trace zero. Indeed A*A(H+t)^(-1)−A(H+t)^(-1)A*=[A*,A(H+t)^(-1)]=[K*,A(H+t)^(-1)], whose trace is zero, while the same difference is −t[(H+t)^(-1)−(H'+t)^(-1)]. Integrating normalized logarithmic resolvents and then removing regularization gives ell(H)=ell(H'), including −infinity. Thus Delta(A*)=Delta(A).

A useful way to avoid any semifinite Fredholm index or polar-extension problem for noninvertibles is spectral flooring. Let H_eta=H∨eta, eta<1. Then H_eta is invertible, H_eta−1 is in J, H_eta↓H, and ||H_eta−H||1→0 because the spectral set below a fixed number less than 1 has finite trace. If ell is upper semicontinuous and monotone under positive operator order, these facts force ell(B*H_eta B)→ell(B*HB).

First take B invertible. Invertible multiplicativity at H_eta and passage to the limit give the congruence formula for arbitrary H and invertible B, hence multiplicativity when one factor is invertible (using adjoint invariance for the other orientation). Then let B be arbitrary. H_eta^(1/2) is invertible, so the just-established one-invertible-factor result gives ell(B*H_eta B)=ell(H_eta)+ell(B*B). Pass to the same floor limit. This proves all-elements multiplicativity without a unitary polar extension and without any factor/separability assumption, provided the semicontinuity and order lemmas are fully established.

For the auxiliary regularization with D0, upper semicontinuity immediately handles ell(C)=−infinity. When ell(C) is finite, operator concavity of log on normalized positive invertible regularizations gives ell((C+epsilon D0)/(1+epsilon)) at least the weighted mean of ell(C) and ell(D0); the lower bound tends to ell(C). Together with upper semicontinuity this proves convergence. No unnormalized epsilon times the identity trace is to be used.

## Outstanding at checkpoint

Complete the semicontinuity/order lemmas with no operator-norm boundedness assumption, all finite-trace cases, and exact boundary examples. Reconstruct the minimal-exponential-type/genus-zero statement and the full trace-class Hilbert theorem, including nonseparability. Reconstruct separately from the stated multilinear determinant foundations, checking all constant/factorial bounds and identifying every additional standard analytic fact. No complete original has yet been sealed.

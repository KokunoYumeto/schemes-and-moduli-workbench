# VOL_III_D_SCHEMES — Paper XII — independent revisit of the preserved reconstruction

**Model and mode:** GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed by the runtime.

**Date:** 29 November 2026. This audit was written after the original reconstruction was sealed at `2026-11-29T22:29:44.276734+00:00`.

**Preserved original:** `VOL_III_D_SCHEMES_12_original_reconstruction.md`.

**Original SHA-256:** `0b12b5c88d7159b6506ee54e92051b172833220e78c7912b176e381cad04aed5`.

## 1. Audit result and its scope

The independent revisit found **no mathematical failure in Statement A or Statement B**. It found no necessary correction to the preserved proofs of those statements. The arbitrary-ring exactness argument, cohomological vanishing range, determinant sign, characteristic-dividing-degree argument, and descent without a section all survive the checks below.

The degree-one boundary remains a **definition/domain qualification**: the granted theorem has domain `d>=2`. A constant linear discriminant equal to `1` is a separate convention. It cannot simultaneously retain the packet's common-zero detection assertion at the zero linear form. This does not invalidate the stated smoothness of nonzero-fibre relative hyperplanes, and it does not affect either main statement.

The audit is not a check of an unseen publication's actual proof or bibliographic accuracy. Demazure's theorem remains granted, and the packet's Mordant attribution remains an attribution supplied by the packet. No originality or priority inference follows from the reconstruction.

## 2. Preservation and exposure discipline

The original was written and hashed before any external proof lookup. Its path, hash, and sealing timestamp were sent to the parent worker immediately after preservation. It was made read-only. The audit did not edit it.

After preservation I consulted independent background in the Stacks Project. The search exposed snippets and some proof text; I subsequently opened the following three pages:

1. Tag `01XS`, *Cohomology of projective space*: the arbitrary-ring calculation, its monomial Čech proof, and base-change discussion. The opened output displayed lines 0–123 of the page, including the full proof of Lemma 30.8.1 and the statement of Lemma 30.8.2.
2. Tag `00T7`, *Lemma 10.137.6*: the statement and proof that a standard smooth presentation is smooth, together with its conormal and differential consequences and the stated base-change property.
3. Tag `0FMH`, *Lemma 50.11.1*: the Euler sequence and its coordinate description over a general ring.

The first search also returned other source snippets. Their URLs and exposure status are itemized in `VOL_III_D_SCHEMES_12_exposure_log.json`; none was a target manuscript or target proof. The audit therefore is **not externally proof-blind**. The preserved original is the proof-blind reconstruction, apart from its granted theorem statements. The order matters and is recorded rather than concealed.

At no point did I open `source/returns`, the prospective Paper XII manuscript, a source-auditor proof, or another generated mathematical proof file. I inspected only the packet, my own records, and the independent background just listed.

## 3. Assertion-by-assertion disposition

| ID | Assertion revisited | Attack or independent check | Disposition |
|---|---|---|---|
| G1 | `a` is integral; formulas apply for `N>=1,d>=2` | Reduction modulo `d`; separate treatment of the endpoints | Pass |
| L1 | Nonzero fibre forms are equivalent to a locally split line inclusion | Coordinate ideal has no containing prime; localization makes a coordinate a unit | Pass |
| L2 | A primitive polynomial acts injectively on polynomial modules | Rechecked the minimum-degree annihilator argument coefficient by coefficient | Pass |
| L3 | The equation is a universal Cartier divisor and the quotient is base-flat | Dehomogenization preserves the coefficient list; universal injection gives vanishing `Tor_1` | Pass |
| A1 | The equation ideal has negative twist | Dualized the evaluation map directly | Pass |
| A2 | Local discriminants glue into `M^{-D} tensor (det E)^w` | Both frame transitions and twisting the whole projective presentation by a line bundle | Pass; positive determinant power |
| A3 | The section is canonical and commutes with arbitrary base change | Polynomial evaluation and frame compatibility; no flatness needed | Pass |
| A4 | The homogeneous and affine projective Jacobian conditions agree | Euler identity on the equation locus, with no division by `d` | Pass |
| A5 | Finite-extension and geometric common-zero criteria agree | Nonempty finite-type zero scheme has a point finite over the base field | Pass |
| A6 | Unit discriminant implies smoothness over any scheme | Localize at a nonzero affine partial; standard smooth presentation | Pass |
| A7 | Smoothness implies a unit discriminant for subbundle equations | Nonzero hypersurface in every geometric fibre has expected codimension | Pass |
| A8 | Zero equations show the converse fails without the qualification | `X=P(E)` is smooth but the positive-degree coefficient invariant vanishes | Pass |
| B1 | The cubic sequence is short exact on the left | Universal Cartier check L3 | Pass |
| B2 | `H^0(P_A^2,O(-3))=H^1(P_A^2,O(-3))=0` for every ring | Independent integral Čech support check and later primary-background confirmation | Pass |
| B3 | `O_S -> p_*O_X` is canonical and is an isomorphism | Long exact sequence in exactly the B2 range | Pass |
| B4 | `det Omega_{P(E)/S}=O(-3) tensor pi^*det E` | Euler determinant, checked also under line-bundle twisting | Pass |
| B5 | Smooth cubic adjunction gives `Omega_{X/S}=p^*(det E tensor M^{-1})` | Conormal determinant with the correct equation line | Pass |
| B6 | `Lambda=det E tensor M^{-1}` and is invertible | Projection formula plus canonical `p_*O_X=O_S` | Pass |
| B7 | The cubic discriminant line is `Lambda^{12}` | Recomputed `D=w=12` | Pass |
| B8 | The filtration gives `det E=L^5` without splitting | Multiplicativity of determinant in short exact sequences | Pass |
| B9 | The differential-line isomorphism descends, without a section | Pullback on invertible sheaves is fully faithful when `p_*O_X=O_S` | Pass |
| B10 | The resulting powers are `M=L^6`, `Lambda=L^{-1}`, and discriminant line `L^{-12}` | Recomputed each exponent, including `-72+60=-12` | Pass |
| B11 | If needed, invertibility of the specified `Omega_{X/S}` itself forces smoothness here | The first Fitting ideal of its two-generator, one-relation presentation is the derivative ideal | Pass in this cubic hypersurface setting |
| C1 | Integral quadratic formula and division by two | Exact symbolic Hessian expansion | Pass |
| C2 | `x^2+yz` is a smooth characteristic-two conic with discriminant one | Common-zero argument over every extension field; exact specialization check | Pass |
| C3 | Fermat cubic scaling gives `3^9 lambda^{12}` | Resultant scalar multidegrees; independently checked diagonal Macaulay quotient | Pass |
| C4 | The Fermat family refutes degree six without being used as a subbundle family at zero | Nonzero polynomial degree twelve; zero parameter explicitly excluded from geometric use | Pass |
| C5 | `Hom(O(1),O)=0` on `P^1_k` | Negative-degree global sections vanish | Pass |
| C6 | Nonzero-fibre linear equations are smooth relative hyperplanes | Identify the equation locus with `P(E/M)` | Pass |
| C7 | The degree-one discriminant is identically one | This is an additional normalization outside the granted theorem | Qualified; define the convention explicitly |
| C8 | The rank-one subbundle case has empty equation locus and unit discriminant | A line subbundle of a line bundle is the whole line; `Disc(cX^d)=c` | Pass |

## 4. The highest-risk arguments revisited

### 4.1. A second determinant-sign check

The original frame calculation is correct. I also checked an intrinsic change in the presentation. Replace `E` by `E tensor T`, where `T` is an invertible sheaf, and replace `M` by `M tensor T^d`. The quotient projective bundle and the equation locus have canonical identifications with their originals; the tautological line is changed by `pi^*T`.

The proposed discriminant line changes by the factor

\[
T^{-dD+Nw}=\mathcal O_S,
\]

because `dD=Nw`. The positive determinant power therefore behaves correctly under a change that preserves the underlying projective problem. Replacing it by a negative determinant power would produce exponent `-dD-Nw`, which does not cancel. This check is independent of remembering which side of a matrix receives a transpose.

For cubics the Hodge expression is equally consistent:

\[
\det(E\otimes T)\otimes(M\otimes T^3)^{-1}
=\det E\otimes M^{-1}.
\]

Thus both the local transition computation and the intrinsic twisting test select the same sign.

### 4.2. Primitive coefficients over an arbitrary ring

The possible failure mode here is to silently treat a polynomial with unit content as monic. That step would be invalid: `tX^2+X+t` over `Z[t]` has unit content, but its leading coefficient is not a unit. The preserved proof does not use such a step.

I rechecked its minimal-degree argument. When `h` has the least degree among nonzero module-valued polynomials killed by `f`, the polynomial `a_i h` is always still killed by the **original** `f`, since scalar multiplication commutes with `f`. At the downward induction step, previously proved identities `a_j h=0` for `j>i` remove the higher terms of the product; its highest remaining coefficient forces `a_i b=0`, where `b` is the leading coefficient of `h`. Hence `a_i h` has smaller degree and must be zero. No coefficient of `h` is assumed to be a non-zero-divisor. The contradiction uses only that the coefficients of `f` generate the unit ideal.

The multivariable substitution preserves all finite supports once its base is chosen larger than every relevant coordinate exponent. It does not require a substitution that is injective on the entire multivariable polynomial ring.

Finally, the exact sequence of `A`-modules with two flat polynomial-algebra terms gives

\[
\operatorname{Tor}_1^A(A[T]/(F),Q)
\simeq\ker(F:Q[T]\to Q[T]).
\]

The right side vanishes for every `Q`, which is exactly the flatness condition. The proof has no hidden noetherian assumption.

### 4.3. Smoothness without inverting the degree

The decisive calculation is on the equation locus. On the chart `X_j!=0`, the equality

\[
X_j\partial_j f=-\sum_{i\ne j}X_i\partial_i f
\]

holds because `f=0`. This is the only use of Euler's formula. Its validity does not depend on the value of `d` in the residue field. A nonzero homogeneous derivative therefore yields a nonzero affine derivative after choosing a chart; a unit affine derivative yields a smooth presentation over the actual base ring, including nilpotents.

The later primary-source check confirms that standard smooth presentations have the needed smoothness, conormal, localization, and base-change properties over an arbitrary ring (Stacks Project Authors, n.d.-b, Tag 00T7). The original reasoning was already preserved before this source was read.

The reverse implication was separately attacked at zero forms and at imperfect fields. Zero forms are precisely why the original hypothesis cannot be dropped. Imperfect fields cause no gap because the argument uses geometric points after field extension rather than equating regularity over an imperfect field with smoothness.

### 4.4. The projective-cohomology range and its base change

The necessary calculation is on `P^2`, not on projective space of unspecified rank. For the twist `-3`, only the all-negative exponent triple `(-1,-1,-1)` contributes, and it contributes in degree two. There is no degree-zero or degree-one contribution. The proof uses integral signed incidence matrices, so it survives every coefficient-ring change.

As an independent finite calculation, I built the ordered Čech matrices over `Z` for all eight possible negative-exponent supports in three coordinates. For a proper nonempty support the cohomology ranks are `(0,0,0)`; the nonzero Smith entries of each differential all have absolute value one. For the empty support the ranks are `(1,0,0)`, and for the full support they are `(0,0,1)`. This confirms the integral exactness pattern rather than only its validity over `Q`. The detailed matrices' invariants are preserved in the calculation-results file.

The later Stacks comparison confirms the arbitrary-ring statement and base-change compatibility (Stacks Project Authors, n.d.-a, Tag 01XS). This is the precise background required for the cubic long exact sequence. The audit explicitly rejects a generalization of the needed `H^1` vanishing to `P^1`; for instance, `H^1(P^1_A,O(-2))` has a nonzero standard Laurent-monomial class when `A` is nonzero.

### 4.5. Adjunction and descent without a section

I recomputed adjunction from the actual ideal line. The ambient canonical line contributes `O(-3) tensor det E`, whereas the inverse conormal contributes `O(3) tensor M^{-1}`. The twists cancel, leaving `p^*(det E tensor M^{-1})`. The Euler-sequence background consulted after preservation agrees with the local sequence used in this calculation (Stacks Project Authors, n.d.-c, Tag 0FMH).

For descent, an isomorphism of pullbacks is not simply “cancelled.” Its descent follows from the canonical identity `p_*O_X=O_S`. For invertible `B,C`, the chain

\[
\operatorname{Hom}_X(p^*B,p^*C)
\simeq\Gamma(X,p^*(B^{-1}\otimes C))
\simeq\Gamma(S,B^{-1}\otimes C)
\]

is compatible with composition. An isomorphism and its inverse therefore descend to mutually inverse maps. This establishes the required conclusion even when `p` has no section. It also explains why the specified isomorphism, not merely the two line-bundle names, determines the descended identification.

Finally, I rechecked the potentially ambiguous placement of the smoothness hypothesis in the final clause. On a plane chart,

\[
\mathcal O_X\xrightarrow{(F_x,F_y)}\mathcal O_X^2
\longrightarrow\Omega^1_{X/S}\longrightarrow0.
\]

Its first Fitting ideal is `(F_x,F_y)`. If `Omega^1_{X/S}` is invertible, its first Fitting ideal is the unit ideal. Hence the derivative ideal is the unit ideal and the chart is smooth. This is a special property of the presented hypersurface of relative dimension one; the audit makes no false general assertion that invertible differentials alone characterize smoothness for every morphism.

## 5. Exact calculation checks and their limits

The supplementary script is `VOL_III_D_SCHEMES_12_independent_calculation_check.py`. It reads no target files. Its execution at `2026-11-29T22:33:24.526083+00:00` used Python 3.12.14 and SymPy 1.14.0, as recorded in the generated results file.

The following checks passed:

1. The symbolic Hessian determinant is exactly
   `8abc-2at^2-2bv^2-2cu^2+2uvt`, equal to twice the stated quadratic discriminant.
2. The integral specialization at `x^2+yz` is `-1`, whose reduction modulo two is `1`; the reduced derivative matrix has determinant zero.
3. For the diagonal resultant of three quadrics, the degree-four Macaulay matrix has 15 rows. Assigning a monomial to the first square dividing it gives numerator scalar exponents `(6,5,4)` and extraneous determinant exponents `(2,1,0)`. Their quotient has exponents `(4,4,4)`. Substituting all three scalars as `3 lambda` and dividing by `3^3` produces exactly `19683 lambda^12=3^9 lambda^12`.
4. All eight integral Čech support patterns have the expected cohomology and primitive differential images, as described above.

These are exact algebraic checks, not numerical sampling. Their role is limited: they support the displayed identities and finite combinatorial patterns. They do not mechanically prove the granted discriminant theorem, the abstract sheaf arguments, or the applicability of the general Macaulay resultant formula. Those are distinguished from the actual arithmetic performed by the script.

The characteristic-two smoothness assertion was additionally rechecked without any rational-point enumeration: in every extension field, the simultaneous derivative equations give `y=z=0`, and the equation then gives `x^2=0`, hence `x=0`. This excludes every projective common zero.

## 6. Boundaries, missing assumptions, and recommended wording

### Confirmed necessary hypotheses

* The reverse smoothness implication in Statement A needs the stated nonzero-fibre/subbundle hypothesis. Its removal is genuinely false, as shown by the zero equation.
* The cubic ideal sequence needs the Cartier property. It follows from the subbundle hypothesis; it should not be treated as automatically exact for arbitrary `phi`.
* The Hodge-line statement uses smoothness, either as explicitly assumed or as forced here by the additional specified invertibility of the differential sheaf.
* The conclusion `M=L^6` uses the specified differential-line isomorphism and the filtered determinant. The filtration alone does not determine the equation weight.

### The one qualification outside the main statements

For degree one, the geometric assertion is correct: an invertible subbundle `M subset E` defines `P(E/M)`, which is smooth; in rank one it is empty. The granted discriminant theorem does not define the linear discriminant. A publication can make the boundary precise by saying: **“For linear equations we adopt the separate convention `Disc_1=1`.”** This convention does not extend the common-zero detection statement to the zero linear form. In rank one and degree one it also must not be silently conflated with an unasserted continuation of the unary coefficient normalization `Disc(cX^d)=c` from `d>=2`.

This qualification was already present in the preserved reconstruction. The audit did not discover a new counterexample to either main statement.

### Editorial precision that should be retained

The statements should continue to specify the quotient convention, the positive determinant power, arbitrary-ring scope, the integral division before specialization, the negative ideal twist, and the fact that the Fermat family is being used only as a polynomial-degree diagnostic. These are substantive mathematical distinctions, not cosmetic notation.

## 7. References and attribution boundary

The following are independent background references consulted only after the original was sealed. They are listed in APA style with stable tags because the project's displayed section numbers can change.

Stacks Project Authors. (n.d.-a). *Cohomology of projective space* (Tag 01XS). *The Stacks Project*. Retrieved November 29, 2026, from https://stacks.math.columbia.edu/tag/01XS

Stacks Project Authors. (n.d.-b). *Lemma 10.137.6: Standard smooth algebras* (Tag 00T7). *The Stacks Project*. Retrieved November 29, 2026, from https://stacks.math.columbia.edu/tag/00T7

Stacks Project Authors. (n.d.-c). *Lemma 50.11.1: The Euler sequence* (Tag 0FMH). *The Stacks Project*. Retrieved November 29, 2026, from https://stacks.math.columbia.edu/tag/0FMH

The granted theorem names and the Mordant location were supplied by the packet. This worker has not independently verified those bibliographic attributions or inspected their proofs. The self-audit is complete within its stated scope and exposure record.

# Post-freeze comparison of the all-degree image synthesis

Reviewer: GPT-6 Astra Pro, `/root/blind_block`, same-model auxiliary reviewer; numerical effort is unexposed. This is a post-freeze mathematical comparison, not a human, different-model, or formal validation.

## 1. Boundary and exact material read

The independent image report froze at **2026-11-27 09:59:19 UTC**, before reading the author image proof. Its SHA-256 is `bb9499cc6064c869fac7b6f3e507d33457de27446aa9faa6721a55c2c171c753`; the freeze manifest SHA-256 is `fab69c13ea278d5ad9318c17306cd92310965aae4bfa3a2c5376b44c449b9c5a`.

After the parent authorized comparison, I read all 181 lines of:

`return/workbench/papers/monodromy/all_degree_image.tex`

SHA-256: `b64f512fb2e1a4e27115f6e3f7d99064e315af3b76a6d8f0ee0f75c68b4c1d49`.

To check the exact generic-stability reference, I located and read **only** Lemma `lem:generic-stable-one` and its complete proof from:

`return/workbench/papers/monodromy/cubic_monodromy.tex`

File SHA-256: `2875605a8cdb11567510f321d5396e01c40c9fd4b81806821317ebbf565f1c3c`.

The remainder of that file, current `main.tex`, and root image reviews were not opened. The already permitted Hasse-only comparison and corresponding Hasse conductor lemma were consulted again. All pre-existing frozen image files and Hasse dependency hashes were verified unchanged before this comparison.

**Verdict: no mathematical defect was found in either synthesis.** The author proves two preliminary claims by useful algebraic routes different from the geometric routes of the frozen report. The detailed checks follow.

## 2. The author's generic stable-corank argument

The referenced lemma assumes the actual normalized tensor identities

\[
\beta(s,t)=\beta(t,s),\qquad \beta(s,s)=s^{[2]},\qquad M(s)t=\beta(s,t),
\]

and a nonzero squarefree determinant. It does **not** assert that an arbitrary squarefree matrix determinant implies stable corank one.

Its derivation argument checks as written. Suppose a field extension has a derivation \(\delta\) and \(M(s)\delta s=0\). Put \(v_i=\delta^{2^i}s\). In characteristic two every \(\delta^{2^i}\) is a derivation. Applying \(\delta\) to the initial equation gives

\[
M(s)v_1=v_0^{[2]}.
\]

For \(i\ge1\), applying the derivation \(\delta^{2^i}\) to \(M(s)v_i=v_{i-1}^{[2]}\) kills the squared right side and gives

\[
M(s)v_{i+1}=M(v_i)v_i=v_i^{[2]}.
\]

If \(v_0\ne0\), this recurrence forces all \(v_i\) to be linearly independent. In a relation through \(v_m\), applying \(M(s)\) produces a relation among \(v_0^{[2]},\ldots,v_{m-1}^{[2]}\). These are independent because an independent family has a nonzero maximal minor, whose square remains nonzero. All coefficients except that of \(v_0\) vanish, then that coefficient also vanishes. Arbitrarily large independent families contradict finite dimension. Therefore \(\delta s=0\).

At the generic point of an integral affine subvariety, its tangent vectors are derivations of its function field over the algebraically closed coefficient field. Thus \(\ker M(s)\) meets that tangent space trivially. The assertion about dimensions of rank loci follows, although it is not necessary for the final argument.

At the generic point of an irreducible determinant factor \(h\), the numerical corank is one. Otherwise all cofactors vanish modulo \(h\), so every derivative of the determinant vanishes modulo \(h\). Writing the squarefree determinant as \(h q\), with \(q\not\equiv0\pmod h\), forces every derivative of \(h\) to vanish modulo \(h\). Their degrees are smaller than that of \(h\), so they vanish identically. Over the perfect coefficient field this would make \(h\) a square, contrary to irreducibility.

Let \(z,\alpha\) be nonzero right and left kernel vectors. The right kernel vector cannot be tangent to the determinant component, by the derivation result. Therefore

\[
0\ne d(\det M)_s(z)
=c\alpha^tM(z)z
=c\alpha^tz^{[2]},\qquad c\ne0.
\]

For the actual semilinear Frobenius \(x\mapsto M(s)^t x^{[2]}\), the kernel is the line spanned by \(\alpha^{[1/2]}\), while the image is \(\ker z^t\), after passing to a geometric coefficient field. The displayed inequality makes these complementary. Its restriction to its image is then bijective, proving stable corank one. Removing the Euler quotient, which is a bijective line, preserves the loss of one rank.

This is a complete algebraic proof at the stated scope. The non-symmetry of the higher-degree matrix \(M(s)\) causes no problem: every use of symmetry is a use of \(\beta(s,t)=\beta(t,s)\), and the normalized diagonal identity supplies \(M(v_i)v_i=v_i^{[2]}\).

**Difference from the frozen reconstruction:** my report constructs one stable-corank-one curve using an ordinary nodal cubic and one length-two intersection with a smooth ordinary cubic, then uses open rank conditions and Hasse integrality. The author instead derives generic stability directly from the tensor identities and squarefreeness. Neither proof relies on the invalid assertion for arbitrary matrices.

## 3. The author's nontrivial-inertia argument

For a nonzero covector \(\alpha\), the scalar contraction \(B_\alpha\) is symmetric and has diagonal \(\alpha\). Rank zero is excluded. If it had rank one over the algebraically closed field, it could be written \(\lambda\lambda^t\) after absorbing a scalar into \(\lambda\), and its diagonal would be \(\lambda^{[2]}=\alpha\).

For every \(s\) in the hyperplane \(\lambda^ts=0\), the contraction identity gives, for all \(t\),

\[
\alpha^t M(s)t=s^tB_\alpha t
=(\lambda^ts)(\lambda^tt)=0.
\]

Thus \(\alpha^tM(s)=0\), so the determinant vanishes on the entire hyperplane. Its linear defining equation would divide the irreducible determinant of degree \(9d^2>1\), a contradiction. Consequently every nonzero contraction has rank at least two. Applying the supplied inertia-rank theorem at a stable point gives inertia rank at least one.

The reasoning is valid for both parity cases and for product polarizations. In particular it does not infer a positive rank bound from the diagonal alone, which would only exclude rank zero.

**Difference from the frozen reconstruction:** my proof obtains the common-axis structure from the strict-henselian normal form, then uses purity and the natural \(\mathrm{GL}_8\) subgroup to force the inertia group to be nontrivial. The author proves nontriviality earlier from contraction rank. Both eliminate the empty-family issue before applying the one-orbit theorem.

## 4. Restriction, purity, and invariant vectors

The comparison finds agreement on the following bridges.

- The nonempty smooth open meets the nonempty coherent-ordinary open in the irreducible projective parameter space. This establishes nonemptiness as a scheme, without promising ground-field rational points.
- The inclusion of the smooth ordinary open into the full Frobenius-invertible open induces a surjection on fundamental groups: connected finite étale covers of a normal integral scheme are integral and remain connected on a nonempty open. Thus both opens have the same monodromy image.
- After quotienting by the normal closure of generic inertia, normalization gives a finite normal cover of regular projective space that is unramified in codimension one. Purity applies, and projective simple connectedness makes the quotient trivial. The one geometrically integral boundary component therefore supplies one conjugacy family inside the geometric group itself.
- Nontrivial common-axis inertia fixes exactly the hyperplane spanned by the integral unit-root vectors. The author's phrase “the special stable hyperplane” is interpreted through these integral lifts; it does not identify a special-fibre subspace with a generic-fibre subspace without a lift.
- Those lifts exist even if the strict-henselian residue field is imperfect. The fixed equations are étale by their identity Jacobian, the special finite fixed scheme has all its points over the separably closed residue field, and henselian étale lifting supplies integral vectors. The total fixed-point scheme need not be finite over the trait.
- A global invariant vector is consequently integral at the generic Hasse point. It is regular at all other codimension-one points, then extends by normality and local freeness. The vanishing of global projective one-forms proves \(V^G=0\).

The author's condensed extension argument is justified by the full local normal form in the frozen report. Neither argument confuses invariant vectors with invariant covectors or uses the false general pole argument for Frobenius-fixed vectors; the equation \(a z^2=z\) alone permits \(z=1/a\).

## 5. Absolute irreducibility and full geometric image

The author's application of the one-orbit theorem uses \(\widetilde G=G\), hence index one. All hypotheses are established first: the family is nonempty, its members are nontrivial common-axis shear groups, the family is one geometric conjugacy orbit, it generates the geometric group by purity, and \(V^G=0\).

The conclusion is absolute irreducibility of \([G,V]\) for the geometric group. As checked directly in the frozen report, an invariant subspace over any coefficient extension that contains a vector moved by one shear group contains that group's entire centre and hence all conjugate centres. Their span is \([G,V]\).

The identity \([G,V]=\operatorname{ann}((V^\vee)^G)\) is elementary duality and remains valid for the nonsemisimple module. The supplied natural block has dimension eight, exceeds the required threshold, and fixes a complement pointwise. The full-stabilizer criterion therefore applies. Degree one is correctly handled by the separately established full cubic theorem.

## 6. The invariant-covector calculation and its scope

The whole author section includes the inherited covector proposition and its proof. I checked the displayed algebra and descent structure in that proof, while retaining the frozen report's scope: the global-generation, trace-self-adjoint descent, and Oda simplicity results are established project inputs, not new source validations in this comparison.

The covector pole argument is valid for its equation \(A^t\lambda=\lambda^{[2]}\): a pole of maximal order \(h>0\) has left-side order at most \(h\), while some right-side coordinate has pole order \(2h\). This is distinct from the primal fixed-vector equation used elsewhere.

The dual Euler lift is an endomorphism \(D\) modulo scalars. Its defect is a constant multiple of \(s^{[2]}\), and the change \(D\mapsto D+bI\) changes the scalar by \(b+b^2\), so it can be removed geometrically. Polarizing the remaining fixed equation gives the displayed trace-self-adjoint identity. The cited descent and odd-degree simplicity inputs then give zero relative covectors for odd degree.

For even degree, the ordinary character decomposition of \(F_*\mathcal O_A\) has distinct line-bundle characters indexed by \(S_A\). Distinct summands have no homomorphisms because their difference is nontrivial of degree zero. Their trace cross-pairings likewise vanish. The fixed equation forces each diagonal scalar to lie in \(\mathbf F_2\); quotienting by the Euler scalar gives \(\mathbf F_2^{S_A}/\mathbf F_2\mathbf1\). The two Artin–Schreier choices differ by that scalar, so the Galois-equivariant quotient is independent of the normalization choice.

This supports the claimed canonical action on the three nonidentity labels. It is not a claim that the inherited companion theorem or Oda's primary source has been newly re-proved or wholly rechecked in this comparison.

## 7. Arithmetic image

Arithmetic monodromy normalizes its geometric image and preserves \(I\), \(W\), and \(Q\). The fundamental-group exact sequence of the geometrically connected base makes the action on \(I\) surject onto the actual Galois image \(H\). The standard coordinate dot product identifies the dual permutation action on \(Q=I^\vee\) with the same subgroup of \(\mathrm{GL}_3(\mathbf F_2)\).

Geometric monodromy is the full kernel of the projection from the stabilizer of \(W\) to \(\mathrm{GL}(Q)\). A subgroup containing that kernel and mapping onto \(H\) is its entire inverse image: choose a lift of the image of any desired matrix and multiply by a kernel element. This proves the author's displayed arithmetic equality in any vector-space splitting. It requires neither \(H=S_3\), a rational base point, nor a splitting of the field's fundamental-group exact sequence.

The result concerns the canonical relative quotient; the ambient rank-two system need only be geometrically constant and can have nontrivial arithmetic Galois action. No stronger unquotiented arithmetic statement is asserted.

## 8. Conclusion

Both complete syntheses are correct relative to their explicitly established inputs. The author supplies a valid general tensor argument for stable corank and a valid rank-one-contraction obstruction for nontrivial inertia; the frozen proof reaches those conclusions through a geometric example and purity plus the natural block. All later geometric and arithmetic bridges agree.

The only noticed editing issue is an unclosed opening quotation in the first paragraph's title “Principal surfaces in every degree”; it has no mathematical consequence. No proof correction is required by this comparison.

The frozen report, exposure log, attempts, and manifest are unchanged. This separate note records the later author exposure and must not be presented as part of the pre-exposure independent reconstruction.

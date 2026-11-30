# Paper XX: bounded V1-to-V2 verification

Recorded: 2026-11-30T09:23:16.267040+00:00. Reviewer: GPT-6 Astra (OpenAI); ChatGPT Pro mode; effort not exposed; /root/sa23_audit.

This is a complete read of the exact seven-hunk V1-to-V2 TeX diff, following the saved whole V1 expert pass. It is not a second whole-manuscript reading or a PDF visual check.

V1 SHA256 `d6400c20564481c8eca4fde98d5ee5a6c9ebd3c41bb30790dd4679d7ae8324d7`; V2 SHA256 `036f547c6999486b037f7ef2b66e8c559e5da9689d7ffff37d8e903e14637ddd`. The bibliography is byte-identical at `b7af4c7a85379ca56ffe26cb9682db5386c98992e81641d46abc700ab19cffac`.

1. The abstract defines α_p as the Frobenius kernel on the additive group in characteristic p. This agrees with Theorem D and the infinitesimal automorphism example.
2. “Schemes affine over their base” repairs the sole V1 mathematical wording defect, without changing the affine-base Hopf theorem.
3. BG is defined as the classifying stack of G-torsors before its first use in the proof overview.
4. Theorem C names coproduct Δ and counit ε_B, expands the conventional algebra coaction to a unital R-algebra homomorphism, and says that β is an R-algebra isomorphism. These make the already-used mathematical conventions explicit; neither the intended hypotheses nor the proof changes.
5. Theorem D names H¹ as the abelian group of torsor isomorphism classes. This matches the class/arrow distinction and the subsequent use of 03AJ.
6. The known-input table now says “spells out” the Frobenius groupoid rather than suggesting new priority by “refines.”

All changed text has been read. All twelve labels and all mathematical proof arguments are unchanged. Outcome: **PASS**; the V1 correction is closed at V2. This record does not substitute for root’s separate page review, newcomer review, or final publication gate.

# Reasons and proofs for every retained or revised decision

Model: GPT-6 Astra Pro (OpenAI); separate mode and effort setting not exposed by the runtime. Current review date:2December2026.

## 1. Exact diff and the unchanged-mathematics assurance

The supplied original and posting text have24 numbered theorem-like environments and22 proof environments. Their complete blocks are byte-identical. The entire text of Sections1–10 is also identical between those inputs. The five supplied one-line-context hunks concern the plural title credit, date, run chronology, historical checker account, and Devadas bibliography. A conventional three-line-context diff merges the adjacent title/date hunks; this does not remove an edit or justify counting only four supplied hunks.

Consequently c01's assurance is accepted for mathematical statements and proofs. It does not authenticate newly introduced claims about who did what on particular dates. Those are separate factual assertions requiring their own evidence. DIFF_COVERAGE.tsv maps every actual hunk; VERDICTS.tsv also covers both named CHANGES rows.

The candidate changes only metadata, source attribution and one exact citation locator. The assembly independently asserts that every numbered statement and complete proof environment remains identical to both inputs. This is a reproducible equality check, not a substitute for the proof audits.

## 2. Earlier results and multiple-run credit

The source reviewer recovered the actual original19November return. Root separately read the relevant original statement bodies in part_B.tex and their event records, the29November provenance, and the two pertinent identity-map rows.

The19November theorem at lines768–783 states all-degree comparison for arbitrary torsion abelian étale sheaves on a separated finite-type scheme over a Noetherian henselian ring pair when every closed point lies in the closed fibre. These are the hypotheses and conclusion of the present TheoremA. The original corollary at lines842–853 states the equivalence of the closed-point condition and comparison for every sheaf of sets in degree zero, and derives higher torsion comparison as a consequence. It does not state the present three-way equivalence as such. The29November identity map explicitly marks the present criterion as an expanded equivalence.

The original counterexample at lines1103–1119 supplies a qcqs scheme, a principal closed subscheme, universal all-setH0, and failure ofH1 for every constant cyclic group of order greater than one. The present TheoremB adds normality, integrality, an effective Cartier divisor, a split cyclic subgroup and the precise nonseparated/non-Noetherian construction. The29November identity map expressly calls that statement strengthened. Thus the proposed historical sentence's attribution of the complete three-way criterion to19November is too broad. The revised sentence identifies the earlier comparison assertion, two-way criterion and underlying counterexample, preserving the stronger present formulation.

The29November writing record and actual19November antecedent records justify the plural title credit. They do not prove an exclusive first-discovery claim against every possible earlier record, so the revision says what the preserved records contain. Nor do the bounded archive search and retrieved24November intake authenticate the particular adoption event asserted in the submitted paragraph. That intake concerns other statements. The date is omitted; its absence from the authenticated records is not evidence that the event never occurred.

The manuscript's established workbench and archive links are retained so these records remain locatable. Exact paths, commit identifiers and retrieved-byte hashes are recorded in source_audit; external source copies are not included in the return.

## 3. Dates, historical reviewer and the current review

The supplied original is dated1December2026 and identifies its checker as GPT-6 Astra Pro with separate mode and reasoning-effort settings not exposed by the runtime. Replacing that with an asserted ChatGPT Pro mode changes a documented attribution. No corroborating record of such a different checking event was found. Restore the recorded identity, changing present-tense wording to past tense solely because the current paragraph also describes the2December review.

The public metadata records version1's deposit on1December2026 at01:16:58, while its workbench provenance identifies deposit preparation on30November. These are different events. The revised date line keeps both, and marks the intended3December release prospectively. It does not assert that a future posting has occurred.

The30November Claude posting review is authenticated in the workbench provenance. The additional claim that Claude checked the1December additions at their sources is not authenticated by the located records and is omitted. This is an evidentiary limit, not a finding that the check did not occur.

The new closing sentence names this run's actual model and unexposed mode/effort, its2December date, its targeted proof/source review, and its exact computation replay. Every current proof check followed exposure to the proof and is labelled targeted. It is not called a blind re-proof. The current claim that mathematical statements and proofs remain unchanged is supported by exact block comparisons and the final-source checks.

The source reviewer's proposed source/history corrections received a separate root check. The combined exact wording received a separate-instance check by the math reviewer before insertion. The receipts bind the exact proposal hashes. No unreviewed mathematical repair is inserted.

## 4. Devadas and the related credits

The submitted change drops the DOI in favour of an unversioned arXiv identifier. Both point to the correct work, but the exact operative version is clearer when the published DOI is retained and the author version is pinned.

The published source is Devadas(2025), GAGA for henselian schemes, Journal of the Institute of Mathematics of Jussieu24(4),1547–1589, DOI10.1017/S147474802500009X. The author version inspected is arXiv:2306.01722v4,28January2025. Publishedp1553 contains Lemma2.5,Remark2.6 and the paragraph followingTheorem2.7; the corresponding arXiv passages lie onpp7–8.

Those passages identify the relevant strict-local structure-sheaf stalks, distinguish sheaf inverse image from module tensor pullback, and explain the characteristic-zero deJong counterexample on the henselian étale site. The positive-characteristic vanishing theorem in the intervening discussion is not applied to the characteristic-zero example. The manuscript correctly cites the paragraph after that theorem, not its positive-characteristic conclusion. The additive proof separately imports Gongyo–Kato–Uchiba's exact nonzero class with R=C[[t]], parameter t and variable x.

The Moret-Bailly tensor-product credit via Stacks0FWU and deJong's2November2018 post were opened at their operative places by the source reviewer. Their attribution does not require a mathematical change. The revised Devadas reference preserves the journal record, adds its DOI as a link, pins the inspected version, and supplies the published page.

## 5. Retained mathematical claims and complete proof routes

No mathematical defect was found. The complete step-by-step arguments are written out in math/AUDIT.md for Sections1–4, constructions/AUDIT.md for TheoremB and Sections5–8, and root_checks/FULL_SOURCE_CHECK.md for the complete manuscript. Those audits are part of the proof supporting the hold verdicts; their scope is not reduced to the short synopsis here.

For TheoremA the local curve lemma uses a system of parameters of B/(h), the height theorem and the principal ideal theorem. It yields a prime avoiding h with one-dimensional quotient and the required radical equality, without catenarity. Applied at a boundary point of an integral compactification, with h the product of a nonzero closed-fibre equation and boundary equation, it creates a proper integral closed subscheme whose closed fibre has an isolated point. Proper henselian connectedness forces that whole fibre to be the boundary point. Its nonempty intersection with the original scheme is closed and misses the fibre, contradicting the closed-point condition. Thus every horizontal component is proper.

Their finite reduced union W is proper and covers X together with the closed fibre Z. With T=W∩Z, the exact closed-cover diagonal/difference sequence is verified on every geometric stalk. Closed pushforward is exact and preserves injectives, so its long exact sequence computes cohomology on W,Z,T. Proper comparison identifies the W and T terms in every degree; the kernel projects isomorphically onto the Z term. This proves precisely the claimed comparison on X, including arbitrary torsion sheaves without a common exponent. The proof never asserts that all of X is proper. The converse closed-point tests use an open subterminal sheaf or a nonzero torsion skyscraper at a missing closed point.

For TheoremB Nagata's1952 theorem is used with its1955 corrected proof and the actual valuation family specified in the paper. The chosen fractions satisfy ab=d and have the four required endpoint signs. Henselization preserves the normal local domain and the field obtained by inverting d; faithful flatness preserves the fraction exclusions. The projective conic graph has connected fibres over its normal base. Its normalization is handled as a limit of finite integral birational approximations, so the proof does not assume finite normalization. Connectedness of the limit fibre follows by descending an idempotent to a finite stage.

The two branch closures meet over the node, giving the required local normal overring and strict branch primes. The idempotent a/(a+b) modulo d takes distinct values on them and survives strict henselization. Gluing two strictly local charts along the principal overlap gives an integral normal qcqs double with principal effective Cartier divisor. Equality of sheaf sections on the closed overlap extends across its only missing generic point, proving universalH0. Mayer–Vietoris givesH1(X,Λ)=0 andH1(Z,Λ)=Γ(T,Λ)/Λ. A clopen partition and difference of two evaluations split offΛ. The dense proper overlap proves nonseparatedness; prime avoidance and the principal ideal theorem contradict possible Noetherianity.

The remaining reductions and examples were checked with their exact hypotheses. In particular, the supportedH2 obstruction is not asserted to vanish; the cyclic-torsor test does not prove it automatically. The henselized cover is fpqc and a v-cover, but its self-intersection need not be henselian, as its explicit idempotent shows. Constant integer and additive inverse-image coefficients genuinely lie outside the torsion comparison theorem. The final completion and nonabelian statements are known results imported at their stated scope, with the finite-generation condition retained for completion. Their arbitrary-open extension is justified by a qc-open cover and descent, not by an unproved nonabelian version of the nonproper theorem.

The primary source receipts record the exact SGA4, Nagata, Stacks, Pippi, AHHR, Hall–Rydh, HHW, Devadas and GKU passages actually opened. Other unchanged imports are distinguished from new source checks. The RH catalogue identifies this paper's own lineage; none of these algebraic-geometric arguments acquires an analytic hypothesis or additional conclusion from the supplied RH theorems.

## 6. Reproducibility and scope of computation

The actual83-line historical identity program was recovered at a pinned workbench commit. The construction reviewer and root each read all its code and executed it. All13 checks pass: the fraction product, four endpoint signs, branch idempotent and its values, quadratic-root polynomial identity, two idempotent evaluations, discriminant, nodal parametrization and preimages, and the additive-class square identity.

The historical and current reports differ only in their timestamp and Python version; the two current reports differ only in timestamp. Every mathematical field, program hash and SymPy version agrees. The portable runner reports these exclusions explicitly, was independently read, and passed after relocation. Its frozen seven-file manifest was fully rehashed by root.

These exact symbolic identities do not certify existence of the geometric schemes, connectedness, nonvanishing of the imported GKU class, or any cohomology theorem. Those are established by the separately audited arguments and exact source imports. The computation verdict does not elevate finite algebra checks into formal proofs of the geometry.

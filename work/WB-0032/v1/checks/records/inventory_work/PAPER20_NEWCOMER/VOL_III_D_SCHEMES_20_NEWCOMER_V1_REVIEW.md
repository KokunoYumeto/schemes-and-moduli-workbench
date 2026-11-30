# Paper XX V1: complete newcomer reading

## Outcome and scope

The complete eleven-page PDF, including all proofs, scope discussion, method note and five references, was read as an exposition for a mathematically trained reader approaching this particular programme. The argument's intended meaning, principal hypotheses, relation to known results and limits are intelligible. No substantive meaning or scope blocker was found in this reading. Four small first-use notation clarifications are recommended in the opening; one optional wording change would make the credit table even more consistent with the explicit absence of a priority claim.

This is a distinct complete expository reading by **GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort setting not exposed by runtime; 29–30 November2026**. It is not a statement-only reconstruction, an independent proof verification, a literature verification, or human review. It adds no mathematical check event and changes no proof, status, equality, paper, native unit or central record. The separate reconstruction worker was neither contacted nor read.

The reading concerns only the sealed V1 PDF, SHA256 `c4432ebc46eb7ca766b580e231107b00a448bcc15d3a0da85b18e133f70d1a42`. Its TeX hash is `d6400c20564481c8eca4fde98d5ee5a6c9ebd3c41bb30790dd4679d7ae8324d7`; its bibliography hash is `b7af4c7a85379ca56ffe26cb9682db5386c98992e81641d46abc700ab19cffac`. The input manifest was sealed at 2026-11-30T09:11:23.771933+00:00. These are historical review inputs; a later revision does not inherit a new whole-paper reading automatically.

## Reading evidence

The PDF was independently extracted using Poppler `pdftotext -layout`, split into eleven page files, and read in four bounded outputs covering pages 1–3, 4–6, 7–9 and 10–11. Every output in this four-part reading completed without truncation. The complete extraction hash is `1fe9d4bd4dd13c8d3b30684fcba8ffc0468897d5c7ed22373c8fee164d1360f8`. Full reading was complete before the 09:19:22 UTC status message; no finer per-output wall-clock timestamps were recorded.

The rendered images of pages **1, 2, 3 and 11** were then displayed individually and visually inspected at the supplied 110 dpi. Text, equations, table, links and references on those pages are legible. Theorem C continues normally from page 2 to page 3; no clipping or overlap was observed on these four viewed pages. Pages **4–10 were read through the extracted PDF text but were not visually inspected by this worker**. The parent's separate whole-PDF visual review is not claimed here.

An earlier combined search/image request returned only a truncation notice. It received no reading or visual-inspection credit. The four individually displayed images are the entire visual scope credited by this receipt. Selected TeX lines were subsequently read only to resolve exact locators and hyperlink targets; this receipt does not claim a complete TeX or raw BibTeX reading. Raw extracted text and rendered images remain in scratch, outside the returned deliverables.

## The eight opening requirements

| Requirement | Finding from the complete PDF reading |
|---|---|
| Title identifies the mathematical problem and programme | The title names flatness, torsor descent and Grothendieck's quotient questions. The introduction distinguishes the archive's programme placement from an unresolved attribution of the working hand. |
| Abstract begins with the earlier work, states the result and inputs, explains its purpose, and discloses production/checking | All these components are present on page 1. The last sentence explicitly names the model, mode, undisclosed effort and absence of human checking. The first occurrence of alpha_p needs a short definition. |
| Introduction contains the full main statements and explains their meaning | Theorems A–D on pages 2–3 specify the relevant bases, finiteness, flatness, topology and arrow conventions. The discussion avoids turning an unquantified programme heading into a falsely attributed conjecture. The first-use notation fixes below improve independent readability. |
| Explains why the questions matter | Page 1 identifies the two separate difficulties: existence as a sheaf need not give an algebraic-space quotient, and a classification by isomorphism classes forgets automorphisms required for descent and moduli. |
| Gives exact credit and separates the contribution from inputs | The text identifies Stacks quotient and classifying-stack results, ordinary descent, the Frobenius sequence, Hall–Rydh and Behrend as stated by Heinloth–Schmitt. The opening table explains the relation of each result to its inputs. The explicit no-priority statement is clear. |
| Places the work among earlier and recent treatments | Pages 3–4 compare the exact quotient/torsor scope with a recent Open Maths lesson and distinguish its example from the smooth ambient homogeneous quotient here. The bibliography discloses the earlier AI attribution. This is a judgment about the paper's presentation; cited external sources were not independently opened in this reading. |
| States conclusions and limitations together | Theorems and adjacent paragraphs distinguish flat and nonflat torsors, groupoids and classes, general-site and finite-Galois rigidity, and affine classification from moduli representability. Section 8 explains what the unquantified minimum-definition and coarse-moduli headings still lack. |
| Includes a Proof overview before the proofs | Section 2 does so on page 4. It identifies the classifying-stack reduction, unique descent isomorphisms, the role of faithful flatness, the affine additive-cohomology input, and the additional hypotheses behind the moduli statements. |

The requirement source was read at `upload/PROMPT(20261129-152652).md`, lines 198–265; its complete-file hash is recorded in the receipt. No requirement here is being promoted into a mathematical theorem check.

## Concrete revision requests

1. **Define alpha_p at its first occurrence.** The abstract on PDF page 1, TeX lines 54–55, uses the symbol before its definition in Theorem D. A short apposition identifying it as the kernel of Frobenius on the additive group in characteristic p resolves this without enlarging the abstract substantially.

2. **Name the classifying stack before its first use.** The paragraph immediately after Theorem A on page 2, TeX lines 125–128, uses BG while explaining the decisive known input. Introduce it as the classifying stack of G-torsors. This makes the proof strategy accessible before Lemma 3.1 supplies its concrete quotient presentation.

3. **Name the Hopf-algebra structure maps and remove an ambiguous pronoun.** Theorem C on page 2, TeX lines 162–171, puts G = Spec B immediately before “Its coproduct” and then uses Delta and epsilon_B. Say that Delta and epsilon_B denote the coproduct and counit of B, and that Delta need not be cocommutative. This makes clear why commutativity of the coordinate algebra does not assert commutativity of the group scheme.

4. **Explain the first H^1 notation where the classification formula appears.** Theorem D on page 3, TeX lines 205–211, first displays H^1_fppf. Identify it there as the group of torsor isomorphism classes. The later explanation in Section 5 is clear, but the main statement should carry this meaning itself.

5. **Optional credit wording.** Theorem D's table row on page 3, TeX lines 244–245, says the presentation “refines” the familiar Frobenius cokernel description. The nearby no-priority sentence already prevents a false historical claim. “Spells out the groupoid underlying” would align the table more directly with that intended expository role.

The parent's reported expert correction of “represented by affine schemes” to “represented by schemes affine over their base,” and the parent's intended definition of an algebra coaction as a unital algebra homomorphism, were communicated after the whole PDF reading. They are sensible additional clarifications, but they are not represented as independent discoveries by this worker.

## Body, credit, boundaries and closing material

The body is navigable from the overview. Section openings state their purpose; the finite dual-number witness, the stabilizer example, the geometric-point rigidity warning and the explicit alpha_p coordinate arrows make different failure modes concrete. The right-action convention, contravariance of coordinate algebras and direction of pullback in Theorem D are retained visibly, rather than buried in an isomorphism-class formula.

The finite-Galois portion explicitly avoids claiming triviality of an entire automorphism sheaf from a field-valued automorphism group. The later warning using infinitesimal test schemes supports that distinction. The finite locally free torsor theorem keeps faithful flatness separate from the canonical-map condition, and the zero-algebra boundary explains why that condition cannot be silently omitted. The final discussion separates the known moduli-stack theorems from a still-unspecified coarse or fine moduli problem. These boundaries are clear to the intended reader.

The five printed references were read in full. The known cocycle classification and the short arrow/gauge clarification are presented with citations and without a priority claim. The newcomer reading does not certify that all published locators or historical attributions have been independently verified; those belong to the source review.

The method note includes actual hyperlinks: the workbench points to `https://github.com/KokunoYumeto/schemes-and-moduli-workbench`, and the permanent records catalogue points to `https://github.com/KokunoYumeto/mathematics-workbenches`. Their presence and targets were checked in TeX lines 37–38 and 832–835; network availability and the contents of these destinations were not tested. The note explicitly says no human has checked the paper and includes CC0 1.0. Its statements about other proof reconstructions and arithmetic checks remain supported by the parent's separate records, not by this exposition review.

## Handoff

No paper or central file was edited. The four first-use fixes and optional credit wording were sent to the parent before preparation of V2. The complete V1 reading remains valid as this precise historical event. Any subsequent confirmation should name the successor hashes and the exact changed text actually read; it should not silently replace this V1 receipt.

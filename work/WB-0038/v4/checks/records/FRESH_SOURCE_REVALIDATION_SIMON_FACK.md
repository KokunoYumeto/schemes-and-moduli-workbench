# Fresh source revalidation: Simon 1977 and Fack 1983

## Scope and recovery provenance

**Fresh verification completed on 2026-12-07 UTC.** This record closes the assigned source-matching recovery task for paper 1 at the access levels stated below. It compares the recovered source observations with newly retrieved source material. It does not replace the separately completed mathematical proofs or computational checks, and it makes no statement about a later paper.

Comparison input: `COMPLEXITY_JOINT/records/RECOVERED_trace_source_audit.md`, sections **4. Fack1983** and **16. Simon1977**. The input's SHA-256 at this check was:

```text
a36746cb8ebba875969e3eeb3b2571273e62cf74e7848eaff589a769ad871b63
```

The source files and intermediate page renders remain under `/tmp/trace-source-revalidation-0jryevml`. This output contains the verification record, locators, and hashes; it contains no copied article, scan image, or full transcription.

## Simon: direct PDF and visual page verification

Source: Barry Simon, *Notes on Infinite Determinants of Hilbert Space Operators*, *Advances in Mathematics* **24** (1977), 244–273. [Author-hosted PDF](https://math.caltech.edu/SimonPapers/74.pdf).

### Retrieval and inspection evidence

| Field | Newly observed value |
|---|---|
| Retrieved UTC | `2026-12-07T00:08:35.805359+00:00` |
| HTTP result | `200`, `application/pdf`; final URL equals requested URL |
| File size | 1,032,498 bytes |
| PDF pages | 30 |
| Printed pagination | 244–273; PDF page 1 corresponds to printed p.244 |
| Inspection | Text extraction followed by rendered-page visual inspection at 150 dpi |
| Pages visually inspected | Printed pp.251, 253, 254, 257, 258; PDF pages 8, 10, 11, 14, 15 |
| Local source | `/tmp/trace-source-revalidation-0jryevml/Simon1977.pdf` |

PDF SHA-256:

```text
9820c0b7a05d4b89e3896282d02cf80cf0bb100325d3fabcc1b2ce1adc1e2fd8
```

### Exact cited loci and comparison

Each listed locator and substantive recovered observation matches the freshly inspected scan.

| Printed locus | PDF page | Freshly verified content |
|---|---:|---|
| Theorem 2.3, p.251, equation (2.7) | 8 | At \(p=1\), the eigenvalue bound \(\sum_j|\lambda_j(A)|\le\|A\|_1\); proof uses the Schur basis. |
| Lemma 3.1, p.253, equations (3.1)–(3.2) | 10 | Exterior-power bound \(\|\wedge^k A\|_1\le\|A\|_1^k/k!\). Equation (3.2) visibly repeats the increasing-index restriction after inserting \(1/k!\), then prints equality with \(\|A\|_1^k/k!\). |
| Theorem 3.4, p.254, equation (3.6) | 11 | Trace-class determinant bound \(|\det(1+zA)|\le C(\varepsilon)e^{\varepsilon|z|}\); proof splits a finite head from a summable singular-value tail. |
| Theorem 4.1, pp.257–258, equation (4.1) | 14–15 | Listed premises: \(F(0)=1\), minimal exponential type, and \(\sum_j|z_j|^{-1}<\infty\). Conclusion: \(F(z)=\prod_j(1-z/z_j)\). The proof continues onto p.258. |
| Theorem 4.2, p.258, equation (4.2) | 15 | Trace-class determinant eigenvalue product. Its proof explicitly invokes Theorems 3.9, 3.10, 3.4, 2.3, and 4.1. |
| Corollary 4.3, p.258 | 15 | Lidskii trace identity, obtained by comparing linear coefficients in (4.2). |

### Independent correction check for the printed calculation

The exact counting identity and bound used in the audit are
\[
\sum_{i_1<\cdots<i_k}s_{i_1}\cdots s_{i_k}
=\frac1{k!}\sum_{(i_1,\ldots,i_k)\text{ distinct}}s_{i_1}\cdots s_{i_k}
\le\frac1{k!}\left(\sum_i s_i\right)^k.
\]
Each increasing tuple has exactly \(k!\) distinct orderings; adding repeated-index products adds nonnegative terms. For \(s=(2,3)\) and \(k=2\), the increasing-index sum is 6, its incorrect additional division by \(2!\) gives 3, and the final bound is \(25/2\). For \(s=(2,0,0)\), the degree-two coefficient is 0 and the final bound is 2. These explicit equations establish both defects while retaining the stated inequality (3.1). They were also checked in the independent exact-computation record.

### Article identity and DOI check

The PDF's internal title metadata contains `PII: S0001-8708(77)80044-3`. A fresh check of the cited DOI, [10.1016/0001-8708(77)90057-3](https://doi.org/10.1016/0001-8708(77)90057-3), through [its Crossref record](https://api.crossref.org/works/10.1016/0001-8708(77)90057-3) returned HTTP 200 and the exact Simon title, author, journal, volume 24, issue 3, and pages 244–273. The cited DOI is confirmed. The metadata discrepancy supplies no correction to the cited DOI.

The successful Crossref JSON was retrieved at `2026-12-07T00:10:14.023593+00:00`; SHA-256:

```text
4f28fe4e499eb224ba78a99a3c9410975553b9fa5cb8e682708d1d84814fd978
```

## Fack: freshly retrieved original-article transcription

Source identity: Thierry Fack, *Proof of the Conjecture of A. Grothendieck on the Fuglede–Kadison Determinant*, *Journal of Functional Analysis* **50** (1983), 215–228, DOI [10.1016/0022-1236(83)90068-X](https://doi.org/10.1016/0022-1236(83)90068-X).

Verification medium: the [identified original-article transcription](https://www.academia.edu/23652640/Proof_of_the_conjecture_of_A_Grothendieck_on_the_Fuglede_Kadison_determinant) used in the recovered audit, freshly opened during this task. Its article heading, author, journal, year, page numbers, and numbered mathematical passages are present. The retrieved text is the article's body, rather than a review or a later author's summary.

### Exact cited loci and comparison

The recovered observations match at the transcription level, with the OCR qualifications below.

| Article locus | Fresh transcription locator | Content checked |
|---|---|---|
| Definition 1.2, p.218 | Lines 12–13, immediately after the printed p.218 marker | \(\Lambda_x(t)=\exp\int_0^t\log\mu_s(x)\,ds\), \(t\ge0\). |
| Remark 1.3, p.218 | Line 13 | Finite-trace evaluation at \(t=\tau(1)\) agrees with the analytical extension of the Fuglede–Kadison determinant. |
| Remark 1.5, pp.218–219 | Lines 15–16, spanning the p.219 marker | Infinite-cutoff limit; finite positive values on trace-ideal perturbations; the formula \(\Lambda(1+|x|)=\exp\tau\log(1+|x|)\); warning about general spectral-logarithm agreement. |
| Theorem 1.6, pp.219–220 | Statement in line 16; proof in lines 17–19 through the p.220 marker | For the article's \(\tau\)-compact perturbations \(x,y\), the displayed conclusion is \(\Lambda_{(1+x)(1+y)}(t)\le\Lambda_{1+x}(t)\Lambda_{1+y}(t)\), \(t>0\). |

The trace-compact domain is identified by the article's norm-closure definition and surrounding prose. The finite trace-ideal assertion in Remark 1.5 occurs after the \(\|x\|_1\) bound. This records the actual unitized factors in Theorem 1.6.

### Access limits and exact hash scopes

The [publisher PDF route](https://www.sciencedirect.com/science/article/pii/002212368390068X/pdf) returned **HTTP 403** on the fresh request begun at `2026-12-07T00:09:14.023003+00:00`. The publisher article page was also inaccessible through the web retrieval service. No publisher PDF was downloaded or visually inspected in this task.

The Academia URL returned HTTP 200 to a direct HTML request at `2026-12-07T00:09:17.990096+00:00`. That response provides an independently hashed access receipt and article metadata. Ordinary text extraction from that HTML did not expose the requested article body; the fresh web-tool original-article transcription supplied the cited body passages. The two artifacts therefore have separately specified hash scopes:

| Artifact | Exact scope | Bytes | SHA-256 |
|---|---|---:|---|
| Direct Academia response | Raw HTTP HTML bytes | 185,834 | `3ffed5e0401c32f6ebb7b8abbb737c9a5c97d1c019722a44e70aa45608cc4952` |
| Freshly retrieved article transcription | UTF-8 web-tool text payload, including returned locator lines and one trailing newline; recorded `2026-12-07T00:11:14.672195+00:00` | 20,161 | `a86019be77c7296f0359fec92323bf4bd8725663fc80790a83f375228291a1ac` |

The transcription contains OCR corruption: several ideal subscripts appear as `C,`, and some inequality and projection symbols are degraded. The requested definitions, numbered remarks, displayed determinant relation, page boundaries, and surrounding domain prose are readable. The audit has not visually collated Fack's subscript glyphs or every symbol in the proof. Thus this fresh check preserves the original-article-transcription access level recorded in the recovery notes; it does not assert a publisher-scan check.

## Recovery-gate disposition

- **Simon:** All assigned loci freshly revalidated against the actual PDF, including visual confirmation of equation (3.2). Recovered observations matched.
- **Fack:** All assigned loci freshly revalidated through the identified original-article transcription. Recovered observations matched at that access level; the publisher-PDF and OCR limitations remain explicit.
- The recovered proof, independent checker, manuscript, and other source-audit records were not modified by this task.
- No optional literature search, claim of exhaustive source review, or later-paper work was undertaken.

## Local evidence receipts

The following small receipts are retained alongside the external inputs in `/tmp/trace-source-revalidation-0jryevml`; their contents are summarized in this record.

| Receipt | SHA-256 |
|---|---|
| `SIMON_DOWNLOAD.json` | `a89d4f05df1270908726c549cccd7fb96bcba0e5bd16f728a355fa0d3061b8d4` |
| `FACK_DOWNLOAD_ATTEMPTS.json` | `1a14e17d63a815dc3a72950ab80dbc4ec075fd4bdb6cec8d796fbb63ea9a1b72` |
| `FACK_TRANSCRIPTION_RECEIPT.json` | `2ad12a495e1280b213bd85594267e6eaf5da2997e76ba779bb18fa073c17d479` |
| `SIMON_DOI_COMPARISON.json` | `68a214319e06ef2d28fc579bef091763da6229965142e300661b0e533a680168` |

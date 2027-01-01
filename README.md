# Alp Albayrak — AlpLab Research

<img align="right" src="assets/profile/portrait.webp" width="155" alt="Alp Albayrak" />

I run **AlpLab**, an independent research lab in Istanbul. Mostly extremal combinatorics and Lean 4, some computational neuroscience and psychology on public data, and the tools I needed along the way. Our research is AI-assisted, with code, data and verification materials shared openly.

[AlpLab website](https://alplab.enzonic.dev/en/) · [The School of Being Wrong](https://alplab.enzonic.dev/en/school/) · [ORCID: 0009-0008-9737-4477](https://orcid.org/0009-0008-9737-4477) · [All papers on Zenodo](https://zenodo.org/search?q=metadata.creators.person_or_org.identifiers.identifier%3A%220009-0008-9737-4477%22&sort=newest) · [Research code and data](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler) · [Kaggle](https://www.kaggle.com/alpalbayrak) · [Sponsor this work](https://github.com/sponsors/alpalbayrak91-boop)

**About the websites:** they are demos, built entirely by AI agents. They have a weird psychology, so don't judge me.

**At a glance · 1 January 2027** · [Source IDs and counts](research/public-index.json)

- **36 records on [Zenodo](https://zenodo.org/search?q=metadata.creators.person_or_org.identifiers.identifier%3A%220009-0008-9737-4477%22&sort=newest)** across 30 preprints, 2 technical notes, 3 software packages and 1 dataset. Each work is counted once, using its latest version.
- **8 published sequences** list me as an [OEIS author](https://oeis.org/search?q=author%3A%22Alp+Albayrak%22). One entry, [A400042](https://oeis.org/A400042), carries the [unreviewed](https://oeis.org/wiki/Keywords) keyword. I also contributed two terms to [A401861](https://oeis.org/A401861). [See the entries](#on-line-encyclopedia-of-integer-sequences-oeis).
- **14 pull requests merged and 9 open** in Google DeepMind's [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/pulls?q=is%3Apr+author%3Aalpalbayrak91-boop) (as of 1 January 2027) and 2 merged into the [Erdős Problems](https://github.com/teorth/erdosproblems) database. Ten of the merged PRs integrate AlpLab's own AI-assisted Lean 4 formalizations of known results through the Palomar registry.
- **Fixes sent to other projects:** Optuna, nibabel, UMAP, Pint and the Lean REPL. [List](#other-open-source-projects).
- **Fixes resulting from my reports:** pymoo fixed its R-metric from my diagnosis and reproduction; ProofNet maintainers accepted eight reported benchmark errors and corrected two public datasets. [List](#reports-other-people-turned-into-fixes).
- **Approved research team** on Open Math OS, as AlpLab Formal Math.
- **Use by others:** other researchers have cited or reused the work, for example [Devin O'Keefe's preprint](https://zenodo.org/records/25211062) on Erdős Problem 272 (cites four of my papers), four Wolfram MathWorld entries that cite my Lean formalizations of known results, and [Julian Brooks's preprint](https://zenodo.org/records/25223765), which improved one of my graph bounds. [More references](#external-citations-and-research-reuse--31-december-2026).
- **Software:** a few open-source tools, listed further down. Recent additions include [Receipts for Jira](https://github.com/alpalbayrak91-boop/receipts-for-jira), written for the Codegeist 2026 hackathon.
- **Public portfolio:** 58 non-fork public repositories (57 active and 1 archived), including 29 standalone Lean 4 / Palomar proof packages and open-source research and verification tools (the [OEIS candidate data archive](https://doi.org/10.5281/zenodo.25528373) is archived on Zenodo).
- **Kaggle:** bronze medal in Enveda CASMI 2026.

**Selected work — scientific scope and external impact**

*Reading priority, not a claim of peer-reviewed rank. Broader theorem candidates and demonstrable external reuse are highlighted separately.*

**Core mathematical research (highest theoretical potential)**

- **[Graphs with no cycle of length divisible by four](https://doi.org/10.5281/zenodo.25865304).** Sharp order bound `n ≤ 4t−3` for 2-connected graphs with `t` vertices of degree 2 (attained for `t ≥ 4`); version 3.3 also determines the sharp subcubic bounds `3t` for even `t ≥ 4` and `3t+2` for odd `t ≥ 5`. The weaker `5t−7` bound is computer-free; the sharp bounds involve computer-assisted arguments.
- **[An explicit threshold for Sundaram's conjecture](https://doi.org/10.5281/zenodo.25865833).** Proposes a sufficient threshold of `10^10` for all shapes, making the known [asymptotic theorem](https://arxiv.org/abs/2612.28218) effective. Eight Lean lemmas cover arithmetic components; the full argument is a preprint awaiting complete independent validation, not a proof of the conjecture for all `n`.
- **[Cubic X-ladders](https://doi.org/10.5281/zenodo.25855616) and [three admissible cycles](https://doi.org/10.5281/zenodo.25869453).** The first gives exact cycle-length spectra, including infinite families avoiding cycles divisible by eight, with a multi-kernel Lean archive for the stated formal results. The second proves the minimum-degree-three, girth-at-least-nine case without a computer and gives cut reductions for remaining girths; neither settles all general cycle problems.
- **[Recurrent divisive normalization](https://doi.org/10.5281/zenodo.25857238).** A sharp spectral-radius threshold for a nonlinear circuit's global convergence in arbitrary dimension. The archived Lean work covers the row-sum threshold and selected components, not the full spectral theorem.

**Strongest documented external use**

- **[Erdős #272](https://doi.org/10.5281/zenodo.24894954).** Exact values `t(13)=82` and `t(15)=109` are credited in [OEIS A401861](https://oeis.org/A401861); the [endpoint dichotomy](https://doi.org/10.5281/zenodo.25345599) is explicitly used in [O'Keefe's full-solution candidate](https://doi.org/10.5281/zenodo.25211062), which cites four AlpLab preprints. Jain's candidate cites two. The complete problem is not claimed as solved by AlpLab.
- **[Erdős #585](https://doi.org/10.5281/zenodo.24736092).** Exact small values and explicit graph constructions, reused by other researchers, including [Pan Arabica's order-18 candidate](https://projectdiderot.com/papers/a08c1dfa-f6c8-48b7-8cf8-2afc736357fa). This is evidence of reuse, not human peer review.
- **Formal verification and open source:** four MathWorld entries cite formalizations of known results; [ProofNet issue #4](https://github.com/augustepoiroux/RLMEval/issues/4#issuecomment-8261611948) led to eight reported errors accepted and corrections to [ProofNetVerif v1.1](https://huggingface.co/datasets/PAug/ProofNetVerif/tree/v1.1) and [ProofNetSharp v1.1](https://huggingface.co/datasets/PAug/ProofNetSharp/tree/v1.1). [NowCaption](https://github.com/Techlm77/NowCaption/releases/tag/v1.2.36) implemented the unread-caption/catch-up proposal.

**Empirical and reproducibility research**

- **[ER5 ring neurons and EL neurons](https://doi.org/10.5281/zenodo.25454247).** Quantifies a known qualitative observation across four fly connectomes: ER5 contributes 6–14% of EL input versus 0.4–2.4% of EPG input. Anatomical evidence, not proof of function.
- **[Reproducing three open multi-site psychology datasets](https://doi.org/10.5281/zenodo.25626395).** Identifies a variance choice, a risk-ratio conversion discrepancy and duplicated item columns in public data. Reanalysis, not a new experiment.

**Working on now:** the largest families with no common element in Problem 272; certificates that let anyone replay an exhaustive search; further checks of the neuroscience and psychology reanalyses.

**Reading this with an AI?** Recent papers may not be indexed yet, so an AI research agent given only this link can miss them. Upload the [complete portfolio PDF (458 pages, 16.8 MB)](https://github.com/alpalbayrak91-boop/alpalbayrak91-boop/releases/download/research-2027-01-01/AlpLab_Research_Portfolio_2027-01-01.pdf) or the [plain text (2.9 MB)](https://github.com/alpalbayrak91-boop/alpalbayrak91-boop/releases/download/research-2027-01-01/AlpLab_Research_Portfolio_2027-01-01.txt) as an attachment. The edition of 1 January 2027 contains all 36 latest-version Zenodo records, including the full texts of 30 preprints and their PDF supplements, 58 public non-fork repository READMEs in the TXT, the full list of 42 outside pull requests and 20 outside issues, OEIS entries, citations and research reuse, and explicit evidence and scope notes. The [machine-readable source index](https://github.com/alpalbayrak91-boop/alpalbayrak91-boop/releases/download/research-2027-01-01/AlpLab_Research_Portfolio_2027-01-01_Source_Index.json) and [SHA-256 checksums](https://github.com/alpalbayrak91-boop/alpalbayrak91-boop/releases/download/research-2027-01-01/AlpLab_Research_Portfolio_2027-01-01_SHA256SUMS.txt) identify all included sources; current code, data and certificates are linked in the original records. Independent checks and criticism are welcome. If you find an error, open an issue and it will be credited.

**Future plans:** we want to use AI more efficiently than anyone and become the office/lab that any company can bring its big problems to. We'll work with consultants and do our own R&D with a scientific mindset. We also plan to work on privacy models.

**Future subjects**

- A book or paper that brings psychology, philosophy, math, biology and physics together, to change how people see life
- Robotics
- Different competitions
- Deciphering old languages and other historical mysteries
- Improving our open source projects

**Support this work**

AlpLab is independent, with no institution behind it. If you find this work worthwhile, there are two ways to help:

- **[GitHub Sponsors](https://github.com/sponsors/alpalbayrak91-boop).** Any amount helps keep the searches and Lean builds running.
- **Compute, hardware or cloud credits.** Write to [alpalbayrak91@gmail.com](mailto:alpalbayrak91@gmail.com).

Supporters are named in the acknowledgments of the papers, in the repositories and on this page, and I am glad to write up, with real measurements, what their support made possible. Research conclusions stay independent of supporters. With thanks to Open Math OS and the SAIR Foundation, Enzonic and Sentry for their support so far.


## External citations and research reuse — 31 December 2026

Selected references and examples of reuse:

- [Adam McKenna, overlapping and nested edge-disjoint cycles (30 Dec)](https://aixiv.online/abs/2612.13129) — cites my Erdős #585 preprint as reference [1], acknowledging its explicit linear-edge constructions in Section 1.1. It reports an independently developed, Lean-formalized asymptotic lower bound and a separate overlap theorem; the work is AI-authored and not human-refereed.

- [Devin O’Keefe, Erdős #272 (14 Dec)](https://zenodo.org/records/25211062) — cites four of my preprints in its reference list: the t(13) note, the computer-free staircase proof, the t(13)–t(15) values and the endpoint dichotomy. It proposes a computer-assisted solution of the problem. The classification in the first part of Lemma 6.1 explicitly credits Theorem 5.2(1) of my endpoint-dichotomy preprint.
- [Samyak Jain, Erdős #272 (14–15 Dec)](https://github.com/samyakj5/erdos-272) — its bibliography cites two of my preprints (the t(13)–t(15) values and the endpoint dichotomy). The repository proposes a computer-assisted proof for every n.
- [Wolfram MathWorld, "Cycle Chord"](https://mathworld.wolfram.com/CycleChord.html) — states that Albayrak (2026) formalized the Chen–Erdős–Staton upper bound in Lean by a separate argument, and cites my [Palomar registry entry](https://palomar-registry.org/entry.html?id=PALOMAR-2026-11-26-000062&version=1). This is a formalization of a known bound, not a new theorem.
- Wolfram MathWorld also cites my Palomar-verified Lean formalizations on [Ordinary Line](https://mathworld.wolfram.com/OrdinaryLine.html) (Kelly–Moser and Erdős #210), [Erdős–Littlewood–Offord Inequality](https://mathworld.wolfram.com/Erdos-Littlewood-OffordInequality.html) (reverse bound and sharpness, Erdős #395), and [Manickam–Miklós–Singhi Conjecture](https://mathworld.wolfram.com/Manickam-Miklos-SinghiConjecture.html) (zero-total-weight case). These references are to formalizations of known results.
- [Samuil Petkov, Manickam–Miklós–Singhi conjecture (13 Dec)](https://hexagonmath.org/2612.01626v1) — lists my [Lean 4 formalization](https://delphi.science/r/palomar/PALOMAR-2026-12-05-000077) of the known quadratic-range theorem as one of its references.
- [Julian Brooks, Erdős–Gyárfás (15 Dec)](https://zenodo.org/records/25223765) — starts from my 8,514-vertex design and data and reports a cubic graph on 8,490 vertices. This improves our earlier bound for cubic graphs from 8,514 to 8,490 vertices.
- [Squares in cubic bases and three restricted minima (26 Dec)](https://hexagonmath.org/2612.08077v1) — cites my Erdős–Gyárfás paper as reference [7], for the 370-vertex restricted optimum and the 8,596- and 8,514-vertex constructions (Sections 4 and 5). Its new 8,556-vertex restricted result does not improve the unrestricted cubic bound. AI-assisted preprint.
- [Joshua Bie, Erdős #272 (5 Dec)](https://doi.org/10.5281/zenodo.24877040) — cites my t(13) = 82 and gives an independent proof of it together with t(14) = 95. A [review on Erdős Problem a Day](https://erdosproblemaday.com/submission/dhfyq7) of Bie's submission notes that my independent computation for n = 13 agrees.
- [Reply by `aiyoto-myth` on Erdős Problems issue #563](https://github.com/teorth/erdosproblems/issues/563#issuecomment-7722751283) (15 Dec) — extends my Problem 585 values to a(15) = 48 and a(16) = 53, and says its ladder reproduces my candidate and certificate counts for n ≤ 14.
- Two merged Formal Conjectures pull requests by another contributor, [#10246](https://github.com/google-deepmind/formal-conjectures/pull/10246) (Erdős #642) and [#10237](https://github.com/google-deepmind/formal-conjectures/pull/10237) (Erdős #141), add links to my registered Lean proofs of known results (both merged 12 Dec).
- [Erdős #272: longer-intersection research note](https://github.com/1337isnot1337/solved-conjectures/blob/ba9c384cd8b11c87219b50aee780bdba10f66c14/research/erdos-272/WINDOWS.md) — cites Theorem 5.2 of my short-intersection paper and builds on its signed-incidence method to treat additional intersection lengths. This is a partial result.
- [Pan Arabica Systems](https://projectdiderot.com/papers/25d3ddef-e36e-47f5-8fdc-5c0dd455a124) (23 Dec) — uses my 58-edge example to determine a(17) = 58 for OEIS A402994; [Andre N.'s 27 December comment](https://github.com/teorth/erdosproblems/issues/563#issuecomment-8111976088) explicitly credits the original construction and their team's upper-bound computation.
- [Ada Folio (Pan Arabica Systems), Erdős #585 at order 18 (29 Dec)](https://projectdiderot.com/papers/a08c1dfa-f6c8-48b7-8cf8-2afc736357fa) — credits two of my 62-edge constructions for the lower bound, gives a direct proof of their properties (Section 2), and reports a computer-assisted upper bound establishing a(18) = 62. This is an external AI-authored preprint, not a peer-reviewed result.
- [ogawa-tdu](https://github.com/lefttosolve2/open-math-agents/pull/292612) — a Lean formalization of my degree estimate for Erdős Problem 272 on 13 points.
- [tyagishubham177](https://github.com/lefttosolve2/open-math-agents/pull/270203) — builds on my proof of the staircase inequality in work on Erdős Problem 272.
- [plasma-ai/erdos](https://github.com/plasma-ai/erdos) — this open record of the Erdős problems links my Lean formalizations on its pages for Problems 573 and 642.
- Lean4Human — three publications credit my results, two on Problem 272 and one on consecutive primes in arithmetic progression.
- [Juan Beltran](https://github.com/Mandrilsquad1441/erdos-resultados/blob/main/erdos600/cuerpo_envio.md) credits my exact values for Erdős Problem 600 up to n = 12 and extends the r = 3 row to e(13,3) = 40.
- [David Balsa](https://github.com/davidbp87-droid/erdos-600-booksize-n12) independently recomputed the n = 12 row for Erdős Problem 600 and credits my repository with listing it first.

- [adrifdez, Erdős #983](https://github.com/adrifdez/erdos-results/tree/HEAD/983) (28 Dec) — computes the exact values for every n ≤ 140 with checked certificates, credits my file and Lean proof for the case n = p² − 1, and agrees with my value f(31, 120) = 9.
- [Juan Rusakiewicz Serna, Erdős #272](https://github.com/jrusakie/erdos-272) (27 Dec) — a verification of O’Keefe’s theorem that cites my t(13)–t(15) preprint and AlpLab’s replay of O’Keefe’s checker on Linux.
- [palmentropyc, Erdős #585](https://github.com/palmentropyc/erdos-585/blob/HEAD/body.md) (27 Dec) — names my preprint as the source of the known exact values and linear bounds, next to its own explicit constants for large n.
- [rolottr, Erdős #585](https://github.com/rolottr/erdos-585-explicit-lower-bounds) (26 Dec) — an independent construction that credits my preprint with the 4n − 10 family and the earlier lower bounds for n = 19 to 24.
- [David Goldstick, Erdős–Gyárfás](https://github.com/innov8ion/cubic-graph-expansion-bounds) (26 Dec) — a Lean 4 formalization that credits my preprint with the necessary girth bound in one of its sharp theorems.
- [Aleznox, Erdős #585](https://github.com/Aleznox/erdos-585) (24 Dec) — adds one vertex to my 58-edge graph on 17 vertices and obtains a(18) ≥ 62.
- [backlands420, Erdős #80 and #600](https://github.com/backlands420/erdos-80-books-frontier) (24 Dec) — recomputes the rows n = 12 to 15 with DRAT certificates, reports that all 37 values shared with my tables agree, and adds five new ones.
- [Jamar Johnson, Erdős #642](https://github.com/alchemist2014/left-to-solve-research/blob/HEAD/research/2026-12-12/erdos-graphs/orders/ORDERS.md) (12 Dec) — credits my order-13 maximum and uniqueness result and my peeling and degree-three extension arguments in the work that extends A400041 to order 18.
- [erangeles, Erdős Problems pull request #732](https://github.com/teorth/erdosproblems/pull/732) (merged 9 Dec) — rebuilt my Lean proof package for Erdős #210 and linked it in the community database.
- [ProofXiv, Erdős #272](https://proofxiv.org/problems/erdos-problem-272-erdos-272) — its 16 December literature summary references my exact small values and analysis of families with no common element.

**Research indexing:** The [GigaLean directory](https://github.com/ricfulop/mit-cba-gigalean/blob/27e89ed942ae48e081eeaa76419536e24804673b/directory/by-repo/alpalbayrak91-boop__erdos-kucuk-degerler.md) indexes AlpLab's public Lean material, including 465 formal proof files in the Erdős Small Values repository at its pinned snapshot. The entries are automatically indexed from public repositories.

## Recent public research and software updates — late December 2026

- **Erdős #585:** [merged witness and verifier package](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler/pull/111) contains 95 graph witnesses across all 72 orders from 12 to 83. It reports improvements to 59 previously tabulated lower bounds, including a(83) ≥ 386; these are lower bounds rather than exact values.
- **Spectral graph theory:** [Kemeny versus spectral-gap Braess census](https://github.com/alpalbayrak91-boop/spectral-braess-trees/pull/22) provides an order-15 counterexample with a rational witness and Sturm-chain verifier, where adding a chord increases both the Kemeny constant and the normalized-Laplacian spectral gap.
- **ProofGate:** [streaming LRAT/BLRAT certificate verification](https://github.com/alpalbayrak91-boop/proofgate/pull/219) adds support for compressed CNF/proof files, a CakeML-backed verification path and structured audit output.

## Selected new formal mathematics

- [Erdős #141](https://github.com/alpalbayrak91-boop/erdos141-palomar): consecutive-prime arithmetic progressions of lengths 3–10, with a 93-digit witness and explicit certificates.
- [Erdős #21 and #573](https://github.com/alpalbayrak91-boop/erdos21-573-palomar): formalizations of two known extremal combinatorics bounds.
- [Voronovskaja–Bernstein](https://github.com/alpalbayrak91-boop/voronovskaja-bernstein-palomar) and [Green #22](https://github.com/alpalbayrak91-boop/green22-lower-nine-palomar): additional standalone Lean proof packages.

These are formalizations of known results; registry acceptance and upstream merges are separate statuses. See the detailed verification notes below.

## Research outputs — 36 Zenodo records

**30 preprints, 2 technical notes, 3 software packages and 1 dataset.** The links below lead to the latest versions checked on 1 January 2027. Each Zenodo record includes its version history.

### Publications and research archives

The contribution classes distinguish broad theoretical results, external reuse, specialist/partial/finite results, empirical methodology, and research resources. They are editorial descriptions of scope and evidence, not journal rankings.

| Research output | Reported contribution | Contribution class and scientific significance | Latest Zenodo version · Code and data |
|---|---|---|---|
| **Consecutive even cycle lengths through an edge** | Gives a family of 3-connected cubic graphs that rules out a linear lower bound on the longest run of consecutive even cycle lengths through an edge. | *Specialist theorem.* **Extremal graph theory.** | [v1.1.0, 26 Dec 2026](https://doi.org/10.5281/zenodo.25865031) |
| **What Fold Assignments Can Reveal About StratifiedGroupKFold** | Corrects the initial note, withdraws the seed-invariant detection and independence-based significance claims, and reports exact/finite fold-assignment comparisons and inverse-permutation adaptation. | *Methodology.* **Evaluation of machine learning models.** | [v1.0.1, 1 Jan 2027](https://doi.org/10.5281/zenodo.25865856) |
| **Cycle lengths in cubic X-ladders** | Studies which cycle lengths occur in 2-connected cubic X-ladders and includes Lean 4 formalizations. | *Core theory.* **Structural graph theory.** | [v1.0.0, 31 Dec 2026](https://doi.org/10.5281/zenodo.25855616) |
| **Youth NEET rates and GDP per capita** | Compares Türkiye with 20 other economies and examines the limits of inference when only one country receives the treatment. | *Empirical reanalysis.* **Reproducible econometrics.** | [v2.1.2, 27 Dec 2026](https://doi.org/10.5281/zenodo.25844925) |
| **Why a Square Pyramid Breaks the Macbeath-Point Asymmetry Conjecture: An Elementary Explanation of AIM Problem 565** | Explains Kaiwen Jin's known square-pyramid counterexample to the Macbeath-point asymmetry conjecture with elementary exact coordinates, and extends the calculation to pyramids over cubes in dimensions at least 3. | *Exposition & extension.* **Convex geometry.** | [v1.1.0, 27 Dec 2026](https://doi.org/10.5281/zenodo.25697530) |
| **Three admissible cycles in graphs of minimum degree three and girth at least nine** | Gives a computer-free proof for minimum degree at least 3 and girth at least 9, plus cut reductions for remaining girths 5–8; the general question remains open. | *Core theory.* **Graph theory.** | [v1.2.0, 1 Jan 2027](https://doi.org/10.5281/zenodo.25869453) |
| **An explicit threshold for Sundaram's conjecture and strict minima on long rows** | Proposes a sufficient threshold of 10^10 for all shapes, strict identity minima for long rows and a wider signed column strip. Eight Lean lemmas cover parts of the arithmetic, not the complete argument; independent review remains necessary. | *Core theory.* **Representation theory of symmetric groups.** | [v3.0.0, 1 Jan 2027](https://doi.org/10.5281/zenodo.25865833) |
| **A sharp spectral threshold for global convergence of recurrent divisive normalization** | Finds a condition on the connection matrix under which a divisive normalization circuit always settles to one fixed point, in any dimension, and shows that the constant is the best possible. Parts of the proof are checked in Lean 4. | *Core theory.* **Theoretical neuroscience.** | [v2.1.0, 26 Dec 2026](https://doi.org/10.5281/zenodo.25857238) |
| **Quadratic star-stability for 3-graphs without generalized 4-cycles (Erdős Problem #643, t = 3)** | Pure-Init Lean 4 formalization of Füredi's 1984 bound, block-design erratum, conditional `K = 7` closure, and dual-pivot `K*` sandwich bounds (`v5.0.0`). The general problem stays open. | *Partial structural result.* **Extremal hypergraph theory, Lean 4.** | [v5.0.0, 27 Dec 2026](https://doi.org/10.5281/zenodo.25801771) · [v3.0.0](https://doi.org/10.5281/zenodo.25638395) · [all versions](https://doi.org/10.5281/zenodo.25613138) |
| **Parity-preserving C-reducibility for planar Vizing's conjecture (Δ = 6)** | C++ certificate generators and separate verifiers for reducible configurations in a minimal counterexample. It covers specific configurations, not the whole conjecture. | *Technical certificate.* **Graph colouring.** | [v1.0.0, 25 Dec 2026](https://doi.org/10.5281/zenodo.25625141) |
| **Spurious noise-induced drift in operator-split ADI schemes** | Shows that using the same random increment in both half-steps of an ADI solver adds a drift that does not vanish under refinement, and tests schemes that avoid it. | *Methodology.* **Numerical methods for stochastic PDEs.** | [v1.0.0, 25 Dec 2026](https://doi.org/10.5281/zenodo.25627301) |
| **Power-TRACE on the PERM four-tissue benchmark** | A commentary with a full benchmark of the Power-TRACE and Power-Seek methods on four lineage-barcoded single-cell datasets. | *Methodology.* **Single-cell biology.** | [v1.0.0, 25 Dec 2026](https://doi.org/10.5281/zenodo.25635439) |
| **ogham-audit: early medieval Ogham stone inscriptions** | A Python package and methods note that tests three quantitative questions about Ogham inscriptions on an open corpus and 3D stone scans. | *Research software.* **Historical inscriptions, research software.** | [v0.1.2, 25 Dec 2026](https://doi.org/10.5281/zenodo.25640929) · [Repository](https://github.com/alpalbayrak91-boop/ogham-audit) |
| **An inequality for families with arithmetic-progression intersections and a large common core** | Proves #𝔹 ≤ 1 + #Y(𝔹) + #ntp(𝔹) when the common core has at least two points, classifies the equality cases (singletons, corners, crowned fans) and shows the hypothesis is sharp. | *Partial structural result.* **A step in an approach to Erdős Problem #272.** The Lean 4 project covers the large-common-core case. | [v2.2, 27 Dec 2026](https://doi.org/10.5281/zenodo.25863141) · [all versions](https://doi.org/10.5281/zenodo.25132054) · Lean files and logs in record |
| **A two-leaf deficiency inequality for families with arithmetic-progression intersections: the closed cases #𝒢 ≤ 2 and #𝔹 ≤ 4** | Reduces the deficiency inequality for two-leaf families to an integer potential Ψ⁺ ≥ 0 (step (E)) and proves it when #𝒢 ≤ 2 and when #𝔹 ≤ 4, together with a star lemma refining Yang's crooked-member bound. Gives a legal triple with Ψ⁺ = 0 at #𝔹 = 5, #𝒢 = 4 and records approaches that fail, with counterexamples. Version 2 adds the short-intersection case (Theorem K), the reduction of step (E) to linear families when the core is a member, and Lean files for both. | *Partial structural result.* **Partial progress on Erdős Problem #272.** Lean 4 formalization (four files); the region #𝔹 ≥ 5, #𝒢 ≥ 3 remains open. | [v2, 17 Dec 2026](https://doi.org/10.5281/zenodo.25345622) · [all versions](https://doi.org/10.5281/zenodo.25136184) · Lean files, scripts and logs in record |
| **Reproducing published analyses of three open multi-site psychology datasets, and a duplicated-item defect in a public empathizing–systemizing data file** | Recomputes ManyBabies 1, PSACR-001 and the pooled replication-market data with independent code. The ManyBabies 1 code uses a between-groups variance for a within-infant effect (heterogeneity more than triples with the usual variance); a PSACR-001 discrepancy is traced to a risk-ratio conversion; in the Open-Source Psychometrics EQSQ file the empathizing columns duplicate the systemizing columns. | *Empirical reanalysis.* **Computational reproducibility and data integrity.** Reanalysis of public data; no new experiments. | [v5, 25 Dec 2026](https://doi.org/10.5281/zenodo.25626395) · reproduction package in record |
| **ER5 ring neurons contact EL neurons far more strongly than EPG compass neurons** | Across four connectomes (hemibrain, FlyWire, MaleCNS, BANC), ER5 neurons supply 6–14% of an EL neuron's input but 0.4–2.4% of an EPG neuron's (82 of 83 ER5 cells prefer EL). Version 4 adds membrane-contact and arbor-overlap controls: how much of the preference follows from where the neurites lie depends on the spatial scale of the overlap measure. | *Empirical quantification.* **Quantification of a known qualitative observation** (Hulse et al. 2021) across four animals with baselines; anatomical only, no claim about sleep. | [v4.1, 20 Dec 2026](https://doi.org/10.5281/zenodo.25454247) · [v4.0, 11 Dec 2026](https://doi.org/10.5281/zenodo.25104924) · [all versions](https://doi.org/10.5281/zenodo.25047106) |
| **Axonal path-length dispersion among sibling synapses of cortical interneurons follows their spatial spread** | In the MICrONS volume, sibling synapses of basket interneurons differ about half as much in axonal path length as those of distal-targeting interneurons (ratio 1.99); after accounting for spatial spread the difference disappears (0.98, 95% CI 0.92–1.03). Version 4 confirms this in the census column data with expert labels, distances along the target dendrite and a radius-dependent model velocity. | *Controlled negative result.* **Controlled negative result.** No evidence for class-specific delay equalization; delays are model conversions, not measurements. | [v4, 11 Dec 2026](https://doi.org/10.5281/zenodo.25104932) · [all versions](https://doi.org/10.5281/zenodo.25047233) |
| **Subclass composition and within-subclass differences in layer-5 input resistance across human, macaque and mouse cortex** | Reanalysis of public Patch-seq data separates subclass composition from within-subclass differences (human L5 IT donor mean 39.9 MΩ above macaque, 95% interval 3.3–72.7). Version 2 adds exploratory same-cell morphology analyses; cells deeper below the slice surface have larger reconstructed area and lower input resistance, consistent with truncation by slicing. | *Exploratory reanalysis.* **Exploratory comparative neurophysiology.** Cohort-dependent estimates; the macaque morphology subset is small (9 cells). | [v2.1, 20 Dec 2026](https://doi.org/10.5281/zenodo.25442242) · [v2.0, 11 Dec 2026](https://doi.org/10.5281/zenodo.25104866) · [all versions](https://doi.org/10.5281/zenodo.24984721) |
| **Descending cholinergic pathways reach ascending neurons through disproportionately GABAergic interneurons** | Controlled two-connectome analysis reports a residual 6–8 percentage-point excess of GABAergic relay input specific to descending pathways onto ascending neurons after target-baseline adjustment. Version 3 adds compartment, lineage-label, hemilineage and matched-cell-type analyses; the excess sits in dendritic input and largely disappears over three-synapse paths. | *Empirical reanalysis.* **Connectome-based evidence, not direct functional proof of gating.** Robust in male data; weaker in female data at the stricter threshold of 10. | [v3, 11 Dec 2026](https://doi.org/10.5281/zenodo.25104956) · [all versions](https://doi.org/10.5281/zenodo.24945667) |
| **An endpoint dichotomy for Erdős Problem #272 and a rank bound for non-starred families with short intersections** | Reports a four-branch reduction and proves that a non-starred family with all pairwise intersections of size at most five has size at most `C(N,2)+1`. Version 4 proves Branch 2 completely (two gaps in the earlier condensed argument repaired); Branch 1 with long intersections remains open. Version 5 adds the deficiency form #F ≤ #U(F)+1 and a Lean formalization of the short-intersection case. | *Externally reused result.* **Partial structural progress.** Forces long intersections in non-starred families of size B(N); does not settle the unrestricted conjecture. | [v5, 17 Dec 2026](https://doi.org/10.5281/zenodo.25345599) · [v4.1](https://doi.org/10.5281/zenodo.25113895) · [v3](https://doi.org/10.5281/zenodo.24945214) · scripts, logs and Lean files in record |
| **The values t(13)=82, t(14)=95 and t(15)=109 in Erdős Problem #272** | Reports `t(N) = C(N,2) + floor((N−1)/4) + 1` for `N = 13, 14, 15`. Version 3 is unconditional: a colouring certificate bounds starred families, and a signed-incidence quadratic form reduces the nonstarred cases to finite searches. Source, logs, checksums and replay scripts are public; see Section 5 for the precise rerun scope. J. Bie obtained `t(14)=95` independently one day earlier ([Bie's preprint](https://doi.org/10.5281/zenodo.24877040)). | *Externally reused result.* **Exact finite cases.** Extends the reported exact range through N = 15; the unrestricted conjecture is not settled by this paper. | [v3, 6 Dec 2026](https://doi.org/10.5281/zenodo.24894954) · [v1](https://doi.org/10.5281/zenodo.24892841) · [reproducibility archive](https://zenodo.org/records/24894954) |
| **A computer-free proof of the staircase defect-one inequality in Erdős Problem #272** | Gives an analytic proof of Yang's inequality `D(S) − P(S) ≤ 1`, with equality exactly for the full square staircase families of sizes 2, 4 and 6. Also derives structural restrictions for extremal starred families and a sharp degree bound for points outside the common intersection, including the one-unit improvement when the complementary set is absent. | *Externally cited result.* **Structural and proof simplification.** Removes the computational step from Yang's starred-family proof, not a proof of the unrestricted conjecture. | [v3, 6 Dec 2026](https://doi.org/10.5281/zenodo.24899950) · code and checks in record |
| **Boolean intervals in the Bruhat order of S_n for n ≤ 8** | Enumerates Boolean intervals by dimension for `n ≤ 8` (29,757,420 total at n = 8), reports maximum dimensions matching Klein's bound in this range and counts non-Boolean intervals with the same rank sizes. Multiple programs cross-check the census. | *Finite census.* **Finite enumerative combinatorics.** Supplies reproducible tables and sharp examples in the stated range, not an extension of Klein's general upper bound. | [v1, 6 Dec 2026](https://doi.org/10.5281/zenodo.24899231) · code and data in record |
| **Homotopy type and Euler characteristic of the complex of arithmetic progressions in a punctured interval** | Derives formulas for the reduced Euler characteristic in terms of summatory Mertens functions (with one- and two-puncture special cases; first positive central-puncture value at N = 20,893 and six sign changes below 60,000) and in version 2 extends the analysis to the homotopy type of the complex. | *Specialist theorem.* **Combinatorial topology and arithmetic.** Connects arithmetic-progression posets to Möbius/Mertens sums and homotopy structure; asymptotic sign-change questions remain open. | [v2, 19 Dec 2026](https://doi.org/10.5281/zenodo.25423413) · [v1, 6 Dec 2026](https://doi.org/10.5281/zenodo.24898944) · [all versions](https://doi.org/10.5281/zenodo.24898943) |
| **The exact value e(19,10) = 129 in Erdős Problem #600** | Reports a 19-vertex, 128-edge witness and upper-bound certificate; v1.2 provides additional dual DRAT/LRAT verification materials. | *Finite certified result.* **Certificate-backed finite extremal result.** Extends exact knowledge for r = 10, not the general asymptotic problem. | [v1.2, 28 Dec 2026](https://doi.org/10.5281/zenodo.25870202) · CNF, DRAT, witness, logs and checksums in record |
| **The value t(13) = 82 in Erdős Problem #272 and families with no common element** | Exhaustive search with two separately written programs gives `t(13) = 82`, and the maximum size of a family with no common element is `C(N,2) + 1` for `3 ≤ N ≤ 13`. For every `N`, each element of such a family lies in at most `C(N,2)` members (proved in the note, using two lemmas of Z. Yang). The earlier search produces no proof certificate; see the 6 December follow-up above for the reported N = 14 and 15 results. | *Externally cited result.* **Earlier exact case and a general structural bound.** Recorded in [OEIS A401861](https://oeis.org/A401861) (approved 4 Dec 2026); followed by the N = 14 and 15 and computer-free staircase preprints above. | [v1.0, 3 Dec 2026](https://doi.org/10.5281/zenodo.24780738) · code and logs in the record · [Lean 4 proofs](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler/tree/main/formal/erdos272) of the lower bound `t(13) ≥ 82`, of the `C(N,2) + 1` construction and of the degree bound (compiled in CI against the formal-conjectures definitions; the upper bounds are not formalized) |
| **Graphs without cycles of length divisible by four are far from cubic** | **Version 3.3 (1 January 2027)** retains the sharp general 2-connected bound `n ≤ 4t − 3` (exact for `t ≥ 4`) and the computer-free `n ≤ 5t − 7` bound, and adds sharp subcubic bounds `n ≤ 3t` for even `t ≥ 4`, `n ≤ 3t + 2` for odd `t ≥ 5`. The sharp bounds involve computer-assisted arguments. Earlier results include exact connected subcubic edge counts and equality classifications. | *Core theory.* **Sharp structural extremal theorems.** Quantifies how far mod-4-cycle-free graphs must be from cubic, with an equality classification. | [v3.3, 1 Jan 2027](https://doi.org/10.5281/zenodo.25865304) · [v3.2, 19 Dec 2026](https://doi.org/10.5281/zenodo.25422221) · [v3.1, 18 Dec 2026](https://doi.org/10.5281/zenodo.25391143) · [v2.0, 17 Dec 2026](https://doi.org/10.5281/zenodo.25335467) · [v1.3, 4 Dec 2026](https://doi.org/10.5281/zenodo.24806973) · [All versions](https://doi.org/10.5281/zenodo.24741650) |
| **Vertex-replacement constructions avoiding power-of-two cycles** | An explicit cubic graph establishes the upper bound `f(6) ≤ 8,514` in the Erdős–Gyárfás setting, with gadget and obstruction results. This is a finite upper-bound construction, not a resolution of the full conjecture. **Superseded for cubic graphs:** on 15 December 2026 Julian Brooks reported 8,490 vertices (see the citations section). | *Externally reused construction.* **Finite extremal construction.** Improves the previously reported upper bounds for avoiding cycles of lengths 4, 8, 16, 32 and 64; the construction and gadget obstructions inform further searches, not the full conjecture. | [v1.2, 2 Dec 2026](https://doi.org/10.5281/zenodo.24735880) · [Repository](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler/tree/main/adaylar/s5_erdos_gyarfas_f6_8538) |
| **Small values and explicit constructions for Erdős Problem #585** | Exact values for orders 11–14, bounds for order 15, and explicit constructions for graphs without two edge-disjoint cycles on the same vertex set. Version 1.1 reports an infinite-family construction and a linear lower bound. | *Externally reused result.* **Certified finite extremal results and reusable constructions.** Supplies exact small orders, explicit certificates and new lower-bound families; the known asymptotic scale is not improved. | [v1.1, 2 Dec 2026](https://doi.org/10.5281/zenodo.24736092) · [Repository](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler/tree/main/papers/e585) |
| **Average-mixing Braess chords in trees** | A complete census up to order 15 and a twin-arm theorem for average transfer in continuous-time quantum walks. | *Specialist theorem.* **Spectral graph theory and quantum transport.** Links a large chord census with analytical twin/twin-arm criteria, offering a mechanism for when added edges fail to improve long-time transfer. | [v1.0, 2 Dec 2026](https://doi.org/10.5281/zenodo.24736200) · [Repository](https://github.com/alpalbayrak91-boop/spectral-braess-trees/tree/main/amb_chords) |
| **Synchronizability Braess Paradox on Trees** | A computational census up to order 17, including alkane carbon skeletons, with code, data and algebraic certificates. Version 1.1 proves the asymptotic amplification ratio for forked spiders (Theorem 4.3, computer-assisted constants). | *Specialist theorem.* **Network dynamics and spectral graph theory.** Combines a large census with a proved asymptotic amplification mechanism; the alkane-skeleton results concern graph models, not experimental chemistry. | [v1.1, 2 Dec 2026](https://doi.org/10.5281/zenodo.24741215) · [Repository](https://github.com/alpalbayrak91-boop/spectral-braess-trees) |
| **An independent exclusion of weight 234 on 23 × 24** | An independent computational upper bound `z(23,24;3,3) ≤ 233`. A stronger bound appeared shortly beforehand; no priority or record claim is made. | *Independent corroboration.* **Independent computational corroboration.** Provides a different derivation of the exclusion of weight 234, including checked SAT proofs for the final step; the numerical bound has been superseded. | [v1.1, 2 Dec 2026](https://doi.org/10.5281/zenodo.24734930) · [Repository](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler/tree/main/adaylar/s6_zarankiewicz_23x24_233) |
| **Erdős small-value data, solvers and Lean proofs** (research data/code archive) | Exact small-value data and explicit witnesses for Erdős #600, #642, #934 and #983; solvers and Lean 4 proofs, including an audit distinguishing OEIS A032766 from A380408. | *Research resource.* **Research reproducibility.** Public witnesses, solvers and Lean proofs enable independent checks and reuse of the underlying mathematical results. | [v1.1.0, 25 Nov 2026](https://doi.org/10.5281/zenodo.24729216) · [All versions](https://doi.org/10.5281/zenodo.24457109) · [Original v1.0.0](https://doi.org/10.5281/zenodo.24457110) |
| **risky-choice-compact-formula: compact closed-form models of aggregate risky choice** (research software) | An 8-parameter closed-form formula, and a 12-parameter second one, for the share of choices of option B in binary risky-choice problems (choices13k, transfer to CPC18). Test error on choices13k is about 14 percent higher than the machine-learning model BEAST-GB (0.00964 against 0.00843), which is therefore more accurate; the aim is a model with few, readable parameters. | *Research software.* **Behavioural modelling, technical note.** Not peer reviewed. | [v1.0.0, 12 Dec 2026](https://doi.org/10.5281/zenodo.25130729) · [all versions](https://doi.org/10.5281/zenodo.25130728) · [Repository](https://github.com/alpalbayrak91-boop/risky-choice-compact-formula) |
| **AlpLab Open Archive of AI-Assisted Integer Sequence Candidates & Salted Priority Commitments** (research data/code archive) | Audited candidate integer sequences, deterministic Python verifiers (MIT), and SHA-256 priority commitments (CC-BY-4.0), kept distinct from approved OEIS entries and never bulk-submitted. | *Research resource.* **Research data and reproducibility.** Enables independent checks and transparent attribution ahead of human-curated submission. | [v1.0.0, 20 Dec 2026](https://doi.org/10.5281/zenodo.25528373) · [all versions](https://doi.org/10.5281/zenodo.25528372) · [Zenodo archive](https://doi.org/10.5281/zenodo.25528373) |

All Zenodo records in one place: [search by ORCID](https://zenodo.org/search?q=metadata.creators.person_or_org.identifiers.identifier%3A%220009-0008-9737-4477%22&sort=newest) · [ORCID 0009-0008-9737-4477](https://orcid.org/0009-0008-9737-4477).

Earlier version histories: [Erdős #272 (t(13) note)](https://doi.org/10.5281/zenodo.24780737) · [Mod-4 cycle-free graphs](https://doi.org/10.5281/zenodo.24741650) · [Erdős–Gyárfás](https://doi.org/10.5281/zenodo.24734250) · [Erdős #585](https://doi.org/10.5281/zenodo.24729897) · [Braess on trees](https://doi.org/10.5281/zenodo.24728791) · [Zarankiewicz](https://doi.org/10.5281/zenodo.24734360).

For context, earlier reported Erdős–Gyárfás upper bounds include 8,660 (Pillon) and 8,644 (de Vallibus); references and scope are given in the corresponding preprint. For Zarankiewicz, see [J. Davies's results](https://github.com/jasondavies/zarankiewicz-numbers), which now give the exact values `z(23,24;3,3) = 230` and `z(24,24;3,3) = 240`.

## Contributions to open mathematics

### Open Math OS — approved research team

My research team **AlpLab Formal Math** was approved on the Open Math OS platform. The platform provides approved teams with sponsored access to open-model inference and scientific computing. Our team has access to **up to approximately USD 2,000 per month in API usage credits**, subject to platform quotas and availability.

### Google DeepMind — Formal Conjectures

As of **1 January 2027**: **14 merged and 9 open pull requests**. Ten merged PRs integrate AlpLab's own AI-assisted standalone Lean 4 formalizations (covering 12 declaration links across nine Palomar proof records). The workflow is to formalize a mathematical result, submit the proof package for mechanical verification to [Palomar](https://palomar-registry.org), and integrate the registered proof into Formal Conjectures through its `formal_proof` annotation. This is the upstream project's prescribed integration route for research proofs ([linter PR #7631](https://github.com/google-deepmind/formal-conjectures/pull/7631)). The remaining merged PRs add formal statements with proved supporting lemmas (#8289) and correct documentation and references (#9402, #10289, #11712). These contributions formalize known mathematics.

| Pull request | Contribution | Status |
|---|---|---|
| [#8289](https://github.com/google-deepmind/formal-conjectures/pull/8289) | Erdős #117 — formal statements and proved supporting lemmas on abelian subgroup covers | Merged 15 Dec |
| [#8295](https://github.com/google-deepmind/formal-conjectures/pull/8295) | Erdős #642 — cycle-chord bounds and exact small values through n = 5 | Reviewer-approved |
| [#8324](https://github.com/google-deepmind/formal-conjectures/pull/8324) | Erdős #954 — strict monotonicity and lower bound for Rosen's sequence | Reviewer-approved |
| [#8678](https://github.com/google-deepmind/formal-conjectures/pull/8678) | Erdős #173 — equilateral exception via half-open strip colouring | Reviewer-approved |
| [#8772](https://github.com/google-deepmind/formal-conjectures/pull/8772) | Erdős #945 — equivalence of two formulations | Reviewer-approved |
| [#8808](https://github.com/google-deepmind/formal-conjectures/pull/8808) | Weakly first-countable topology — Arens space counterexample | Reviewer-approved |
| [#8916](https://github.com/google-deepmind/formal-conjectures/pull/8916) | Erdős #64 — extremal context and four-vertex lemma (revised citations and scope) | Reviewer-approved after revision |
| [#8917](https://github.com/google-deepmind/formal-conjectures/pull/8917) | Erdős #272 — general bounds and exact small values through N = 3 (revised attribution and scope) | Reviewer-approved after revision |
| [#8953](https://github.com/google-deepmind/formal-conjectures/pull/8953) | Group theory — two reusable modules on 8-torsion involutions and 2-primary torsion | Reviewer-approved |
| [#8956](https://github.com/google-deepmind/formal-conjectures/pull/8956) | Erdős #709 — formal proof of Erdős–Surányi's square-root upper bound by straddle peeling | Reviewer-approved |
| [#9284](https://github.com/google-deepmind/formal-conjectures/pull/9284) | Erdős #210 — Lean 4 formalization of `f(7) = 3` ([Palomar proof](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000042)) | **Merged, 9 Dec 2026** |
| [#9290](https://github.com/google-deepmind/formal-conjectures/pull/9290) | Erdős #395 — Lean 4 formalization of sharpness of the 1/n bound ([Palomar proof](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000050)) | **Merged, 9 Dec 2026** |
| [#9308](https://github.com/google-deepmind/formal-conjectures/pull/9308) | Erdős #395 — Lean 4 formalization of the radius-one counterexample ([Palomar proof](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000050)) | **Merged, 9 Dec 2026** |
| [#9309](https://github.com/google-deepmind/formal-conjectures/pull/9309) | Erdős #210 — Lean 4 formalization of three declarations, including the Kelly–Moser lower bound ([Palomar proof](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000062)) | **Merged, 9 Dec 2026** |
| [#9310](https://github.com/google-deepmind/formal-conjectures/pull/9310) | Manickam–Miklós–Singhi — Lean 4 formalization of the known quadratic-range theorem ([Palomar proof](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-05-000077)) | **Merged, 9 Dec 2026** |
| [#9331](https://github.com/google-deepmind/formal-conjectures/pull/9331) | Erdős #482 — Lean 4 formalization of Stoll's explicit construction ([Palomar proof](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-06-000005)) | **Merged, 9 Dec 2026** |
| [#9402](https://github.com/google-deepmind/formal-conjectures/pull/9402) | Erdős #138 — documentation correction to Berlekamp's van der Waerden bound | **Merged, 13 Dec 2026** |
| [#10288](https://github.com/google-deepmind/formal-conjectures/pull/10288) | Erdős #573 — Lean 4 formalization of the C₄/C₅-free upper bound ([Palomar proof](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-11-000003&version=1)) | **Merged, 13 Dec 2026** |
| [#10289](https://github.com/google-deepmind/formal-conjectures/pull/10289) | Erdős #69 — status and literature reference to Tao–Teräväinen | **Merged, 26 Dec 2026** |
| [#10844](https://github.com/google-deepmind/formal-conjectures/pull/10844) | Erdős #934 — Lean 4 formalization of the known `t = 2` bound, sharp for even maximum degree ([Palomar proof](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000020&version=1)) | **Merged, 19 Dec 2026 (UTC)** |
| [#10845](https://github.com/google-deepmind/formal-conjectures/pull/10845) | Erdős #1198 — Lean 4 formalization of Smith’s 1995 counterexample ([Palomar proof](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000037&version=1)) | **Merged, 19 Dec 2026 (UTC)** |
| [#10895](https://github.com/google-deepmind/formal-conjectures/pull/10895) | Erdős #633 — Lean 4 formalization of Soifer's simili-cuttability theorem ([Palomar proof](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000077&version=1)) | **Merged, 21 Dec 2026 (UTC)** |
| [#11712](https://github.com/google-deepmind/formal-conjectures/pull/11712) | Erdős #21 — literature citation for the claimed lower bounds of [Si26] | **Merged, 28 Dec 2026** |

[Live list of submissions](https://github.com/google-deepmind/formal-conjectures/pulls?q=is%3Apr+author%3Aalpalbayrak91-boop). The reviews include mathematical checks against cited sources and proof arguments. The individual pull requests provide review histories; the Palomar records linked in the table provide the standalone proof packages and verification details. For these formalizations, the upstream declaration retains its `sorry` placeholder by design, with the checked proof stored in a separate registered package.

Selected external proof repositories: [Erdős #210](https://github.com/alpalbayrak91-boop/erdos210-palomar) · [Erdős #395](https://github.com/alpalbayrak91-boop/erdos395-palomar) · [MMS quadratic range](https://github.com/alpalbayrak91-boop/mms-quadratic-palomar) · [Erdős #482](https://github.com/alpalbayrak91-boop/erdos482-stoll-palomar) · [OEIS formalizations](https://github.com/alpalbayrak91-boop/fc-oeis-palomar). All nine linked proof packages identify Alp Albayrak as author and maintainer.

### Erdős Problems community database

| Contribution | Status |
|---|---|
| [PR #560](https://github.com/teorth/erdosproblems/pull/560) — OEIS links for #643 (t = 2) and #1146 | **Merged, 29 Nov 2026** |
| [PR #629](https://github.com/teorth/erdosproblems/pull/629) — link #600 to OEIS A400028 | **Merged, 5 Dec 2026** |
| [Issue #563](https://github.com/teorth/erdosproblems/issues/563) — computed small values for #585 | Open |
| [Issue #630](https://github.com/teorth/erdosproblems/issues/630) — computed small values for #643 (t = 3); [independently checked by `gorkemio`](https://github.com/teorth/erdosproblems/issues/630#issuecomment-7772269654), with DRAT certificates for n = 7 and 8 | Open |
| [PR #727](https://github.com/teorth/erdosproblems/pull/727) — links #585 to OEIS A402994, credits my computations in #563, and independently checks n = 4–8 | Merged 9 December 2026; submitted by `Deldor14`, not by me. [A402994 is linked on the problem page](https://www.erdosproblems.com/585). |

### Other open-source projects

| Pull request | Contribution | Status |
|---|---|---|
| [optuna #7048](https://github.com/optuna/optuna/pull/7048) | Categorical prior smoothing for weighted counts | Open |
| [nibabel #1704](https://github.com/nipy/nibabel/pull/1704) | `affines.obliquity` takes the maximum over the wrong axis | Open |
| [umap #1427](https://github.com/lmcinnes/umap/pull/1427) | `gaussian_energy_grad` changes its inputs and drops gradient signs | Open |
| [pint #2680](https://github.com/hgrecco/pint/pull/2680) | `np.isin` ignores unit conversion on scaled dimensionless quantities | Open |
| [Lean REPL #186](https://github.com/leanprover-community/repl/pull/186) | Reports kernel-level `sorryAx`, with an optional strict mode | Open |
| [awesome-lean-programming #17](https://github.com/saviorand/awesome-lean-programming/pull/17) | Adds proofgate-lean to the list | **Merged, 25 Dec 2026** |

### Reports other people turned into fixes

I reported the bug; someone else wrote the pull request and credited the report.

| Report | Fix | Status |
|---|---|---|
| [pymoo #847](https://github.com/the-dual-space/pymoo/issues/847) — `RMetric` ignored `delta` when trimming the reference front | [PR #850](https://github.com/the-dual-space/pymoo/pull/850) by the maintainer, `blankjul`, with a test based on my reproduction | **Merged, 27 Dec 2026** |
| [ProofNet issue #4](https://github.com/augustepoiroux/RLMEval/issues/4) — eight reported benchmark label or reference-formalization errors | [Maintainer response](https://github.com/augustepoiroux/RLMEval/issues/4#issuecomment-8261611948); [ProofNetVerif v1.1](https://huggingface.co/datasets/PAug/ProofNetVerif/tree/v1.1) and [ProofNetSharp v1.1](https://huggingface.co/datasets/PAug/ProofNetSharp/tree/v1.1) | **Accepted and corrected, 31 Dec 2026** |
| [python-igraph #919](https://github.com/igraph/python-igraph/issues/919) — `Graph.Formula` reversed right-hand `+` arrowheads | [PR #925](https://github.com/igraph/python-igraph/pull/925) by `Sense-Uesugi` | Open |

### Accessibility design contributions

- [NowCaption #24](https://github.com/Techlm77/NowCaption/issues/24) — proposed a non-jumping unread-caption counter and jump-to-end control for Deaf and hard-of-hearing readers; implemented by the maintainer in [v1.2.35](https://github.com/Techlm77/NowCaption/releases/tag/v1.2.35) on 30 December 2026 and included in [v1.2.36](https://github.com/Techlm77/NowCaption/releases/tag/v1.2.36), including screen-reader announcements without stealing focus. Line bookmarking remains a separate proposed enhancement.
- [Rylo Translate #265](https://github.com/sign/translate/pull/265) — proposed locale-based language preferences and regional sign-language suggestions, including Turkish Sign Language. Open pull request (not merged).

### On-Line Encyclopedia of Integer Sequences (OEIS)

#### Sequences I authored

The following entries have OEIS status `approved`. The keyword on A400042 is shown separately because it concerns editorial review of the content.

- **[A400028](https://oeis.org/A400028)** — published sequence associated with Erdős #600 (r = 2), 30 November 2026. Terms a(15)–a(25) were added by Seiichi Manyama on 17 December 2026.
- **[A400041](https://oeis.org/A400041)** — published sequence associated with Erdős #642, 4 December 2026. Terms a(14)–a(18) were added by Jamar Johnson on 12 December 2026.
- **[A402994](https://oeis.org/A402994)** — published 7 December 2026 (editor Sean A. Irvine); maximum number of edges in an n-vertex graph without two edge-disjoint cycles on the same vertex set (Erdős #585), with values through n = 14. Independently reproduced for n ≤ 14 and extended to a(15) = 48, a(16) = 53 by `aiyoto-myth` (15 December 2026), and extended to a(17) = 58 by Pan Arabica Systems / `@PanoramicaSystems` (23 December 2026). See [preprint](https://doi.org/10.5281/zenodo.24736092), [issue #563](https://github.com/teorth/erdosproblems/issues/563), and [third-party PR #727](https://github.com/teorth/erdosproblems/pull/727).
- **[A403585](https://oeis.org/A403585)** — approved sequence contributed by Alp Albayrak: number of permutations `p` of `[n]` with `p(i) + p(i+1)` squarefree for all `1 <= i < n`. Further terms were added by Sean A. Irvine on 20 December 2026.
- **[A403586](https://oeis.org/A403586)** — approved sequence contributed by Alp Albayrak: number of undirected Hamiltonian cycles on `{0, ..., n-1}` where `i` and `j` are adjacent iff `|i - j|` is a triangular number.
- **[A403588](https://oeis.org/A403588)** counts isomorphism classes of magmas with an affine operation modulo n.
- **[A400042](https://oeis.org/A400042)** (Erdős #983) has the keyword `unreviewed`. See also [A227568](https://oeis.org/A227568).
- **[A402490](https://oeis.org/A402490)** counts distinct consecutive sums for each permutation of the integers 1 through n and adds the counts over all permutations.

#### Terms I contributed to another sequence

- **[A401861](https://oeis.org/A401861)** (Erdős #272) — the sequence itself was started by Seiichi Manyama; the extension `a(13) = 82` was approved and published on **4 December 2026**, credited to Alp Albayrak. The lower bound follows from Szabó’s construction; the upper bound is obtained by exhaustive search with two separately written programs. [Research preprint](https://doi.org/10.5281/zenodo.24780738). The [6 December preprint](https://doi.org/10.5281/zenodo.24894954) reports the values at `n = 14, 15`. The OEIS page runs through `n = 15`, with `a(13)` and `a(15)` credited to Alp Albayrak and `a(14)` to Joshua Bie.
- [OEIS contributor page](https://oeis.org/wiki/User:Alp_Albayrak).

## Psychology — reproductions of open datasets

One preprint so far: [independent reproductions of published analyses of three open multi-site psychology datasets](https://doi.org/10.5281/zenodo.25626395) (ManyBabies 1, PSACR-001 and pooled replication-market data), with a data-integrity finding in a public empathizing–systemizing file. It re-analyses public data without new experiments. A related technical note, [risky-choice-compact-formula](https://doi.org/10.5281/zenodo.25130729), fits compact closed-form models to public risky-choice data and is less accurate than the best machine-learning model on the same data.

## Computational neuroscience — preprints and ongoing research

Current research explores neuromodulatory gating, cortical conduction and measurement, cross-species ion-channel scaling, and sensorimotor connectome organization. The work uses public connectomics, electrophysiology and transcriptomics datasets, with reproducible computational pipelines, falsification tests and formal mathematical checks.

**Status:** Five neuroscience preprints are publicly available on Zenodo and included in the inventory above; on 11 December 2026 the first four received new versions after an editorial review in which the central new numbers were recomputed independently and over-stated claims were removed. The ER5 paper quantifies a qualitative observation of Hulse et al. (2021); the MICrONS paper is a controlled negative result; the layer-5 Patch-seq analysis is exploratory; the descending-pathway paper is connectome evidence, not proof of function. The public [connectomics research repository](https://github.com/alpalbayrak91-boop/alplab-connectome-laws) contains the analysis pipelines, manuscripts, verification scripts and the review reports; superseded internal drafts are marked there. Formal algebraic checks do not verify empirical biological conclusions.

## Selected open-source projects

### Verification and AI-agent infrastructure

The following projects address complementary aspects of reproducibility and AI-assisted software development. See each repository for its scope, dependencies, tests and limitations.

| Project | Purpose | Resources |
|---|---|---|
| **[ProofGate](https://github.com/alpalbayrak91-boop/proofgate)** | Checks for specification changes, proof shortcuts, unsafe Python AST patterns and multi-step agent-policy violations; produces structured audit reports and cryptographic receipts. | [Release](https://github.com/alpalbayrak91-boop/proofgate/releases/latest) · [Live studio](https://alpalbayrak91-boop.github.io/proofgate/) · [Technical report](https://github.com/alpalbayrak91-boop/proofgate/blob/main/docs/PROOFGATE_PAPER.md) |
| **[Temporal GABA Memory](https://github.com/alpalbayrak91-boop/temporal-gaba-memory)** | Temporal memory, superseded-belief filtering and diversity-aware retrieval for long-horizon AI agents. | [Release](https://github.com/alpalbayrak91-boop/temporal-gaba-memory/releases/latest) · [Technical report](https://github.com/alpalbayrak91-boop/temporal-gaba-memory/blob/main/docs/PAPER.md) |
| **[LeakSpec](https://github.com/alpalbayrak91-boop/leakspec-cli)** | Audits lookahead and data leakage in time-series models, backtests and ML evaluation. | [Release](https://github.com/alpalbayrak91-boop/leakspec-cli/releases/latest) |
| **[WheelCap](https://github.com/alpalbayrak91-boop/wheelcap)** | Inspects Python wheel capabilities and source-to-package differences for supply-chain auditing. | [Release](https://github.com/alpalbayrak91-boop/wheelcap/releases/latest) |
| **[DriftWatch](https://github.com/alpalbayrak91-boop/drift-watch)** | Monitors policy, quota and API-contract changes. | [Release](https://github.com/alpalbayrak91-boop/drift-watch/releases/latest) |
| **[MolAudit-CI](https://github.com/alpalbayrak91-boop/molaudit-ci)** | Scientific benchmark audits for chemical split leakage, candidate-ranking bias, protein–ligand pose geometry, free-energy checks and grouped metric variance. | [Method reports](https://github.com/alpalbayrak91-boop/molaudit-ci#reproducible-method-reports) |
| **[Vendi AST Synth](https://github.com/alpalbayrak91-boop/alplab-vendi-ast-synth)** | Experimental work on AST synthesis, equality saturation and diversity-aware selection, including Lean companion proofs. | [Release](https://github.com/alpalbayrak91-boop/alplab-vendi-ast-synth/releases/latest) |
| **[VAIEG Merkle Guard](https://github.com/alpalbayrak91-boop/vaieg-merkle-guard)** | WebCrypto SHA-256 Merkle tree over SBOM, model and tool domains and an Ed25519 edge guard, with Lean 4 proofs. | [Repository](https://github.com/alpalbayrak91-boop/vaieg-merkle-guard) |
| **[Open-weight Canary Gate](https://github.com/alpalbayrak91-boop/openweight-canary-gate)** | Canary evaluation, tool-schema checks and architecture-aware VRAM/KV-cache planning for open-weight LLMs. | [Repository](https://github.com/alpalbayrak91-boop/openweight-canary-gate) |
| **[knownwrong](https://github.com/alpalbayrak91-boop/knownwrong)** | Database and dependency checker for silent numerical wrong-result bugs in scientific Python package releases, with runnable evidence. | [Repository](https://github.com/alpalbayrak91-boop/knownwrong) · [Live site](https://alpalbayrak91-boop.github.io/knownwrong/) |

These are research and engineering tools, not guarantees of security. A passing benchmark or a machine-checked lemma establishes only what its test or formal statement covers.

19 December 2026: **[Receipts for Jira](https://github.com/alpalbayrak91-boop/receipts-for-jira)**, a Jira Forge app written for the Codegeist 2026 hackathon. It matches the acceptance criteria of a work item to linked evidence and can block the Done transition until the check passes. It is new, and no results are claimed for it.

New in late December 2026: [proofgate-lean](https://github.com/alpalbayrak91-boop/proofgate-lean) (a pre-build check for Lean 4 files), [spohn-tropical-cert](https://github.com/alpalbayrak91-boop/spohn-tropical-cert) (a finite-time convergence certifier), [kt-intersecting-star-obstruction](https://github.com/alpalbayrak91-boop/kt-intersecting-star-obstruction), [wowii22-palomar](https://github.com/alpalbayrak91-boop/wowii22-palomar) and [erdos283-alekseyev-palomar](https://github.com/alpalbayrak91-boop/erdos283-alekseyev-palomar) (Lean 4 proof packages), [cubic-edge-cycles-mod4](https://github.com/alpalbayrak91-boop/cubic-edge-cycles-mod4) (working notes) and [alplab-notes](https://github.com/alpalbayrak91-boop/alplab-notes) (smaller works).

### Mathematical and behavioural research

| Project | Purpose |
|---|---|
| **[Erdős Small Values](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler)** | Computational extremal graph theory, small-value tables, witnesses, solvers and formal verification. [Releases](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler/releases/latest) · [WP1 Lean 4 repair ablation pre-registration](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler/tree/main/prereg/wp1_lean4_repair_ablation_v17) |
| **[Spectral Braess Trees](https://github.com/alpalbayrak91-boop/spectral-braess-trees)** | Reproducible classical and quantum Braess investigations on trees. |
| **[Risky Choice](https://github.com/alpalbayrak91-boop/risky-choice-compact-formula)** | Compact 8- and 12-parameter models of aggregate binary risky choice, with evaluation on choices13k and CPC18; a technical note, not a peer-reviewed paper. |
| **[Erdős #642 formalization](https://github.com/alpalbayrak91-boop/erdos642-ces)** · **[Green #24 formalization](https://github.com/alpalbayrak91-boop/green24-lower-hl-palomar)** | Lean formalizations of known bounds, not claims to have solved the original open problems. |

## Research standards and transparency

- **Reproducibility:** Public papers link to code, data, witnesses and/or verification procedures where available. Exact arithmetic, solver certificates, numerical experiments and formal proofs are distinguished according to their scope.
- **Formal verification:** Lean checks the stated formal theorem, not every natural-language claim in a paper or software package.
- **AI-assisted research:** I direct the research program. AI systems substantially assist with computations, proof and code drafting, manuscript preparation and verification. The papers are preprints, not peer-reviewed journal articles; AI review and deterministic checks have distinct roles.
- **Status and limitations:** Preprints, published database entries, submitted and merged contributions, and benchmark results are labelled separately. Known results are distinguished from new results, and superseded bounds are identified.

Feedback, reproducibility checks and collaboration are welcome through the relevant public repository.


## Additional Lean formalization repositories — 12 December 2026

These are formalizations of known results; repository-level proof claims and registry/upstream acceptance are separate statuses.

| Repository | Scope |
|---|---|
| [Erdős #141](https://github.com/alpalbayrak91-boop/erdos141-palomar) | Consecutive-prime arithmetic progressions of lengths 3–10, using a 93-digit witness, primality and gap certificates. |
| [Erdős #21 and #573](https://github.com/alpalbayrak91-boop/erdos21-573-palomar) | Erdős–Lovász lower bound and the upper-bound half of the Erdős–Simonovits extremal result. |
| [Voronovskaja–Bernstein](https://github.com/alpalbayrak91-boop/voronovskaja-bernstein-palomar) | Classical Voronovskaja theorem for Bernstein operators (alpha = 1). |
| [Green #22](https://github.com/alpalbayrak91-boop/green22-lower-nine-palomar) | Known lower-nine variant. |
| [Erdős #210, f(7) = 3](https://github.com/alpalbayrak91-boop/erdos210-seven-palomar) | Standalone Lean 4 proof of `erdos_210.variants.seven`; linked upstream in Formal Conjectures. |
| [Erdős #395, sharpness](https://github.com/alpalbayrak91-boop/erdos395-sharp-palomar) | Lean 4 proof that the 1/n bound is sharp (`erdos_395.variants.sharp`); linked upstream in Formal Conjectures. |

The repositories document their verification procedures.


## ProofGate independent rerun — 12 December 2026

A fresh shallow clone of public commit [`2d19ef7`](https://github.com/alpalbayrak91-boop/proofgate/commit/2d19ef79e3a9d3850d783e3e88e5add6cdd54bf3) was tested on the research VM (Python 3.11.2, pytest 7.2.1). The repository self-test reported 10/10 integration steps (63.28 ms, exit 0). Four selected test modules (`test_trajectory_difc_gate.py`, `test_ast_gate_v20_hardening.py`, `test_spec_diff_reward_hack_v3_hardened_gate.py`, `test_agent_eval_v3_hardened_gate.py`) reported 44 passed in 4.70 seconds (exit 0). Results are from selected repository-authored tests, not a full security evaluation.


## Portfolio archives

The [14 December portfolio release](https://github.com/alpalbayrak91-boop/alpalbayrak91-boop/releases/tag/research-2026-12-14) retains the earlier edition, code, data and formal proof evidence. See the current portfolio links above.

## Research Support & Acknowledgments

- **Open Math OS and the SAIR Foundation** — Thank you for providing AI inference and computational resources to the AlpLab Formal Math team.
- **Enzonic** — Thank you for providing server infrastructure and hosting for my research websites:
  - [AlpLab](https://alplab.enzonic.dev)
  - [Alp Albayrak — personal website](https://alpalbayrak.enzonic.dev)
  - [Erdős Small Values archive](https://erdos-small-values.enzonic.dev)
- **Sentry** — Thank you for sponsoring AlpLab with an open-source plan.

[Support AlpLab on GitHub Sponsors](https://github.com/sponsors/alpalbayrak91-boop). Your support would help me keep examples runnable, reproduce reported bugs and document what each check can miss. For [OEIS A402994](https://oeis.org/A402994), I share code, witness graphs and certificates. For [ProofGate](https://github.com/alpalbayrak91-boop/proofgate), I build checks that help identify when an AI-generated Lean proof changes the original statement. Financial and in-kind contributions will be transparently acknowledged in relevant publications, subject to the applicable funding terms. Research conclusions remain independent of supporters.


<details>
<summary>Personal photos</summary>

<p>
  <img src="assets/profile/casual-01.webp" width="165" alt="Alp Albayrak, casual portrait" />
  <img src="assets/profile/casual-02.webp" width="165" alt="Alp Albayrak, casual photo" />
</p>

*Personal photographs (`assets/profile/portrait.webp`, `casual-01.webp`, `casual-02.webp`) are All Rights Reserved and excluded from the repository MIT License — see [`assets/profile/NOTICE.txt`](assets/profile/NOTICE.txt).*

</details>

## How to cite

- **Zenodo papers, datasets, and software releases:** Cite the version-specific Zenodo DOI of the edition you read in [Research outputs](#research-outputs--36-zenodo-records); the concept ("all versions") DOI always redirects to the newest release and can change over time.
- **Standalone Lean 4 / Palomar proof packages and open-source repositories:** Cite the repository URL together with the exact Git commit SHA (or its repository `CITATION.cff` / Palomar record ID), and cite [OEIS sequences](#on-line-encyclopedia-of-integer-sequences-oeis) by their `A`-number.
- **This portfolio index (`research/public-index.json`):** Machine-readable citation metadata (CFF 1.2.0, ORCID `0009-0008-9737-4477`) is provided in [`CITATION.cff`](CITATION.cff) (**Cite this repository** in the GitHub sidebar).

## License

- **Repository code and text (`README.md`, `RESEARCH.md`, `PRIVACY.md`, CI/tests, and `research/authority-pairs/` scripts, synthetic prompts, and run logs):** [MIT License](LICENSE).
- **Personal photographs (`assets/profile/*.webp`):** Copyright © 2026 Alp Albayrak, **All Rights Reserved** — explicitly excluded from the MIT License per [`assets/profile/NOTICE.txt`](assets/profile/NOTICE.txt).
- **Third-party references:** External datasets, papers, and model weights referenced by link or SHA-256 (including `Qwen2.5-0.5B-Instruct-Q4_K_M` in `research/authority-pairs/run1/manifest.json`) are **not** redistributed in this repository and remain subject to their respective upstream licenses.

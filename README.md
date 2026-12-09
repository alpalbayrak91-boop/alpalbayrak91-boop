# Alp Albayrak — AlpLab Research

Independent researcher and open-source developer based in Istanbul, Türkiye. My work focuses on **computational combinatorics**, **formal verification in Lean 4**, **computational neuroscience**, and **reproducible scientific and AI-assisted research tools**.

[ORCID: 0009-0008-9737-4477](https://orcid.org/0009-0008-9737-4477) · [Research code and data](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler) · [ProofGate](https://github.com/alpalbayrak91-boop/proofgate)

## Research outputs — 16 Zenodo records

**16 DOI-backed records: 15 preprints + 1 research data/code archive.** These are distinct records (some are follow-up papers), not counts of independent discoveries or versions. **The papers are preprints, not peer-reviewed journal publications.** The record list and latest versions were checked against Zenodo on 9 December 2026. The significance column describes the scope of the reported contributions, not independently assessed research impact.

### Recent highlights

- **Erdős #272, non-starred families:** a [new structural preprint](https://doi.org/10.5281/zenodo.24945214) proves a rank bound for families whose pairwise intersections have size at most five, and gives partial branch reductions. The unrestricted conjecture remains open.

- **Erdős #272:** reported exact values `t(13) = 82`, `t(14) = 95`, `t(15) = 109` in the [unconditional v3 preprint](https://doi.org/10.5281/zenodo.24894954), with computer-assisted verification and a public archive. The preprint credits J. Bie's earlier independent result for `t(14)`.
- **Erdős #272, starred families:** a [computer-free proof of Yang's staircase inequality](https://doi.org/10.5281/zenodo.24899950), including equality cases and a sharp degree bound. This does not resolve the unrestricted problem for all N.
- **Erdős #600:** [exact value `e(19,10) = 129`](https://doi.org/10.5281/zenodo.24753308), using an explicit lower-bound witness and a checked SAT/DRAT upper-bound certificate.
- **Open mathematics:** 17 reviewer-approved submissions to Formal Conjectures (all still open), including six with two additional approving reviewers; two merged Erdős Problems database PRs; three published OEIS sequences and an approved extension to an existing sequence.
- **Computational neuroscience:** two public preprints on [Drosophila descending pathways](https://doi.org/10.5281/zenodo.24954412) and [cross-species layer-5 input resistance](https://doi.org/10.5281/zenodo.24984722); additional research is ongoing.

### Publications and research archives

| Research output | Reported contribution | Scientific significance | Latest Zenodo version · Code and data |
|---|---|---|---|
| **Subclass composition and within-subclass differences in layer-5 input resistance across human, macaque and mouse cortex** | Reanalysis of public Patch-seq data (241 human, 80 macaque and 35 mouse neurons) distinguishes subclass composition from within-subclass differences. Adjustment for subclass attenuates the human–macaque coefficient; the within-IT donor-level difference is reported as 39.9 MΩ (95% donor-bootstrap interval 3.3–72.7 MΩ). | **Exploratory comparative neurophysiology.** Cohort-dependent estimates, not a universal species law; the ET contrast is imprecise. | [v1.0, 8 Dec 2026](https://doi.org/10.5281/zenodo.24984722) · reproducibility archive in record |
| **Descending cholinergic pathways reach ascending neurons through disproportionately GABAergic interneurons** | Controlled two-connectome analysis reports a residual 6–8 percentage-point excess of GABAergic relay input specific to descending pathways onto ascending neurons after target-baseline adjustment. Most of the original contrast reflects target composition. | **Connectome-based evidence, not direct functional proof of gating.** Robust in male data; weaker in female data and not significant at the stricter threshold of 10. Version 2 supersedes the broader v1 interpretation. | [v2, 8 Dec 2026](https://doi.org/10.5281/zenodo.24954412) · code and outputs in record |
| **An endpoint dichotomy for Erdős Problem #272 and a rank bound for non-starred families with short intersections** | Reports a four-branch reduction and proves that a non-starred family with all pairwise intersections of size at most five has size at most `C(N,2)+1`. Branch 2 is not fully proved. | **Partial structural progress.** Forces long intersections in non-starred families of size B(N); does not settle the unrestricted conjecture. | [7 Dec 2026](https://doi.org/10.5281/zenodo.24945214) · exhaustive-check scripts in record |
| **The values t(13)=82, t(14)=95 and t(15)=109 in Erdős Problem #272** | Reports `t(N) = C(N,2) + floor((N−1)/4) + 1` for `N = 13, 14, 15`. Version 3 is unconditional: a colouring certificate bounds starred families, and a signed-incidence quadratic form reduces the nonstarred cases to finite searches. Source, logs, checksums and replay scripts are public; see Section 5 for the precise rerun scope. J. Bie obtained `t(14)=95` independently one day earlier ([Bie's preprint](https://doi.org/10.5281/zenodo.24877040)). | **Exact finite cases.** Extends the reported exact range through N = 15; the unrestricted conjecture is not settled by this paper. | [v3, 6 Dec 2026](https://doi.org/10.5281/zenodo.24894954) · [v1](https://doi.org/10.5281/zenodo.24892841) · [reproducibility archive](https://zenodo.org/records/24894954) |
| **A computer-free proof of the staircase defect-one inequality in Erdős Problem #272** | Gives an analytic proof of Yang's inequality `D(S) − P(S) ≤ 1`, with equality exactly for the full square staircase families of sizes 2, 4 and 6. Also derives structural restrictions for extremal starred families and a sharp degree bound for points outside the common intersection, including the one-unit improvement when the complementary set is absent. | **Structural and proof simplification.** Removes the computational step from Yang's starred-family proof, not a proof of the unrestricted conjecture. | [v3, 6 Dec 2026](https://doi.org/10.5281/zenodo.24899950) · code and checks in record |
| **Boolean intervals in the Bruhat order of S_n for n ≤ 8** | Enumerates Boolean intervals by dimension for `n ≤ 8` (29,757,420 total at n = 8), reports maximum dimensions matching Klein's bound in this range and counts non-Boolean intervals with the same rank sizes. Multiple programs cross-check the census. | **Finite enumerative combinatorics.** Supplies reproducible tables and sharp examples in the stated range, not an extension of Klein's general upper bound. | [v1, 6 Dec 2026](https://doi.org/10.5281/zenodo.24899231) · code and data in record |
| **The Euler characteristic of the complex of arithmetic progressions in a punctured interval** | Derives formulas for the reduced Euler characteristic in terms of summatory Mertens functions, with one- and two-puncture special cases. Exact computations report the first positive central-puncture value at N = 20,893 and six sign changes below 60,000. | **Combinatorial topology and arithmetic.** Connects arithmetic-progression posets to Möbius/Mertens sums; asymptotic sign changes and homotopy questions remain open. | [v1, 6 Dec 2026](https://doi.org/10.5281/zenodo.24898944) · code and results in record |
| **The value e(19,10) = 129 in Erdős Problem #600** | Reports the exact value with a 19-vertex, 128-edge witness for the lower bound and a degree/symmetry reduction to SAT for the upper bound. The DRAT UNSAT proof was checked with `drat-trim`, and the computation was repeated on a separate machine. | **Certificate-backed finite extremal result.** Extends exact knowledge for r = 10, not a solution of the general asymptotic problem. | [v1.0, 2 Dec 2026](https://doi.org/10.5281/zenodo.24753308) · CNF, DRAT, witness, logs and checksums in record |
| **The value t(13) = 82 in Erdős Problem #272 and families with no common element** | Exhaustive search with two separately written programs gives `t(13) = 82`, and the maximum size of a family with no common element is `C(N,2) + 1` for `3 ≤ N ≤ 13`. For every `N`, each element of such a family lies in at most `C(N,2)` members (proved in the note, using two lemmas of Z. Yang). The earlier search produces no proof certificate; see the 6 December follow-up above for the reported N = 14 and 15 results. | **Earlier exact case and a general structural bound.** Recorded in [OEIS A401861](https://oeis.org/A401861) (approved 4 Dec 2026); followed by the N = 14 and 15 and computer-free staircase preprints above. | [v1.0, 3 Dec 2026](https://doi.org/10.5281/zenodo.24780738) · code and logs in the record · [Lean 4 proofs](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler/tree/main/formal/erdos272) of the lower bound `t(13) ≥ 82`, of the `C(N,2) + 1` construction and of the degree bound (compiled in CI against the formal-conjectures definitions; the upper bounds are not formalized) |
| **Graphs without cycles of length divisible by four are far from cubic** | A connected subcubic graph with no cycle of length divisible by four satisfies `7e ≤ 10n − 7`; the exact extremal edge count is `floor(10n/7) − 1` for `n ≥ 6`. Version 1.3 proves `5e ≤ 7n − 4` for 2-connected subcubic graphs, with equality for exactly seven graphs (orders 7, 12 and 17), classifies nine near-extremal 2-connected graphs and establishes the weighted conjecture for total degree excess `X = 1`. The general degree-deviation theorem remains in place. The proofs use structural reductions and computer checks of cubic polyhedral graphs through order 28. | **Sharp structural extremal theorems.** Quantifies how far mod-4-cycle-free graphs must be from cubic, and strengthens the result for 2-connected graphs with an equality classification. | [v1.3, 4 Dec 2026](https://doi.org/10.5281/zenodo.24806973) · [All versions](https://doi.org/10.5281/zenodo.24741650) |
| **Vertex-replacement constructions avoiding power-of-two cycles** | An explicit cubic graph establishes the upper bound `f(6) ≤ 8,514` in the Erdős–Gyárfás setting, with gadget and obstruction results. This is a finite upper-bound construction, not a resolution of the full conjecture. | **Finite extremal construction.** Improves the previously reported upper bounds for avoiding cycles of lengths 4, 8, 16, 32 and 64; the construction and gadget obstructions inform further searches, not the full conjecture. | [v1.2, 2 Dec 2026](https://doi.org/10.5281/zenodo.24735880) · [Repository](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler/tree/main/adaylar/s5_erdos_gyarfas_f6_8538) |
| **Small values and explicit constructions for Erdős Problem #585** | Exact values for orders 11–14, bounds for order 15, and explicit constructions for graphs without two edge-disjoint cycles on the same vertex set. Version 1.1 reports an infinite-family construction and a linear lower bound. | **Certified finite extremal results and reusable constructions.** Supplies exact small orders, explicit certificates and new lower-bound families; the known asymptotic scale is not improved. | [v1.1, 2 Dec 2026](https://doi.org/10.5281/zenodo.24736092) · [Repository](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler/tree/main/papers/e585) |
| **Average-mixing Braess chords in trees** | A complete census up to order 15 and a twin-arm theorem for average transfer in continuous-time quantum walks. | **Spectral graph theory and quantum transport.** Links a large chord census with analytical twin/twin-arm criteria, offering a mechanism for when added edges fail to improve long-time transfer. | [v1.0, 2 Dec 2026](https://doi.org/10.5281/zenodo.24736200) · [Repository](https://github.com/alpalbayrak91-boop/spectral-braess-trees/tree/main/amb_chords) |
| **Synchronizability Braess Paradox on Trees** | A computational census up to order 17, including alkane carbon skeletons, with code, data and algebraic certificates. Version 1.1 proves the asymptotic amplification ratio for forked spiders (Theorem 4.3, computer-assisted constants). | **Network dynamics and spectral graph theory.** Combines a large census with a proved asymptotic amplification mechanism; the alkane-skeleton results concern graph models, not experimental chemistry. | [v1.1, 2 Dec 2026](https://doi.org/10.5281/zenodo.24741215) · [Repository](https://github.com/alpalbayrak91-boop/spectral-braess-trees) |
| **An independent exclusion of weight 234 on 23 × 24** | An independent computational upper bound `z(23,24;3,3) ≤ 233`. A stronger bound appeared shortly beforehand; no priority or record claim is made. | **Independent computational corroboration.** Provides a different derivation of the exclusion of weight 234, including checked SAT proofs for the final step; the numerical bound has been superseded. | [v1.1, 2 Dec 2026](https://doi.org/10.5281/zenodo.24734930) · [Repository](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler/tree/main/adaylar/s6_zarankiewicz_23x24_233) |
| **Erdős small-value data, solvers and Lean proofs** (research data/code archive) | Exact small-value data and explicit witnesses for Erdős #600, #642, #934 and #983; solvers and Lean 4 proofs, including an audit distinguishing OEIS A032766 from A380408. | **Research reproducibility.** Public witnesses, solvers and Lean proofs enable independent checks and reuse of the underlying mathematical results. | [v1.1.0, 25 Nov 2026](https://doi.org/10.5281/zenodo.24729216) · [All versions](https://doi.org/10.5281/zenodo.24457109) · [Original v1.0.0](https://doi.org/10.5281/zenodo.24457110) |

All Zenodo records in one place: [Zenodo community page](https://zenodo.org/communities/alp-albayrak) · [search by ORCID](https://zenodo.org/search?q=metadata.creators.person_or_org.identifiers.identifier%3A%220009-0008-9737-4477%22&sort=newest) · [ORCID 0009-0008-9737-4477](https://orcid.org/0009-0008-9737-4477).

Earlier version histories: [Erdős #272 (t(13) note)](https://doi.org/10.5281/zenodo.24780737) · [Mod-4 cycle-free graphs](https://doi.org/10.5281/zenodo.24741650) · [Erdős–Gyárfás](https://doi.org/10.5281/zenodo.24734250) · [Erdős #585](https://doi.org/10.5281/zenodo.24729897) · [Braess on trees](https://doi.org/10.5281/zenodo.24728791) · [Zarankiewicz](https://doi.org/10.5281/zenodo.24734360).

For context, earlier reported Erdős–Gyárfás upper bounds include 8,660 (Pillon) and 8,644 (de Vallibus); references and scope are given in the corresponding preprint. For Zarankiewicz, see [J. Davies's result](https://github.com/jasondavies/zarankiewicz-numbers/commit/021ba59ef03eeaecfe8d1bc338ae0bdbd7e594d6), which gives `z(23,24;3,3) ≤ 232` and `z(24,24;3,3) = 240`.

## Contributions to open mathematics

### Google DeepMind — Formal Conjectures

As of **9 December 2026:** 17 submitted pull requests, each with an explicit approving GitHub review from Bo Cowgill (`bocowgill`), including four approved after requested revisions. All 17 remain open; **none has merged**. Six of these (#9284, #9290, #9308, #9309, #9310, #9331) also received approving reviews from `mo271` and `Paul-Lez`. Reviewer approval is not upstream acceptance or academic peer review. Contributions include formal statements, machine-checked proofs of known results, reusable Lean lemmas, Palomar proof links, and a documentation correction; they do not represent 17 newly solved open research problems.

| Pull request | Contribution | Status |
|---|---|---|
| [#8289](https://github.com/google-deepmind/formal-conjectures/pull/8289) | Erdős #117 — abelian subgroup covers and formal statements | Reviewer-approved |
| [#8295](https://github.com/google-deepmind/formal-conjectures/pull/8295) | Erdős #642 — cycle-chord bounds and exact small values through n = 5 | Reviewer-approved |
| [#8324](https://github.com/google-deepmind/formal-conjectures/pull/8324) | Erdős #954 — strict monotonicity and lower bound for Rosen's sequence | Reviewer-approved |
| [#8678](https://github.com/google-deepmind/formal-conjectures/pull/8678) | Erdős #173 — equilateral exception via half-open strip colouring | Reviewer-approved |
| [#8772](https://github.com/google-deepmind/formal-conjectures/pull/8772) | Erdős #945 — equivalence of two formulations | Reviewer-approved |
| [#8808](https://github.com/google-deepmind/formal-conjectures/pull/8808) | Weakly first-countable topology — Arens space counterexample | Reviewer-approved |
| [#8916](https://github.com/google-deepmind/formal-conjectures/pull/8916) | Erdős #64 — extremal context and four-vertex lemma (revised citations and scope) | Reviewer-approved after revision |
| [#8917](https://github.com/google-deepmind/formal-conjectures/pull/8917) | Erdős #272 — general bounds and exact small values through N = 3 (revised attribution and scope) | Reviewer-approved after revision |
| [#8953](https://github.com/google-deepmind/formal-conjectures/pull/8953) | Group theory — two reusable modules on 8-torsion involutions and 2-primary torsion | Reviewer-approved |
| [#8956](https://github.com/google-deepmind/formal-conjectures/pull/8956) | Erdős #709 — formal proof of Erdős–Surányi's square-root upper bound by straddle peeling | Reviewer-approved |
| [#9284](https://github.com/google-deepmind/formal-conjectures/pull/9284) | Erdős #210 — Palomar proof link for `f(7) = 3` | Reviewer-approved after revision |
| [#9290](https://github.com/google-deepmind/formal-conjectures/pull/9290) | Erdős #395 — Palomar proof link for sharpness | Reviewer-approved after revision |
| [#9308](https://github.com/google-deepmind/formal-conjectures/pull/9308) | Erdős #395 — Palomar proof link for the radius-one variant | Reviewer-approved |
| [#9309](https://github.com/google-deepmind/formal-conjectures/pull/9309) | Erdős #210 — Palomar links for three declarations, including the Kelly–Moser lower bound | Reviewer-approved |
| [#9310](https://github.com/google-deepmind/formal-conjectures/pull/9310) | Manickam–Miklós–Singhi conjecture — Palomar link for the known quadratic-range theorem | Reviewer-approved |
| [#9331](https://github.com/google-deepmind/formal-conjectures/pull/9331) | Erdős #482 — Palomar proof link for Stoll's explicit construction | Reviewer-approved |
| [#9402](https://github.com/google-deepmind/formal-conjectures/pull/9402) | Erdős #138 — documentation correction to Berlekamp's van der Waerden bound | Reviewer-approved |

[Live list of submissions](https://github.com/google-deepmind/formal-conjectures/pulls?q=is%3Apr+author%3Aalpalbayrak91-boop). The reviews include mathematical checks against cited sources and proof arguments. The Lean code and review histories are available in the individual pull requests. For the Palomar-linked contributions, the full proofs are in separate repositories, and the upstream declarations retain their existing `by sorry` stubs with links to the registered proofs.

Selected external proof repositories: [Erdős #210](https://github.com/alpalbayrak91-boop/erdos210-palomar) · [Erdős #395](https://github.com/alpalbayrak91-boop/erdos395-palomar) · [MMS quadratic range](https://github.com/alpalbayrak91-boop/mms-quadratic-palomar) · [Erdős #482](https://github.com/alpalbayrak91-boop/erdos482-stoll-palomar) · [OEIS formalizations](https://github.com/alpalbayrak91-boop/fc-oeis-palomar). Repository proofs and registry checks are distinct from upstream merges.

### Erdős Problems community database

| Contribution | Status |
|---|---|
| [PR #560](https://github.com/teorth/erdosproblems/pull/560) — OEIS links for #643 (t = 2) and #1146 | **Merged, 29 Nov 2026** |
| [PR #629](https://github.com/teorth/erdosproblems/pull/629) — link #600 to OEIS A400028 | **Merged, 5 Dec 2026** |
| [Issue #563](https://github.com/teorth/erdosproblems/issues/563) — computed small values for #585 | Open |
| [Issue #630](https://github.com/teorth/erdosproblems/issues/630) — computed small values for #643 (t = 3) | Open |
| [PR #727](https://github.com/teorth/erdosproblems/pull/727) — links #585 to OEIS A402994, credits my computations in #563, and independently checks n = 4–8 | Open; submitted by `Deldor14`, not by me |

### On-Line Encyclopedia of Integer Sequences (OEIS)

- **[A400028](https://oeis.org/A400028)** — published sequence associated with Erdős #600 (r = 2), 30 November 2026.
- **[A400041](https://oeis.org/A400041)** — published sequence associated with Erdős #642, 4 December 2026.
- **[A402994](https://oeis.org/A402994)** — published 7 December 2026 (editor Sean A. Irvine); maximum number of edges in an n-vertex graph without two edge-disjoint cycles on the same vertex set (Erdős #585), with values through n = 14. See [preprint](https://doi.org/10.5281/zenodo.24736092), [issue #563](https://github.com/teorth/erdosproblems/issues/563), and [third-party PR #727](https://github.com/teorth/erdosproblems/pull/727).
- [A400042](https://oeis.org/draft/A400042) — submitted sequence associated with Erdős #983; publication not confirmed.
- **[A401861](https://oeis.org/A401861)** (Erdős #272) — extension `a(13) = 82` approved and published on **4 December 2026**, credited to Alp Albayrak. The lower bound follows from Szabó’s construction; the upper bound is obtained by exhaustive search with two separately written programs. [Research preprint](https://doi.org/10.5281/zenodo.24780738). A subsequent extension through `n = 15` was submitted on 6 December; editorial publication of that extension has not been confirmed. The separate [6 December preprint](https://doi.org/10.5281/zenodo.24894954) reports the values at `n = 14, 15`.
- [OEIS contributor page](https://oeis.org/wiki/User:Alp_Albayrak).

## Computational neuroscience — preprints and ongoing research

Current research explores neuromodulatory gating, cortical conduction and measurement, cross-species ion-channel scaling, and sensorimotor connectome organization. The work uses public connectomics, electrophysiology and transcriptomics datasets, with reproducible computational pipelines, falsification tests and formal mathematical checks.

**Status:** Two neuroscience preprints are publicly available on Zenodo and included in the 16-record inventory above. The Drosophila paper is listed at its revised second version; the layer-5 Patch-seq analysis is exploratory. Neither has undergone external human peer review. Additional manuscripts remain in preparation.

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

These are research and engineering tools, not guarantees of security. A passing benchmark or a machine-checked lemma establishes only what its test or formal statement covers.

### Mathematical and behavioural research

| Project | Purpose |
|---|---|
| **[Erdős Small Values](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler)** | Computational extremal graph theory, small-value tables, witnesses, solvers and formal verification. [Releases](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler/releases/latest) |
| **[Spectral Braess Trees](https://github.com/alpalbayrak91-boop/spectral-braess-trees)** | Reproducible classical and quantum Braess investigations on trees. |
| **[Risky Choice](https://github.com/alpalbayrak91-boop/risky-choice-compact-formula)** | Compact 8- and 12-parameter models of aggregate binary risky choice, with evaluation on choices13k and CPC18; a technical note, not a peer-reviewed paper. |
| **[Erdős #642 formalization](https://github.com/alpalbayrak91-boop/erdos642-ces)** · **[Green #24 formalization](https://github.com/alpalbayrak91-boop/green24-lower-hl-palomar)** | Lean formalizations of known bounds, not claims to have solved the original open problems. |

Other builds: [TasteTwin](https://github.com/alpalbayrak91-boop/tastetwin) · [Flow ShotSpec Studio](https://alpalbayrak91-boop.github.io/flow-shotspec-studio/) · [AlpLab interactive showcases](https://alpalbayrak91-boop.github.io/alplab-vitrin/).

## Research standards and transparency

- **Reproducibility:** Public papers link to code, data, witnesses and/or verification procedures where available. Exact arithmetic, solver certificates, numerical experiments and formal proofs are distinguished according to their scope.
- **Formal verification:** Lean checks the stated formal theorem, not every natural-language claim in a paper or software package.
- **AI-assisted research:** I direct research questions, select and assess results, and take responsibility for the work. AI systems have substantially assisted with computations, proof and code drafting, manuscript preparation, and verification. Cross-model checks and deterministic tests are not substitutes for independent human peer review.
- **Status and limitations:** Preprints, published database entries, submitted and merged contributions, and benchmark results are labelled separately. Known results are distinguished from new results, and superseded bounds are identified.

Feedback, reproducibility checks and collaboration are welcome through the relevant public repository.

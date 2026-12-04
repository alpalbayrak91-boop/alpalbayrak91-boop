# Alp Albayrak — AlpLab Research

Independent researcher and open-source developer based in Istanbul, Türkiye. My work focuses on **computational combinatorics**, **formal verification in Lean 4**, and **reproducible auditing tools for AI-assisted research and software**.

[ORCID: 0009-0008-9737-4477](https://orcid.org/0009-0008-9737-4477) · [Research code and data](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler) · [ProofGate](https://github.com/alpalbayrak91-boop/proofgate)

## Research outputs — 8 Zenodo records

**8 DOI-backed research outputs: 7 preprints + 1 research data/code archive.** **The seven papers are preprints, not peer-reviewed journal publications.** Versions checked against Zenodo on 4 December 2026. The significance column describes the scope of the reported contributions, not independently assessed research impact.

| Research output | Reported contribution | Scientific significance | Latest Zenodo version · Code and data |
|---|---|---|---|
| **The value t(13) = 82 in Erdős Problem #272 and families with no common element** | Exhaustive search with two separately written programs gives `t(13) = 82`, and the maximum size of a family with no common element is `C(N,2) + 1` for `3 ≤ N ≤ 13`. For every `N`, each element of such a family lies in at most `C(N,2)` members (proved in the note, using two lemmas of Z. Yang). The search produces no proof certificate; the problem remains open for `14 ≤ N < 19227`. | **Exact open-problem case + a general structural bound.** Extends the known exact range by one and is recorded in [OEIS A401861](https://oeis.org/A401861) (approved 4 Dec 2026); the general problem remains unresolved. | [v1.0, 3 Dec 2026](https://doi.org/10.5281/zenodo.24780738) · code and logs in the record · [Lean 4 proofs](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler/tree/main/formal/erdos272) of the lower bound `t(13) ≥ 82`, of the `C(N,2) + 1` construction and of the degree bound (compiled in CI against the formal-conjectures definitions; the upper bounds are not formalized) |
| **Graphs without cycles of length divisible by four are far from cubic** | A connected subcubic graph with no cycle of length divisible by four satisfies `7e ≤ 10n − 7`; the exact extremal edge count is `floor(10n/7) − 1` for `n ≥ 6`. Version 1.3 proves `5e ≤ 7n − 4` for 2-connected subcubic graphs, with equality for exactly seven graphs (orders 7, 12 and 17), classifies nine near-extremal 2-connected graphs and establishes the weighted conjecture for total degree excess `X = 1`. The general degree-deviation theorem remains in place. The proofs use structural reductions and computer checks of cubic polyhedral graphs through order 28. | **Sharp structural extremal theorems.** Quantifies how far mod-4-cycle-free graphs must be from cubic, and strengthens the result for 2-connected graphs with an equality classification. | [v1.3, 4 Dec 2026](https://doi.org/10.5281/zenodo.24806973) · [All versions](https://doi.org/10.5281/zenodo.24741650) |
| **Vertex-replacement constructions avoiding power-of-two cycles** | An explicit cubic graph establishes the upper bound `f(6) ≤ 8,514` in the Erdős–Gyárfás setting, with gadget and obstruction results. This is a finite upper-bound construction, not a resolution of the full conjecture. | **Finite extremal construction.** Improves the previously reported upper bounds for avoiding cycles of lengths 4, 8, 16, 32 and 64; the construction and gadget obstructions inform further searches, not the full conjecture. | [v1.2, 2 Dec 2026](https://doi.org/10.5281/zenodo.24735880) · [Repository](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler/tree/main/adaylar/s5_erdos_gyarfas_f6_8538) |
| **Small values and explicit constructions for Erdős Problem #585** | Exact values for orders 11–14, bounds for order 15, and explicit constructions for graphs without two edge-disjoint cycles on the same vertex set. Version 1.1 reports an infinite-family construction and a linear lower bound. | **Certified finite extremal results and reusable constructions.** Supplies exact small orders, explicit certificates and new lower-bound families; the known asymptotic scale is not improved. | [v1.1, 2 Dec 2026](https://doi.org/10.5281/zenodo.24736092) · [Repository](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler/tree/main/papers/e585) |
| **Average-mixing Braess chords in trees** | A complete census up to order 15 and a twin-arm theorem for average transfer in continuous-time quantum walks. | **Spectral graph theory and quantum transport.** Links a large chord census with analytical twin/twin-arm criteria, offering a mechanism for when added edges fail to improve long-time transfer. | [v1.0, 2 Dec 2026](https://doi.org/10.5281/zenodo.24736200) · [Repository](https://github.com/alpalbayrak91-boop/spectral-braess-trees/tree/main/amb_chords) |
| **Synchronizability Braess Paradox on Trees** | A computational census up to order 17, including alkane carbon skeletons, with code, data and algebraic certificates. Version 1.1 proves the asymptotic amplification ratio for forked spiders (Theorem 4.3, computer-assisted constants). | **Network dynamics and spectral graph theory.** Combines a large census with a proved asymptotic amplification mechanism; the alkane-skeleton results concern graph models, not experimental chemistry. | [v1.1, 2 Dec 2026](https://doi.org/10.5281/zenodo.24741215) · [Repository](https://github.com/alpalbayrak91-boop/spectral-braess-trees) |
| **An independent exclusion of weight 234 on 23 × 24** | An independent computational upper bound `z(23,24;3,3) ≤ 233`. A stronger bound appeared shortly beforehand; no priority or record claim is made. | **Independent computational corroboration.** Provides a different derivation of the exclusion of weight 234, including checked SAT proofs for the final step; the numerical bound has been superseded. | [v1.1, 2 Dec 2026](https://doi.org/10.5281/zenodo.24734930) · [Repository](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler/tree/main/adaylar/s6_zarankiewicz_23x24_233) |
| **Erdős small-value data, solvers and Lean proofs** (research data/code archive) | Exact small-value data and explicit witnesses for Erdős #600, #642, #934 and #983; solvers and Lean 4 proofs, including an audit distinguishing OEIS A032766 from A380408. | **Research reproducibility.** Public witnesses, solvers and Lean proofs enable independent checks and reuse of the underlying mathematical results. | [v1.1.0, 25 Nov 2026](https://doi.org/10.5281/zenodo.24729216) · [All versions](https://doi.org/10.5281/zenodo.24457109) · [Original v1.0.0](https://doi.org/10.5281/zenodo.24457110) |

All Zenodo records in one place: [Zenodo community page](https://zenodo.org/communities/alp-albayrak) · [search by ORCID](https://zenodo.org/search?q=metadata.creators.person_or_org.identifiers.identifier%3A%220009-0008-9737-4477%22&sort=newest) · [ORCID 0009-0008-9737-4477](https://orcid.org/0009-0008-9737-4477).

Version histories: [Erdős #272](https://doi.org/10.5281/zenodo.24780737) · [Mod-4 cycle-free graphs](https://doi.org/10.5281/zenodo.24741650) · [Erdős–Gyárfás](https://doi.org/10.5281/zenodo.24734250) · [Erdős #585](https://doi.org/10.5281/zenodo.24729897) · [Braess on trees](https://doi.org/10.5281/zenodo.24728791) · [Zarankiewicz](https://doi.org/10.5281/zenodo.24734360).

For context, earlier reported Erdős–Gyárfás upper bounds include 8,660 (Pillon) and 8,644 (de Vallibus); references and scope are given in the corresponding preprint. For Zarankiewicz, see [J. Davies's result](https://github.com/jasondavies/zarankiewicz-numbers/commit/021ba59ef03eeaecfe8d1bc338ae0bdbd7e594d6), which gives `z(23,24;3,3) ≤ 232` and `z(24,24;3,3) = 240`.

## Contributions to open mathematics

### Google DeepMind — Formal Conjectures

As of **2 December 2026:** 10 submitted pull requests, all 10 with an explicit approving review from Bo Cowgill (`bocowgill`). Two were approved after revisions. All 10 remain open; **none has merged**. Reviewer approval is not upstream acceptance or academic peer review. Contributions include machine-checked proofs of known results, new reusable Lean lemmas, and formal statements of conjectures; they do not represent ten newly solved open research problems.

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

[Live list of submissions](https://github.com/google-deepmind/formal-conjectures/pulls?q=is%3Apr+author%3Aalpalbayrak91-boop). The reviews include mathematical checks against cited sources and proof arguments. The Lean code and review histories are available in the individual pull requests.

### Erdős Problems community database

| Contribution | Status |
|---|---|
| [PR #560](https://github.com/teorth/erdosproblems/pull/560) — OEIS links for #643 (t = 2) and #1146 | **Merged, 29 Nov 2026** |
| [PR #629](https://github.com/teorth/erdosproblems/pull/629) — link #600 to OEIS A400028 | Open |
| [Issue #563](https://github.com/teorth/erdosproblems/issues/563) — computed small values for #585 | Open |
| [Issue #630](https://github.com/teorth/erdosproblems/issues/630) — computed small values for #643 (t = 3) | Open |

### On-Line Encyclopedia of Integer Sequences (OEIS)

- **[A400028](https://oeis.org/A400028)** — published sequence associated with Erdős #600 (r = 2), 30 November 2026.
- **[A400041](https://oeis.org/A400041)** — published sequence associated with Erdős #642, 4 December 2026.
- [A400042](https://oeis.org/draft/A400042), [A402994](https://oeis.org/draft/A402994) — submitted sequences associated with Erdős #983 and #585 respectively; last recorded draft status on 4 December 2026.
- **[A401861](https://oeis.org/A401861)** (Erdős #272) — extension `a(13) = 82` approved and published on **4 December 2026**, credited to Alp Albayrak. The lower bound follows from Szabó’s construction; the upper bound is obtained by exhaustive search with two separately written programs. [Research preprint](https://doi.org/10.5281/zenodo.24780738). This establishes the reported exact value at `n = 13`, not a solution of the general open problem.
- [OEIS contributor page](https://oeis.org/wiki/User:Alp_Albayrak).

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

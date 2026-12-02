# Alp Albayrak — AlpLab Research

Independent researcher and builder working on **formal verification (Lean 4)**, **deterministic AI-agent auditing & memory architectures**, **computational extremal combinatorics (Erdős problems)**, and **zero-dependency verification tools**.

---

## Published Open-Source Tools & Formal Research (`MIT`)

| Project | Focus | Latest Release / Proof |
|---|---|---|
| [**ProofGate**](https://github.com/alpalbayrak91-boop/proofgate) ([Live Studio](https://alpalbayrak91-boop.github.io/proofgate/)) | Lean 4 specification-faithfulness gate, static Python AST sandbox verifier, RFC 8785 JCS + RFC 6962 Merkle receipts | [`v0.2.0`](https://github.com/alpalbayrak91-boop/proofgate/releases/tag/v0.2.0) · Empirical paper (`docs/PROOFGATE_PAPER.md`) · 22 Lean 4.35 theorems (`0 sorry`) |
| [**Erdős Small Values**](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler) | Exact small values, CP-SAT / C / Z3 CEGAR certified witnesses, and Lean 4 audits for Erdős problems `#600`, `#642`, `#934`, `#983` & OEIS `A032766`/`A380408` | [`v1.1.0`](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler/releases/tag/v1.1.0) · Zenodo DOI [`10.5281/zenodo.24457110`](https://doi.org/10.5281/zenodo.24457110) · Published OEIS [`A400028`](https://oeis.org/A400028) |
| [**temporal-gaba-memory**](https://github.com/alpalbayrak91-boop/temporal-gaba-memory) | Temporal-Causal GABA inhibitory negative-knowledge gating & corpus-centered 3-channel Bochner-PSD RBF Vendi re-ranking for long-horizon AI agents | [`v0.1.0`](https://github.com/alpalbayrak91-boop/temporal-gaba-memory/releases/tag/v0.1.0) · Technical paper (`docs/PAPER.md`) · 22 companion Lean 4.35 theorems (`0 sorry`) |
| [**leakspec-cli**](https://github.com/alpalbayrak91-boop/leakspec-cli) | Zero-dependency 4-layer spectral causality lookahead-leakage CI/CD auditor (SARIF + JSON) for time-series models, quant backtests, and ML feature stores | [`v0.1.0`](https://github.com/alpalbayrak91-boop/leakspec-cli/releases/tag/v0.1.0) · Pure Python 3.10+ · `5/5` recall / `0/5` FP benchmark |

---

## Preprints

| Title | Record | Status |
|---|---|---|
| *Synchronizability Braess Paradox on Trees: A Computational Census up to Order 17 and Alkane Carbon Skeletons* | [doi:10.5281/zenodo.24728792](https://doi.org/10.5281/zenodo.24728792) · [code and data](https://github.com/alpalbayrak91-boop/spectral-braess-trees) | Preprint, 1 December 2026; not peer reviewed |
| *Small values and explicit constructions for Erdős Problem #585: graphs without two edge-disjoint cycles on the same vertex set* | [doi:10.5281/zenodo.24729897](https://doi.org/10.5281/zenodo.24729897) (all versions; v1.1) · [code and data](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler/tree/main/papers/e585) | Preprint, 1 December 2026 (v1.1: 2 December 2026); computer-assisted; not peer reviewed |
| *Vertex-replacement constructions avoiding power-of-two cycles: f(6) ≤ 8,514, uniqueness of the gadget H15, and obstructions* | [doi:10.5281/zenodo.24734250](https://doi.org/10.5281/zenodo.24734250) (all versions; v1.2) · [code and data](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler/tree/main/adaylar/s5_erdos_gyarfas_f6_8538) | Preprint, 2 December 2026; computer-assisted; not peer reviewed. Earlier published bounds: 8,660 (Pillon), 8,644 (de Vallibus) |
| *An independent exclusion of weight 234 on 23 × 24: the Zarankiewicz bound z(23,24;3,3) ≤ 233* | [doi:10.5281/zenodo.24734360](https://doi.org/10.5281/zenodo.24734360) (all versions; v1.1) · [code and data](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler/tree/main/adaylar/s6_zarankiewicz_23x24_233) | Preprint, 2 December 2026; computer-assisted; not peer reviewed. Not the best known bound and no priority claimed: J. Davies published z(24,24;3,3) = 240 and z(23,24;3,3) ≤ 232 shortly before ([commit 021ba59](https://github.com/jasondavies/zarankiewicz-numbers/commit/021ba59)) |
| *Average-mixing Braess chords in trees: a complete census up to order 15 and a twin-arm theorem* | [doi:10.5281/zenodo.24736200](https://doi.org/10.5281/zenodo.24736200) (preprint, code and data in the record) | Preprint, 2 December 2026; computer-assisted; not peer reviewed. Continuous-time quantum walks: chords whose addition lowers the average transfer between their endpoints |

---

## Upstream Open-Mathematics Contributions

### Google DeepMind — Formal Conjectures (Lean 4)

**8 submitted pull requests · 6 reviewer-approved · 2 under review · 0 merged** (verified 1 December 2026). Six received an explicit approving review from Bo Cowgill; two are under review after a requested revision. Approval is distinct from upstream merge.

| Pull request | Contribution | Review status |
|---|---|---|
| [#8289](https://github.com/google-deepmind/formal-conjectures/pull/8289) | Erdős Problem #117 — formalize abelian subgroup covers | Approved, open |
| [#8295](https://github.com/google-deepmind/formal-conjectures/pull/8295) | Erdős Problem #642 — cycle-chord bounds and exact small values up to n = 5 | Approved, open |
| [#8324](https://github.com/google-deepmind/formal-conjectures/pull/8324) | Erdős Problem #954 — strict monotonicity of Rosen's sequence and lower bound | Approved, open |
| [#8678](https://github.com/google-deepmind/formal-conjectures/pull/8678) | Erdős Problem #173 — equilateral exception via half-open strip colouring | Approved, open |
| [#8772](https://github.com/google-deepmind/formal-conjectures/pull/8772) | Erdős Problem #945 — equivalence of two formulations | Approved, open |
| [#8808](https://github.com/google-deepmind/formal-conjectures/pull/8808) | Weakly first-countable topology — Arens space counterexample | Approved, open |
| [#8916](https://github.com/google-deepmind/formal-conjectures/pull/8916) | Erdős Problem #64 — extremal context for f(k) and a four-vertex lemma | Under review (revision submitted) |
| [#8917](https://github.com/google-deepmind/formal-conjectures/pull/8917) | Erdős Problem #272 — general bounds and exact small values | Under review (revision submitted) |

[See current pull requests on GitHub](https://github.com/google-deepmind/formal-conjectures/pulls?q=is%3Apr+author%3Aalpalbayrak91-boop)

### Erdős Problems community database (Terence Tao's `teorth/erdosproblems`)

**1 merged pull request · 1 open pull request · 2 open issues with computed sequence values** (verified 1 December 2026).

| Item | Contribution | Status |
|---|---|---|
| [PR #560](https://github.com/teorth/erdosproblems/pull/560) | OEIS links for Problems #643 (t = 2) and #1146 | Merged 29 November 2026 |
| [PR #629](https://github.com/teorth/erdosproblems/pull/629) | Link Problem #600 to OEIS A400028 | Open |
| [Issue #563](https://github.com/teorth/erdosproblems/issues/563) | Problem #585 — small values a(1..14) of the extremal function | Open |
| [Issue #630](https://github.com/teorth/erdosproblems/issues/630) | Problem #643 (t = 3) — small values g_3(n) for n ≤ 10 | Open |

### On-Line Encyclopedia of Integer Sequences (OEIS)

**1 published sequence · 3 submissions awaiting editorial review** (latest recorded status, 1 December 2026).

| Sequence | Research topic | Status |
|---|---|---|
| [A400028](https://oeis.org/A400028) | Erdős Problem #600 — integer sequence associated with the r = 2 case | Published 30 November 2026 |
| [A400041](https://oeis.org/draft/A400041) | Erdős Problem #642 — extremal cycle-chord values | Submitted; editorial review |
| [A400042](https://oeis.org/draft/A400042) | Erdős Problem #983 — computed small values | Submitted; editorial review |
| [A402994](https://oeis.org/draft/A402994) | Erdős Problem #585 — small values of the extremal function | Submitted 30 November 2026; editorial review |

[OEIS contributor profile](https://oeis.org/wiki/User:Alp_Albayrak) · [Reproducible research code and data](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler)

Draft entries are proposals, not published sequences.

---

## Research Standards & Transparency

- **Zero-dependency reproducibility:** All core verification libraries are Pure Python 3.10+ standard library and/or Init-only Lean 4 (`--trust=0`, `0 sorry`, standard kernel axioms only).
- **AI-assisted workflow disclosure:** Computations, proof drafts, and engineering harnesses are developed with multi-model AI assistance under independent cross-model verification and deterministic test suites; final responsibility and verification rest with Alp Albayrak.

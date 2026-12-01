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

## Upstream Open-Mathematics Contributions

### Google DeepMind — Formal Conjectures (Lean 4)

**6 submitted pull requests · 6 reviewer-approved · 0 merged** (verified 1 December 2026). Each received an explicit approving review from Bo Cowgill. Approval is distinct from upstream merge.

| Pull request | Contribution | Review status |
|---|---|---|
| [#8289](https://github.com/google-deepmind/formal-conjectures/pull/8289) | Erdős Problem #117 — formalize abelian subgroup covers | Approved, open |
| [#8295](https://github.com/google-deepmind/formal-conjectures/pull/8295) | Erdős Problem #642 — cycle-chord bounds and exact small values up to n = 5 | Approved, open |
| [#8324](https://github.com/google-deepmind/formal-conjectures/pull/8324) | Erdős Problem #954 — strict monotonicity of Rosen's sequence and lower bound | Approved, open |
| [#8678](https://github.com/google-deepmind/formal-conjectures/pull/8678) | Erdős Problem #173 — equilateral exception via half-open strip colouring | Approved, open |
| [#8772](https://github.com/google-deepmind/formal-conjectures/pull/8772) | Erdős Problem #945 — equivalence of two formulations | Approved, open |
| [#8808](https://github.com/google-deepmind/formal-conjectures/pull/8808) | Weakly first-countable topology — Arens space counterexample | Approved, open |

[See current pull requests on GitHub](https://github.com/google-deepmind/formal-conjectures/pulls?q=is%3Apr+author%3Aalpalbayrak91-boop)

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

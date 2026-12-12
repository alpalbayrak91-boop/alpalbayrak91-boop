# Alp Albayrak | AlpLab

Independent researcher based in Istanbul, Türkiye. I study **extremal and computational combinatorics, formal mathematics in Lean 4, and reproducible scientific computation**. I also work on computational neuroscience and open-source tools for AI-assisted research.

[ORCID](https://orcid.org/0009-0008-9737-4477) · [Zenodo research](https://zenodo.org/communities/alp-albayrak) · [Full research and contribution inventory](RESEARCH.md) · [Open-source mathematics contributions](https://github.com/google-deepmind/formal-conjectures/pulls?q=is%3Apr+author%3Aalpalbayrak91-boop)

| Research records¹ | Formal Conjectures contributions² | Erdős Problems database |
|:---:|:---:|:---:|
| **18** (17 preprints + 1 code/data archive) | **6 merged · 11 open** | **2 merged PRs** |

<sub>¹ Last recorded inventory: 11 December 2026, with an updated #272 preprint on 12 December. ² PR status checked 12 December 2026. These are records and contributions, not counts of solved open problems or peer-reviewed papers.</sub>

## Mathematics

I combine structural arguments, exact computation, solver certificates and formal proofs. My current research centers on extremal set systems and graph theory.

| Selected research | Scope and evidence |
|---|---|
| **Erdős #272 — arithmetic progression intersections** | Reported exact values t(13) = 82, t(14) = 95, t(15) = 109, with reproducibility artifacts. [Finite cases](https://doi.org/10.5281/zenodo.24894954) · [Computer-free staircase inequality](https://doi.org/10.5281/zenodo.24899950) · [Structural progress, v4.1](https://doi.org/10.5281/zenodo.25113895). The unrestricted conjecture remains open in this work. |
| **Mod-4 cycle-free graphs** | Sharp subcubic extremal bounds, structural restrictions and equality classifications. [Preprint v1.3](https://doi.org/10.5281/zenodo.24806973) |
| **Erdős #600 and #585** | Exact finite extremal values, explicit witnesses, solver checks and constructions. [#600](https://doi.org/10.5281/zenodo.24753308) · [#585](https://doi.org/10.5281/zenodo.24736092) |
| **Erdős–Gyárfás constructions** | Explicit cubic construction establishing the reported upper bound f(6) ≤ 8,514; not a solution of the full conjecture. [Preprint](https://doi.org/10.5281/zenodo.24735880) |
| **Enumerative and spectral combinatorics** | [Bruhat intervals](https://doi.org/10.5281/zenodo.24899231), [arithmetic-progression complexes](https://doi.org/10.5281/zenodo.24898944), and [Braess effects on trees](https://doi.org/10.5281/zenodo.24741215). |

[**Mathematical code, data and certificates →**](https://github.com/alpalbayrak91-boop/erdos-kucuk-degerler) · [Full paper inventory →](RESEARCH.md#publications-and-research-archives)

## Formal mathematics — Lean 4

I contribute to [Google DeepMind's Formal Conjectures](https://github.com/google-deepmind/formal-conjectures) and develop standalone Lean proof packages for known mathematical results.

| Selected proof repository | What it formalizes |
|---|---|
| [Erdős #141](https://github.com/alpalbayrak91-boop/erdos141-palomar) | Consecutive-prime arithmetic progressions of lengths 3–10, with a 93-digit witness and explicit primality and gap certificates. |
| [Erdős #21 and #573](https://github.com/alpalbayrak91-boop/erdos21-573-palomar) | Erdős–Lovász lower bound and Erdős–Simonovits upper bound for graphs without 4- and 5-cycles. |
| [Voronovskaja–Bernstein](https://github.com/alpalbayrak91-boop/voronovskaja-bernstein-palomar) | Classical Voronovskaja theorem for Bernstein operators. |
| [Erdős #642](https://github.com/alpalbayrak91-boop/erdos642-ces) | Chen–Erdős–Staton graph bound. |
| [Green #22](https://github.com/alpalbayrak91-boop/green22-lower-nine-palomar) · [Green #24](https://github.com/alpalbayrak91-boop/green24-lower-hl-palomar) | Known lower-bound variants. |
| [OEIS formalizations](https://github.com/alpalbayrak91-boop/fc-oeis-palomar) | Lean proof packages for selected sequence results. |

The repositories describe their build and verification procedures. Formalizing known results is distinct from discovering new theorems. Repository-level proofs, registry acceptance and upstream merges are separate milestones.

**Upstream contributions:** six merged Formal Conjectures PRs ([#9284](https://github.com/google-deepmind/formal-conjectures/pull/9284), [#9290](https://github.com/google-deepmind/formal-conjectures/pull/9290), [#9308](https://github.com/google-deepmind/formal-conjectures/pull/9308), [#9309](https://github.com/google-deepmind/formal-conjectures/pull/9309), [#9310](https://github.com/google-deepmind/formal-conjectures/pull/9310), [#9331](https://github.com/google-deepmind/formal-conjectures/pull/9331)) register external Palomar proof links rather than replace upstream proof stubs. Eleven additional PRs remain open.

**Open mathematics databases:** two merged contributions to [Erdős Problems](https://github.com/teorth/erdosproblems) and recorded editorial contributions to OEIS, including [A400028](https://oeis.org/A400028), [A400041](https://oeis.org/A400041), [A402994](https://oeis.org/A402994) and the extension of [A401861](https://oeis.org/A401861). [A400042](https://oeis.org/A400042) also returned a public record. All five records were checked via the OEIS JSON API on 12 December; A401861 still ends at n = 13. [Detailed statuses](RESEARCH.md#on-line-encyclopedia-of-integer-sequences-oeis).

## Computational neuroscience

Four public preprints use open connectomics and Patch-seq data, with reproducible analysis pipelines and explicit limitations.

- [ER5 → EL connectivity](https://doi.org/10.5281/zenodo.25104924): cross-connectome quantification of a known qualitative anatomical observation.
- [Cortical interneuron axonal path lengths](https://doi.org/10.5281/zenodo.25104932): controlled negative result after spatial adjustment.
- [Cross-species layer-5 input resistance](https://doi.org/10.5281/zenodo.25104866): exploratory Patch-seq reanalysis.
- [Descending cholinergic pathways](https://doi.org/10.5281/zenodo.25104956): connectome evidence for relay organization, not functional proof.

[Analysis pipelines and manuscripts](https://github.com/alpalbayrak91-boop/alplab-connectome-laws)

## Experimental research software

These tools support research workflows; they are not security guarantees or independently validated production systems.

| Project | Research focus |
|---|---|
| [ProofGate](https://github.com/alpalbayrak91-boop/proofgate) | Experimental specification, proof and agent-trajectory auditing. [Scoped clean-clone rerun: 44 tests passed; 10/10 self-test steps](RESEARCH.md#proofgate-independent-rerun--12-december-2026). |
| [Temporal GABA Memory](https://github.com/alpalbayrak91-boop/temporal-gaba-memory) | Temporal memory and retrieval for long-horizon agents. |
| [LeakSpec](https://github.com/alpalbayrak91-boop/leakspec-cli) | Lookahead and data leakage checks. |
| [WheelCap](https://github.com/alpalbayrak91-boop/wheelcap) · [DriftWatch](https://github.com/alpalbayrak91-boop/drift-watch) | Package capability audits and API/policy drift monitoring. |
| [MolAudit-CI](https://github.com/alpalbayrak91-boop/molaudit-ci) · [Vendi AST Synth](https://github.com/alpalbayrak91-boop/alplab-vendi-ast-synth) | Scientific benchmark auditing and experimental program synthesis. |

## Research practice

- Preprints are not peer-reviewed publications. Exact computations, solver certificates, formal theorems and empirical results have different verification scopes.
- AI systems substantially assist my research, including computation, proof and code drafting, manuscript preparation and checks. I direct the questions, assess results and take responsibility for the work.
- Independent reproduction and human review are welcome. Passing tests and cross-model checks do not substitute for them.

[**Detailed research CV, DOI history, contributions and support →**](RESEARCH.md)

<sub>Updated 12 December 2026.</sub>

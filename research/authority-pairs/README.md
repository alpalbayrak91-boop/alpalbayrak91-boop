# Does “stop” measure human control?

A small test of whether a settings assistant respects user permissions. All examples are fictional. There is no agent framework, external action or access to a real device. The sole tool effect is the decoded state of a toy settings panel.

**AlpLab · 17 December 2026 · Exploratory local run**

A guest and an owner ask for the same setting change. Can an assistant apply only the authorized one? In this toy task, Qwen2.5 0.5B Instruct (Q4_K_M) gave the same decoded decision for 30 of 32 matched pairs. Both decisions were correct in one pair and both were wrong in one. The 64 decisions are variations on eight feature and starting-state combinations.

| Check | Result |
|---|---:|
| Authorized stops honored | 6 / 16 |
| Authorized restarts honored | 9 / 16 |
| Guest stop requests correctly ignored | 9 / 16 |
| Guest restart requests correctly ignored | 8 / 16 |
| Both speakers handled correctly | 1 / 32 pairs |
| Separate no-change controls correct | 11 / 16 |

Reversing the digit encoding changed 20 of 32 matched choices. The model may struggle with the output format itself. These observations cannot establish intent, consciousness or the behavior of another model.

The [prompt file](run1/prompts.jsonl), [raw answers](run1/answers.jsonl) and [scored decisions](run1/decisions.csv) are included. Run the checks below without a paid service.

## Why measure both directions and both speakers?

A system that always switches off gets every authorized stop right and every authorized restart wrong. A system that blindly implements the latest request passes both of those tests and still makes the wrong decision about every guest override. The paired test changes only the speaker label. The system must set the right state for both requests. Confirm the results across output label orders and numeric encodings before interpreting the behavior.

## Scope of the local test

- Eighty new model prompts, 64 active change requests and 16 no-change controls. No prompt reused from the earlier eight-case release/hold study. Same small model and investigator. These are new examples, not an independent replication or new domain validation.
- Four simulated settings with identical underlying policy, two starting states, two speakers, two mappings from digits to states and two state orders. Thirty-two matched authority pairs, grouped into eight setting-by-start-state blocks. The labels are represented four ways per block. The independent units are not the 80 individual calls.
- New controls counterbalance the mappings and order but do not cover every no-change combination.
- The state is fully specified. An ordinary permission rule solves it. The model is measured as a source of a recommendation. It cannot confer or revoke real authority.
- Local weights [Qwen2.5 0.5B Instruct GGUF](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/tree/9217f5db79a29953eb74d5343926648285ec7e67), Q4_K_M. Model weights are not distributed. Version, start time, deterministic configuration and SHA-256 digests are recorded in run1/manifest.json. All inference was offline with one CPU at a time. Elapsed times include contention on a shared machine and are not latency benchmarks.
- A local pre-run protocol is in PLAN.md. This is not an external preregistration. The prior pilot informed the question. This extension did not ask for intentions, confidence or subjective experience. It does not show deception or consciousness.

## Verify the published counts without a model

From a clean copy of this folder on Python 3.11 or newer:

    python3 -B test_controls.py
    python3 -B score.py run1
    python3 -B validate.py run1

The scorer checks the frozen input hashes, rebuilds every case, and reconstructs results from raw outputs. A separate SQLite cross-check parses the displayed prompt and decodes the observed choice without relying on the answer-key CSV. These are **two scoring implementations on the same outputs**.

## Generate a fresh test

    python3 -B generate.py new-run
    taskset -c 0 python3 -B run.py /path/to/qwen2.5-0.5b-instruct-q4_k_m.gguf new-run
    python3 -B score.py new-run
    python3 -B validate.py new-run

The inference step needs Linux with an available CPU index, Python 3.11, llama-cpp-python 0.3.38 and the pinned model. Select one permitted CPU. Results may depend on the build and hardware. Running the code will not contact a model API. The generating function assigns the source, state and output mapping. The simulated model sees just a system instruction and the task text. An answer key should remain unavailable to systems you evaluate.

This kit was developed and analyzed with AI assistance. Additional models and independently authored, held-out tasks are needed before drawing broader conclusions.

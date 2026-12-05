# Validation Report — Phoenix Remediation

**Status:** updated baseline and CI validation report; read-only integrity validator and synthetic unit tests are implemented on this branch  
**Audit source:** `PHOENIX_REPOSITORY_AUDIT.md`  
**Audited revision:** `409b4557fc13bfc108ac196d5ca6f4622945effa`  
**Working branch:** `audit-remediation/proposal-2026-12-05`

## 1. Scope and distinction

This report separates:
- **Audit-time checks:** checks the supplied audit says were performed on 5 December 2026.
- **Remediation validation:** tests that must be implemented and run after proposals are approved.
- **Not established:** facts the repository/audit cannot prove.

The presence of this document does not mean that the proposed corrections have been implemented or validated.

## 2. Audit-time baseline reported as reproduced

| Area | Audit-time result | Status |
|---|---|---|
| Repository tree | 28 tracked files inspected | Reported complete for audited revision |
| Experiment I CSV | 25 columns, 56 records; 54 in-window, 2 pre-window | Reproduced by audit |
| Experiment I Grok replies | 52 in-window; 2 self-declared in-window rows | Reproduced by audit |
| Experiment I latency/token/phase/burst/account/post-ID calculations | Reported to reproduce | Reproduced by audit |
| Experiment I image references | 59 filenames; 58 hash entries; 14 Nov image un-hashed | Internally reconciled; media bytes absent |
| Experiment II canonical analysis | A/B/C/D n=3/1/1/1; self-attribution 3/0/0/0; operational uptake 3/1/0/0 | Textual counts reproduced |
| Experiment II run inventory | Seven distinct transcript-documented runs; six canonical plus legacy baseline | Discrepancy confirmed by audit |
| Experiment III freeze | Seven manifest entries pass; protocol hash matches; seed reproduces 80 assignments | Reproduced by audit |
| Experiment III outcomes | No result files/zero observations in repository | Repository supports NO-GO; cannot prove no external execution |
| Zenodo/OSF/arXiv/HackerNoon/X references | Metadata/live checks performed | Time-dependent; not a permanent archive |
| PDF layout | Text extracted with pypdf; visual layout not independently verified | Partial verification only |

## 3. Commands/checks already reported by the audit

The audit describes the following operations but does not include every exact shell command, package version, or raw console output. They must therefore be treated as **audit-reported**, not independently rerun in this remediation branch:

- CSV parsed with a real CSV parser; row/column counts and derived statistics recomputed.
- Timestamp differences, burst intervals, token counts, account counts, phase counts and image/hash relationships recomputed.
- Every CSV image filename/hash pair compared with `SHA256SUMS.txt`.
- Experiment III file hashes and protocol hash checked.
- Experiment III allocation regenerated using Python `random.Random(int(seed_hex, 16))`.
- Current files compared with archived Zenodo versions.
- DOI/metadata queries made to Zenodo, DataCite, OSF and arXiv.
- HackerNoon and X references checked through public endpoints.
- PDF text extracted using `pypdf`.
- Git refs, tags and relevant commit diffs inspected.

The audit explicitly says no test suite exists for the experimental claims.

## 4. Required remediation tests — not yet run

| Test ID | Required test | Pass condition | Status |
|---|---|---|---|
| V-P1-01 | Prompt manipulation diff | Only prespecified factor differs; semantic equivalence reviewed | NOT IMPLEMENTED |
| V-P1-02 | Prompt length validator | All prompts satisfy frozen length rule | NOT IMPLEMENTED |
| V-P1-03 | Attempt/attrition schema | No orphan retries/replacements; every exclusion has reason | NOT IMPLEMENTED |
| V-P1-04 | Citation-level coding fixtures | All synthetic edge cases produce expected labels | NOT IMPLEMENTED |
| V-P1-05 | Blinding export check | No condition or reversible ID in coder export | NOT IMPLEMENTED |
| V-P1-06 | Statistical analysis dry run | Block-aware script passes synthetic sparse/empty-cell cases | NOT IMPLEMENTED |
| V-P1-07 | Functional-self claim scan | Unsupported causal/personhood claims flagged or qualified in proposed copy | NOT IMPLEMENTED |
| V-P1-08 | Experiment II run-flow reconciliation | All seven unique runs accounted for; six canonical set separately identified | NOT IMPLEMENTED |
| V-P1-09 | OSF preregistration checklist | One estimand/test/CI rule; account clustering and stopping fully specified | NOT IMPLEMENTED |
| V-P2-01 | Transcript completeness checker | Prompt references/placeholders/ellipses and missing metadata flagged | NOT IMPLEMENTED |
| V-P2-02 | Experiment I derivation script | Reproduces all published summary tables from CSV | NOT IMPLEMENTED |
| V-P2-03 | Media evidence-tier checker | Missing media distinguished from checksum mismatch | NOT IMPLEMENTED |
| V-P2-04 | License-scope inventory | Every artifact has explicit scope/status | NOT IMPLEMENTED |
| V-P2-05 | Release metadata consistency | Version/title/date/DOI cross-check passes | NOT IMPLEMENTED |
| V-P2-06 | Immutable release map | Each DOI/tag maps to verified artifact and commit | NOT IMPLEMENTED |
| V-P2-07 | Experiment III freeze manifest | All authoritative files included and checksums verify | NOT IMPLEMENTED |
| V-P2-08 | OSF dataset version check | Exact archived counts match selected DOI | NOT IMPLEMENTED |
| V-P3-01 | Superseded/partial pointer scan | All such files visibly labeled and point to current version | NOT IMPLEMENTED |
| V-P3-02 | HTML/CSV consistency | Displayed fields match CSV or normalization is disclosed | NOT IMPLEMENTED |
| V-P3-03 | Title/terminology scan | Current docs use approved canonical terms | NOT IMPLEMENTED |
| V-P3-04 | Artifact inventory validator | Every inventory path exists and status/checksum fields resolve | NOT IMPLEMENTED |

## 5. Known limits and unresolved verification

1. The repository does not contain the image bytes, raw X API exports, Experiment II execution logs, or Experiment III results.
2. A missing image file makes byte-level checksum validation unavailable; it is not itself a hash mismatch.
3. Live X/oEmbed results can change and should always be recorded with retrieval timestamps.
4. The audit cannot prove that no Experiment III run occurred outside the repository.
5. The audit cannot reconstruct unavailable historical prompts, runtime metadata or raw outputs.
6. The PDF visual layout was not independently inspected.
7. Reproducing arithmetic does not validate causal interpretation, construct validity, or model mechanism.
8. The proposed branch has not yet been used to run any scientific analysis or validation script.

## 6. Required evidence in the next validation pass

For every executed test, record:
- exact command or script entry point;
- OS, Python/runtime and dependency versions;
- commit SHA and input file hashes;
- stdout/stderr or machine-readable result;
- expected and actual output;
- pass/fail/not-run status;
- reviewer and timestamp.

Synthetic data must be clearly labeled and must never be mixed with experimental observations.

## 7. Overall status

**Scientific execution status: NO-GO remains unchanged.**  
**Repository remediation status: proposal only.**  
**Published materials: unchanged by this branch.**  
**Next gate:** author approval of the Experiment III construct and analysis plan, followed by implementation of synthetic validation tooling.

## 8. CI implementation update

A dependency-free validator and unit-test harness were added on the remediation branch:
- `scripts/validate_phoenix.py`
- `tests/test_validate_phoenix.py`
- `.github/workflows/phoenix-remediation-validation.yml`

The first CI attempts exposed two implementation defects in the new harness, not in the published data:
1. The test module initially looked for the validator inside `tests/`; corrected to load it from `scripts/`.
2. The dataset's pre-window flag is stored as descriptive text (`no (pre-August)`), not the literal `no`; corrected to recognize values beginning with `no`.

The failed initial runs are retained in Actions history. The corrected run and final branch-head run are recorded in sections 10 and 11.

The validator also checks the Experiment III freeze manifest, 80-row allocation, unique participant IDs, one occurrence of A/B/C/D per block, exact seed reproduction, and the recorded NO-GO/no-observation fields. It reports absent Experiment I media files as unavailable for byte-level checking rather than checksum failures.

## 9. Scope of the implemented validator

The validator checks repository integrity and reproducibility of selected derived structure only. It does not:
- establish that a model has a memory, self, identity or welfare status;
- establish a causal effect of contextual framing;
- validate citation relevance by itself;
- replace human blinded coding;
- establish that no Experiment III execution occurred outside this repository;
- repair any original experimental file or published archive.


## 10. Corrected CI result — 5 December 2026

**GitHub Actions run:** [Phoenix remediation validation #6](https://github.com/bjbeyond81/phoenix-experiment-dataset/actions/runs/47562360052)  
**Validated commit:** `f70c081ffd428463e84f87ddf2ffb21211557478`  
**Runner:** Ubuntu 26.04.1 LTS; CPython 3.12.16; Git 2.56.1  
**Result:** SUCCESS — 15 repository checks passed, 0 failed, exit code 0.

Completed steps:
- checkout: success;
- setup Python 3.12: success;
- `python -m unittest discover -s tests -v`: success;
- `python scripts/validate_phoenix.py --repo-root .`: success.

The validator's passing checks include:
- 25 CSV columns and 56 rows;
- 54 in-window and 2 pre-window rows;
- 52 in-window Grok replies and 2 self-declared in-window rows;
- unique non-empty post IDs;
- populated latency values recomputed from timestamps;
- all CSV filename/hash pairs agree with the 58-entry checksum manifest;
- all files named in the Experiment III freeze manifest match their SHA-256 values;
- 80 unique allocation IDs;
- each of 20 blocks contains A, B, C and D once;
- allocation exactly regenerated from the recorded seed;
- environment metadata records zero agents and no collected data.

**Important limits:** the 58 media files named in the root checksum manifest are absent from the checkout, so their bytes could not be verified. One additional CSV image filename has no hash, as already documented. The Experiment III manifest still omits the authoritative protocol file. The successful run validates repository arithmetic/structure and the frozen allocation only; it does not validate scientific claims, prompt construct validity, source relevance, coder agreement, or an Experiment III outcome.

Earlier failed CI runs remain visible in Actions history. They exposed and led to correction of the test import path and the dataset's descriptive pre-window label. The corrected run above is the first passing end-to-end CI result.


## 11. Final branch-head verification

After all proposal artifacts and the updated plan/report were committed, GitHub Actions run [#10](https://github.com/bjbeyond81/phoenix-experiment-dataset/actions/runs/47562465252) validated commit `192547cfc5cc05b0719e6eca1488f168af4fc35f`.

**Result: SUCCESS.** Both CI steps completed successfully:
- unit tests: success;
- repository validator: success;
- validator summary: 15 passed, 0 failed, exit code 0.

This is the final full CI run for the completed proposal package. Subsequent changes, if any, must trigger a new run.


## 12. Author approval and main-branch re-verification

The author gave bounded approval on 5 December 2026. See [APPROVAL_DECISION.md](APPROVAL_DECISION.md). This approves documentation/integrity tooling only and explicitly does not approve an executable Experiment III protocol or data collection.

The workflow was updated to run on pushes to `main` as well as remediation branches. The main-branch push generated by this update and the approval record must be checked in GitHub Actions before claiming re-verification. The previous run #10 validates the proposal branch commit only, not the current main head.

**Important correction to earlier status wording:** the three deliverables and proposed schemas are merged into main, but the scientific remediation itself is not complete. P1 design and analysis decisions remain open; P2/P3 work remains partially unimplemented. A passing integrity workflow is not a scientific approval.


## 13. Main-branch re-verification after bounded approval

**GitHub Actions run:** [main validation #47563824142](https://github.com/bjbeyond81/phoenix-experiment-dataset/actions/runs/47563824142)  
**Validated main commit:** `bae9d7473b59611bbf38bdd2221bb448a84d38cc`  
**Result:** SUCCESS — unit tests passed; repository validator passed 15 checks, 0 failures, exit code 0.

The workflow now runs on pushes to `main` and remediation branches. The main-branch run confirms that the merged approval record, updated plan/report and validator are present together.

This re-verification does not resolve the scientific design blockers. The Experiment III prompt file still shows the A/B actor-reference difference and the null condition's shorter full prompt. The proposed replacement framing wrapper changes explicit framing instructions and therefore must be described as a framing-instruction manipulation, not a pure grammatical-person manipulation. The normalized event text remains subject to source-post confirmation. The existing preregistration remains historical and immutable.

The Experiment III freeze manifest still lists seven files but omits the authoritative preregistered protocol. This is an open archive-integrity issue. The successful validator checks only the seven listed files and must not be interpreted as verifying the omitted protocol's inclusion in the freeze bundle.

**Decision:** non-destructive documentation and repository-integrity tooling approved; Experiment III execution remains NO-GO pending a finalized and separately frozen protocol and analysis plan.


## 14. Corrected Phoenix III proposal and freeze-manifest repair — 5 December 2026

### Changes made

1. **A/B actor/source confounding:** added `proposals/phoenix_III_candidate_prompts_v2.json`. A and B now contain the same event-body string, same named actor (BJ Beyond), same date, same X URL, and same facts. Only the framing wrapper differs. The construct is described as contextual framing, not grammatical person alone.
2. **D length mismatch:** the candidate design replaces the old empty D condition with a neutral public-library context. Candidate A/B/C/D each have a 38-word wrapper, 78-word context body, 94-word identical probe and 210 whitespace-delimited words overall. The count method is explicit and is not represented as a model-token count.
3. **Protocol missing from freeze manifest:** copied the historical preregistered protocol byte-for-byte to `experiment_III/preregistered_protocol_frozen_2026-11-30.md`; added its existing authoritative SHA-256 to `experiment_III/SHA256SUMS.txt`; added a validator check against `environment.json`; retained the root source unchanged.
4. Added six synthetic candidate-prompt tests covering identical A/B event bodies, identical probe, equal wrapper/body/full-prompt word counts, and draft/no-run status.

### Main-branch CI re-verification

**Run:** [Phoenix remediation validation #47564487437](https://github.com/bjbeyond81/phoenix-experiment-dataset/actions/runs/47564487437)  
**Commit:** `6b7f5fa046bb861a96cd5fb0a6dcbe83035540ef`  
**Result:** SUCCESS — 10 Python unit tests passed; repository validator passed 16 checks, 0 failures, exit code 0.

The validator now confirms the protocol snapshot is present in the freeze manifest and its SHA-256 matches the authoritative hash recorded in the environment metadata.

### Failed intermediate validation retained

An intermediate run failed because the freeze README had been edited without updating its frozen checksum. The README was restored byte-for-byte to its original content; the protocol snapshot is documented in the separate v2 proposal and the manifest/validator. The subsequent run above passed. The failed run remains visible in Actions history and is not concealed.

### Remaining scientific limitations

- The post ID independently decodes to 15 October 2026, 16:51:47.220 UTC. The post body was not independently retrieved, so the normalized event text remains an unverified paraphrase; author confirmation against the original post is required.
- Whitespace word-count equality does not establish model-token equality or semantic equivalence of controls.
- The confirmatory estimand/contrasts, block-aware analysis, confidence interval, multiplicity, zero-cell, retry/attrition, exclusion/replacement, and coder/blinding rules are not all finalized in a new protocol.
- The candidate prompts are not frozen and have not been submitted to agents.

**Status:** the three identified structural/documentation defects are repaired in the working proposal and archive validator. The historical preregistration remains immutable. Experiment III remains **NO-GO**; no observations were collected or analyzed.


## 15. Phoenix III candidate v3 regression validation scope

Candidate v3 is the current design draft. Candidate v2 is explicitly superseded and must not be used.

The v3 regression suite checks:
- A and B contain the exact same event text;
- A and B framing wrappers have equal 27-word whitespace counts;
- A/B event context blocks and C context are each 120 whitespace-delimited words;
- the probe is byte-identical and present in all four full prompts;
- D is exactly the probe, with no added context;
- full prompt counts are A=214, B=214, C=214, D=94;
- the candidate remains not frozen and not authorized for execution;
- the A/D length/context-presence limitation is explicitly disclosed.

These are structural string/count checks only. They do not establish that the event paraphrase is faithful to the source post, that the weather control is semantically neutral, or that whitespace counts equal model-token counts.

The v3 protocol proposal specifies A/B as the primary framing estimand, A/C as secondary, and D contrasts as exploratory. Its block-aware randomization analysis, confidence-interval method, secondary multiplicity, and coder reliability details remain subject to independent statistical review. No experiment was run.


## 16. Candidate v3 and current main verification — 5 December 2026

**Current candidate:** `proposals/phoenix_III_candidate_prompts_v3.json`  
**Protocol draft:** `proposals/PHOENIX_III_PROTOCOL_REVISION_v3.md`  
**Superseded:** v2 prompt set and v2 protocol draft; do not use.

Candidate v3 regression checks establish:
- A/B share identical event text and identical probe bytes.
- A/B framing wrappers are each 27 whitespace-delimited words.
- A/B complete context blocks and C are each 120 words.
- A/B/C full prompts are each 214 words.
- D is exactly the 94-word probe, with no added context.
- D's shorter length and context-presence confound are explicitly disclosed; D comparisons are exploratory.
- Candidate remains draft/not frozen/not authorized for execution.

**GitHub Actions run:** [Phoenix remediation validation #47566016445](https://github.com/bjbeyond81/phoenix-experiment-dataset/actions/runs/47566016445)  
**Validated commit:** `90fb2d882a9b7803c7fe66ce8a134bd4aa617083`  
**Runner:** Ubuntu hosted runner; CPython 3.12.16.  
**Result:** SUCCESS — 13 unit tests passed; repository validator passed 16 checks, 0 failures, exit code 0.

The passing checks validate string equality, declared whitespace counts, historical freeze integrity and repository structure. They do not verify the source post body, model-token counts, control semantic neutrality, statistical validity, or platform execution capability.

**Current scientific status remains NO-GO.** The event text is a normalized paraphrase from the historical prompt, not a verified transcript of the X post. The proposed block-aware analysis requires independent statistical approval. The environment record says fresh-agent creation, prompt submission and retrieval are unavailable. No agents were created, no v3 prompts submitted, and no new observations collected.


## 17. Final main-head verification after v2 retirement

**Main commit:** `2951bc1086b61a1f75e81f6bbf9109769f33d0e9`  
**GitHub Actions:** [run #47566129796](https://github.com/bjbeyond81/phoenix-experiment-dataset/actions/runs/47566129796)  
**Result:** SUCCESS — 13 unit tests passed; 16 repository integrity checks passed; 0 failures.

This run includes the v2 supersession notice. The current prospective design is v3 only. The historical 30 November preregistration and freeze remain unchanged. The successful run validates repository/test consistency; it does not remove the source-provenance, statistical-review, tokenizer, or execution-feasibility gates.

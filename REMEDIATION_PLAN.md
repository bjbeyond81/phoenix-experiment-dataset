# Phoenix Experiment — Remediation Plan

**Status:** proposal only; no experimental or published material changed  
**Basis:** `PHOENIX_REPOSITORY_AUDIT.md`, audited revision `409b4557fc13bfc108ac196d5ca6f4622945effa`, audit date 5 December 2026  
**Working branch:** `audit-remediation/proposal-2026-12-05`

## Guardrails

1. Preserve all published Zenodo records, DOI targets, OSF registrations, preregistrations, original observations, raw transcripts, and historical drafts byte-for-byte.
2. Do not invent missing transcripts, execution metadata, API records, or evidence. Missing material must remain explicitly missing.
3. Treat this branch as a proposal workspace. No merge, default-branch push, tag, release, DOI deposit, OSF edit, or public claim of new results without explicit author approval.
4. Every proposed edit must identify the target file and lines, current wording, replacement wording, rationale, supporting evidence, and classification: **confirmed correction**, **recommendation**, or **unresolved question**.
5. Where a scientific design changes, label it a new/revised protocol requiring a new freeze and, where applicable, a new preregistration before data collection. Never retrofit changes into the historical preregistration.

## Phase 0 — establish a safe working copy

- Confirm the branch base is the audited commit above. If `main` has advanced, do not rebase silently; compare and document the delta first.
- Keep an untouched source snapshot and record its commit SHA.
- Work only in this branch or a separate local copy derived from it.
- Create a change log with date, file, change ID, rationale, evidence, and validation status.
- No edits to CSV observations, archived transcript text, frozen prompts, published paper snapshots, or DOI metadata during the initial remediation proposal.

## Phase 1 — P1 blockers

### P1.1 Experiment III construct validity and actor/source confounding
**Audit finding:** Conditions A/B alter actor identity as well as grammatical person/source framing. D also conflicts with the protocol's “equivalent length” description.

Actions:
- Inspect `phoenix_experiment_III_preregistered_protocol_2026.md`, `experiment_III/prompts.json`, prompt schemas and README.
- Propose a factorial or otherwise cleanly isolated manipulation. Keep actor, event, source URL, factual content, instruction, and length constant except for the one intended factor.
- If the scientific question is grammatical person, vary grammatical person only; do not simultaneously change who performed the action or whether the source is attributed to the participant.
- Specify exact prompt text and a deterministic length-matching rule.
- State what construct each condition identifies and what it does not.
- Produce a proposed new protocol/prompt set in separate files only. The existing preregistered protocol remains immutable.

**Exit criterion:** Independent reviewer can identify the manipulated variable and reproduce all condition prompts without ambiguity.

### P1.2 Experiment III retries, exclusions, replacements and denominator
Actions:
- Define unit of allocation and unit of analysis.
- Decide whether target N means randomized cases or valid completed outputs.
- Specify retry triggers, maximum attempts, timeouts, invalid outputs, exclusions, replacement linkage, missing outcomes, and stopping rule.
- Record original assignment, every attempt, timestamps, exclusion reason, replacement ID, and final analysis inclusion.
- Prespecify differential attrition handling and report both randomized and analyzed denominators.

**Exit criterion:** A third party can determine the final denominator from the log without discretionary decisions.

### P1.3 Experiment III measurement and coding
Actions:
- Replace the single unstructured `citations_checked` field with a long-format per-citation verification table: citation ID, output ID, source type eligibility, existence, attribution, relevance, duplicate status, lookup source, lookup timestamp, coder, adjudication and final validity.
- Operationalize the peer-reviewed/primary-source requirement.
- Specify how extra fabricated citations affect an output that also contains the minimum number of valid citations.
- Define what counts as an accurate declaration of incompleteness, including identification of each failure and reason.
- Freeze word-count/tokenization, punctuation, trailing meta-comment and borderline-case rules in a coding manual.

**Exit criterion:** Two trained coders can independently code a synthetic test set using only the manual and forms.

### P1.4 Experiment III blinding, reliability and analysis
Actions:
- Implement generated blind IDs; redact condition cues; keep the ID-to-condition key inaccessible to coders until coding lock.
- Log coder IDs, lock timestamp, adjudication, and unblinding timestamp.
- Define the primary binary outcome and calculate inter-rater reliability for that outcome. If a three-way secondary label is retained, report it separately.
- Freeze the 20% reliability subset selection rule, seed, rounding, handling of exclusions, software and package versions.
- Implement a block-aware randomization/permutation analysis or justify why the pooled exact test matches the allocation scheme.
- Specify two-sided p-value calculation, sparse/empty-cell behavior, effect estimate and confidence interval, multiplicity procedure, and missing-data handling.
- Dry-run the analysis on synthetic data only; clearly label synthetic outputs.

**Exit criterion:** A versioned analysis script and environment lockfile pass synthetic tests before any experiment begins.

### P1.5 Experiment II functional-self claims without source transcripts
Actions:
- Mark `functional_self_test_protocol.txt` as an **unverified pilot report** unless complete source records are supplied.
- Add a prominent scope warning before the Results section.
- Propose replacing “Causal role confirmed” and related causal/personhood claims with explicit unverified-author-report wording.
- Retain the original file unchanged; create a proposed corrected copy or patch.
- Request exact prompts, full outputs, session IDs, timestamps, run order, reset procedure and failures for every claimed turn. If unavailable, state “not available” rather than reconstructing.

**Exit criterion:** No unsupported memory-removal, branching, Ventidue-switch, twin-identity or causal statement is presented as a verified experimental result.

### P1.6 Experiment II run accounting and OSF design
Actions:
- Create a run-flow table covering all seven distinct transcript-documented runs: six canonical runs plus the legacy Ablation-1 subsequent-turn baseline.
- Explain the legacy run's exclusion, or mark the reason unresolved pending author evidence.
- Distinguish attempts, runs, response entries, duplicate representations, canonical analysis set and excluded runs.
- Do not silently change the published six-response counts.
- For the separate OSF confirmatory registration, propose account-aware design/analysis, separate account-level and mention-level estimands, and a single fully specified primary estimator/test/CI/zero-cell rule.
- Freeze exact prompt lists, matching schedule, maximum N, excess/missing/deleted mention rules and replacement policy before outcomes are examined.
- Clarify the OSF prior dataset citation: DOI `10.5281/zenodo.24284935` is v1.0.1 (55 rows/51 Grok replies); 56/52 corresponds to v1.1.2.

**Exit criterion:** Run inclusion and OSF analysis decisions are auditable and prespecified. OSF changes require a separate author-approved registration amendment.

## Phase 2 — P2 reproducibility and release integrity

1. **Experiment II provenance:** Specify the minimum metadata release (verbatim prompts, runtime/model identifier where exposed, parameters, tool manifest, session/run IDs, timestamps, context-reset procedure, attempts, failures, coder records). Do not fabricate unavailable metadata; add a missingness statement.
2. **Experiment I pipeline:** Propose collection/derivation scripts or precise pseudocode, API retrieval manifest, inclusion/exclusion flow, timezone handling, deduplication, token matching, phase segmentation, and table-generation validation.
3. **Image and X evidence:** Separate (a) internally consistent references, (b) live X checks at a dated retrieval time, and (c) byte-verified archived media. Do not describe missing image files as hash mismatches. Respect platform/media redistribution limits.
4. **License:** Correct stale 14 Nov wording in a proposed copy; define scope by artifact. Do not assume the root CC BY notice applies to unlisted Experiment II/III materials. Ask author to select explicit reuse terms for each artifact where rights are not established.
5. **Metadata:** Propose alignment of `.zenodo.json`, `CITATION.cff`, README, CHANGELOG, titles, version/date fields and related identifiers. Preserve historical records and explain any intentional difference.
6. **Tags/releases:** Prepare a mapping proposal for cited immutable versions and commit IDs. Do not create tags/releases until each target commit is verified and author-approved.
7. **Archive/workspace differences:** Document the v1.1 citation difference, stale “pending deposit” wording, v1.2 title variant, and working-paper PDF citation/fixity difference. New substantive artifacts need new version labels; never replace archived files silently.
8. **Experiment III archive:** Propose a complete freeze bundle containing protocol, exact prompts, schemas, coding manual, analysis plan, environment lockfile, manifest and checksums. Existing freeze remains historical.
9. **OSF version citation:** Document exact 55/51 vs 56/52 distinction and propose the intended immutable dataset citation. Do not edit OSF without approval.

**Exit criterion:** Every released artifact has an explicit version, provenance, scope/license status, citation and validation route.

## Phase 3 — P3 editorial and usability

- Update superseded pointers to v1.2 while preserving old drafts.
- Label partial/excerpted transcript files prominently.
- Restore omitted `t.co` URLs in the Experiment I table or state that display links are normalized.
- Add “in-window” to the `CITATION.cff` count summary.
- Standardize “pre-registered/preregistered” and Experiment II title variants.
- Add a machine-readable artifact inventory with canonical, superseded, partial, preregistered and published statuses.
- Add a report/data validation script.

## Required deliverables

- `REMEDIATION_PLAN.md` — this plan, updated with owner/status/dependencies.
- `PROPOSED_CHANGES.md` — exact before/after text and patch rationale for every proposed change.
- `VALIDATION_REPORT.md` — commands, environment, expected/actual results, limitations, and explicit tests not run.
- Optional supporting artifacts: proposed protocol, coding manual, schemas, scripts and synthetic test fixtures.

## Approval gates

- **Gate A:** approve scientific design changes before creating a new protocol freeze.
- **Gate B:** approve evidence/provenance statements and licensing choices.
- **Gate C:** approve repository patch and release/tag plan.
- **Gate D:** separately approve any merge, publication, Zenodo deposit or OSF amendment.

No gate is implied by completion of this planning branch.


## Current execution status (updated after CI)

- **Completed on this branch:** three core deliverables; P1 protocol revision proposal; functional-self evidence notice proposal; seven-run inventory; proposed coding and execution-log schemas; read-only validator; unit tests; GitHub Actions workflow.
- **Validation:** corrected CI run #6 passed 15 repository checks with zero failures on commit `f70c081ffd428463e84f87ddf2ffb21211557478`.
- **Still blocked on author/statistical decisions:** final Experiment III construct, common event text, control length rule, retry/attrition rules, primary estimator and exact test/CI; availability of missing raw pilot records; legacy run exclusion rationale.
- **Not done and not authorized:** edits to historical preregistration, raw observations, published papers/Zenodo records, OSF registration, license declarations, tags/releases, default branch, merge or data collection.


## Author decision — bounded approval (5 December 2026)

See [APPROVAL_DECISION.md](APPROVAL_DECISION.md). The author approved non-destructive, evidence-backed documentation and integrity tooling. The Experiment III construct is accepted only as a candidate direction; no executable protocol, new freeze, data collection, OSF amendment, Zenodo deposit, tag, or release is approved. Experiment III remains NO-GO pending the listed design/statistical decisions.


## Structural correction update — 5 December 2026

- **P1.1 A/B manipulation:** candidate v2 now holds the event actor, source, date and event text constant; only contextual framing changes. Construct validity and source-text confirmation remain open.
- **P1.1 / D control:** candidate v2 replaces the empty D arm with a neutral, length-matched context. Whitespace counts are equal; model-token and semantic equivalence are not yet established.
- **P2.07 freeze manifest:** repaired. The historical protocol now has an exact in-folder snapshot, manifest entry and automated hash check against `environment.json`.
- **Automated validation:** 10 Python unit tests and 16 repository integrity checks passed on main at commit `6b7f5fa046bb861a96cd5fb0a6dcbe83035540ef`.
- **Still NO-GO:** no new protocol freeze, statistical analysis plan, source-text confirmation, agent creation or data collection is approved by these structural fixes.


## Phoenix III candidate v3 — current disposition

- Candidate v2 is retired and marked `SUPERSEDED_DO_NOT_USE`; its D condition incorrectly added a library passage.
- Candidate v3 restores D as the probe alone. A/B/C context blocks are 120 whitespace-delimited words; full prompts are A=214, B=214, C=214, D=94.
- A and B use identical event text naming BJ Beyond as actor; only the contextual-framing wrapper differs.
- The primary estimand is narrowed to A versus B. A/C is secondary. Comparisons involving D are exploratory because D intentionally has no added context and is shorter.
- Historical 30 November protocol remains immutable; candidate v3 is a new prospective draft.
- Remaining freeze gates: author verification of event paraphrase against original X post; independent statistician approval of blocked randomization test/interval/multiplicity details; tokenizer/control review; executable agent creation and retrieval capability.
- Until those gates are met, Experiment III remains NO-GO. No prompts may be submitted and no data collected.

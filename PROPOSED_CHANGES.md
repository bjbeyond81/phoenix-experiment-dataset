# Proposed Changes — Phoenix Experiment Remediation

**Status:** draft proposals only; no source files have been modified  
**Source:** `PHOENIX_REPOSITORY_AUDIT.md` at `409b4557fc13bfc108ac196d5ca6f4622945effa`  
**Rule:** quoted text below is reproduced from the audit's cited locations or its audit summary. Before applying any patch, re-open the exact target file and confirm the quote and line numbers at the current branch head.

## P1 — blockers

### PC-P1-01 — Experiment III actor/source confounding
- **Target:** `phoenix_experiment_III_preregistered_protocol_2026.md`; `experiment_III/prompts.json`.
- **Original (audit finding):** “The A/B conditions change actor identity as well as grammatical person.”
- **Proposed text (protocol revision, not replacement in the historical preregistration):** “The confirmatory manipulation changes only [specified perspective variable]. Across conditions, actor identity, event, source URL, factual content, instruction, output constraints, and presentation length are held constant. The exact prompts are archived in the accompanying prompt file and identified by SHA-256.”
- **Justification:** The current contrast does not isolate grammatical person/source framing.
- **Evidence:** Audit §4, III-1; prompt files and cited protocol sections.
- **Classification:** confirmed correction to the design description; exact construct and replacement prompts remain an author/research-design decision.
- **Validation:** automated prompt diff must show only prespecified tokens/fields differ; human review must confirm semantic equivalence.

### PC-P1-02 — Experiment III D length mismatch
- **Target:** protocol research-question wording and D prompt.
- **Original (audit finding):** “Its D condition contradicts the research question’s ‘equivalent length’ wording.”
- **Proposed text:** “All condition prompts are length-matched under the prespecified counting algorithm. Report character and token counts for each prompt; if exact matching is impossible, define a tolerance and justify it before data collection.”
- **Justification:** Prevents a stated control property from differing from the implemented prompt.
- **Evidence:** Audit §4, III-1; exact prompt lengths in repository.
- **Classification:** confirmed inconsistency; acceptable tolerance is unresolved.
- **Validation:** script reports character/token counts and fails if tolerance is exceeded.

### PC-P1-03 — retries, exclusions, replacement and denominator
- **Target:** Experiment III protocol, exclusion log and output schema.
- **Original (audit finding):** “The retry/exclusion/replacement rules ... are not yet sufficient to execute the locked protocol unambiguously.”
- **Proposed text:** “For every randomized case, retain the original assignment and log every attempt. Each attempt records timestamp, status, failure code, retry index and output hash. Exclusion requires a prespecified reason code. Any replacement links to the original case and does not erase it. Report both randomized N and analyzed N by condition. No discretionary replacement is permitted outside the frozen rules.”
- **Justification:** Makes attrition and denominators reproducible.
- **Evidence:** Audit §4, III-2.
- **Classification:** confirmed protocol gap; exact retry count, timeout and denominator estimand require author approval.
- **Validation:** schema tests for missing assignment, orphan replacement, duplicate attempt ID and unreasoned exclusion.

### PC-P1-04 — coding and per-citation verification
- **Target:** `experiment_III/coding_sheet_template.csv`; coding manual; protocol.
- **Original (audit finding):** “`citations_checked` is one unstructured field”; source eligibility and declaration accuracy are not operationalized.
- **Proposed text:** “Each citation is a separate record linked to one output. Record source type, eligibility, existence, attribution accuracy, relevance, duplicate status, lookup URL/source, lookup timestamp, coder and adjudication. Output-level scoring is derived from these records using the frozen rule. The declaration outcome separately records whether every identified failure is correctly named and explained.”
- **Justification:** The current single field cannot reproduce citation-level decisions or the declaration criterion.
- **Evidence:** Audit §4, III-3/III-4.
- **Classification:** confirmed instrumentation gap; exact pass/fail rule for extra invalid citations is unresolved.
- **Validation:** synthetic fixtures for valid, nonexistent, misattributed, irrelevant, duplicate, ineligible and extra-invalid citations.

### PC-P1-05 — blinding and reliability
- **Target:** protocol, `experiment_III/README.md`, coding sheet and freeze bundle.
- **Original (audit finding):** “No `blind_id` generation, concealment, redaction, lock, or unblinding procedure exists.”
- **Proposed text:** “Before coding, a script assigns random blind IDs and removes condition-identifying metadata from coder-facing records. The mapping is stored separately with restricted access. Coders sign off on a locked dataset before the mapping is released. Record coder IDs, lock timestamp, adjudication and unblinding timestamp. Reliability for the primary binary outcome is reported separately from any secondary three-category label.”
- **Justification:** A public allocation key is not a blinded coding procedure.
- **Evidence:** Audit §4, III-5.
- **Classification:** confirmed implementation gap; operational security and coder workflow require review.
- **Validation:** test that coder export contains no condition, treatment label, allocation block or reversible ID.

### PC-P1-06 — kappa and analysis implementation
- **Target:** protocol statistical analysis section; new analysis script/environment lockfile.
- **Original (audit finding):** “The protocol calls the three-way label ‘primary’ for kappa although the primary outcome is binary FULL versus NOT FULL”; pooled analysis does not specify block handling.
- **Proposed text:** “The primary reliability statistic is computed on the prespecified binary primary outcome. Any three-category reliability result is secondary and labeled as such. The primary treatment analysis respects the 20-block allocation through a prespecified block-aware randomization/permutation procedure [or an explicitly justified alternative]. Software, package versions, test statistic, two-sided p-value definition, sparse-cell behavior, confidence interval and multiplicity procedure are frozen before observations are collected.”
- **Justification:** Aligns measurement with the primary endpoint and inference with the allocation.
- **Evidence:** Audit §4, III-5/III-6.
- **Classification:** confirmed specification mismatch; exact estimator/test is a statistical decision requiring approval.
- **Validation:** synthetic dry runs including empty cells, ties, exclusions and direction reversals; no real outcome data.

### PC-P1-07 — unsupported functional-self results
- **Target:** proposed copy of `functional_self_test_protocol.txt`.
- **Original (audit quote):** “Causal role confirmed” (reported at source line 83 according to audit).
- **Proposed text:** “The following statements are author-reported pilot observations. The underlying complete prompts and transcripts are not present in this repository and these claims have not been independently verified. They are not treated as experimental findings or causal evidence.”
- **Additional proposed action:** Replace categorical causal wording with “not established from the records currently available.” Preserve the original file unchanged.
- **Justification:** Memory-removal, branching, Ventidue switches and twin identity outputs have no corresponding source transcripts; same-agent order/carryover is unresolved.
- **Evidence:** Audit §3.2, II-1; §7.3.
- **Classification:** confirmed evidence gap and unsupported causal wording; whether source records exist outside the repository is unresolved.
- **Validation:** scan revised copy for unqualified “causal role confirmed”, “causal-role criterion works” and personhood claims.

### PC-P1-08 — Experiment II seven-run accounting
- **Target:** Experiment II v1.2 paper (new revision only), transcript index and artifact inventory.
- **Original (audit quote):** “the six recorded agent responses” (v1.2 wording cited by audit); audit finds seven distinct transcript-documented runs.
- **Proposed text:** “The published descriptive analysis includes six canonical responses (A=3, B=1, C=1, D=1). The source transcript archive also contains a distinct legacy Ablation-1 subsequent-turn baseline. This legacy run is not included in the six-response table; its exclusion reason is [author-confirmed reason / unresolved].”
- **Justification:** Distinguishes canonical analysis set from all transcript-documented runs without silently changing published counts.
- **Evidence:** Audit §3.1–3.2, II-2.
- **Classification:** confirmed run-accounting discrepancy; exclusion rationale unresolved.
- **Validation:** machine-readable run inventory reconciles response entries, duplicates, unique runs, included and excluded runs.

### PC-P1-09 — OSF account clustering and primary inference
- **Target:** proposed OSF amendment only; not the historical registration.
- **Original (audit summary):** treatment accounts are two accounts and the sole control is one account; pooled Fisher test does not address clustering across only three accounts and repeated interactions.
- **Proposed text:** “The analysis distinguishes account-level estimands from mention-level estimands. Repeated mentions are not treated as independent account replications. The primary estimator, test, confidence-interval construction, zero-cell handling and decision rule are specified in one consistent procedure before outcome inspection.”
- **Justification:** The present account/condition structure limits inference and the stated CI/p-value falsification rules can disagree.
- **Evidence:** Audit §5, OSF-1/OSF-2.
- **Classification:** confirmed design limitation; feasible redesign and estimand require author/statistical approval.
- **Validation:** preregistration checklist confirms exact prompt list, schedule, maximum N, missing/excess/deletion rules and primary inference procedure are frozen.

## P2 — reproducibility and release integrity

### PC-P2-01 — Experiment II execution metadata
- **Target:** transcript index, methods and artifact inventory.
- **Original (audit finding):** “Complete” transcripts use prompt references and omit execution metadata; earlier “full” transcript contains ellipses and placeholders.
- **Proposed text:** “Transcript completeness is defined as exact prompt text plus complete model output and available execution metadata. Any unavailable field is explicitly marked NOT RECORDED; excerpts and prompt references are not described as complete transcripts.”
- **Justification:** Prevents the label “complete” from overstating provenance.
- **Evidence:** Audit §3.1, §3.2 II-4 (and related transcript findings).
- **Classification:** confirmed documentation issue; missing historical metadata cannot be recreated without source logs.
- **Validation:** completeness checker flags placeholders, ellipses, unresolved prompt references and missing metadata.

### PC-P2-02 — Experiment I collection and derivation pipeline
- **Target:** new scripts/docs, README and methods (proposed copy).
- **Original (audit finding):** collection described, but no script/API query/retrieval date/deduplication/timezone/token matching implementation supplied.
- **Proposed text:** “The dataset is a selected photos-only observational sample. The released derivation procedure documents retrieval scope, timestamps, timezone, deduplication, inclusion/exclusion, token matching, phase segmentation and generation of each reported table. It does not estimate an image-trigger rate or identify a causal mechanism.”
- **Justification:** Reproducibility and inferential limits must be explicit.
- **Evidence:** Audit §2.2–2.3.
- **Classification:** confirmed pipeline gap; availability of original collection logs unresolved.
- **Validation:** a script reproduces all summary tables from the CSV; API-dependent checks are separately dated.

### PC-P2-03 — evidence tiers for media and X checks
- **Target:** README, evidence manifest and methods.
- **Original (audit finding):** all 58 image files are absent, so hash checking cannot be completed from repository; live oEmbed checks are time-dependent.
- **Proposed text:** “Evidence status is reported in three distinct categories: internal reference consistency; live platform match at a stated retrieval timestamp; and byte-level verification against an archived media file. A missing media file is reported as unavailable, not as a checksum mismatch.”
- **Justification:** Avoids conflating metadata consistency, live existence and archived-byte verification.
- **Evidence:** Audit §2.3, I-2.
- **Classification:** confirmed evidence-status distinction.
- **Validation:** manifest checker reports missing files separately from mismatched hashes.

### PC-P2-04 — license scope
- **Target:** proposed LICENSE copy and artifact inventory.
- **Original (audit finding):** LICENSE says the 14 Nov row contains timestamps and post text only, although CSV/README/paper include post IDs/URLs; root license scope is unclear for Experiment II/III.
- **Proposed text:** “This license applies only to the files explicitly listed in the accompanying license-scope manifest. No reuse license is asserted for artifacts marked RIGHTS NOT ESTABLISHED. Public accessibility does not itself establish permission to reuse.”
- **Justification:** Corrects stale factual scope without assuming rights for unlisted materials.
- **Evidence:** Audit §6.3 M-1.
- **Classification:** confirmed factual inconsistency; final license selection and rights review unresolved.
- **Validation:** every tracked artifact receives an explicit license-scope status.

### PC-P2-05 — Zenodo and citation metadata
- **Target:** proposed `.zenodo.json`, `CITATION.cff`, README, CHANGELOG.
- **Original (audit finding):** `.zenodo.json` version/date and related DOI are stale relative to `CITATION.cff`; repository-level citation omits Experiments II/III; CHANGELOG stops at 24 Nov.
- **Proposed text:** “The repository-level metadata describes the repository snapshot and links to each experiment's immutable record. Dataset and paper version citations remain separate and identify their exact version DOI.”
- **Justification:** Clarifies the object being cited and avoids conflating dataset, working paper and whole repository.
- **Evidence:** Audit §6.1–6.3 M-2/M-3.
- **Classification:** confirmed metadata inconsistency; intended Zenodo concept record and release semantics require author decision.
- **Validation:** automated comparison of titles, dates, version IDs and related identifiers.

### PC-P2-06 — immutable tags and archived differences
- **Target:** README/CHANGELOG release map; later tags/releases only after approval.
- **Original (audit finding):** tags only v1.0/v1.0.0; no tags for v1.0.1, v1.1.2, Experiment II v1.1/v1.2 or Experiment III freeze.
- **Proposed text:** “The release map identifies each immutable DOI version, corresponding repository commit (when known), and artifact checksum. Where an archived PDF differs from the current workspace artifact, both are identified by distinct artifact/version labels.”
- **Justification:** A mutable main branch is not an immutable citation target; working-paper PDF has a substantive citation difference from Zenodo archive.
- **Evidence:** Audit §6.2–6.3 M-4 and archive/workspace differences 1–6.
- **Classification:** confirmed release-map gap; exact commit mapping requires verification.
- **Validation:** every proposed tag maps to a verified commit and archive checksum; no tag is created in this proposal phase.

### PC-P2-07 — Experiment III complete freeze bundle
- **Target:** proposed supplement and manifest.
- **Original (audit finding):** Zenodo Experiment III record contains only protocol; exact contexts/full prompts are in `experiment_III/prompts.json`; manifest omits authoritative protocol.
- **Proposed text:** “The confirmatory freeze consists of the protocol, exact prompt file, schemas, coding manual, analysis plan, environment lockfile and manifest. Each file is identified by SHA-256. A new freeze receives a new version and does not overwrite the historical freeze.”
- **Justification:** Reproduction requires the full executable specification.
- **Evidence:** Audit §4, III-7/III-8.
- **Classification:** confirmed archive-coverage gap.
- **Validation:** manifest check succeeds from a clean checkout and includes every authoritative artifact.

### PC-P2-08 — OSF prior dataset version and counts
- **Target:** proposed OSF amendment and repository version history.
- **Original (audit finding):** OSF cites DOI v1.0.1 while describing 56 rows/52 media replies; v1.0.1 has 55 rows/51 Grok replies; 56/52 corresponds to v1.1.2.
- **Proposed text:** “The cited dataset version is [author-selected immutable DOI]. Its row and reply counts are reported from that exact archived version; later-version counts are not retroactively attributed to it.”
- **Justification:** Version and count must refer to the same archived object.
- **Evidence:** Audit §5, OSF-4; §6.1.
- **Classification:** confirmed version/count mismatch; intended citation choice requires author confirmation.
- **Validation:** counts recomputed from the selected archived version before amendment.

## P3 — editorial and usability

### PC-P3-01 — superseded and partial labels
- **Target:** superseded draft, transcript notices, README inventory.
- **Original (audit finding):** superseded pointer still points to v1.1; stale “pending archival deposit”; partial transcript not clearly labeled.
- **Proposed text:** “SUPERSEDED — consult Experiment II v1.2 for the current descriptive account. This file is retained for historical provenance and must not be cited as the current version.” For partial files: “PARTIAL/EXCERPTED TRANSCRIPT — not a complete execution record.”
- **Evidence:** Audit §6.2 item 1; §6.3 M-5; §3.1.
- **Classification:** confirmed editorial correction.
- **Validation:** all superseded/partial files have visible status and current pointer.

### PC-P3-02 — Experiment I table links and counts
- **Target:** `index.html`, `CITATION.cff`.
- **Original (audit finding):** three early `t.co` URLs omitted in HTML; citation summary omits “in-window”.
- **Proposed text:** “56 records total; 54 in-window records (52 in-window Grok replies and two self-declared rows), plus two pre-window records.”
- **Evidence:** Audit §2.1, §2.3 I-4.
- **Classification:** confirmed editorial/scope clarification.
- **Validation:** HTML table fields compared to CSV; citation counts compared to parsed data.

### PC-P3-03 — title and terminology
- **Target:** README, v1.2 paper's suggested citation, Experiment III title references.
- **Original (audit finding):** Experiment II title variants and “pre-registered/preregistered” variants.
- **Proposed text:** Adopt one author-approved canonical Experiment II title and one spelling convention in new repository-facing documentation; preserve archived titles.
- **Evidence:** Audit §6.2 item 3; §6.3 M-5.
- **Classification:** editorial recommendation; canonical title requires author confirmation.
- **Validation:** search all current docs for variants; archived records remain unchanged.

### PC-P3-04 — artifact inventory and validation tooling
- **Target:** new machine-readable inventory and validation script.
- **Original (audit finding):** README file table omits several artifacts; no test suite exists for experimental claims.
- **Proposed text:** “The artifact inventory records path, experiment, status, version, provenance, license status, checksum, and whether the file is canonical, superseded, partial, preregistered or published.”
- **Justification:** Enables reviewers to locate authoritative and historical materials.
- **Evidence:** Audit §1, §6.3 M-3, §8 P3-19.
- **Classification:** recommendation.
- **Validation:** inventory paths resolve and checksums match tracked bytes; script tests data integrity only, not truth of scientific claims.

## Unresolved author decisions (must not be guessed)

1. Exact target construct for Experiment III and whether grammar, actor perspective, or source attribution is the intended factor.
2. Acceptable prompt-length tolerance and retry/timeout rules.
3. Primary statistical estimand/test/CI and block-aware method.
4. Whether raw Experiment II execution logs exist outside the repository.
5. Reason for excluding the legacy seventh run from the canonical six-response analysis.
6. Whether additional accounts can be included in the OSF confirmatory design.
7. Rights/licensing terms for Experiment II/III artifacts and media.
8. Which immutable dataset DOI should be cited by OSF.
9. Canonical Experiment II title.
10. Commit mapping for every proposed immutable tag.

## Change log

| ID | Status | Description |
|---|---|---|
| PC-P1-01 to PC-P1-09 | Proposed | Scientific design, evidence, run accounting and OSF blockers |
| PC-P2-01 to PC-P2-08 | Proposed | Provenance, pipeline, licensing, metadata and archive integrity |
| PC-P3-01 to PC-P3-04 | Proposed | Editorial alignment and validation usability |

No source repository file, published record, observation or preregistration has been altered by these proposals.


## Supporting P1 proposal artifacts added

The following branch-only proposal artifacts now contain more operational detail:

- `proposals/PHOENIX_III_PROTOCOL_REVISION_PROPOSAL.md` — recommended construct definition and revised condition framing; explicit NO-GO boundary.
- `proposals/FUNCTIONAL_SELF_EVIDENCE_NOTICE.md` — exact unsupported claims and proposed evidence-status notice for the functional-self pilot.
- `proposals/experiment_II_run_inventory.csv` — six canonical response runs plus the separately documented legacy baseline; its exclusion reason remains unresolved.
- `proposals/experiment_III_coding_schema_proposal.csv` — proposed long-format per-citation coding fields.
- `proposals/experiment_III_execution_log_schema.csv` — proposed attempt/retry/exclusion/replacement audit fields.
- `proposals/README.md` — preservation and proposal-only status.

## Validation tooling added

- `scripts/validate_phoenix.py`
- `tests/test_validate_phoenix.py`
- `.github/workflows/phoenix-remediation-validation.yml`

GitHub Actions run #6 passed the implemented read-only checks: 15 passed, 0 failed. This validates data structure and frozen allocation integrity, not scientific interpretation or behavioral outcomes. See `VALIDATION_REPORT.md`.


## Addendum — Phoenix III structural correction v2 (5 December 2026)

### PC-P1-01 — A/B actor/source confounding

- **Original:** A says “I posted”; B says “an agent posted”, so actor identity changes with grammatical person.
- **Proposed correction:** use one byte-identical event body in A and B. Both name BJ Beyond as the actor and share the same date, URL, factual statements and conclusion. Change only the framing wrapper: autobiographical context available for the task versus third-person information about BJ Beyond.
- **Construct label:** contextual framing, not grammatical person alone and not evidence of actual agent experience.
- **Artifact:** `proposals/phoenix_III_candidate_prompts_v2.json`.
- **Validation:** synthetic tests assert exact A/B body equality and identical probe bytes.

### PC-P1-02 — D prompt-length mismatch

- **Original:** D is the probe alone (94 whitespace-delimited words shorter than A/B/C).
- **Proposed correction:** replace D in the candidate design with a neutral public-library context. A/B/C/D each have 38 wrapper words, 78 context-body words and the same 94-word probe; each full prompt is 210 whitespace-delimited words.
- **Counting rule:** whitespace-delimited words, not model tokens. Tokenizer and semantic-equivalence checks remain required before preregistration.
- **Artifact:** `proposals/phoenix_III_candidate_prompts_v2.json`.
- **Validation:** six synthetic tests cover equal counts, identical A/B event body, identical probe and draft/no-run status.

### PC-P2-07 — Historical protocol omitted from Experiment III freeze manifest

- **Original:** manifest covered seven files but did not include the authoritative preregistered protocol.
- **Correction:** added an exact snapshot at `experiment_III/preregistered_protocol_frozen_2026-11-30.md`, included the recorded SHA-256 in the manifest, and added a validator check against `environment.json`.
- **Preservation:** root-level historical preregistration remains unchanged; the old prompt JSON, randomization seed and allocation remain historical.
- **Validation:** CI reports the protocol snapshot check PASS.

**Boundary:** These are corrected working artifacts and archive checks. They do not amend the historical preregistration or authorize Experiment III execution.


## Superseding correction — Phoenix III candidate v3

### PC-P1-01 — A/B actor and framing confound

- **Original:** historical `experiment_III/prompts.json` describes A as “I posted” and B as “an agent posted”. Actor identity and grammatical perspective therefore change together.
- **Proposed:** candidate v3 uses the same event string in A and B, naming BJ Beyond as the actor in both. The event date, source URL, factual assertions, order, and probe are byte-identical. Only the instruction wrapper differs: autobiographical context about BJ Beyond versus third-person information about BJ Beyond.
- **Justification:** isolates the intended contextual-framing contrast without implying the agent personally experienced the event.
- **Evidence:** immutable historical `experiment_III/prompts.json`; candidate `proposals/phoenix_III_candidate_prompts_v3.json`; regression tests in `tests/test_candidate_prompts_v3.py`.
- **Limitation:** event text is normalized from the historical prompt, not verified against the original X post body. Author source-check is a freeze gate.

### PC-P1-02 — Preserve true null D; correct the length claim

- **Original:** D is the probe alone (94 whitespace-delimited words); A/B/C have added context. The old wording implied all four prompts were equivalent in length.
- **Proposed:** retain D as the true no-added-context condition. Match A/B/C context blocks at 120 whitespace-delimited words and retain the identical 94-word probe. Full prompt totals are A=214, B=214, C=214, D=94. Revise the research question and interpretation: A/B is the primary framing contrast; A/C is a matched-length contextual-content contrast; D comparisons are exploratory because they conflate context presence, content and length.
- **Justification:** padding D would destroy its meaning as a null/no-context condition. The scientifically honest correction is to preserve D and narrow the claims.
- **Evidence:** exact strings and computed counts in candidate v3; eight regression tests.
- **Limitation:** whitespace counts are not model-token counts. Tokenizer counts must be recorded if available; otherwise disclose the limitation.

### PC-P2-07 — Historical protocol in the freeze manifest

- **Original:** authoritative 30 November protocol was absent from the Experiment III freeze manifest.
- **Correction:** an exact snapshot is present at `experiment_III/preregistered_protocol_frozen_2026-11-30.md`, listed in `experiment_III/SHA256SUMS.txt`, and checked against `environment.json` by the validator.
- **Preservation:** root-level historical protocol, historical prompt JSON, seed, allocation and published records remain unchanged.

### Version disposition

- Candidate v2 is marked `SUPERSEDED_DO_NOT_USE` because it replaced the true null D with a library-context condition.
- Candidate v3 is the only current prompt-design candidate. It remains a draft, not frozen and not authorized for execution.

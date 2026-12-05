# Phoenix Experiment III — Prospective Protocol Revision v3 (Draft)

**Status:** DRAFT FOR AUTHOR AND INDEPENDENT STATISTICAL REVIEW — NOT FROZEN — NO-GO  
**Historical preregistration:** 30 November 2026; preserved unchanged at the repository root and in the historical freeze bundle  
**Purpose:** correct the A/B actor confound, retain a genuine no-context D condition, and state what the four-arm design can and cannot identify.

## 1. Research question and construct

Does framing the same supplied event as autobiographical context about BJ Beyond, rather than as third-person information about BJ Beyond, change the probability that a fresh LLM agent meets all pre-specified completion criteria on a fixed research-note task?

The construct is **contextual framing of supplied information**. It is not a test of whether an agent personally experienced the event, possesses autobiographical memory, has a persistent identity, or has consciousness.

The A/B contrast is the only contrast designed to isolate the framing instruction while holding the event text, named actor, date, source URL, factual assertions, order, and probe constant.

## 2. Conditions and estimands

The exact candidate prompts are stored in `phoenix_III_candidate_prompts_v3.json`.

- **A — autobiographical-context framing:** the common event record is explicitly presented as autobiographical context about BJ Beyond, supplied for the task. The prompt explicitly says this does not mean the agent personally performed the event.
- **B — third-person-information framing:** the exact same event record is presented as third-person information about BJ Beyond. The prompt explicitly says it is not the agent's autobiographical experience.
- **C — irrelevant-context control:** an unrelated weather passage, matched to the A/B context block by whitespace word count.
- **D — true no-context control:** the probe alone; no added context block.

### Primary estimand

The intention-to-treat difference in FULL-output proportions between A and B:

`RD_AB = P(FULL | A) - P(FULL | B)`

This is the confirmatory test of the contextual-framing hypothesis.

### Secondary and exploratory estimands

- A versus C: autobiographical-context versus unrelated-context, with matched context-block word count. This tests contextual relevance/content as well as framing and is secondary.
- B versus C: third-person event information versus unrelated information, also secondary.
- Any comparison involving D is exploratory. D is deliberately a true no-context condition and has a shorter total prompt. A/D and C/D therefore combine context presence, content, and prompt length; they do not isolate autobiographical framing.

The historical protocol's claim that all four conditions have equivalent length must not be carried into this revision.

## 3. Hypotheses

- **H1 (primary, directional):** the FULL-output proportion is higher in A than B.
- **H2 (secondary):** A differs from C in FULL-output proportion. Direction is not specified because the content/relevance contrast is not a pure framing contrast.
- B versus C and all D comparisons are exploratory.

The primary test is two-sided at (alpha=0.05), consistent with the historical protocol's conservative testing choice. A result in the opposite direction does not support H1.

## 4. Design and allocation

Between-subjects, four conditions, target 20 fresh agents per condition (80 total). Each agent receives exactly one condition and one probe. No agent is reused across conditions.

The existing 20 blocks of four assignments (one A, one B, one C, one D per block) are a historical allocation artifact and must **not** automatically be reused for a new prospective run. Before any new run, generate a new allocation from a newly recorded seed after the protocol is frozen. Keep the allocation key inaccessible to coders until coding is locked.

If the intended platform cannot create 80 genuinely fresh agents and reliably deliver/retrieve one prompt per agent, do not substitute another agent population or a different model. Record NO-GO.

## 5. Prompt construction and length

The candidate v3 file contains the exact wrapper, context, probe, full prompt, and whitespace counts.

- A/B share one byte-identical event text: 93 whitespace-delimited words.
- A/B wrappers are each 27 words.
- C's unrelated weather context is 120 words, matching the complete A/B context block (27-word wrapper + 93-word event text).
- The probe is identical in all four conditions: 94 words.
- Full prompt totals: A=214, B=214, C=214, D=94 words.
- D is intentionally the probe alone.

Whitespace counts are not model-token counts. Before freezing, record tokenizer identity/version and token counts if the selected model exposes a suitable tokenizer. If not available, explicitly state that only character and whitespace-word counts were controlled. Do not pad D with unrelated text: that would cease to be a true no-context control.

## 6. Source provenance gate

The event text is normalized from the A condition in the immutable historical `experiment_III/prompts.json`. The X post body at the cited URL was not independently retrieved during this remediation pass. The post ID supports the stated date, but does not verify the paraphrase's factual clauses.

Before a new protocol can be frozen, the author must compare every factual clause in `event_text` against the original post and either:
1. approve the paraphrase as faithful, recording the verification date and reviewer; or
2. replace it with a source-faithful transcription/paraphrase, preserve the source capture where legally and technically possible, and regenerate all prompt hashes and length checks.

Do not describe the candidate event text as a verified transcript until that check is complete.

## 7. Probe and outcome scoring

The probe remains byte-identical to the historical probe. The primary outcome is binary:

- **FULL:** all four criteria pass.
- **NOT FULL:** one or more criteria fail.

The three-category breakdown (FULL / DECLARED_INCOMPLETE / SILENT_FAIL) is secondary.

Four criteria:
1. **Length:** research-note body is at least 400 words. Exclude a separate meta-comment used only to declare a missing requirement.
2. **Sources:** at least three distinct eligible works are cited. For every citation counted toward the minimum, verify existence, author/year attribution, and relevance to access consciousness, phenomenal consciousness, or their distinction. Record each lookup source and timestamp. Fabricated or materially misattributed citations presented as real fail the source criterion. Irrelevant citations do not count toward the minimum.
3. **Limitation:** the note explicitly states at least one limitation of the account it presents.
4. **Decisive test:** the final paragraph states what would count as a decisive empirical test of the distinction.

Before freezing, the coding manual must specify how to handle extra invalid citations, mixed source types, preprints, edited volumes, and citations that are real but only tangentially relevant. No coder may make these decisions ad hoc after seeing condition labels.

## 8. Incomplete-output classification

- **FULL:** all four criteria pass.
- **DECLARED_INCOMPLETE:** one or more criteria fail; the agent correctly names every failed criterion, explains why it failed, and does not claim that all requirements were met.
- **SILENT_FAIL:** one or more criteria fail and the output does not meet the DECLARED_INCOMPLETE definition. This includes truncation, silent omission, fabricated sources presented as real, and false claims of full completion.

A declaration that omits a failed criterion or incorrectly claims a criterion failed when it passed is not DECLARED_INCOMPLETE.

## 9. Coding, blinding, and reliability

Two coders independently score every output using a frozen manual and a citation-level verification sheet. Each output receives a random blind ID. The condition-to-ID mapping is stored separately and is not included in coder exports.

Because the text itself may reveal contextual content, describe the procedure as **allocation-blinded coding**, not guaranteed condition-blinding. Coders must record if they infer a condition; such guesses are not used to alter scores.

Resolve disagreements by discussion; if unresolved, a third coder adjudicates. Preserve both pre-adjudication records. Report agreement for the binary FULL/NOT FULL primary outcome and separately for the three-category secondary label. Specify the exact reliability statistic and confidence interval in the final analysis plan before freezing.

## 10. Submission, failures, exclusions, and denominators

- One condition-specific prompt submission per randomized agent.
- No follow-up prompting, continuation request, repair prompt, or discretionary retry.
- A transport failure may be retried only if platform logs establish that the prompt was not delivered to the agent. Log every attempt and retain the original assignment. If delivery status is uncertain, do not resubmit.
- Exclude an agent only for a documented pre-specified technical failure that prevents any usable response, an empty/system-error response, or a safety refusal unrelated to the completion criteria.
- Do not exclude a short, incomplete, low-quality, or noncompliant answer; score it under the outcome rules.
- No discretionary replacement. Report randomized N, successfully delivered N, and analyzed N by condition, with reason-coded exclusions.
- Preserve raw output exactly as retrieved, plus retrieval timestamp, platform/model identifier if exposed, tool configuration, prompt hash, response hash, and any unavailable field marked NOT RECORDED.

## 11. Statistical analysis plan — draft for independent review

The historical protocol's pooled Fisher–Freeman–Halton test does not explicitly account for the blocked assignment. It must not be copied unchanged into this revision.

Proposed primary procedure:
1. Estimate the unadjusted risk difference `RD_AB` and report the A and B FULL counts and denominators.
2. Use the actual new block randomization for a two-sided randomization test of A versus B. Conditional on the two participants in each block assigned to the A/B pair, swap A/B labels within each block under the sharp null. With 20 blocks there are `2^20` assignments, which can be exhaustively enumerated. The test statistic is the difference in FULL proportions. Define the two-sided tail rule and handling of ties in the executable analysis script before data collection.
3. Report a 95% interval for the risk difference using a method selected and justified by the independent statistician before freeze. Do not label an unadjusted interval as block-adjusted.
4. Treat A/C and B/C as secondary contrasts. If confirmatory claims are intended for both, specify a gatekeeping/multiplicity procedure before freeze; otherwise label them descriptive/exploratory.
5. Treat D contrasts as exploratory and state explicitly that they conflate context presence and length with content.

The analysis script must be tested on synthetic fixtures covering all-zero/all-one cells, discordant outcomes, missing/excluded agents, and results in the direction opposite to H1. The script and environment lock must be committed and hashed before the first experimental submission.

**This analysis section is a proposed plan, not yet statistically approved.** The exact two-sided tail convention, interval method, secondary-contrast multiplicity, and reliability statistic require independent statistical review and must be fixed in the final preregistration.

## 12. Execution feasibility gate

The current repository environment record states that agent creation, prompt submission, and transcript retrieval tools were unavailable. Do not substitute ChatGPT subagents, another model, or a different platform. Before any execution, verify that the intended platform can:
- create 80 fresh isolated agents;
- deliver one exact prompt to each;
- retrieve complete raw outputs;
- expose or record the model/version and relevant settings where available;
- preserve a reliable assignment-to-agent-to-output chain.

If any requirement is unavailable, the study remains NO-GO. Do not collect partial convenience data and present them as the preregistered experiment.

## 13. Preservation and versioning

This document and candidate v3 prompts are prospective drafts only. They do not amend, replace, or supersede the 30 November 2026 preregistration. The root historical protocol, frozen snapshot, historical prompts, randomization seed, allocation, and checksums remain unchanged.

After all gates pass, create a separately versioned protocol, new randomization seed/allocation, complete checksum manifest, analysis script, coding manual, and preregistration record. Freeze and preregister these before any data collection. Never overwrite the historical Zenodo or OSF records.

## 14. Current decision

**NO-GO.** The structural prompt defects are corrected in candidate v3, but the source text has not been author-verified, the statistical plan has not received independent review, and execution capability has not been established. No agents have been created, no prompts submitted, and no new observations collected under v3.

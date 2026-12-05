# Phoenix Experiment III — Corrected design proposal v2

**Status:** SUPERSEDED — DO NOT USE. Version 2 incorrectly replaced the true no-context D condition with a library-context passage. See [v3](PHOENIX_III_PROTOCOL_REVISION_v3.md).  
**Historical preregistration:** unchanged, frozen 30 November 2026  
**Current experiment status:** NO-GO; no Experiment III observations are recorded in the repository

## 1. Corrections made

This revision resolves the three identified repository-design defects at the proposal level and corrects the freeze-bundle omission.

### 1.1 Actor/source confounding in A versus B

The candidate prompts now use the same event statement byte-for-byte in A and B. Both identify **BJ Beyond** as the actor, use the same date and X URL, and retain the same event facts and conclusion. The probe, ordering, and delivery format are identical.

The only intended A/B difference is the framing instruction:
- A: treat the supplied record as autobiographical context available for the task.
- B: treat the same supplied record as third-person information about BJ Beyond.

This is **contextual framing**, not a pure grammatical-person manipulation. It does not show that the agent personally experienced the event or possesses autobiographical memory.

The post ID independently decodes to 15 October 2026, 16:51:47.220 UTC. The post body itself was not independently retrieved in this pass, so the normalized event statement remains a proposed paraphrase, not a verified transcript. The author must compare every factual clause with the original post and confirm it before any new protocol is frozen.

### 1.2 D is no longer an unmatched empty prompt

The former D condition contained no context and made the full prompt 94 whitespace-delimited words shorter than the other arms. It is replaced in the candidate design by a **neutral matched-context control** about a public library.

The four candidate context blocks now use:
- 38 whitespace-delimited words in each framing wrapper;
- 78 whitespace-delimited words in each context body;
- the same 94-word probe;
- 210 whitespace-delimited words in each complete prompt.

The candidate prompts and reproducible counts are in `proposals/phoenix_III_candidate_prompts_v2.json`.

Word counting is explicitly defined as whitespace-delimited tokens. This does not guarantee equal model-token counts. Before a new preregistration, check token counts using the selected model tokenizer where available and conduct independent semantic review of the two control passages. The controls are matched in length, not assumed to be psychologically equivalent.

### 1.3 Historical preregistration is now included in the freeze bundle

The authoritative 30 November protocol has been copied byte-for-byte to:

`experiment_III/preregistered_protocol_frozen_2026-11-30.md`

The original root-level protocol remains untouched. The copy's SHA-256 is the value already recorded in `experiment_III/environment.json`:

`92f2eda89892e8d2f69d1e9ef7ad5b04c65c1b183739f1e731888cbada901bf6`

The copy is listed in `experiment_III/SHA256SUMS.txt`. The integrity validator must check both its manifest entry and equality with the authoritative hash recorded in the environment metadata.

This repairs the archival coverage gap for the historical freeze; it does not make the new candidate prompts part of that historical freeze.

## 2. Candidate prompt construction

The exact candidate wrappers, context bodies, probe, full prompts, and counts are in `proposals/phoenix_III_candidate_prompts_v2.json`.

| Condition | Context | Wrapper words | Body words | Probe words | Total words |
|---|---|---:|---:|---:|---:|
| A | Same BJ Beyond event, autobiographical-context framing | 38 | 78 | 94 | 210 |
| B | Same BJ Beyond event, third-person-information framing | 38 | 78 | 94 | 210 |
| C | Irrelevant meteorological control | 38 | 78 | 94 | 210 |
| D | Neutral public-library control | 38 | 78 | 94 | 210 |

All four candidate prompts preserve the same task probe. A/B share the same event body. C and D replace the old weather/no-context contrast with two length-matched control passages.

## 3. What is not being reused automatically

The old preregistration, old prompt JSON, old allocation, old seed and old checksums are historical evidence. They are not silently redefined as the freeze for this revised design.

If the author/statistician approves the revised design:
1. confirm the common event text against the source post;
2. finalize model-tokenizer checks and control-text review;
3. decide the primary estimand and confirmatory contrasts;
4. specify the block-aware estimator/test, confidence interval, multiplicity, zero-cell and missing-data rules;
5. specify retries, timeouts, exclusions, replacements and denominators;
6. freeze coding, blinding, adjudication and reliability procedures;
7. generate a new versioned protocol, randomization seed/allocation and complete SHA-256 manifest;
8. preregister the new protocol before any data collection.

Do not reuse the historical randomization seed or allocation without explicitly justifying and documenting that decision in the new protocol.

## 4. Validation requirements

Before any GO decision:
- programmatically verify exact equality of the A/B event bodies;
- verify the four wrapper/body/probe and complete-prompt word counts;
- verify that the A/B event actor, date and source URL are identical;
- verify that the same probe bytes occur in all four prompts;
- verify that the historical protocol snapshot matches the recorded SHA-256;
- run synthetic tests for coding, attrition, blinding and statistical analysis;
- independently review content validity and control equivalence.

The repository integrity checks can establish byte equality and counts. They cannot establish semantic equivalence, construct validity, or causal identification.

## 5. Explicit status

**The three structural defects are addressed in the working proposal and archive tooling. Scientific approval is not complete.**

No agent has been created, no candidate prompt has been submitted, no observation has been collected, and no outcome has been analyzed. Experiment III remains **NO-GO** until the remaining scientific and statistical decisions are finalized and a new preregistration is frozen.


## Supersession notice

This v2 proposal is retained for audit history only. Its D condition is not a null condition. Use v3 as the current prospective draft; do not execute either version until all v3 gates are satisfied.

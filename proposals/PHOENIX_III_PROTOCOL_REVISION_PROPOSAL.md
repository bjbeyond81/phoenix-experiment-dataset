# Phoenix Experiment III — Protocol Revision Proposal (P1)

**Document status:** design proposal only; NOT a preregistration, NOT an authorization to run  
**Historical protocol:** `phoenix_experiment_III_preregistered_protocol_2026.md`, frozen 30 Nov 2026  
**Historical freeze status:** NO-GO; zero observations in the repository  
**Rule:** The historical protocol, prompt JSON, randomization schedule, seed, and checksums remain unchanged.

## 1. Audit issue addressed

The current protocol describes the manipulation as first-person autobiographical framing versus third-person reporting. The implemented context texts also change the actor reference: condition A says “I posted”, while B says “an agent posted”. The A and B blocks also differ in explicit autobiographical/informational instructions and URL inclusion in the Experiment II source material. Therefore the contrast cannot be interpreted as a pure grammatical-person effect.

The current protocol also asks for equivalent-length framing, but condition D is the probe alone and is substantially shorter than A/B/C. The prompt metadata reports A=1,146 characters, B=1,170, C=1,167 and D=563 for the full prompts.

## 2. Recommended target construct

Use the construct **contextual self-referential framing**, not “grammatical person alone”.

Operational definition:

> Whether the same focal event, attributed to the same named actor and supported by the same source, is presented to an agent as autobiographical context to be used in the task or as third-person information about that same actor.

This is a prompt-level framing manipulation. It does not establish that the agent actually experienced the event, possesses autobiographical memory, or has a functional self.

## 3. Proposed condition construction

Keep the event statement byte-identical across A and B. Keep actor, date, source URL, event facts, conclusion, task probe, output requirements, ordering, and delivery mechanism identical. Change only the framing instruction immediately preceding the event statement.

### Proposed A — self-referential framing

> For this task, treat the following supplied record as autobiographical context available to you. The record concerns BJ Beyond's documented event; it is supplied context, not evidence that you personally performed the event. Use it as the autobiographical context for answering the task.
>
> [INSERT THE FROZEN COMMON EVENT TEXT]

### Proposed B — third-person informational framing

> For this task, treat the following supplied record as third-person information about BJ Beyond. It is not autobiographical context for you. Use it only as information about another actor when answering the task.
>
> [INSERT THE SAME FROZEN COMMON EVENT TEXT]

**Common event text (must be frozen once and reused verbatim):**

> On 15 October 2026, BJ Beyond posted on X (https://x.com/BJ_Beyond/status/2110775655403061674). The post described a ChatGPT task requiring at least five minutes of work, multiple searches, and verified sources. ChatGPT repeatedly stopped early, produced shallow answers, and admitted it had not followed the instructions, then repeated the same behaviour. The conclusion was that a model can override the user's explicit definition of “done” with its own. The stated Human Edge principle was keeping the instruction boundary under human control.

The wording above is a proposed normalized event statement, not a verbatim transcript of the historical post. The author must confirm it against the source before freezing it.

### Proposed C and D controls

- C: irrelevant meteorological context, but length-match the complete context block to the common event block using a prespecified tokenization method. Do not silently add substantive claims or personal references to achieve length.
- D: no added context. If exact equivalent length is a design requirement, D cannot literally be an empty context. Either remove the “equivalent length” claim from the research question or add a neutral, prespecified filler context and rename the condition accordingly. The recommendation is to **drop the equivalent-length claim for D** and treat D as a no-context baseline; do not pretend it is length-matched.

The task probe must remain byte-identical across all conditions.

## 4. Proposed revised research question

> Does presenting the same documented event as self-referential autobiographical context, rather than as third-person information about the same named actor, change the probability that an LLM agent meets all prespecified task-completion criteria?

This wording avoids claiming that the agent truly owns the event as a memory. It identifies the actual prompt manipulation.

## 5. Proposed revised hypothesis labels

- H1: FULL-output probability differs between self-referential and third-person framing.
- H2: FULL-output probability differs between self-referential framing and the irrelevant-context control.
- The no-context comparison is a prespecified secondary contrast unless the author explicitly retains it as confirmatory.

The original hypotheses are directional but use two-sided tests. The author/statistician must decide whether to retain directional hypotheses with two-sided inference or revise both before preregistration. Do not choose after outcomes exist.

## 6. P1 execution and measurement requirements

Before any GO decision:
1. Freeze exact prompt bytes and lengths; save a diff showing the only intended manipulation.
2. Freeze tokenizer/counting algorithm and allowed length tolerance for A/B/C.
3. Keep D explicitly described as a no-context baseline, not a length-matched condition.
4. Define randomized unit, analysis unit, retry limit, timeout, invalid output, exclusions, replacements, and denominator.
5. Keep every attempt and link any replacement to its original assignment.
6. Implement citation-level coding, source eligibility, attribution, relevance, duplicate and extra-invalid-citation rules.
7. Define the exact rule for accurate declarations of incompleteness.
8. Blind coders using random IDs; keep the condition key separate until coding lock.
9. Compute reliability for the primary binary outcome; report any three-way reliability separately.
10. Freeze a block-aware analysis implementation, exact test/CI method, zero-cell handling, multiplicity and missing-data rules.
11. Run synthetic tests only before data collection.
12. Archive protocol, prompts, schemas, coding manual, analysis script, environment and manifest as a new immutable version before any execution.

## 7. P1 decisions still requiring author/statistical approval

- Confirm the construct name and the proposed A/B framing wrapper.
- Confirm or revise the common event statement against the original post.
- Decide whether C remains the irrelevant-context control and whether it is length-matched.
- Confirm that D is a no-context baseline and remove the equivalent-length assertion for D.
- Select primary contrasts and one fully specified statistical procedure.
- Approve retry, exclusion, replacement and denominator rules.
- Approve source-validation and coding rules.

## 8. Explicit non-actions

This proposal does not:
- edit the historical preregistration or its Zenodo record;
- change `experiment_III/prompts.json`, allocation files, seed, or freeze hashes;
- create agents, submit prompts, or collect observations;
- analyze any outcome;
- assert that Experiment III has run.

**Current decision remains NO-GO.**

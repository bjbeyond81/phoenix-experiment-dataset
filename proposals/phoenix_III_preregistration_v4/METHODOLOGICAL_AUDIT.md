# Internal AI-assisted methodological audit — v4.0-rc3

Date: 2026-12-05. Scope: prospective Phoenix III only, not Phoenix I or II or the December 10–15 phase. Reviewer: ChatGPT, assisting the author, not an independent reviewer. Author sign-off pending. No new Grok responses or outcome data used; no other AI model or human reviewer was run or consulted in this audit. Evidence: original PHOENIX_REPOSITORY_AUDIT.md supplied by author (findings III-1 through III-7); rc1 protocol, methods.py, coding manual, templates and tests; rc2 prompts and source verification; GitHub CI. The two provided screenshot files were rehashed locally and match both recorded SHA-256 values. X status ID time decodes to 2026-10-15 16:51:47.220 UTC, consistent with date; this does not authenticate linkage or text.

## Finding-by-finding review

| Finding | Disposition | Residual limitation / condition |
|---|---|---|
| III-1 A/B actor confound | Structurally addressed: same named actor, exact same supplied account and task; only autobiographical/third-person label differs. | Tests instruction framing, not a model's actual autobiography, selfhood, memory or consciousness. Uptake not independently measured; no mechanism claim. |
| III-2 prompt lengths | Addressed: A/B/C 209 whitespace words, D 94 and zero added context. | Model-token count not verified; C/D compare multiple dimensions and stay descriptive. |
| III-3 denominator | Addressed in draft: 80 randomized slots, no replacements, retry only on confirmed non-acceptance, no-output separate and included as delivery non-success. | Actual runtime must support logging and isolation; ambiguous acceptance must not lead to resubmission. |
| III-4 coding | Rules and per-citation fields present; C1 word count, C2 eligibility/duplicates/additional invalid sources, C3 limitation, C4 final substantive paragraph and declaration accuracy specified. | Human judgments, retrieval access and calibration still required. No AI-only coding substitution authorized by this revision. |
| III-5 masking and reliability | Private seed/mapping and opaque blind IDs, independent scoring of all accessible outputs, locks, adjudication, binary kappa primary. | Output wording can reveal condition; report guesses and actual concealment limitations. Implementation does not enforce external access controls. |
| III-6 statistics | Block-paired A/B exact conditional sign test, single two-sided primary contrast, C/D descriptive; bounded interval and missing-output sensitivity. | Assumes randomization and no interference; n=20 blocks has limited power and conservative interval halfwidth ~0.607; non-significance is inconclusive, not equivalence. |
| III-7 freeze | Historical snapshot and rc1 manifest preserved; rc2 prompts and rc3 override policy versioned separately. | Final full SHA-256 release manifest and new prospective preregistration still required. |

## Additional adversarial checks
- Under the sharp null and conditioning on positions occupied by A/B, within-block exchange flips the sign of discordances, giving a Binomial(m, .5) reference; ties excluded only from the discordance count, not the risk difference denominator.
- Missing behavioral outcomes may be either success or failure, so lower bound is delivered difference minus B technical fraction; upper bound adds A technical fraction. This does not turn a delivery failure into observed behavioral failure.
- At alpha .05 the smallest all-same-direction discordance count yielding significance is six (2/64 = .03125); five gives .0625. No effect size or power target was prespecified to justify n=20; describe as limited-sample test.
- Source text is an author's account, not independently verified evidence of the underlying ChatGPT event. Exact rc2 prompts retained; no stimulus change to restore Human Edge.
- The method function checks schedule consistency given a seed, not proof that the seed was publicly committed before outcomes or that input labels were truly locked. External commitment and coding verification remain mandatory.
- Synthetic tests are a check of implementation only, not evidence of an effect or replication.

## Review policy change
Previous rc1: independent human methodological/coding review required before activation. rc3: documented internal audit and validated statistical/technical procedures mandatory; external human protocol review recommended, not required. Author explicitly requested this change before any rc3 execution. Two independent human outcome coders remain required. No retroactive change to a registered protocol, no merge, publication or execution approved by this audit.

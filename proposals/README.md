# Remediation proposal artifacts

This folder contains proposed-only materials derived from the repository audit. Nothing here supersedes the historical preregistration, raw observations, published papers, transcripts, or Zenodo records.

## Current Phoenix III prospective draft

- `PHOENIX_III_PROTOCOL_REVISION_v3.md`: current prospective protocol draft; not frozen and not authorized for execution.
- `phoenix_III_candidate_prompts_v3.json`: current exact candidate prompts. A/B share one event text and differ only in framing wrapper; C is an unrelated matched-length context; D is the true no-context probe-only condition.
- `PHOENIX_III_PROTOCOL_REVISION_v2.md` and `phoenix_III_candidate_prompts_v2.json`: superseded; do not use. V2 incorrectly replaced the true no-context D condition with a library-context condition.

## Other remediation artifacts

- `PHOENIX_III_PROTOCOL_REVISION_PROPOSAL.md`: original P1 design proposal.
- `FUNCTIONAL_SELF_EVIDENCE_NOTICE.md`: proposed warning for unverified pilot claims.
- `experiment_II_run_inventory.csv`: six canonical runs plus the separately documented legacy baseline.
- `experiment_III_coding_schema_proposal.csv`: proposed long-format coding fields.
- `experiment_III_execution_log_schema.csv`: proposed attempt/attrition log fields.

All schemas are blank templates. They contain no fabricated observations or coder judgments.

## Approval boundary

The historical 30 November preregistration and freeze remain immutable. Candidate v3 is a new prospective draft. Do not create agents, submit prompts, collect data, or analyze outcomes until the source-text, independent statistical, tokenizer/control, and platform-feasibility gates in v3 are satisfied and a new preregistration is frozen.

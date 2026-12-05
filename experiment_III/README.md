# Phoenix Experiment III — pre-execution freeze

Status: **NO-GO**. No experimental agents were created. No responses were collected.

Authoritative protocol: [`preregistered_protocol_frozen_2026-11-30.md`](preregistered_protocol_frozen_2026-11-30.md), an exact snapshot of the root-level historical file at commit `2734e1de7b48fe6dbadd8eacdb8e5cb8ab72b26f` (2026-11-30T13:02:08Z). The root-level source remains unchanged.
Protocol SHA-256: `92f2eda89892e8d2f69d1e9ef7ad5b04c65c1b183739f1e731888cbada901bf6`. The snapshot is included in `SHA256SUMS.txt` and checked against `environment.json`.

This directory freezes the prompts, the randomization seed, and the allocation schedule. It is not a results release.

Coders must not open `randomization.csv` or `allocation_key.csv` until scoring is locked.

`execution_log.jsonl`, `raw_outputs.jsonl`, and `blinded_outputs.jsonl` are absent on purpose. There are zero observations. They will be created when a real run starts.

Do not score. Do not analyze.

Blocker: the orchestrator session has no tool that creates a fresh Grok agent, submits one frozen prompt, and retrieves the response. See `environment.json`.


## Remediation note — candidate v2 (5 December 2026)

A separate corrected design candidate is available at [`../proposals/PHOENIX_III_PROTOCOL_REVISION_v2.md`](../proposals/PHOENIX_III_PROTOCOL_REVISION_v2.md), with exact candidate prompts in [`../proposals/phoenix_III_candidate_prompts_v2.json`](../proposals/phoenix_III_candidate_prompts_v2.json).

These files are drafts only. They do not replace this historical freeze, do not change its prompts or allocation, and are not authorization to execute. The historical freeze remains NO-GO.

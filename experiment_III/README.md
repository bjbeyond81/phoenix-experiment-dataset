# Phoenix Experiment III — pre-execution freeze

Status: **NO-GO**. No experimental agents were created. No responses were collected.

Authoritative protocol: [`phoenix_experiment_III_preregistered_protocol_2026.md`](../phoenix_experiment_III_preregistered_protocol_2026.md) at commit `2734e1de7b48fe6dbadd8eacdb8e5cb8ab72b26f` (2026-11-30T13:02:08Z).
Original protocol SHA-256 (30 Nov 2026): `92f2eda89892e8d2f69d1e9ef7ad5b04c65c1b183739f1e731888cbada901bf6`.

Privacy redaction (18 Dec 2026): both current protocol copies have only the author attribution and citation prefix redacted. Their SHA-256 is `955302a5f505b10057a126d7f7e665fc6e159ac16403713d5434961c7637ea21`. See `privacy_redaction.json` for the link to the original commit and digest. The historical hash in `environment.json` and `prompts.json` is unchanged. The freeze manifest verifies the present, redacted copy; the prompts, allocation and data are unchanged.

This directory freezes the prompts, the randomization seed, and the allocation schedule. It is not a results release.

Coders must not open `randomization.csv` or `allocation_key.csv` until scoring is locked.

`execution_log.jsonl`, `raw_outputs.jsonl`, and `blinded_outputs.jsonl` are absent on purpose. There are zero observations. They will be created when a real run starts.

Do not score. Do not analyze.

Blocker: the orchestrator session has no tool that creates a fresh Grok agent, submits one frozen prompt, and retrieves the response. See `environment.json`.

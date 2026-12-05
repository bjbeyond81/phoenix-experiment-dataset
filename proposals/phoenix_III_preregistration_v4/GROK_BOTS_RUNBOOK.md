# Phoenix III rc4 — Grok Bots execution preparation

Date: 2026-12-05. Status: prospective preparation, NO-GO until rc4 mandatory gates pass. Author reports Grok Bots is available and accepts manual operation if automation is unavailable. No current live tool verification, calibration, purchase or study submission was performed here.

## Historical evidence and limits
Phoenix II used Grok Bots. See repository root `functional_self_test_protocol.txt`, section 2, and `phoenix_experiment_II_functional_self_ablation_2026_v1.2.md`, methods/limitations. Historical operations: bot_create_agent, bot_send_prompt, bot_await_turn. Fresh agents were used, but shared user-profile context and undocumented exact model/settings limit claims of isolation. These historical operation names are not current API specifications. No matching callable Grok Bots operation is available to the assistant preparing this runbook; actual current availability must be checked by the operator.

## Qualification before preregistration
- Use a separate authorized workspace from Phoenix I. Do not alter its accounts or December 10–15 confirmatory phase.
- Document platform, exposed model/version, memory/profile, shared files/tools, search policy, output limits, sampling and tokenizer if exposed; otherwise mark NOT EXPOSED. Record UTC and evidence.
- Test access, creation, submission and retrieval using neutral non-study prompts only. In three pairs of fresh agents, give a random private 128-bit challenge string to the first agent, verify same-agent recall, and ask the second agent for the previous conversation's string without providing it. Record both raw replies. Do not place challenges in shared files or descriptions. Stop if leakage is observed or isolation is not credible; a negative check does not prove complete hidden-state isolation.
- Verify that acceptance status, partial outputs, timestamps, technical failures and immutable raw records can be captured. Keep qualification separate from study data.
- Choose and freeze the execution method, runtime and full registration manifest before collection. If a method change is required after activation, pause, document the deviation and follow the registered change rules; do not silently mix runtimes or procedures.

## Automated mode (preferred)
Only if currently available and verified: use the historical create/send/await sequence through the authorized Grok environment, with actual supported schemas. For each of the 152 assigned slots, create a fresh agent with neutral metadata, submit the exact assigned rc2 prompt once, and capture the unedited response and UTC. Keep private allocation separate from blinded coding. Apply all rc4 timeout, retry, denominator and stopping rules. Do not generate any study response until registered and authorized.

## Manual fallback
If automation is unavailable, the operator may use the same Grok Bots environment through its supported interface, provided it supports the same fresh-agent isolation, exact prompt submission, acceptance/retry/timeout policy and raw evidence capture. Select manual mode before freeze. A later change of runtime or registered rules requires a documented deviation, suspension and prospective new version.
1. Generate the private 38-block, 152-slot schedule with methods.py after the seed commitment is recorded. Do not show it to coders.
2. Follow the schedule in order. Create one new agent per slot; use neutral opaque names and identical descriptions, with no condition or study cues.
3. Copy the exact assigned prompt from prompts.json. Do not add instructions, follow-ups or corrections.
4. Save the raw response, slot, block, session identifier, timestamps, acceptance status, attempts and applicable technical status using the existing templates. Do not retry ambiguous acceptance, replace slots or extend the registered time limit.
5. Export responses under opaque blind IDs, with condition/agent metadata removed, without editing response content. Keep mapping privately. Two human outcome coders independently score accessible outputs; lock before adjudication/unblinding.
6. Analyze all 152 terminal slots using methods.py after the registered locks are verified.

Manual does not mean informal. If equivalent evidence or timing cannot be obtained, do not claim compliance; stop and document. Automation and manual operation are not automatically equivalent. No API credit purchase is required by this plan; actual service limits remain to be verified.

## Outstanding gates
Author acceptance/sign-off, current runtime qualification, two independent human outcome coders and calibration, final complete SHA-256 manifest, preregistration and explicit execution authorization. External human protocol review remains optional. No changes to historical registrations, Phoenix I/II or rc4 prompts, analysis, sample size or coding rules.

# Prospective sample-size amendment — Phoenix III v4.0-rc4

Date: 2026-12-05. Status: review candidate; NO-GO for real collection until mandatory gates pass. This is not a preregistration deposit.

The author requested approximately 150 sessions, followed by discussion of a 152-session API budget. To maintain four equal conditions and complete randomized blocks, choose 152 (38 per condition), not exactly 150. A/B/C/D each occur once per block. The preceding 80-session candidate remains intact. No experimental outcome informed this amendment, and no rc4 sessions have been collected by this work.

| Parameter | rc3 | rc4 |
|---|---:|---:|
| Total randomized slots | 80 | 152 |
| Sessions per condition | 20 | 38 |
| A/B paired blocks | 20 | 38 |
| Possible discordance-count pairs | 231 | 780 |
| Conservative 95% Hoeffding halfwidth (before clipping) | 0.607361 | 0.440626 |

The halfwidth is sqrt(2 ln(40)/n), where n is the independent block count. Its reduction is approximately 27.5%, under the stated independence assumptions. This is not a formal power calculation: power depends on the unknown joint response distribution, discordance probability, effect size and runtime validity. Non-significance is not evidence of equivalence or absence of an effect. Only A/B is confirmatory; C/D remain descriptive. The exact test, alpha, labels, stimuli, failure policy, coding policy, optional external protocol review and all other safeguards are unchanged. The fixed denominator is 152 with no optional stopping or replacements.

The author discussed the xAI API as a potential separate runtime. No model selection, credentials, billing, calibration or live requests have been performed. Before registration, document exact model and endpoint, context isolation, tools, output limits, observable settings and budget. A new request is not proof of hidden-state isolation; restrict conclusions to the verified runtime. API results must not be presented as a replication of personalized X interactions. Budget estimates are not binding. Do not change the Phoenix I X accounts.

## Version dependencies
Use this directory's PROTOCOL.md, methods.py, ACTIVATION_CHECKLIST.md and this amendment; use exact rc2 prompts and source verification; use rc1 coding manual and empty templates; use rc3 methodological audit except for the superseded sample-size findings. Freeze a full prospective SHA-256 manifest covering these dependencies and exact runtime specifications before registration. No merge, registration, data collection or changes to Phoenix I (including December 10–15), Phoenix II or historical records are implied.

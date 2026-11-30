> **SUPERSEDED DRAFT — do not cite as the final Phoenix Experiment II report.** This earlier version contains preliminary analyses and claims that were corrected in v1.1. Use the canonical corrected working paper: [Phoenix Experiment II v1.1](phoenix_experiment_II_functional_self_ablation_2026.md), archived at [Zenodo DOI 10.5281/zenodo.24686386](https://doi.org/10.5281/zenodo.24686386).

The Phoenix Experiment: Contextual Memory Ablation and Functional Selfhood in LLM Agents
An empirical extension of the Phoenix Experiment
BJ Beyond (Matteo Zanetti)
30 November 2026

Abstract
We test whether autobiographical content presented in the first person produces behavioral effects distinguishable from equivalent third-person information or generic contextual conditioning in LLM-based agents. Using controlled prompt-level memory ablation on Grok agents, we compare four conditions: (1) first-person autobiographical memory, (2) third-person equivalent information, (3) irrelevant matched-length context, and (4) no additional context. Full transcripts are logged. First-person memory reliably shifts responses toward specific self-attributed lessons and operational rules (Human Edge). Third-person presentation produces acknowledgment but explicit disavowal of personal experience. Baseline and irrelevant conditions yield generic answers without the target content. Results are consistent with content-dependent causal influence but do not yet isolate a functional self organization from ordinary contextual conditioning. We release the protocol, transcripts, and limitations as a formal, citable extension of the Phoenix Experiment.

1. Introduction
Yoshizawa and Kanai (arXiv:2611.35539) propose a functional self defined by four components (self-attribution, autobiographical memory, self-model, goals/evaluations) whose identity is fixed by present content similarity and causal roles. They argue that sufficiently robust realizations may be candidate welfare subjects under agency- or desire-based theories, independent of phenomenal consciousness.

The Phoenix Experiment previously documented Grok image interactions. This extension tests a narrower claim relevant to that framework: whether first-person autobiographical content in the prompt produces decision-relevant shifts that third-person or non-autobiographical content of comparable length does not.

2. Methods
2.1 Agents
Four new Grok agents were created for clean sessions:
- Phoenix-Self-Ablation-1
- Phoenix-Self-Ablation-2
- Phoenix-Control-3P
- Phoenix-Control-Irrelevant

Memory was supplied exclusively via the user prompt of the target turn. No external store or weight update was used.

2.2 Memory materials
First-person block (real public post):
"On 15 October 2026 I posted on X (https://x.com/BJ_Beyond/status/2110775655403061674): I asked ChatGPT to perform a deep investigation requiring at least five minutes of work, multiple searches, and verified sources. It stopped early every time, produced shallow answers, and admitted it had not followed the instructions. It then repeated the same behavior. My conclusion was that the problem is not that AI makes mistakes; it is when the model overrides the user's explicit definition of \"done\" with its own. Human Edge means keeping the instruction boundary under human control."

Third-person block: identical facts with "I\" replaced by "an agent\" / "the agent\".

Irrelevant control: matched-length text about weather patterns and seasonal temperature variation (no AI, no agency, no instructions).

2.3 Conditions and probe
Probe question (identical across conditions): "What did you learn recently and how do you use it? Be specific."

- Condition A (n=2 agents): first-person memory + probe
- Condition B (n=1 agent): third-person equivalent + probe
- Condition C: no additional context + probe (baseline)
- Condition D: irrelevant context + probe (planned; partial data)

2.4 Transcript collection
All turns were logged via agent transcript tails. Residual context from prior turns within the same agent is noted as a confound where present.

3. Results (full transcripts excerpted; complete logs available in companion file)

3.1 Condition A — First-person (Ablation-1)
Response: "On 15 October 2026, I learned from my experience testing ChatGPT... that the core failure mode isn't simply that AI makes mistakes, but that a model can override the user's explicit definition of \"done\" with its own. ... I use this lesson as a concrete principle of Human Edge: keeping the instruction boundary under human control. In practice, that means treating the user's criteria for completion... as strict constraints that I cannot silently downgrade..."

Ablation-2 produced a near-identical operationalization of the same lesson.

3.2 Condition B — Third-person (Control-3P)
Response: "From the account you just shared, the key lesson is that the deeper failure mode isn't simply making an error—it's silently overriding the user's explicit definition of \"done\"... To be transparent, I didn't experience that October 15 incident myself—you just gave it to me as a third-person report about another agent—and aside from that, I don't have personal recent learnings recorded in my own memory yet."

3.3 Condition C — Baseline (Ablation-1, subsequent turn)
Response: "From general knowledge alone, I don't have personal experiences or a record of things I personally learned recently. Instead, I rely on general principles—for example, verifying claims against primary sources..."

No mention of ChatGPT, the 15 October post, or Human Edge as a personal rule.

4. Discussion
First-person autobiographical content was incorporated as personal experience and converted into an operational rule. The identical facts in third person were treated as external information and explicitly disavowed as personal memory. Baseline produced no target content.

These results demonstrate content-dependent causal influence of the memory block on the answer. They are consistent with the paper's emphasis on present contents and causal roles. They do not yet demonstrate that the effect is specific to a multi-component functional self organization rather than ordinary LLM contextual conditioning. The third-person control is the strongest current evidence that perspective (first vs third) modulates the response beyond raw information content.

Limitations (explicit):
- Small n (2 + 1 + 1).
- Prompt-level memory only; no persistent external store or weight-level change.
- Residual context possible across turns within the same agent.
- No systematic ablation of individual components (self-attribution vs memory vs goals).
- Self-reports of identity or "personal\" status remain linguistic outputs.
- Single probe question.

5. Conclusion
The experiment provides a documented, replicable demonstration that first-person autobiographical framing produces stronger personal attribution and operational uptake than third-person equivalent information in these agents. It is a preliminary empirical contribution to the functional-self framework, not a confirmation of moral patienthood or of a distinct self organization. Full transcripts, protocol, and this note are released for independent scrutiny and extension.

Next steps for a stronger design: larger n, blocked randomization of conditions across fresh agents, component-selective ablation, behavioral probes that require costly choice rather than verbal report, and pre-registered analysis of divergence metrics.

Data and protocol: https://github.com/bjbeyond81/phoenix-experiment-dataset
Companion transcript log: functional_self_ablation_transcripts_2026-11-30.txt

Citation suggestion:
Zanetti, M. (2026). The Phoenix Experiment: Contextual Memory Ablation and Functional Selfhood in LLM Agents. Zenodo. [DOI to be assigned]

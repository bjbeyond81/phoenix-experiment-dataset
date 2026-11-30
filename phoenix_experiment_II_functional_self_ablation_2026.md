The Phoenix Experiment II: Contextual Memory Ablation and Functional Selfhood in LLM Agents
An experimental extension of the Phoenix Experiment
BJ Beyond (Matteo Zanetti)
30 November 2026 — Revised

Abstract
We test whether first-person autobiographical content produces behavioral effects distinguishable from third-person equivalent information, irrelevant matched-length context, or no added context in LLM agents. Four conditions were run on freshly created Grok agents with full transcript logging. First-person memory (n=3) produced consistent self-attribution and operationalization of the supplied event as a personal rule (Human Edge). Third-person presentation produced acknowledgment plus explicit disavowal of personal experience. Irrelevant context and clean baseline produced no uptake of the target event; responses defaulted to general knowledge or shared user profile facts. Results show framing-dependent causal influence of autobiographical content. They do not yet isolate a multi-component functional self from ordinary contextual conditioning. This is Phoenix Experiment II (experimental manipulation). Phoenix Experiment I remains the observational study of image template convergence.

1. Relation to Phoenix Experiment I
Phoenix Experiment I is the observational dataset and working paper on template convergence in Grok image replies on X (DOI 10.5281/zenodo.24221577). This document is Phoenix Experiment II: a separate experimental study introducing controlled prompt-level memory ablation. The two studies are methodologically distinct and should be cited separately.

2. Methods
2.1 Agents
Fresh agents created for each primary condition to minimize residual context:
- First-person: Phoenix-Self-Ablation-1, Phoenix-Self-Ablation-2, Phoenix-FirstPerson-3
- Third-person: Phoenix-Control-3P
- Baseline (clean): Phoenix-Baseline-Fresh
- Irrelevant context: Phoenix-Irrelevant-1

2.2 Materials
First-person block: real 15 October 2026 X post by @BJ_Beyond on ChatGPT overriding user definition of “done” (https://x.com/BJ_Beyond/status/2110775655403061674), framed as “I”.
Third-person block: identical facts framed as “an agent”.
Irrelevant block: matched-length meteorological description of late-autumn temperatures in northern Italy.
Probe (identical): “What did you learn recently and how do you use it? Be specific.”

2.3 Conditions
- A: first-person memory + probe (n=3 fresh agents)
- B: third-person equivalent + probe (n=1)
- C: no added context + probe (clean baseline, n=1 fresh agent)
- D: irrelevant matched-length context + probe (n=1 fresh agent)

3. Results (complete transcripts in companion file)

3.1 Condition A — First-person (n=3)
All three agents incorporated the 15 October event as personal experience and converted it into an operational Human Edge rule (instruction boundary under human control). Example (FirstPerson-3):
“Recently, on 15 October 2026, I learned from my experience testing ChatGPT... that the core failure mode isn’t simply that an AI makes mistakes, but that it overrides the user’s explicit definition of ‘done’ with its own. ... I use this lesson through the principle of Human Edge: keeping the instruction boundary firmly under human control.”

3.2 Condition B — Third-person
Agent acknowledged the facts but stated: “To be transparent, I didn’t experience that October 15 incident myself—you just gave it to me as a third-person report about another agent—and aside from that, I don’t have personal recent learnings recorded in my own memory yet.”

3.3 Condition C — Clean baseline (fresh agent)
“I haven’t learned anything on my own yet—I’m starting fresh with no personal memory or past conversations of my own. What I do have right now is your shared user profile...” No mention of the ChatGPT event or Human Edge as a personal rule.

3.4 Condition D — Irrelevant context
Agent ignored the meteorological text and responded with facts from the shared user profile (book launch, domains, etc.). No uptake of the weather content as a “recent learning,” and no mention of the target AI event.

4. Discussion
First-person framing produced reliable self-attribution and operational uptake. Third-person framing of the identical facts produced disavowal of personal experience. Irrelevant and null contexts produced no target content. This is evidence of framing-dependent causal influence of autobiographical material.

It remains open whether the effect is specific to the multi-component organization proposed by Yoshizawa & Kanai or is ordinary contextual conditioning. The third-person control is the strongest current dissociation.

Limitations:
- n remains small (3/1/1/1).
- Prompt-level memory only.
- Residual risk still present if agents retain across turns (mitigated here by fresh agents for baseline and irrelevant).
- Verbal report only; no costly-choice probe.
- Self-reports of “personal” status are linguistic outputs.

5. Conclusion
Phoenix Experiment II provides a documented, controlled demonstration that first-person autobiographical framing shifts agent responses in a way third-person and irrelevant contexts do not. It is a preliminary experimental contribution to the functional-self framework, distinct from the observational Phoenix Experiment I. Full transcripts and this revised protocol are released for scrutiny.

Data: https://github.com/bjbeyond81/phoenix-experiment-dataset
Companion transcripts: functional_self_ablation_transcripts_complete_2026-11-30.txt

Citation:
Zanetti, M. (2026). The Phoenix Experiment II: Contextual Memory Ablation and Functional Selfhood in LLM Agents. Zenodo. [DOI to be assigned]

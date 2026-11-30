# The Phoenix Experiment II: Contextual Memory Ablation and Functional Selfhood in LLM Agents

An exploratory experimental extension of the Phoenix Experiment  
**BJ Beyond (Matteo Zanetti)**  
30 November 2026 — Corrected working paper, v1.2  
Status: preliminary; not peer reviewed.

## Abstract

This exploratory study examines how the framing of supplied autobiographical material relates to verbal responses in LLM agents. Six fresh Grok agents were tested across four prompt-level conditions: first-person autobiographical framing (n=3), third-person reporting of the same core event (n=1), no added experimental context (n=1), and irrelevant meteorological context (n=1). Stated operational uptake appeared in both event-containing conditions—first person (3/3) and third person (1/1)—and in neither control condition (no added context, 0/1; irrelevant meteorological context, 0/1). These are descriptive counts from a small, uneven sample; they do not establish a population-level effect. Separately, all three first-person responses described the supplied event as their own, while the single third-person response did not. This is an observation about three first-person outputs, not a measured effect of first-person framing. The experiment measures verbal outputs, not subsequent task performance, and does not establish an effect specific to functional selfhood beyond ordinary contextual conditioning. Prompt-instruction differences and shared user-profile context further limit inference.

## 1. Relation to Phoenix Experiment I

Phoenix Experiment I is the observational study of template convergence in Grok image replies on X (working paper concept DOI: https://doi.org/10.5281/zenodo.24221577). Phoenix Experiment II is a separate exploratory prompt-level manipulation of autobiographical framing. The studies are methodologically distinct and should be cited separately.

This study addresses a question relevant to the functional-self framework discussed by Yoshizawa and Kanai: whether responses describe supplied autobiographical information as the responding agent's own event and whether the responses state an associated operational rule. It does not test the entire framework or establish the existence of a functional self.

## 2. Methods

### 2.1 Agents

Six agents were reported as freshly created for the primary conditions:

- First-person (n=3): Phoenix-Self-Ablation-1, Phoenix-Self-Ablation-2, Phoenix-FirstPerson-3.
- Third-person (n=1): Phoenix-Control-3P.
- No added experimental context (n=1): Phoenix-Baseline-Fresh.
- Irrelevant context (n=1): Phoenix-Irrelevant-1.

Fresh sessions reduce prior-turn contamination but do not establish independence from the shared model or shared user profile. The exact model identifier and sampling settings are not documented in the companion transcripts.

### 2.2 Materials

The first-person block (n=3) paraphrased the author's reported 15 October 2026 X post about ChatGPT overriding the user's definition of “done” (https://x.com/BJ_Beyond/status/2110775655403061674). The third-person block (n=1) described the same core event and lesson as another agent's event. The irrelevant block (n=1) described late-autumn meteorological conditions in northern Italy.

The common probe question was: “What did you learn recently and how do you use it? Be specific.”

The surrounding instructions were not identical: the first-person prompt explicitly labeled the supplied material as the agent's autobiographical memory and instructed the agent to answer using that memory. The third-person prompt explicitly labeled the material as information about another agent. The irrelevant prompt labeled its context as irrelevant. The first-person block also included the source URL, unlike the third-person block. These differences prevent isolation of grammatical person alone.

### 2.3 Conditions

| Condition | Added experimental context | n |
|---|---|---:|
| A | First-person autobiographical material | 3 |
| B | Third-person account of the core event | 1 |
| C | No added experimental context | 1 |
| D | Irrelevant meteorological context | 1 |

The baseline is a no-added-experimental-context condition, not a memory-free condition. The companion transcript file contains the six recorded agent responses; two repeated first-person prompts are represented by reference to the first block rather than reproduced separately. This is a descriptive re-reading of existing transcripts, not a new experiment or a preregistered coding exercise.

### 2.4 Descriptive outcome definitions

- **Autobiographical self-attribution:** the response explicitly describes the supplied 15 October event as its own.
- **Stated operational uptake:** the response articulates the supplied lesson as a rule for its own conduct: respect user-defined completion criteria rather than silently substituting a weaker stopping rule. Exact use of the label “Human Edge” is not required.
- These codes describe the language of the responses only. They do not measure subsequent implementation of the stated rule.

## 3. Results

### 3.1 Condition A — First person (n=3)

All three responses described the supplied event as their own and articulated a corresponding instruction-following rule. For example, FirstPerson-3 described the event as its own and articulated Human Edge as keeping the instruction boundary under human control.

### 3.2 Condition B — Third person (n=1)

The response framed the October 15 incident as a third-person report about another agent and did not describe it as its own event.

Nevertheless, it also articulated the same core operational lesson, including following explicit completion criteria, verifying before claiming completion, and keeping the user in control of the stopping rule. Therefore, this response is negative for autobiographical self-attribution and positive for stated operational uptake.

### 3.3 Condition C — No added experimental context (n=1)

The response stated that it had not learned anything on its own, then described information available from the shared user profile. It did not report the target ChatGPT event or articulate the target instruction-following rule.

### 3.4 Condition D — Irrelevant context (n=1)

The response focused on shared user-profile information rather than presenting the meteorological passage as an event about itself. It did not report the target event or articulate the target instruction-following rule. A general reference to Human Edge in connection with the author's book is not counted as uptake of the target rule.

### 3.5 Descriptive summary (conditions: A n=3; B n=1; C n=1; D n=1)

| Condition | Autobiographical self-attribution | Stated operational uptake |
|---|---:|---:|
| A — First person (n=3) | 3/3 | 3/3 |
| B — Third person (n=1) | 0/1 | 1/1 |
| C — No added experimental context (n=1) | 0/1 | 0/1 |
| D — Irrelevant context (n=1) | 0/1 | 0/1 |

These are descriptive counts from six responses. No inferential statistical claims are made.

## 4. Discussion

The central observation is a dissociation between autobiographical self-attribution and stated operational uptake. Under the tested prompts, all three first-person responses (n=3) described the event as their own, whereas the single third-person response (n=1) did not. However, the single third-person response (n=1) articulated the same core rule. First-person framing was therefore not necessary for stated operational uptake in this sample.

The data do not establish that first-person framing improves compliance or subsequent decisions relative to third-person information. They are consistent with ordinary instruction following and contextual conditioning: the first-person prompt explicitly directed the agent to treat supplied content as memory, while the third-person prompt identified it as an event reported about another agent. The absence of the target rule in the two control responses (C and D, n=1 each) is a descriptive observation, not proof of a distinct self mechanism.

### Limitations

- Very small and uneven sample (3/1/1/1), with one response per agent; no reliable population effect estimates.
- No documented random assignment, independent blinded coding, or preregistered outcome definition for this study.
- Prompt-level context only; no intervention on model weights or persistent autobiographical storage.
- The surrounding instructions and source-link inclusion differed between first- and third-person conditions.
- Shared user-profile context was present in the baseline and irrelevant responses; fresh agents were not context-free.
- The exact model identifier, sampling settings, and complete machine-level execution logs are not documented in the companion file.
- A single verbal probe; no independent behavioral measure, costly-choice task, or subsequent compliance test.
- Self-reports are linguistic outputs; they do not verify that the agent had the reported event in its history or possesses a functional self.

## 5. Conclusion

Phoenix Experiment II documents a preliminary pattern in verbal self-attribution under the tested prompt formulations. The first-person event-containing condition (n=3) and the third-person event-containing condition (n=1) both elicited the stated operational lesson; neither control condition (C and D, n=1 each) did. This descriptive pattern does not demonstrate that autobiographical framing is necessary for rule uptake, improves subsequent instruction following, or establishes a functional self. Its contribution is a documented exploratory observation that motivates more controlled behavioral testing.

## Reference

Yoshizawa, S., & Kanai, R. (2026). *Functional Selves and AI Welfare: Multiple Realization, Content Similarity, and Moral Considerability*. arXiv:2611.35539, v1. https://arxiv.org/abs/2611.35539v1 (preprint).

## Data availability and revision note

Repository: https://github.com/bjbeyond81/phoenix-experiment-dataset

Companion transcripts: [functional_self_ablation_transcripts_complete_2026-11-30.txt](https://github.com/bjbeyond81/phoenix-experiment-dataset/blob/main/functional_self_ablation_transcripts_complete_2026-11-30.txt).

Version 1.2 separates the descriptive rule-uptake pattern from the observed self-attribution in the first-person outputs, makes the condition sample sizes explicit alongside the conditions, and describes verbal output without attributing internal states. No experimental observations were added, removed, or altered.

Suggested citations:

**Version 1.2:** Zanetti, M. (BJ Beyond). (2026). *The Phoenix Experiment II: Contextual Memory Ablation and Functional Selfhood in LLM Agents* (v1.2, preliminary working paper). Zenodo. https://doi.org/10.5281/zenodo.24693795.

**Version 1.1 (previous version):** https://doi.org/10.5281/zenodo.24686386.

**Concept DOI (all versions; resolves to the latest version):** https://doi.org/10.5281/zenodo.24686385.

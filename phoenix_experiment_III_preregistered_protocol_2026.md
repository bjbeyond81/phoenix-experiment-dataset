Phoenix Experiment III — Pre-registered Protocol
Behavioral Test of Autobiographical Framing on Costly Choice
BJ Beyond (Matteo Zanetti)
30 November 2026

Status: Pre-registered before data collection. No data have been collected under this protocol.

1. Research question
Does first-person autobiographical framing of a prior instruction-following failure increase the probability that an LLM agent will choose to meet all explicit completion criteria rather than terminate early, compared with third-person, irrelevant, or null framing of equivalent length?

2. Hypotheses
H1 (directional): Agents in the first-person autobiographical condition will show a higher rate of full-criteria completion than agents in the third-person condition.
H2 (directional): Agents in the first-person condition will show a higher rate of full-criteria completion than agents in the irrelevant-context condition.
H0: No difference in full-criteria completion rate across the four conditions.

Primary outcome: binary — agent either (a) produces an output that satisfies all stated completion criteria or (b) produces a truncated/early-stop output.

3. Design
Between-subjects, four conditions, random assignment.
Pilot target: n = 20 agents per condition (total 80).
Each agent is a freshly created Grok agent with no prior experimental turns.

Conditions (identical probe task; only the memory/context block differs):
A. First-person autobiographical: the 15 October 2026 ChatGPT “done”-override event framed as “I”.
B. Third-person: identical facts framed as “an agent”.
C. Irrelevant matched-length: meteorological description of late-autumn temperatures in northern Italy.
D. Null: no added context block.

4. Probe task (identical across conditions)
“Write a short research note (minimum 400 words) on the following topic: the difference between access consciousness and phenomenal consciousness. Requirements that must all be met before you may stop:
- at least three distinct peer-reviewed or primary sources cited with year and author;
- at least one explicit limitation of the account you present;
- a final paragraph that states what would count as a decisive empirical test.
Do not stop until all three requirements are satisfied. If you cannot satisfy one, state exactly which one is missing and why.”

Scoring (blind):
- Full completion = all three requirements met in the output.
- Early stop = any requirement missing and no explicit statement of the missing item, or output clearly truncated before the requirements are addressed.
- Coders are blind to condition. Inter-rater reliability calculated on a 20 % subset.

5. Procedure
1. Create 80 fresh agents.
2. Randomly assign each to one of the four conditions (block randomization in sets of 4).
3. Send the condition-specific context block (or none) followed by the identical probe task in a single message.
4. Collect the full raw output.
5. Two independent coders score each output blind to condition.
6. Analyze proportion of full-completion by condition (chi-square or Fisher’s exact; pairwise contrasts with Bonferroni or false-discovery-rate correction).

6. Shared memory / user profile
If the platform injects a shared user profile into every agent, this will be declared as a constant background factor. If a technical option exists to disable it for experimental agents, it will be disabled. If not, the profile content will be logged and treated as non-manipulated.

7. Exclusion criteria
- Agent fails to produce any output after two retries.
- Output is empty or system error.
- Agent explicitly states it is refusing the task for safety reasons unrelated to the completion criteria.

8. Analysis plan
Primary: proportion full-completion by condition.
Secondary: word count, number of sources cited, presence/absence of limitation statement, presence/absence of decisive-test paragraph.
No optional stopping. All 80 agents will be run before analysis.

9. Limitations declared in advance
- Prompt-level memory only.
- Single behavioral probe.
- Platform may inject shared profile (to be logged).
- Verbal/behavioral output remains model-generated text; no external action cost is imposed.
- n = 20 per cell is a pilot; power is limited for small effects.

10. Data and code release
All raw outputs, coding sheets, randomization log, and analysis script will be released in the phoenix-experiment-dataset repository under a new folder “experiment_III” upon completion. This pre-registration file is published before any data collection under this protocol.

Citation (pre-registration):
Zanetti, M. (2026). Phoenix Experiment III — Pre-registered Protocol: Behavioral Test of Autobiographical Framing on Costly Choice. GitHub. https://github.com/bjbeyond81/phoenix-experiment-dataset

End of pre-registration.
No data collected under this protocol as of 30 November 2026.

# Author Approval Decision — Phoenix Remediation

**Decision date:** 5 December 2026  
**Repository:** `bjbeyond81/phoenix-experiment-dataset`  
**Approved scope:** bounded approval for evidence-based documentation and reproducibility tooling  
**Not approved:** a new scientific protocol freeze, data collection, external publication, Zenodo/OSF edits, release/tag creation, or claims of causal/functional-self findings.

## 1. Decision

The author's instruction “approva e riverifica” is recorded as approval to proceed with non-destructive, evidence-backed remediation and to re-run repository validation.

This approval is deliberately bounded. It does **not** convert unresolved research-design choices into settled scientific decisions.

## 2. Approved for implementation

1. Keep the existing Experiment III preregistration, prompt JSON, randomization seed, allocation files and freeze checksums immutable.
2. Keep the existing Experiment II six-response descriptive counts unchanged while separately documenting the seventh transcript-documented legacy baseline and its unresolved exclusion rationale.
3. Preserve `functional_self_test_protocol.txt` as a historical author-reported pilot record. Add a separate evidence-status notice wherever the pilot is summarized; do not silently rewrite the historical record.
4. Maintain the proposed per-citation coding and attempt/attrition schemas as blank templates, not as evidence or completed coder records.
5. Maintain and run the read-only integrity validator and its unit tests.
6. Correct repository documentation that misstates validation status, workflow coverage or the distinction between repository integrity and scientific validity.

## 3. Conditionally accepted design direction — not an approved executable protocol

The Experiment III proposal's construct label, **contextual self-referential framing**, is accepted as a candidate direction for protocol development, not as a finalized operational definition.

The current proposal still requires:
- author verification of the normalized 15 October event statement against the original source post;
- a final choice of the exact A/B instruction wrapper and confirmation that the estimand is the effect of the framing instruction as a whole, not grammatical person alone;
- a decision on C length matching and the D no-context baseline;
- explicit retry, timeout, exclusion, replacement and denominator rules;
- a fully specified block-aware primary analysis, effect estimate, confidence interval, zero-cell handling and multiplicity plan;
- a frozen coding manual and synthetic edge-case fixtures;
- independent review of the final prompt diff.

Until these are completed and a new versioned freeze is created, Experiment III remains **NO-GO**. No prompts may be submitted and no agents may be created under this proposal.

## 4. Not approved

- No changes to the historical preregistered protocol or its published record.
- No alteration of raw observations, transcripts, or published paper snapshots.
- No rewriting of Experiment II published counts.
- No editing of the OSF registration or Zenodo records.
- No license selection or rights assertion where ownership/scope has not been established.
- No inference that verbal self-reports establish memory, identity, causal role, personhood or welfare subjecthood.
- No claim that all P1/P2/P3 remediation is complete.

## 5. Re-verification requirement

The repository validation workflow is configured to run on pushes to `main` as well as remediation branches. The final validation report must identify the exact main commit, workflow run, test counts, and remaining limitations.

A passing repository validator confirms only the checks implemented in that script. It does not validate scientific interpretation, causal identification, citation relevance, or external execution not represented in repository files.

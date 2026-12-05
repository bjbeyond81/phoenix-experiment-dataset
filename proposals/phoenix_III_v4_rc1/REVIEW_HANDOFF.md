# Review handoff — Phoenix III v4.0-rc1
5 December 2026. **Technical review candidate; no execution authorization.**

## Scope and reproducibility
The v4 candidate was developed in a separate branch from commit 2f483f9aa5c3d092d15df74e3984ec31398a2243. The original November 30 preregistration, historical allocation, historical transcripts and observations are not changed by this candidate. No Zenodo/OSF edits or release. No intervention on the user's separate December 10–15 confirmatory phase. The 80 sessions in PROTOCOL.md are planned, not collected.

The original v4 commit 6fe7ed17f0d1315fdca56a59d3e79f4e9c98021f passed GitHub Actions run 47566185752 (22 Python tests, including 12 rc1 tests, and 16 repository integrity checks). The SHA-256 manifest added in this handoff covers all 12 original candidate files and their original 12-test module. It excludes itself, this handoff, and the supplemental manifest test, which are versioned by Git. It is an integrity manifest for a review candidate, not an activated registration. To verify from repository root: sha256sum -c proposals/phoenix_III_v4_rc1/SHA256SUMS.txt ; python -m unittest discover -s tests -v ; python scripts/validate_phoenix.py --repo-root .

## Decision log
- A/B differ by one framing label and share the attributed event. A/B/C 209 whitespace words; D 94, explicitly null and not length matched.
- Primary contrast A/B only, paired exact two-sided test; C/D exploratory. Composite delivered FULL endpoint includes technical failures as non-success, not behavioral failure. No replacements, fixed denominator.
- Independent human coders, private mapping and lock before unblinding; source validation remains a human task.
- X post URL was checked again; its body was not accessible to the web reader. An available report describes an August 16 export, which predates the October 15 post. This does not establish that the live post is absent. The candidate uses an explicitly attributed vignette, not a verified transcript.

## Remaining activation blockers
Source acceptance or independent source recovery; independent scientific/semantic/coding review; model runtime and session isolation verified on actual platform; two human coders and calibration; private allocation commitment and exact new preregistration before data collection; explicit execution authorization. No automatic test substitutes for these gates. The package does not provide a live Grok agent runner or prove that manual audit/coding and logging steps were performed. See ACTIVATION_CHECKLIST.md. No claim that all Phoenix I/II or OSF audit findings are resolved.

The default branch advanced independently after the v4 branch was created. No merge is performed by this handoff.

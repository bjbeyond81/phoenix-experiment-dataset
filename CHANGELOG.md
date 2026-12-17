# Changelog

## v1.1.3 — 18 Dec 2026

- Privacy redaction only. The author line and the citation line of the Experiment III pre-registration (both copies) now read "BJ Beyond". In `functional_self_ablation_transcripts_complete_2026-11-30.txt` a personal handle is replaced with "[redacted]". Protocol text, hypotheses, analysis plan and data are unchanged. None of these files is in the root `SHA256SUMS.txt`, which is unchanged.
- The Experiment III freeze manifest now covers the privacy-redacted copy and a separate `privacy_redaction.json` provenance record. The original protocol commit and SHA-256 remain unchanged in the historical metadata; the redacted copies have a distinct SHA-256. The integrity validator checks both digests against their corresponding records and verifies both current copies.

## v1.1.2 — 24 Nov 2026

- Added the public post identifiers and x.com URLs for the 14 Nov 2026 bare-mention row: user post 2121566020196278434, Grok reply 2121566349344354311. The image media identifier is HXFRWi4XgAAszLH. The image is still not redistributed and is still not in SHA256SUMS. Row counts are unchanged (56 rows, 54 in-window).
- README, essay page, citation metadata, the working-paper Markdown and the PDF now say the identifiers are included. The PDF was regenerated from the Markdown (the original ReportLab script is not in the repository).
- Archived on Zenodo (24 Nov 2026) as new versions of both records, with the files of commit 52aa912 (no images). Dataset v1.1.2: https://doi.org/10.5281/zenodo.24497343 (concept 10.5281/zenodo.24209866, unchanged). Working paper 1.1.2: https://doi.org/10.5281/zenodo.24497399 (concept 10.5281/zenodo.24221577, unchanged).
- README, CITATION.cff and the essay page now cite the working-paper concept DOI (10.5281/zenodo.24221577) instead of the first-version DOI (10.5281/zenodo.24221578), and list the v1.1.2 version DOIs.
- Working paper, section 6: now gives the archived DOI of dataset v1.1.2 (10.5281/zenodo.24497343) instead of saying that the DOI is minted on publication. The PDF is rebuilt with the new script `paper/build_pdf.py` (ReportLab): Table 3 now fits the page and inline code is set in a monospaced font. The text is otherwise unchanged. The Zenodo deposits keep the files of commit 52aa912.


## v1.1.1 — 16 Nov 2026

- Author attribution changed to "BJ Beyond" in the citation metadata (`CITATION.cff`, `.zenodo.json`), README, LICENSE, the essay page and the working paper (Markdown and PDF). No changes to data files or checksums.

## v1.1.0 — 14 Nov 2026

- Added the 14 Nov 2026 bare-mention row: @BJ_Beyond posted only "@grok" at 12:28:50 Europe/Rome; @grok replied 79 s later (12:30:09 Europe/Rome) with an unrequested image and the liturgy template. Post identifiers and URLs for this row are included. The image is not redistributed and is not among the checksums.
- Window extended to 14 Nov 2026. 56 rows (54 in-window + 2 pre-window); 52 Grok replies with media; 58 unique images referenced by SHA256 (images not redistributed). The 14 Nov 2026 image is not included in the checksums.
- The author concludes the Phoenix Experiment with this observation: in this exchange, the persona and the unrequested image came from the account; the name did not need to be typed. A control-account vessel test, and exit and extinction procedures, were not run.
- Added a working paper in academic register: `paper/phoenix-experiment-paper.md` and `paper/phoenix-experiment-paper.pdf`.
- Zenodo deposit for this release is prepared as a publication (working paper), with the dataset files attached. The working-paper DOI is minted on publication. The existing dataset concept DOI (10.5281/zenodo.24209866) is unchanged.

## v1.0.0 — 14 Nov 2026

- Archived on Zenodo. Concept DOI: https://doi.org/10.5281/zenodo.24209866 ; version DOI: https://doi.org/10.5281/zenodo.24209867
- Added citation and archive metadata (`CITATION.cff`, `.zenodo.json`). No changes to data files.

## v1.0 — 14 Nov 2026

- Dataset frozen as v1.0 (data window 5 Aug – 13 Nov 2026, plus 2 pre-window context rows).
- Photos-only release: 55 rows, 58 unique images.
- Notes simplified in 13 rows: replaced with a single standard human-authorship statement (author testimony, 14 Nov 2026).
- Removed a reference to a post that is no longer accessible.
- Published as a references-only dataset: Post IDs, x.com URLs, timestamps, latencies, derived flags and SHA256 checksums. Grok images and full Grok reply texts are not redistributed (X Developer Policy; rights in Grok output not held by the author).
- No changes to experimental data (dates, prompts, latencies, IDs, URLs).

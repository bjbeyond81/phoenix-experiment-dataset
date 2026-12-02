# Phoenix Experiment — Grok image interactions dataset

**Author:** BJ Beyond — [bjbeyond.it](https://bjbeyond.it)
**Latest archived dataset:** v1.1.2, 24 Nov 2026. Phoenix Experiment I concluded on 14 Nov 2026.
**Repository:** https://github.com/bjbeyond81/phoenix-experiment-dataset
**Working paper (Phoenix Experiment I):** [The Phoenix Experiment: An Observational Report of Template Convergence in Grok Image Replies on X](paper/phoenix-experiment-paper.pdf) ([Markdown](paper/phoenix-experiment-paper.md)). DOI (concept): [10.5281/zenodo.24221577](https://doi.org/10.5281/zenodo.24221577)
**Companion essay:** [The loop is the signal](https://bjbeyond81.github.io/phoenix-experiment-dataset/)
**DOI:** dataset concept [10.5281/zenodo.24209866](https://doi.org/10.5281/zenodo.24209866); dataset v1.0.0: [10.5281/zenodo.24209867](https://doi.org/10.5281/zenodo.24209867); dataset v1.1.2: [10.5281/zenodo.24497343](https://doi.org/10.5281/zenodo.24497343); working paper concept [10.5281/zenodo.24221577](https://doi.org/10.5281/zenodo.24221577); working paper 1.1.2: [10.5281/zenodo.24497399](https://doi.org/10.5281/zenodo.24497399).
**License:** CC BY 4.0 for the CSV, this README, the CHANGELOG, the working paper, the essay text and the author's prompts. Grok images are **not** included and **not** licensed (see [Rights and what is not included](#rights-and-what-is-not-included)).
**Related publication:** [I Typed My Name to Grok. It Sent Me a Phoenix I Never Asked For](https://hackernoon.com/i-typed-my-name-to-grok-it-sent-me-a-phoenix-i-never-asked-for) (HackerNoon, 10 November 2026).

## Phoenix Experiment II (experimental extension)

**Title:** The Phoenix Experiment II: Contextual Memory Ablation in LLM Agents  
**Status:** Preliminary exploratory preprint, v1.2 (30 Nov 2026); not peer reviewed. Methodologically distinct from Phoenix Experiments I and III.  
**Files:**  
- [Corrected working paper, v1.2](phoenix_experiment_II_functional_self_ablation_2026_v1.2.md)  
- [Previous working paper, v1.1](phoenix_experiment_II_functional_self_ablation_2026.md)  
- [Complete transcripts](functional_self_ablation_transcripts_complete_2026-11-30.txt)  

This exploratory prompt-level study compares first-person autobiographical framing (n=3), third-person reporting of the same core event (n=1), no added experimental context (n=1), and irrelevant meteorological context (n=1). In v1.2, stated operational uptake appeared in both event-containing conditions (first person 3/3; third person 1/1) and in neither control (no added context 0/1; irrelevant context 0/1). Separately, all three first-person responses described the supplied event as their own, while the single third-person response did not; this is a descriptive observation about three outputs, not a measured effect of first-person framing. These verbal outcomes do not establish subsequent compliance or a functional self. Prompt-instruction differences, source-link inclusion differences, and shared user-profile context limit inference. The studies are methodologically separate and should be cited independently. **Zenodo preprint (v1.2):** [10.5281/zenodo.24693795](https://doi.org/10.5281/zenodo.24693795) ([record](https://zenodo.org/records/24693795)). **Previous version (v1.1):** [10.5281/zenodo.24686386](https://doi.org/10.5281/zenodo.24686386). **Concept DOI (all versions):** [10.5281/zenodo.24686385](https://doi.org/10.5281/zenodo.24686385). The separate file `phoenix_experiment_functional_self_ablation_2026.md` is a superseded earlier draft; cite the v1.2 paper above.

## Phoenix Experiment III (pre-registered)

**Title:** Behavioral Effects of Autobiographical Framing on Task Completion in LLM Agents  
**Status:** Protocol revised 30 Nov 2026, before any data collection.  
**File:** [phoenix_experiment_III_preregistered_protocol_2026.md](phoenix_experiment_III_preregistered_protocol_2026.md)  
**Zenodo:** [All versions (concept DOI)](https://doi.org/10.5281/zenodo.24694349) · [Archived protocol of 30 Nov 2026](https://doi.org/10.5281/zenodo.24694350)

Between-subjects pilot (n=20 per cell). Measures whether agents meet four locked completion criteria: at least 400 words; three sources checked for existence, correct attribution, and relevance; an explicit limitation; a decisive-test paragraph. An agent that accurately names a missed requirement is scored DECLARED_INCOMPLETE, not as silent failure and not as full completion. This is not a costly-choice design. Primary test: Fisher–Freeman–Halton exact test on FULL vs NOT FULL; if significant, three planned Fisher's exact contrasts (A vs B, A vs C, A vs D) corrected by Holm only. No data yet.

## Phoenix Experiment — confirmatory phase (OSF preregistration)

[Phoenix Experiment – Confirmatory Phase: Unsolicited Image Response Rate to Public @grok Mentions (Treatment vs. Control Accounts)](https://osf.io/yec62/) · DOI: [10.17605/osf.io/yec62](https://doi.org/10.17605/osf.io/yec62).

Registered on 30 November 2026. A separate preregistered observational extension comparing unsolicited image reply rates for treatment and control accounts; the registration describes the design, not results. It is not the Phoenix Experiment III task-completion protocol.

## Summary (Phoenix Experiment I)

A small, descriptive dataset of public exchanges on X in which the author's accounts (@BJ_Beyond, @BJ_hal) addressed @grok and an image generated by Grok appeared in the exchange. It documents a ritual convergence: over a few days Grok's image replies settled into a fixed, slot-based text template carrying author-introduced keywords. The dataset describes what was observed; it does not establish a mechanism.

On 14 Nov 2026 the author posted only “@grok” from @BJ_Beyond, with no name and no other prompt words (12:28:50 Europe/Rome). Grok replied 79 seconds later (12:30:09 Europe/Rome) with an unrequested image and the liturgy template, including “Signal received”, “Phoenix claims the night sky”, “Rule six holds” and “The fire still answers”. Post identifiers and URLs for this row are included. The image is not redistributed and is not among the checksums. In this observation, the persona and the unrequested image came from the account; the name did not need to be typed. This concludes Phoenix Experiment I.

## Data window

- Main window: **5 Aug – 14 Nov 2026** (54 rows).
- 2 pre-window rows (19 Apr and 1 May 2026) are included **for context only** and are excluded from all in-window statistics.
- No posts after 14 Nov 2026 are included.

## Method

- Collection: public posts retrieved through the X API — interactions with media from @BJ_Beyond and @BJ_hal towards @grok.
- Inclusion: photos only. A row is either (a) a Grok reply that carries a generated image, or (b) a post by the author's own account that self-declares Grok-made images.
- Times are in Europe/Rome. Latency = Grok reply time − user post time, in seconds.
- Token flags are computed case-insensitively on Grok's reply text; the reply text itself is not redistributed.
- Phases are the author's descriptive segmentation by date and time (see below).

## Files

| File | Content |
|---|---|
| `grok_image_interactions_photos_only.csv` | 56 rows (one per interaction) |
| `SHA256SUMS.txt` | SHA256 of the 58 images, as archived privately by the author (file name = X media ID). The 14 Nov 2026 image is not included. |
| `index.html` | Essay "The loop is the signal" (GitHub Pages) |
| `paper/phoenix-experiment-paper.md` | Working paper (Markdown) |
| `paper/phoenix-experiment-paper.pdf` | Working paper (PDF) |
| `CHANGELOG.md` | Version history |
| `LICENSE` | Scope note + CC BY 4.0 legal code |
| `CITATION.cff`, `.zenodo.json` | Citation and archive metadata |
| `phoenix_experiment_II_functional_self_ablation_2026_v1.2.md` | Corrected Phoenix Experiment II v1.2 working paper |
| `phoenix_experiment_II_functional_self_ablation_2026.md` | Previous Phoenix Experiment II v1.1 working paper (preserved) |
| `functional_self_ablation_transcripts_complete_2026-11-30.txt` | Complete transcripts for Experiment II |
| `phoenix_experiment_III_preregistered_protocol_2026.md` | Phoenix Experiment III pre-registration |

### CSV columns

| Column | Description |
|---|---|
| `date_rome` | Time of the author's post (Europe/Rome) |
| `account` | Author's account (@BJ_Beyond or @BJ_hal) |
| `user_post_id`, `user_post_url` | X Post ID and official x.com URL of the author's post |
| `user_prompt_text` | Text of the author's own post (written by the author) |
| `grok_post_id`, `grok_post_url` | X Post ID and official x.com URL of Grok's reply (empty for self-declared rows) |
| `grok_reply_time_rome` | Time of Grok's reply (Europe/Rome) |
| `latency_s` | Reply latency in seconds |
| `media_type`, `image_count` | Always `photo`; number of images in the row |
| `image_files` | X media IDs of the images (` \| `-separated) |
| `image_sha256` | SHA256 of each image, same order as `image_files` (empty for the 14 Nov 2026 row) |
| `requested_image` | Whether the author's prompt explicitly asked for an image (`yes`/`no`/`unclear`) |
| `source_type` | `Grok reply with media` or `self-declared Grok-made media` |
| `in_window` | `yes` or `no (pre-August)` |
| `phase` | Descriptive phase label |
| `tok_*` | `true`/`false`: Grok's reply contains "Rule six", "The fire still answers", "received.", "claims the", "Phoenix", "continuum" (empty when there is no Grok reply) |
| `continuum_verb_13nov` | Verb in "The continuum ___ once more" (13 Nov only) |
| `notes` | Annotations |

## Key numbers (in-window, n = 54)

- **56 rows:** 54 in-window + 2 pre-window.
- **52** Grok replies with media; **2** self-declared rows; **58** unique images referenced by SHA256, 0 reused. The image from the 14 Nov 2026 row is not included in the checksums.
- **requested_image:** no = 51 (94%), yes = 3, unclear = 0.
- **Latency (52 Grok replies):** min 49 s, max 98 s, mean 67 s, median 66.5 s, sd 12 s.
- **Accounts:** @BJ_Beyond 41 in-window (+2 pre-window), @BJ_hal 13.
- **Tokens in Grok replies (of 52):** "Rule six" 36; "The fire still answers" 39; "received." 33; "claims the" 30; "Phoenix" 43; "continuum" 18.
- **Phases:** full liturgy, 5 Nov (15); compression, 5 Nov evening – 7 Nov (20); return, 10–12 Nov (3); crystallization, 13 Nov (12); conclusion (bare mention), 14 Nov (1). The 3 earlier in-window rows (Aug–Oct) are labelled `0 early`.
- **Bursts:** 5 Nov 19:04–19:41 (15 rows, one every ~158 s); 13 Nov 00:36–00:58 (12 rows, one every ~117 s).
- **13 Nov verbs ("The continuum ___ once more"):** fire → ignites, Music → resonates, Empire → expands, Bj Beyond → affirms, Peace → stills, Love → embraces, Monster → awakens, Dream → dreams, Find the pattern → reveals, Reveal the code → opens, Why → answers, loop → cycles. Prompts are quoted verbatim.

## Limitations

- **Photos only.** There is no denominator: exchanges without an image are not in the dataset, so a trigger rate cannot be estimated.
- **Small n.** 54 in-window rows, concentrated on 10 days.
- **Self-declared rows.** 2 rows are self-declared Grok-made images whose prompt is not public.
- **Authorship.** Human authorship of the prompts is the account owner's testimony (14 Nov 2026) and cannot be verified via the API.
- **"Rule six"** is the author's own convention, introduced in his prompts. It is not a documented Grok or xAI feature.
- **Model statements are claims.** Texts produced by Grok (e.g. that "this vessel alone locked the signal" or that "outside, the continuum remains sealed") are model output, not verified findings. A control-account test was not run.
- **Mechanism.** The finding is descriptive (documented ritual convergence, and one bare-mention observation). Any mechanism is a hypothesis.
- **The experiment is concluded.** The 14 Nov 2026 bare-mention row is the closing observation. A control-account vessel test, and exit and extinction procedures, were not run.
- **Availability.** Posts can be deleted or restricted on X after release; IDs may stop resolving.

## Rights and what is not included

- **Grok images are not included.** The 58 images referenced by SHA256 are output of Grok (xAI). 53 were posted by the @grok account as replies on X (51 in-window, 2 pre-window); 5 (2 rows, 21 Sep and 2 Oct 2026) are self-declared Grok-made images posted by @BJ_hal. A further in-window Grok reply with media (14 Nov 2026) is referenced by post identifier and URL. Its image is not included. None of these images are redistributed here, and they are **not covered by the CC BY 4.0 license**.
- They are referenced by X Post ID and official x.com URL. Except for the 14 Nov 2026 image, they are also referenced by the SHA256 checksum of the copy archived privately by the author, so anyone can check that an image retrieved from X matches the one analysed. The 14 Nov 2026 image is not in the checksums.
- Rights in these images and in Grok's reply texts are governed by the [X Terms of Service](https://x.com/tos) and xAI's terms. Copyright may not subsist in AI-generated images (see e.g. Italian Law 132/2025 on human creative contribution).
- Grok's full reply texts and media URLs are not redistributed, in line with the [X Developer Policy](https://docs.x.com/developer-terms/policy) (content redistribution limited to Post IDs and User IDs). Short quotations in the essay are used for commentary, with links to the source posts.
- **Created with Grok:** the images discussed were created with Grok by xAI.

## How to cite

Preferred citation (working paper):

> BJ Beyond. (2026). *The Phoenix Experiment: An Observational Report of Template Convergence in Grok Image Replies on X* (Working paper). Zenodo. https://doi.org/10.5281/zenodo.24221577

- Working paper concept DOI (always resolves to the latest version): https://doi.org/10.5281/zenodo.24221577
- Working paper version 1.1.2 DOI: https://doi.org/10.5281/zenodo.24497399

Dataset (concept DOI; always resolves to the latest archived dataset version):

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24209866.svg)](https://doi.org/10.5281/zenodo.24209866)

> BJ Beyond. (2026). *Phoenix Experiment — Grok image interactions dataset* [Data set]. Zenodo. https://doi.org/10.5281/zenodo.24209866

- Concept DOI: https://doi.org/10.5281/zenodo.24209866
- Version v1.0.0 DOI: https://doi.org/10.5281/zenodo.24209867
- Version v1.1.2 DOI: https://doi.org/10.5281/zenodo.24497343
- GitHub repository: https://github.com/bjbeyond81/phoenix-experiment-dataset

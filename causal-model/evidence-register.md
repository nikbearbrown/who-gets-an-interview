# Evidence register

**Register version:** 0.3.1 (2026-12-01)
**Status:** draft. Not reviewed by the study leads.

## Summary

The register is the record of what is known about each arrow and where that knowledge came from. It has three parts:

- **The edge register** ([edge-register.tsv](edge-register.tsv)): one line per arrow, in the same column layout as `examples/fictional-edge-register.tsv` on `main`, with two added columns (which model draws it, and its earlier code). The tables below are generated from it.
- **The node list** ([nodes.tsv](nodes.tsv)).
- **The evidence rows** ([evidence-register.csv](evidence-register.csv)): one row per coded claim, using the fields in [evidence-coding-template.md](evidence-coding-template.md).

**There is still no real evidence.** All twelve rows in the CSV are fictional and exist to show the format. Every arrow's status is `assumed`, `disputed`, `unknown`, or `hypothetical`. No arrow is "supported."

The register never holds effect sizes, probabilities, weights, or scores.

To regenerate the tables after editing a TSV file: `python3 causal-model/tools/render.py`.

## Status words

| Status | Meaning |
|---|---|
| `assumed` | Drawn by the analyst from the study's premise. No evidence yet. |
| `hypothetical` | Added from a draft field-study design in version 0.3.0. Unsupported by any evidence. No more established than `assumed`; marked separately so the later additions can be told apart. |
| `disputed` | The two models disagree, or reviewed expert rows conflict. |
| `unknown` | Existence, direction, or sign is open and neither model commits. |
| `expert_reported` | At least two experts from different vantage points report it in reviewed rows, with scope stated. This means "experts say so," not "true." |
| `vignette_tested` | A controlled vignette has tested it. The result is recorded as direction and scope only. |
| `field_tested` | A field design that varies this arrow alone has tested it. |
| `retired` | Removed from the model. Kept in history with the reason. |
| `fictional_hypothesis`, `fictional_rival_path` | Status words used on `main` for its three example edges. Kept unchanged for F01 to F03. |

An arrow can only move up this list on the strength of the kind of evidence that can bear the weight. See [validation-plan.md](validation-plan.md). Fictional rows move nothing.

## Version rules

The model and the register share one version number.

| Change | Version bump | Example |
|---|---|---|
| A thing or arrow is added, removed, reversed, or recoded in either model | Minor before 1.0, major after | Timing gains an arrow to judgment |
| An arrow's status changes, or real evidence rows are added | Minor | F20 moves from `disputed` to `vignette_tested` |
| Wording, typos, clearer labels | Patch | A label is reworded |

Each version change gets a changelog entry that says **what changed, on what evidence, and what it replaced**. "Updated the diagram" is not an acceptable entry. Following *Living Models* Chapter 17, an entry should read like: "F25 moved from `disputed` to `expert_reported`: reviewed rows from three reviewers and two advisors report unread eligible applications where review happens as applications arrive; scope limited to that kind of posting; see rows E-0031 to E-0038."

Earlier versions are never edited. Git history is the archive.

## When to reopen the model

Adapted from *Living Models* Chapters 17 and 20. Reopen the affected part of the diagram, with a short targeted interview round, when any of these happens:

- A scheduled review comes due: once per co-op hiring cycle.
- The hiring process changes materially: for example, new screening software, or a change in how postings are released.
- AI-assisted applications become common enough that reviewers say they read applications differently (F35, OQ4).
- The labor market shifts sharply.
- A vignette or field result conflicts with an arrow.
- Experts begin describing a step that is not in either diagram.

A conflict concentrated in one part of the diagram suggests a wrong arrow there. Conflict everywhere suggests the whole picture needs rebuilding.

---

## Edges

Node names are defined in [causal-diagrams.md](causal-diagrams.md). Earlier codes are in [code-crosswalk.md](code-crosswalk.md).

### Example edges from `main` (unchanged)

These three are copied from `main` so that this register is a superset of it. They are not yet part of Model A or Model B. See the crosswalk for how they relate.

<!-- BEGIN:edges-main -->
| Edge | From → To | Status | Conditions | What would settle or change it |
|---|---|---|---|---|
| F01 | `evidence_line_placement` → `evidence_noticed` | `fictional_hypothesis` | same facts and role | randomized placement vignette |
| F02 | `evidence_noticed` → `invite` | `fictional_hypothesis` | minimums already met | requires separate identification |
| F03 | `prior_relevant_experience` → `invite` | `fictional_rival_path` | credentials and content held fixed in vignette | not estimated by vignette |
<!-- END:edges-main -->

### In both models

<!-- BEGIN:edges-both -->
| Edge | From → To | Status | Conditions | What would settle or change it |
|---|---|---|---|---|
| F04 | `program_level_year` → `passes_eligibility` | `assumed` | where the posting states a rule on program, level or year | experts describing eligible-on-paper applicants removed, or ineligible ones let through |
| F05 | `grades` → `passes_eligibility` | `assumed` | where the posting states a grade floor | same as F04 |
| F06 | `work_authorization` → `passes_eligibility` | `assumed` | where the posting states an authorization rule | same as F04 |
| F07 | `eligibility_rules` → `passes_eligibility` | `assumed` | all postings with hard requirements | same as F04 |
| F08 | `posting_choice` → `passes_eligibility` | `assumed` | all applications | experts saying posting choice makes no difference to passing the rules |
| F09 | `passes_eligibility` → `read_by_person` | `assumed` | failing ends the application | experts describing reviewers who read applications that failed the rules |
| F10 | `read_by_person` → `judged_fit` | `assumed` | an application must be read to be judged | decisions made by software alone with no person judging |
| F11 | `prior_relevant_experience` → `judged_fit` | `assumed` | applications that are read | experts saying experience does not enter judgment |
| F12 | `skills_held` → `judged_fit` | `assumed` | applications that are read | experts saying skills do not enter judgment |
| F13 | `judged_fit` → `invite` | `assumed` | applications that are read | invitations decided by something other than the reviewer's judgment |
| F14 | `interview_slots` → `invite` | `assumed` | postings with a fixed number of slots | employers that add slots whenever a strong applicant appears |
| F15 | `invite` → `interview_completed` | `assumed` | an invitation is needed but does not guarantee an interview | interviews happening without an invitation step |
| F16 | `application_count` → `interview_completed` | `assumed` | more applications give more chances at an invitation | evidence that more applications lower the quality of each enough to cancel the gain |
| F17 | `scheduling_response` → `interview_completed` | `assumed` | invited applicants | experts saying invited applicants essentially always interview |
| F18 | `scheduling_and_requisition` → `interview_completed` | `assumed` | invited applicants | same as F17 |
| F19 | `help_offered` → `help_used` | `assumed` | students offered the help | offer has no effect on use |
| F41 | `evidence_created` → `prior_relevant_experience` | `hypothetical` | over a cycle or more, not within one application | four-group study, group 2 against the comparison group; tests the offer, not this arrow alone |
| F42 | `evidence_created` → `skills_held` | `hypothetical` | over a cycle or more, not within one application | same as F41 |
| F43 | `prior_relevant_experience` → `evidence_presentation` | `hypothetical` | evidence must exist before it can be presented | blind-scored task in the four-group study; a later application-level experiment |
| F44 | `help_used` → `evidence_presentation` | `hypothetical` | group 3's tailoring support; and the treatment in the later application-level experiment, where the participant signs off that every line is true | tool log; comparison of the attached document with the frozen versions |
| F48 | `networking_activity` → `referral_or_contact` | `hypothetical` | networking may or may not produce a referral | four-group study, group 1 against the comparison group, with referrals recorded; tests the offer, not this arrow alone |
| F49 | `application_timing` → `queue_position` | `hypothetical` | all applications | time from posting opening to submission |
| F50 | `screening_process` → `queue_position` | `hypothetical` | review mode decides what a position means: as applications arrive, in batches, or after a deadline | interview reading-mode questions; timestamps where stored |
<!-- END:edges-both -->

### In Model A only ("the reader decides")

Model A also assumes that every application that passes the eligibility rules is read. That assumption is not an edge. It is the absence of F25 to F30.

<!-- BEGIN:edges-a -->
| Edge | From → To | Status | Conditions | What would settle or change it |
|---|---|---|---|---|
| F20 | `tailoring` → `judged_fit` | `disputed` | Model A: applications that are read. Model B: no such arrow | vignette for stated judgment with facts held fixed; a field design that varies tailoring alone for real stakes |
| F21 | `clarity_and_format` → `judged_fit` | `disputed` | Model A: applications that are read. Model B: no such arrow | vignette varying layout with content fixed |
| F22 | `help_used` → `tailoring` | `disputed` | depends on what the help contains | specification of the help; measured change in applications |
| F23 | `help_used` → `clarity_and_format` | `disputed` | depends on what the help contains | same as F22 |
| F24 | `applicant_pool` → `invite` | `assumed` | Model A: the pool sets how high the bar is | how reviewers describe deciding: good enough, or the best few |
| F45 | `evidence_presentation` → `evidence_noticed` | `hypothetical` | Model A: applications that are read. Model B: no such arrow. Main's F01 is the placement-specific form | vignette; later application-level experiment |
| F46 | `read_by_person` → `evidence_noticed` | `hypothetical` | an application must be read for evidence to be noticed | process description |
| F47 | `evidence_noticed` → `judged_fit` | `hypothetical` | Model A only. Main's F02 draws evidence_noticed to invite directly | same as F45 |
<!-- END:edges-a -->

### In Model B only ("the queue decides")

<!-- BEGIN:edges-b -->
| Edge | From → To | Status | Conditions | What would settle or change it |
|---|---|---|---|---|
| F25 | `application_timing` → `read_by_person` | `disputed` | Model B: postings reviewed as applications arrive. Model A: no such arrow | not testable by a forced-read vignette; queue-condition vignette for stated behavior; field records of timing and review |
| F26 | `referral_or_contact` → `read_by_person` | `disputed` | Model B only | experts on whether a referral changes who gets read |
| F27 | `screening_process` → `read_by_person` | `assumed` | Model B only | process owners describing how reading order is set and whether review is as-arrive, batch, or after deadline |
| F28 | `interview_slots` → `read_by_person` | `disputed` | Model B: reading stops when slots fill | process owners and reviewers on whether they stop reading once slots are filled; timestamps where stored |
| F29 | `internal_pipeline` → `read_by_person` | `assumed` | Model B only | experts on whether returning students take slots first |
| F30 | `applicant_pool` → `read_by_person` | `assumed` | Model B: a larger pool means fewer are read | process description |
| F31 | `help_used` → `posting_choice` | `disputed` | depends on what the help contains | same as F22 |
| F32 | `help_used` → `application_count` | `disputed` | depends on what the help contains | same as F22 |
| F33 | `help_used` → `application_timing` | `disputed` | depends on what the help contains | same as F22 |
| F51 | `queue_position` → `read_by_person` | `hypothetical` | Model B: where review is as applications arrive and reading stops when slots fill. The detailed route for F25 | queue-condition vignette for stated behavior; share submitted after selections were made (descriptive only) |
<!-- END:edges-b -->

### In neither model yet

<!-- BEGIN:edges-neither -->
| Edge | From → To | Status | Conditions | What would settle or change it |
|---|---|---|---|---|
| F34 | `clarity_and_format` → `passes_eligibility` | `unknown` | only where parsing software reads the document before a person does | technical test on fictional résumés in a test instance of the software; not expert opinion |
| F35 | `help_used` → `judged_fit` | `unknown` | sign unknown: text that reads as machine-written may lower judgment | vignette comparing versions |
| F36 | `referral_or_contact` → `judged_fit` | `disputed` | whether a referral changes the judgment or only the attention | vignette can vary a referral note; real referrals cannot be simulated |
| F37 | `unmeasured_traits` → `help_used` | `unknown` | not observable | random assignment removes it for the assigned comparison only |
| F38 | `unmeasured_traits` → `interview_completed` | `unknown` | not observable; also reaches every applicant-changeable signal | same as F37 |
| F39 | `non_qualification_cues` → `judged_fit` | `unknown` | cannot be established by interviews; never treated as a lever | outside this study's methods; recorded so the model does not pretend the pathway is absent |
| F40 | `help_used` → `scheduling_response` | `unknown` | depends on what the help contains | field records separating invitations from completed interviews |
<!-- END:edges-neither -->

### Open questions that are not single arrows

| Code | Question | What interviews can add | What would settle it |
|---|---|---|---|
| OQ1 | Is F13 (`judged_fit` → `invite`) a fixed bar or a rank within slots? | How reviewers describe deciding: "good enough" or "the best few" | Process description; matters for OQ3 |
| OQ2 | Loop: invitation results → the student's later posting choice, number of applications, and tailoring | Advisors' reports of how students adapt | Field records over time, with consent |
| OQ3 | One student's `invite` → another student's, through `interview_slots` | Whether students in one cohort compete for the same postings | A field design with assignment by group, or measured overlap in postings |
| OQ4 | Widespread help → `tailoring` stops telling reviewers anything | Whether reviewers say a signal has stopped being informative | Repeated measurement across cycles |

---

## Candidate public sources (not yet approved, not used as evidence)

These are listed so the study leads can decide whether to approve them. None has been entered as an evidence row. Each citation must be checked against the original before use.

| Source | Why it might be relevant | Status |
|---|---|---|
| Selland, C. and Brown, N. B. *Living Models* (draft). github.com/nikbearbrown/living-models-book | The elicitation method used here | Method source, named by the study lead |
| Bertrand, M. and Mullainathan, S. (2004). "Are Emily and Greg More Employable than Lakisha and Jamal? A Field Experiment on Labor Market Discrimination." *American Economic Review* 94(4). | A well-known field design that varies one thing on otherwise matched résumés; bears on F39 and on what field evidence looks like | Candidate. Citation to be verified. Not approved |
| Kessler, J. B., Low, C. and Sullivan, C. D. (2019). "Incentivized Resume Rating: Eliciting Employer Preferences without Deception." *American Economic Review* 109(11). | A vignette-style design with hypothetical résumés that reviewers know are hypothetical | Candidate. Citation to be verified. Not approved |
| Hemming, V. et al. (2018). "A practical guide to structured expert elicitation using the IDEA protocol." *Methods in Ecology and Evolution* 9(1). | The structured-discussion protocol *Living Models* Chapter 14 describes | Candidate. Citation to be verified. Not approved |

The branch `study-design-grok` lists further sources with DOIs in `methods/paper-2-references.md`. See [branch-comparison.md](branch-comparison.md).

## Changelog

### 0.3.1 (2026-12-01)

- Wording only. The "what would settle it" text for F41, F43, F44, F45 and F48 now refers to the four-group field study in the Letter of Inquiry, and no longer to arms that the letter does not contain (a hackathon arm, an early-application arm, a second cycle). Basis: the study lead's instruction to align this folder to the letter.
- No node or edge added, removed, or reversed. No status changed. No real evidence.

### 0.3.0 (2026-12-01)

- **Four nodes added to both models:** `evidence_created`, `evidence_presentation`, `networking_activity`, `queue_position`. `evidence_noticed`, previously carried only as a node in `main`'s example edges, is now used in Model A.
- **Eleven edges added, F41 to F51, all with status `hypothetical`.** Basis: the layers of the revised field study (presentation, evidence creation, route) in the study lead's review of 2026-12-01. No evidence supports any of them.
- F25 (`application_timing` → `read_by_person`) is kept. F49 and F51 give its detailed route through `queue_position`.
- No existing edge changed status. No real evidence.

### 0.2.0 (2026-12-01)

- **Recoded to the scheme on `main`.** Letter codes for things (S, H, E, C, M, Y, Z, U, L) replaced by snake_case node names. Letter codes for arrows (K, A, B, D) replaced by edge codes F04 to F40, continuing from `main`'s F01 to F03. Basis: instruction from the study lead to adopt one scheme. The full mapping is in [code-crosswalk.md](code-crosswalk.md).
- Compound arrows split into one edge per pair, to fit the one-from, one-to layout on `main`. No arrow was added or removed in meaning.
- Four former "D" entries that are not single arrows became open questions OQ1 to OQ4. One former entry (D13, what the help changes) is now expressed by the `disputed` status of F22, F23, F31, F32 and F33.
- `non_qualification_cues` given a node name; it had been described only in prose.
- F01 to F03 from `main` copied in unchanged.
- Edge register and node list moved to TSV source files; tables and diagrams generated by `tools/render.py`.
- Two word-valued fields added to the evidence rows (`sufficiency`, `review_mode`) and one statement type (`proxy`), to carry three new interview probes. No field can hold a number.
- No change to any arrow's status. No real evidence.

### 0.1.0 (2026-12-01)

- First draft of both models: 26 things, 13 shared arrows, 11 model-specific arrows, 13 disputed or unknown arrows.
- 12 fictional evidence rows added to show the format (`E-F001` to `E-F012`). They do not count as evidence.
- Basis: the study's stated premise and the elicitation method in *Living Models* Chapters 14 to 18 and 20. No interviews, records, or partner information were used.

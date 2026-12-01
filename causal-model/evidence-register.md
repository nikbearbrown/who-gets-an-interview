# Evidence register

**Register version:** 0.1.0 (2026-12-01)
**Status:** draft. Not reviewed by the study leads.

## Summary

The register is the record of what is known about each arrow and where that knowledge came from. It has two parts:

- **The arrow table** (this file): one entry per arrow, with its status in each model and what would settle it.
- **The evidence rows** ([evidence-register.csv](evidence-register.csv)): one row per coded claim, using the fields in [evidence-coding-template.md](evidence-coding-template.md).

**In version 0.1.0 there is no real evidence.** All twelve rows in the CSV are fictional and exist to show the format. Every arrow's status is therefore `assumed`, `disputed`, or `unknown`. No arrow is "supported."

The register never holds effect sizes, probabilities, weights, or scores.

## Status words

| Status | Meaning |
|---|---|
| `assumed` | Drawn by the analyst from the study's premise. No evidence yet. |
| `disputed` | The two models disagree, or reviewed expert rows conflict. |
| `unknown` | Existence, direction, or sign is open and neither model commits. |
| `expert_reported` | At least two experts from different vantage points report it in reviewed rows, with scope stated. This means "experts say so," not "true." |
| `vignette_tested` | A controlled vignette has tested it. The result is recorded as direction and scope only. |
| `field_tested` | A field design that manipulates this arrow has tested it. |
| `retired` | Removed from the model. Kept in history with the reason. |

An arrow can only move up this list on the strength of the kind of evidence that can bear the weight. See [validation-plan.md](validation-plan.md). Fictional rows move nothing.

## Version rules

The model and the register share one version number.

| Change | Version bump | Example |
|---|---|---|
| A thing or arrow is added, removed, or reversed in either model | Major (1.0.0) | Timing gains an arrow to judgment |
| An arrow's status changes, or real evidence rows are added | Minor (0.2.0) | D1 moves from `disputed` to `vignette_tested` |
| Wording, typos, clearer labels | Patch (0.1.1) | A node is renamed for clarity |

Each version change gets a changelog entry that says **what changed, on what evidence, and what it replaced**. "Updated the diagram" is not an acceptable entry. Following *Living Models* Chapter 17, an entry should read like: "D2 moved from `disputed` to `expert_reported`: reviewed rows from three reviewers and two advisors report unread eligible applications where review happens as applications arrive; scope limited to that kind of posting; see rows E-0031 to E-0038."

Earlier versions are never edited. Git history is the archive.

## When to reopen the model

Adapted from *Living Models* Chapters 17 and 20. Reopen the affected part of the diagram, with a short targeted interview round, when any of these happens:

- A scheduled review comes due: once per co-op hiring cycle.
- The hiring process changes materially: for example, new screening software, or a change in how postings are released.
- AI-assisted applications become common enough that reviewers say they read applications differently (D4, D12).
- The labor market shifts sharply.
- A vignette or field result conflicts with an arrow.
- Experts begin describing a step that is not in either diagram.

A conflict concentrated in one part of the diagram suggests a wrong arrow there. Conflict everywhere suggests the whole picture needs rebuilding.

---

## Arrow table, version 0.1.0

Node codes are defined in [causal-diagrams.md](causal-diagrams.md).

### Shared arrows (in both models)

| Code | From → To | In A | In B | Status | Fictional rows (not evidence) | What would change it |
|---|---|---|---|---|---|---|
| K1 | H1, H4, H5 with E1 → M1 | Yes | Yes | `assumed` | E-F012 | Experts describing eligible-on-paper applicants removed, or ineligible ones let through |
| K2 | S1 → M1 | Yes | Yes | `assumed` | | Experts saying posting choice makes no difference to passing the rules |
| K3 | M1 → M2 (failing ends it) | Yes | Yes | `assumed` | E-F002 | Experts describing reviewers who read applications that failed the rules |
| K4 | M2 → M3 (must be read to be judged) | Yes | Yes | `assumed` | | Decisions made by software alone, with no person judging |
| K5 | H2, H3 → M3 | Yes | Yes | `assumed` | | Hard to imagine; would need experts saying experience and skills do not enter judgment |
| K6 | M3 → Y1 | Yes | Yes | `assumed` | | Invitations decided by something other than the reviewer's judgment |
| K7 | E3 → Y1 | Yes | Yes | `assumed` | | Employers that add slots whenever a strong applicant appears |
| K8 | C1 → Y1 (A) or C1 → M2 (B) | Yes | Yes, different target | `assumed` | | See D5 |
| K9 | Y1 → Y2 | Yes | Yes | `assumed` | | Interviews happening without an invitation step |
| K10 | S2 → Y2 (more applications, more chances) | Yes | Yes | `assumed` | | Evidence that more applications lower the quality of each enough to cancel the gain |
| K11 | S7 → Y2 | Yes | Yes | `assumed` | | Experts saying invited applicants essentially always interview |
| K12 | E5 → Y2 | Yes | Yes | `assumed` | E-F008 | Same as K11 |
| K13 | Z → U | Yes | Yes | `assumed` | | Offer has no effect on use (for example, students already use equivalent tools) |

### Arrows in one model only

| Code | From → To | In A | In B | Status | What would change it |
|---|---|---|---|---|---|
| A1 | S4 → M3 | Yes | No | `disputed` (see D1) | |
| A2 | S5 → M3 | Yes | No | `disputed` | Vignette varying format with content fixed |
| A3 | U → S4, S5 | Yes | No | `disputed` (see D13) | Description of what the help contains; measured change in applications |
| A4 | All eligible applications are read | Yes (assumption) | No | `disputed` (see D2) | Process owners describing unread eligible applications |
| B1 | S3 → M2 | No | Yes | `disputed` (see D2) | |
| B2 | S6 → M2 | No | Yes | `disputed` | Experts on whether a referral changes who gets read |
| B3 | E2 → M2 | No | Yes | `assumed` within B | Process owners describing how reading order is set |
| B4 | E3 → M2 (reading stops when slots fill) | No | Yes | `disputed` | Fictional E-F010 illustrates; real process-owner reports needed |
| B5 | E4 → M2 | No | Yes | `assumed` within B | Experts on whether returning students take slots first |
| B6 | C1 → M2 | No | Yes | `assumed` within B | |
| B7 | U → S1, S2, S3 | No | Yes | `disputed` (see D13) | Same as A3 |

### Disputed and unknown arrows

| Code | Arrow | Status | What interviews can add | What would settle it |
|---|---|---|---|---|
| **D1** | S4 Tailoring → M3 Reviewer's judgment | `disputed` | Whether reviewers report it, and among which applications | A vignette can test it for stated judgments with facts held fixed. Whether it holds with real stakes needs a field design that varies tailoring alone |
| **D2** | S3 Timing → M2 Read by a person | `disputed` | Whether process owners and reviewers report unread eligible applications, and under what review process | Cannot be tested by a vignette, which forces every application to be read. Needs field records of timing and review, or a field design that varies timing |
| **D3** | S5 Format → M1 or M2 through parsing software | `unknown` | Process owners' description of what the software does | Technical test on fictional résumés in a test instance of the software; not expert opinion |
| **D4** | U → M3 through text that reads as machine-written | `unknown`, sign unknown | Whether reviewers say they notice, and what they do | Vignette comparing versions; field outcome cannot isolate it |
| **D5** | M3 → Y1: fixed bar or rank within slots | `unknown` form | How reviewers describe deciding: "good enough" or "the best few" | Process description; matters for D11 |
| **D6** | S6 Referral → M3 directly | `disputed` | Reviewer reports with scope | Vignette can vary a referral note; real referrals cannot be simulated |
| **D7** | Y1 results → later S1, S2, S4 | `unknown`; loop | Advisors' reports of how students adapt | Field records over time, with consent |
| **D8** | L → S1 to S7, U, Y2 | `unknown`; unobserved | Nothing | Random assignment of the offer removes it for the offer. It remains for any comparison of users with non-users |
| **D9** | Non-qualification cues → M3 | `unknown` | Almost nothing; experts rarely report it | Outside this study's methods. Recorded so the model does not pretend the pathway is absent. Never a lever |
| **D10** | U → S7 or other steps before the interview | `unknown` | What stops invited applicants from interviewing | Field records separating invitations from completed interviews |
| **D11** | One student's Y1 → another's, through E3 | `unknown` | Whether students in one cohort compete for the same postings | Field design with assignment by group, or measurement of overlap in postings |
| **D12** | Widespread help → S4 loses meaning | `unknown`; cohort loop | Whether reviewers say a signal has stopped being informative | Repeated measurement across cycles |
| **D13** | U changes content (S4, S5) or search behavior (S1, S2, S3) | `disputed` | Nothing directly | The specification of the help, and measured application behavior in the field |

---

## Candidate public sources (not yet approved, not used as evidence)

These are listed so the study leads can decide whether to approve them. None has been entered as an evidence row. Each citation must be checked against the original before use.

| Source | Why it might be relevant | Status |
|---|---|---|
| Selland, C. and Brown, N. B. *Living Models* (draft). github.com/nikbearbrown/living-models-book | The elicitation method used here | Method source, named by the study lead |
| Bertrand, M. and Mullainathan, S. (2004). "Are Emily and Greg More Employable than Lakisha and Jamal? A Field Experiment on Labor Market Discrimination." *American Economic Review* 94(4). | A well-known field design that varies one thing on otherwise matched résumés; bears on D9 and on what field evidence looks like | Candidate. Citation to be verified. Not approved |
| Kessler, J. B., Low, C. and Sullivan, C. D. (2019). "Incentivized Resume Rating: Eliciting Employer Preferences without Deception." *American Economic Review* 109(11). | A vignette-style design with hypothetical résumés that reviewers know are hypothetical | Candidate. Citation to be verified. Not approved |
| Hemming, V. et al. (2018). "A practical guide to structured expert elicitation using the IDEA protocol." *Methods in Ecology and Evolution* 9(1). | The structured-discussion protocol *Living Models* Chapter 14 describes | Candidate. Citation to be verified. Not approved |

## Changelog

### 0.1.0 (2026-12-01)

- First draft of both models, 26 things, 13 shared arrows, 11 model-specific arrows, 13 disputed or unknown arrows.
- 12 fictional evidence rows added to show the format (`E-F001` to `E-F012`). They do not count as evidence.
- No real evidence. No arrow has a status above `assumed`, `disputed`, or `unknown`.
- Basis: the study's stated premise and the elicitation method in *Living Models* Chapters 14 to 18 and 20. No interviews, records, or partner information were used.

# Reconciliation: validation plan against the Letter of Inquiry

**Date:** 2026-12-01, second version. **Report only.** Nothing on `main` was edited. The letter was not edited.

## Summary

The first version of this report could not find the Letter of Inquiry. It is now on `main` at `letter/who-gets-an-interview-loi.md`. This version compares against it, as of commit `d296ac2`.

**The validation plan's field study has been rewritten to match the letter** (`validation-plan.md`, section 3): four groups assigned at random per student, the same AI assistance and usual advising for everyone, and a primary outcome of at least one completed employer interview within eight weeks across all channels. The study slice with a coin flip per posting, which was the plan's main design for a few hours, is now the later, conditional experiment that the letter mentions in one sentence.

Two kinds of difference remain:

1. **Between the letter and this folder:** small. Mostly places where the plan adds detail or raises a point the letter is silent on. Listed below by topic.
2. **Between the letter and the rest of `main`:** large. `main`'s README and two methods files still describe a two-group comparison of a 3-3-2 time-allocation plan against application-focused planning. The letter's last sentence sends readers to this repository, where they will find that different design.

"Would need to change" names the document that would have to move for the pair to agree. It does not say which should.

---

## 1. The letter against this folder

### Population

| | Says |
|---|---|
| Letter | Consenting adult engineering students, recruited before active co-op search, initially through one named co-op program. Randomized within cohort and within strata of baseline coaching access. Prior AI use, experience and intended roles recorded. |
| Plan (section 3.1) | The same, without naming the program. |

- **Naming.** The letter names the partner program and three people. This folder was written under an instruction to keep the partner unnamed on GitHub. Either this folder may now name them, or it stays as it is. Reason: the letter is public on `main`, so the name is already in the repository.
- **Scope of the claim.** The letter's opening question is about "an early-career job seeker." Its sample is engineering co-op students in one program. The plan claims nothing beyond the sample. If the letter's framing is kept, the protocol would need to say how far results are meant to travel.
- **Work authorization** is not a stratum or a planned subgroup in the letter. The plan raises it (section 3.7). The letter or the later protocol would need to change if it is to be included. Reason: it is a held status that meets an employer rule, and it may shape interview access more than any offer.

### Duration

| | Says |
|---|---|
| Letter | Primary outcome within eight weeks. A three-year project. |
| Plan | The same window. |

- **When the eight weeks start** is not stated in the letter. The plan raises it (section 3.7, point 1). The protocol would need to say. Reason: groups 1 and 2 offer activities that take weeks, and a count that starts with the support measures them while they are still building.
- **A longer follow-up** is not in the letter. Offers and placements are secondary outcomes with no stated horizon. The plan suggests following to the end of the co-op cycle. The protocol would need to add it if wanted.

### Sample size

| | Says |
|---|---|
| Letter | No numbers. Size to be set from pilot interview rates, reach and follow-up. Cohorts pooled if needed. |
| Plan (section 3.5) | The same, plus planning assumptions labeled as such: about 150 per group, about 600 across four groups, for one illustrative gain; more to tell two interventions apart. |

- No conflict. The plan's figures would need to be replaced by pilot figures. The letter would not need to change. If a full proposal is invited, the funder's requirements ask for power calculations where appropriate, so numbers will be needed then.
- **Ranking.** The letter's primary question is which intervention produces the largest increase. Ordering three interventions needs a larger sample than detecting each against the comparison group. The letter already says to report uncertainty if ranks cannot be distinguished. No change needed, but the pilot should size for the ranking and not only for the simpler contrast.

### Outcomes

| | Says |
|---|---|
| Letter | Primary: at least one completed employer interview per student within eight weeks, across all channels. Secondary: invitations, applications, conversations, referrals, portfolio evidence, offers, placements. A role-relevant task scored without assignment labels. Identical follow-up; a subset corroborated. |
| Plan (section 3.2) | The same. |

- **What counts as a completed interview** is not defined in the letter. The plan asks for a written definition before the study starts. The protocol would need to add it. Reason: recruiter screening calls and one-way recorded interviews need an explicit yes or no, and the answer changes the primary outcome.
- The study lead confirmed on 2026-12-01 that a completed interview within eight weeks remains the required outcome. Letter and plan agree.

### What participants are offered

| | Says |
|---|---|
| Letter | Four groups: structured outreach and informational conversations; role-relevant practice and a portfolio artifact; identifying fitting openings and tailoring truthful applications; a comparison group with general co-op search planning. All keep usual advising, comparable study contact, and the same routine AI search and drafting assistance. No group is asked to avoid anything. |
| Plan (section 3.1) | The same. |

- **Group 3 against the comparison group.** The plan notes the contrast may be thin, since both have AI drafting and usual advising (section 3.7, point 3). The protocol would need to spell out what "general co-op search planning" contains. The letter need not change.
- **Elements from earlier drafts of the plan that are not in the letter** are listed in `validation-plan.md`, section 3.8: a hackathon arm, an arm supporting early application, a second recruitment cycle, a coin flip inside every group, and the platform's interview-selection status as the main outcome. They have been removed from the plan's design. If any is wanted, the protocol would need to add it.

### Analysis

| | Says |
|---|---|
| Letter | Intention-to-treat differences for each intervention against the comparison, from a linear probability model with assignment indicators and stratum fixed effects. Ranking with simultaneous 95% intervals. A planned coaching-access interaction. Follow-up by arm; bounds for missing outcomes. Estimates describe the effect of offering. |
| Plan (section 3.3) | The same, plus one optional addition. |

- **The plan adds an optional secondary estimate of the effect of doing the activity,** marked "not in the letter." The letter says its estimates describe the effect of offering. Either the plan drops the addition or the protocol adopts it with its assumption stated.
- **Registration of the analysis plan before assignment** is in the plan's order of work. The letter says the analysis plan is finalized in the first six months and the protocol is released, without saying "registered in advance." The protocol would need to say so if intended.

### Expert interviews and causal models

| | Says |
|---|---|
| Letter | Interview people who make screening decisions; translate their reasoning into competing causal models; have them check the interpretation. Calls these "formal causal models." |
| This folder | The same three steps. Two competing diagrams with statuses. No numbers on any arrow, by instruction. |

- **"Formal."** If the letter means diagrams with stated assumptions, the two agree. If it means models with estimated strengths, this folder does not do that and was told not to derive strengths from expert opinion. One of them would need a clarifying phrase.

### Vignettes

| | Says |
|---|---|
| Letter | Fictional vignettes can vary the visibility of genuine evidence and arrival order. |
| Plan (section 2) | A forced-read condition and a queue condition. Varies evidence visibility and arrival order, and also wording matched to the posting, layout, machine-sounding text, and a referral note. |

- The plan varies more things than the letter lists. No conflict if the letter's two are examples. If the letter's list is meant to be complete, the plan would need to narrow.

### The later application-level experiment

| | Says |
|---|---|
| Letter | "With approval and enough observations, a later application-level experiment could vary evidence presentation while holding qualifications fixed." Real screening-queue effects require separate evidence. |
| Plan (section 3.6) | A full design for that experiment: a fixed study slice, two frozen versions, a coin flip per posting. Marked conditional and separate. A descriptive queue measurement. |

- No conflict. The plan is more detailed than the letter. Nothing needs to change unless the detail is thought to over-commit.

### The partner's role

| | Says |
|---|---|
| Letter | A co-investigator who is co-op faculty; two co-op staff as proposed implementation leads "for integrating the study into advising and coordinating employer engagement." Institutional commitments and data access require separate approval. |
| Plan | Participation does not affect ordinary advising. Follow-up identical across groups. For the later experiment only: advisors do not assign versions or know which applications are treated. |

- **Who delivers the offers and who collects the outcomes** is not stated in the letter. If advisors deliver the offers, they will know each student's group. The plan would need to add, or the protocol would need to say, that outcome collection is done by someone who does not know the group. Reason: the primary outcome is mostly self-reported, and uneven contact could change what is reported.
- **"Coordinating employer engagement."** The letter does not say what employers are told or asked. The plan assumes employers are not involved in the four-group study. One of them would need to say more.

### Timeline

| | Says |
|---|---|
| Letter | First six months: approvals, data coverage, workflow refinement, begin expert elicitation, test follow-up feasibility, finalize the analysis plan. Year 2: descriptive cohort analysis, vignettes, the randomized study across approved cohorts if feasible. Year 3: analysis and publication. |
| Plan (section 5) | Approvals; pilot the guide; interviews; vignette; pilot; register the analysis plan; four-group study; then the later experiment if approved. No dates. |

- **Order.** The letter finalizes the analysis plan in the first six months. It also sizes the trial from the pilot. The plan puts the pilot before the analysis plan is registered. The letter's timeline would need to say when the pilot runs, or the plan's order would need to change.
- **Months 7 to 12** are not assigned in the letter.
- No conflict on the overall sequence.

### Which paper

- The letter places the randomized study in the first paper and the causal models in the second. This folder's README says it belongs to the second paper. Under the letter, sections 1 and 2 of the validation plan belong to the second paper and section 3 to the first. The README would need to change. Reason: the letter is the later and more authoritative statement.

---

## 2. The letter against the rest of `main`

These files on `main` describe a different field study from the letter. This branch does not edit `main`.

| File on `main` | What it says | What the letter says |
|---|---|---|
| `README.md`, paper table, row 2 | "a proposed equal-time field comparison of 3-3-2 time allocation versus application-focused planning" as evidence for Paper 2 | Four groups, three individual interventions ranked against a comparison group, in Paper 1 |
| `methods/paper-2-living-models.md`, step 4 | Randomizes an offer of the 3-3-2 time allocation against application-focused planning under equal time; estimates "the difference between the packages, not any single mechanism" | Each of three interventions is offered separately |
| `methods/3-3-2-interventions.md`, "Evaluation" | Two groups; "the design estimates a package effect"; component tests are "later tests" | The component tests are the main study |
| `README.md`, paper table, row 1 | Paper 1 is observed outcomes with denominators | Paper 1 also estimates and ranks the interventions |

- **These three files would need to change to match the letter,** or the letter's link to the repository would need to point somewhere that matches. Reason: the letter says draft measures and data sources are in the public repository, and a reader who follows the link finds a two-group package comparison.
- The primary outcome agrees everywhere: at least one completed interview per student in eight weeks.

## 3. The other draft branch

`study-design-grok` describes a third field design: an offer of AI-assisted help against usual services, the design in the original brief. It matches neither the letter nor `main`. See [branch-comparison.md](branch-comparison.md).

## What was decided, and what is still open

**Decided by the study lead on 2026-12-01:**

- A completed interview within eight weeks remains the required outcome.
- This folder's field design is aligned to the letter's four groups.

**Still open:**

1. Whether this folder may name the partner, now that the letter does.
2. When the eight weeks start, and what counts as a completed interview.
3. Who collects outcomes, and whether they know the student's group.
4. Whether "formal causal models" means diagrams or estimated models.
5. Whether `main`'s README and methods files will be brought into line with the letter.

# Validation plan

**Status:** draft v0.1.0, 2026-12-01. Not reviewed by the study leads. Written without sight of the Letter of Inquiry; anything here that touches the field design must be reconciled with it by the study leads.

## Summary

Three kinds of evidence can bear on the causal model. Each can carry a different weight, and none can do another's job.

| Evidence | What it can establish | What it cannot |
|---|---|---|
| **Expert interviews** | What experts believe the steps are, in what order, where the gates are, and where experts with different vantage points disagree | That any arrow is real; how large anything is; anything about applications the expert never saw |
| **Controlled vignette** | Whether changing one thing on a fictional application, with everything else fixed, changes reviewers' stated judgment | Anything that depends on a real queue, real slots, or real stakes; anything about completing an interview |
| **Field outcomes** | Whether offering the help changes the share of students who complete an interview within eight weeks | Which arrow carried the change, unless the design varies that arrow by itself |

The field study tests **the offer**: structured AI-assisted job-search help on top of usual co-op services. A positive result means the offer worked in that setting. It does not confirm Model A, Model B, or any single arrow, because the offer could work through wording, through timing, through sending more applications, or through steps after the invitation.

Throughout, the three classes stay separate (what an applicant can change, what they already hold, what the employer controls), and being invited (`invite`) stays separate from completing an interview (`interview_completed`).

**Nothing in this plan turns expert opinion into an effect size, a probability for any person, or a screening rule.**

## The ladder of evidence, in this study

*Living Models* (Chapters 5 and 14) separates seeing, doing, and imagining. Applied here:

- Experts mostly report what they have **seen**, plus what they **imagine** would have happened ("if they had applied earlier…"). The imagined cases are what the interview is designed to collect. They are informed guesses about structure, not observations of it.
- A vignette is **doing**, in an artificial setting: the researcher changes one thing and watches the stated judgment.
- A field experiment is **doing**, in the real setting, but only for the thing that was randomly assigned. Here that is the offer.

## 1. What expert interviews can establish

### They can establish

| Claim type | Example of a legitimate conclusion |
|---|---|
| Vocabulary and the list of things | "Experts distinguish applications that were opened from those that were not." |
| The order of steps the expert takes part in | "Reviewers at this vantage point report that an eligibility filter runs before they see anything." |
| The existence of a gate the expert operates | "Process owners report that some postings carry a rule that removes applicants without a given status." |
| How each thing is sorted into the three classes | "Experts split on whether a referral is something an applicant arranges or already has." |
| Candidate arrows, with scope | "Among applications they opened, reviewers report that wording matched to the posting changed their judgment." |
| "No difference" claims | "Reviewers report that the arrival day did not change their judgment of an application once opened." |
| Boundary conditions | "Reviewers say the rule fails for applicants the team already knows." |
| Where and why experts disagree | "Reviewers and advisors differ on timing; they are describing different sets of applications." |
| What the model is missing | A step or thing no diagram had |
| Steps between invitation and interview | "Advisors report invited students whose interview fell after the counted period." |

### They cannot establish

| Limit | Why |
|---|---|
| That an arrow is real | A person's account of why they decided is not the same as what drove the decision. People are often confident and wrong about their own reasons. |
| Anything about applications they never saw | A reviewer sees only what reached them. A claim about "all applicants" from that seat is a claim about the survivors of earlier steps (*Living Models* Chapter 15: "among whom does this hold?"). |
| How large or how frequent anything is | The interview does not ask, and impressions of frequency are driven by memorable cases. |
| Whether their beliefs are accurate | Most reviewers never learn what became of the people they declined, so that belief has never been corrected by feedback. |
| Whether the help changes any signal | Experts are describing hiring, not the help. |
| Anything about discrimination pathways (F39) | Rarely reported, and not reliably. |
| Anything about a particular student | The unit is the expert's account of a process, not a prediction for a person. |

### Checks that make interview evidence as good as it can be

1. **Scope on every row.** No row without "among whom."
2. **Vantage point on every row.** Claims are reported by vantage point, never pooled.
3. **Basis on every row.** "Saw it" is kept apart from "inferred it" and "heard it."
4. **Expert review of the model card.** Unreviewed rows change nothing.
5. **Both discriminating questions asked every time,** in neutral wording: timing, and rewording with the same facts.
6. **Second-coder check** on coding and de-identification.
7. **Disagreement reported as disagreement.** No averaging, no vote counts presented as strength.
8. **A stopping note, not a sample-size claim.** Interviews continue until new sessions stop adding things or arrows, and the write-up says so plainly. It makes no claim to represent employers in general.

### What interview results may be used for

- Choosing what the vignette varies.
- Choosing what the field study must measure to keep `invite` and `interview_completed` apart.
- Revising the diagrams and the register.

### What they may not be used for

- Advice to applicants presented as proven.
- Any score, ranking, weight, or rule for screening or for predicting who gets an interview.
- Any number attached to an arrow.

## 2. What a controlled vignette can test

A vignette here means: reviewers who know the task is hypothetical rate or choose among **fictional** applications that differ in exactly one or two things. No fictional application is sent to a real posting, and no employer is deceived.

### It can test

| Arrow | How | What a result means |
|---|---|---|
| **F20** Tailoring → judgment | Same fictional applicant, same facts, general wording versus wording matched to the posting | Whether stated judgment moves when wording alone changes |
| F21 Format → judgment | Same content, clear versus cluttered layout | Same, for layout |
| **F35** Machine-sounding text → judgment | Same facts, plainly human-written versus heavily polished | Direction of any change, which could be negative |
| F36 Referral note → judgment | Same application with and without a note that a team member suggested the applicant | Whether judgment, not just attention, moves |
| Expert "no difference" claims | Vary the thing experts said would not matter | Whether the claim survives |
| Gates versus judgment | Cross a held credential that fails a stated rule with strong or weak wording | Whether a rule really ends the application or is weighed against other things (assumption 1) |
| Changeable versus held | Cross tailoring with held experience | Whether wording moves judgment only when the experience is there to describe |

### It cannot test

| Limit | Why it matters here |
|---|---|
| **F25 Timing → being read** | In a vignette every application is read. The task removes the queue, which is the whole of Model B's claim. **A vignette is therefore tilted toward Model A.** A vignette showing that tailoring moves judgment does not show Model A is right. It shows that one arrow exists among applications that are read. |
| Slots, the pool, and the internal pipeline (`interview_slots`, `internal_pipeline`, `applicant_pool`) | No real scarcity |
| Real stakes | A reviewer rating fictional people has nothing to lose and may behave as they think they should |
| Parsing software (F34) | That needs a technical test, not a human rater |
| Completion (`interview_completed`) | No interview follows a vignette |
| The help itself | A vignette varies a signal, not the offer of help |
| Loops (OQ2, OQ4) and competition between students (OQ3) | One-shot ratings have no time and no rivals |

### Design notes

- All materials fictional, built by the study team, and labeled as such to reviewers.
- Decide the comparisons and the reading of each possible result **before** collecting anything, and write them down in the repository.
- Report results as direction and scope on the vignette's own scale: "reviewers rated the matched version higher, among applications with the relevant experience." Do not convert a vignette result into a statement about real invitation rates or about what any applicant should expect.
- A vignette result moves an arrow to `vignette_tested`. It does not make it `field_tested`.
- Whether reviewers can be recruited, and under what review, is not settled and is not assumed here.

## 3. What requires field outcomes

### The field study's question

> Does offering structured AI-assisted job-search help, on top of usual co-op services, increase the share of students who complete an interview within eight weeks?

With random assignment of the offer, the comparison of the two groups answers that question for that setting. This is the only causal conclusion the field study supports by design.

### Why it is a test of the offer and not of an arrow

In both diagrams the offer reaches `interview_completed` by several routes at once:

| Route | Arrows |
|---|---|
| Better wording, so more invitations per application | `help_used` → `tailoring` → `judged_fit` → `invite` → `interview_completed` |
| Earlier applications, so more are read | `help_used` → `application_timing` → `read_by_person` → `invite` → `interview_completed` |
| More applications, so more chances | `help_used` → `application_count` → `interview_completed` |
| Better choice of postings, so fewer blocked by rules | `help_used` → `posting_choice` → `passes_eligibility` → `invite` → `interview_completed` |
| Smoother scheduling after an invitation | `help_used` → `scheduling_response` → `interview_completed` |
| A negative route: text that reads as machine-written | `help_used` → `judged_fit` (F35) |

A rise in `interview_completed` is consistent with any mix of these. A flat result is consistent with routes that cancel. So:

- **A positive result does not show Model A is right**, even if the help was designed around wording.
- **A null result does not show any arrow is absent.** The help may not have changed the signal, students may not have used it, or the eight-week window may have been too short for invitations to become interviews (application 3 in the fictional example).

### What only field data can address

| Question | What it needs |
|---|---|
| Does the offer change `interview_completed`? | Random assignment of the offer; `interview_completed` measured the same way in both groups |
| Does the offer change `invite`? | Invitations recorded separately from completed interviews, per student |
| Do invitations turn into interviews within the window? | Dates of invitation and interview, or at least their order and whether inside the window |
| Does the offer change what students do (`posting_choice` to `clarity_and_format`)? | Counts and timing of applications; a way to describe wording without collecting the documents into GitHub |
| Is timing linked to being read (F25)? | Employer-side process information, which this study may never have |
| Do students compete for the same slots (OQ3)? | Overlap of postings across the two groups |
| Do students adapt after silence (OQ2)? | Application behavior over the eight weeks |

All of these involve student records. None may be collected until the approvals and consents are in place, and **none ever goes into GitHub**. The list says what the questions require. It does not say the study has, or will have, any of it.

### Traps to keep out of the analysis

1. **Comparing users with non-users.** Students who take up the help differ from those who do not in ways no one measures (F37 and F38). Only the comparison by **offer** is protected by random assignment.
2. **Comparing interview completion among invited students only.** Being invited happens after the offer and may be changed by it. The invited students in the two groups are then different kinds of students, and a comparison among them is not a fair test of anything. Report `invite` and `interview_completed` each for everyone assigned.
3. **Reading the routes off the mediators.** If the offered group sends more applications and also completes more interviews, that pattern is suggestive and no more. It does not show that the extra applications caused the extra interviews.
4. **Treating the window as neutral.** A student invited in week seven and interviewed in week ten counts as "no interview." An offer that speeds things up can look better than one that produces more invitations later.
5. **Ignoring competition.** If students in both groups apply to the same postings with fixed slots, gains in the offered group may come partly at the other group's expense. The comparison would then overstate what would happen if everyone got the offer.
6. **Ignoring what the comparison group does anyway.** Students not offered the structured help may use AI tools on their own. The contrast is "offered structured help" versus "usual services plus whatever students do unprompted."

### What it would take to test a single arrow in the field

These are descriptions of what would be required. They are not proposals or commitments.

| Arrow | Design that could bear on it |
|---|---|
| F20 Tailoring | Separate versions of the help, one limited to wording and one without it, assigned at random |
| F25 Timing | A version of the help that only prompts earlier applications; or employer process records |
| `application_count` Volume | A version that only supports sending more applications |
| OQ3 Competition | Assignment by group rather than by student, with groups that do not share postings |
| OQ4 Signal wearing out | Repeating the study across hiring cycles as use of AI help spreads |

## 4. Observations that would separate the two models

Stated in advance, in words. None of these is available now.

| Observation | Leans toward | Kind of evidence |
|---|---|---|
| Process owners describe eligible applications that were never opened | B (against A's assumption) | Interview, reported as belief with scope |
| Process owners describe every eligible application being read before any decision | A (against B's central arrow) | Interview |
| Reviewers and advisors disagree on timing, and the disagreement disappears once scope is stated | A mix: both arrows, different applications | Interview and review |
| Wording alone moves stated judgment in a vignette | F20 exists among read applications; says nothing on F25 | Vignette |
| Wording alone does not move stated judgment, even with nothing to lose | Against F20, and so against A | Vignette |
| The answer differs by employer screening process | Neither model alone; the model needs `screening_process` as a condition | Interview, then field |
| The offer raises `interview_completed` | Neither. Both models allow it | Field |
| The offer raises `invite` but not `interview_completed` | Neither, but points at the invitation-to-interview steps and the window | Field |

## 5. Order of work

1. Settle human-subjects review and source approval. Nothing below starts before this.
2. Pilot the guide with people playing experts from fictional scripts.
3. Run interviews; code; expert review; disputed-arrow round. Register moves to 0.2.0 or later.
4. Write down, before any vignette data exist, what will be varied and how each result will be read.
5. Run the vignette if feasible. Update the register.
6. Use the revised diagram to decide what the field study measures, keeping `invite` and `interview_completed` separate.
7. After the field study, record what it showed about the offer, and list which arrows remain untested.

## Open items for the study leads

- Reconcile section 3 with the Letter of Inquiry, which this draft has not seen or changed.
- Decide whether a vignette is in scope and who the reviewers could be.
- Decide which public sources are approved (candidates are listed in [evidence-register.md](evidence-register.md)).
- Decide whether competition between students for the same postings (OQ3) needs a design response or a stated limitation.

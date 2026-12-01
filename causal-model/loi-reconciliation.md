# Reconciliation: validation plan against the Letter of Inquiry

**Date:** 2026-12-01. **Report only.** Nothing on `main` was edited. No decision is made here.

## Summary

**The Letter of Inquiry is not on `main`.** A search of every file on `main` (at commit `3bd92cf`) and on `study-design-grok` for "Letter of Inquiry", "LOI" and the funder's name found nothing. The reconciliation the request asked for could not be done.

What could be done is a comparison of the three descriptions of the field study that do exist. They disagree with each other, and the LOI will have to match one of them:

| | Source | What is randomized | Primary outcome |
|---|---|---|---|
| **V** | `causal-model/validation-plan.md` on this branch, as first written (commit `94ae311`) | An offer of structured AI-assisted job-search help, on top of usual co-op services | At least one completed interview per student in eight weeks |
| **M** | `main`: `README.md`, `methods/paper-2-living-models.md` (step 4), `methods/3-3-2-interventions.md` ("Evaluation"), `data/README.md` | An offer of the 3-3-2 time-allocation plan against application-focused planning, under equal time. Both groups have the same AI support | At least one completed interview per student in eight weeks |
| **R** | The review of this branch dated 2026-12-01, section 3 (pasted into the working session; not in the repository) | Which version of an application is submitted, by posting, inside a fixed slice of each student's search; plus student-level support arms | Interview invitation: per posting on the partner's job platform, and per student through any channel |

The two largest differences:

1. **What is being tested.** V tests AI-assisted help. M and R both give everyone the AI support, so neither tests it. M tests a time-allocation package. R tests one change to an application at a time, plus student-level activities.
2. **What counts as success.** V and M count a completed interview within eight weeks. R counts invitations and measures two hiring cycles.

The later steps on this branch rewrite the validation plan toward R, as the review asked. After that rewrite, the validation plan will differ from `main` on both points until one of them changes.

When the LOI is placed on `main`, or its text is supplied, this file should be redone against it.

---

## Decision recorded after this report

**2026-12-01, study lead:** a completed interview within eight weeks remains a required outcome of the field study. The validation plan now carries it as the required participant-level outcome (section 3.0), with invitation reported beside it. This removes the disagreement described under "Outcomes" below between R and the other two descriptions. The disagreement about what is randomized remains.

## Differences, by topic

"Would need to change" names the document that would have to move for the pair to agree. It does not say which should.

### Population

| | Says |
|---|---|
| V | "Students." Not otherwise defined. |
| M | "Consenting adult searchers" at a proposed co-op partner (`data/README.md`). |
| R | Students in the partner's co-op program; describes the program as having about a thousand students. Reviewers and experts are a second population for interviews and the vignette. |

- **V against M:** V would need to add "consenting adults" and the co-op setting. Reason: V leaves the population undefined, and consent and age determine which review applies.
- **M against R:** `main` would need to say whether the program size in R is a confirmed fact that may be stated. Reason: `main` says no partner information is implied; a program size is partner information.
- **LOI:** must state one population. If it names a number of students, R's planning sizes should be checked against it.

### Duration

| | Says |
|---|---|
| V | Eight weeks from the offer. |
| M | Eight weeks. |
| R | The application-level layer runs within one recruitment cycle. Student-level arms are measured over the cycle and the next one, because portfolio work may not reach employers in the same cycle. |

- **M against R:** either `main` would need to add a second-cycle follow-up, or R would need to drop it. Reason: a two-cycle measurement cannot be reported in an eight-week study.
- **V:** is being rewritten toward R, so after the rewrite V and `main` will differ here.
- **LOI:** a funder will read duration as a commitment. If the LOI says eight weeks, the second-cycle follow-up in R is outside it.

### Sample size

| | Says |
|---|---|
| V | None. Says size must not come from expert opinion. |
| M | None. |
| R | Planning assumptions: about 500 study applications (five each from about 100 students) for the application-level layer; about 300 students for a real test of student-level arms, with 100 treated as a pilot. |

- **V against R:** V would need to add these, labeled as planning assumptions. Reason: R supplies the only numbers there are, and they rest on an assumed invitation rate that has not been confirmed with any partner.
- **M against R:** `main` would need a size section, or would need to say size is not yet set.
- **LOI:** if the LOI states a sample size, it should be checked against R's arithmetic. R lists four student-level activities and budgets about two arms at 100 students. Four arms and a comparison group at 150 each would need about 750.

### Outcomes

| | Says |
|---|---|
| V | Y2: completed an interview within eight weeks, per student. Y1 (invited, per application) reported separately. Never compare completion among invited students only. |
| M | Primary: at least one completed co-op interview per student in eight weeks. Also invitations per student, "not only per application: fewer applications could inflate the latter even if fewer students advance." |
| R | Application-level: the employer's interview-selection status on the partner's platform, per posting. Student-level: invitations through any channel, with a referral flag, over two cycles. Completed interviews are not the outcome. |

- **M against R:** this is the sharpest disagreement. Either `main` would need to change its primary outcome from completed interviews to invitations, or R would need to add completed interviews as an outcome. Reason: the original brief and `main` both name completion in eight weeks as the outcome and both insist invitation and completion stay separate. R measures only invitation.
- **M's own caution applies to R:** `main` warns against per-application invitation rates because they can rise while fewer students advance. R's application-level layer is per application by design. Within the slice the count of applications is fixed, which answers the caution for the slice, but not for the student's whole search.
- **LOI:** if the LOI promises "share completing an interview in eight weeks," R as written does not deliver it.

### What participants are offered

| | Says |
|---|---|
| V | Treatment: structured AI-assisted job-search help. Comparison: usual co-op services. |
| M | Both groups: usual services and the same routine AI access and amount of support. Treatment: the 3-3-2 time-allocation plan. Comparison: application-focused planning. No quotas or restrictions. |
| R | Everyone: the job-search tool and usual services. Application-level: a coin flip per posting between a treated version of the application and the student's own unchanged materials. Student-level: random assignment to support for one activity (portfolio sprint, structured networking, hackathon, applying early). |

- **V against M and R:** V's question (does offering AI help raise completed interviews) is not tested by either. V would need to drop that question, or `main` and R would need an arm without the AI support. Reason: an effect cannot be estimated for something every participant receives.
- **M against R:** M randomizes one package per student. R randomizes single components. `main` would need to say whether the package comparison is kept, replaced, or run alongside. Reason: `main` describes component tests as "later tests"; R makes them the main design.
- **A participant-facing difference in R:** under the coin flip, about half of a student's slice applications go out with their unchanged materials even though a version believed to be better exists. Neither V nor M asks this of anyone. `main` would need to state it, and the consent materials must.
- **LOI:** whatever it says participants receive should match the consent script word for word.

### The partner's role

| | Says |
|---|---|
| V | Partner not named. "Usual co-op services" as background. No data, staff time, or platform access assumed. |
| M | "Proposed co-op partner, with permission." Names the partner's platform (`data/README.md`). States that availability and rights need to be confirmed and that no access is implied. |
| R | The partner's platform supplies the outcome (interview-selection status). Possibly the attached document for each application and the time selections were made. Co-op advisors may recommend the study but do not assign arms or know which applications are treated. The co-op office supplies the real invitation rate and applications per student. |

- **V against R:** V would need to add everything in R's row, each marked unconfirmed. Reason: R depends on the partner for its outcome measure; V assumed nothing.
- **M against R:** `main`'s data inventory already lists the platform as a source to assess. It would need to add the specific fields R relies on and the advisor role. Reason: R cannot run without them.
- **Naming:** `main` names the partner's platform; this branch and the review's instructions for this branch do not. One of them would need to change if the repository is to be consistent.
- **LOI:** if the LOI describes the partner as having agreed to any of this, that is a commitment the repository says it does not have.

### Timeline

| | Says |
|---|---|
| V | An order of work only: review and approvals, pilot, interviews, vignette, then field study. No dates. |
| M | No dates. Phases in order: elicitation, vignettes, field design "if approved and feasible." |
| R | No dates. Implies at least two hiring cycles for the student-level layer. |

- **All three:** none has a calendar. If the LOI gives one, all three would need to be checked against it. Reason: R's two-cycle measurement and the interviews-before-vignette-before-field order both lengthen the study.

---

## Other points the LOI should be checked against

- **Is the tool evaluated?** R says plainly it is not. If the LOI describes the study as an evaluation of AI-assisted job-search help, the LOI and R disagree.
- **Invitation and completion.** The original brief requires them to be kept separate and names completion as the field outcome. R would need a completed-interview measure added to keep that promise.
- **The test of the offer, not of an arrow.** V's central caution was that a field result cannot confirm any one arrow. R is designed to test single arrows. That is a change of purpose as well as of design, and the LOI should say which the study is.
- **Review and approvals.** No description assumes any approval has been obtained.

## What would need to be supplied to finish this

1. The LOI text, or its placement on `main`.
2. A decision on which of V, M, and R the LOI is meant to match.

# Two competing causal diagrams

**Status:** draft v0.1.0, 2026-12-01. Not reviewed by the study leads. Every arrow below is an assumption or an open question. No arrow is supported by real evidence yet, because no interview has been run.

## Summary

Two diagrams tell different stories about why one co-op application gets an interview invitation and another does not.

- **Model A, "the reader decides."** Every eligible application is read. The reviewer's judgment turns on what the application says, so a truthful rewrite that matches the posting can change the decision.
- **Model B, "the queue decides."** Many eligible applications are never read. What matters is whether the application reaches a reader before the interview slots are gone. Among those read, the credentials the applicant already holds decide.

Both are drawn in their strong form on purpose, so that evidence can count against them. The truth may well be a mix, with a different step binding at different employers. The diagrams share most of their arrows. They differ on two: **does tailoring change the reviewer's judgment (D1)**, and **does timing decide whether the application is read at all (D2)**.

Both diagrams keep three kinds of things apart: signals an applicant can change, credentials they already hold, and constraints the employer controls. Both keep being **invited** (Y1, one application) apart from **completing an interview within eight weeks** (Y2, one student).

The proposed field study can rise or fall under either model. It tests the offer of help, not any one arrow. See [validation-plan.md](validation-plan.md).

## Things in the diagrams

Shapes carry the class, so the diagrams do not depend on color.

| Code | Thing | Class | Shape |
|---|---|---|---|
| **S1** | Posting choice: which roles the student applies to | Applicant can change | Rounded |
| **S2** | Number of applications sent | Applicant can change | Rounded |
| **S3** | Application timing: how soon after a posting opens | Applicant can change | Rounded |
| **S4** | Tailoring: truthful match of the résumé's wording to the posting's stated needs | Applicant can change | Rounded |
| **S5** | Clarity and format: readable by a person and by parsing software | Applicant can change | Rounded |
| **S6** | Referral or direct contact | Applicant can change (disputed: some experts may sort it as already held) | Rounded |
| **S7** | Scheduling response: replying, being available, showing up | Applicant can change | Rounded |
| **H1** | Program, degree level, and year | Credential already held | Rectangle |
| **H2** | Prior relevant experience | Credential already held | Rectangle |
| **H3** | Skills actually held | Credential already held | Rectangle |
| **H4** | Grades | Credential already held | Rectangle |
| **H5** | Work authorization status | Credential already held | Rectangle |
| **E1** | Eligibility rules: the posting's hard requirements | Employer controls | Hexagon |
| **E2** | Screening process: software filter, who reads, in what order, for how long | Employer controls | Hexagon |
| **E3** | Interview slots for the posting | Employer controls | Hexagon |
| **E4** | Internal pipeline: returning students and internal referrals who go first | Employer controls | Hexagon |
| **E5** | Scheduling and requisition status: interview timetable, whether the role stays open | Employer controls | Hexagon |
| **C1** | Applicant pool for the posting: how many, how strong | Context | Slanted |
| **M1** | Passes eligibility rules | Intermediate step | Pill |
| **M2** | Read by a person | Intermediate step | Pill |
| **M3** | Reviewer's judgment of fit | Intermediate step | Pill |
| **Y1** | Invited to interview (per application) | Outcome | Double-edged box |
| **Y2** | Completed an interview within eight weeks (per student) | Outcome | Double-edged box |
| **Z** | Offer of structured AI-assisted job-search help | Intervention | Pill |
| **U** | Use of the help | Intervention | Pill |
| **L** | Unmeasured applicant traits (for example, persistence) | Not observed | Not drawn; see D8 |

"Can change" means within the eight-week window. A skill can be learned, but not in eight weeks, so H3 is held. The résumé's description of that skill can be rewritten in an afternoon, so S4 is changeable. Tailoring means describing truthfully what the applicant has. Adding things the applicant does not have is fabrication, and it is outside both models.

Usual co-op services are available to everyone in the proposed study, so they are background to both diagrams and are not drawn.

## Model A: the reader decides

```mermaid
flowchart LR
  Z(["Z Offer of help"]) --> U(["U Use of help"])
  U --> S4("S4 Tailoring")
  U --> S5("S5 Clarity and format")
  HA["H1 H4 H5 Program, grades, work authorization"] --> M1(["M1 Passes eligibility rules"])
  E1{{"E1 Eligibility rules"}} --> M1
  S1("S1 Posting choice") --> M1
  M1 --> M2(["M2 Read by a person"])
  M2 --> M3(["M3 Reviewer judgment of fit"])
  S4 --> M3
  S5 --> M3
  HB["H2 H3 Experience and skills held"] --> M3
  M3 --> Y1[["Y1 Invited, per application"]]
  E3{{"E3 Interview slots"}} --> Y1
  C1[/"C1 Applicant pool"/] --> Y1
  Y1 --> Y2[["Y2 Completed an interview in eight weeks, per student"]]
  S2("S2 Number of applications") --> Y2
  S7("S7 Scheduling response") --> Y2
  E5{{"E5 Scheduling and requisition status"}} --> Y2
```

**In words.** Eligibility is settled by what the applicant holds and what the employer requires. Everyone who passes is read. The reviewer forms a judgment from experience and skills **and from how the application presents them**. Slots and the pool set how high the bar is. Help works by improving tailoring and clarity.

**What Model A leaves out on purpose.** Timing (S3) and referral (S6) have no arrow. Under Model A an application sent on the last day is read just like one sent on the first.

## Model B: the queue decides

```mermaid
flowchart LR
  Z(["Z Offer of help"]) --> U(["U Use of help"])
  U --> S1("S1 Posting choice")
  U --> S2("S2 Number of applications")
  U --> S3("S3 Application timing")
  HA["H1 H4 H5 Program, grades, work authorization"] --> M1(["M1 Passes eligibility rules"])
  E1{{"E1 Eligibility rules"}} --> M1
  S1 --> M1
  M1 --> M2(["M2 Read by a person"])
  S3 --> M2
  S6("S6 Referral or direct contact") --> M2
  E2{{"E2 Screening process"}} --> M2
  E3{{"E3 Interview slots"}} --> M2
  E4{{"E4 Internal pipeline"}} --> M2
  C1[/"C1 Applicant pool"/] --> M2
  M2 --> M3(["M3 Reviewer judgment of fit"])
  HB["H2 H3 Experience and skills held"] --> M3
  M3 --> Y1[["Y1 Invited, per application"]]
  E3 --> Y1
  Y1 --> Y2[["Y2 Completed an interview in eight weeks, per student"]]
  S2 --> Y2
  S7("S7 Scheduling response") --> Y2
  E5{{"E5 Scheduling and requisition status"}} --> Y2
```

**In words.** Eligibility works the same way. But passing does not mean being read. Whether a person ever opens the application depends on when it arrived, whether someone flagged it, how the employer screens, how many slots are left, and how many others are in line. Among those read, held experience and skills decide. Help works by changing where, how many, and how early the student applies.

**What Model B leaves out on purpose.** Tailoring (S4) and clarity (S5) have no arrow into the reviewer's judgment. Under Model B a truthful rewrite of the same facts does not change the decision.

## Where the two diagrams agree and differ

| Arrow | Model A | Model B |
|---|---|---|
| Held credentials and employer rules settle eligibility | Yes | Yes |
| Posting choice affects eligibility | Yes | Yes |
| Failing eligibility ends the application | Yes | Yes |
| Held experience and skills shape the reviewer's judgment | Yes | Yes |
| Slots limit invitations | Yes | Yes |
| An invitation is needed for an interview, but does not guarantee one | Yes | Yes |
| More applications mean more chances at an invitation | Yes | Yes |
| **Tailoring changes the reviewer's judgment (D1)** | **Yes** | **No** |
| **Timing decides whether the application is read (D2)** | **No** | **Yes** |
| Every eligible application is read | Yes (assumed) | No |
| Help mainly changes | What the application says | Where, how many, how early |

## Explicit assumptions

Both diagrams rest on these. Each is a place the model could be wrong.

| # | Assumption | If it is false |
|---|---|---|
| 1 | Eligibility is checked before anything is judged. | A strong application could override a rule, and the gate becomes one more input to judgment. |
| 2 | Tailoring changes how facts are presented, not the facts. | S4 is partly fabrication, and the model describes something the study should not encourage. |
| 3 | The three classes are separable within eight weeks. | Some "held" things can be changed fast (a short certificate), or some "changeable" things cannot (a referral depends on who you know). |
| 4 | Y1 is decided per application; Y2 is counted per student. | The link between them (S2, and how invitations convert) is misdrawn. |
| 5 | An invitation comes before an interview, and things can go wrong in between. | Y1 and Y2 collapse into one outcome and E5 and S7 are unnecessary. |
| 6 | The diagram has no loops inside one application. | See D7 and D12: students adapt after silence, and signals lose meaning when everyone sends them. |
| 7 | One student's invitation does not affect another's. | See D11: with fixed slots, it can. |
| 8 | Experts can report the order of steps they take part in. | Even the shared arrows are shaky. |
| 9 | The same diagram applies across employers. | The arrows differ by screening process (E2), and "which model is right" has a different answer at each employer. |
| 10 | Model A assumes all eligible applications are read. Model B assumes tailoring does nothing once credentials are fixed. | Each strong form is wrong and a mixed model is needed. This is the expected result, not a surprise. |

## Disputed and unknown arrows

"Disputed" means the two models disagree. "Unknown" means neither model takes a position, or the direction or sign is open. Full entries, with what would settle each, are in [evidence-register.md](evidence-register.md).

| Code | Arrow | Status | Why it matters |
|---|---|---|---|
| **D1** | S4 Tailoring → M3 Reviewer's judgment | Disputed | Decides whether help with wording can change any decision |
| **D2** | S3 Timing → M2 Read by a person | Disputed | Decides whether speed matters more than content |
| **D3** | S5 Format → M1 or M2, through parsing software | Unknown | A format problem could remove an eligible application before any person sees it |
| **D4** | U Use of help → M3, through text that reads as machine-written | Unknown, sign unknown | Help could lower a reviewer's judgment as well as raise it |
| **D5** | M3 → Y1: a fixed bar, or a rank within the slots? | Unknown form | If rank, one applicant's gain is another's loss (see D11) |
| **D6** | S6 Referral → M3 directly, not only through being read | Disputed | Whether a referral changes the judgment or only the attention |
| **D7** | Y1 results → the student's later S1, S2, S4 | Unknown; a loop | Within eight weeks, silence may change what students do next |
| **D8** | L Unmeasured traits → S1 to S7, U, and Y2 | Unknown; not observable | Students who use help differ from those who do not, so comparing users with non-users says nothing about the help |
| **D9** | Cues unrelated to qualifications → M3 | Unknown | Cannot be established by interviews; never treated as something applicants should change |
| **D10** | U Use of help → S7 or other steps between invitation and interview | Unknown | Depends on what the help contains |
| **D11** | One student's Y1 → another student's Y1, through E3 | Unknown | If students compete for the same slots, gains for some may be losses for others |
| **D12** | Widespread use of help → S4 stops telling reviewers anything | Unknown; a loop across the cohort | A signal everyone sends may stop working |
| **D13** | U → which signals? Content (S4, S5) or search behavior (S1, S2, S3) | Disputed | The two models assume the help changes different things |

---

## Fictional worked example

> **Everything in this section is invented.** "Applicant R," the four employers, and the two experts do not exist. No real student, employer, posting, or expert is described. The example shows how the diagrams are used. It is not evidence.

### The story

Applicant R is a fictional master's student looking for a data-related co-op. In eight weeks R sends four applications.

| # | Fictional employer | What R did | What happened |
|---|---|---|---|
| 1 | Harbor Lantern Analytics | Applied late in the posting's life with a general résumé. The résumé did not name the query language the posting led with, though R had used it. | No reply. **Not invited.** |
| 2 | Tidewater Grid | Applied the day the posting opened, with the résumé reworded to match the posting. Same facts. | **Invited. Interview completed** in week five. |
| 3 | Quillfeather Labs | Applied early with a reworded résumé. | **Invited** in week seven. The employer's interview days fell in week ten. **No interview within eight weeks.** |
| 4 | Marrowstone Systems | Applied early with a reworded résumé. The posting required a work authorization R does not hold. | **Not eligible.** |

For the study's outcome, R counts once: R **completed an interview within eight weeks** (Y2 = yes), because of application 2.

### How each model reads it

| Application | Model A says | Model B says |
|---|---|---|
| 1. Not invited | It was read. The reviewer saw no mention of the lead tool and judged the fit weak. | It was never read. The slots were filled before anyone reached it. |
| 2. Invited | The rewording raised the reviewer's judgment. | It arrived early and was read while slots were open. R's held experience was enough. |
| 3. Invited, no interview | Same in both: the invitation happened; the employer's timetable (E5) put the interview outside the window. | Same. |
| 4. Not eligible | Same in both: a held status (H5) met an employer rule (E1). Nothing R could change would matter. | Same. |

### The five interview questions, answered by each model

For application 1:

| Question | Model A | Model B |
|---|---|---|
| Why not invited? | The résumé did not show the tool. | Too late in the queue. |
| What happened first? | Eligibility check, then a person read it, then a judgment. | Eligibility check, then it waited, then the slots closed. |
| What single change might have reversed it? | Naming the tool R had already used. | Applying the day it opened. |
| What would not have mattered? | Applying earlier. | Rewording the résumé. |
| When would the rule fail? | When the reviewer already knows the applicant. | When the employer reads every application before deciding. |

**Each model names as decisive exactly what the other says would not have mattered.** That is why the guide asks about timing and about rewording in every interview.

### Why R's story cannot settle it

Between applications 1 and 2, R changed two things at once: timing and tailoring. Both models explain the pair equally well. This is the general problem: the same observed results fit more than one diagram (*Living Models*, Chapter 7).

What would separate them is an application that changes one and not the other: early with a general résumé, or late with a reworded one. A controlled vignette can vary rewording with the facts held fixed. It cannot recreate a queue. That limit is taken up in [validation-plan.md](validation-plan.md).

### What applications 3 and 4 show

- **Application 3** is an invitation that the study's outcome counts as "no interview." Something that raises invitations may not raise completed interviews within eight weeks if the employer's timetable is the limit. This is why Y1 and Y2 are separate.
- **Application 4** shows the three classes. The posting's rule is the employer's (E1). R's status is held (H5). The only thing R controls is whether to apply to that posting at all (S1). No rewrite and no timing would matter, and both models agree.

### From fictional interviews to register rows

Two fictional experts are "interviewed" about cases like application 1. Their coded rows are in [evidence-register.csv](evidence-register.csv), all marked `fictional = TRUE`.

- **Fictional Expert F1, a reviewer,** says the applicant would probably have been invited had the résumé named the tool (row `E-F003`), and that the arrival day would not have changed the judgment of an application once opened (`E-F004`).
- **Fictional Expert F2, an advisor,** says the slots were probably filled before the application arrived (`E-F006`), and that rewording would not have helped a late application (`E-F007`).

At this point the two experts look like a straight disagreement: F1 for Model A, F2 for Model B.

Then F1 reviews the model card and marks one sentence **too broad** (`E-F009`): the claim holds for the applications F1 opened, and that week some eligible applications were never opened because the slots filled first (`E-F010`).

After the review:

| Arrow | What the fictional rows now say |
|---|---|
| D1 Tailoring → judgment | F1 reports it among applications that were read. This conflicts with Model B's strong form. F2's contrary view is inferred, not seen. |
| D2 Timing → being read | F1 now reports unread applications. This conflicts with Model A's assumption that all eligible applications are read, and fits Model B. |

So each strong model loses an arrow, and the picture that fits the fictional evidence is a mix: timing decides who is read, and tailoring matters among those who are. The two experts were not really disagreeing. They were describing different sets of applications.

That is an illustration of how the method is meant to work. It is not a finding. Real interviews may point somewhere else entirely.

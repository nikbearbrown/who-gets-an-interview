# Two competing causal diagrams

**Status:** draft v0.3.1, 2026-12-01. Not reviewed by the study leads. Every arrow below is an assumption or an open question. No arrow is supported by real evidence yet, because no interview has been run.

## Summary

Two diagrams tell different stories about why one co-op application gets an interview invitation and another does not.

- **Model A, "the reader decides."** Every eligible application is read. The reviewer's judgment turns on what the application says, so a truthful rewrite that matches the posting can change the decision.
- **Model B, "the queue decides."** Many eligible applications are never read. What matters is whether the application reaches a reader before the interview slots are gone. Among those read, the credentials the applicant already holds decide.

Both are drawn in their strong form on purpose, so that evidence can count against them. The truth may well be a mix, with a different step binding at different employers. The diagrams share most of their arrows. They differ on two: **does tailoring change the reviewer's judgment (edge F20)**, and **does timing decide whether the application is read at all (edge F25)**.

Both diagrams keep three kinds of things apart: signals an applicant can change, credentials they already hold, and constraints the employer controls. Both keep being **invited** (`invite`, one application) apart from **completing an interview within eight weeks** (`interview_completed`, one student).

Node names and edge codes follow the scheme on `main` (`examples/fictional-edge-register.tsv`): snake_case node names and edge codes F01, F02, and so on. The earlier letter codes are mapped in [code-crosswalk.md](code-crosswalk.md). The node table and both diagrams are generated from [nodes.tsv](nodes.tsv) and [edge-register.tsv](edge-register.tsv) by `tools/render.py`.

The field study follows the Letter of Inquiry: four groups, three offers. Each offer works through several arrows, so the study tests offers, not single arrows, and its results are consistent with either model. See [validation-plan.md](validation-plan.md), section 3.

## Things in the diagrams

Shapes carry the class, so the diagrams do not depend on color.

<!-- BEGIN:nodes -->
| Node | Thing | Class | Shape |
|---|---|---|---|
| `posting_choice` | Which roles the student applies to | Applicant can change | Rounded |
| `application_count` | How many applications the student sends | Applicant can change | Rounded |
| `application_timing` | How soon after a posting opens the student applies | Applicant can change | Rounded |
| `tailoring` | Truthful match of the résumé's wording to the posting's stated needs | Applicant can change | Rounded |
| `clarity_and_format` | Readable by a person and by parsing software | Applicant can change | Rounded |
| `referral_or_contact` | Someone flags the applicant to the employer (class disputed: some experts may sort it as already held or as the employer's) | Applicant can change | Rounded |
| `scheduling_response` | Replying, being available, showing up | Applicant can change | Rounded |
| `program_level_year` | Program, degree level, and year | Credential already held | Rectangle |
| `prior_relevant_experience` | Work, co-op or project experience already done | Credential already held | Rectangle |
| `skills_held` | Skills the applicant actually has | Credential already held | Rectangle |
| `grades` | Grades on record | Credential already held | Rectangle |
| `work_authorization` | Work authorization status | Credential already held | Rectangle |
| `eligibility_rules` | The posting's hard requirements | Employer controls | Hexagon |
| `screening_process` | Software filter, who reads, in what order, for how long; whether review is as applications arrive, in batches, or after a deadline | Employer controls | Hexagon |
| `interview_slots` | Number of interview slots for the posting | Employer controls | Hexagon |
| `internal_pipeline` | Returning students and internal referrals who go first | Employer controls | Hexagon |
| `scheduling_and_requisition` | Interview timetable; whether the role stays open | Employer controls | Hexagon |
| `applicant_pool` | How many others applied to the posting, and how strong | Context | Slanted |
| `passes_eligibility` | The application meets the hard requirements | Intermediate step | Pill |
| `read_by_person` | A person opens and reads the application | Intermediate step | Pill |
| `judged_fit` | The reviewer's judgment of the applicant's fit | Intermediate step | Pill |
| `invite` | Invited to interview, for one application (node name from main) | Outcome | Double-edged box |
| `interview_completed` | The student completed at least one interview within eight weeks | Outcome | Double-edged box |
| `help_offered` | Offer of structured AI-assisted job-search help | Intervention | Pill |
| `help_used` | The student uses the help | Intervention | Pill |
| `unmeasured_traits` | For example persistence; not observed and not drawn | Not observed | Not drawn |
| `non_qualification_cues` | Anything a reviewer may react to that is not a qualification; not drawn; never a lever | Not observed | Not drawn |
| `evidence_noticed` | The reviewer notices the evidence while reading (node name from main) | Intermediate step | Pill |
| `evidence_created` | Making new evidence of ability: role-relevant practice and a portfolio piece. Slow: takes weeks | Applicant can change | Rounded |
| `evidence_presentation` | Whether and how genuine evidence appears in one application. Differs from tailoring, which is wording matched to a posting | Applicant can change | Rounded |
| `networking_activity` | Conversations the applicant chooses and conducts that may lead to a referral or direct contact | Applicant can change | Rounded |
| `queue_position` | Time of arrival relative to when and how the employer reviews | Intermediate step | Pill |
<!-- END:nodes -->

"Can change" means within the eight-week window. A skill can be learned, but not in eight weeks, so `skills_held` is held. The résumé's description of that skill can be rewritten in an afternoon, so `tailoring` is changeable. Tailoring means describing truthfully what the applicant has. Adding things the applicant does not have is fabrication, and it is outside both models.

Usual co-op services are available to everyone in the proposed study, so they are background to both diagrams and are not drawn.

### Four additions in version 0.3.0

Four things were added to both models. Three correspond to the interventions in the Letter of Inquiry's four-group field study (see [validation-plan.md](validation-plan.md), section 3): evidence creation to group 2, presentation to group 3, and route to group 1. The fourth, queue position, corresponds to the arrival-order condition in the vignette. **Every arrow that touches them has the status `hypothetical`: it is unsupported by any evidence and was added from the study design alone.**

| Layer | Node | What it is | How the two models differ |
|---|---|---|---|
| Evidence creation | `evidence_created` | Making new evidence: role-relevant practice and a portfolio piece | Same in both: over a cycle or more, it becomes something held (F41, F42) |
| Presentation | `evidence_presentation`, `evidence_noticed` | Whether and how genuine evidence appears in one application, and whether the reviewer notices it | Model A: presentation leads to noticing, and noticing to judgment (F45 to F47). Model B: presentation is drawn but leads nowhere |
| Route | `networking_activity` | Conversations that may produce a referral or direct contact | Same arrow into `referral_or_contact` in both (F48). Only Model B draws a referral getting an application read (F26) |
| Queue position | `queue_position` | Time of arrival relative to when and how the employer reviews | Both draw timing and the screening process setting the position (F49, F50). Only Model B draws position deciding whether the application is read (F51) |

Evidence creation is something an applicant can change, but slowly. It does not change one application. It changes what the applicant holds by the next cycle. That is why it sits upstream of the held credentials and not beside tailoring.

`evidence_noticed` is the node name used on `main` (edges F01 and F02). `main`'s `evidence_line_placement` is one specific form of `evidence_presentation`.

**The intervention nodes are out of date.** `help_offered` and `help_used` were drawn for a field study that compared an offer of AI-assisted help with usual services. In the letter's design every group has the same AI assistance, and what is assigned is one of three kinds of support. The nodes are kept for now; replacing them with one offer node per group is a change for the next version.

## Model A: the reader decides

<!-- BEGIN:model-a -->
```mermaid
flowchart LR
  program_level_year["Program, level and year"] --> passes_eligibility(["Passes eligibility rules"])
  grades["Grades"] --> passes_eligibility
  work_authorization["Work authorization"] --> passes_eligibility
  eligibility_rules{{"Eligibility rules"}} --> passes_eligibility
  posting_choice("Posting choice") --> passes_eligibility
  passes_eligibility --> read_by_person(["Read by a person"])
  read_by_person --> judged_fit(["Reviewer judgment of fit"])
  prior_relevant_experience["Prior relevant experience"] --> judged_fit
  skills_held["Skills held"] --> judged_fit
  judged_fit --> invite[["Invited, per application"]]
  interview_slots{{"Interview slots"}} --> invite
  invite --> interview_completed[["Completed an interview in eight weeks, per student"]]
  application_count("Number of applications") --> interview_completed
  scheduling_response("Scheduling response") --> interview_completed
  scheduling_and_requisition{{"Scheduling and requisition status"}} --> interview_completed
  help_offered(["Offer of help"]) --> help_used(["Use of help"])
  tailoring("Tailoring") --> judged_fit
  clarity_and_format("Clarity and format") --> judged_fit
  help_used --> tailoring
  help_used --> clarity_and_format
  applicant_pool[/"Applicant pool"/] --> invite
  evidence_created("Evidence creation") --> prior_relevant_experience
  evidence_created --> skills_held
  prior_relevant_experience --> evidence_presentation("Evidence presentation")
  help_used --> evidence_presentation
  evidence_presentation --> evidence_noticed(["Evidence noticed"])
  read_by_person --> evidence_noticed
  evidence_noticed --> judged_fit
  networking_activity("Networking") --> referral_or_contact("Referral or direct contact")
  application_timing("Application timing") --> queue_position(["Queue position"])
  screening_process{{"Screening process"}} --> queue_position
```
<!-- END:model-a -->

**In words.** Eligibility is settled by what the applicant holds and what the employer requires. Everyone who passes is read. The reviewer forms a judgment from experience and skills **and from how the application presents them**. Slots and the pool set how high the bar is. Help works by improving tailoring and clarity.

**What Model A leaves out on purpose.** Timing (`application_timing`), queue position (`queue_position`) and referral (`referral_or_contact`) have no arrow into being read. They appear in the diagram and lead nowhere. Under Model A an application sent on the last day is read just like one sent on the first.

## Model B: the queue decides

<!-- BEGIN:model-b -->
```mermaid
flowchart LR
  program_level_year["Program, level and year"] --> passes_eligibility(["Passes eligibility rules"])
  grades["Grades"] --> passes_eligibility
  work_authorization["Work authorization"] --> passes_eligibility
  eligibility_rules{{"Eligibility rules"}} --> passes_eligibility
  posting_choice("Posting choice") --> passes_eligibility
  passes_eligibility --> read_by_person(["Read by a person"])
  read_by_person --> judged_fit(["Reviewer judgment of fit"])
  prior_relevant_experience["Prior relevant experience"] --> judged_fit
  skills_held["Skills held"] --> judged_fit
  judged_fit --> invite[["Invited, per application"]]
  interview_slots{{"Interview slots"}} --> invite
  invite --> interview_completed[["Completed an interview in eight weeks, per student"]]
  application_count("Number of applications") --> interview_completed
  scheduling_response("Scheduling response") --> interview_completed
  scheduling_and_requisition{{"Scheduling and requisition status"}} --> interview_completed
  help_offered(["Offer of help"]) --> help_used(["Use of help"])
  application_timing("Application timing") --> read_by_person
  referral_or_contact("Referral or direct contact") --> read_by_person
  screening_process{{"Screening process"}} --> read_by_person
  interview_slots --> read_by_person
  internal_pipeline{{"Internal pipeline"}} --> read_by_person
  applicant_pool[/"Applicant pool"/] --> read_by_person
  help_used --> posting_choice
  help_used --> application_count
  help_used --> application_timing
  evidence_created("Evidence creation") --> prior_relevant_experience
  evidence_created --> skills_held
  prior_relevant_experience --> evidence_presentation("Evidence presentation")
  help_used --> evidence_presentation
  networking_activity("Networking") --> referral_or_contact
  application_timing --> queue_position(["Queue position"])
  screening_process --> queue_position
  queue_position --> read_by_person
```
<!-- END:model-b -->

**In words.** Eligibility works the same way. But passing does not mean being read. Whether a person ever opens the application depends on when it arrived, whether someone flagged it, how the employer screens, how many slots are left, and how many others are in line. Among those read, held experience and skills decide. Help works by changing where, how many, and how early the student applies.

**What Model B leaves out on purpose.** Tailoring (`tailoring`), clarity (`clarity_and_format`) and evidence presentation (`evidence_presentation`) have no arrow into the reviewer's judgment. Presentation appears in the diagram and leads nowhere. Under Model B a truthful rewrite of the same facts does not change the decision.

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
| **Tailoring changes the reviewer's judgment (F20)** | **Yes** | **No** |
| **Timing decides whether the application is read (F25)** | **No** | **Yes** |
| Presenting genuine evidence gets it noticed, and noticing changes judgment (F45, F47) | Yes | No |
| Queue position decides whether the application is read (F51) | No | Yes |
| Every eligible application is read | Yes (assumed) | No |
| Help mainly changes | What the application says | Where, how many, how early |

## Explicit assumptions

Both diagrams rest on these. Each is a place the model could be wrong.

| # | Assumption | If it is false |
|---|---|---|
| 1 | Eligibility is checked before anything is judged. | A strong application could override a rule, and the gate becomes one more input to judgment. |
| 2 | Tailoring changes how facts are presented, not the facts. | `tailoring` is partly fabrication, and the model describes something the study should not encourage. |
| 3 | The three classes are separable within eight weeks. | Some "held" things can be changed fast (a short certificate), or some "changeable" things cannot (a referral depends on who you know). |
| 4 | `invite` is decided per application; `interview_completed` is counted per student. | The link between them (`application_count`, and how invitations convert) is misdrawn. |
| 5 | An invitation comes before an interview, and things can go wrong in between. | `invite` and `interview_completed` collapse into one outcome, and the scheduling nodes are unnecessary. |
| 6 | The diagram has no loops inside one application. | See open questions OQ2 and OQ4: students adapt after silence, and signals lose meaning when everyone sends them. |
| 7 | One student's invitation does not affect another's. | See open question OQ3: with fixed slots, it can. |
| 8 | Experts can report the order of steps they take part in. | Even the shared arrows are shaky. |
| 9 | The same diagram applies across employers. | The arrows differ by screening process (`screening_process`), and "which model is right" has a different answer at each employer. |
| 10 | Model A assumes all eligible applications are read. Model B assumes tailoring does nothing once credentials are fixed. | Each strong form is wrong and a mixed model is needed. This is the expected result, not a surprise. |

## Disputed and unknown arrows

"Disputed" means the two models disagree. "Unknown" means neither model takes a position, or the direction or sign is open. Every edge, with its conditions and what would settle it, is in [evidence-register.md](evidence-register.md).

| Edge | Arrow | Status | Why it matters |
|---|---|---|---|
| **F20** | `tailoring` → `judged_fit` | Disputed | Decides whether help with wording can change any decision |
| **F25** | `application_timing` → `read_by_person` | Disputed | Decides whether speed matters more than content |
| F21 | `clarity_and_format` → `judged_fit` | Disputed | Same question as F20, for layout |
| F26 | `referral_or_contact` → `read_by_person` | Disputed | Whether a referral gets an application read |
| F28 | `interview_slots` → `read_by_person` | Disputed | Whether reading stops once slots are filled |
| F36 | `referral_or_contact` → `judged_fit` | Disputed | Whether a referral changes the judgment or only the attention |
| F22, F23, F31, F32, F33 | `help_used` → content signals, or → search behavior | Disputed | The two models assume the help changes different things |
| F34 | `clarity_and_format` → `passes_eligibility`, through parsing software | Unknown | A format problem could remove an eligible application before any person sees it |
| F35 | `help_used` → `judged_fit`, through text that reads as machine-written | Unknown, sign unknown | Help could lower a reviewer's judgment as well as raise it |
| F37, F38 | `unmeasured_traits` → `help_used`, `interview_completed`, and every changeable signal | Unknown; not observable | Students who use help differ from those who do not, so comparing users with non-users says nothing about the help |
| F39 | `non_qualification_cues` → `judged_fit` | Unknown | Cannot be established by interviews; never treated as something applicants should change |
| F40 | `help_used` → `scheduling_response` | Unknown | Depends on what the help contains |

### Open questions that are not single arrows

The scheme on `main` has one "from" and one "to" per edge. Four open questions do not fit that shape. They are kept here with their own codes and are not forced into edges.

| Code | Question | Why it matters |
|---|---|---|
| **OQ1** | Is `judged_fit` → `invite` (F13) a fixed bar, or a rank within the available slots? | If rank, one applicant's gain is another's loss |
| **OQ2** | Loop: do invitation results change the student's later posting choice, number of applications, and tailoring within the eight weeks? | Silence may change what students do next |
| **OQ3** | Does one student's invitation reduce another's, through `interview_slots`? | If students compete for the same slots, gains for some may be losses for others |
| **OQ4** | Loop across the cohort: when help is widespread, does `tailoring` stop telling reviewers anything? | A signal everyone sends may stop working |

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

For the study's outcome, R counts once: R **completed an interview within eight weeks** (`interview_completed` = yes), because of application 2.

### How each model reads it

| Application | Model A says | Model B says |
|---|---|---|
| 1. Not invited | It was read. The reviewer saw no mention of the lead tool and judged the fit weak. | It was never read. The slots were filled before anyone reached it. |
| 2. Invited | The rewording raised the reviewer's judgment. | It arrived early and was read while slots were open. R's held experience was enough. |
| 3. Invited, no interview | Same in both: the invitation happened; the employer's timetable (`scheduling_and_requisition`) put the interview outside the window. | Same. |
| 4. Not eligible | Same in both: a held status (`work_authorization`) met an employer rule (`eligibility_rules`). Nothing R could change would matter. | Same. |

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

What would separate them is an application that changes one and not the other: early with a general résumé, or late with a reworded one. A controlled vignette can vary rewording with the facts held fixed, and in its queue condition it can vary arrival position independently of content. It cannot say how often real queues close early. A later application-level experiment, if it runs, would vary presentation with timing held equal. See [validation-plan.md](validation-plan.md).

### What applications 3 and 4 show

- **Application 3** is an invitation that the study's outcome counts as "no interview." Something that raises invitations may not raise completed interviews within eight weeks if the employer's timetable is the limit. This is why `invite` and `interview_completed` are separate.
- **Application 4** shows the three classes. The posting's rule is the employer's (`eligibility_rules`). R's status is held (`work_authorization`). The only thing R controls is whether to apply to that posting at all (`posting_choice`). No rewrite and no timing would matter, and both models agree.

### From fictional interviews to register rows

Two fictional experts are "interviewed" about cases like application 1. Their coded rows are in [evidence-register.csv](evidence-register.csv), all marked `fictional = TRUE`.

- **Fictional Expert F1, a reviewer,** says the applicant would probably have been invited had the résumé named the tool (row `E-F003`), and that the arrival day would not have changed the judgment of an application once opened (`E-F004`).
- **Fictional Expert F2, an advisor,** says the slots were probably filled before the application arrived (`E-F006`), and that rewording would not have helped a late application (`E-F007`).

At this point the two experts look like a straight disagreement: F1 for Model A, F2 for Model B.

Then F1 reviews the model card and marks one sentence **too broad** (`E-F009`): the claim holds for the applications F1 opened, and that week some eligible applications were never opened because the slots filled first (`E-F010`).

After the review:

| Arrow | What the fictional rows now say |
|---|---|
| F20 Tailoring → judgment | F1 reports it among applications that were read. This conflicts with Model B's strong form. F2's contrary view is inferred, not seen. |
| F25 Timing → being read | F1 now reports unread applications. This conflicts with Model A's assumption that all eligible applications are read, and fits Model B. |

So each strong model loses an arrow, and the picture that fits the fictional evidence is a mix: timing decides who is read, and tailoring matters among those who are. The two experts were not really disagreeing. They were describing different sets of applications.

That is an illustration of how the method is meant to work. It is not a finding. Real interviews may point somewhere else entirely.

# Validation plan

**Status:** draft v0.3.1, 2026-12-01. Not reviewed by the study leads. Section 3 is aligned to the Letter of Inquiry on `main` (`letter/who-gets-an-interview-loi.md`, commit `d296ac2`). Remaining differences are in [loi-reconciliation.md](loi-reconciliation.md).

## Summary

Three kinds of evidence can bear on the causal model. Each can carry a different weight, and none can do another's job.

| Evidence | What it can establish | What it cannot |
|---|---|---|
| **Expert interviews** | What experts believe the steps are, in what order, where the gates are, and where experts with different vantage points disagree | That any arrow is real; how large anything is; anything about applications the expert never saw |
| **Controlled vignette** | Whether changing one thing on a fictional application, with everything else fixed, changes reviewers' stated judgment; and, in a queue condition, whether arrival position changes who is opened and invited inside the vignette | How often real employer queues close early; anything that depends on real stakes; anything about completing an interview |
| **Field outcomes** | Whether offering each of three interventions (relationships; skill and evidence; targeted applications) raises the share of students who complete an interview within eight weeks, against a comparison group | Whether AI assistance works (every group has it); which single arrow carried an effect; how often real queues close early |

The field study follows the Letter of Inquiry: students are assigned at random to one of four groups, and the primary outcome is at least one completed employer interview within eight weeks (section 3). **Each group tests an offer, not a single arrow,** because each offer works through several arrows at once. Every group has the same AI assistance, so the study does not evaluate it. The question is what moves interviews once everyone has AI-polished materials. The letter also allows for a later application-level experiment that varies one thing per application; a design for it is in section 3.6.

Throughout, the three classes stay separate (what an applicant can change, what they already hold, what the employer controls), and being invited (`invite`) stays separate from completing an interview (`interview_completed`).

**Nothing in this plan turns expert opinion into an effect size, a probability for any person, or a screening rule.**

## The ladder of evidence, in this study

*Living Models* (Chapters 5 and 14) separates seeing, doing, and imagining. Applied here:

- Experts mostly report what they have **seen**, plus what they **imagine** would have happened ("if they had applied earlier…"). The imagined cases are what the interview is designed to collect. They are informed guesses about structure, not observations of it.
- A vignette is **doing**, in an artificial setting: the researcher changes one thing and watches the stated judgment.
- A field experiment is **doing**, in the real setting, but only for the thing that was randomly assigned. Here that is which of four groups a student is in, and so which support they are offered.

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

The first draft of this plan had one condition, in which every application had to be read. That removes the queue, which is the whole of Model B's claim, and so tilts the vignette toward Model A. The design now has two conditions.

### The two conditions

| | Forced-read condition | Queue condition |
|---|---|---|
| What the reviewer sees | Fictional applications one at a time; each must be rated | A batch of fictional applications arriving in an order, as in an inbox |
| Slots | None stated | A fixed number of interview slots, stated at the start |
| Time | No limit | A time limit, stated at the start |
| Stopping | Not possible | The reviewer **may stop reading once the slots are filled** |
| What is randomized | Content: one thing changed, facts held fixed | Content, as in the other condition, **and arrival position, independently of content** |
| What is recorded | The stated judgment for each application | Which applications were opened, in what order, where the reviewer stopped, and which were invited |

**Arrival position is randomized independently of content.** Any application is equally likely to appear early or late whatever it says, so position and content cannot be mistaken for each other. The same fictional applications are used in both conditions.

**The forced-read condition is kept as the comparison.** It shows what reviewers do with content when they must read it. The queue condition shows what happens to the same content when reading is optional and slots are limited. Reviewers are assigned to a condition at random, or see both in a random order; which is better is a pilot question.

### What each condition can test

| Arrow | Forced-read condition | Queue condition |
|---|---|---|
| **F20** `tailoring` → `judged_fit` | Yes: same fictional applicant and facts, general wording against wording matched to the posting | Yes, among applications the reviewer opened |
| F21 `clarity_and_format` → `judged_fit` | Yes: same content, clear against cluttered layout | Yes, among those opened |
| F45, F47 `evidence_presentation` → `evidence_noticed` → `judged_fit` | Yes: same facts, project evidence surfaced or not | Yes, among those opened |
| **F35** machine-sounding text → `judged_fit` | Yes; the direction could be negative | Yes, among those opened |
| F36 referral note → `judged_fit` | Yes: with and without a note that a team member suggested the applicant | Yes; also whether a note changes what gets opened (F26) |
| **F51** `queue_position` → `read_by_person` | **No.** Everything is read | **Yes, inside the vignette:** whether applications placed later are opened less often |
| F28 `interview_slots` → `read_by_person` | No | Yes, inside the vignette: whether reviewers stop once slots are filled |
| Position → invitation | No | Yes, inside the vignette: whether the same application is invited less often when it arrives later |
| Does content still matter when reading is optional? | No | Yes: whether a strong late application is ever reached |
| Expert "no difference" claims | Yes: vary the thing experts said would not matter | Yes |
| Gates against judgment | Yes: cross a held credential that fails a stated rule with strong or weak wording | Yes |
| Changeable against held | Yes: cross tailoring with held experience | Yes |

### What the queue condition tests, and what it does not

**It tests whether arrival position changes invitations inside the vignette.** If reviewers given limited slots and limited time stop before the end, and later applications are invited less often whatever they say, then the behavior Model B describes is something reviewers do when the situation allows it.

**It cannot estimate how often real employer queues close early.** The number of slots, the time limit, the size of the batch, and the permission to stop are all set by the researcher. A reviewer who stops in the vignette shows that stopping happens under those settings. That says nothing about how many real postings have those settings, how many real applications go unread, or how much an applicant would gain from applying earlier. Those are questions about real employers, and only field records can bear on them (see the queue measurement in section 3.6).

### What neither condition can test

| Limit | Why it matters here |
|---|---|
| How often real queues close early | Set by the researcher in the vignette; see above |
| Real stakes | A reviewer rating fictional people has nothing to lose and may behave as they think they should. In the queue condition a reviewer may read on, or stop, because they are being watched |
| The real pool and internal pipeline (`applicant_pool`, `internal_pipeline`) | No real scarcity and no returning students |
| Parsing software (F34) | That needs a technical test, not a human rater |
| Completion (`interview_completed`) | No interview follows a vignette |
| The three interventions | A vignette varies a signal on a fictional application. It cannot stand in for weeks of outreach or portfolio work |
| Loops (OQ2, OQ4) and competition between real students (OQ3) | One sitting has no time and no real rivals |
| Evidence creation and networking | These take weeks and happen outside any application |

### Design notes

- All materials are fictional, built by the study team, and labeled as such to reviewers.
- The queue settings (slots, time limit, batch size) should be chosen to resemble what experts described in the interviews, and reported as settings, not as facts about employers.
- Vary the settings if resources allow (for example, few slots against many). A result that appears only under one setting should be reported with that setting.
- Record, in the queue condition, the review mode each reviewer says they use in their real work (`review_mode`). A reviewer who always reads everything after a deadline may treat the queue differently from one who reads as applications arrive.
- Decide the comparisons and the reading of each possible result **before** collecting anything, and write them down in the repository.
- Report results as direction and scope on the vignette's own scale: "reviewers rated the matched version higher, among applications with the relevant experience"; "in the queue condition, applications placed in the last third were opened less often." Do not convert a vignette result into a statement about real invitation rates, real queues, or what any applicant should expect.
- A vignette result moves an arrow to `vignette_tested`. It does not make it `field_tested`.
- Whether reviewers can be recruited, and under what review, is not settled and is not assumed here.

## 3. The field study

This section is aligned to the Letter of Inquiry on `main` (`letter/who-gets-an-interview-loi.md`, as of commit `d296ac2`). The letter is the authority. Where this plan adds something the letter does not say, it is marked **not in the letter**. Remaining differences are listed in [loi-reconciliation.md](loi-reconciliation.md).

This folder does not name the partner; the letter does. Its system is called "the partner's job platform" here. Nothing below has been agreed with any partner, and every dependence on one is marked **unconfirmed**.

### 3.1 The randomized study: four groups

**The question, from the letter.** Which individual intervention produces the largest increase in completed interviews?

**Who.** Consenting adult engineering students, recruited before their active co-op search begins. Participation does not affect ordinary advising or eligibility.

**Assignment.** Each student is assigned at random to one of four groups. Randomization is within cohort and within strata of baseline access to individualized coaching. Prior AI use, experience and intended roles are recorded at the start.

| Group | What is offered | Layer of the causal model |
|---|---|---|
| 1. Relationships | Structured outreach and informational conversations | Route: `networking_activity`, `referral_or_contact` |
| 2. Skill and evidence | Role-relevant practice and a portfolio artifact the candidate can explain and defend | Evidence creation: `evidence_created`, then `skills_held` and `prior_relevant_experience` |
| 3. Targeted applications | Identifying openings that fit, and tailoring truthful applications to their requirements | Presentation and choice: `posting_choice`, `tailoring`, `evidence_presentation` |
| 4. Comparison | General co-op search planning | |

**What every group has.** Usual advising, comparable contact with the study, and the same routine AI search and drafting assistance. **Because every group has the AI assistance, the study does not evaluate it.** The question is what moves interviews once everyone has AI-polished materials.

**No one is asked to avoid anything.** A student in any group may network, build a portfolio, or tailor applications. The groups differ in what is offered and supported, not in what is allowed.

**The pilot checks that each offer changes what it is meant to change.** If students offered structured outreach do not hold more conversations than the comparison group, a later difference in interviews cannot be read as an effect of outreach.

### 3.2 Outcomes

| Outcome | Unit | Role | Where it comes from |
|---|---|---|---|
| **At least one completed employer interview within eight weeks, across all channels** | Student | **Primary** | Follow-up that is identical in every group; a subset corroborated where feasible and consented |
| Invited to at least one interview | Student | Secondary, reported beside the primary outcome and never merged with it | Same |
| Applications, conversations, referrals, portfolio evidence, offers, placements | Student | Secondary | Same; these also serve as the pilot's check on each offer |
| A role-relevant task, scored without knowing the student's group | Student | Separates a gain in skill from a change in how skill is presented | Set by the study |

Rules for the outcomes:

- **Invitation and completed interview stay separate.** A student invited in the seventh week and interviewed in the tenth counts as not completed. Invitation is reported beside completion so that this can be seen.
- **The eight-week count starts at a point fixed in advance** and is the same in every group. The letter does not say when it starts. See section 3.7.
- **"No report" is recorded as unknown, never as "no interview."** Results are bounded for missing outcomes, as the letter states.
- **What counts as a completed interview must be written down before the study starts.** The letter does not define it. A recruiter's screening call and a one-way recorded interview need an explicit yes or no.
- **Most of the primary outcome is reported by the student.** Corroboration of a subset is in the letter. *Unconfirmed: whether any platform records that an interview took place.*

### 3.3 Analysis, as the letter states it

- **Each intervention against the comparison group, by assignment.** Differences in the share of students with a completed interview, from a linear probability model with indicators for assigned group and fixed effects for strata.
- **A ranking of the three interventions** by estimated gain, with simultaneous 95% intervals for the contrasts against the comparison group and between interventions, and a statement of which ranks the data cannot tell apart.
- **One planned subgroup question:** whether effects differ by baseline access to individualized coaching.
- **Follow-up reported by group,** and results bounded for missing outcomes.
- **The estimates are effects of offering each intervention,** not of every activity a student chooses to do.
- **Competition for shared vacancies limits claims about the total number of interviews created.**

**Not in the letter, and optional:** a secondary estimate of the effect of *doing* the activity, equal to the effect of assignment divided by the difference in take-up between the assigned group and the comparison group. It assumes assignment affects interviews only through the activity. If being offered support changes motivation directly, it is wrong.

### 3.4 What the four-group study can and cannot show about the causal model

**Each group tests an offer. No group tests a single arrow.** Each offer reaches a completed interview through several arrows at once, and the study cannot separate them.

| Group | Arrows it could work through | What cannot be told apart |
|---|---|---|
| 1. Relationships | F48 (networking → referral or contact), then F26 (a referral gets the application read) or F36 (a referral changes the reviewer's judgment) | Whether a referral changes who is read or how they are judged; whether conversations help through information and not through referral at all |
| 2. Skill and evidence | F41, F42 (new evidence becomes something held), then F11, F12 (held experience and skills → judgment), then F43, F45, F47 (it must also be presented and noticed) | Whether the gain is real skill or better evidence of existing skill. The blind-scored task is the letter's answer to this |
| 3. Targeted applications | F08 (posting choice → passing the rules), F20 (tailoring → judgment), F45, F47 (presentation) | Choosing better-fitting postings and tailoring are offered together, so the study cannot say which mattered |
| Any | F16 (number of applications), F17 (scheduling), and the time each activity takes away from applying | A group may complete fewer interviews in eight weeks because its activity takes time, not because the activity fails |

Neither model is confirmed or refuted by this study. Model A and Model B both allow any of the three offers to work. A referral that gets an application read fits Model B. Tailoring that changes judgment fits Model A. Each could also be true only for some employers.

### 3.5 Size

**The letter sets the size from the pilot:** interview rates, reach and follow-up. It gives no numbers.

> **Planning assumptions, not in the letter. Not evidence, not findings, and not from any expert or partner.** They do not appear in the register, the diagrams, or the coding template.

| Purpose | Assumption | Rough need |
|---|---|---|
| One intervention against the comparison group | 60% of comparison students complete an interview; the intervention adds 15 percentage points | About 150 per group. Four groups: about 600 students |
| Telling two interventions apart | The difference between two interventions is smaller than either one's gain over the comparison group | Considerably more than 150 per group. A ranking is the most demanding thing the study asks of its sample |

The arithmetic uses conventional settings (80% chance of detecting the assumed gain, 5% two-sided error rate) and ignores strata. **Replace it with pilot figures before any size is committed to.** If the sample can detect each intervention against the comparison but cannot order the three, the letter already says what to do: report the uncertainty and declare no winner.

### 3.6 A later application-level experiment

The letter says: "With approval and enough observations, a later application-level experiment could vary evidence presentation while holding qualifications fixed." This subsection is a design for that experiment. **It is conditional and is not part of the four-group study.** It would need its own approval and its own consent.

**The question.** When one thing about how an application presents genuine evidence is changed, and everything else about the applicant and the posting stays the same, does the employer's invitation decision change?

**The idea.** Each participant commits a fixed number of applications to the study and runs the rest of their search however they like. Inside that slice, a coin flip per posting decides which of two prepared versions of the application is submitted.

#### How it runs

1. **A fixed count, not a percentage.** Each participant commits the same number of applications to the slice. The ability to detect a difference comes from the number of study applications. A percentage of a short search would be too few, and it would let search length decide how much each participant contributes.
2. **The participant lists the slice postings before anything is assigned.** Which postings are in the slice is settled first, so that assignment cannot influence the choice.
3. **Both versions are prepared and frozen up front.** For every slice posting there are two documents: the treated version, and the participant's current materials, unchanged. Both exist and are locked before the coin is flipped.
4. **A coin flip per posting decides which version is submitted.** The study's system flips the coin, not the participant, an advisor, or anyone who knows the postings. Treatment and control both come from inside the slice.
5. **The rest of the participant's search is untouched** and is not part of the comparison.

#### Rules that keep the comparison clean

- **The slice is never compared with the rest of the participant's search.** That comparison is not randomized. Participants choose different postings for the slice than for the rest, apply to them on a different schedule, and put in different effort. Any difference between slice and non-slice applications reflects those choices as much as the treatment. The only protected comparison is treated slice applications against control slice applications.
- **Slice postings are restricted to the partner's job platform.** The employer's own interview-selection status on that platform is then the outcome, in place of the participant's report. *Unconfirmed: that the platform records this status for every posting and that it can be released with consent.*
- **Two postings at the same employer are never split across arms.** If a participant lists more than one posting at one employer, a single coin flip covers all of them. Otherwise one reviewer could see two different versions from the same person.
- **Participants may exclude any posting,** including the ones they care most about. Exclusions are recorded, by kind of posting, not by name. **Estimates apply only to the kinds of postings participants chose to include.** If participants hold back their most-wanted postings, the study says nothing about those.
- **One change per arm.** The first treatment is **surfacing genuine project evidence**: making work the participant has really done visible in the application. AI is only the means of producing the treated version. The participant reads it and signs off that every line is true. Nothing is added that the participant has not done. **Testing AI assistance itself is a separate arm,** with a different comparison, and is not this one.
- **Advisors may recommend the experiment. They do not assign versions and do not know which applications are treated.**
- **A posting with no visible update is recorded as pending or unknown, never as "not invited."** The observation window for each application is fixed in advance and is the same for both arms. This follows the rule in `data/README.md` on `main`.

#### What this experiment bears on in the causal model

The first treatment varies how genuine evidence is presented, holding the applicant, the posting, and (within a participant) the timing plan fixed. It bears on F20 (`tailoring` → `judged_fit`) and on the example edges F01 and F02 from `main` (evidence placement → evidence noticed → invite). It is a field test of one arrow, with real stakes. The four-group study cannot offer that, because each of its offers works through several arrows.

It does not bear on F25 (`application_timing` → `read_by_person`). Timing is not what the coin flip varies. If treated and control applications are submitted at the same point in each posting's life, timing is held equal across arms, which is what the comparison needs. A treated application that is never opened cannot benefit from its treatment, so **if Model B is right for many postings, this experiment will show a small difference even if presentation matters a great deal among applications that are read.** A small result is therefore not evidence against F20. The queue measurement below is what helps tell those two readings apart.

#### Recording what was actually submitted

The job-search tool logs which version went into each application. Recording works alongside the coin flip, not in place of it.

- **Two results are reported.**
  - **The effect of assignment:** invitation status for postings assigned the treated version against postings assigned the control version, whatever was actually submitted. This is the comparison the coin flip protects.
  - **The effect of use:** the effect of assignment divided by the difference in usage rates between treated and control postings (the share of treated-assigned postings where the treated version was actually used, minus the share of control-assigned postings where it was).
- **The assumption behind the second result:** assignment affects invitations only through which version is used. If being assigned the treated version changes anything else, such as the effort a participant puts into that posting, the second result is wrong. It also describes only the postings where assignment changed what was submitted.
- **Contaminated control applications stay in the control group.** If a participant uses the treated version on a control posting, that posting is still analysed as control. Dropping or moving it would bring the participant's choices back into the comparison.
- **The log alone would not be enough.** If the tool only watched, and participants chose where to use the treated version, comparing used with unused applications would be observational. Participants would use it where they expected it to matter, and a higher invitation rate there would reflect their choice of postings as much as the treatment.
- **What the log misses.** It sees only what passes through the tool. Text pasted into a word processor or another AI tool is not seen.
- **A stronger check, unconfirmed:** compare the document actually attached to each platform application with the two frozen versions. *Unconfirmed: that the platform can export attached documents, and that doing so is permitted.*

The log is also descriptive data in its own right (how much help participants use, when, on which postings), as long as it is not read as an effect.

#### Queue measurement (descriptive only)

The letter says real screening-queue effects require separate evidence. This measurement is one modest form of it. It can be made for slice applications, and also for the four-group study's applications wherever records are consented and stored. For each application, record:

- the time from the posting opening to the application being submitted;
- where the platform or the employer's system stores it, when the employer made its interview selections.

Report **the share of applications submitted after selections had already been made.**

This is evidence about **how often Model B's mechanism is possible**: an application that arrives after selections cannot have been considered. It is **not evidence of the mechanism's effect.** It does not show that applying earlier would have produced an invitation, because earlier applicants differ from later ones in other ways.

*Unconfirmed: whether any system stores the time at which interview selections were made.* If none does, this measurement cannot be made, and the plan should say so in its limitations.

#### Planning assumptions for size

> **These are planning assumptions. They are not evidence, not findings, and not estimates from any expert or partner.** They do not appear in the register, the diagrams, or the coding template.

| Assumed invitation rate without treatment | Assumed gain from treatment | Applications needed |
|---|---|---|
| 15% | 10 percentage points | About 250 per arm, about 500 in total |
| 15% | 5 percentage points | About 1,800 in total |

About 500 applications is, for example, five slice applications from each of 100 participants.

The arithmetic treats applications as independent, at the conventional settings (80% chance of detecting the assumed gain, 5% two-sided error rate). Applications from one participant are not independent, and one coin flip may cover several postings at one employer, so the real requirement will differ. **These figures must be replaced with the partner's real invitation rate and real number of applications per participant before any size is committed to.** *Unconfirmed: that the partner can supply either.*

#### Limits of this experiment

1. **The platform gives the invitation, not the interview.** Whether the interview took place within eight weeks comes from the tool log or diary and is partly self-reported. Both are reported for every assigned application and are never merged.
2. **It is a comparison between a participant's own applications.** It says whether the treated version does better than the same person's unchanged materials. It does not say how participants compare with non-participants.
3. **Competition for the same slots (OQ3).** A treated application may win a slot that another applicant, possibly another participant's control application, would have had. The result is an advantage for the treated version over the alternative. It is not the gain there would be if every applicant used it.
4. **Only included kinds of postings.** See the exclusion rule.
5. **Half of each participant's slice goes out with unchanged materials** although a version believed to be better exists. Whether it is better is the question being tested. Participants must understand and agree to this, and they can exclude any posting from the slice.
6. **Employers are not told.** Both versions are truthful applications from a real applicant, so no employer is deceived about the applicant. Whether employers need to be informed that applications are part of a study is a question for the ethics office.
7. **One posting's outcome can affect another.** An early invitation may change how a participant treats later postings. Freezing both versions and fixing the slice before assignment limits this. It does not remove it.

### 3.7 Open design points (not in the letter)

These are the analyst's points for the study leads. None is a decision.

1. **When the eight weeks start.** Building a portfolio piece or a relationship takes weeks. If the count starts when the support starts, groups 1 and 2 are measured while still building, and a real effect could look like none or like harm. Students are recruited before active search, which allows the support to begin first and the count to start when search opens. The protocol should say which.
2. **A longer look.** Offers and placements are secondary outcomes with no stated horizon. A follow-up to the end of the co-op cycle would show effects that arrive after week eight.
3. **Group 3 against the comparison group.** Both have the same AI drafting assistance and usual advising, which already include help with targeting and tailoring. The contrast may be small. The protocol should say exactly what "general co-op search planning" contains.
4. **Students in one cohort talk to each other.** Advice given to one group may reach another, which would shrink the measured differences. This is separate from competition for vacancies.
5. **Work authorization.** It is a held status that meets an employer rule (F06), and it may shape interview access more than any offer. It is not among the strata or planned subgroups in the letter.
6. **Ranking.** See section 3.5.

### 3.8 In earlier drafts of this plan and not in the letter

Kept here so the study leads can decide whether any belongs in the protocol.

| Earlier element | Status against the letter |
|---|---|
| A hackathon arm | Not in the letter. Group 2's portfolio artifact is the letter's evidence-creation offer |
| An arm supporting early application | Not in the letter. Timing is recorded, not assigned. The vignette's arrival-order condition is the letter's test of timing |
| Measuring a second recruitment cycle | Not in the letter, which measures eight weeks |
| A coin flip per posting inside every group | In the letter only as a later, conditional experiment (section 3.6) |
| The employer's interview-selection status on the platform as the main outcome | Not in the letter. The primary outcome is a completed interview across all channels |

### 3.9 Traps to keep out of the analysis

1. **Describing any result as showing that AI assistance works.** Every group has it.
2. **Comparing students who did an activity with students who did not.** Only the comparison by assigned group is protected.
3. **Comparing interview completion among invited students only.** Being invited comes after assignment and may be changed by it. Report invitation and completion each for every assigned student.
4. **Reading "no report" as "no interview."**
5. **Treating the eight-week window as neutral.** See section 3.7, point 1.
6. **Declaring a winner the intervals do not support.**
7. **Reading a group's result as proof of one arrow.** See section 3.4.
8. **Reading secondary outcomes as mechanisms.** If group 1 holds more conversations and completes more interviews, that pattern is suggestive and no more.
9. **Carrying the planning assumptions into any result, register entry, or diagram.**
10. **In the later experiment: comparing the slice with the rest of the search, or moving contaminated control applications.** See section 3.6.

## 4. Observations that would separate the two models

Stated in advance, in words. None of these is available now.

| Observation | Leans toward | Kind of evidence |
|---|---|---|
| Process owners describe eligible applications that were never opened | B (against A's assumption) | Interview, reported as belief with scope |
| Process owners describe every eligible application being read before any decision | A (against B's central arrow) | Interview |
| Reviewers and advisors disagree on timing, and the disagreement disappears once scope is stated | A mix: both arrows, different applications | Interview and review |
| Wording alone moves stated judgment in the forced-read condition | F20 exists among read applications; says nothing on F25 or F51 | Vignette |
| In the queue condition, later applications are opened and invited less often whatever they say | Reviewers behave as Model B describes when slots and time are limited. Says nothing on how often real queues are like that | Vignette, queue condition |
| In the queue condition, reviewers read to the end and position makes no difference | Against F51 under those settings | Vignette, queue condition |
| Content matters in the forced-read condition and stops mattering for late applications in the queue condition | A mix: F20 holds among those read, and F51 decides who is read | Vignette, both conditions |
| Wording alone does not move stated judgment, even with nothing to lose | Against F20, and so against A | Vignette |
| The answer differs by employer screening process | Neither model alone; the model needs `screening_process` as a condition | Interview, then field |
| An offered group completes more interviews than the comparison group | Neither model. Both allow any of the three offers to work | Field, four-group study |
| Group 1 gains, and the extra interviews are mostly flagged as referrals | The route matters; fits F26 or F36, and cannot tell them apart | Field, four-group study, secondary outcomes; suggestive only |
| Group 2 gains, and the blind-scored task improves too | The gain may be real skill, not only better evidence of it | Field, four-group study |
| Group 2 gains, and the blind-scored task does not improve | The gain may be in evidence and presentation (F43, F45, F47) | Field, four-group study; suggestive only |
| A group does worse than the comparison at eight weeks | Possibly the time the activity takes, not a failure of the activity | Field; see section 3.7, point 1 |
| Invitations rise but completed interviews within eight weeks do not | Neither, but points at the invitation-to-interview steps and at the window | Field |
| A large share of applications were submitted after selections had been made | Model B's mechanism is often possible. Not evidence of its effect | Field, descriptive; depends on stored timestamps |
| In the later experiment, treated slice applications are invited more often than control ones | F20 holds with real stakes, for the kinds of postings included. Says nothing on F25 | Later application-level experiment |
| In the later experiment, little or no difference | Either F20 is weak, or many applications were never read. The queue measurement helps tell which | Later application-level experiment |

## 5. Order of work

1. Settle human-subjects review and source approval. Nothing below starts before this.
2. Pilot the guide with people playing experts from fictional scripts.
3. Run interviews; code; expert review; disputed-arrow round. Register moves to 0.2.0 or later.
4. Write down, before any vignette data exist, what will be varied in each condition, the queue settings, and how each result will be read.
5. Run the vignette if feasible. Update the register.
6. Run the pilot. Check that each offer changes its intended activity. Replace the planning assumptions with pilot figures.
7. Finalize and register the analysis plan before assignment.
8. Run the four-group study across approved cohorts, keeping `invite` and `interview_completed` separate.
9. Record what it showed, and list which arrows remain untested.
10. Only then, and only with separate approval, consider the later application-level experiment.

## Open items for the study leads

- Settle the open design points in section 3.7, starting with when the eight weeks begin and what counts as a completed interview.
- Decide whether anything in section 3.8 belongs in the protocol.
- `main`'s README and methods files still describe a two-group comparison that differs from the letter. See [loi-reconciliation.md](loi-reconciliation.md).
- Confirm with the partner, when that is possible, each item marked unconfirmed in section 3.
- Decide whether a vignette is in scope and who the reviewers could be.
- Decide which public sources are approved (candidates are listed in [evidence-register.md](evidence-register.md)).
- Decide whether competition between students for the same postings (OQ3) needs a design response or a stated limitation.

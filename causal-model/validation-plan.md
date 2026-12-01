# Validation plan

**Status:** draft v0.2.0, 2026-12-01. Not reviewed by the study leads. The Letter of Inquiry was not found on `main`, so the field design here has not been reconciled with it. See [loi-reconciliation.md](loi-reconciliation.md).

## Summary

Three kinds of evidence can bear on the causal model. Each can carry a different weight, and none can do another's job.

| Evidence | What it can establish | What it cannot |
|---|---|---|
| **Expert interviews** | What experts believe the steps are, in what order, where the gates are, and where experts with different vantage points disagree | That any arrow is real; how large anything is; anything about applications the expert never saw |
| **Controlled vignette** | Whether changing one thing on a fictional application, with everything else fixed, changes reviewers' stated judgment; and, in a queue condition, whether arrival position changes who is opened and invited inside the vignette | How often real employer queues close early; anything that depends on real stakes; anything about completing an interview |
| **Field outcomes** | Whether one change to how genuine evidence is presented changes the employer's invitation decision; whether support for building evidence, networking, or applying early changes invitations | Whether the job-search tool works (everyone has it); anything about applications outside the study slice; how often real queues close early |

The field study was first drafted as a test of **an offer** of AI-assisted help, which could not confirm any single arrow because an offer works through many routes at once. It has been redesigned (section 3) so that **one thing changes per arm**: a coin flip per posting, inside a fixed slice of each participant's own search, decides which of two frozen versions of an application is submitted. That design can bear on one arrow. A second layer assigns participants at random to support for one activity (building evidence, networking, applying early). Every participant uses the job-search tool, so the tool is not evaluated. The question is what moves invitations once everyone has AI-polished materials. The design gives up the earlier outcome, the share of students completing an interview in eight weeks, A completed interview within eight weeks is kept as the required outcome (section 3.0), with invitation reported beside it.

Throughout, the three classes stay separate (what an applicant can change, what they already hold, what the employer controls), and being invited (`invite`) stays separate from completing an interview (`interview_completed`).

**Nothing in this plan turns expert opinion into an effect size, a probability for any person, or a screening rule.**

## The ladder of evidence, in this study

*Living Models* (Chapters 5 and 14) separates seeing, doing, and imagining. Applied here:

- Experts mostly report what they have **seen**, plus what they **imagine** would have happened ("if they had applied earlier…"). The imagined cases are what the interview is designed to collect. They are informed guesses about structure, not observations of it.
- A vignette is **doing**, in an artificial setting: the researcher changes one thing and watches the stated judgment.
- A field experiment is **doing**, in the real setting, but only for the thing that was randomly assigned. Here that is which version of an application is submitted to a posting.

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

**It cannot estimate how often real employer queues close early.** The number of slots, the time limit, the size of the batch, and the permission to stop are all set by the researcher. A reviewer who stops in the vignette shows that stopping happens under those settings. That says nothing about how many real postings have those settings, how many real applications go unread, or how much an applicant would gain from applying earlier. Those are questions about real employers, and only field records can bear on them (see the queue measurement in section 3.1).

### What neither condition can test

| Limit | Why it matters here |
|---|---|
| How often real queues close early | Set by the researcher in the vignette; see above |
| Real stakes | A reviewer rating fictional people has nothing to lose and may behave as they think they should. In the queue condition a reviewer may read on, or stop, because they are being watched |
| The real pool and internal pipeline (`applicant_pool`, `internal_pipeline`) | No real scarcity and no returning students |
| Parsing software (F34) | That needs a technical test, not a human rater |
| Completion (`interview_completed`) | No interview follows a vignette |
| The job-search tool | A vignette varies a signal, not the use of a tool |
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

This section was rewritten on 2026-12-01 to follow the study lead's review of this branch. It replaces the earlier design, which compared an offer of AI-assisted help with usual services. It also differs from the field comparison described on `main`. The three are set side by side in [loi-reconciliation.md](loi-reconciliation.md), and the differences are not settled here.

The partner is not named. Its system is called "the partner's job platform." Nothing below has been agreed with any partner, and every dependence on the partner is marked **unconfirmed**.

### 3.0 Outcomes: a completed interview within eight weeks is kept

**Decided by the study lead on 2026-12-01: a completed interview within eight weeks remains a required outcome of the field study.** Invitation is measured as well, and the two are never merged.

| Outcome | Unit | Where it comes from | Used for |
|---|---|---|---|
| **Completed at least one interview within eight weeks** | Participant | Tool log or diary, collected the same way in every arm. *Unconfirmed: whether the partner's job platform records that an interview took place* | **The required outcome.** Compared across student-level arms, for every participant assigned |
| Invited to at least one interview within eight weeks | Participant | Platform status where available, plus the log or diary for other channels, with a referral flag | Reported beside completion, never in place of it |
| Interview completed for this posting within eight weeks of applying | Application | Tool log or diary, linked to the posting | Application-level layer, reported for every assigned application |
| Invited for this posting | Application | The partner's job platform: interview-selection status | Application-level layer |
| Invitations and completed interviews in the following cycle | Participant | Tool log or diary | Secondary, for evidence-creation arms only |

Three consequences:

- **The eight-week count starts at a point fixed in advance** and is the same for every arm: enrollment for participant-level outcomes, submission for application-level outcomes.
- **The window can hide a real invitation.** An interview that takes place after the eighth week counts as not completed, even if the invitation came in time. Invitation is reported beside completion so that this can be seen.
- **Completion is partly self-reported.** The platform status covers the invitation. Whether the interview took place usually comes from the participant. The same prompts and schedule are used in every arm, and "no report" is recorded as unknown, never as "no interview."

The coin flip per posting happens inside each participant, so it cannot change a participant-level share between two groups. The participant-level required outcome is therefore compared across the **student-level arms**. The application-level layer reports its own completion outcome, per application.

### 3.1 The application-level layer: a study slice inside each participant's search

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
- **Co-op advisors may recommend the study. They do not assign arms and do not know which applications are treated.**
- **A posting with no visible update is recorded as pending or unknown, never as "not invited."** The observation window for each application is fixed in advance and is the same for both arms. This follows the rule in `data/README.md` on `main`.

#### What this layer bears on in the causal model

The first treatment varies how genuine evidence is presented, holding the applicant, the posting, and (within a participant) the timing plan fixed. It bears on F20 (`tailoring` → `judged_fit`) and on the example edges F01 and F02 from `main` (evidence placement → evidence noticed → invite). It is a field test of one arrow, with real stakes, which the earlier design could not offer.

It does not bear on F25 (`application_timing` → `read_by_person`). Timing is not what the coin flip varies. If treated and control applications are submitted at the same point in each posting's life, timing is held equal across arms, which is what the comparison needs. A treated application that is never opened cannot benefit from its treatment, so **if Model B is right for many postings, this layer will show a small difference even if presentation matters a great deal among applications that are read.** A small result is therefore not evidence against F20. The queue measurement below is what helps tell those two readings apart.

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

For each slice application, record:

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

#### Limits of this layer

1. **The platform gives the invitation, not the interview.** Whether the interview took place within eight weeks comes from the tool log or diary and is partly self-reported. Both are reported for every assigned application and are never merged (section 3.0).
2. **It is a comparison between a participant's own applications.** It says whether the treated version does better than the same person's unchanged materials. It does not say how participants compare with non-participants.
3. **Competition for the same slots (OQ3).** A treated application may win a slot that another applicant, possibly another participant's control application, would have had. The result is an advantage for the treated version over the alternative. It is not the gain there would be if every applicant used it.
4. **Only included kinds of postings.** See the exclusion rule.
5. **Half of each participant's slice goes out with unchanged materials** although a version believed to be better exists. Whether it is better is the question being tested. Participants must understand and agree to this, and they can exclude any posting from the slice.
6. **Employers are not told.** Both versions are truthful applications from a real applicant, so no employer is deceived about the applicant. Whether employers need to be informed that applications are part of a study is a question for the ethics office.
7. **One posting's outcome can affect another.** An early invitation may change how a participant treats later postings. Freezing both versions and fixing the slice before assignment limits this. It does not remove it.

### 3.2 The student-level layer: support for activities that change the whole search

Some things cannot be randomized per posting because they change the participant, not one application: building new evidence, building a network, and when the participant applies. These are assigned per participant.

**The question.** Does offering support for one of these activities change whether a participant is invited to interview, through any channel?

#### The arms

Participants are assigned at random to **encouragement and support** for one activity. Nothing is required, and no one is told not to do anything.

| Arm | Support offered | Layer of the causal model |
|---|---|---|
| Portfolio sprint | A structured period for making a piece of role-relevant work | Evidence creation (`evidence_created`) |
| Hackathon participation | Help finding and entering an event | Evidence creation (`evidence_created`) |
| Structured networking | A plan and prompts for conversations that the participant chooses and conducts | Route (`networking_activity`, `referral_or_contact`) |
| Applying early | Support for applying soon after postings open | Route and queue (`application_timing`, `queue_position`) |
| Comparison | The job-search tool and usual co-op services, as everyone has | |

**No one loses anything.** Comparison participants keep the tool and usual co-op services, and no one is discouraged from networking, building a portfolio, entering a hackathon, or applying early.

#### What is measured

- **What each participant actually did.** The tool log records activity. It gives the take-up measure for the same two results as in the application-level layer: the effect of being assigned the support, and the effect of doing the activity (the first divided by the difference in take-up between the assigned group and the comparison group, under the assumption that assignment affects invitations only through the activity).
- **Interview invitations through any channel,** from the tool log or a participant diary, each with a **referral flag**. Networking often produces referrals that bypass the partner's platform entirely, so platform status alone would miss the effect. This outcome is partly self-reported, and must be collected the same way in every arm.
- **Two cycles.** Invitations are measured over the recruitment cycle and the next one. A portfolio built during one recruitment window may not reach employers until the following cycle, and a one-cycle measurement would understate it.
- **Event availability.** Which hackathons or events were open during the window is recorded. Participation depends on what exists, and an arm cannot be read without knowing what was available.
- **The required outcome: at least one completed interview within eight weeks of enrollment,** per participant, compared across arms for everyone assigned. Invitations are reported beside it (section 3.0).

#### Planning assumptions for size

> **Planning assumptions only. Not evidence, not findings, and not from any expert or partner.**

| Participants | What it supports |
|---|---|
| About 100 | About two student-level arms, **treated as a pilot** that measures take-up and how much outcomes vary. Only very large effects would show. |
| About 300 | A real test of one arm against the comparison group. If 60% of comparison participants receive at least one invitation in a cycle, detecting a gain of 15 percentage points needs about 150 per arm. |

Two cautions on these figures:

- **About 150 per arm means per group.** Four activity arms and a comparison group, at that size each, would need about 750 participants. With about 300, the plan can test one arm properly, or two with less certainty. Which arms run is a choice the figures force.
- **The assumed gain is for everyone assigned, not for those who take the support up.** If only some assigned participants do the activity, the gain across the whole assigned group is smaller than the gain among those who do it, and more participants are needed.

These must be replaced with real figures from the partner. *Unconfirmed: the comparison-group invitation rate, and how many participants could be enrolled.*

#### Limits of this layer

1. **It tests support for an activity, not the activity.** Assignment is random; doing the activity is the participant's choice. The second result (effect of doing it) rests on the assumption stated above.
2. **Self-reported outcomes.** Invitations outside the platform come from the log or diary. Participants in a supported arm may report more carefully. The same prompts and schedule must be used in every arm.
3. **Participants may talk to each other.** Support given to one may reach others, which would shrink the measured difference.
4. **Competition for the same slots (OQ3)** applies here as in the application-level layer.
5. **Two cycles lengthen the study** and raise the chance that participants are lost before the second measurement.

### 3.3 The shared baseline, and nesting the two layers

**Every participant uses the job-search tool.** It is the shared baseline. **The tool itself is therefore not evaluated,** and no result from this study says whether the tool, or AI-assisted job-search help in general, works. The study cannot answer that, because there is no group without it.

The question the study does answer is: **once everyone has AI-polished materials, what else moves interview invitations?**

**The designs are nested.** The posting-level coin flip from section 3.1 runs inside every student-level arm. That lets the plan ask one further question: **does presentation matter more when there is real evidence to present?** If surfacing project evidence helps more among participants supported to build a portfolio than among comparison participants, that points to presentation depending on evidence existing (edge F43). This comparison is between randomized groups, so it is protected, but it needs many more applications than either layer alone and should be treated as exploratory at pilot size.

| Layer | What it changes | Speed | Randomized at | Outcome source |
|---|---|---|---|---|
| Presentation | How genuine evidence appears in one application | Fast | Posting, within participant | The partner's job platform: interview-selection status |
| Evidence creation | What evidence exists (portfolio work, hackathons) | Slow | Participant | Invitations through any channel, this cycle and the next |
| Route | How the application reaches a reader (networking, referral, timing) | Medium | Participant | Invitations through any channel, with a referral flag |

### 3.4 Traps to keep out of the analysis

1. **Comparing the slice with the rest of the search.** Not randomized. Never done.
2. **Comparing applications where the treated version was used with those where it was not.** Use is the participant's choice. Only the comparison by assignment is protected.
3. **Moving or dropping contaminated control applications.** They stay in the control group.
4. **Comparing interview completion among invited applications only.** Being invited comes after assignment and may be changed by it. Report invitation and completion each for every assigned application.
5. **Reading "no update" as "not invited."**
6. **Reading a small difference as "presentation does not matter."** It may mean many applications were never read.
7. **Reading the queue measurement as an effect of timing.**
8. **Treating the eight-week window as neutral.** A late invitation with an interview after the window counts as not completed. Report invitation beside completion.
9. **Carrying the planning assumptions into any result, register entry, or diagram.**
10. **Describing any result as showing that the tool works.** Everyone has the tool.
11. **Comparing participants who did an activity with those who did not.** Only the comparison by assigned arm is protected.
12. **Counting only platform invitations in the student-level layer.** Referrals bypass the platform.
13. **Measuring evidence creation over one cycle only.**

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
| Treated slice applications are invited more often than control ones | F20 holds with real stakes, for the kinds of postings included. Says nothing on F25 | Field, application-level layer |
| Little or no difference between treated and control slice applications | Either F20 is weak, or many applications were never read. The queue measurement helps tell which | Field, application-level layer |
| A large share of applications were submitted after selections had been made | Model B's mechanism is often possible. Not evidence of its effect | Field, descriptive |
| Support for applying early raises invitations | Consistent with Model B. Support is not the same as timing, so not proof of F25 or F51 | Field, student-level layer |
| Support for networking raises invitations, mostly flagged as referrals | The route layer matters; fits F26 or F36, and cannot tell them apart | Field, student-level layer |
| Presentation helps more in the portfolio arm than in the comparison group | Presentation depends on evidence existing (F43) | Field, nested; exploratory at pilot size |
| Invitations rise but completed interviews within eight weeks do not | Neither, but points at the invitation-to-interview steps and at the window | Field |

## 5. Order of work

1. Settle human-subjects review and source approval. Nothing below starts before this.
2. Pilot the guide with people playing experts from fictional scripts.
3. Run interviews; code; expert review; disputed-arrow round. Register moves to 0.2.0 or later.
4. Write down, before any vignette data exist, what will be varied in each condition, the queue settings, and how each result will be read.
5. Run the vignette if feasible. Update the register.
6. Replace the planning assumptions with the partner's real invitation rate and applications per participant.
7. Run the field study, keeping `invite` and `interview_completed` separate.
8. Record what it showed, and list which arrows remain untested.

## Open items for the study leads

- Supply the Letter of Inquiry so section 3 can be reconciled with it, and decide which field design the study follows (see [loi-reconciliation.md](loi-reconciliation.md)).
- Decide which student-level arms run. The planning figures support one or two, not four.
- Decide whether the study may be described anywhere as an evaluation of AI-assisted help. As designed, it is not one.
- Confirm with the partner, when that is possible, each item marked unconfirmed in section 3.
- Decide whether a vignette is in scope and who the reviewers could be.
- Decide which public sources are approved (candidates are listed in [evidence-register.md](evidence-register.md)).
- Decide whether competition between students for the same postings (OQ3) needs a design response or a stated limitation.

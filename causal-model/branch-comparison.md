# Branch comparison: `causal-elicitation-draft` and `study-design-grok`

**Date:** 2026-12-01. **Report only.** Nothing on `study-design-grok` or `main` was merged, edited, or deleted.

Compared: `causal-elicitation-draft` at the folder `causal-model/` (before the later steps in this branch changed it; commit `1999146`) against `study-design-grok` at commit `c1968a7`.

This report uses the letter codes this branch had at that commit (S, H, E, K, A, B, D). They have since been replaced; see [code-crosswalk.md](code-crosswalk.md).

## Summary

The two drafts were written independently and reach the same design. Both build two competing models, one where what the application says decides and one where being read decides. Both keep the three classes and the two outcomes apart, refuse numbers from experts, return each expert's model for correction, and name the same central unresolved assumption.

They differ mainly in engineering and in five rules that directly contradict each other. The contradictions need a decision before the drafts can be combined:

1. **May de-identified real evidence rows go into GitHub?** This branch says yes after a second-coder check. `study-design-grok` says never. `main` sides with `study-design-grok`.
2. **Does a fictional example change an arrow's status?** This branch says no. `study-design-grok` marks arrows "supported-by-interview (FICTIONAL)".
3. **Are public studies evidence yet?** This branch lists them as unapproved candidates. `study-design-grok` uses seven as evidence for arrow status.
4. **Is the partner named?** This branch does not name it. `study-design-grok` names it in three files.
5. **What happens to a number an expert volunteers?** This branch never records it. `study-design-grok` records it verbatim with a tag.

Both validation plans describe a field study that `main` has since replaced (see the last section).

`study-design-grok` is one commit on top of the first scaffold commit (`74e72a1`). It does not include the two later commits on `main`, so a plain diff against `main` shows `methods/3-3-2-interventions.md` as deleted. That is an artifact of the branch being behind, not a deletion.

## File map

| Deliverable | `causal-elicitation-draft` | `study-design-grok` |
|---|---|---|
| Interviewer guide | `causal-model/interviewer-guide.md`, `causal-model/expert-review-protocol.md` | `instruments/critical-incident-interviewer-guide.md` |
| Coding template | `causal-model/evidence-coding-template.md`, `.csv` | `instruments/evidence-codebook.md`, `instruments/evidence-coding-template.csv` |
| Models | `causal-model/causal-diagrams.md` | `methods/paper-2-causal-models.md`, `methods/paper-2-model-edges.yaml`, `methods/tools/render_paper2_models.py` |
| Evidence register | `causal-model/evidence-register.md`, `.csv` | `methods/paper-2-evidence-register.md`, `methods/paper-2-model-edges.yaml` |
| Validation plan | `causal-model/validation-plan.md` | `methods/paper-2-validation-plan.md` |
| Index | `causal-model/README.md` | `methods/paper-2-study-design-index.md` |
| References | Candidate table in `evidence-register.md` | `methods/paper-2-references.md` |

---

## 1. Interviewer guide

### Both agree

- Experts know how decisions are made; ask for specific cases, not general rules or statistics.
- Ask for an invited case, a not-invited case, and an invited-but-no-interview case.
- The five questions: why, what happened first, the single change, what would not matter, when the rule fails.
- Get the timeline before the reasons.
- Invitation and completion are separate stages and are coded separately. (This branch: "Part 6. Invitation is not the same as an interview." Other branch: "§6 Invite-to-completion.")
- Probes for the three errors in *Living Models* Chapter 15: hidden selection, feedback, and borrowed analogy.
- The expert sorts each factor into applicant-changeable, already held, or employer-controlled.
- Confidence in words. No percentages, odds, or ranges requested.
- No records brought or shown. De-identification rules read aloud before the first case.
- Default is notes only, no audio.
- The expert reviews the model drawn from their interview. Corrections become new rows and a version change. Arrows are not silently deleted.
- *Living Models* steps that produce magnitudes are deliberately left out.

### Only in this branch

| What | Where |
|---|---|
| A table of expert role categories and what each can and cannot see | `interviewer-guide.md`, "Who counts as an expert" |
| "After you decide, do you ever find out whether you were right?" asked and coded on every claim | "Part 2. Vantage point" |
| An in-session spoken read-back, one sentence per claim, before the session ends | "Part 8. Read-back" |
| A model card with seven response options per sentence (right, wrong direction, too broad, too strong, not what I said, it depends, not sure) | `expert-review-protocol.md`, "Check 2: the model card" |
| A separate anonymous round across experts on disputed arrows, reported by vantage point and never as a count | `expert-review-protocol.md`, "Check 3: the disputed-arrow round" |
| A rule protecting a lone dissenting expert | "Protecting a correct minority" |
| What the review cannot do (a confirmed claim is still only a belief) | "What the review can and cannot do" |

### Only in `study-design-grok`

| What | Where |
|---|---|
| A consent script with `[IRB: …]` placeholders | "§1 Consent script (placeholders)" |
| Two-person set-up (interviewer plus note-taker coding live), and how the four agent roles from *Living Models* Chapter 16 map onto a session | "§0 Roles and set-up" |
| Question tables that name the coding field each question fills | "§4", "§5", "§6" |
| "Was this application opened by a person? How do you know?" and "Were there applications no one ever looked at?" with the instruction not to ask how many | "§5", questions 2.1 and 2.2 |
| A question about automatic knock-out filters | "§5", question 2.3 |
| A contrast-pair question: what was different, and what was the same but treated differently | "§5", question 2.5 |
| Plain-language consistency checks that separate the two models ("If you already knew it had been opened, would knowing when it was submitted tell you anything more?") | "§7 Model-discriminating follow-ups" |
| A hindsight probe ("What did you know at the time?") and trigger-based probe table | "§8 Probes against after-the-fact rationalisation" |
| A timeline strip with day 0 as the posting opening | "§0" |
| Citations for the interview method (Flanagan; Nisbett and Wilson; Fischhoff; Birt et al.) | Throughout, and `methods/paper-2-references.md` |

`main`'s `instruments/hiring-expert-guide.md` has two probes neither longer draft fully carries: necessary, enough by itself, or only with another condition; and whether a noticed detail is a proxy for something else.

### Direct contradictions

| Topic | This branch | `study-design-grok` |
|---|---|---|
| A number the expert volunteers | Not probed, not repeated, never entered in a row (`interviewer-guide.md`, "If the expert offers a number") | Written verbatim in quotes, tagged `volunteered_number`, never used (header, "Deliberate departure"; "§8") |
| Showing the two competing models to an expert | Never. The card holds only that expert's claims; disputed arrows are shown later as plain-language positions (`interviewer-guide.md`, rule 5; `expert-review-protocol.md`) | Shown at the member check: "Here are two ways the whole process might work" ("§10", step 3) |
| Authority of an expert's correction | "The expert's correction of their own claim always wins" (`expert-review-protocol.md`, "Rules", 1) | "We treat corrections as new evidence, not as final authority" ("§10", purpose) |
| Recording confidence | Three fixed words: sure, think so, guessing | The expert's own words verbatim, "never convert to a number or a scale" |
| Who assigns the class | The expert's sorting is the coded value; the analyst's view goes in notes | The coder's category is the coded value; the expert's sorting goes in notes |
| Naming the partner | Not named anywhere | Named in the status line of the guide |
| Session length | 60 to 75 minutes | About 60 minutes |

---

## 2. Coding template and codebook

### Both agree

- De-identified paraphrase only. No names, organizations, dates, unusual titles, quoted documents, or personal characteristics.
- No field for a magnitude, probability, or weight.
- A second person does the de-identification check.
- Stage (invitation or completion) on every row.
- How the expert knows (saw it, policy, inferred, heard, analogy) on every row.
- Null factors and boundary conditions are kept.
- New factors are written as `NEW:` and reviewed at the next version.
- Review status tracks corrections.

### Only in this branch

- `vantage`, `sees_outcome_feedback`, and a mandatory `scope_among_whom` ("among whom does this hold?") on every row.
- `reading_for_model_a` and `reading_for_model_b` (fits, conflicts, silent), so a row's bearing on each model is explicit.
- `corrects_row`, pointing a correction at the row it changes.
- Statement types for feedback, general belief without a case, and non-qualification cues.

### Only in `study-design-grok`

- Two coders code every incident independently, with a status path (draft, second coded, agreed, disputed).
- `incident_outcome` uses the states in `main`'s `data/README.md`, and states that no response is `unknown` or `pending`, never `not_invited`.
- `sequence_position` for the order of events within an incident.
- `bias_flags` recording which probes were used on the row.
- A fourth class, `process_or_timing`, for things neither party controls.
- Ordered decision rules for assigning the class, including that a held characteristic is never recoded as changeable because a student "could have hidden it" ("§2 Category decision rules").
- A rule that counts of incidents may describe coverage only, never how common or important a factor is ("§3").

### Direct contradictions

| Topic | This branch | `study-design-grok` |
|---|---|---|
| **Real coded rows in GitHub** | Allowed after the checklist and second-coder check (`interviewer-guide.md`, rule 7; `evidence-coding-template.md`, "What never goes into the repository") | "Real rows never go to GitHub" (`evidence-codebook.md`, "§5 Where rows live") |
| Unit of a row | One claim (a reason, a reversal, a no-difference claim, and so on) | One factor within one incident at one stage, with the reversal, null factors and boundary as columns of that row |
| Fictional example rows | In the register CSV (12 rows); the template CSV is blank | In the template CSV (5 rows) |

On the first row, `main` agrees with `study-design-grok`: `data/README.md` says to keep raw evidence outside GitHub and to release only documentation, code and authorized aggregate outputs after disclosure review.

---

## 3. Causal models

### Both agree

- Two deliberately competing structures. Model A: content and judged fit decide. Model B: whether a person ever reviews the application decides.
- "Reviewed by a human" is an unobserved step in the middle, and it is the step experts are least able to report on.
- Three classes of input and two separate outcomes.
- The offer leads to use, and use is the student's choice.
- Timing leads to being reviewed in Model B and has no arrow in Model A.
- Inferred personal characteristics are in the model as a possible pathway and are never something applicants are asked to change.
- Feedback loops exist (students adapting after silence; employers or signals adapting to widespread AI use) and are recorded outside the acyclic diagrams.
- One student's applications may crowd out another's.
- The same fictional story is read differently by each model, and the expert correction step is illustrated.
- **The same most important unresolved assumption**, reached independently: whether invitation is gated by being opened or by what the application says once opened (`causal-model/README.md`; `methods/paper-2-study-design-index.md`, "Most important unresolved causal assumption").

### Only in this branch

- A single list of shared arrows, so the difference between the models is two arrows, not two full arrow sets (`causal-diagrams.md`, "Where the two diagrams agree and differ").
- A table of ten explicit assumptions with what follows if each is false ("Explicit assumptions").
- Invitation counted per application and completion per student, with number of applications as the link.
- Format and parsing software as an open route (D3); AI-polished text lowering a reviewer's judgment (D4); fixed bar versus rank within slots (D5); a signal losing meaning when everyone sends it (D12); unmeasured applicant traits (D8).
- A fictional example in which timing and tailoring change together, to show why one student's results cannot separate the models.
- The expectation, stated in advance, that both strong forms are wrong and a mix is likely.

### Only in `study-design-grok`

- A machine-readable source (`methods/paper-2-model-edges.yaml`) and a script that regenerates the diagrams and tables, so register and diagrams cannot drift apart.
- Project evidence shown (`S_EVID`) as a node separate from tailoring (`S_TAIL`). This matches `main`'s fictional edge register, which is about where an evidence line is placed.
- Nodes this branch lacks: follow-up (`S_FOLLOW`), sponsorship policy (`E_SPON`), requisition open and funded (`E_REQ`), applications per posting against screener time (`E_LOAD`), employer review calendar (`E_CAL`), passing the automated screen (`P_PASS`), and a competing offer accepted (`P_COMP`).
- Crowding-out drawn as an arrow from volume to employer load (B16), with a cited study.
- A table of what each field result is consistent with (`paper-2-causal-models.md`, "§5").
- Arrow styles for design, supported, disputed and unknown.

### Direct contradictions

| Topic | This branch | `study-design-grok` |
|---|---|---|
| **Status from fictional examples** | Fictional rows move nothing; every arrow is `assumed`, `disputed` or `unknown` (`evidence-register.md`, "Status words") | 17 arrows are `supported-by-interview` with `fictional: true`, drawn as solid lines (`paper-2-model-edges.yaml`) |
| **Public studies as evidence** | Listed as candidates, not approved, not used (`evidence-register.md`, "Candidate public sources") | Seven studies used as `supported-by-public-literature` for arrow status, described as checked against Crossref (`paper-2-model-edges.yaml`, `evidence_items`; `paper-2-references.md`) |
| Referral | Applicant-changeable, marked disputed (S6) | Employer-controlled preferred pipeline (`E_PIPE`) |
| Unit of the invitation outcome | One application (Y1) | One student, at least one invitation in eight weeks (`O_INV`) |
| Does a field result change an arrow's status? | Yes, to `field_tested`, but only for a design that varies that arrow | No. Field and vignette results change notes only (`paper-2-validation-plan.md`, "§6", "§7") |
| Arrow codes | K (shared), A, B, D (disputed or unknown) | A01 to A19 and B01 to B26, with shared arrows duplicated in each model |

Neither code scheme matches `main`'s `examples/fictional-edge-register.tsv` (F01 to F03).

---

## 4. Evidence register

### Both agree

- Versioned, with a changelog that names what changed and on what evidence.
- Statuses, never strengths.
- Triggers for reopening the model, taken from *Living Models* Chapters 17 and 20.
- No real evidence exists in the first version.

### Only in this branch

- Semantic version rules (major for structure, minor for status, patch for wording).
- A status ladder that names which kind of evidence can move an arrow to which status.
- A "what would change it" column for every arrow.

### Only in `study-design-grok`

- A mapping from its statuses to the evidence levels on `main` ("Mapping to the scaffold's evidence levels").
- Evidence items with identifiers and DOIs.
- A "disputed by" field on arrows.

### Direct contradictions

The two listed under models: fictional status, and public studies as evidence.

---

## 5. Validation plan

### Both agree

- Three kinds of evidence, none allowed to borrow another's authority.
- Interviews give vocabulary, sequence, candidate arrows, null factors, boundaries and disagreements. They do not give magnitudes, prevalence, or anything about applications the expert never saw.
- A vignette tests stated judgment when one thing changes. It cannot test whether an application is opened, and it cannot test completion.
- No deception of employers; reviewers know the profiles are hypothetical.
- The field study tests the offer, analysed by who was offered, not who used.
- Never compare completion among invited students across arms.
- Mediators are descriptive.
- A null result has several explanations.

### Only in this branch

- The statement that a vignette is tilted toward Model A because it forces every application to be read (`validation-plan.md`, "It cannot test").
- A table of routes from the offer to the outcome, including a negative route.
- The eight-week window as a trap: an invitation late in the window counts as no interview.
- The comparison group using AI tools unprompted.
- A table of what it would take to test one arrow in the field.
- An order of work, and a stopping note in place of a sample-size claim for interviews.

### Only in `study-design-grok`

- A conjoint option alongside paired vignettes, with a written "long queue, short look" frame as a stated-behavior probe of queue load ("§2").
- Inferred characteristics are explicitly not varied in the vignette.
- An arrow-by-evidence table ("§4").
- Pre-registration notes ("§5").
- A secondary estimate of the effect of use, with the caveat that being offered help may change motivation directly.
- Cluster randomization as a response to crowding-out, with its limit.
- Power set from public base rates or a pilot, never from expert opinion.

### Direct contradictions

None on substance. One difference of emphasis: this branch says a vignette "cannot recreate a queue"; `study-design-grok` proposes a described queue as a stated-behavior probe.

---

## Both drafts are out of date against `main`

Both validation plans describe a field study that compares an offer of structured AI-assisted help against usual services.

`main` now describes a different comparison (`methods/paper-2-living-models.md`, step 4; `methods/3-3-2-interventions.md`, "Evaluation"; `README.md`): both groups keep usual services and the same AI support, and the randomized offer is a 3-3-2 time-allocation plan against application-focused planning under equal time. The primary outcome is still at least one completed interview per student in eight weeks.

**Update, later on 2026-12-01:** the Letter of Inquiry was added to `main` and describes a four-group study. This branch's validation plan has been aligned to it. See [loi-reconciliation.md](loi-reconciliation.md).

The review dated 2026-12-01 proposes a third design (a study slice randomized by posting, plus student-level arms, with invitation as the outcome). The three are compared in `causal-model/loi-reconciliation.md`.

## Decisions this comparison leaves open

1. Real coded rows in GitHub: yes or no.
2. Whether fictional examples may carry a "supported" status.
3. Which public sources are approved as evidence.
4. Whether the partner is named in the repository.
5. Which code scheme becomes the single one: `main`'s F codes, this branch's, or the YAML node and arrow ids.
6. Whether experts are shown the two competing models.
7. Which guide becomes canonical, or whether they are combined.

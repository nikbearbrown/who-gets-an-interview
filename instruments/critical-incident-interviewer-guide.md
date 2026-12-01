# Interviewer guide: hiring-expert critical-incident interview

**Status:** DRAFT v0.1, 2026-12-01. **IRB approval is PENDING. This guide has not been approved, and no one has been contacted, recruited or interviewed.** The bracketed `[IRB: …]` text below is placeholder text that must be replaced by IRB-approved language before any use. Nothing in this guide implies that Northeastern SEIS Co-op, any employer or any person has agreed to take part.

**Relation to the scaffold.** This is a scripted expansion of [`instruments/hiring-expert-guide.md`](hiring-expert-guide.md), which it does not replace. It covers the same six moves (context, contrast, mechanism, single change, alternatives, review), in the order the critical-incident method needs.

**Premise.** Hiring experts (recruiters, hiring managers, co-op coordinators) know how invitation decisions are actually made, even if they do not talk in statistical terms. This interview draws out that structural knowledge through concrete recent cases: what happened first, what single change would have reversed the outcome, what would not have mattered, and when the same rule would fail. It does **not** ask experts for numbers.

**Method lineage**
- Critical incident technique (Flanagan, 1954): ask about specific, recent, observed incidents, not general opinions.
- *Living Models* Ch 14 (`chapters/14-the-expert-in-the-room.md`) and Ch 16 (`chapters/16-the-machine-that-interviews-the-expert.md`): the phases of variable identification, edge elicitation via temporal precedence, consistency checking and equivalence resolution.
- *Living Models* Ch 15 (`chapters/15-how-experts-get-causation-wrong.md`): built-in probes for collider/selection blindness, feedback-loop simplification and domain-matching.
- *Living Models* Ch 17 (`chapters/17-resolving-the-graph.md`): disagreement resolution and versioning, used in the member check (§10).

**Deliberate departure from *Living Models*.** Ch 14 Phase 4 (conditional probabilities), Ch 14 Phase 5 and Ch 16 Phase Four (numeric confidence ranges, "rough magnitude estimates") are **omitted**. Confidence is recorded in the expert's own words only. If an expert volunteers a number, the interviewer writes it verbatim in quotes as part of what they said, tags it `volunteered_number`, and it is **never** used as an estimate, weight or probability.

---

## 0. Roles and set-up (interviewer only)

- **Interviewer:** runs the script. **Note-taker / coder:** fills the [coding template](evidence-coding-template.csv) live, using the [codebook](evidence-codebook.md). If the session is run with an LLM-assisted interviewer, as in *Living Models* Ch 16, Concept 3, the four roles map as follows: Interviewer; Consistency (tracks the incident timeline for contradictions); Equivalence (tracks which arrows still separate Model A from Model B; see §7); Bias-Watch (fires the probes in §8). A human stays in the room either way.
- **Length:** about 60 minutes: 5 consent, 5 warm-up, 15 + 15 for two screen-to-invite incidents, 10 invite-to-completion, 5 sort and close, plus slack.
- **Materials:** this guide; a blank timeline strip (Day 0 = posting opens); the factor sort cards (§9); no résumés, no real applicant files, no employer documents. **Experts must not bring or show records.**
- **Recording:** `[IRB: recording / no-recording decision and storage location]`. Default in this draft: no audio recording; typed notes only, de-identified at the moment of writing (§2).

## 1. Consent script (placeholders)

> `[IRB: approved study title and protocol number — NOT YET ISSUED]`
>
> "Thank you for talking with me. `[IRB: who is running the study, institutions involved, funding statement — only once confirmed]`. We are trying to understand, in your words, how decisions are made about which co-op applicants get invited to interview and which invited applicants end up completing an interview.
>
> `[IRB: voluntary participation; right to skip any question or stop at any time; no effect on your organisation's relationship with any university program]`
>
> `[IRB: risks and confidentiality, including that we will not record names of applicants, colleagues or your organisation]`
>
> `[IRB: how notes are stored, who sees them, retention period, and that nothing identifying goes into any public repository]`
>
> `[IRB: invitation to a later review session where you can see and correct the diagram drawn from this interview; that session is also optional]`
>
> `[IRB: contact for questions — IRB office and PI]`
>
> Do you agree to take part? `[IRB: consent documentation method]`"

Do not start until consent is recorded in the way the IRB specifies.

## 2. De-identification instructions (read aloud before the first incident)

> "Before we start, a few ground rules so that nothing you tell me identifies anyone.
> - Please don't use the applicant's name, school ID, or anything unique about them: a rare club, an unusual employer, a named award, their hometown. Call them 'the applicant'.
> - Don't name your organisation, team, colleagues, or the specific role title if it is unusual. 'A data role' or 'an engineering role' is enough.
> - Please don't mention protected characteristics of a specific applicant (race, ethnicity, gender, age, disability, religion, national origin). If you think something like that played a part, you can say 'a characteristic I'd rather not describe', and I'll note that without details.
> - Dates as 'about a month ago' rather than exact dates.
> - Please don't read from or show me any real application, résumé or email.
> If something identifying slips out, I'll stop you and we'll rephrase it, and I won't write it down."

**Live rules for the note-taker**
- Never type a name, organisation, unusual title, exact date, school, or quoted email text. Paraphrase on the spot.
- Replace slips with `[REDACTED-SLIP]` and tick `deid_check = pending` for that row.
- Protected characteristics of a specific applicant are never recorded, even if volunteered. Record only `factor_category = held_credential` and `factor_id = C_PERC` with the text "expert referred to a held characteristic (not recorded)".
- After the session, a second person runs the de-identification check (codebook §4) before any row leaves the interviewer's machine.

## 3. Warm-up and vocabulary (Living Models Ch 14 Phase 1 / Ch 16 Phase One)

Goal: learn the expert's **words** for the process, so later questions use them. Do not ask about volumes or rates.

1. "In your current role, what part do you play in deciding who gets invited to interview for co-op roles?"
2. "Walk me through the path an application takes, from the moment a posting goes up to the moment someone is invited. What happens first, then what?"
3. "Who or what touches it along the way: people, systems, filters, other teams?"
4. Clarify every vague term the way *Living Models* Ch 14 Phase 1 does ("relentless clarification"). For example: "When you say 'strong candidate', what would I see on the page? When you say 'we screen', is that a person, a system, or both?"

Record the expert's terms in the `notes` field. They feed the glossary and the vignette wording later.

## 4. Critical incident 1: a recent applicant who **was invited** (screen-to-invite)

> "Think of one specific co-op applicant from the last few months who **was invited** to interview, someone you remember clearly. Don't tell me who. Got one?"

Ask in this order. **Timeline first, reasons second.** Asking "why" first invites a tidy story built after the fact.

| # | Question | What it elicits | Coding field |
|---|---|---|---|
| 1.1 | "Where did this application come from? Through a posting, a coordinator, a referral, or something else?" | Pipeline (`E_PIPE`) | `factor_id`, `sequence_position` |
| 1.2 | "**What happened first?** When did you, or a system, first see it, relative to when the posting opened? Was it before or after other applications?" | Timing, arrival order, the review gate (`S_TIME`, `E_CAL`, `P_REV`) | `sequence_position` |
| 1.3 | "What did you look at first on the application? What did you notice?" | What was actually read (content vs credentials) | `factor_id` |
| 1.4 | "At what moment did you decide to invite? What was in front of you at that moment?" | The decision point | `sequence_position` |
| 1.5 | "**What single change** to this application or situation would most likely have meant they were *not* invited?" | Counterfactual: the edge the expert believes in | `counterfactual_stated`, `counterfactual_text` |
| 1.6 | "Is that change something the applicant could have controlled, something they already had or didn't have, or something on your side, like timing, headcount or a system rule?" | The expert's own categorisation | `factor_category` (expert's view in `notes`) |
| 1.7 | "**What would not have mattered?** Something people might assume helps but wouldn't have changed this one." | Null factors: arrows the expert rejects | `null_factors` |
| 1.8 | "**When would that same reasoning fail?** A posting, a season or a situation where the thing that got this person invited wouldn't work?" | Boundary conditions | `boundary_condition` |
| 1.9 | "How sure are you about that? Use whatever words feel right." | Confidence in the expert's words, **never a number** | `expert_confidence_verbatim` |
| 1.10 | "Did you see that directly, is it a written policy or system rule, did you work it out afterwards, or are you imagining what would happen?" | Evidence basis (direct observation / reported policy / inference / hypothetical), matching `instruments/hiring-expert-guide.md` | `evidence_basis` |

## 5. Critical incident 2: a recent applicant who was **not invited** (screen-to-invite)

> "Now think of a specific co-op applicant from about the same time who was **not invited**, ideally for the same or a similar posting."

Repeat 1.1–1.10, then add these questions about the **review gate**. They are the main discriminator between Model A and Model B.

| # | Question | Why |
|---|---|---|
| 2.1 | "Was this application **opened by a person**? How do you know?" | Separates "rejected on content" from "never reviewed" (`P_REV`, latent) |
| 2.2 | "For that posting, were there applications that **no one ever looked at**? What happened to them?" Ask *whether and how* this happens. **Do not ask how many or what share.** | Model B's gate; avoids turning opinion into prevalence |
| 2.3 | "Was anything decided automatically: a knock-out question, a filter, a required field?" | `E_ATS`, `C_AUTH`, `E_SPON` |
| 2.4 | "If this applicant had applied **on day one** with the **same** application, would anything have changed? And if they had applied on the same day with a **much better tailored** application?" | Two one-at-a-time counterfactuals, timing vs content (Ch 16 Phase Three "structural intervention probe") |
| 2.5 | "Compared with the person in incident 1, what was **different**, and what was the **same** but treated differently?" | Contrast pair; guards against rationalisation |

## 6. Invite-to-completion (a separate stage; never merge it with invitation)

> "Now a different stage. Think of a specific applicant from the last few months who **was invited** but did **not end up completing** an interview, for any reason."

If none comes to mind: "Then one who completed, but where it nearly didn't happen."

| # | Question | Coding |
|---|---|---|
| 3.1 | "What happened between the invitation and the planned interview? What came first?" | `stage = invite_to_completion`, `sequence_position` |
| 3.2 | "Who called it off or let it lapse: the applicant, your side, or neither (it just didn't get scheduled)?" | Student withdrawal (`P_COMP`, `S_SCHED`) vs employer (`E_REQ`, `E_INTV`) |
| 3.3 | "What **single change** would most likely have meant the interview happened?" | `counterfactual_text` |
| 3.4 | "What would **not** have helped? For example, more interview preparation, if the role had been frozen." | `null_factors` |
| 3.5 | "When is this kind of drop-off **unlikely**? In which seasons, roles or teams does it not happen?" | `boundary_condition` |
| 3.6 | "Does anything about how an applicant **got the invitation** affect whether the interview happens?" | Checks for arrows from invite-stage factors into completion |

The note-taker codes each completion factor on its own row, with `stage = invite_to_completion`. Factors explaining invitation are **never** copied into completion rows, or the reverse.

## 7. Model-discriminating follow-ups (Equivalence role)

Use these only if the incidents have not already answered them. Phrase them as consistency checks in plain language (*Living Models* Ch 14 Phase 3).

- "If you already knew an application had been **opened by a person**, would knowing *when* it was submitted tell you anything more about whether it got an invitation?" (Is `S_TIME` only acting through `P_REV`?)
- "If you already knew an application **was never opened**, would anything about its content matter?" (Tests B20 against A08.)
- "If a coordinator or colleague passes an application to you, does it get read differently or just sooner?" (`E_PIPE`: read differently or reviewed sooner)

## 8. Probes against after-the-fact rationalisation (Bias-Watch role)

Fire these whenever the trigger occurs. Each probe used is ticked in `bias_flags`.

| Trigger | Probe | Rationale |
|---|---|---|
| A fluent general rule ("we always look for X") | "Tell me about the **last time** that rule mattered for a real applicant. What happened first?" | Flanagan's CIT: specific observed behaviour, not opinion |
| A reason that sounds reconstructed | "What did you know **at the time**, before you knew how it turned out? Did you write anything down then?" | Hindsight (Fischhoff, 1975); limits of introspective reports (Nisbett & Wilson, 1977) |
| Expert talks only about applications they read | "What about applications **you never saw**? Who or what decided those?" | Selection/collider blindness: experts only see the reviewed pool (*Living Models* Ch 15, "Collider Blindness") |
| A one-way story (A leads to B) | "When that outcome happens, does it change what happens **next time**? For the applicant, or for how your team screens?" | Feedback-loop probe (Ch 15; Ch 16 Phase Two). Record the loop's timescale in words |
| A mechanism borrowed from elsewhere ("it's like sales, it's a numbers game") | "Have you seen that happen **in co-op hiring itself**, or is it how it works somewhere else?" | Domain-matching heuristic (Ch 15) |
| A held characteristic presented as a choice ("they should just have…") | "Could the applicant have changed that within a couple of months?" | Keeps the three categories separate |
| A request for or offer of numbers ("about 70% of the time…") | Write it verbatim, tag `volunteered_number`, then: "Can you tell me about one case where that happened?" | No conversion of opinion to probability |
| No disconfirming case offered | "Was there an applicant **like this one** who was treated **differently**?" | Contrast case; boundary conditions |

Kind vs wicked environment (*Living Models* Ch 15, "Kind and Wicked Environments"; Kahneman & Klein, 2009): screeners rarely learn what happened to applicants they did not invite. Their feedback on *non-invitation* decisions is weak, so treat confident statements about the reasons for *non*-invitation with extra care. Code `evidence_basis` honestly.

## 9. Factor sort and close

1. Show cards with the factors the expert mentioned, in their words. Ask them to sort the cards into three piles: **the applicant could change this**, **the applicant already had or didn't have this**, **our side controls this**, plus "not sure". Record disagreements with our category in `notes`. Do not overwrite.
2. "Is there anything about how invitations or completed interviews really happen that we haven't touched on?"
3. Explain the optional **review session** (§10) and how the expert will be contacted `[IRB: contact method]`.
4. Thank them. `[IRB: compensation statement, if any]`

## 10. Member check / model-review session protocol

Purpose: let each expert **see and correct** the model drawn from their own interview. Member checking is a recognised but debated qualitative validation step (Birt et al., 2016), so we treat corrections as **new evidence**, not as final authority. Mechanics follow *Living Models* Ch 17's three-step resolution and versioning.

**When:** about 2–4 weeks after the interview, after coding and the de-identification check. 30–45 minutes. Optional for the expert.

**Materials prepared beforehand**
- (a) The expert's **personal diagram**: only the nodes and arrows coded from *their* incidents, in their vocabulary, with each arrow's coded `direction_claimed`, null factors and boundary conditions, and no numbers.
- (b) Both **competing models** (A and B) from the current register version, with statuses.
- (c) No other expert's words, and nothing that could identify another expert, applicant or employer.

**Steps**
1. **Their diagram, arrow by arrow.** For each arrow: "Is this what you told us? Is it right? Is anything missing between these two boxes?" Record each response as `confirmed`, `corrected` (with their wording), `rejected`, or `added`.
2. **Null factors and boundaries.** Read back what they said would *not* have mattered and when the rule would fail, and ask whether it still holds.
3. **The two models.** "Here are two ways the whole process might work. Which parts of each match what you see, and which don't?" Do not ask them to pick a winner or to assign weights.
4. **Disagreements with other experts** (anonymous, IDEA-style; Hemming et al., 2018). If another expert's incidents support an arrow this expert rejects, present it neutrally: "Some people describe it this way. When would that be true, and when not?" Record the boundary condition. Do not push for consensus (*Living Models* Ch 14, "The Delphi Method": Delphi can suppress legitimate dissent).
5. **Close.** Confirm that the expert is content with how their words are paraphrased. They may withdraw any item.

**Recording corrections as versioned entries**
- Each correction becomes a new row in the coding template with `source_type = member_check`, linked to the original `incident_id`, with `review_status = expert_corrected`.
- Any change in an arrow's status leads to a register change in `methods/paper-2-model-edges.yaml`, a **minor version bump**, and a changelog row naming the arrow, the old and new status, the de-identified expert code and the member-check id. See [`methods/paper-2-evidence-register.md`](../methods/paper-2-evidence-register.md).
- **Arrows are never silently deleted.** If an expert rejects an arrow that someone else supports, it becomes `disputed`, with both sources listed. A stable disagreement between experts triggers the targeted second session of Ch 17 Step 3.
- The expert's corrected personal diagram is kept with the register version it was reviewed against, so later readers can see what the expert was shown.

## 11. What this interview must never produce

- Effect sizes, percentages, odds, likelihoods or rankings of factors derived from expert opinion.
- Individual-level predictions ("this student has an X chance").
- Screening rules or checklists that could be used to include or exclude applicants.
- Anything identifying an applicant, student, expert or employer, or any real record or correspondence.

---

### References

See [`methods/paper-2-references.md`](../methods/paper-2-references.md). All references were checked against Crossref on 2026-12-01.

# Interviewer guide: how hiring experts decide who gets an interview

**Status:** draft v0.2.0, 2026-12-01. Not reviewed by the study leads. Not approved for use. No interview may be run from this guide until the study's human-subjects review is settled and the study leads sign off.

## Summary

This guide is for a 60 to 75 minute structured interview with one person who takes part in, or watches closely, decisions about which co-op applicants are invited to interview.

The premise is that the expert already knows how these decisions are made, even if they would never say "confounder" or "effect." So the interview never asks for statistics. It asks for concrete cases and five things about each case:

1. Why was this applicant invited, or not?
2. What happened first, and in what order?
3. What single change might have reversed the decision?
4. What would not have mattered?
5. When would the same rule fail?

The answers are coded into de-identified rows (see [evidence-coding-template.md](evidence-coding-template.md)), drawn as a diagram, and sent back to the expert to check and correct (see [expert-review-protocol.md](expert-review-protocol.md)).

The interview produces **claims about structure**: which things come before which, which things block a decision, and where experts disagree. It does not produce effect sizes, probabilities for any applicant, or screening rules, and nothing in it may be turned into them.

## Where the method comes from

The design follows *Living Models* (Selland and Brown, draft), Chapters 14 to 18 and 20:

| Idea in the book | How this guide uses it |
|---|---|
| The expert supplies structure the data cannot: what comes first, what the mechanism runs through, what happens if it is blocked (Ch. 14) | The five case questions ask for exactly these |
| Ask "which comes first" instead of "which causes which" (Ch. 14, 16) | Part 3, the sequence walk |
| Never force a direction the expert has not committed to (Ch. 14) | "Not sure" and "it depends" are recorded as answers, not as failures |
| Experts miss common effects, feedback loops, and borrowed analogies (Ch. 15) | Part 5 has one probe for each, plus a proxy check |
| Trust intuition where feedback is fast and accurate; question it where feedback is missing (Ch. 15) | Part 2 asks what the expert finds out afterward, and the answer is coded with every claim |
| A four-phase protocol: variables, arrows, ambiguity, confidence (Ch. 16) | Parts 3 to 7, adapted |
| The expert sees and checks their own model before the session ends (Ch. 16) | Part 8 read-back, then the written review |
| Two experts who disagree give two diagrams, not an average (Ch. 16, 17) | Disagreement is kept and reported |
| Every structural claim traces to specific evidence and a version (Ch. 17, 20) | The evidence register |

**Two deliberate departures from the book.** The book's fourth phase asks the expert for rough magnitudes, and Chapter 18 turns the diagram into numbers. This study does neither. Expert statements here stay as words: direction, order, scope, and how sure the expert is. If an expert volunteers a number, see "If the expert offers a number" below.

## Who counts as an expert

Anyone whose own work puts them close to the invitation decision. Record the role category only, never the person or the organization:

| Role category | What they usually see | What they usually do not see |
|---|---|---|
| Reviewer (recruiter, hiring manager, or team member who screens) | The applications that reach them; their own decisions | Applications removed before they look; what happened to people they declined |
| Process owner (runs the applicant tracking software or the hiring timetable) | The rules, filters, and slot counts | Why a reviewer preferred one person |
| Advisor (co-op or career staff) | Many students' applications and results across employers | The employer's reasoning; students who never come to advising |
| Recent hire who now screens | Both sides, once each | Anything beyond their own cases |

No one in these categories has been approached. This table describes vantage points, not commitments from any person or organization.

## Rules for the interviewer

1. **No real identities, ever.** Before starting, ask the expert to describe cases without names of people, employers, schools, teams, or exact dates, and to change harmless details. If a name slips out, do not write it down. Say: "I'll note that as 'the applicant'."
2. **No records.** Do not accept résumés, screenshots, emails, spreadsheets, or exports. If offered, decline.
3. **No numbers requested.** Never ask "how much," "how often," "what percent," or "how likely."
4. **Cases before rules.** Always get the case first. A rule stated without a case ("we always look at projects first") is coded as a general belief, which is weaker.
5. **Do not teach the model.** Do not show either diagram, name the two competing models, or say what other experts said until Part 8.
6. **"Not sure" is a full answer.** An arrow whose direction is honestly unknown is more useful than one produced under pressure.
7. **Notes only by default.** Notes are kept outside GitHub. Only coded, de-identified rows go into the repository, and only after the second-coder check.
8. **Stop if asked.** The expert can skip any question, end the session, or withdraw everything they said.

### If the expert offers a number

Do not probe it and do not repeat it back. Write it in the private notes as "expert offered a number." In the coded row, record only the direction and the expert's own confidence word. The number is never entered into the register.

### If the expert describes possible discrimination

If an expert says a decision turned on something unrelated to qualifications (a name, an accent, an address, age, and so on), do not probe for a rule. Code it with `statement_type = non_qualification_cue`. It is recorded as a possible pathway that the study cannot measure through interviews. It is never treated as a lever for applicants.

---

## The session

Times are guides. If time runs short, protect the reading questions in Part 2, and Parts 3, 4, and 8.

### Part 1. Opening (5 minutes)

Say, in your own words:

> "We are trying to understand how decisions about interview invitations actually get made. You know this from doing it. I won't ask for statistics. I'll ask you to walk me through a few cases, and I'll ask some odd-sounding questions about what would have changed the outcome. Please leave out names of people and employers and change small details. Afterward I'll send you a one-page picture of what I understood, and you can correct anything I got wrong."

Confirm consent according to the approved procedure. Confirm that notes will be taken.

### Part 2. Vantage point (5 minutes)

The goal is to learn what the expert can and cannot see. Every later claim is coded with this.

- "Where do you sit in the process? What has already happened to an application before you see it?"
- "Roughly what kinds of roles are we talking about?" (Category only: for example, "software co-ops at a mid-sized firm.")
- "Are there applications you never see? What happens to them, as far as you know?"
- "After you decide, do you ever find out whether you were right? About the people you invited? About the people you didn't?"

**How applications get read.** Ask every expert who reads or routes applications:

- "When do you read applications: as they come in, in batches, or only after a closing date?"
- "In what order do you go through them?"
- "Once you have enough people for the interview slots, do you keep reading the rest, or stop?"
- "Is it the same for every posting, or does it change?"

Do not ask how many go unread or what share. Ask whether it happens and how.

Code from this: `vantage`, a `review_mode` row, the `review_mode` field on every later row, and for later claims `basis` and `sees_outcome_feedback`.

> Why the reading questions matter: a reviewer can describe their own procedure reliably, and it can later be checked against system timestamps where those exist. It is the one fact that splits the two models and that an interview can come close to settling. Claims are grouped by review mode in every later analysis.

> Why this matters: a reviewer who only sees applications that passed a software filter can tell us a great deal about choosing among those, and nothing first-hand about the filter. This is the "among whom does this hold?" problem from *Living Models* Chapter 15.

### Part 3. Two or three cases, in order (20 minutes)

Ask for one case at a time. Aim for at least one **invited** case and one **not invited** case, and if the expert has seen it, one **invited but no interview happened** case.

**Opening the case**

- "Think of a specific applicant who was invited for a first interview. Without naming anyone, tell me what happened."
- "Now one who was not invited, ideally for a similar role."

**Question 1: why**

- "In this case, what was the reason they were invited?" / "…not invited?"
- If the answer is a trait word ("strong," "not a fit"): "What did you see on the page, or in the process, that told you that?"

**Question 2: what happened first**

- "Take me through it in order. What was the very first thing that happened to this application?"
- "What happened next? And then?"
- "At what point was the decision effectively made? Was anything looked at after that?"
- "Was there a point where the application could have stopped without anyone reading it?"

Write the steps as a numbered list. Do not reorder them.

### Part 4. Reversal, no-difference, and failure (15 minutes)

Stay on the same cases. These three questions are the heart of the interview.

**Question 3: the single change that might have reversed it**

- "For the applicant who was not invited: if you could change exactly one thing, and nothing else, what change would most plausibly have gotten them an invitation?"
- "For the one who was invited: what one change would most plausibly have meant no invitation?"
- Follow up every answer with these:
  - "Who controls that thing? Could the applicant have changed it within a few weeks, is it something they already have or don't, or is it on the employer's side?"
  - "Could they have been invited without that? Was it something you had to see?" (necessary)
  - "Would that one thing have been enough, with everything else as it was?" (enough by itself)
  - "Or does it only work together with something else? What else?" (only with another condition)
  - "Have you actually seen a case go the other way because of that, or is this your sense of it?"

  Record the answer to the middle three in the `sufficiency` field: `necessary`, `enough_alone`, `only_with_other`, or `neither`.

**Question 4: what would not have mattered**

- "What is something applicants put effort into that would have made no difference in this case?"
- "Is there something people assume you look at that you don't?"
- "If this same application had arrived a week later, would anything be different? A week earlier?"
- "If the résumé had been reworded to match the posting more closely, with the same facts behind it, would anything be different?"

Ask the last two every time, whatever the expert has said so far. They are the questions on which the two competing diagrams differ. Ask them neutrally and in this order.

**Question 5: when the same rule fails**

Restate the expert's reason as a rule in their own words, then:

- "When does that rule not hold? Tell me about a time it went the other way."
- "Is it different for a different kind of role, a different size of employer, or a different point in the hiring season?"
- "Is there a kind of applicant for whom this doesn't apply?"

If the expert cannot think of an exception, record "no exception offered." Do not record "always true."

### Part 5. Four checks on the story (10 minutes)

The first three checks each target one known way experts get causes wrong (*Living Models* Chapter 15). The fourth comes from the draft guide on `main`. Use the expert's own words for the things involved.

**Check A: among whom?** (hidden selection)

- "When you say [X] matters, among which applications is that true? All who applied, or the ones that reached you?"
- "Could two things look linked to you only because you see the applications that already got through?"

**Check B: does it loop back?** (feedback)

- "When an applicant gets no reply, or a rejection, do they change what they do next? What do they change?"
- "When many applicants start doing [X], does [X] still tell you anything?"
- "How fast does that happen: within one hiring season, or over years?"

**Check C: where does this belief come from?** (borrowed analogy)

- "Is that something you have watched happen in this kind of hiring, or something you believe from elsewhere: another employer, another field, something you read?"

**Check D: is it standing in for something else?** (proxy)

- "When you noticed [X], what did it tell you about the applicant? Could [X] be standing in for something else you were really reacting to?"
- "If you could have seen that other thing directly, would [X] still have mattered?"
- "Had [X] already been used to decide which applications reached you?"

Code a yes as a `proxy` row naming both things.

### Part 6. Invitation is not the same as an interview (5 minutes)

Ask these even if no "invited but no interview" case came up.

- "Once someone is invited, what has to happen before the interview actually takes place?"
- "What stops an invited applicant from completing an interview? On their side? On the employer's side?"
- "How long does it usually take from invitation to interview, in words: days, a couple of weeks, longer?"
- "Does anything that helped someone get invited also make the interview more or less likely to happen?"

Code every claim from this part with `decision_stage = completion`.

### Part 7. Sorting and confidence, in words (5 minutes)

Read back the things the expert named. For each one:

- "Is this something an applicant can change in a few weeks, something they already hold, or something the employer controls?" (If the expert says "both" or "neither," record that.)
- "How sure are you about what you told me on this one: sure, think so, or guessing?"

Do not ask for odds, percentages, ranges, or rankings by strength.

### Part 8. Read-back (5 to 10 minutes)

Before ending, say back the model in plain sentences, one per claim, in the form:

> "For [which applications], [thing] came before [thing], and you think changing it [would / would not / might] have changed [the invitation / whether the interview happened]. You have [seen this / inferred this]."

After each sentence ask: "Did I get that right?" Fix it on the spot.

Then:

- "What did I not ask about that matters?"
- "If someone drew a picture of this from what you said, what is the most likely thing they would get wrong?"

Explain what happens next: the written review in [expert-review-protocol.md](expert-review-protocol.md).

---

## After the session

1. Within two working days, code the notes into rows using [evidence-coding-template.md](evidence-coding-template.md).
2. A second person checks every row for identifying detail.
3. Build the expert's model card and send it for review.
4. Only reviewed rows change the status of any arrow in [evidence-register.md](evidence-register.md).
5. Destroy or archive the raw notes according to the approved data plan. They never go into GitHub.

## Things this guide still needs

- Human-subjects review determination. Draft consent wording is in [human-subjects-draft.md](human-subjects-draft.md). It is not submitted and not approved.
- A decision on whether sessions may be recorded. This guide assumes notes only. The draft consent script offers audio recording as something the expert can refuse. The two must be made to agree.
- A pilot with one or two people playing an expert from a fictional script, to time the session and find leading questions.
- A choice of who the second coder is.

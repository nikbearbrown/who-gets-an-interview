# Expert review protocol: checking and correcting the model

**Status:** draft v0.1.0, 2026-12-01. Not reviewed by the study leads. Not approved for use.

## Summary

Every expert sees the model that was drawn from their own interview and can correct it. Later, experts see the arrows on which the group disagrees, without names, and can hold or change their position. Corrections are logged as evidence. Disagreement is kept and reported. Nothing is averaged, and no numbers are collected.

There are three checks:

| Check | When | What the expert sees | What they can do |
|---|---|---|---|
| 1. Read-back | End of the interview | Spoken sentences, one per claim | Fix on the spot |
| 2. Model card | Within about two weeks | A one-page card of their own claims, plus a simple picture | Confirm, correct, narrow, withdraw, add |
| 3. Disputed-arrow round | After several experts are coded | The arrows where experts differ, with anonymous reasons | Hold, change, or say "it depends on…" |

The reason for the second check is that an interviewer can misunderstand. The reason for the third is that one expert may know something the others do not, and an anonymous round lets that reasoning travel without rank or personality deciding the matter (*Living Models*, Chapter 14, on Delphi and IDEA).

## Check 2: the model card

### What the card contains

One card per expert. It contains only that expert's claims, never anyone else's.

1. **Where you sit.** One sentence: what the expert sees and does not see.
2. **Your claims, one sentence each.** Each row of coded evidence becomes a plain sentence. No node codes, no jargon.
3. **A simple picture.** Boxes and arrows using the expert's own words. Dotted arrows for anything the expert marked "think so" or "guessing."
4. **What you said would not matter.** Listed separately, because "no difference" claims are easy to lose.
5. **When you said the rule fails.**
6. **Invitation and interview, separately.** Claims about getting invited are kept apart from claims about the interview taking place.
7. **What we did not record.** A line stating that no names, employers, dates, or numbers were kept.

### Sentence pattern

> "Among **[which applications]**, **[thing A]** comes before **[thing B]**. You said that changing **[A]** **[would / might / would not]** change **[B]**. You have **[seen this yourself / inferred it / heard it]**. You were **[sure / think so / guessing]**."

### Response options for each sentence

| Option | Meaning | What happens |
|---|---|---|
| **Right** | The sentence says what I meant | Row marked `confirmed` |
| **Wrong direction** | The order or direction is backwards | Row corrected; old version kept in history |
| **Too broad** | True only for some applications, roles, or times | `scope_among_whom` narrowed in the expert's words |
| **Too strong** | I am less sure than this sounds | Confidence word lowered |
| **Not what I said** | I did not mean this at all | Row marked `withdrawn` |
| **It depends on…** | True under a condition I can name | Condition recorded as a boundary claim |
| **Not sure** | I cannot say | Row marked `unresolved`; the arrow stays undirected or unknown |

Two open questions close the card:

- "What is missing from this picture?"
- "Which single sentence here are you least sure of?"

### Rules

1. **The expert's correction of their own claim always wins.** The analyst may not overrule it, only record it.
2. **A correction is new evidence, not an erasure.** It gets its own row with `statement_type = correction` and a pointer to the row it changes. The earlier wording stays in version history.
3. **Narrowing counts.** "Too broad" is the most valuable response, because it usually reveals which applications the expert actually sees.
4. **Silence is not agreement.** If a card is not returned, its rows stay `pending` and cannot change the status of any arrow.
5. **Withdrawal is complete.** An expert may withdraw one claim or all of them at any time before publication. Withdrawn rows are removed from the working register and noted in the changelog by row code only.
6. **No numbers.** The card has no field for how large or how likely.

## Check 3: the disputed-arrow round

Run this once at least four or five experts from more than one role category have returned cards. (That count is a planning guess, not a rule.)

### Steps

1. The analyst lists every arrow where returned cards disagree on existence, direction, or scope.
2. For each, the analyst writes the positions in plain words with the reasons given, without attributing any position to a person or role where the role would identify someone.
3. Each expert privately receives the list and, for each disputed arrow, picks one: **holds for the applications I see**, **does not hold for the applications I see**, **depends on…**, or **cannot say from where I sit**.
4. The expert may add one sentence of reasoning that the others should hear.
5. One further round at most, sharing the new reasons.

### How results are reported

- As positions and reasons: "Reviewers who read applications after a software filter said tailoring changes their judgment. Advisors who follow students across many employers said the timing of the application decides whether it is read at all."
- By vantage point, because disagreement between vantage points is often not a disagreement at all. Each may be right about the applications they see.
- **Never** as a vote count presented as strength of evidence, an average, a share, or a score.
- An arrow that stays disputed is drawn as disputed in both diagrams and carried into the validation plan as something to test.

### Protecting a correct minority

An expert who is alone in a position may be the only one who can see that part of the process. A lone position is never dropped. It is reported with its vantage point and its reasoning.

## What the review can and cannot do

**It can:** fix the interviewer's misunderstandings, narrow claims to the applications the expert actually sees, surface missing steps, and show where experts with different vantage points diverge.

**It cannot:** make a claim true. A confirmed claim is a confirmed report of what the expert believes. Whether the arrow exists in the world is a question for the vignette and the field study. See [validation-plan.md](validation-plan.md).

## Fictional example of a correction

This example is invented. No real expert said it.

**Sentence on the card (from fictional Expert F1, a reviewer):**

> "Among applications to the role, a résumé that names the tool the posting leads with comes before your judgment of fit. You said that adding it would change the invitation. You have seen this yourself. You were sure."

**F1's response:** *Too broad.*

> "That's true for the ones I read. That week I only got through the first batch before the interview slots were gone. I can't say it's true for the ones I never opened."

**What changes:**

- A new row is added (`E-F009` in the fictional register): `statement_type = correction`, `scope_among_whom = applications the reviewer opened`. The original row (`E-F003`) is marked `corrected` and kept.
- The claim about tailoring now covers only applications that were read. It still conflicts with Model B's strong form, which says tailoring changes nothing.
- A second new row (`E-F010`) records what the correction revealed: some eligible applications were never opened because the slots filled first. That conflicts with Model A's assumption that every eligible application is read.

Before the review, this expert looked like a clean vote for Model A. After it, the same expert has given one row against each model's strong form. The interview alone would have missed that. That is the purpose of the review.

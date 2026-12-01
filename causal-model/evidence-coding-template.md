# De-identified evidence coding template

**Status:** draft v0.2.0, 2026-12-01. Not reviewed by the study leads.

## Summary

Each thing an expert says about a case becomes one row. A row holds a short paraphrase, the two things it connects, who controls them, the applications it applies to, and how the expert knows. A row never holds a name, an employer, a date, a quotation long enough to identify someone, or a number standing for how large or how likely something is.

- Blank template: [evidence-coding-template.csv](evidence-coding-template.csv)
- Rows currently in the register (all fictional in v0.1.0): [evidence-register.csv](evidence-register.csv)
- Node names and edge codes follow the scheme on `main`: see [nodes.tsv](nodes.tsv), [edge-register.tsv](edge-register.tsv) and [code-crosswalk.md](code-crosswalk.md)

## One row is one claim

Split compound statements. "They applied late and the résumé was generic" is two rows.

A "claim" is any of these:

| `statement_type` | What it captures | Guide question |
|---|---|---|
| `reason` | Why the applicant was or was not invited | 1 |
| `sequence` | One thing came before another | 2 |
| `gate` | A step where the application could stop without being read or judged | 2 |
| `reversal` | A single change the expert thinks might have reversed the outcome | 3 |
| `no_difference` | Something the expert says would not have mattered | 4 |
| `boundary` | A condition under which the expert's rule fails | 5 |
| `feedback` | An outcome that changes later behavior or the meaning of a signal | Check B |
| `completion_step` | Something between invitation and the interview taking place | Part 6 |
| `non_qualification_cue` | A possible decision basis unrelated to qualifications | See guide |
| `correction` | The expert's change to an earlier row | Review |
| `proxy` | The expert says a detail may stand in for something else they were really reacting to | Part 4 |
| `review_mode` | How and when applications are read, and whether reading stops once slots are filled | Part 2 |
| `general_belief` | A rule stated without any case behind it | Any |

## Fields

| Field | Allowed values | Notes |
|---|---|---|
| `evidence_id` | `E-0001`, … Fictional rows use `E-F001`, … | Never reused |
| `register_version` | e.g. `0.1.0` | Version in which the row first appeared |
| `fictional` | `TRUE` / `FALSE` | `TRUE` rows never change an arrow's status |
| `source_type` | `expert_interview`, `expert_review`, `disputed_round`, `public_source`, `vignette`, `field` | |
| `expert_code` | `X01`, … Fictional: `F1`, … | The key linking codes to people is kept outside GitHub |
| `vantage` | `reviewer`, `process_owner`, `advisor`, `recent_hire_screener`, `other` | Role category only |
| `session_code` | `S01`, … | No dates |
| `case_code` | `C01`, … | One per case the expert described |
| `decision_stage` | `invitation`, `completion` | Being invited and completing an interview are coded separately, always |
| `statement_type` | See table above | |
| `paraphrase` | Free text, 40 words at most | Analyst's words. No names, employers, schools, teams, products, places, dates, or numbers |
| `from_node` | Node name from [nodes.tsv](nodes.tsv), or `NEW:` plus a short label | The thing that comes first |
| `to_node` | Node name, or `NEW:` plus a short label | The thing it bears on |
| `from_node_class` | `applicant_changeable`, `held_credential`, `employer_controlled`, `context`, `intermediate`, `intervention`, `unsure` | The **expert's** sorting from Part 7. If the analyst disagrees, say so in `notes`; do not overwrite |
| `claimed_relation` | `precedes`, `raises`, `lowers`, `blocks`, `no_difference`, `depends`, `undirected` | Words only. `blocks` means a gate: failing it ends the application |
| `sufficiency` | `necessary`, `enough_alone`, `only_with_other`, `neither`, `not_asked` | For a reason or reversal: could the outcome have happened without this thing; would this thing alone have been enough; or does it work only together with something else. Words only |
| `scope_among_whom` | Free text, short | The applications the claim is about, in the expert's terms. For example, "applications that reached a human reviewer" |
| `review_mode` | `as_arrive`, `batches`, `after_deadline`, `mixed`, `unknown` | How applications were read in the case the row is about, as the expert describes it. Lets claims be grouped by review mode |
| `basis` | `own_decision`, `watched_others`, `inferred`, `heard`, `analogy` | From Check C |
| `sees_outcome_feedback` | `yes`, `partly`, `no` | Does the expert ever learn whether this belief was right? From Part 2 |
| `expert_confidence` | `sure`, `think_so`, `guessing` | The expert's word, from Part 7 |
| `bears_on_arrow` | Edge code (F04, F20, …) or open-question code (OQ1, …) from [evidence-register.md](evidence-register.md), or `NEW` | |
| `reading_for_model_a` | `fits`, `conflicts`, `silent` | Does the claim fit what Model A draws? |
| `reading_for_model_b` | `fits`, `conflicts`, `silent` | Same for Model B. A claim can fit both |
| `review_status` | `pending`, `confirmed`, `corrected`, `withdrawn`, `unresolved` | From the model card |
| `corrects_row` | An `evidence_id`, or blank | Only for `correction` rows |
| `deid_checked` | `yes` / `no` | Set by the second coder, not the first |
| `notes` | Free text, short | No identifying detail here either |

### Fields that deliberately do not exist

There is no field for an effect size, a probability, an odds, a percentage, a rank by strength, a score, or a weight. `sufficiency` and `review_mode` take words from a fixed list and nothing else. There is no field for an applicant's grades, school, employer, nationality, or any personal characteristic. If a statement cannot be coded without one of these, it is not coded.

## De-identification checklist

The first coder applies it. The second coder repeats it and sets `deid_checked`.

- [ ] No name of any person, employer, school, team, product, or place.
- [ ] No date, term, or season that could locate the case. ("Early in the hiring period" is fine.)
- [ ] No job title specific enough to identify a posting. Use a category ("data co-op").
- [ ] No number: no grade, count, salary, percentage, or duration given as a figure.
- [ ] No rare combination of details that would let a colleague recognize the case. If in doubt, blur one detail or drop the row.
- [ ] No verbatim quotation longer than a few ordinary words.
- [ ] No detail about a personal characteristic of an applicant.
- [ ] The paraphrase is the analyst's wording, not the expert's phrasing.
- [ ] The row would be harmless if the expert's employer read it.

If any box cannot be ticked, the row does not go into GitHub.

## What never goes into the repository

Raw notes, recordings, transcripts, consent forms, the key linking expert codes to people, any document an expert supplied, student records, employer cases, and private correspondence. The repository holds only rows that passed the checklist, and in v0.1.0 it holds only fictional rows.

## Coding conventions

1. **Code what was said, not what you think is true.** Whether a claim fits a model goes in the two `reading_for` fields, not into the paraphrase.
2. **Keep "no difference" claims.** They are as informative as reasons, and they are what a vignette can test most directly.
3. **Scope is not optional.** A row with an empty `scope_among_whom` is returned to the coder. Most disagreements between experts turn out to be differences of scope.
4. **A reversal claim is not a recommendation.** "Applying earlier might have reversed it" describes one expert's view of one case. It is not advice and not a rule.
5. **Classes belong to the thing, as the expert sorted it.** The same thing can be sorted differently by different experts (for example, a referral: something the applicant arranged, or something they already had). Record each expert's sorting; the disagreement is data.
6. **New things get `NEW:`.** Do not squeeze a statement into an existing node. New nodes are reviewed when the register version changes.

## A fictional worked row

Invented for illustration. No real expert said it.

| Field | Value |
|---|---|
| `evidence_id` | `E-F003` |
| `fictional` | `TRUE` |
| `vantage` | `reviewer` |
| `decision_stage` | `invitation` |
| `statement_type` | `reversal` |
| `paraphrase` | FICTIONAL. Expert thinks the applicant would have been invited had the résumé named the tool the posting led with; the applicant had used it. |
| `from_node` | `tailoring` |
| `to_node` | `judged_fit` |
| `from_node_class` | `applicant_changeable` |
| `claimed_relation` | `raises` |
| `sufficiency` | `not_asked` |
| `scope_among_whom` | all applications to the posting |
| `review_mode` | `as_arrive` |
| `basis` | `own_decision` |
| `sees_outcome_feedback` | `no` |
| `expert_confidence` | `sure` |
| `bears_on_arrow` | `F20` |
| `reading_for_model_a` | `fits` |
| `reading_for_model_b` | `conflicts` |
| `review_status` | `corrected` (the expert later narrowed the scope; see row `E-F009`) |

Note what the row does not say: how much more likely the invitation would have been. The expert was not asked, and there is nowhere to put the answer.

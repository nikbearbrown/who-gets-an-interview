# Codebook for `instruments/evidence-coding-template.csv`

**Status:** DRAFT v0.1, 2026-12-01. IRB approval pending. The rows in the template whose ids start with `FICT-` are **FICTIONAL examples** written to show the coding. They are not data.

**Unit of coding:** one row = **one factor** the expert mentions **within one incident** at **one stage**. An incident usually produces several rows, ordered by `sequence_position`.

**Never put into any row:** names, organisations, unusual job titles, schools, exact dates, quoted emails or documents, or protected characteristics of a specific applicant. **Never** put a number that expresses how likely, how strong, how often or how important something is. (Story details such as "two days before" are fine.)

## 1. Fields

| Field | Allowed values / format | Notes |
|---|---|---|
| `row_id` | `R0001`… (real) / `FICT-R001`… (fictional) | Unique per row |
| `incident_id` | `INC-<interview>-<n>` / `FICT-INC-…` | One critical incident |
| `interview_id` | de-identified expert code, e.g. `EXP-07` / `F-EXP-01 (FICTIONAL)` | The key linking codes to identities is kept outside GitHub, per IRB |
| `coder_id` | coder code | Two coders per incident (see §3) |
| `register_version` | e.g. `0.1` | Register version the row was coded against |
| `stage` | `screen_to_invite` \| `invite_to_completion` | **Never mix.** A factor relevant to both stages gets two rows |
| `incident_outcome` | `invited` \| `not_invited` \| `invited_completed` \| `invited_not_completed` \| `pending` \| `withdrawn` \| `declined` \| `unknown` | Outcome of this incident. Following `data/README.md`, **no response or no visible update is `unknown` or `pending`, never `not_invited`** |
| `sequence_position` | integer 1, 2, 3… | **Order** in the incident's timeline ("what happened first"). This is an ordinal position, not a score |
| `factor_id` | a node id from `methods/paper-2-model-edges.yaml` (e.g. `S_TIME`), or `NEW:<short_name>` | `NEW:` factors go to the design team for possible addition at the next register version |
| `factor_text_deidentified` | short paraphrase | Expert's meaning in de-identified words |
| `factor_category` | `applicant_changeable_signal` \| `held_credential` \| `employer_controlled_constraint` \| `process_or_timing` \| `unknown` | Coder's category, using the decision rules in §2. If the expert sorted it differently in the card sort, say so in `notes` |
| `direction_claimed` | `helped` \| `hurt` \| `gate_opened` \| `gate_blocked` \| `no_effect` \| `unclear` | Direction only. `gate_*` = the factor decided whether the application went on at all |
| `counterfactual_stated` | `yes` \| `no` | Did the expert name a single change that would have reversed the outcome? |
| `counterfactual_text` | paraphrase | The single change, in de-identified words |
| `null_factors` | paraphrase; separate several with `;` | What the expert said **would not** have mattered |
| `boundary_condition` | paraphrase | When the expert says the same reasoning would fail |
| `expert_confidence_verbatim` | the expert's own words, in quotes | **Never** convert to a number or a scale. If the expert volunteered a number, quote it verbatim and add `volunteered_number` to `bias_flags` |
| `evidence_basis` | `direct_observation` \| `reported_policy` \| `inference` \| `hypothetical` \| `heard_secondhand` \| `analogy_other_domain` | How the expert knows it. The first four are the labels in `instruments/hiring-expert-guide.md`; the last two add *Living Models* Ch 15's domain-matching check |
| `bias_flags` | any of `selection_probe_used`, `feedback_probe_used`, `domain_probe_used`, `hindsight_probe_used`, `contrast_probe_used`, `volunteered_number`, `none` (separate with `;`) | Which probes from the interviewer guide §8 fired for this row |
| `linked_arrow_ids` | arrow ids from the register, separated by `;` | Arrows this row supports, contradicts or bounds. Direction of support goes in `notes` |
| `source_type` | `expert_interview` \| `member_check` \| `vignette_debrief` \| `FICTIONAL_example` | `public` literature goes in the register, not here |
| `deid_check` | `pending` \| `passed` \| `failed` | Row may not leave the interviewer's machine until `passed` |
| `deid_checker_id` | checker code | Must differ from `coder_id` |
| `review_status` | `draft` \| `second_coded` \| `agreed` \| `disputed` \| `expert_corrected` \| `retired` | See §3 and the member-check protocol |
| `notes` | free text, de-identified | Include "supports"/"contradicts"/"bounds" for each linked arrow, and any disagreement between expert and coder about the category |

## 2. Category decision rules (the three-way separation)

Ask, in order:

1. **Could the student have changed it within the 8-week window, by their own action?** If yes, `applicant_changeable_signal`. Examples: tailoring, which postings, how many, how soon, follow-up, how quickly they answer an invitation.
2. **Was it already fixed on the student's record or person before the window?** If yes, `held_credential`. Examples: program, year, past co-ops, GPA, work-authorisation status, and characteristics a screener may infer from a name. *A held characteristic is never recoded as a signal because a student "could have hidden it". The study does not treat concealment as a lever.*
3. **Was it decided by the employer, its staff or its systems?** If yes, `employer_controlled_constraint`. Examples: filters, sponsorship policy, requisitions, review calendar, slate size, referral preferences, interviewer capacity.
4. **Otherwise** (an interaction, a latent state such as "was it opened", or a calendar effect nobody owns), `process_or_timing`.
5. **The expert and coder cannot tell:** `unknown`.

Interactions (for example work authorisation × sponsorship policy) get **one row per factor**, cross-referenced in `notes`.

## 3. Coding procedure and agreement

- Two coders code each incident independently, then meet. `review_status` moves from `draft` to `second_coded` to `agreed` or `disputed`.
- Coder disagreement is resolved by discussion. Unresolved items stay `disputed` and are raised at the member check. Agreement between coders may be summarised descriptively (for example, how many rows needed discussion) as a **quality check on the codebook**. It is never a weight on any factor.
- Codes may be counted only to describe **coverage**: which arrows have *any* supporting or contradicting incident. Counts of incidents must **not** be reported as how common or how important a factor is. Experts chose memorable incidents, not a sample.

## 4. De-identification check (second person, before any row is shared)

Tick each item; any failure means `deid_check = failed`, the row is rewritten, and it is re-checked.
- [ ] No personal names (applicant, colleague, expert) and no initials.
- [ ] No organisation, team, client, school or location smaller than a broad region.
- [ ] No unusual job title, award, club or project that could single out a person.
- [ ] No exact dates; relative timing only.
- [ ] No quoted text from emails, résumés, postings or internal documents.
- [ ] No protected characteristic attached to a specific applicant.
- [ ] Combination check: could someone who knows the employer identify the applicant from the row *as a whole*? If yes, generalise further.

## 5. Where rows live

FICTIONAL example rows may live in GitHub. **Real rows never go to GitHub.** After IRB approval they will be stored in `[IRB: approved secure storage]`. Only the register (arrow statuses, de-identified ids, and the version log) is shared.

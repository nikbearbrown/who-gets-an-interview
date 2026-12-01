# Code crosswalk

**Date:** 2026-12-01. Register version 0.2.0 and later.

## Summary

This folder first used its own letter codes: S, H, E, C, M, Y, Z, U and L for things, and K, A, B and D for arrows. It now uses the scheme already on `main` in `examples/fictional-edge-register.tsv`: snake_case node names, and edge codes F01, F02, and so on, one "from" and one "to" per edge.

This file is the record of that change. Both tables are generated from [nodes.tsv](nodes.tsv) and [edge-register.tsv](edge-register.tsv).

Five things did not map cleanly and are flagged below instead of being forced.

## What did not map

| Item | Side | What was done |
|---|---|---|
| `evidence_line_placement`, `evidence_noticed` (nodes in `main`'s F01 and F02) | On `main` only at the time of the recode | Kept under their own names. This branch had no node for *where on the page* evidence sits or for *whether the reviewer noticed it*. Its nearest things were `tailoring` (wording) and `read_by_person` (the application was opened at all), and neither is the same. Not merged. `evidence_noticed` is adopted as a node when the diagrams are extended with a presentation layer (see the additions table at the end of this file). |
| F03 `prior_relevant_experience` → `invite` | On `main` only, as a direct edge | This branch draws the same idea in two steps: F11 `prior_relevant_experience` → `judged_fit`, then F13 `judged_fit` → `invite`. F03 is kept as written on `main`. The two are not merged because F03 is a "rival path" in a specific fictional example, and F11 is a general arrow. |
| Old A4, "every eligible application is read" | This branch only | Not an edge. It is the *absence* of edges F25 to F30 in Model A. Recorded as a stated assumption in `causal-diagrams.md`. |
| Old D5, D7, D11, D12 (bar or rank; two loops; competition between students) | This branch only | Not single arrows, so they do not fit one-from, one-to. Kept as open questions OQ1 to OQ4. `main` has no counterpart. |
| Old D13, "what does the help change" | This branch only | Not a separate arrow. Now expressed by the `disputed` status of F22, F23 (content) and F31, F32, F33 (search behavior). |

Two node names were taken directly from `main` because the meaning matched: `prior_relevant_experience` (was H2) and `invite` (was Y1).

Status words were not unified. `main` uses `fictional_hypothesis` and `fictional_rival_path` for its example edges. This branch uses `assumed`, `disputed` and `unknown` for edges that are proposals, not examples. Both sets are listed in [evidence-register.md](evidence-register.md).

## Things

<!-- BEGIN:xwalk-nodes -->
| Old code | Node name now | Note |
|---|---|---|
| S1 | `posting_choice` |  |
| S2 | `application_count` |  |
| S3 | `application_timing` |  |
| S4 | `tailoring` |  |
| S5 | `clarity_and_format` |  |
| S6 | `referral_or_contact` |  |
| S7 | `scheduling_response` |  |
| H1 | `program_level_year` |  |
| H2 | `prior_relevant_experience` | Name taken from `main` |
| H3 | `skills_held` |  |
| H4 | `grades` |  |
| H5 | `work_authorization` |  |
| E1 | `eligibility_rules` |  |
| E2 | `screening_process` |  |
| E3 | `interview_slots` |  |
| E4 | `internal_pipeline` |  |
| E5 | `scheduling_and_requisition` |  |
| C1 | `applicant_pool` |  |
| M1 | `passes_eligibility` |  |
| M2 | `read_by_person` |  |
| M3 | `judged_fit` |  |
| Y1 | `invite` | Name taken from `main` |
| Y2 | `interview_completed` |  |
| Z | `help_offered` |  |
| U | `help_used` |  |
| L | `unmeasured_traits` |  |
| (in D9) | `non_qualification_cues` | Was described inside D9, with no node code. No counterpart on `main` |
| (main) | `evidence_line_placement` | On `main` only. No counterpart in this branch's models at this step |
| (main) | `evidence_noticed` | Name taken from `main` |
| (new 0.3.0) | `evidence_created` | Added after the recode. No old code |
| (new 0.3.0) | `evidence_presentation` | Added after the recode. No old code |
| (new 0.3.0) | `networking_activity` | Added after the recode. No old code |
| (new 0.3.0) | `queue_position` | Added after the recode. No old code |
<!-- END:xwalk-nodes -->

## Arrows

Old compound arrows were split into one edge per pair. Where an old code appears on several lines, that is why. Where a line lists two old codes, both referred to the same arrow.

<!-- BEGIN:xwalk-edges -->
| Old code | Edge now | From → To | Models |
|---|---|---|---|
| (main F01) | F01 | `evidence_line_placement` → `evidence_noticed` | main_example |
| (main F02) | F02 | `evidence_noticed` → `invite` | main_example |
| (main F03) | F03 | `prior_relevant_experience` → `invite` | main_example |
| K1 | F04 | `program_level_year` → `passes_eligibility` | both |
| K1 | F05 | `grades` → `passes_eligibility` | both |
| K1 | F06 | `work_authorization` → `passes_eligibility` | both |
| K1 | F07 | `eligibility_rules` → `passes_eligibility` | both |
| K2 | F08 | `posting_choice` → `passes_eligibility` | both |
| K3 | F09 | `passes_eligibility` → `read_by_person` | both |
| K4 | F10 | `read_by_person` → `judged_fit` | both |
| K5 | F11 | `prior_relevant_experience` → `judged_fit` | both |
| K5 | F12 | `skills_held` → `judged_fit` | both |
| K6 | F13 | `judged_fit` → `invite` | both |
| K7 | F14 | `interview_slots` → `invite` | both |
| K9 | F15 | `invite` → `interview_completed` | both |
| K10 | F16 | `application_count` → `interview_completed` | both |
| K11 | F17 | `scheduling_response` → `interview_completed` | both |
| K12 | F18 | `scheduling_and_requisition` → `interview_completed` | both |
| K13 | F19 | `help_offered` → `help_used` | both |
| A1; D1 | F20 | `tailoring` → `judged_fit` | A |
| A2 | F21 | `clarity_and_format` → `judged_fit` | A |
| A3; D13 | F22 | `help_used` → `tailoring` | A |
| A3; D13 | F23 | `help_used` → `clarity_and_format` | A |
| K8 | F24 | `applicant_pool` → `invite` | A |
| B1; D2 | F25 | `application_timing` → `read_by_person` | B |
| B2 | F26 | `referral_or_contact` → `read_by_person` | B |
| B3 | F27 | `screening_process` → `read_by_person` | B |
| B4 | F28 | `interview_slots` → `read_by_person` | B |
| B5 | F29 | `internal_pipeline` → `read_by_person` | B |
| B6; K8 | F30 | `applicant_pool` → `read_by_person` | B |
| B7; D13 | F31 | `help_used` → `posting_choice` | B |
| B7; D13 | F32 | `help_used` → `application_count` | B |
| B7; D13 | F33 | `help_used` → `application_timing` | B |
| D3 | F34 | `clarity_and_format` → `passes_eligibility` | neither |
| D4 | F35 | `help_used` → `judged_fit` | neither |
| D6 | F36 | `referral_or_contact` → `judged_fit` | neither |
| D8 | F37 | `unmeasured_traits` → `help_used` | neither |
| D8 | F38 | `unmeasured_traits` → `interview_completed` | neither |
| D9 | F39 | `non_qualification_cues` → `judged_fit` | neither |
| D10 | F40 | `help_used` → `scheduling_response` | neither |
| (new 0.3.0) | F41 | `evidence_created` → `prior_relevant_experience` | both |
| (new 0.3.0) | F42 | `evidence_created` → `skills_held` | both |
| (new 0.3.0) | F43 | `prior_relevant_experience` → `evidence_presentation` | both |
| (new 0.3.0) | F44 | `help_used` → `evidence_presentation` | both |
| (new 0.3.0) | F45 | `evidence_presentation` → `evidence_noticed` | A |
| (new 0.3.0) | F46 | `read_by_person` → `evidence_noticed` | A |
| (new 0.3.0) | F47 | `evidence_noticed` → `judged_fit` | A |
| (new 0.3.0) | F48 | `networking_activity` → `referral_or_contact` | both |
| (new 0.3.0) | F49 | `application_timing` → `queue_position` | both |
| (new 0.3.0) | F50 | `screening_process` → `queue_position` | both |
| (new 0.3.0) | F51 | `queue_position` → `read_by_person` | B |
<!-- END:xwalk-edges -->

## Old codes with no edge

| Old code | Now |
|---|---|
| A4 | Stated assumption of Model A (no edge) |
| D5 | OQ1 |
| D7 | OQ2 |
| D11 | OQ3 |
| D12 | OQ4 |
| D13 | Status of F22, F23, F31, F32, F33 |

## Additions after the recode

Nodes and edges added after version 0.2.0 have no old code. They are listed here as they are added.

| Version | Added | Note |
|---|---|---|
| 0.3.0 | Nodes `evidence_created`, `evidence_presentation`, `networking_activity`, `queue_position` | No old code and no counterpart on `main` |
| 0.3.0 | Node `evidence_noticed` brought into Model A | Name and meaning from `main` (F01, F02) |
| 0.3.0 | Edges F41 to F51 | All `hypothetical`. F45 (`evidence_presentation` → `evidence_noticed`) is the general form of `main`'s F01 (`evidence_line_placement` → `evidence_noticed`). F47 (`evidence_noticed` → `judged_fit`) and F13 (`judged_fit` → `invite`) together cover `main`'s F02 (`evidence_noticed` → `invite`) in two steps. Neither pair is merged |

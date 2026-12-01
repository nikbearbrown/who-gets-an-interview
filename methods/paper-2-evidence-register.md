# Evidence register (versioned)

**Register version:** v0.1 (2026-12-01). **Status:** DRAFT design artifact. **No real interviews have been conducted. IRB approval is pending.**

This register links every arrow in [`methods/paper-2-causal-models.md`](paper-2-causal-models.md) to the evidence items behind it, the arrow's status, and who disputed it. It follows *Living Models* Ch 17, Concept 4 (`chapters/17-resolving-the-graph.md`, "Version Control", "Auditability"): every structural commitment must trace to specific evidence, a person or process, and a date, and a change is never just "updated graph".

**Machine-readable source:** [`methods/paper-2-model-edges.yaml`](paper-2-model-edges.yaml). The tables below are generated from it (`python3 methods/tools/render_paper2_models.py`, run from the repo root). Edit the YAML, re-render, bump the version and add a changelog line, all in the same commit.

## Rules for this register

1. **No numbers attached to arrows.** No effect sizes, probabilities, weights, thresholds, scores or screening rules. A public study is cited only for *whether* and *in which direction* an arrow exists in its own setting. Its magnitudes are deliberately **not transcribed**, so they cannot be borrowed as if they applied to co-op hiring.
2. **Only two evidence types are allowed in GitHub:** `public` (a published, citable source; verified to exist) and `FICTIONAL` (written by the design team, ids `EV-F…`, `F-EXP-…`, `FICT-…`). Once IRB approval and a data agreement exist, real interview evidence will be stored **outside GitHub**. The register will then carry only a de-identified incident id and the coded fields from [`instruments/evidence-coding-template.csv`](../instruments/evidence-coding-template.csv), never quotes that could identify a person, student or employer.
3. **Disagreement is data.** An arrow that one source supports and another rejects becomes `disputed`. Both sides stay in the record with who said what (FICTIONAL or public only). Arrows are not deleted because one expert rejects them; they are retired only with a changelog entry giving the reason.
4. **Status, not strength.** Status vocabulary: `design`, `supported-by-interview`, `supported-by-public-literature`, `disputed`, `unknown` (definitions in the YAML). In v0.1, every `supported-by-interview` status is **(FICTIONAL)**.
5. **Versioning.** Use semantic-style versions. A minor bump (v0.1 to v0.2) is any change of arrow status, any added or retired arrow or node, or any expert correction from a member check. A patch bump (v0.1.1) is a wording or evidence-reference fix with no status change. A major bump (v1.0) is the first version that contains real, IRB-approved, member-checked interview evidence.

## Mapping to the scaffold's evidence levels

`methods/paper-2-living-models.md` distinguishes **proposed**, **supported in vignette**, **supported in field** and **not identified**. `examples/fictional-edge-register.tsv` uses `fictional_hypothesis` / `fictional_rival_path`. This register's statuses map onto them as follows:

| This register | Scaffold evidence level | Note |
|---|---|---|
| `unknown` | proposed | No evidence yet |
| `supported-by-interview` | proposed (expert-reported) | Experts reported the mechanism. **This does not establish an effect** |
| `supported-by-public-literature` | proposed (shown elsewhere) | Exists in another setting; transport not shown |
| `disputed` | proposed, contested | Both sides kept |
| *(future)* `supported-in-vignette` | supported in vignette | Stated judgments only |
| *(future)* `consistent-with-field` | supported in field, **offer level only** | The field test supports the offer, never a single arrow |
| *(any)* + identification note | not identified | Recorded in `note` when no planned tier can identify the arrow (e.g. `P_REV`) |
| *(FICTIONAL)* suffix | `fictional_hypothesis` / `fictional_rival_path` | All v0.1 interview-based statuses |

## Changelog

| Version | Date | Change | By | Evidence |
|---|---|---|---|---|
| v0.1 | 2026-12-01 | Initial design draft: 26 nodes, Model A (19 arrows), Model B (26 arrows), 2 feedback loops. Statuses set from public literature and **FICTIONAL** mock incidents only, to show the mechanics. | design team (draft by Grok Bot for Nik Bear Brown) | EV-L01–L06, EV-L09; EV-F01–F05 (FICTIONAL) |

*Illustration only (not applied): how a member-check correction would be logged.*

| Version | Date | Change | By | Evidence |
|---|---|---|---|---|
| v0.2 *(EXAMPLE, FICTIONAL)* | YYYY-MM-DD | B14 `S_FOLLOW → P_REV` changed `unknown → disputed`. Boundary recorded: "organisations that route follow-ups to a shared inbox". Arrow kept because F-EXP-01 proposed it. | facilitator + F-EXP-03 at member check MC-F-01 | EV-F05 |

(In the current YAML, B14 is already shown as `disputed` so that the diagram displays one disputed arrow from a member check. The changelog row above shows how that change would have been recorded.)

## Arrows: Model A (signal and fit)

<!-- BEGIN:arrowsA -->
| Arrow | From → To | Status | Evidence items | Disputed by / note |
|---|---|---|---|---|
| A01 | `T` → `U` | design | — | Offer is randomised; uptake is chosen by the student. |
| A02 | `U` → `S_TAIL` | unknown | — | Central Model-A mechanism: help improves tailoring. |
| A03 | `U` → `S_EVID` | unknown | — | — |
| A04 | `U` → `S_TARG` | supported-by-public-literature | EV-L05 | An online advice tool changed which occupations job seekers targeted (different population: UK job seekers, not co-op students). |
| A05 | `S_TAIL` → `P_PASS` | disputed | EV-F02, EV-F04 | F-EXP-02 (FICTIONAL): 'our filters only check authorisation and graduation date' Keyword matching may or may not matter at the knock-out stage. |
| A06 | `E_ATS` → `P_PASS` | supported-by-interview (FICTIONAL) | EV-F02 | — |
| A07 | `C_AUTH` → `P_PASS` | supported-by-interview (FICTIONAL) | EV-F02 | — |
| A08 | `S_TAIL` → `P_FIT` | supported-by-interview (FICTIONAL) | EV-F01 | — |
| A09 | `S_EVID` → `P_FIT` | supported-by-interview (FICTIONAL) | EV-F01 | — |
| A10 | `C_PROG` → `P_FIT` | supported-by-public-literature | EV-L04 | Credential type changed callbacks in an audit study (different population). |
| A11 | `C_EXP` → `P_FIT` | supported-by-public-literature | EV-L03, EV-F01 | Work history on the résumé changed callbacks in an audit study (unemployment spells; different population). |
| A12 | `C_PERC` → `P_FIT` | disputed | EV-L01, EV-L02, EV-L09 | F-EXP-01 (FICTIONAL): 'names play no part here'. Public audit studies show callback gaps by name in other settings; introspective denial is not evidence of absence (EV-L09). Kept in the model; NOT a factor applicants should be asked to change. |
| A13 | `S_TARG` → `P_FIT` | unknown | — | — |
| A14 | `S_FOLLOW` → `P_FIT` | unknown | — | — |
| A15 | `P_PASS` → `O_INV` | supported-by-interview (FICTIONAL) | EV-F02 | Necessary gate in this model. |
| A16 | `P_FIT` → `O_INV` | supported-by-interview (FICTIONAL) | EV-F01 | — |
| A17 | `O_INV` → `O_CMP` | design | — | Completion requires an invitation. |
| A18 | `S_SCHED` → `O_CMP` | supported-by-interview (FICTIONAL) | EV-F03 | — |
| A19 | `E_INTV` → `O_CMP` | unknown | — | — |
<!-- END:arrowsA -->

## Arrows: Model B (constraint and pipeline)

<!-- BEGIN:arrowsB -->
| Arrow | From → To | Status | Evidence items | Disputed by / note |
|---|---|---|---|---|
| B01 | `T` → `U` | design | — | — |
| B02 | `U` → `S_VOL` | unknown | — | Central Model-B mechanism: help raises volume. |
| B03 | `U` → `S_TIME` | unknown | — | Central Model-B mechanism: help speeds applications. |
| B04 | `E_ATS` → `P_PASS` | supported-by-interview (FICTIONAL) | EV-F02 | — |
| B05 | `C_AUTH` → `P_PASS` | supported-by-interview (FICTIONAL) | EV-F02 | — |
| B06 | `E_SPON` → `P_PASS` | supported-by-interview (FICTIONAL) | EV-F02 | Interacts with C_AUTH; neither is changeable by the student. |
| B07 | `C_PROG` → `P_PASS` | unknown | — | e.g. a required major field. |
| B08 | `P_PASS` → `P_REV` | supported-by-interview (FICTIONAL) | EV-F04 | — |
| B09 | `E_REQ` → `P_REV` | unknown | — | — |
| B10 | `E_CAL` → `P_REV` | supported-by-interview (FICTIONAL) | EV-F04 | — |
| B11 | `E_LOAD` → `P_REV` | supported-by-interview (FICTIONAL) | EV-F04 | — |
| B12 | `S_TIME` → `P_REV` | supported-by-interview (FICTIONAL) | EV-F04 | 'We stopped reading once the slate was full' (FICTIONAL). Boundary: fails for low-volume postings. |
| B13 | `E_PIPE` → `P_REV` | unknown | — | — |
| B14 | `S_FOLLOW` → `P_REV` | disputed | EV-F05 | F-EXP-03 (FICTIONAL) at member check: 'follow-ups go to a shared inbox nobody reads' Illustrates an expert correction; see causal-models.md §6. |
| B15 | `S_VOL` → `O_INV` | unknown | — | More applications = more chances of being reviewed somewhere. Says nothing about any one application. |
| B16 | `S_VOL` → `E_LOAD` | supported-by-public-literature | EV-L06 | Interference: treated students' extra applications add to the queue other applicants face (displacement shown for job-search assistance in another setting). |
| B17 | `P_REV` → `O_INV` | supported-by-interview (FICTIONAL) | EV-F04 | Necessary gate in this model. |
| B18 | `C_EXP` → `O_INV` | supported-by-public-literature | EV-L03 | — |
| B19 | `C_PERC` → `O_INV` | supported-by-public-literature | EV-L01, EV-L02 | Same contested arrow as A12; Model B places it at the invite decision. |
| B20 | `S_TAIL` → `O_INV` | disputed | EV-F01, EV-F04 | F-EXP-01 vs F-EXP-02 (both FICTIONAL) disagree on whether content matters once reviewed |
| B21 | `O_INV` → `O_CMP` | design | — | — |
| B22 | `E_REQ` → `O_CMP` | supported-by-interview (FICTIONAL) | EV-F03 | Requisition frozen after invitation. |
| B23 | `E_INTV` → `O_CMP` | unknown | — | — |
| B24 | `S_SCHED` → `O_CMP` | supported-by-interview (FICTIONAL) | EV-F03 | — |
| B25 | `O_INV` → `P_COMP` | unknown | — | More invitations elsewhere -> more chance of a competing offer. |
| B26 | `P_COMP` → `O_CMP` | unknown | — | Student withdraws before the interview happens. |
<!-- END:arrowsB -->

## Feedback loops (time-indexed, not drawn)

| Id | Models | Path | Status | Note |
|---|---|---|---|---|
| FB1 | A, B | silence or rejection in weeks 1–4 → fewer or later applications in weeks 5–8 | unknown | Closes inside the 8-week window, so it matters for the field test (*Living Models* Ch 15, "Feedback-Loop Simplification"). |
| FB2 | B | market-wide AI-assisted applications → employers tighten filters or lean on referrals | unknown | Structural-drift risk (*Living Models* Ch 20, Concept 1). A re-elicitation trigger (see validation plan). |

## Evidence items

<!-- BEGIN:evidence -->
| Item | Type | Source | What it shows (no magnitudes transcribed) |
|---|---|---|---|
| EV-L01 | public | Bertrand & Mullainathan (2004), AER 94(4):991–1013, doi:10.1257/0002828042002561 | Matched fictitious résumés with different name-implied race received different callback rates (Boston and Chicago ads). |
| EV-L02 | public | Quillian, Pager, Hexel & Midtbøen (2017), PNAS 114(41):10870–10875, doi:10.1073/pnas.1706255114 | Meta-analysis of US field experiments: callback gaps by race persisted over time. |
| EV-L03 | public | Kroft, Lange & Notowidigdo (2013), QJE 128(3):1123–1167, doi:10.1093/qje/qjt015 | Callbacks varied with the unemployment spell shown on fictitious résumés. |
| EV-L04 | public | Deming, Yuchtman, Abulafi, Goldin & Katz (2016), AER 106(3):778–806, doi:10.1257/aer.20141757 | Callbacks varied with the type of institution on the credential. |
| EV-L05 | public | Belot, Kircher & Muller (2019), REStud 86(4):1411–1447, doi:10.1093/restud/rdy059 | An online advice tool suggesting broader occupations changed job seekers' search breadth; the paper reports effects on job interviews. |
| EV-L06 | public | Crépon, Duflo, Gurgand, Rathelot & Zamora (2013), QJE 128(2):531–580, doi:10.1093/qje/qjt001 | Job-search assistance had displacement effects on untreated job seekers in the same labour markets. |
| EV-L09 | public | Nisbett & Wilson (1977), Psychological Review 84(3):231–259, doi:10.1037/0033-295X.84.3.231 | People's verbal reports about what influenced their judgments can be inaccurate. |
| EV-F01 | FICTIONAL | FICT-INC-001 / F-EXP-01 | Invited applicant: screener cites a described class project matching the posting. |
| EV-F02 | FICTIONAL | FICT-INC-002 / F-EXP-02 | Not invited: auto-rejected on an authorisation question before any human saw it. |
| EV-F03 | FICTIONAL | FICT-INC-003 and FICT-INC-004 / F-EXP-02 | Invited but not completed: (003) requisition frozen before the interview; (004) applicant answered the scheduling email after slots were filled. |
| EV-F04 | FICTIONAL | Worked example, Acme Widgets Lab (FICTIONAL) / F-EXP-02 | Screener reviewed in arrival order and stopped once the slate was full. |
| EV-F05 | FICTIONAL | Member-check note MC-F-01 / F-EXP-03 | Expert rejects the follow-up arrow for her organisation. |
<!-- END:evidence -->

## Re-elicitation triggers (from *Living Models* Ch 17 "Re-Elicitation Triggers" and Ch 20)

- A member check that changes any arrow's status.
- A stable disagreement between two experts on the same arrow. Run the targeted second session of Ch 17 Step 3, with the disagreement presented without prejudging it.
- A field or vignette result that is surprising under **both** models (Ch 17 "Anomalous model outputs").
- Evidence that employers have changed their screening process during the study, for example new filters in response to AI-written applications (FB2; Ch 20 "Structural Drift").
- At least once per co-op cycle while the study runs (Ch 17 "Scheduled periodic review").

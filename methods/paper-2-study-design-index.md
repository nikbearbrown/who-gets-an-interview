# Paper 2 study design: index (draft, branch `study-design-grok`)

**Status:** DRAFT v0.1, 2026-12-01. Prepared for Nik Bear Brown (Humanitarians AI). This is a study *proposed* with Northeastern SEIS Co-op. These files expand the Paper 2 plan in [`methods/paper-2-living-models.md`](paper-2-living-models.md) into working drafts. They sit beside, and do not replace or edit, the existing [`instruments/hiring-expert-guide.md`](../instruments/hiring-expert-guide.md), [`examples/fictional-edge-register.tsv`](../examples/fictional-edge-register.tsv), [`data/README.md`](../data/README.md) and [`README.md`](../README.md).

## Ground rules for everything in this folder

- **Fictional or public only.** Every person, student, employer, expert and incident here is **FICTIONAL** and labelled as such (`FICT-…`, `F-EXP-…`, `EV-F…`, "Sam Sample", "Acme Widgets Lab", "Placeholder Health Systems"), or is a cited public source (verified; see `methods/paper-2-references.md`).
- **No records.** No student records, employer cases, applications, private correspondence or real interview notes. None have been collected. No one has been contacted.
- **IRB pending.** Nothing here is IRB-approved. Consent text consists of `[IRB: …]` placeholders.
- **No partner commitments implied.** References to SEIS Co-op, employers or data sources describe the proposed setting only. No agreement to provide data, recruit experts, randomise students or share outcomes is claimed.
- **No numbers from opinion.** No effect sizes, individual probabilities, weights, thresholds or screening rules anywhere. Arrows carry a *status*, not a strength. Expert confidence is kept in the expert's own words.
- **Three categories stay separate:** applicant-changeable signals, held credentials, and employer-controlled constraints. **Two outcomes stay separate:** invited, and completed an interview.
- **The field study tests the offer**, not any arrow in the causal models.
- This branch only **adds** the files listed below. It does not modify any existing file in the repository, and it does not touch any LOI.

## Files

| File | What it is |
|---|---|
| [`instruments/critical-incident-interviewer-guide.md`](../instruments/critical-incident-interviewer-guide.md) | Deliverable 1: a critical-incident interview guide for hiring experts. Covers consent placeholders, live de-identification, timeline-first incident questions (invited / not invited), counterfactual, null-factor and boundary questions, a separate invite-to-completion section, probes against rationalisation, and the member-check / model-review protocol |
| [`instruments/evidence-coding-template.csv`](../instruments/evidence-coding-template.csv) | Deliverable 1: the de-identified coding template (one row per factor per incident per stage), with 5 FICTIONAL example rows |
| [`instruments/evidence-codebook.md`](../instruments/evidence-codebook.md) | Deliverable 1: field definitions, the three-way category rules, the coding and agreement procedure, and the de-identification checklist |
| [`methods/paper-2-causal-models.md`](paper-2-causal-models.md) | Deliverable 2: two competing Mermaid causal diagrams (Model A signal and fit; Model B constraint and pipeline), stated assumptions, the disagreement table, where the AI offer enters and what the field result can and cannot discriminate, and a FICTIONAL worked example traced through both |
| [`methods/paper-2-evidence-register.md`](paper-2-evidence-register.md) | Deliverable 2: the versioned evidence register, with a changelog, every arrow linked to evidence items, status and who disputed it, and re-elicitation triggers |
| [`methods/paper-2-model-edges.yaml`](paper-2-model-edges.yaml) | Machine-readable source for the register and diagrams (nodes, arrows, feedback loops, evidence items) |
| [`methods/paper-2-validation-plan.md`](paper-2-validation-plan.md) | Deliverable 3: expert interviews vs controlled vignette vs the 8-week field test of the offer (ITT); an arrow-by-tier table; pre-registration notes; what result would change which model |
| [`methods/paper-2-references.md`](paper-2-references.md) | Verified public references and the *Living Models* chapters used |
| [`methods/tools/render_paper2_models.py`](tools/render_paper2_models.py) | Regenerates diagrams and register tables from `methods/paper-2-model-edges.yaml` (needs PyYAML) |

Method basis: *Living Models* (Selland and Brown, draft), Chapters 14–18 and 20. Chapter-level citations are given in each file.

## How these drafts relate to the existing scaffold

| Existing file (unchanged) | Relation |
|---|---|
| `methods/paper-2-living-models.md` | These drafts implement its steps 1, 2 and 4: elicitation, a plain-language map returned for correction, a versioned edge store with disagreements kept, and phased validation. Its rule that "experts can supply context but their beliefs do not establish an effect" is why arrows here carry a status and never a strength. |
| `instruments/hiring-expert-guide.md` | The new `critical-incident-interviewer-guide.md` is a longer, scripted expansion of the same six moves: context, contrast, mechanism, single change, alternatives, review. It uses the same evidence labels (direct observation, reported policy, inference, hypothetical) and adds an explicit invite-to-completion section and a member-check versioning protocol. Bear decides which guide becomes canonical. |
| `examples/fictional-edge-register.tsv` | Its F01–F03 (evidence-line placement → evidence noticed → invite; rival path through prior experience) are a finer-grained version of arrow A09 `S_EVID → P_FIT` in Model A, and of the rival held-credential path A11 / B18. Its status labels map as shown in `paper-2-evidence-register.md`. |
| `data/README.md` | The outcome states (invited, completed, pending, withdrawn, declined, unknown; "no response never silently equals rejection") are adopted in the coding template, and the field outcome definitions follow its minimum application fields. |
| `.gitignore` | Real interview material belongs only in the ignored `/private/`, `/restricted/` or `/transcripts/` locations, or the approved study environment, never in tracked files. |

## Most important unresolved causal assumption

**Whether invitation is gated mainly by whether a human ever opens the application (`P_REV`, Model B) or by what the application says once it is opened (`P_FIT`, Model A).**

Why this one matters most:
1. **It decides what the AI-assisted offer could plausibly change.** If review is the binding gate, help can only work through applying more and earlier (`S_VOL`, `S_TIME`), and its gains may partly come at the expense of other students in the same queue (B16, displacement). If content is the gate, help works through tailoring and evidence. The same field result is consistent with either.
2. **It is the assumption experts are worst placed to report.** Screeners can describe applications they read. By definition they cannot describe the ones they never opened. Interviews are therefore conditioned on `P_REV` = yes, which is the selection/collider trap of *Living Models* Ch 15, and they will tend to overstate content-based reasons.
3. **No planned tier observes it directly.** Vignettes are always "opened". The field test does not measure review. Settling it would need either incident timelines that experts can verify from system rules ("we stop reading when the slate is full"), or a separate design that randomises *when* students apply. That design is not part of the current offer test.

A close second is the **no-interference assumption**: that treated students' extra applications do not crowd out control students competing for the same postings. If it fails, the ITT comparison misstates the net effect of the offer.

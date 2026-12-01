# Causal model: who gets an interview?

**Status:** draft v0.2.0, 2026-12-01. Prepared for the study leads' review. Nothing here has been used with any person. No interviews have been run, no one has been contacted, and no real records are in this folder.

## Summary

This folder holds the draft method for learning, from hiring experts, how decisions about interview invitations are made, and for keeping that knowledge honest.

The starting premise is that hiring experts know how these decisions are made, even if they do not speak in statistical terms. The method, taken from *Living Models* (Chapters 14 to 18 and 20), asks experts about concrete cases, draws what they say as a diagram, sends it back to them to correct, and records every claim with its source and scope.

Three deliverables:

1. **An interviewer guide and a de-identified evidence coding template**, with a way for experts to review and correct the model drawn from their interviews.
2. **Two competing causal diagrams** with a fictional worked example, explicit assumptions, disputed and unknown arrows, and a versioned evidence register.
3. **A validation plan** that separates what expert interviews can establish, what a controlled vignette can test, and what would require field outcomes.

## Files

| File | What it is |
|---|---|
| [interviewer-guide.md](interviewer-guide.md) | The 60 to 75 minute structured interview: five questions per case, three bias checks, in-session read-back |
| [expert-review-protocol.md](expert-review-protocol.md) | How experts check and correct their own model card, and how disputed arrows go back to the group |
| [evidence-coding-template.md](evidence-coding-template.md) | Field definitions, de-identification checklist, coding rules |
| [evidence-coding-template.csv](evidence-coding-template.csv) | Blank template (header only) |
| [causal-diagrams.md](causal-diagrams.md) | Model A and Model B, the list of things, assumptions, disputed arrows, fictional worked example |
| [evidence-register.md](evidence-register.md) | Arrow-by-arrow status, version rules, changelog, candidate public sources |
| [evidence-register.csv](evidence-register.csv) | Evidence rows. Twelve rows, all fictional |
| [nodes.tsv](nodes.tsv), [edge-register.tsv](edge-register.tsv) | Source lists of things and arrows, in the column layout used on `main` |
| [code-crosswalk.md](code-crosswalk.md) | Mapping from this folder's earlier letter codes to the scheme on `main` |
| [tools/render.py](tools/render.py) | Regenerates the tables and diagrams from the two TSV files |
| [branch-comparison.md](branch-comparison.md) | Report: this branch against `study-design-grok` |
| [loi-reconciliation.md](loi-reconciliation.md) | Report: the field-study descriptions compared (the LOI was not found on `main`) |
| [validation-plan.md](validation-plan.md) | What each kind of evidence can and cannot carry |

## How this folder relates to the rest of the repository

This draft was written before the repository's initial structure existed, so it is kept in one folder and changes no other file. It belongs to Paper 2. If the study leads adopt any of it, the natural homes are:

| File here | Overlaps with on `main` | Suggested home |
|---|---|---|
| `interviewer-guide.md`, `expert-review-protocol.md` | [instruments/hiring-expert-guide.md](../instruments/hiring-expert-guide.md), which is shorter. Its two probes that this draft lacked ("necessary, enough by itself, or only with another condition" and "could this detail be a proxy for something else") have been added | `instruments/` |
| `evidence-coding-template.*` | none | `instruments/` |
| `causal-diagrams.md`, `evidence-register.*` | [examples/fictional-edge-register.tsv](../examples/fictional-edge-register.tsv), whose edge codes this folder now continues; it has a finer notion of what a reviewer notices | `methods/` and `examples/` |
| `validation-plan.md` | [methods/paper-2-living-models.md](../methods/paper-2-living-models.md) | `methods/` |

Node names and edge codes now follow the scheme on `main` (snake_case names; F01 and so on). `main`'s three example edges are carried unchanged, and this folder's edges continue from F04. The earlier letter codes are mapped in [code-crosswalk.md](code-crosswalk.md).

## The two models in one paragraph

**Model A, "the reader decides":** every eligible application is read, and a truthful rewrite that matches the posting can change the reviewer's judgment. **Model B, "the queue decides":** many eligible applications are never read; what matters is reaching a reader before the interview slots are gone, and among those read, held credentials decide. They share most arrows and differ on two: whether tailoring changes judgment, and whether timing decides who is read.

## Distinctions kept everywhere

- **Three classes of things:** signals an applicant can change within eight weeks; credentials they already hold; constraints the employer controls.
- **Two outcomes:** being invited to interview (one application) and completing an interview within eight weeks (one student).
- **The offer versus an arrow:** the proposed field study tests whether offering structured AI-assisted help, on top of usual co-op services, raises the share completing an interview in eight weeks. That is a test of the offer. It is not proof of any single arrow in either diagram.

## Guardrails

- Expert statements stay as words: order, direction, scope, and the expert's own confidence. They are never turned into effect sizes, probabilities for any person, or screening rules. The coding template has no field that could hold one.
- Every example is fictional and labeled. The people, employers, and experts in the worked example are invented.
- No student records, employer cases, private correspondence, or partner commitments are in this folder, and none may be added. Raw interview notes never go into GitHub.
- No partner, employer, or person is named as having agreed to anything.
- Public sources are listed as candidates only. None is used as evidence until the study leads approve it.

## The most important unresolved assumption

**Whether anything an applicant can change in eight weeks alters the invitation decision once held credentials and employer constraints are fixed, and if so, whether it works through what the application says (Model A) or through whether and when it gets read (Model B).**

Three reasons this is the one to watch:

1. **Interviews cannot settle it.** Reviewers see only the applications that reached them, so they will tend to report that content matters. Advisors see students across employers and will tend to report that timing matters. Each may be right about what they see.
2. **A vignette cannot settle it either.** A vignette forces every application to be read, which removes the queue. It can show that tailoring moves judgment among read applications. It cannot show whether being read is the real bottleneck.
3. **The field study cannot settle it.** The offer could raise completed interviews through wording, timing, more applications, or better choice of postings. A positive result is consistent with both models.

So the central structural question may remain open after all three kinds of evidence, unless the field design varies one route by itself or employer-side process information becomes available. That should be stated as a limit, not discovered later.

## Open items

- Human-subjects review and consent wording are not drafted and must be settled before any interview.
- The validation plan was written without sight of the Letter of Inquiry and must be reconciled with it by the study leads.
- Public source approval.
- A pilot of the guide using fictional scripts.
- Mermaid diagrams should be checked as rendered on GitHub once the branch is pushed.

## Method source

Selland, C. and Brown, N. B. *Living Models: Causal Intelligence for the Decisions That Actually Matter* (draft). https://github.com/nikbearbrown/living-models-book

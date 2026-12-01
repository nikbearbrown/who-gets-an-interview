# Two competing causal models of "who gets an interview"

**Status:** DRAFT v0.1, 2026-12-01. Design document only. **No real interviews have been conducted. IRB approval is pending.** Every incident, person, employer and expert named here is **FICTIONAL** unless it is a cited public study.

**Hard rule:** these diagrams say *which* things can change *which* other things, and how sure we are that the arrow exists. They contain **no effect sizes, probabilities, weights, thresholds or screening rules**, and must never be turned into any. An arrow is not a recommendation to screen anyone in or out, and nothing here scores an individual applicant.

Source of truth: [`methods/paper-2-model-edges.yaml`](paper-2-model-edges.yaml). The diagrams and tables below are generated from it by `methods/tools/render_paper2_models.py`, so the register, the diagrams and the evidence never drift apart. This follows the "graph as versioned artifact" discipline in *Living Models* Ch 17, Concept 4 (`chapters/17-resolving-the-graph.md`, "Version Control" and "Auditability").

---

## 1. Why two models, and why now

*Living Models* Ch 14 (`chapters/14-the-expert-in-the-room.md`, Concept 1) argues that observational data alone cannot pick one causal structure out of its Markov equivalence class. Mechanistic knowledge has to come from experts or from intervention. Ch 16 adds a limit: when experts disagree about structure, "the interview produces two diagrams, not one" (`chapters/16-the-machine-that-interviews-the-expert.md`, "What the System Cannot Solve"). We therefore start with **two deliberately competing structures**. The expert interviews are designed to bear on the difference between them, and the field test is read against both.

Both models share the same three kinds of input, kept separate everywhere in this study:

| Category | Shape in diagrams | Examples | Who can change it in 8 weeks |
|---|---|---|---|
| **Applicant-changeable signal** | rounded (stadium), green | tailoring, project evidence, which postings, how many, how soon, follow-up, answering an invitation | the student |
| **Held credential or characteristic** | hexagon, blue | program and year, work history already on record, work authorisation, traits a screener may infer from a name | nobody in 8 weeks; **never** a target for the student to "fix" |
| **Employer-controlled constraint** | rectangle, orange | applicant-tracking filters, sponsorship policy, open requisitions, review calendar, queue load, referral pipelines, interviewer capacity | the employer |
| Process / timing / latent state | parallelogram, grey dashed | passing the automated screen, *being reviewed by a human*, perceived fit, a competing offer | neither party fully; often unobserved |
| Study arm | flag, yellow | the randomised offer `T` and its uptake `U` | the study (offer) and the student (uptake) |
| **Outcomes** | double box | **`O_INV` invited** and **`O_CMP` completed**, two separate nodes | — |

Arrow styles: **thick** = true by design; **solid** = supported (by a FICTIONAL mock interview or a public study, as labelled); **red dotted** = DISPUTED; **grey dotted** = unknown. In v0.1, "interview (FICTIONAL)" means the support comes from mock incidents written by the design team to show how the register works. It is **not a finding**.

Node glossary:

<!-- BEGIN:nodes -->
| Node | Category | Meaning |
|---|---|---|
| `T` | offer | Offered structured AI-assisted job-search help (randomised) |
| `U` | offer | Uptake: student actually uses the help |
| `S_TAIL` | signal | Posting-specific tailoring of résumé / cover note |
| `S_EVID` | signal | Concrete project evidence shown |
| `S_TARG` | signal | Which postings the student targets |
| `S_VOL` | signal | Number of applications submitted |
| `S_TIME` | signal | How soon after posting the student applies |
| `S_FOLLOW` | signal | Follow-up via recruiter or co-op coordinator |
| `S_SCHED` | signal | Speed / flexibility answering an invitation |
| `C_PROG` | credential | Program, major, year, credential type |
| `C_EXP` | credential | Work / co-op history already on record |
| `C_AUTH` | credential | Work-authorisation status |
| `C_PERC` | credential | Traits a screener infers from name or record |
| `E_ATS` | constraint | Applicant-tracking knock-out filters |
| `E_SPON` | constraint | Sponsorship / authorisation policy |
| `E_REQ` | constraint | Requisition open and funded |
| `E_CAL` | constraint | When the employer reviews (hiring calendar) |
| `E_LOAD` | constraint | Applications per posting vs screener time |
| `E_PIPE` | constraint | Preferred pipelines: referrals, existing co-op ties |
| `E_INTV` | constraint | Interviewer / scheduling capacity |
| `P_PASS` | process | Passes automated screen |
| `P_REV` | process | Reviewed by a human (LATENT) |
| `P_FIT` | process | Fit as perceived by screener (LATENT) |
| `P_COMP` | process | Competing invitation or offer accepted |
| `O_INV` | outcome | INVITED to ≥1 interview (8 wks) |
| `O_CMP` | outcome | COMPLETED ≥1 interview (8 wks) |
<!-- END:nodes -->

---

## 2. Model A: signal and fit

**One sentence:** once an application clears the automated screen, a human reads it, and whether the student is invited depends mainly on how well the *content* (tailoring, concrete project evidence, targeting) shows fit with the posting, read against the credentials the student already holds.

<!-- BEGIN:modelA -->
```mermaid
flowchart LR
    T>"T: Offered structured AI-assisted job-search help (randomised)"]:::offer
    U>"U: Uptake: student actually uses the help"]:::offer
    S_TAIL(["S_TAIL: Posting-specific tailoring of résumé / cover note"]):::signal
    S_EVID(["S_EVID: Concrete project evidence shown"]):::signal
    S_TARG(["S_TARG: Which postings the student targets"]):::signal
    P_PASS[/"P_PASS: Passes automated screen"/]:::process
    E_ATS["E_ATS: Applicant-tracking knock-out filters"]:::constraint
    C_AUTH{{"C_AUTH: Work-authorisation status"}}:::credential
    P_FIT[/"P_FIT: Fit as perceived by screener (LATENT)"/]:::process
    C_PROG{{"C_PROG: Program, major, year, credential type"}}:::credential
    C_EXP{{"C_EXP: Work / co-op history already on record"}}:::credential
    C_PERC{{"C_PERC: Traits a screener infers from name or record"}}:::credential
    S_FOLLOW(["S_FOLLOW: Follow-up via recruiter or co-op coordinator"]):::signal
    O_INV[["O_INV: INVITED to ≥1 interview (8 wks)"]]:::outcome
    O_CMP[["O_CMP: COMPLETED ≥1 interview (8 wks)"]]:::outcome
    S_SCHED(["S_SCHED: Speed / flexibility answering an invitation"]):::signal
    E_INTV["E_INTV: Interviewer / scheduling capacity"]:::constraint
    T ==>|"A01 · design"| U
    U -.->|"A02 · unknown"| S_TAIL
    U -.->|"A03 · unknown"| S_EVID
    U -->|"A04 · public lit."| S_TARG
    S_TAIL -.->|"A05 · DISPUTED"| P_PASS
    E_ATS -->|"A06 · interview (FICTIONAL)"| P_PASS
    C_AUTH -->|"A07 · interview (FICTIONAL)"| P_PASS
    S_TAIL -->|"A08 · interview (FICTIONAL)"| P_FIT
    S_EVID -->|"A09 · interview (FICTIONAL)"| P_FIT
    C_PROG -->|"A10 · public lit."| P_FIT
    C_EXP -->|"A11 · public lit."| P_FIT
    C_PERC -.->|"A12 · DISPUTED"| P_FIT
    S_TARG -.->|"A13 · unknown"| P_FIT
    S_FOLLOW -.->|"A14 · unknown"| P_FIT
    P_PASS -->|"A15 · interview (FICTIONAL)"| O_INV
    P_FIT -->|"A16 · interview (FICTIONAL)"| O_INV
    O_INV ==>|"A17 · design"| O_CMP
    S_SCHED -->|"A18 · interview (FICTIONAL)"| O_CMP
    E_INTV -.->|"A19 · unknown"| O_CMP
    classDef signal fill:#d9f2d9,stroke:#2e7d32,color:#000
    classDef credential fill:#e3e3f7,stroke:#3949ab,color:#000
    classDef constraint fill:#fde2cf,stroke:#bf5b04,color:#000
    classDef process fill:#f2f2f2,stroke:#616161,stroke-dasharray:4 3,color:#000
    classDef offer fill:#fff6c2,stroke:#8d6e00,color:#000
    classDef outcome fill:#ffffff,stroke:#000,stroke-width:3px,color:#000
    linkStyle 1 stroke:#9e9e9e,stroke-width:2px
    linkStyle 2 stroke:#9e9e9e,stroke-width:2px
    linkStyle 4 stroke:#c62828,stroke-width:2px
    linkStyle 11 stroke:#c62828,stroke-width:2px
    linkStyle 12 stroke:#9e9e9e,stroke-width:2px
    linkStyle 13 stroke:#9e9e9e,stroke-width:2px
    linkStyle 18 stroke:#9e9e9e,stroke-width:2px
```
<!-- END:modelA -->

**Stated assumptions (Model A)**

- A-1. Review is effectively guaranteed for applications that pass the automated screen (`P_REV` is not a binding gate, so it is omitted).
- A-2. The screener forms a judgment of fit (`P_FIT`) from the content of the materials together with held credentials, and that judgment drives invitation.
- A-3. Volume without fit does not produce invitations. More applications matter only if each one is well targeted. (Disputed by construction: this is exactly what Model B denies.)
- A-4. The AI-assisted help works, if it works, mainly through `S_TAIL`, `S_EVID` and `S_TARG`: better content and targeting.
- A-5. Completing an interview, given an invitation, depends on the student's scheduling response and on interviewer capacity. It is mostly not about content.
- A-6. Held characteristics a screener infers from a name (`C_PERC`) are kept in the model because public audit studies show callback gaps in other settings. They are **a fact about screeners, never something the applicant is asked to change**.

## 3. Model B: constraint and pipeline

**One sentence:** whether a student is invited is decided mostly *before or without* anyone reading the content. Employer-controlled constraints (open requisitions, review calendars, queue load, knock-out filters, sponsorship policy, preferred referral pipelines) and held credentials decide whether an application is ever reviewed, so applicant changes matter mainly by changing **how many applications are sent and how early**.

<!-- BEGIN:modelB -->
```mermaid
flowchart LR
    T>"T: Offered structured AI-assisted job-search help (randomised)"]:::offer
    U>"U: Uptake: student actually uses the help"]:::offer
    S_VOL(["S_VOL: Number of applications submitted"]):::signal
    S_TIME(["S_TIME: How soon after posting the student applies"]):::signal
    E_ATS["E_ATS: Applicant-tracking knock-out filters"]:::constraint
    P_PASS[/"P_PASS: Passes automated screen"/]:::process
    C_AUTH{{"C_AUTH: Work-authorisation status"}}:::credential
    E_SPON["E_SPON: Sponsorship / authorisation policy"]:::constraint
    C_PROG{{"C_PROG: Program, major, year, credential type"}}:::credential
    P_REV[/"P_REV: Reviewed by a human (LATENT)"/]:::process
    E_REQ["E_REQ: Requisition open and funded"]:::constraint
    E_CAL["E_CAL: When the employer reviews (hiring calendar)"]:::constraint
    E_LOAD["E_LOAD: Applications per posting vs screener time"]:::constraint
    E_PIPE["E_PIPE: Preferred pipelines: referrals, existing co-op ties"]:::constraint
    S_FOLLOW(["S_FOLLOW: Follow-up via recruiter or co-op coordinator"]):::signal
    O_INV[["O_INV: INVITED to ≥1 interview (8 wks)"]]:::outcome
    C_EXP{{"C_EXP: Work / co-op history already on record"}}:::credential
    C_PERC{{"C_PERC: Traits a screener infers from name or record"}}:::credential
    S_TAIL(["S_TAIL: Posting-specific tailoring of résumé / cover note"]):::signal
    O_CMP[["O_CMP: COMPLETED ≥1 interview (8 wks)"]]:::outcome
    E_INTV["E_INTV: Interviewer / scheduling capacity"]:::constraint
    S_SCHED(["S_SCHED: Speed / flexibility answering an invitation"]):::signal
    P_COMP[/"P_COMP: Competing invitation or offer accepted"/]:::process
    T ==>|"B01 · design"| U
    U -.->|"B02 · unknown"| S_VOL
    U -.->|"B03 · unknown"| S_TIME
    E_ATS -->|"B04 · interview (FICTIONAL)"| P_PASS
    C_AUTH -->|"B05 · interview (FICTIONAL)"| P_PASS
    E_SPON -->|"B06 · interview (FICTIONAL)"| P_PASS
    C_PROG -.->|"B07 · unknown"| P_PASS
    P_PASS -->|"B08 · interview (FICTIONAL)"| P_REV
    E_REQ -.->|"B09 · unknown"| P_REV
    E_CAL -->|"B10 · interview (FICTIONAL)"| P_REV
    E_LOAD -->|"B11 · interview (FICTIONAL)"| P_REV
    S_TIME -->|"B12 · interview (FICTIONAL)"| P_REV
    E_PIPE -.->|"B13 · unknown"| P_REV
    S_FOLLOW -.->|"B14 · DISPUTED"| P_REV
    S_VOL -.->|"B15 · unknown"| O_INV
    S_VOL -->|"B16 · public lit."| E_LOAD
    P_REV -->|"B17 · interview (FICTIONAL)"| O_INV
    C_EXP -->|"B18 · public lit."| O_INV
    C_PERC -->|"B19 · public lit."| O_INV
    S_TAIL -.->|"B20 · DISPUTED"| O_INV
    O_INV ==>|"B21 · design"| O_CMP
    E_REQ -->|"B22 · interview (FICTIONAL)"| O_CMP
    E_INTV -.->|"B23 · unknown"| O_CMP
    S_SCHED -->|"B24 · interview (FICTIONAL)"| O_CMP
    O_INV -.->|"B25 · unknown"| P_COMP
    P_COMP -.->|"B26 · unknown"| O_CMP
    classDef signal fill:#d9f2d9,stroke:#2e7d32,color:#000
    classDef credential fill:#e3e3f7,stroke:#3949ab,color:#000
    classDef constraint fill:#fde2cf,stroke:#bf5b04,color:#000
    classDef process fill:#f2f2f2,stroke:#616161,stroke-dasharray:4 3,color:#000
    classDef offer fill:#fff6c2,stroke:#8d6e00,color:#000
    classDef outcome fill:#ffffff,stroke:#000,stroke-width:3px,color:#000
    linkStyle 1 stroke:#9e9e9e,stroke-width:2px
    linkStyle 2 stroke:#9e9e9e,stroke-width:2px
    linkStyle 6 stroke:#9e9e9e,stroke-width:2px
    linkStyle 8 stroke:#9e9e9e,stroke-width:2px
    linkStyle 12 stroke:#9e9e9e,stroke-width:2px
    linkStyle 13 stroke:#c62828,stroke-width:2px
    linkStyle 14 stroke:#9e9e9e,stroke-width:2px
    linkStyle 19 stroke:#c62828,stroke-width:2px
    linkStyle 22 stroke:#9e9e9e,stroke-width:2px
    linkStyle 24 stroke:#9e9e9e,stroke-width:2px
    linkStyle 25 stroke:#9e9e9e,stroke-width:2px
```
<!-- END:modelB -->

**Stated assumptions (Model B)**

- B-1. Being reviewed by a human (`P_REV`) is a real, often binding gate, and it is **latent**: students never see it, and screeners mostly cannot recall applications they never opened.
- B-2. Review is driven by employer timing (`E_CAL`), queue load (`E_LOAD`), whether the requisition stays open (`E_REQ`), preferred pipelines (`E_PIPE`) and arrival order (`S_TIME`).
- B-3. Content (`S_TAIL`) has, at most, a contested role once an application is reviewed (B20 is disputed).
- B-4. The AI-assisted help works, if it works, mainly through `S_VOL` and `S_TIME`. Its effect on invitations therefore runs through *more lottery tickets and earlier arrival*, not better tickets.
- B-5. **Interference:** extra applications from treated students add to the queue that control students (and other applicants) face (B16, `S_VOL → E_LOAD`). Students in the same co-op cycle compete for some of the same postings.
- B-6. Completion after invitation is shaped strongly by employer-side events (requisition freezes, interviewer capacity) and by competing offers, which more invitations make more likely.

## 4. Where the models genuinely disagree

| Question | Model A says | Model B says | Arrows at stake |
|---|---|---|---|
| Is "being reviewed" a binding gate? | No (omitted) | Yes, and latent | B08–B13, B17 |
| Does content matter after review? | Yes, central | Contested / secondary | A08, A09, B20 |
| How does the AI help reach invitations? | Through better content and targeting | Through volume and timing | A02–A04 vs B02, B03, B15 |
| Do treated students affect control students? | Not modelled | Yes, through queue load | B16 |
| Why do invited students fail to complete? | Student scheduling | Employer freezes, capacity, competing offers | A18, A19 vs B22–B26 |
| What would *not* have mattered? | Applying earlier, if content was weak | Rewriting a résumé no one opened | the "null factor" questions in the interviewer guide |

Both models agree on the **feedback loops** recorded in `methods/paper-2-model-edges.yaml` (FB1: silence or rejection in weeks 1–4 leads to fewer or later applications in weeks 5–8; FB2: market-wide AI-assisted applications lead employers to tighten filters). Following Ch 16 Phase Two ("feedback-loop probe"), these are noted as time-indexed rather than drawn into the acyclic diagrams. FB2 is the kind of change *Living Models* Ch 20 calls **structural drift** (`chapters/20-keeping-the-model-alive.md`, Concept 1): it would change the model's structure, not just its strengths.

## 5. Where the AI-assisted offer enters, and what the field result can and cannot tell us

The offer `T` is randomised, and uptake `U` is the student's choice. In **both** models every path from `T` to `O_CMP` passes through `U`, then through some signal, then through `O_INV`. The field test (see [`methods/paper-2-validation-plan.md`](paper-2-validation-plan.md)) estimates the **intention-to-treat effect of the offer** on the share completing ≥1 interview within eight weeks. It tests the offer as a package. It does not test any single arrow.

| Field result (ITT, completed ≥1 interview) | Consistent with Model A? | Consistent with Model B? | What it does **not** tell us |
|---|---|---|---|
| Higher share completing in the offer arm | Yes (better content leads to invitations) | Yes (more and earlier applications lead to review) | *Which* pathway worked, whether any single arrow is real, or the effect for any one student |
| No detectable difference | Yes, if uptake was low or the help did not improve content | Yes, if review gates are binding and help did not change volume or timing, **or** if gains for treated students were offset by displacement of controls (B16) | Whether the help "does not work". Low uptake, interference and an underpowered sample all produce the same null |
| Higher share **invited** but not **completed** | Partly (A has few completion barriers) | Yes (B22–B26 employer-side and competing-offer losses) | Why completion failed, without the separate invite-to-completion data |

Secondary, **descriptive** measures (applications sent, days from posting to application, tailoring as rated blind on a fixed rubric) can make one pathway *more plausible* than the other. They are mediators, though, and mediators are not randomised. Comparing them across arms is not an identified test of any arrow. That needs the vignette tier (for content arrows) or a design that randomises timing or volume directly. Comparing **completion among invited students** across arms is *not* a causal comparison: conditioning on `O_INV`, which the offer may itself change, is the selection/collider error *Living Models* Ch 15 warns against (`chapters/15-how-experts-get-causation-wrong.md`, "Collider Blindness").

---

## 6. FICTIONAL worked example traced through both models

> **Everything in this section is FICTIONAL.** "Sam Sample" is not a real student. "Acme Widgets Lab" and "Placeholder Health Systems" are not real employers. "F-EXP-02" and "F-EXP-03" are not real experts. The events were written by the design team to show how one case is read under each model and recorded in the register. Counts in the story are story details, not data or estimates.

**FICTIONAL student, Sam Sample.** Third-year mechanical engineering student (`C_PROG`), one previous co-op in a machine shop (`C_EXP`), authorised to work without sponsorship (`C_AUTH`). In week 1 of the cycle Sam applies to two postings.

**Posting 1: Acme Widgets Lab (FICTIONAL), "data analysis co-op".** Sam applies nine days after the posting opens (`S_TIME`), with a general résumé that does not mention a class project in which Sam built a SQL dashboard (`S_TAIL`, `S_EVID`). Sam is **not invited**.

| Step | Model A reading | Model B reading |
|---|---|---|
| What happened first | Application passed the knock-out questions, was read, and the screener saw no data-analysis evidence | Application passed the knock-out questions, but the screener (F-EXP-02, FICTIONAL) reviewed in arrival order and **stopped once the interview slate was full on day five**. Sam's application was never opened (`P_REV` = no) |
| Single change that might have reversed it | Résumé tailored to show the SQL dashboard project (`S_TAIL`, `S_EVID`) | Applying before day five (`S_TIME`), or arriving through the co-op coordinator's existing relationship (`E_PIPE`) |
| What would not have mattered | Applying earlier with the same résumé | Rewriting the résumé, because no one read it |
| Boundary condition: when the rule fails | Postings with very few applicants, where everyone is read and fit is judged loosely | Low-volume postings, or employers that batch-review after the posting closes. Then arrival order does not matter, and Model A's reading takes over |
| Register effect | Supports nothing new; A08/A09 unchanged | EV-F04 supports B10, B11, B12, B17 (all FICTIONAL) |

The only way to tell these readings apart *for this incident* is to ask the screener **what happened first**: was the application opened at all? That is why the interviewer guide's timeline question comes before the "why" question. The screener's own account is evidence about structure for this incident. It says nothing about how often this happens, and it is not a probability for the next student.

**Posting 2: Placeholder Health Systems (FICTIONAL), "operations analyst co-op".** Sam applies on day one and is **invited** (`O_INV` = yes). Sam answers the scheduling email within a day (`S_SCHED`). Two days before the interview the requisition is frozen (`E_REQ`), and the interview is cancelled. **Invited but not completed** (`O_CMP` = no).

| Step | Model A reading | Model B reading |
|---|---|---|
| Why invited | Fit: an operations project on the résumé | Early arrival in a low-load queue, then a review |
| Why not completed | Model A has no arrow for a requisition freeze, so it is **a gap in Model A** | B22 `E_REQ → O_CMP` (supported by EV-F03, FICTIONAL) |
| Single change that might have reversed it | None that Sam controls | None that Sam controls; employer-controlled |
| What would not have mattered | Interview preparation | Interview preparation; a faster scheduling reply |

**What the AI-assisted offer would have done for Sam, under each model.** Under A it might have prompted Sam to describe the SQL dashboard project for Acme. Under B it might have prompted Sam to apply to Acme in the first few days, or to more postings. Neither model says the offer would have rescued Posting 2. If Sam were in the offer arm and completed no interview, the field test would record one non-completion. It could not say which arrow failed.

**FICTIONAL member-check illustration (how the model gets corrected).** At a review session, F-EXP-03 (FICTIONAL) sees arrow B14 (`S_FOLLOW → P_REV`, "follow-up gets an application reviewed") and says: *"Not here. Follow-ups go to a shared inbox nobody reads."* Following the member-check protocol in the interviewer guide (§10), the facilitator does **not** delete the arrow, because another FICTIONAL expert had proposed it. Instead the arrow's status becomes **disputed**, the correction is logged as EV-F05 with the expert's words, the boundary ("organisations with a shared inbox") is recorded, and the register version is bumped. This mirrors *Living Models* Ch 17's three-step resolution protocol (`chapters/17-resolving-the-graph.md`, "The Three-Step Resolution Protocol"), which ends either in a revised commitment or in "a documented note that the disagreement remains". Either outcome is acceptable. What is not acceptable is a silent edit.

---

## 7. What we deliberately did **not** take from *Living Models*

*Living Models* goes on, in Ch 14 Phase 4 (Noisy-OR and CPTs), Ch 16 Phase Four (confidence ranges and "rough magnitude estimates"), and Ch 18 (parameterising the graph and ranking interventions by expected value), to turn expert input into numbers. **This study stops before that step, by design and by Bear's instruction.** Expert confidence is recorded only in the expert's own words. We do not parameterise arrows, we do not compute counterfactuals for individuals (Ch 18 "Rung 3"), and we do not rank interventions. Any quantity in this study comes from a randomised comparison of the offer (field tier) or a controlled vignette (vignette tier), never from opinion.
